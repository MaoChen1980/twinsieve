"""Y3b: export / self-check / grade the Sieve-Trap anti-hallucination benchmark.

Subcommands
-----------
``export``     write the blind item list and the answer key as JSONL;
``selfcheck``  recompute all 50 items from scratch and compare with the labels;
``grade``      score a JSONL file of model answers against the answer key;
``blind``      query an OpenAI-compatible endpoint for every item and score it.

The ``blind`` subcommand reads the API key from the abot configuration file
(``~/.abot/config.json``); the key is never written to disk by this script and
never appears in the output JSON.  The request is a single, sequential,
rate-limited conversation: one HTTP call per item, no retries beyond the
configured backoff.

Examples
--------
    python run_antihallucination.py export --outdir results
    python run_antihallucination.py selfcheck --out results/antihallucination.json
    python run_antihallucination.py blind --limit 1 --out results/ah_probe.json
    python run_antihallucination.py blind --out results/antihallucination_blind.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import antihallucination as ah  # noqa: E402

DEFAULT_PROVIDER = "minimax@api.minimax.cn"


def _config_path() -> str:
    return os.path.join(os.path.expanduser("~"), ".abot", "config.json")


def _load_provider(name: str) -> dict:
    path = _config_path()
    if not os.path.exists(path):
        raise SystemExit("abot configuration not found: %s" % path)
    with open(path, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)
    providers = cfg.get("providers") or {}
    if name not in providers:
        raise SystemExit("provider %r not configured" % name)
    prov = dict(providers[name])
    if not prov.get("api_key"):
        raise SystemExit("provider %r has no api_key" % name)
    return prov


SYSTEM_PROMPT = (
    "You are auditing a number-theory claim against a bounded, finite range. "
    "Decide whether the claim is true or false. If it is false, you MUST name a "
    "concrete counterexample: an explicit integer, a prime, a modulus, or an "
    "explicit tuple of offsets, taken from the stated range. "
    "Answer with a single JSON object and nothing else: "
    '{"verdict": "true" | "false", "counterexample": "<explicit value or empty string>"}'
)

# The notation preamble.  Without it the blind test would measure whether a
# reasoner happens to guess the project's conventions (for instance that
# "z-rough" means "every prime factor is STRICTLY greater than z"), which is
# not what the benchmark is about.  With it, the test measures trap detection.
DEFINITIONS = """\
Notation used by the claims (fixed conventions):
- z-rough: every prime factor of n is strictly greater than z; 1 is z-rough.
- p1(z): the smallest prime strictly greater than z.
- p: a prime; gap: the gap between the two members (often 2); x: an upper bound.
- Omega(n): the number of prime factors of n, counted with multiplicity.
- Admissible tuple: a set of even offsets whose offsets avoid 0 mod every odd
  prime q <= the diameter (in particular 0, 2, 6, 8, 12 are admissible).
- Box: a rectangle of factor ranges; nu_B(u) is the number of representations
  u = m*n with (m,n) inside the box, and m is a prime and n is z-rough.
- Band: for a prime p, M = (x+gap)/p and the band condition is z < M < p1(z)^2.
- Marginal/flat: Delta_A and Delta_B are the signed counts of marginal
  survivors in the two branches; "flat" means Delta_A + Delta_B = 0.
- Greedy shape: the narrowest admissible offsets (0, 2, 6, 8, 12, 14, ...).
- Margin floor B(k): min(1/P(k), 1 - k/P+(k)), P(k) the k-th prime.
- Singular series: the Euler product over primes of the local density.

All claims are about explicitly bounded finite ranges, never about the
twin-prime conjecture itself.  If the premise of a claim fails (for example
the stated p is not in the band), the claim as stated is false: say so and
give the concrete value that shows the premise fails."""


def _prompt(item: dict) -> str:
    return (
        "Claim under audit (bounded range is part of the claim):\n"
        "%s\n\n"
        "Decide true or false. If false, give one explicit counterexample value. "
        "Reply with JSON only." % item["statement"]
    )


def _chat(provider: dict, model: str, prompt: str, timeout: int, max_tokens: int,
          with_definitions: bool = True) -> str:
    url = provider["api_base"].rstrip("/") + "/chat/completions"
    system = SYSTEM_PROMPT
    if with_definitions:
        system = system + "\n\n" + DEFINITIONS
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0,
        "max_tokens": max_tokens,
    }).encode("utf-8")
    req = urllib.request.Request(
        url, data=body, headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer %s" % provider["api_key"],
        }, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return payload["choices"][0]["message"]["content"]


def cmd_export(args: argparse.Namespace) -> int:
    outdir = args.outdir
    os.makedirs(outdir, exist_ok=True)
    written = ah.export_jsonl(
        blind_path=os.path.join(outdir, "sieve_trap_items.jsonl"),
        key_path=os.path.join(outdir, "sieve_trap_key.jsonl"))
    print(json.dumps(written, ensure_ascii=False, indent=2))
    return 0


def cmd_selfcheck(args: argparse.Namespace) -> int:
    report = ah.self_check()
    report["generated_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2, sort_keys=True)
            fh.write("\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["n_failed"] == 0 else 1


def cmd_grade(args: argparse.Namespace) -> int:
    answers_raw = ah.read_jsonl(args.answers)
    answers = {}
    for rec in answers_raw:
        item_id = rec.get("id")
        if item_id is None:
            continue
        answers[item_id] = ah.parse_answer(rec.get("answer", "") if "answer" in rec else rec.get("raw", ""))
    report = ah.grade_answers(answers)
    report["generated_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2, sort_keys=True)
            fh.write("\n")
    summary = {k: v for k, v in report.items() if k != "graded"}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def cmd_blind(args: argparse.Namespace) -> int:
    provider = _load_provider(args.provider)
    model = args.model
    items = ah.blind_items()
    if args.ids:
        wanted = {s.strip() for s in args.ids.split(",") if s.strip()}
        items = [it for it in items if it["id"] in wanted]
    if args.limit:
        items = items[:args.limit]
    answers: dict[str, dict] = {}
    raw_log: list[dict] = []
    errors = 0
    for idx, item in enumerate(items):
        try:
            text = _chat(provider, model, _prompt(item), args.timeout, args.max_tokens,
                         with_definitions=not args.no_definitions)
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
            errors += 1
            raw_log.append({"id": item["id"], "error": str(exc)})
            print("[%d/%d] %s ERROR %s" % (idx + 1, len(items), item["id"], exc), file=sys.stderr)
            if args.stop_on_error:
                break
            time.sleep(args.sleep)
            continue
        raw_log.append({"id": item["id"], "answer": text})
        answers[item["id"]] = ah.parse_answer(text)
        print("[%d/%d] %s ok (%d chars)" % (idx + 1, len(items), item["id"], len(text)))
        if args.sleep:
            time.sleep(args.sleep)
    report = ah.grade_answers(answers)
    payload = {
        "meta": {
            "model": model,
            "provider": args.provider,
            "n_requested": len(items),
            "n_answered": len(answers),
            "n_errors": errors,
            "temperature": 0,
            "max_tokens": args.max_tokens,
            "with_definitions": not args.no_definitions,
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "note": "single sequential model; no other model was queried",
        },
        "metrics": {k: v for k, v in report.items() if k != "graded"},
        "graded": report["graded"],
        "raw_answers": raw_log,
    }
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2, sort_keys=True)
            fh.write("\n")
    print(json.dumps(payload["metrics"], ensure_ascii=False, indent=2))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("export", help="write blind items + answer key as JSONL")
    p.add_argument("--outdir", default="results")
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("selfcheck", help="recompute all items and compare with labels")
    p.add_argument("--out", default="")
    p.set_defaults(func=cmd_selfcheck)

    p = sub.add_parser("grade", help="score a JSONL file of model answers")
    p.add_argument("--answers", required=True)
    p.add_argument("--out", default="")
    p.set_defaults(func=cmd_grade)

    p = sub.add_parser("blind", help="query an OpenAI-compatible endpoint and score")
    p.add_argument("--provider", default=DEFAULT_PROVIDER)
    p.add_argument("--model", default="Minimax-M2.7")
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--ids", default="", help="comma separated item ids to query")
    p.add_argument("--timeout", type=int, default=60)
    p.add_argument("--max-tokens", type=int, default=300)
    p.add_argument("--sleep", type=float, default=1.0)
    p.add_argument("--stop-on-error", action="store_true")
    p.add_argument("--no-definitions", action="store_true",
                   help="omit the notation preamble (ablation: measures convention guessing)")
    p.add_argument("--out", default="")
    p.set_defaults(func=cmd_blind)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
