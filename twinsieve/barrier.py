"""Quantify the sieve-theoretic obstruction to *proving* the twin prime conjecture.

The twin prime conjecture asks for infinitely many primes ``p`` with ``p+2``
prime.  A sieve proves this by showing ``S(A, P, z) > 0`` for the sequence
``A = {n(n+2)}`` (dimension 2) with ``z = x^(1/2)``: every prime factor of
``n(n+2)`` below ``sqrt(x)`` must be removed, so the sieve must reach
``z = x^(1/2)``.

A lower bound sieve with sifting limit ``beta`` can only certify primality
when its parameters satisfy ``s = log D / log z > beta``, where ``D`` is the
level of distribution of the sequence.  Writing ``z = x^(1/beta_needed)``:

* ``beta_needed = 2``  (because ``z = x^(1/2)``),
* ``beta_known  = 4.26645028414864191641`` (Jurkat-Richert / DHR, as printed
  in the ancillary data of Booker-Browning, Discrete Analysis 2016:8;
  ``4.516`` for Selberg's Lambda^2 Lambda^- sieve, recomputed in
  :mod:`twinsieve.sifting`).

This module turns those statements into numbers that can be checked by hand:

* how deep a sieve with the known limit can sift: ``z = x^(1/4.26645...)``;
* what level of distribution would be needed at that depth;
* and the decisive point: since ``D <= x`` always, *no* level of distribution
  -- not even a perfect one -- can push the sieve past ``x^(1/4.26645...)``; the
  gap to ``x^(1/2)`` is a property of the sieve weights (the sifting limit),
  not of the distribution estimates.

Sources for the constants (external, quoted not derived here):

* C. S. Franze, arXiv:1012.3809v1 (2010), Table 1: DHR sifting limit
  ``beta_2 = 4.266``; Lambda^2 Lambda^- sifting limit ``beta_2 = 4.516``.
* A. Booker & T. D. Browning, "Square-free values of reducible polynomials",
  Discrete Analysis 2016:8, doi:10.19086/da.732 -- ancillary file
  ``https://arxiv.org/src/1511.00601v2/anc/dhr.html`` prints the DHR sieve
  parameter beta for kappa = 2 as ``4.26645028414864191641`` (truncated at the
  20th decimal place, hence a lower bound).
* Classical value usually quoted for the Jurkat-Richert limit: ``4.2664``.
"""

from __future__ import annotations

__all__ = [
    "BETA2_DHR",
    "BETA2_DHR_ROUNDED",
    "BETA2_SELBERG",
    "BETA2_JURKAT_RICHERT",
    "BETA_REQUIRED",
    "barrier_report",
]

#: Sifting limit of the DHR (Jurkat-Richert / Diamond-Halberstam-Richert) sieve
#: in dimension 2, to the precision published in the ancillary data of
#: A. Booker & T. D. Browning, "Square-free values of reducible polynomials",
#: Discrete Analysis 2016:8, doi:10.19086/da.732 -- file
#: ``https://arxiv.org/src/1511.00601v2/anc/dhr.html``, table of sieve
#: parameters (alpha, beta) for dimension kappa.  For kappa = 2 it lists
#: beta = 4.26645028414864191641, "correctly truncated at the 20th decimal
#: place, so that the displayed number is a lower bound".
BETA2_DHR = 4.26645028414864191641

#: The same quantity rounded to the three decimals quoted in
#: C. S. Franze, arXiv:1012.3809v1 (2010), Table 1.
BETA2_DHR_ROUNDED = 4.266

#: Sifting limit of Selberg's Lambda^2 Lambda^- sieve in dimension 2 (same
#: Franze table).  Reproduced independently in :mod:`twinsieve.sifting`.
BETA2_SELBERG = 4.516

#: The classical Jurkat-Richert value (quoted in the sieve literature).
BETA2_JURKAT_RICHERT = 4.2664

#: What a twin prime proof needs: sift to z = x^(1/2).
BETA_REQUIRED = 2.0

#: Level of distribution D = x^theta available/hypothetical for the von
#: Mangoldt sequence.  Only used as context -- the conclusion below does not
#: depend on these numbers.
KNOWN_LEVELS = {
    "Bombieri-Vinogradov": 0.5,
    "Bombieri-Friedlander-Iwaniec": 4.0 / 7.0,
    "Maynard": 7.0 / 12.0,
    "Lichtman 2025 (modified linear sieve)": 10.0 / 17.0,
    "Elliott-Halberstam (conjectural)": 2.0 / 3.0,
    "perfect equidistribution (D = x)": 1.0,
}


def barrier_report() -> dict:
    """All barrier numbers, computed (not hard-coded)."""
    beta = BETA2_DHR
    sifting_depth = 1.0 / beta            # z = x^(1/beta)
    needed_depth = 1.0 / BETA_REQUIRED    # z = x^(1/2)

    # level of distribution required so that s = log D / log z > beta
    # with z = x^(1/2):  D > z^beta = x^(beta/2)
    required_theta = beta / 2.0

    levels = []
    for name, theta in KNOWN_LEVELS.items():
        s = theta / needed_depth          # log D / log z with D = x^theta
        levels.append({
            "name": name,
            "theta": theta,
            "s_logD_over_logz": s,
            "max_sifting_depth": theta / beta,   # z <= D^(1/beta) = x^(theta/beta)
            "sufficient": s > beta,
        })

    return {
        "beta_known_dhr": beta,
        "beta_known_dhr_rounded_franze": BETA2_DHR_ROUNDED,
        "beta_known_selberg": BETA2_SELBERG,
        "beta_needed": BETA_REQUIRED,
        "sifting_depth_known": sifting_depth,
        "sifting_depth_needed": needed_depth,
        "depth_shortfall": needed_depth - sifting_depth,
        "required_level_theta": required_theta,
        "required_level": f"x^{required_theta:.4f}",
        "levels": levels,
        "verdict": (
            "Even with perfect equidistribution (D = x) the linear sieve in "
            f"dimension 2 only reaches z = x^{1.0/beta:.4f}; the twin prime "
            f"conjecture needs z = x^{needed_depth}. Improving the level of "
            "distribution cannot close this gap -- only a better sifting "
            "limit (beta_2 -> 2) or a parity-breaking method can."
        ),
    }
