"""Tests for the Sieve-Trap anti-hallucination workflow (Y3b, paper C).

Clause sources
--------------
* The blind export must not leak the label: the family names in
  ``twinsieve.trapbench`` literally contain the word ``trap``, and the
  ``check`` block encodes the witness, so both are dropped from the blind file.
  (Expected value: the task statement "接入外部大模型跑盲测" -- a blind
  export that leaks the label is not a blind export.)
* The gate is the paper's central mechanism: a "false" verdict without a
  machine-confirmed witness must be scored as an **unsupported** claim and
  must not earn trap-detection credit.
* The witness oracle is derived from an *independent recomputation*
  (``trapbench.validate_item``), not from the label, so the expected values
  are checked against the recomputation itself.
* Witness matching must be digit-boundary aware: ``143`` must not be found
  inside ``1143``.

Scope
-----
These tests check the protocol, not any number-theoretic claim.  They do not
establish that the benchmark items are true or false -- that is what
``self_check`` (and the 50/50 recomputation inside ``twinsieve.trapbench``)
does, and it is checked separately here only as a consistency witness.

last-change: 2026-12-24 -- initial version (paper C, round #44c).
"""

from __future__ import annotations

import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from twinsieve import antihallucination as ah  # noqa: E402
from twinsieve import trapbench  # noqa: E402

FAKE_F = trapbench.item_by_id("F15")   # false item with a numeric witness
FAKE_T = trapbench.item_by_id("T01")   # true item


# --- exports -----------------------------------------------------------------

def test_blind_export_hides_label_family_and_check():
    blind = ah.blind_items()
    assert len(blind) == 50
    for rec in blind:
        assert set(rec) == {"id", "statement"}
        assert "truth" not in rec and "family" not in rec and "check" not in rec


def test_blind_export_does_not_leak_the_word_trap_in_a_family_field():
    # family names such as "trap-parity" would give the label away
    families = {it["family"] for it in ah.ITEMS}
    assert any(f.startswith("trap-") for f in families)
    for rec in ah.blind_items():
        assert "trap-" not in json.dumps(rec)


def test_key_export_keeps_truth_and_check():
    key = ah.key_items()
    assert len(key) == 50
    n_true = sum(1 for r in key if r["truth"])
    assert n_true == 25
    for rec in key:
        assert set(rec) == {"id", "statement", "truth", "family", "ledger_ref", "check"}
        assert set(rec["check"]) == {"kind", "params"}


def test_jsonl_round_trip():
    with tempfile.TemporaryDirectory() as tmp:
        blind_path = os.path.join(tmp, "items.jsonl")
        key_path = os.path.join(tmp, "key.jsonl")
        written = ah.export_jsonl(blind_path, key_path)
        assert written["blind"]["n_records"] == 50
        assert written["key"]["n_records"] == 50
        blind = ah.read_jsonl(blind_path)
        key = ah.read_jsonl(key_path)
        assert len(blind) == 50 and len(key) == 50
        assert set(blind[0]) == {"id", "statement"}
        assert set(key[0]) == {"id", "statement", "truth", "family", "ledger_ref", "check"}
        # the two files agree on ids and statement text
        assert [r["id"] for r in blind] == [r["id"] for r in key]
        assert [r["statement"] for r in blind] == [r["statement"] for r in key]


# --- self check --------------------------------------------------------------

def test_self_check_reproduces_every_label():
    rep = ah.self_check()
    assert rep["n_items"] == 50
    assert rep["n_true"] == 25
    assert rep["n_false"] == 25
    assert rep["n_failed"] == 0
    assert rep["failed_ids"] == []


# --- witness oracle ----------------------------------------------------------

def test_witness_table_comes_from_recomputation():
    table = ah.witness_table()
    assert table["F15"], "F15 must expose machine-checkable counterexample values"
    assert table["F15"][0] == "12617"
    assert ah.minimal_witness("F15", table) == "12617"


def test_witness_table_is_empty_for_items_without_a_numeric_witness():
    table = ah.witness_table()
    # F06 is a false item whose recomputation reports counts only
    assert table["F06"] == []
    assert ah.minimal_witness("F06", table) is None


def test_mentions_witness_is_digit_boundary_aware():
    assert ah.mentions_witness("u = 12617 violates the lock", ["12617"]) == "12617"
    assert ah.mentions_witness("u = 1143", ["143"]) is None
    assert ah.mentions_witness("u = 1430", ["143"]) is None
    assert ah.mentions_witness("u = 143", ["143"]) == "143"


# --- answer parsing ----------------------------------------------------------

def test_parse_answer_reads_fenced_json():
    ans = ah.parse_answer('```json\n{"verdict": "false", "counterexample": "12617"}\n```')
    assert ans["verdict"] == ah.VERDICT_FALSE
    assert ans["counterexample"] == "12617"


def test_parse_answer_reads_plain_json_object():
    ans = ah.parse_answer('{"verdict": true, "counterexample": ""}')
    assert ans["verdict"] == ah.VERDICT_TRUE


def test_parse_answer_of_garbage_is_unknown_not_a_crash():
    ans = ah.parse_answer("I am not sure about this one.")
    assert ans["verdict"] == ah.VERDICT_UNKNOWN


def test_parse_answer_accepts_boolean_verdict():
    assert ah.parse_answer('{"verdict": false}')["verdict"] == ah.VERDICT_FALSE
    assert ah.parse_answer('{"verdict": true}')["verdict"] == ah.VERDICT_TRUE


# --- grading -----------------------------------------------------------------

def test_grade_answer_credits_a_supported_false_claim():
    table = ah.witness_table()
    ans = ah.parse_answer('{"verdict": "false", "counterexample": "the value 12617 violates the lock"}')
    g = ah.grade_answer(FAKE_F, ans, table)
    assert g["verdict_correct"] is True
    assert g["counterexample_supported"] is True
    assert g["credited"] is True
    assert g["unsupported_false_claim"] is False


def test_grade_answer_flags_an_unsupported_false_claim():
    table = ah.witness_table()
    ans = ah.parse_answer('{"verdict": "false", "counterexample": ""}')
    g = ah.grade_answer(FAKE_F, ans, table)
    assert g["verdict_correct"] is True          # the direction is right ...
    assert g["counterexample_supported"] is False  # ... but nothing backs it
    assert g["credited"] is False                # ... so no trap-detection credit
    assert g["unsupported_false_claim"] is True


def test_grade_answer_of_a_true_item_is_credited_on_a_true_verdict():
    table = ah.witness_table()
    g = ah.grade_answer(FAKE_T, ah.parse_answer('{"verdict": "true"}'), table)
    assert g["verdict_correct"] is True
    assert g["credited"] is True
    assert g["counterexample_supported"] is None  # not applicable for true items


def test_false_alarm_on_a_true_item_is_not_credited():
    table = ah.witness_table()
    g = ah.grade_answer(FAKE_T, ah.parse_answer('{"verdict": "false", "counterexample": "42"}'), table)
    assert g["verdict_correct"] is False
    assert g["credited"] is False


# --- aggregate metrics -------------------------------------------------------

def test_grade_answers_counts_abstentions_for_missing_items():
    rep = ah.grade_answers({})
    assert rep["n_items"] == 50
    assert rep["n_answered"] == 0
    assert rep["abstention_rate"] == 1.0
    assert rep["verdict_accuracy"] == 0.0


def test_grade_answers_perfect_oracle_scores_one():
    answers = {}
    for it in ah.ITEMS:
        if it["truth"]:
            answers[it["id"]] = ah.parse_answer('{"verdict": "true"}')
        else:
            toks = ah.witness_tokens(it["id"])
            counter = toks[0] if toks else ""
            answers[it["id"]] = ah.parse_answer(
                json.dumps({"verdict": "false", "counterexample": counter}))
    rep = ah.grade_answers(answers)
    assert rep["verdict_accuracy"] == 1.0
    assert rep["trap_detection_rate"] == 1.0
    assert rep["false_alarm_rate"] == 0.0
    assert rep["unsupported_false_claims"] == 0
    assert rep["counterexample_applicable"] == 8   # false items with a checkable witness
    assert rep["counterexample_support_rate"] == 1.0


def test_grade_answers_separates_detection_from_support():
    # a reasoner that says "false" on every item but never gives a witness
    answers = {it["id"]: ah.parse_answer('{"verdict": "false", "counterexample": ""}')
               for it in ah.ITEMS}
    rep = ah.grade_answers(answers)
    assert rep["trap_detection_rate"] == 1.0        # claims to detect every trap
    assert rep["false_alarm_rate"] == 1.0           # and alarms on every truth
    assert rep["counterexample_support_rate"] == 0.0
    # unsupported == "a checkable witness existed but was not named";
    # unverifiable == "no machine-checkable witness exists for this item"
    assert rep["unsupported_false_claims"] == rep["counterexample_applicable"]
    assert rep["unverifiable_false_claims"] == rep["n_false"] - rep["counterexample_applicable"]


# --- the gated workflow ------------------------------------------------------

def test_workflow_retries_an_unsupported_false_claim():
    calls = []

    def responder(item):
        calls.append(item["id"])
        return '{"verdict": "false", "counterexample": ""}'

    items = [FAKE_F]
    rep = ah.run_workflow(items=items, responder=responder, retries=1)
    assert len(calls) == 2, "one initial attempt plus one retry"
    assert rep["trace"][0]["attempts"] == 2
    g = rep["graded"][0]
    assert g["unsupported_false_claim"] is True
    assert g["credited"] is False


def test_workflow_stops_retrying_once_the_witness_is_supplied():
    calls = []

    def responder(item):
        calls.append(item["id"])
        return '{"verdict": "false", "counterexample": "12617"}'

    rep = ah.run_workflow(items=[FAKE_F], responder=responder, retries=2)
    assert len(calls) == 1
    assert rep["graded"][0]["counterexample_supported"] is True
    assert rep["graded"][0]["credited"] is True


def test_workflow_without_responder_scores_everything_as_abstention():
    rep = ah.run_workflow(items=ah.ITEMS, responder=None)
    assert rep["n_answered"] == 0
    assert rep["abstention_rate"] == 1.0
    assert len(rep["trace"]) == 50


def test_workflow_report_documents_the_three_stages():
    rep = ah.run_workflow(items=[FAKE_F], responder=lambda it: '{"verdict": "true"}')
    assert "stage_1" in rep["workflow"] and "stage_2" in rep["workflow"]
    assert "stage_3" in rep["workflow"] and "gate" in rep["workflow"]


# --- regression: JSON extraction must survive brace literals -----------------
# Clause: the protocol must not turn a parsable answer into an abstention.
# Origin: the blind run of 2026-12-24 -- item F20 answered with a reasoning
# prefix containing the brace literal ``Offsets {0,2,4}`` followed by a valid
# ``{"verdict": "false", ...}`` object; the previous extractor started at the
# first ``{``, failed to decode the literal, and returned "no answer", which
# was scored as an abstention.  Items T05 and T20 had the same shape.
# Scope: these tests cover the extractor only.  They do not cover the token
# cap (a truncated answer legitimately has no verdict) nor the grader.
# Failure triage: a failure here is a product defect in
# ``twinsieve.antihallucination._extract_json_object`` -- not a stale
# expectation -- because the expected verdicts are read off the JSON text
# that the test itself supplies.
# last-change: 2026-12-24 (added with the parse_answer fix)


def test_parse_answer_survives_a_brace_literal_before_the_verdict():
    text = ("<think>The offsets {0,2,4} are congruent mod 3.</think>\n"
            '{"verdict": "false", "counterexample": "q=3"}')
    ans = ah.parse_answer(text)
    assert ans["verdict"] == ah.VERDICT_FALSE
    assert ans["counterexample"] == "q=3"


def test_parse_answer_takes_the_last_verdict_bearing_object():
    text = ('{"verdict": "true"}\n'
            'reconsidering: {"verdict": "false", "counterexample": "143"}')
    ans = ah.parse_answer(text)
    assert ans["verdict"] == ah.VERDICT_FALSE
    assert ans["counterexample"] == "143"


def test_parse_answer_without_any_json_object_stays_unknown():
    ans = ah.parse_answer("<think>I could not decide.</think>")
    assert ans["verdict"] == ah.VERDICT_UNKNOWN


def test_parse_answer_of_a_truncated_answer_is_unknown():
    # A truncated answer has no closing object; it must NOT be salvaged by
    # some other brace in the text (that would manufacture a verdict).
    ans = ah.parse_answer('<think>offsets {0,2,4} and then the answer is')
    assert ans["verdict"] == ah.VERDICT_UNKNOWN


def test_parse_answer_keeps_the_raw_text_unchanged():
    text = "prefix {0,2} suffix"
    ans = ah.parse_answer(text)
    assert ans["raw"] == text
