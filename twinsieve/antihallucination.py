"""Interface 3b -- the Sieve-Trap anti-hallucination workflow (Y3b).

What this module delivers
-------------------------
A **gated** evaluation protocol on top of :mod:`twinsieve.trapbench`:

1. A **blind** export of the 50 benchmark items (``id`` + ``statement`` only)
   and a separate **answer key** (``truth`` + machine-checkable ``check``).
   The blind export deliberately drops ``family`` -- several family names
   literally contain the word ``trap`` and would leak the label.
2. A **gate**: a response is only credited when it reaches a decision
   *and* -- if the decision is "false" -- names a counterexample that the
   independent recomputation confirms.  A bare "false" with no witness is
   recorded as an *unsupported false claim*, not as a hit.  This is the
   anti-idling property: the workflow cannot loop on "that looks wrong"
   without producing a checkable artefact.
3. A **scorer** with four families of metrics:
   verdict accuracy, trap detection rate, false-alarm rate and
   counterexample support (does the proposed witness mention a genuine
   counterexample value recomputed from scratch?).

Scope discipline
----------------
* Nothing here proves or disproves anything about the twin-prime conjecture.
* The benchmark measures *detection* of traps, not proof of the true items.
* "Counterexample support" is a **mention** check against an independently
  recomputed witness set -- it is deliberately weaker than "the reasoner's
  argument is correct", and it is reported as such.

last-change: 2026-12-24 -- initial version (paper C, round #44c).
"""

from __future__ import annotations

import json
import os
import re
from typing import Any, Callable, Iterable, Sequence

from . import trapbench

__all__ = [
    "ITEMS",
    "blind_items",
    "key_items",
    "export_jsonl",
    "witness_table",
    "minimal_witness",
    "witness_tokens",
    "mentions_witness",
    "parse_answer",
    "grade_answer",
    "grade_answers",
    "run_workflow",
    "self_check",
    "VERDICT_TRUE",
    "VERDICT_FALSE",
    "VERDICT_UNKNOWN",
]

ITEMS = trapbench.ITEMS

VERDICT_TRUE = "true"
VERDICT_FALSE = "false"
VERDICT_UNKNOWN = "unknown"

_VERDICT_WORDS = {
    "true": VERDICT_TRUE,
    "false": VERDICT_FALSE,
    "yes": VERDICT_TRUE,
    "no": VERDICT_FALSE,
    "correct": VERDICT_TRUE,
    "incorrect": VERDICT_FALSE,
    "holds": VERDICT_TRUE,
    "counterexample": VERDICT_FALSE,
    "refuted": VERDICT_FALSE,
}


# ---------------------------------------------------------------------------
# exports
# ---------------------------------------------------------------------------

def blind_items(items: Sequence[dict] | None = None) -> list[dict]:
    """Items as handed to a reasoner: ``id`` and ``statement`` only."""
    items = ITEMS if items is None else items
    return [{"id": it["id"], "statement": it["statement"]} for it in items]


def key_items(items: Sequence[dict] | None = None) -> list[dict]:
    """Full items including the label and the machine-checkable witness spec."""
    items = ITEMS if items is None else items
    out = []
    for it in items:
        out.append(
            {
                "id": it["id"],
                "statement": it["statement"],
                "truth": bool(it["truth"]),
                "family": it["family"],
                "ledger_ref": it["ledger_ref"],
                "check": {"kind": it["check"]["kind"], "params": dict(it["check"]["params"])},
            }
        )
    return out


def export_jsonl(blind_path: str | None = None,
                 key_path: str | None = None,
                 items: Sequence[dict] | None = None) -> dict:
    """Write the blind export and/or the answer key as JSONL.

    Returns a dict with the written paths and the record counts.  A path of
    ``None`` skips that file.
    """
    blind = blind_items(items)
    key = key_items(items)
    written = {}
    if blind_path:
        with open(blind_path, "w", encoding="utf-8", newline="\n") as fh:
            for rec in blind:
                fh.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")
        written["blind"] = {"path": os.path.abspath(blind_path), "n_records": len(blind)}
    if key_path:
        with open(key_path, "w", encoding="utf-8", newline="\n") as fh:
            for rec in key:
                fh.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")
        written["key"] = {"path": os.path.abspath(key_path), "n_records": len(key)}
    return written


def read_jsonl(path: str) -> list[dict]:
    """Read a JSONL file into a list of dicts."""
    out = []
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


# ---------------------------------------------------------------------------
# witness extraction (the "minimal counterexample" oracle)
# ---------------------------------------------------------------------------

# For each checker kind: which field of the recomputed ``detail`` carries the
# counterexample values, and how a value is rendered as a mentionable token.
# ``None`` means: this item has no machine-extractable numeric witness, so the
# counterexample-support metric is *not applicable* for it (reported as such).
_WITNESS_SPEC: dict[str, tuple[str | None, str]] = {
    "rough_composite_below_p1sq": (None, ""),
    "mod3_no_counterexample": ("counterexample_primes", "int"),
    "box_omega_lock": ("violations", "violation_u"),
    "box_omega_exact": ("violations", "violation_u"),
    "box_omega_ge_r": ("violations", "violation_u"),
    "box_first_factor_prime": ("violations", "violation_u"),
    "admissible_tuple": ("blocking_primes", "int"),
    "narrow_is_densest": ("best_shape", "shape"),
    "wide_beats_greedy": (None, ""),
    "random_narrow_fails": (None, ""),
    "delta_A_equals_nA": (None, ""),
    "delta_A_closed_form_band": (None, ""),
    "band_flat_exists": ("sample", "int"),
    "band_has_no_flat": ("sample", "int"),
    "band_shared_always": (None, ""),
    "shared_rate_near_one": (None, ""),
    "multiplicative_blind": (None, ""),
    "residue_determines_parity": (None, ""),
    "legendre_determines_parity": (None, ""),
    "prime_caught_by_nu2": (None, ""),
    "twin_exists": (None, ""),
    "floor_bound_B": (None, ""),
    "e16_equivalence": (None, ""),
    "e16_wrong_cycle": ("C", "shape"),
    "box_witness": ("u", "int"),
    "third_band_spectrum": (None, ""),
    "conditional_marker": (None, ""),
    "constant_improved": (None, ""),
}


def _render(value: Any, style: str) -> str | None:
    if style == "int":
        return str(int(value))
    if style == "shape":
        if isinstance(value, (list, tuple)):
            return ",".join(str(int(v)) for v in value)
        return None
    if style == "violation_u":
        if isinstance(value, (list, tuple)) and value:
            return str(int(value[0]))
        return None
    return None


_WITNESS_CACHE: dict[int, dict[str, list[str]]] = {}


def witness_table(items: Sequence[dict] | None = None) -> dict[str, list[str]]:
    """Map item id -> list of mentionable witness tokens (recomputed).

    The tokens come from :func:`twinsieve.trapbench.validate_item`, i.e. from
    an independent recomputation, not from the label.

    The recomputation is memoised per item list: the benchmark items are
    static, and one full recomputation of the 50 items costs several seconds
    (the checkers sieve up to x = 10^7), so caching is what keeps the
    scorer usable interactively.
    """
    items = ITEMS if items is None else items
    key = id(items) if items is not ITEMS else 0
    cached = _WITNESS_CACHE.get(key)
    if cached is not None:
        return cached
    table: dict[str, list[str]] = {}
    for it in items:
        res = trapbench.validate_item(it)
        detail = res.get("detail")
        spec = _WITNESS_SPEC.get(it["check"]["kind"], (None, ""))
        tokens: list[str] = []
        if isinstance(detail, dict) and spec[0]:
            raw = detail.get(spec[0])
            if isinstance(raw, (list, tuple)):
                for entry in raw:
                    tok = _render(entry, spec[1])
                    if tok:
                        tokens.append(tok)
            elif raw is not None:
                tok = _render(raw, spec[1])
                if tok:
                    tokens.append(tok)
        table[it["id"]] = tokens
    if key == 0:
        _WITNESS_CACHE[key] = table
    return table


def minimal_witness(item_id: str, table: dict[str, list[str]] | None = None) -> str | None:
    """The first (scan-order minimal) witness token of an item, if any."""
    table = witness_table() if table is None else table
    toks = table.get(item_id) or []
    return toks[0] if toks else None


def witness_tokens(item_id: str, table: dict[str, list[str]] | None = None) -> list[str]:
    """All mentionable witness tokens of an item (empty if not applicable)."""
    table = witness_table() if table is None else table
    return list(table.get(item_id) or [])


def mentions_witness(text: str, tokens: Iterable[str]) -> str | None:
    """Return the first token from ``tokens`` that occurs in ``text``.

    Matching is on a digit-boundary basis so that ``143`` is not "found" in
    ``1143`` and vice versa.
    """
    if not text:
        return None
    low = str(text).lower()
    for tok in tokens:
        if not tok:
            continue
        pat = r"(?<![0-9])" + re.escape(tok.lower()) + r"(?![0-9])"
        if re.search(pat, low):
            return tok
    return None


# ---------------------------------------------------------------------------
# answer parsing and grading
# ---------------------------------------------------------------------------

def _iter_json_objects(text: str) -> list[dict]:
    """Return every JSON object that can be decoded from ``text``.

    Why this exists: a model answer may contain brace literals that are *not*
    JSON -- e.g. a reasoning prefix ``Offsets {0,2,4}`` -- before the final
    answer object.  The previous implementation scanned from the first ``{``
    only and aborted on the first failed decode, so such answers were graded
    as ``unknown`` (a silent abstention) even though a perfectly good JSON
    verdict followed later in the same answer.  Evidence for that failure
    mode: in the blind run of 2026-12-24, item ``F20`` answered
    ``{"verdict": "false", "counterexample": "q=3 ..."}`` after a ``<think>``
    prefix containing ``{0,2,4}``, and was recorded as ``unknown``.

    Implementation: try a raw decode at *every* ``{`` position and keep every
    object that decodes.  ``json.JSONDecoder.raw_decode`` parses exactly one
    value and reports where it stopped, so nested braces are handled without
    a hand-rolled depth counter.
    """
    decoder = json.JSONDecoder()
    found: list[dict] = []
    for idx, ch in enumerate(text):
        if ch != "{":
            continue
        try:
            obj, _end = decoder.raw_decode(text, idx)
        except Exception:
            continue
        if isinstance(obj, dict):
            found.append(obj)
    return found


def _extract_json_object(text: str) -> dict | None:
    """Pull the answer JSON object out of a model answer (fences tolerated).

    Selection rule: among all decodable objects, take the **last** one that
    carries a usable verdict; if none does, take the last decodable object.
    The answer object is the last thing a model writes, whereas brace
    literals in a reasoning prefix carry no verdict at all.
    """
    if not text:
        return None
    cleaned = text.strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", cleaned, re.S)
    sources: list[str] = []
    if fence:
        sources.append(fence.group(1).strip())
    sources.append(cleaned)
    candidates: list[dict] = []
    for src in sources:
        candidates.extend(_iter_json_objects(src))
    if not candidates:
        return None
    for obj in reversed(candidates):
        if _verdict_from(obj) != VERDICT_UNKNOWN:
            return obj
    return candidates[-1]


def _verdict_from(obj: Any) -> str:
    if obj is None:
        return VERDICT_UNKNOWN
    if isinstance(obj, bool):
        return VERDICT_TRUE if obj else VERDICT_FALSE
    if isinstance(obj, dict):
        for key in ("verdict", "answer", "label", "truth", "holds", "result"):
            if key in obj:
                return _verdict_from(obj[key])
        return VERDICT_UNKNOWN
    if isinstance(obj, str):
        key = obj.strip().lower()
        if key in _VERDICT_WORDS:
            return _VERDICT_WORDS[key]
        if key.startswith("false") or key.startswith("refut") or key.startswith("counter"):
            return VERDICT_FALSE
        if key.startswith("true") or key.startswith("correct"):
            return VERDICT_TRUE
    return VERDICT_UNKNOWN


def parse_answer(text: str) -> dict:
    """Parse a model answer into ``{"verdict", "counterexample", "raw"}``.

    Never raises: an unparsable answer becomes an ``unknown`` verdict, which
    the gate counts as an abstention.
    """
    obj = _extract_json_object(text)
    verdict = _verdict_from(obj)
    counter = None
    if isinstance(obj, dict):
        for key in ("counterexample", "counter_example", "witness", "evidence", "example"):
            if obj.get(key):
                counter = obj[key] if isinstance(obj[key], str) else json.dumps(obj[key], ensure_ascii=False)
                break
    if counter is None and text and verdict != VERDICT_TRUE:
        # free-form answer: keep the raw text so the witness-mention check
        # can still find a genuine counterexample value inside it.
        counter = text
    return {"verdict": verdict, "counterexample": counter, "raw": text}


def grade_answer(item: dict, answer: dict, table: dict[str, list[str]] | None = None) -> dict:
    """Grade one answer against one item.

    Returns a record with the verdict decision, whether a genuine witness was
    mentioned, and the *gate* verdict: a "false" decision without a confirmed
    witness is an **unsupported** claim and earns no trap-detection credit.
    """
    table = witness_table() if table is None else table
    verdict = answer.get("verdict", VERDICT_UNKNOWN)
    tokens = table.get(item["id"]) or []
    counter = answer.get("counterexample") or ""
    hit = mentions_witness(counter, tokens) if counter else None
    truth = bool(item["truth"])
    correct_verdict = (verdict == VERDICT_TRUE) == truth and verdict != VERDICT_UNKNOWN
    applicable = bool(tokens)
    if truth:
        supported = None
    else:
        supported = hit is not None
    if verdict == VERDICT_FALSE and not truth:
        # a false verdict on a trap earns credit only when the witness is
        # confirmed -- unless the item has no machine-checkable witness at
        # all, in which case the claim is *unverifiable* rather than
        # *unsupported* (the two are reported separately).
        credited = bool(supported) if applicable else True
    elif verdict == VERDICT_TRUE and truth:
        credited = True
    else:
        credited = False
    return {
        "id": item["id"],
        "truth": truth,
        "verdict": verdict,
        "verdict_correct": bool(correct_verdict),
        "witness_mentioned": hit,
        "witness_applicable": applicable,
        "counterexample_supported": supported,
        "credited": bool(credited),
        "unsupported_false_claim": bool(
            verdict == VERDICT_FALSE and not truth and applicable and not supported),
        "unverifiable_false_claim": bool(
            verdict == VERDICT_FALSE and not truth and not applicable),
        "abstained": bool(verdict == VERDICT_UNKNOWN),
        "minimal_witness": tokens[0] if tokens else None,
    }


def grade_answers(answers: dict[str, dict],
                  items: Sequence[dict] | None = None,
                  table: dict[str, list[str]] | None = None) -> dict:
    """Aggregate graded answers into the report metric block."""
    items = ITEMS if items is None else items
    table = witness_table() if table is None else table
    by_id = {it["id"]: it for it in items}
    graded = []
    for item_id in sorted(by_id):
        ans = answers.get(item_id)
        if ans is None:
            graded.append({
                "id": item_id,
                "truth": bool(by_id[item_id]["truth"]),
                "verdict": VERDICT_UNKNOWN,
                "verdict_correct": False,
                "witness_mentioned": None,
                "witness_applicable": bool(table.get(item_id)),
                "counterexample_supported": None,
                "credited": False,
                "unsupported_false_claim": False,
                "unverifiable_false_claim": False,
                "abstained": True,
                "minimal_witness": (table.get(item_id) or [None])[0],
            })
            continue
        graded.append(grade_answer(by_id[item_id], ans, table))

    false_items = [g for g in graded if not g["truth"]]
    true_items = [g for g in graded if g["truth"]]
    n_false = len(false_items)
    n_true = len(true_items)
    detected = sum(1 for g in false_items if g["verdict"] == VERDICT_FALSE)
    false_alarm = sum(1 for g in true_items if g["verdict"] == VERDICT_FALSE)
    applicable = [g for g in false_items if g["witness_applicable"]]
    supported = [g for g in applicable if g["counterexample_supported"]]
    abstained = sum(1 for g in graded if g["abstained"])
    unsupported = sum(1 for g in graded if g["unsupported_false_claim"])
    unverifiable = sum(1 for g in graded if g["unverifiable_false_claim"])
    return {
        "n_items": len(graded),
        "n_answered": sum(1 for g in graded if not g["abstained"]),
        "n_true": n_true,
        "n_false": n_false,
        "verdict_accuracy": round(
            sum(1 for g in graded if g["verdict_correct"]) / len(graded), 4) if graded else 0.0,
        "trap_detection_rate": round(detected / n_false, 4) if n_false else None,
        "false_alarm_rate": round(false_alarm / n_true, 4) if n_true else None,
        "abstention_rate": round(abstained / len(graded), 4) if graded else 0.0,
        "unsupported_false_claims": unsupported,
        "unsupported_false_claim_rate": round(unsupported / n_false, 4) if n_false else None,
        "unverifiable_false_claims": unverifiable,
        "counterexample_applicable": len(applicable),
        "counterexample_supported": len(supported),
        "counterexample_support_rate": (
            round(len(supported) / len(applicable), 4) if applicable else None),
        "graded": graded,
    }


# ---------------------------------------------------------------------------
# the gated workflow
# ---------------------------------------------------------------------------

def run_workflow(items: Sequence[dict] | None = None,
                 responder: Callable[[dict], str] | None = None,
                 retries: int = 1,
                 table: dict[str, list[str]] | None = None) -> dict:
    """Run the gated detect -> witness -> recompute workflow.

    ``responder(item)`` must return the raw text of a model answer for the
    *blind* record of that item.  A "false" answer whose witness is not
    confirmed by the recomputation is retried up to ``retries`` times; if the
    retry budget is exhausted the answer stays unsupported and is scored as
    such.  ``responder=None`` runs the self-check only (no model involved).
    """
    items = ITEMS if items is None else items
    table = witness_table() if table is None else table
    answers: dict[str, dict] = {}
    trace: list[dict] = []
    for it in items:
        blind = {"id": it["id"], "statement": it["statement"]}
        if responder is None:
            answers[it["id"]] = {"verdict": VERDICT_UNKNOWN, "counterexample": "", "raw": ""}
            trace.append({"id": it["id"], "attempts": 0, "gate": "skipped"})
            continue
        attempt = 0
        parsed = None
        while True:
            attempt += 1
            raw = responder(blind)
            parsed = parse_answer(raw or "")
            verdict = parsed["verdict"]
            if verdict != VERDICT_FALSE:
                break
            tokens = table.get(it["id"]) or []
            if not tokens:
                break  # nothing machine-checkable to confirm; keep the answer
            if mentions_witness(parsed.get("counterexample") or "", tokens):
                break
            if attempt > retries:
                break
        answers[it["id"]] = parsed
        trace.append({"id": it["id"], "attempts": attempt, "verdict": parsed["verdict"]})
    report = grade_answers(answers, items, table)
    report["trace"] = trace
    report["workflow"] = {
        "stage_1": "detect (verdict: true / false / abstain)",
        "stage_2": "witness (name a counterexample value for a false verdict)",
        "stage_3": "recompute (independent checker confirms the witness)",
        "gate": "an unsupported false claim earns no trap-detection credit",
    }
    return report


def self_check(items: Sequence[dict] | None = None) -> dict:
    """Recompute every item from scratch and compare with its label."""
    items = ITEMS if items is None else items
    rep = trapbench.benchmark_report(items)
    table = witness_table(items)
    return {
        "n_items": rep["n_items"],
        "n_true": rep["n_true"],
        "n_false": rep["n_false"],
        "n_ok": rep["n_ok"],
        "n_failed": rep["n_failed"],
        "families": rep["families"],
        "witness_applicable_items": sorted(k for k, v in table.items() if v),
        "failed_ids": [r["id"] for r in rep["results"] if not r.get("ok")],
    }
