# Round 24: Krylov/L-operator certificates at k = 49, 50, 51, 60

## Bottom line

We computed strict rational Krylov certificates for all four requested `k`.
The strongest focus case is

```
k = 50,  Krylov dimension n = 13  (26 exact moments m_0,...,m_25)
M_50(F) = 3.839212412528852337778164186396104720100337779420...
        > 3839/1000.
```

This is **not above** the Polymath8b Table 3 printed value
`M_50 = 3.93586`; the difference is
`-0.096647587471147662...`.  Therefore this round supplies no new
best-known M50 lower bound and no H1 improvement.  It is a new explicit
rational certificate, not a world record.

| k | Krylov dimension n | exact moments used | exact lower bound | threshold | moment run (s) | vs printed value |
|---:|---:|---:|---:|---:|---:|---|
| 49 | 11 | m0..m21 (22) | 3.7768368117600817559... | >377/100 | 85.39 | no M49 row in audited Table 3 |
| **50** | **13** | **m0..m25 (26)** | **3.8392124125288523378...** | **>3839/1000** | **691.37** | **3.93586 - 0.096647587471...** |
| 51 | 11 | m0..m21 (22) | 3.7998221754922536875... | >379/100 | 87.50 | no M51 row in audited Table 3 |
| 60 | 11 | m0..m21 (22) | 3.8861258795150692788... | >97/25 | 87.61 | 4.09101 - 0.204884120485... |

The dimension column is also the Hankel-matrix dimension.  The four
certificates are independent; `k=49,51,60` were deliberately stopped at
`n=11` after concentrating the larger computation on `k=50`.

## Method and exactness

Use Maynard's self-adjoint positive semidefinite operator

\[
(Lf)(t)=\sum_{m=1}^k\int_0^{1-\sum_{i\ne m}t_i}
 f(t_1,\ldots,t_{m-1},u,t_{m+1},\ldots,t_k)\,du,
\]

and the moments

\[
m_r=\langle L^r1,1\rangle .
\]

For \(b_i=L^i1\), the Gram matrices are the Hankel matrices

\[
\langle b_i,b_j\rangle=m_{i+j},\qquad
\langle Lb_i,b_j\rangle=m_{i+j+1},\qquad 0\le i,j<n.
\]

Thus a rational coefficient vector \(c\) for
\(F=\sum_{i=0}^{n-1}c_iL^i1\) certifies

\[
M_k(F)=\frac{c^T(m_{i+j+1})c}{c^T(m_{i+j})c}.
\]

All moments are exact `Fraction` values.  They are obtained in the monomial
symmetric basis by the exact one-variable recurrence in `krylov_fast.py`,
which is the cached version of the Round 20 recurrence (`krylov_explore.py`);
the cache does not change any arithmetic.  The floating eigensolve is only
used to propose the integer coefficient vector; `verify_krylov_certificate.py`
uses integers only.

The `k=50` certificate uses \(Q=10^{40}\) and the exact value

\[
\frac{74311034365797793909292860288707483511324032306317376016705101690513973159625893971980911492103039649423331614}
     {19355801758530424572852038341524651084438875980186521903262022144543057953493984675889320920041746238443740075}
\]

which is `3.839212412528852337...`.  Its cleared integer threshold
difference is positive:

```
4111414799493974113885095594347998163187418381318430082198677613173676162486801241808480062775840037813466075
```

The complete exact vectors, scaled moments, and integer threshold
differences are in the four certificate JSON files listed below.

## k=50 convergence at the affordable boundary

The exact top quotients in this Krylov family are:

| n | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|
| top quotient | 3.7137462789 | 3.7563855310 | 3.7885294202 | 3.8169694958 | **3.8392124125** |

All are below `3.93586`.  The n=13 computation is the largest completed run:
it used the 26 moments \(m_0,\ldots,m_{25}\).  To proceed to `n=14` would
require \(m_0,\ldots,m_{27}\) (28 moments).  The successful n=13 run took
691.37 s; the next moments were not computed because the computation and
cache had already grown to about 0.86 GB in the available memory.  This is
a resource boundary, not a proof that `M_50` cannot exceed the printed value.

The cached recurrence was checked against the original recurrence for
\(k=5,13,50\) at \(n=8\) (`krylov_explore.py` vs `krylov_fast.py`), and the
first four exact moment identities were re-checked for all four \(k\):
\(m_0=1/k!\),
\(m_1=2k/(k+1)!\), \(m_2=k(5k+1)/(k+2)!\), and
\(m_3=2k^2(7k+5)/(k+3)!\).  The exact self-test log is
`selftest_output.txt`.  In addition, the k=49 certificate was re-verified
with `--recompute-moments`, recomputing all m0..m21 from the recurrence
(`verify_krylov_k49_n11_recompute_output.txt`).

## Meaning for H1 = 246 and level of distribution theta

The elementary Maynard/Polymath criterion says that if

\[
M_k(F)>\frac{2}{\theta}
\]

then one gets DHL[k,2] under a suitable level-of-distribution hypothesis
\(\theta\).  Hence DHL[50,2] with an admissible 50-tuple of diameter 246
would give \(H_1\le246\).  For our rational value the corresponding
threshold is

\[
\theta>\theta_{\min}=\frac{2}{M_{50}}\approx0.520940178634872.
\]

This is **not** implied by the unconditional Bombieri--Vinogradov level
\(\theta=1/2\): the latter requires a strict \(M_{50}>4\), and our
\(3.8392124125\) is short by \(0.1607875875\).  The Polymath8b proof of
\(H_1\le246\) did not use plain \(M_{50}\) under BV; it used the enlarged
simplex quantity \(M_{50,1/25}>4.0043\) and the MPZ-level distribution
input.  We have not computed that epsilon-enlarged functional.

For orientation, \(2/\theta<3.8392124125\) holds at
\(\theta=157/300\approx0.523333\), since
\(2/(157/300)=600/157\approx3.821656\).  Thus **if** a compatible
EH-type distribution estimate at that level were available, the elementary
criterion would numerically be met.  This is only a conditional reading of
the displayed threshold: it is not a new distribution theorem and does not
prove an H1 improvement.

To improve beyond 246 using a smaller tuple one would need both a smaller
admissible tuple and a sufficient \(M_k\).  At the current runs the k=49
value is only \(3.7768368<4\) (and the k=49 polynomial/Hankel claim would
still not supply an admissible tuple by itself).  No H1 claim is made here.
The printed M50 comparison is:

```
3.839212412528852... - 3.93586 = -0.096647587471148...
```

so this is not a new M50 record relative to Polymath8b Table 3.  For k=60
the audited table also prints `M_60 = 4.09101`, which is above our
dimension-11 value by `0.204884120485`.

## Reproduction

From `E:\claude\twinsieve`:

```powershell
python tmp/round24/sieve/selftest.py

# k=50: this command produces m0..m25 and takes about 691 s.
python tmp/round24/sieve/krylov_fast.py --k 50 --nmax 25 `
  --json tmp/round24/sieve/krylov_moments_k50_n25.json

# k=49,51,60: m0..m21, about 85--88 s each.
python tmp/round24/sieve/krylov_fast.py --k 49 --nmax 21 `
  --json tmp/round24/sieve/krylov_moments_k49_n21.json
python tmp/round24/sieve/krylov_fast.py --k 51 --nmax 21 `
  --json tmp/round24/sieve/krylov_moments_k51_n21.json
python tmp/round24/sieve/krylov_fast.py --k 60 --nmax 21 `
  --json tmp/round24/sieve/krylov_moments_k60_n21.json

python tmp/round24/sieve/build_krylov_certificate.py --k 50 --n 13 `
  --moments tmp/round24/sieve/krylov_moments_k50_n25.json `
  --dps 220 --digits 40 --threshold 3839/1000 `
  --json tmp/round24/sieve/krylov_certificate_k50_n13.json `
  --summary tmp/round24/sieve/krylov_certificate_k50_n13_summary.txt

python tmp/round24/sieve/verify_krylov_certificate.py `
  tmp/round24/sieve/krylov_certificate_k50_n13.json
```

The analogous builder commands for the other three \(k\) are in the
summary files and use their saved moments paths.  Verification is exact
integer arithmetic; `verify_krylov_certificate.py` can also be called with
`--recompute-moments`, now using the cached recurrence.

## Files

* `krylov_fast.py` -- cached exact monomial-symmetric moment recurrence.
* `krylov_explore.py` -- original (uncached) recurrence retained for
  cross-checking.
* `build_krylov_certificate.py`, `verify_krylov_certificate.py`,
  `build_certificate.py`, `maynard_p1p2.py` -- builders/verifiers/helpers.
* `krylov_certificate_k50_n13.json` -- strongest k=50 certificate.
* `krylov_certificate_k49_n11.json`, `krylov_certificate_k51_n11.json`,
  `krylov_certificate_k60_n11.json` -- the other requested k.
* `krylov_moments_k50_n25.json`, `krylov_moments_k49_n21.json`,
  `krylov_moments_k51_n21.json`, `krylov_moments_k60_n21.json` -- their
  exact moment data.
* `verify_krylov_*_output.txt`, `selftest_output.txt`,
  `krylov_fast_k50_n26.txt`, `krylov_k49_n21.txt`,
  `krylov_k51_n21.txt`, `krylov_k60_n21.txt` -- logs and timings.

Only `tmp/round24/sieve/` was written.  No public docs were edited.
