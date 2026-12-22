"""Collect the explicit list of twin prime pairs below a bound.

:func:`twinsieve.sieve.count_twins` returns aggregates only (counts, gap
histogram).  The statistical tests of :mod:`twinsieve.analysis` need the
*explicit* twin pairs (for Brun's sum and for gap-by-gap testing), so this
module walks the same odd-only segmented sieve but keeps the smaller member
of every pair.

Memory: one ``int64`` per twin pair (8 bytes), i.e. ~35 MB for the ~4.4 M
pairs below 1e8.
"""

from __future__ import annotations

import math
import os

import numpy as np

from .sieve import _plan_blocks, base_primes, sieve_block

__all__ = ["collect_twins"]

_BPS = None


def _init_worker(bps: np.ndarray) -> None:
    global _BPS
    _BPS = bps


def _work(rng) -> np.ndarray:
    lo, hi = rng
    arr = sieve_block(lo, hi, _BPS)
    n = (hi - lo) // 2 + 1
    both = np.empty(n, dtype=bool)
    np.bitwise_and(arr[:n], arr[1:n + 1], out=both)
    idx = np.flatnonzero(both)
    if idx.size == 0:
        return np.zeros(0, dtype=np.int64)
    return (lo + 2 * idx).astype(np.int64)


def collect_twins(max_n: int, block_ints: int = 20_000_000,
                  workers: int | None = None) -> np.ndarray:
    """All smaller members ``p`` of twin pairs ``(p, p+2)`` with ``p+2 <= max_n``.

    Returned array is sorted ascending.
    """
    import multiprocessing as mp

    blocks, _marks = _plan_blocks(max_n, block_ints)
    bps = base_primes(int(math.isqrt(max_n)) + 2)

    if workers is None:
        workers = max(1, os.cpu_count() or 4)

    if workers > 1 and len(blocks) > 1:
        ctx = mp.get_context("spawn")
        pool = ctx.Pool(workers, initializer=_init_worker, initargs=(bps,))
        chunks = pool.imap(_work, blocks, chunksize=1)
        parts = [c for c in chunks if c.size]
        pool.close()
        pool.join()
    else:
        _init_worker(bps)
        parts = [c for c in (_work(b) for b in blocks) if c.size]

    if not parts:
        return np.zeros(0, dtype=np.int64)
    out = np.concatenate(parts)
    # a pair counts only if its larger member is <= max_n
    out = out[out + 2 <= max_n]
    out.sort()
    return out
