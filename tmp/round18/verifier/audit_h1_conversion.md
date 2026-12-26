# Round 18 verifier audit — from Maynard Prop. 4.2 to `H_1 <= D`

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Files audited (SHA256):**

```
37301901B6B3945C7EDDDD24605B6EA51E8D9951045DEC960218453B7BA1E35B  tmp/round18/prover/h1_conversion.md
00E4BC461CB8BF3CF9A985F738ECC4DB2DE64C951C81BB4BD2BDE8BAE81A2D7E  tmp/round18/prover/h1_from_Mk.py
B44B74933C80E6F4150D1EA66677325E21AFCF6DD0F7A8979329EBF9F8C36C4F  tmp/round18/prover/test_h1_from_Mk.py
```

**Verdict: ACCEPT** (core derivation and calculator are correct).
One non-blocking factual error in an optional illustration is flagged in §5.1.
No rounding, epsilon, or theta error was found in the main implication.

---

## 1. Primary-source statement used

Local snapshot read: `tmp/round17/prover/sources/maynard-1311.4600v3.txt`
(arXiv:1311.4600v3), Proposition 4.2, p. 5 (text just before the PAGE 6
marker). It says:

> Let the primes have level of distribution `theta > 0`. Let `delta > 0` and
> `H={h_1,...,h_k}` be an admissible set. ... Let
> `M_k = sup_{F in S_k} sum_{m=1}^k J_k^(m)(F) / I_k(F)`,
> `r_k = ceil(theta M_k / 2)`.
> Then there are infinitely many integers `n` such that at least `r_k` of the
> `n+h_i` (`1<=i<=k`) are prime. In particular
> `liminf_n (p_{n+r_k-1} - p_n) <= max_{i,j}(h_i-h_j)`.

This is exactly the formula the prover uses (their (1.1)-(1.2)). No factor of
2 or other mis-normalization. `r_k` is `ceil`, not floor, and uses the
**global supremum** `M_k`, not a fixed-`F` ratio.

Bombieri–Vinogradov: Maynard p. 2 says the primes have level of distribution
`theta` for every `theta < 1/2`; in particular `theta=1/2` itself is not
available unconditionally (it gives the same statement in Theorem 1.4 only
under stronger hypotheses). So any chosen `theta` must satisfy `theta<1/2`.

Maynard Prop. 4.3(2), p. 6: `M_105 > 4`.
Theorem 1.3, same page, uses a 105-element admissible set with
`0 <= h_1 < ... < h_105` and `h_105 - h_1 = 600`.

---

## 2. Independent derivation check

### 2.1 From "two primes" to `H_1 <= D`

Let `D = max_{i,j}(h_i-h_j)`. If for arbitrarily large `n` there are at least
two primes among `n+h_1,...,n+h_k`, their difference is at most `D`. If only
finitely many adjacent prime gaps were `<= D`, then beyond some point every
adjacent gap would be `> D` and an interval of length `D` could contain at
most one prime: a contradiction with arbitrarily large such `n`. Equivalently
Prop. 4.2's second display with `r_k>=2` gives directly
`liminf(p_{n+1}-p_n) <= max_{i,j}(h_i-h_j) = D`.
There is no `+1`, no `D+O(eps)`, and no logarithm here. Correct.

### 2.2 `r_k >= 2` iff `theta M_k/2 > 1`

For a real `x`: `ceil(x) >= 2` iff `x > 1`.
Hence for fixed `theta>0`:

```
r_k = ceil(theta M_k/2) >= 2   <=>   theta M_k/2 > 1   <=>   M_k > 2/theta .
```

`M_k=4` and `theta<1/2` gives `theta M_k/2 = 2 theta < 1`, hence `r_k=1`:
weak `M_k>=4` is not enough. `M_k<4` is worse. Correctly stated by the prover.

### 2.3 `theta` range under BV, and the exact threshold

BV gives every fixed `theta` with `0<theta<1/2`. Since `2/theta -> 4` as
`theta -> 1/2^-` and never equals 4 for `theta<1/2`:

* If `M_k>4`, the interval `(2/M_k, 1/2)` is nonempty; choosing any
  `theta` in it gives `M_k>2/theta`, hence `r_k>=2`.
* If `M_k=4` (or only `M_k>=4` known), every `theta<1/2` gives
  `theta M_k/2<1`, so `r_k=1`.
* If `M_k<4`, no `theta<1/2` can help.

So `M_k>4` **strictly** is the correct necessary-and-sufficient threshold
for "at least two primes" in the BV (`theta<1/2`) setting. The prover's
(2.3)-(2.4) and prose are consistent with this. No use of `theta=1/2` as an
assumption was found.

### 2.4 Explicit `T>4` theta and rounding

For `T>4` they take

```
theta = 1/4 + 1/T.
```

Then exactly:

```
theta < 1/2        <=>  T>4
theta > 2/T        <=>  T>4
theta*T/2 = T/8+1/2 = 1 + (T-4)/8 > 1.
```

If the actual `M_k(F)>T` strictly, then `theta M_k(F)/2 > theta T/2 = x >1`,
and `r_k = ceil(theta M_k(F)/2)`. For the integer lower bound they use
`r_k >= floor(x)+1`, which is the correct strict replacement: for any
integer `m > x`, `m >= floor(x)+1`; in particular `ceil(theta M_k/2) >=
floor(x)+1`. Since `x>1`, this is `>=2`. I checked the exact formula for
`T=5` (`theta=9/20`, `x=9/8`, bound 2), `T=12` (`theta=1/3`, `x=2`, bound 3,
which is correct because `M>T` is strict), `T=4001/1000`
(`theta=8001/16004`, `x=8001/8000`, bound 2), and two very close-to-4
rationals (`T=1000001/250000` and a 10^12-scale numerator). All exact
Fraction computations agree with the prover's returned `r_k_min`.
No epsilon is added to `D`; the epsilon discussed is only the internal choice
`theta=1/2-epsilon` and cancels from the final bound.

### 2.5 The `T=4` boundary (the main subtlety)

They do **not** pretend there is a uniform theta from the numerical value 4.
Their argument is:

* Given the strict fact `M_k(F)>4`, the interval
  `(2/M_k(F), 1/2)` is nonempty; pick e.g.
  `theta = 1/4 + 1/M_k(F)` (indeed `theta<1/2` because `M_k(F)>4`, and
  `theta>2/M_k(F)` because `1/4>1/M_k(F)`). Then
  `theta M_k(F)/2 = M_k(F)/8 + 1/2 >1`, so
  `r_k = ceil(theta M_k/2) >= ceil(theta M_k(F)/2) >=2`
  because `M_k >= M_k(F)` by definition of the supremum.
* They explicitly return `theta_used=None` in the code for `T=4`; this is
  correct—the value `theta` depends on the actual strict margin, which the
  input `T=4` alone does not carry. They do not claim a fixed theta.
* If only `M_k(F) >= 4` were known, then for every `theta<1/2`,
  `theta M_k(F)/2 <= 2 theta < 1`, so `r_k=1`. Their prose and code warn
  about this (`T==4` branch assumes the strict hypothesis, `T<4` returns
  insufficient). Correct.

`M_105>4` is a global supremum statement (Prop. 4.3(2)). To use Prop. 4.2
one does not even need a symmetric maximizer: choose
`theta in (2/M_105, 1/2)` directly, since `M_105>4`. The prover's
fixed-symmetric-`F` framing is a slightly stronger sufficient input and is
valid; for the supremum hypothesis a near-maximizer/standard symmetrization
also gives a fixed `F`. No gap in the final conclusion.

### 2.6 Hand check of the k=105, T=4, D=600 example

1. Prop. 4.3(2) gives `M_105>4`.
2. Pick `theta` with `2/M_105 < theta < 1/2` (nonempty because `M_105>4`).
3. Then `theta M_105/2 >1`, hence
   `r_105 = ceil(theta M_105/2) >= 2`.
4. Take the admissible 105-tuple from Maynard p. 6 (footnote 2). I
   independently parsed the locally saved text: its list has **105 distinct
   sorted integers**, minimum 0, maximum 600, diameter **600**, and for
   every prime `p <= 105` its residues do not cover all `p` classes (I
   checked all primes up to 103), so it is admissible.
5. Maynard Prop. 4.2 with `r_105>=2` gives infinitely many `n` with at
   least two primes among the `n+h_i`. Their diameter is 600, so
   `liminf_n(p_{n+1}-p_n) <= 600`, i.e. `H_1 <= 600`.

No parameter `epsilon` or `delta` remains in the final 600; it is exact.
I also verified the supplied CLI output for this T=4 input, and that it
returns `theta_used=None` rather than a fake numeric theta.

---

## 3. Code / test review

### `h1_from_Mk.py`

I read the whole script.

* Input validation: `k>=2`, `D>=0`, `T>0`; else `invalid`.
* `T<4` returns `insufficient` and `H1_upper_bound=None`, exit code 2.
* `T==4` returns certified **under the stated strict hypothesis**, with
  `boundary_T_equals_4=True`, `theta_used=None`, `r_k_min=2`,
  `H1_upper_bound=D`. It does not compute a numeric theta; proper.
* `T>4` computes `theta=Fraction(1,4)+1/T`, `x=theta*T/2`,
  `r_k_min=math.floor(x)+1`, and asserts the exact interval inequalities
  `T>4`, `theta<1/2`, `theta>2/T`, `x>1`, `r_k_min>=2`. With `Fraction`
  inputs, `math.floor` calls `Fraction.__floor__` and is exact; no float
  enters. My independent values matched for all tested T.
* The script uses `M_k(F)>T` only as a hypothesis and never claims to
  validate `M_k` itself or the admissibility/diameter `D`; that is stated in
  its docstring and in h1_conversion §4.7. (A caller can feed `D=0` and get
  "certified H_1<=0" under an impossible tuple precondition; this is a
  caller-contract issue, not a derivation error—see §5.3.)

### Tests

`python test_h1_from_Mk.py` → `all tests passed`, exit 0. I also ran:
`h1_from_Mk.py --k 105 --T 4 --D 600` (exit 0, boundary branch),
`--T 5` (theta 9/20), `--T 4001/1000` (theta 8001/16004), and
`--T 3999/1000` (exit 2, insufficient). All match the markdown.

### Independent exact script

`tmp/round18/verifier/verify_h1_conversion.py` (uses only `Fraction`,
does not import the prover for the derivation; it imports the prover only at
the very end to compare dictionaries) checks:

* for five `T>4` values: the interval conditions, `x=T/8+1/2`,
  `floor(x)+1>=2`, and the actual `ceil(theta*M/2)` for
  `M=T+10^-6, T+10^-30, T+10^-100`;
* `T=4`: for fixed `theta<1/2` there are `M>4` arbitrarily close to 4 with
  `theta M/2<1` and `r=1`; for strict `M=4+eps` the existential
  `theta=1/4+1/M` always gives `r>=2`; at `M=4` exactly all theta<1/2
  give `r=1`;
* a `T<4` counterexample `M=4-10^-6>T`;
* the k=105,T=4,D=600 arithmetic template with tiny strict margins;
* the prover dictionary's `theta_used`, `r_k_min`, status and H1 bound
  against these exact values.

All passed (output: `verify_h1_conversion_output.txt`).

---

## 4. Specific-source consistency checks

* `r_k=ceil(theta M_k/2)` matches Maynard Prop. 4.2 exactly (local text).
* They use only `m=1` (`DHL[k,2]`); threshold 4 correct; they correctly note
  that three primes (`DHL[k,3]`) would need 8.
* `theta=1/4+1/T` is strictly inside `(2/T,1/2)` for `T>4`; no hidden
  `theta=1/2` or invalid boundary.
* The only epsilon discussed is an internal `theta=1/2-epsilon` device; it
  does not enter `D`. The final `H_1 <= D` is exact.
* The theorem is conditional on the strict lower bound; the script's
  `certified` status for T=4 is not valid from the weak hypothesis
  `M_k>=4`. The markdown says this repeatedly, and the T<4 branch refuses.

---

## 5. Findings

### 5.1 Non-blocking factual error in h1_conversion §2.6 (should fix wording)

`h1_conversion.md` lines ~206-207 say:

> 要给出数值 theta，只要有某个比 4 大的有理下界 R
> **（例如 Round17 的精确有理证书给出的 R=kc^TBc/c^TAc>4）**，
> 就用 T=R 代入 (2.6).

This is false for the actual Round17 certificates: they prove only
`M_6(c)>15/7 = 2.142857...` and `M_5(c)>2`, both `<4`; they do not give
`R>4`. (See `tmp/round17/verifier/audit_rational_certificates.md`.)
The example should be changed to a hypothetical "若有某个 R>4" or to a
correct source; if someone feeds `T=15/7` or `T=2` into the script it
correctly returns `insufficient`, not an H1 bound. This is a prose/example
error only; the main derivation and calculator never use the false claim.
No Round17 number may be quoted as a `R>4` certificate.

### 5.2 Minor implicit symmetry wording (valid, no action strictly needed)

The template is stated for a fixed **symmetric** `F` with
`M_k(F)=kJ_k(F)/I_k(F)>T`, while Prop. 4.3 gives the unrestricted supremum
`M_105>4`. For the actual theorem it suffices to apply Prop. 4.2 directly
with the global `M_105`: choose `theta in (2/M_105,1/2)`. If one insists on a
fixed `F`, a near-maximizer exists by definition of supremum and a symmetric
one exists by permutation averaging (true for this positive symmetric
kernel). So this is a presentational point, not an error in the conclusion.

### 5.3 Input preconditions not machine-checked (documented)

`certify(k,T,D)` cannot verify that `D` is the diameter of an admissible
`k`-tuple (or even that such a tuple exists). For example it would return
`certified, H1_upper_bound=0` for `T=4,D=0`; that relies on an impossible
precondition. h1_conversion §4.7 explicitly states `D` must be a given
admissible tuple diameter. The script also cannot certify the strictness of
`M_k(F)>T` (for T=4 it is an assumption printed in the output). Both are
documented caller obligations, not derivation flaws. For the k=105 example I
independently verified the quoted tuple has 105 elements, diameter 600 and
is admissible, so the precondition is met.

### 5.4 `T=4` boundary is handled correctly (explicitly, not a finding)

No fixed numerical `theta<1/2` is claimed from `T=4` alone; the script returns
`theta_used=None` and states its theta is existential, depending on the actual
strict `M_k(F)`. This is exactly the right logical treatment. A claim such as
"take theta=0.499 from T=4" would be wrong; the prover avoided it.

---

## 6. Bottom line

**ACCEPT.** The derivation

```
M_k(F) > 4 strict
  => exists theta<1/2 with theta M_k(F)/2 >1
  => r_k = ceil(theta M_k/2) >= 2
  => H_1 <= diameter D = 600  (k=105, Maynard's admissible tuple)
```

is correct, uses the exact Prop. 4.2 rounding formula, handles the `T=4`
strictness correctly by an existential theta, and introduces no epsilon or
rounding loss into `D`. The calculator and its tests reproduce independently
in exact `Fraction` arithmetic. The only concrete documentation defect is
the false "Round17 gives R>4" parenthesis in §2.6; it is non-blocking and
should be corrected.
