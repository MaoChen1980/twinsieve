"""Exact twin-prime counting via an odd-only segmented sieve.

Everything here is *exact* (no heuristics): the sieve marks every composite, so
the surviving odd numbers are exactly the primes, and a twin pair is exactly
two surviving odd numbers differing by 2.

Design notes
------------
* Only odd numbers are stored.  The odd number ``lo + 2*i`` lives at index ``i``.
* A block covers odd numbers ``[lo, hi]`` (both odd).  To detect a pair whose
  smaller member is the last odd of the block we sieve one extra odd (``hi+2``)
  but only *count* pairs whose smaller member is <= hi.  Each pair is therefore
  counted exactly once, by its smaller member.
* Blocks never cross a power of ten, so the running count can be reported at
  x = 10^k in the same pass (OEIS A007508 convention: pairs (p, p+2) with
  p + 2 <= 10^k; for k >= 1 this coincides with "p < 10^k" since 10^k - 1 is
  divisible by 9 and hence never prime).
* Workers return compact aggregates (counts, extremal gaps, a log-bucketed gap
  histogram) instead of full prime/twin lists, so memory stays flat no matter
  how large x gets.
"""

from __future__ import annotations

import math
import os
import time
from dataclasses import dataclass, field

import numpy as np

__all__ = [
    "base_primes",
    "sieve_block",
    "SieveStats",
    "count_twins",
    "GAP_BUCKET_EDGES",
]

# Log-scale bucket edges for twin-gap statistics: bucket i covers gaps in
# [2**(i-1), 2**i).  Bucket 0 holds gap 0, bucket 1 holds gap 1, bucket 2 gap 2.
GAP_BUCKET_EDGES = (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048,
                    4096, 8192, 16384, 32768, 65536, 131072, 262144)

_BPS: np.ndarray | None = None  # base primes, set per worker process


def base_primes(limit: int) -> np.ndarray:
    """All primes <= limit, ascending."""
    if limit < 2:
        return np.zeros(0, dtype=np.int64)
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[0:2] = False
    for p in range(2, int(limit ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p :: p] = False
    return np.flatnonzero(sieve).astype(np.int64)


def sieve_block(lo: int, hi: int, bps: np.ndarray) -> np.ndarray:
    """Primality flags for odd numbers lo, lo+2, ..., hi+2 (inclusive).

    ``lo`` and ``hi`` must be odd, ``hi >= lo``.  The returned array has
    ``(hi - lo)//2 + 2`` entries; index i holds the number ``lo + 2*i``, so the
    last entry is hi+2 (the extra odd needed for boundary pairs).
    """
    if lo % 2 == 0:
        raise ValueError("lo must be odd")
    if hi % 2 == 0:
        raise ValueError("hi must be odd")
    if hi < lo:
        raise ValueError("hi must be >= lo")

    n = (hi - lo) // 2 + 2
    arr = np.ones(n, dtype=bool)
    if lo == 1:
        arr[0] = False  # 1 is not prime

    # only primes with p*p <= hi+2 can divide a composite in range
    k = int(np.searchsorted(bps, int(math.isqrt(hi + 2)) + 1))
    for p in bps[:k]:
        p = int(p)
        if p == 2:
            continue
        pp = p * p
        start = pp if pp > lo else lo
        m = -(-start // p)  # ceil(start / p)
        if m % 2 == 0:
            m += 1  # keep the multiple odd (p is odd)
        n0 = p * m
        if n0 > hi + 2:
            continue
        i0 = (n0 - lo) // 2
        arr[i0::p] = False
    return arr


@dataclass
class SieveStats:
    """Accumulated exact statistics of a sieve run."""

    max_n: int = 0
    twin_count: int = 0  # pairs (p, p+2) with p + 2 <= max_n
    prime_count: int = 0  # pi(max_n)
    counts_at: dict = field(default_factory=dict)  # 10^k -> (pi2, pi)
    max_prime_gap: int = 0
    max_prime_gap_at: int = 0
    max_twin_gap: int = 0  # distance between consecutive twin pairs (smaller members)
    max_twin_gap_at: int = 0
    twin_gap_hist: dict = field(default_factory=dict)  # bucket -> count
    twin_starts: np.ndarray = field(default_factory=lambda: np.zeros(0, dtype=np.int64))
    wall_time_s: float = 0.0
    blocks: int = 0

    def to_json(self) -> dict:
        return {
            "max_n": self.max_n,
            "twin_count": self.twin_count,
            "prime_count": self.prime_count,
            "counts_at": {str(k): v for k, v in sorted(self.counts_at.items())},
            "max_prime_gap": self.max_prime_gap,
            "max_prime_gap_at": self.max_prime_gap_at,
            "max_twin_gap": self.max_twin_gap,
            "max_twin_gap_at": self.max_twin_gap_at,
            "twin_gap_hist": {str(k): v for k, v in sorted(self.twin_gap_hist.items())},
            "wall_time_s": round(self.wall_time_s, 2),
            "blocks": self.blocks,
        }


def _plan_blocks(max_n: int, block_ints: int) -> tuple[list, list]:
    """Blocks as (lo, hi) odd ranges plus the power-of-ten boundaries hit."""
    marks = []
    m = 10
    while m <= max_n:
        marks.append(m)
        m *= 10
    blocks = []
    lo = 3
    mi = 0
    while lo <= max_n:
        nxt = marks[mi] if mi < len(marks) else max_n + 1
        hi = min(lo + block_ints - 1, nxt - 1)
        if hi % 2 == 0:
            hi -= 1
        if hi < lo:
            break
        blocks.append((lo, hi))
        if hi == nxt - 1:
            mi += 1
        lo = hi + 2
    return blocks, marks


def _init_worker(bps: np.ndarray) -> None:
    global _BPS
    _BPS = bps


def _work(rng) -> tuple:
    """Sieve one block and return compact aggregates."""
    lo, hi = rng
    bps = _BPS
    arr = sieve_block(lo, hi, bps)
    n = (hi - lo) // 2 + 1  # odd numbers lo .. hi

    both = np.empty(n, dtype=bool)
    np.bitwise_and(arr[:n], arr[1 : n + 1], out=both)
    twin_idx = np.flatnonzero(both)
    n_twins = int(twin_idx.size)
    first_twin = int(lo + 2 * twin_idx[0]) if n_twins else -1
    last_twin = int(lo + 2 * twin_idx[-1]) if n_twins else -1

    # twin-gap histogram + extremum, computed on the gap sequence
    hist = np.zeros(len(GAP_BUCKET_EDGES) + 1, dtype=np.int64)
    max_gap = 0
    max_gap_at = -1
    if n_twins > 1:
        starts = lo + 2 * twin_idx
        gaps = np.diff(starts)
        b = np.searchsorted(GAP_BUCKET_EDGES, gaps, side="left")
        hist += np.bincount(b, minlength=hist.size)
        j = int(gaps.argmax())
        max_gap = int(gaps[j])
        max_gap_at = int(starts[j + 1])

    # prime gaps
    prime_idx = np.flatnonzero(arr[:n])
    n_primes = int(prime_idx.size)
    first_prime = int(lo + 2 * prime_idx[0]) if n_primes else -1
    last_prime = int(lo + 2 * prime_idx[-1]) if n_primes else -1
    max_pgap = 0
    max_pgap_at = -1
    if n_primes > 1:
        pgaps = 2 * np.diff(prime_idx)
        j = int(pgaps.argmax())
        max_pgap = int(pgaps[j])
        # the smaller prime of the widest gap inside this block
        max_pgap_at = int(lo + 2 * prime_idx[j])

    return (n_primes, n_twins, first_prime, last_prime, max_pgap, max_pgap_at,
            first_twin, last_twin, max_gap, max_gap_at, hist)


def _write_checkpoint(path, max_n, done, total, up_to, cum_twins, cum_primes,
                      stats, hist, elapsed, prev_prime=2, prev_twin=None):
    """Write a resumable JSON snapshot of a running sieve."""
    import json

    payload = {
        "max_n": max_n,
        "blocks_done": done,
        "blocks_total": total,
        "up_to": up_to,
        "twin_count": cum_twins,
        "prime_count": cum_primes,
        "counts_at": {str(k): list(v) for k, v in sorted(stats.counts_at.items())},
        "max_prime_gap": stats.max_prime_gap,
        "max_twin_gap": stats.max_twin_gap,
        "max_twin_gap_at": stats.max_twin_gap_at,
        "twin_gap_hist": {str(i): int(c) for i, c in enumerate(hist) if c},
        "prev_prime": prev_prime,
        "prev_twin": prev_twin,
        "elapsed_s": round(elapsed, 1),
        "complete": False,
    }
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    os.replace(tmp, path)


def _load_checkpoint(path):
    """Read a checkpoint written by :func:`_write_checkpoint`."""
    import json

    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def count_twins(
    max_n: int,
    block_ints: int = 200_000_000,
    workers: int | None = None,
    verbose: bool = True,
    progress_every: int = 0,
    checkpoint_path: str = "",
    resume_from: str = "",
) -> SieveStats:
    """Count twin prime pairs below ``max_n`` exactly.

    (The explicit list of twin pairs is produced by
    :func:`twinsieve.collect.collect_twins`.)
    ``progress_every`` > 0 logs progress every that many blocks; with
    ``checkpoint_path`` set, a JSON snapshot is written at the same cadence so
    a long run leaves usable partial results behind.
    ``resume_from`` points at a checkpoint file: the blocks already covered by
    that snapshot are skipped and its counters, decade counts and gap
    histogram are restored, so a long run can be continued (e.g. after
    lowering the worker count) instead of restarted.  Checkpoints written by
    older versions lack the cross-block ``prev_twin``/``prev_prime`` state;
    resuming from such a file loses the continuity of the *maximum* gap
    across the resume boundary (the counts themselves stay exact).
    """
    import multiprocessing as mp

    t0 = time.time()
    blocks, marks = _plan_blocks(max_n, block_ints)
    bps = base_primes(int(math.isqrt(max_n)) + 2)
    stats = SieveStats(max_n=max_n)
    stats.blocks = len(blocks)
    total_blocks = len(blocks)

    if workers is None:
        workers = max(1, os.cpu_count() or 4)

    # ---- resume state -------------------------------------------------
    resume = None
    skipped = 0
    resume_elapsed = 0.0
    if resume_from:
        resume = _load_checkpoint(resume_from)
        resume_elapsed = float(resume.get("elapsed_s", 0.0))
        if resume.get("complete"):
            if verbose:
                print("[sieve] checkpoint is already complete; nothing to do",
                      flush=True)
        skipped = int(resume.get("blocks_done", 0))
        stats.counts_at = {
            int(k): tuple(v) for k, v in resume.get("counts_at", {}).items()
        }
        stats.max_prime_gap = int(resume.get("max_prime_gap", 0))
        stats.max_twin_gap = int(resume.get("max_twin_gap", 0))
        stats.max_twin_gap_at = int(resume.get("max_twin_gap_at", 0))
        # ``prev_prime`` may be absent in checkpoints written by older versions.
        # Falling back to 2 would manufacture a bogus gap of ~up_to, so treat
        # the cross-block prime-gap continuity as unknown instead: the first
        # resumed block then contributes no cross-block gap, and every later
        # block is contiguous again.
        prev_prime = resume.get("prev_prime")
        prev_prime = int(prev_prime) if prev_prime is not None else None
        prev_twin = resume.get("prev_twin")
        if prev_twin is not None:
            prev_twin = int(prev_twin)
        cum_twins = int(resume.get("twin_count", 0))
        cum_primes = int(resume.get("prime_count", 1))
        hist = np.zeros(len(GAP_BUCKET_EDGES) + 1, dtype=np.int64)
        for k, v in resume.get("twin_gap_hist", {}).items():
            hist[int(k)] = int(v)
        blocks = blocks[skipped:]
        if verbose:
            print(f"[sieve] resuming from {resume_from}: {skipped} blocks "
                  f"already done, up_to={resume.get('up_to')}, "
                  f"twins={cum_twins}", flush=True)
    else:
        prev_prime = 2  # prime 2 sits before the first odd
        prev_twin = None
        cum_twins = 0
        cum_primes = 1  # prime 2
        hist = np.zeros(len(GAP_BUCKET_EDGES) + 1, dtype=np.int64)

    mi = 0
    while mi < len(marks) and marks[mi] in stats.counts_at:
        mi += 1
    done = skipped

    if workers > 1 and len(blocks) > 1:
        ctx = mp.get_context("spawn")
        pool = ctx.Pool(workers, initializer=_init_worker, initargs=(bps,))
        results = pool.imap(_work, blocks, chunksize=1)
    else:
        _init_worker(bps)
        results = (_work(b) for b in blocks)

    for (lo, hi), r in zip(blocks, results):
        (n_primes, n_twins, first_prime, last_prime, max_pgap, max_pgap_at,
         first_twin, last_twin, max_gap, max_gap_at, h) = r

        # cross-block prime gap
        if first_prime > 0:
            if prev_prime is not None:
                g = first_prime - prev_prime
                if g > stats.max_prime_gap:
                    stats.max_prime_gap = g
                    # same convention as the in-block case: the *smaller* prime
                    # of the widest gap
                    stats.max_prime_gap_at = prev_prime
            if max_pgap > stats.max_prime_gap:
                stats.max_prime_gap = max_pgap
                stats.max_prime_gap_at = max_pgap_at
            prev_prime = last_prime

        # cross-block twin gap
        if first_twin > 0:
            if prev_twin is not None:
                g = first_twin - prev_twin
                if g > stats.max_twin_gap:
                    stats.max_twin_gap = g
                    stats.max_twin_gap_at = first_twin
            if max_gap > stats.max_twin_gap:
                stats.max_twin_gap = max_gap
                stats.max_twin_gap_at = max_gap_at
            prev_twin = last_twin

        cum_twins += n_twins
        cum_primes += n_primes
        hist += h

        if mi < len(marks) and hi == marks[mi] - 1:
            stats.counts_at[marks[mi]] = (cum_twins, cum_primes)
            mi += 1

        done += 1
        if progress_every and done % progress_every == 0:
            el = time.time() - t0
            remaining = total_blocks - done
            # ``el`` is the wall time of *this* process only; the elapsed time
            # recorded in an imported checkpoint belongs to a previous process
            # and must not be subtracted here (doing so yields a negative ETA).
            rate = el / max(1, done - skipped)
            print(
                f"[progress] blocks={done}/{total_blocks} up_to={hi} "
                f"twins={cum_twins} elapsed={el:.0f}s "
                f"eta={rate * remaining:.0f}s",
                flush=True,
            )
            if checkpoint_path:
                # the checkpoint records the *cumulative* wall time of the
                # whole run, i.e. this process plus any earlier one
                _write_checkpoint(
                    checkpoint_path, max_n, done, total_blocks, hi, cum_twins,
                    cum_primes, stats, hist, resume_elapsed + el, prev_prime,
                    prev_twin,
                )

    stats.twin_count = cum_twins
    stats.prime_count = cum_primes
    stats.twin_gap_hist = {
        str(i): int(c) for i, c in enumerate(hist) if c
    }

    stats.wall_time_s = time.time() - t0
    if verbose:
        print(
            f"[sieve] max_n={max_n} twins={stats.twin_count} pi={stats.prime_count} "
            f"max_prime_gap={stats.max_prime_gap} max_twin_gap={stats.max_twin_gap} "
            f"blocks={stats.blocks} time={stats.wall_time_s:.1f}s",
            flush=True,
        )
    return stats
