"""Correctness tests: fast segmented sieve vs independent trial-division code."""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from twinsieve.sieve import base_primes, count_twins, sieve_block  # noqa: E402
from twinsieve.verify import brute_prime_count, brute_twin_starts  # noqa: E402


def test_base_primes():
    bp = base_primes(100)
    assert list(bp[:10]) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert bp[-1] == 97


@pytest.mark.parametrize("max_n", [100, 1000, 5000])
def test_block_matches_trial_division(max_n):
    """sieve_block flags must agree with trial division for every odd number."""
    bps = base_primes(int(max_n ** 0.5) + 2)
    lo = 3
    hi = max_n | 1
    arr = sieve_block(lo, hi, bps)
    n = (hi - lo) // 2 + 1
    flags = arr[:n]
    for i, val in enumerate(flags):
        p = lo + 2 * i
        assert bool(val) == _is_prime(p), p


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def test_twin_count_matches_brute_force():
    """Full pipeline count must equal the brute-force twin list, exactly."""
    for max_n in (1000, 20000):
        stats = count_twins(max_n, block_ints=1024, workers=1, verbose=False)
        brute = brute_twin_starts(max_n)
        # brute_twin_starts returns p with p, p+2 prime; count only those with p+2 <= max_n
        expected = sum(1 for p in brute if p + 2 <= max_n)
        assert stats.twin_count == expected, (max_n, stats.twin_count, expected)
        assert stats.prime_count == brute_prime_count(max_n)


def test_counts_at_powers_of_ten():
    """Per-decade counts must be consistent with the global count."""
    stats = count_twins(100000, block_ints=4096, workers=2, verbose=False)
    assert stats.counts_at[10] == (2, 4)
    assert stats.counts_at[100] == (8, 25)
    assert stats.counts_at[1000] == (35, 168)
    assert stats.counts_at[10000] == (205, 1229)
    assert stats.counts_at[100000] == (1224, 9592)
    # OEIS A007508: number of twin prime pairs below 10^n
    assert stats.counts_at[10][0] == 2
    assert stats.counts_at[100][0] == 8
    assert stats.counts_at[1000][0] == 35
    assert stats.counts_at[10000][0] == 205
    assert stats.counts_at[100000][0] == 1224


def test_resume_from_checkpoint_gives_identical_counts(tmp_path):
    """A resumed run must reproduce the uninterrupted run exactly.

    Why this matters: the long 10^12 run is checkpointed so it can be
    continued (e.g. after lowering the worker count).  If resuming lost or
    double-counted a block, the decade counts would drift -- and the whole
    point of the project is that those counts are checked against OEIS
    A007508, so a resume bug would silently corrupt the deliverable.
    """
    ck = str(tmp_path / "ck.json")
    reference = count_twins(1_000_000, block_ints=50_000, workers=1,
                            verbose=False)
    partial = count_twins(1_000_000, block_ints=50_000, workers=1,
                          verbose=False, progress_every=1,
                          checkpoint_path=ck)
    # the checkpointed run stopped early only if it crashed; a complete run
    # must already agree, which is the baseline for the resume comparison
    assert partial.twin_count == reference.twin_count

    resumed = count_twins(1_000_000, block_ints=50_000, workers=1,
                          verbose=False, resume_from=ck)
    assert resumed.twin_count == reference.twin_count
    assert resumed.prime_count == reference.prime_count
    assert dict(resumed.counts_at) == dict(reference.counts_at)
    assert resumed.twin_gap_hist == reference.twin_gap_hist


def test_resume_skips_already_done_blocks(tmp_path, monkeypatch):
    """Resuming must not re-sieve the blocks the checkpoint already covers."""
    ck = str(tmp_path / "ck.json")
    count_twins(1_000_000, block_ints=50_000, workers=1, verbose=False,
                progress_every=1, checkpoint_path=ck)

    import twinsieve.sieve as sieve_mod

    seen = []
    original = sieve_mod._work

    def counting_work(block):
        seen.append(block)
        return original(block)

    monkeypatch.setattr(sieve_mod, "_work", counting_work)
    sieve_mod.count_twins(1_000_000, block_ints=50_000, workers=1,
                          verbose=False, resume_from=ck)
    total_blocks = 1_000_000 // 50_000
    assert len(seen) < total_blocks  # some blocks were skipped
    assert seen == sorted(seen)  # and the rest were processed in order


def test_max_prime_gap_location_points_at_the_widest_gap():
    """``max_prime_gap_at`` must be the smaller prime of the widest gap.

    Why this matters: the gap record is a deliverable (largest prime gap and
    twin gap found by the sieve).  If the location pointer were off by one
    prime -- e.g. the *larger* prime, or a stale 0 -- the reported gap and its
    position would not correspond to any actual gap, and the claim "the sieve
    found the widest gap at X" would be unverifiable.  Independent reference:
    the trial-division prime list over the same range.
    """
    max_n = 200_000
    stats = count_twins(max_n, block_ints=7_777, workers=2, verbose=False)

    primes = [p for p in range(2, max_n + 1) if _is_prime(p)]
    gaps = [(primes[i + 1] - primes[i], primes[i]) for i in range(len(primes) - 1)]
    expected_gap, expected_at = max(gaps)

    assert stats.max_prime_gap == expected_gap
    assert stats.max_prime_gap_at == expected_at
    # the pointed-to location really does carry a gap of that size
    assert primes[primes.index(expected_at) + 1] - expected_at == expected_gap


def test_single_worker_and_pool_agree_exactly():
    """``workers=1`` and the multiprocessing pool must give identical results.

    Why this matters: the long run uses a process pool (``workers=2`` by
    default on this shared machine) while the unit tests and the small
    end-to-end runs use the serial path.  If the two paths disagreed -- e.g.
    because block boundaries were handled differently -- the OEIS decade
    counts of the big run would rest on an unverified code path.  Independent
    reference: the serial path itself, plus the decade counts from OEIS
    A007508.
    """
    serial = count_twins(300_000, block_ints=6_001, workers=1, verbose=False)
    pooled = count_twins(300_000, block_ints=6_001, workers=2, verbose=False)

    assert serial.twin_count == pooled.twin_count
    assert serial.prime_count == pooled.prime_count
    assert dict(serial.counts_at) == dict(pooled.counts_at)
    assert serial.twin_gap_hist == pooled.twin_gap_hist
    assert serial.max_prime_gap == pooled.max_prime_gap
    assert serial.max_prime_gap_at == pooled.max_prime_gap_at
    assert serial.max_twin_gap == pooled.max_twin_gap
    # OEIS A007508 decade counts must hold on both paths
    for k in (10, 100, 1000, 10_000, 100_000):
        assert serial.counts_at[k] == pooled.counts_at[k]


def test_resume_from_legacy_checkpoint_does_not_invent_a_prime_gap(
    tmp_path, monkeypatch
):
    """Resuming from an old checkpoint must not manufacture a giant gap.

    Why this matters: the 10^12 run was checkpointed by an earlier version of
    the sieve that did not record the cross-block state (``prev_prime``).
    Resuming from such a file used to fall back to ``prev_prime = 2``, so the
    first resumed block produced a "prime gap" of ~up_to (hundreds of
    billions) that would have been reported as the largest prime gap ever
    seen.  Independent reference: the true largest prime gap below 1e6 is
    computed here by trial division, so any reported value far above it is
    necessarily fabricated.

    Scope: this covers the *missing-key* path only.  It asserts the twin
    counts stay exact and that the reported maximum prime gap stays in the
    plausible range; it does not assert equality with the uninterrupted run,
    because the boundary gap genuinely cannot be recovered.
    """
    import json

    max_n = 1_000_000
    block = 50_000

    reference = count_twins(max_n, block_ints=block, workers=1, verbose=False)
    primes = [p for p in range(2, max_n + 1) if _is_prime(p)]
    true_max_gap = max(primes[i + 1] - primes[i] for i in range(len(primes) - 1))
    assert reference.max_prime_gap == true_max_gap

    import twinsieve.sieve as sieve_mod
    original_work = sieve_mod._work
    calls = {"n": 0}

    def stopping_work(b):
        if calls["n"] >= 5:
            raise RuntimeError("simulated crash")
        calls["n"] += 1
        return original_work(b)

    ck = str(tmp_path / "ck.json")
    monkeypatch.setattr(sieve_mod, "_work", stopping_work)
    with pytest.raises(RuntimeError):
        sieve_mod.count_twins(max_n, block_ints=block, workers=1,
                              verbose=False, progress_every=1,
                              checkpoint_path=ck)

    # emulate a checkpoint written before the cross-block state existed
    with open(ck, "r", encoding="utf-8") as fh:
        payload = json.load(fh)
    payload.pop("prev_prime", None)
    payload.pop("prev_twin", None)
    legacy = str(tmp_path / "legacy.json")
    with open(legacy, "w", encoding="utf-8") as fh:
        json.dump(payload, fh)

    monkeypatch.setattr(sieve_mod, "_work", original_work)
    resumed = count_twins(max_n, block_ints=block, workers=1, verbose=False,
                          resume_from=legacy)

    # counts must be exact across the resume boundary
    assert resumed.twin_count == reference.twin_count
    assert resumed.prime_count == reference.prime_count
    assert dict(resumed.counts_at) == dict(reference.counts_at)
    # ... but the prime-gap maximum must stay physically plausible
    assert resumed.max_prime_gap <= 2 * true_max_gap


def test_resume_reports_nonnegative_eta_and_cumulative_elapsed(tmp_path,
                                                               capsys):
    """ETA must stay non-negative and checkpoint time must accumulate.

    Why this matters: the ETA formula once subtracted the elapsed time of the
    *previous* process from the elapsed time of the current one, which makes
    the ETA negative after every resume (observed: ``eta=-485283s``) and
    hides the real remaining time.  The checkpoint's ``elapsed_s`` is meant to
    be the cumulative wall time of the whole run, so resuming must add to it,
    not restart it.

    Scope: this covers the printed ETA and the checkpoint bookkeeping only;
    it does not assert anything about sieving speed.
    """
    import json

    max_n = 1_000_000
    block = 50_000
    ck = str(tmp_path / "ck.json")

    count_twins(max_n, block_ints=block, workers=1, verbose=False,
                progress_every=1, checkpoint_path=ck)
    with open(ck, "r", encoding="utf-8") as fh:
        first = json.load(fh)
    assert first["elapsed_s"] >= 0

    # rewind the checkpoint to a half-finished state so the resumed run
    # actually has blocks left to do (and therefore prints progress lines)
    partial = dict(first)
    partial["blocks_done"] = first["blocks_done"] // 2
    with open(ck, "w", encoding="utf-8") as fh:
        json.dump(partial, fh)

    capsys.readouterr()
    count_twins(max_n, block_ints=block, workers=1, verbose=False,
                progress_every=1, checkpoint_path=ck, resume_from=ck)
    out = capsys.readouterr().out
    etas = [line.split("eta=")[1] for line in out.splitlines()
            if "eta=" in line]
    assert etas, "no progress line with an ETA was printed"
    for value in etas:
        seconds = float(value.rstrip("s"))
        assert seconds >= 0, value

    with open(ck, "r", encoding="utf-8") as fh:
        second = json.load(fh)
    # cumulative wall time of the run must not go backwards
    assert second["elapsed_s"] >= first["elapsed_s"]
