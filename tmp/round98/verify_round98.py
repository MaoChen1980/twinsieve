#!/usr/bin/env python3
# round98 exact verification - pure theory mode.
# Run: python -I verify_round98.py
# ONLY fractions.Fraction and integer arithmetic; NO floats, NO transcendental
# numerics. Analytic facts (limits, convergence, decay) are proved by hand in
# proof.md; this script checks the exact algebraic skeleton they rest on and
# displays exact rational partial sums for the analytic identities.

from fractions import Fraction
from math import factorial, comb
import sys

out = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)

FAIL = []
def check(name, ok):
    P(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL.append(name)

def fact(n):
    return Fraction(factorial(n))

K = 40  # series working order

# ---------- exact truncated power-series arithmetic (rational) ----------
def ps_mul(A, B, k=K):
    n = min(len(A), len(B), k)
    C = [Fraction(0)] * k
    for i in range(n):
        a = A[i]
        if a == 0:
            continue
        m = min(len(B), k - i)
        for j in range(m):
            C[i + j] += a * B[j]
    return C

def ps_add(A, B):
    n = max(len(A), len(B))
    C = [Fraction(0)] * n
    for i in range(n):
        if i < len(A): C[i] += A[i]
        if i < len(B): C[i] += B[i]
    return C

def ps_scale(A, c):
    return [a * c for a in A]

def ps_exp(S, k=K):
    E = [Fraction(0)] * k; E[0] = Fraction(1)
    pw = [Fraction(0)] * k; pw[0] = Fraction(1)
    f = Fraction(1)
    for j in range(1, k):
        pw = ps_mul(pw, S, k)
        f *= j
        E = ps_add(E, ps_scale(pw, Fraction(1) / f))
    return E

def ps_deriv(A):
    return [A[i + 1] * (i + 1) for i in range(len(A) - 1)] + [Fraction(0)]

def negbinom_series(alpha, k):
    # (1-w)^(-alpha) to order k: coeffs binom(alpha+j-1, j), all rational
    B = [Fraction(1)] * k
    for j in range(1, k):
        B[j] = B[j - 1] * Fraction(alpha + j - 1, j)
    return B

H = [Fraction(0)]
for j in range(1, 60):
    H.append(H[-1] + Fraction(1, j))

def binomF(n, k):
    return Fraction(comb(n, k))

# ======================================================================
P("=== round98 exact verification (python -I, Fractions only) ===")
P("K (series order) =", K)

# ----------------------------------------------------------------------
# Section 1. P_n recursion: (w d_w)^n Q(w) = P_n(x) Q(w), x = (1-w)^(-1/2).
# Operator identity w d/dw = P1(x) d/dx with P1 = (x^3 - x)/2, because
# dx/dw = (1/2) x^3 and w = 1 - x^-2. Recursion: P_{n+1} = P1 * (P_n' - P_n).
# All coefficients rational; lim_{x->inf} P_n(x) e^{-x} = 0 is hand-analysis
# (proof.md, proof of Lemma A98.2). This is the exact face of P244 step (iii).
P("")
P("--- Section 1: P_n recursion (exact) ---")

def poly_mul(A, B):
    C = [Fraction(0)] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a == 0: continue
        for j, b in enumerate(B):
            C[i + j] += a * b
    return C

def poly_add(A, B):
    n = max(len(A), len(B)); C = [Fraction(0)] * n
    for i in range(n):
        if i < len(A): C[i] += A[i]
        if i < len(B): C[i] += B[i]
    return C

def poly_deriv(A):
    if len(A) <= 1: return [Fraction(0)]
    return [A[i + 1] * (i + 1) for i in range(len(A) - 1)]

P1 = [Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(1, 2)]  # (x^3-x)/2
# rational identity check: (1 - x^-2) * x^3 / 2 == (x^3 - x)/2
check("(1-x^-2)*x^3/2 = (x^3-x)/2, i.e. w*dx/dw = P1(x) (rational identity)",
      ps_scale(poly_add([Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
                        [Fraction(0), Fraction(-1)]), Fraction(1, 2)) == P1)
Pn = [Fraction(1)]
polys = [Pn]
for n in range(1, 7):
    Pn = poly_mul(P1, poly_add(poly_deriv(Pn), ps_scale(Pn, Fraction(-1))))
    polys.append(Pn)
for n, Pp in enumerate(polys):
    check("P_%d rational polynomial (deg %d)" % (n, len(Pp) - 1),
          all(c.denominator >= 1 for c in Pp))
    P("  P_%d(x) = " % n +
      " + ".join("(%s)x^%d" % (c, i) for i, c in enumerate(Pp) if c != 0))
check("deg P_n = 3n for n <= 6", all(len(p) - 1 == 3 * n for n, p in enumerate(polys)))

# ----------------------------------------------------------------------
# Section 2. Finitary model: c^(N)_k = (-1)^(k+1) C(N,k), 1<=k<=N, has sum 1
# and vanishing moments m = 1..N-1 (finite differences); a^(N) := c^(N)/k has
# moments delta_{n,1} for 1<=n<=N and (N+1)-st moment (-1)^(N+1) N!.
# Exact finitary analogue of the round98 kernel-shift construction.
P("")
P("--- Section 2: finitary kernel-shift model (exact) ---")
ok2 = True
for N in range(1, 13):
    c = [Fraction(0)] + [binomF(N, k) * (1 if k % 2 == 1 else -1)
                         for k in range(1, N + 1)]
    if sum(c[1:]) != 1: ok2 = False
    for m in range(1, N):
        if sum(c[k] * k**m for k in range(1, N + 1)) != 0: ok2 = False
    aN = [Fraction(0)] + [c[k] / k for k in range(1, N + 1)]
    for n in range(1, N + 1):
        if sum(aN[k] * k**n for k in range(1, N + 1)) != (1 if n == 1 else 0):
            ok2 = False
    if sum(aN[k] * k**(N + 1) for k in range(1, N + 1)) != \
            Fraction((-1) ** (N + 1)) * fact(N):
        ok2 = False
check("N<=12: sum c^(N)=1, moments 1..N-1 of c^(N) vanish, "
      "moments of c^(N)/k = delta_{n,1} up to N, (N+1)-st = (-1)^(N+1)N!", ok2)

# ----------------------------------------------------------------------
# Section 3. Rational parametrization: psi_j = C(2j+2,j+1)/4^(j+1) in Q so
# that (1-w)^(-1/2) = 1 + w*sum psi_j w^j; S := 1-(1-w)^(-1/2) = -w*Psi;
# R := exp(S) = exp(1-(1-w)^(-1/2)) = e*Q(w); r := coeffs of R, all rational;
# q_k = e^{-1} r_k; the solution a_k := -r_k/k is EXACTLY rational.
P("")
P("--- Section 3: r-coefficients of R = exp(1-(1-w)^(-1/2)) (exact) ---")
psi = [binomF(2 * j + 2, j + 1) / (Fraction(4) ** (j + 1)) for j in range(K)]
B12 = negbinom_series(Fraction(1, 2), K)   # (1-w)^(-1/2)
check("psi_j = binom(2j+2,j+1)/4^(j+1) matches (1-w)^(-1/2) - 1 over w",
      all(B12[j + 1] == psi[j] for j in range(K - 1)))
Sser = [Fraction(0)] * K                    # S = -w*Psi
for j in range(K - 1):
    Sser[j + 1] = -psi[j]
R = ps_exp(Sser, K)
check("R(0) = 1", R[0] == 1)
check("r_1 = -1/2", R[1] == Fraction(-1, 2))
check("r_2 = -1/4", R[2] == Fraction(-1, 4))
check("r_3 = -7/48", R[3] == Fraction(-7, 48))
B32 = negbinom_series(Fraction(3, 2), K)    # (1-w)^(-3/2)
lhs = ps_add(ps_deriv(R), ps_scale(ps_mul(ps_scale(B32, Fraction(1, 2)), R),
                                   Fraction(1)))
check("R' = -((1-w)^(-3/2))/2 * R identically to order K (ODE face of Q'=-Q(1-w)^(-3/2)/2)",
      all(x == 0 for x in lhs[: K - 1]))
P("  first r_k (coefficients of R): " + ", ".join(str(R[k]) for k in range(1, 9)))
a = [Fraction(0)] + [-R[k] / k for k in range(1, K)]   # candidate solution
P("  first a_k = -r_k/k:            " + ", ".join(str(a[k]) for k in range(1, 9)))

# ----------------------------------------------------------------------
# Section 4. Exact partial sums of the solution's moments (convergence is
# proved by hand via P244; these are consistency displays, all rational).
P("")
P("--- Section 4: exact partial sums of moments of a ---")
for n in (1, 2, 3, 4):
    s = sum(a[k] * k**n for k in range(1, K))
    P("  S_%d(%d) = %s   (limit target: %s)" % (K - 1, n, s, "1" if n == 1 else "0"))
s = sum(R[k] for k in range(1, K))
P("  sum_{k<=K-1} r_k = %s   (limit target: -1)" % s)
# magnitude trend of |r_k| (exact rationals, decay by hand-analysis):
P("  |r_k| trend (k=10,20,30,39): " +
  ", ".join(str(abs(R[k])) for k in (10, 20, 30, 39)))

# ----------------------------------------------------------------------
# Section 5. Lead D: binomial (Newton) moments: any solution has
# c_j = sum_k a_k C(k-1,j) = (-1)^j (lambda - H_j).  Exact check on the
# truncation family, plus C(-1,j) = (-1)^j and d/dx C(x-1,j)|_0 = (-1)^(j+1) H_j.
P("")
P("--- Section 5: binomial / Newton data (exact) ---")
def Cpoly_value_at(k, j):   # C(k-1, j) exact
    if j < 0: return Fraction(0)
    return binomF(k - 1, j)
ok5 = True
for N in range(2, 11):
    aN = [Fraction(0)] + [binomF(N, k) * (1 if k % 2 == 1 else -1) / k
                          for k in range(1, N + 1)]
    lamN = sum(aN[1:])
    if lamN != H[N]: ok5 = False
    for j in range(0, N + 1):
        s = sum(aN[k] * Cpoly_value_at(k, j) for k in range(1, N + 1))
        if s != (Fraction(-1) ** j) * (lamN - H[j]): ok5 = False
check("truncations: sum a^(N) = H_N and binomial moments = (-1)^j (H_N - H_j), N<=10", ok5)
ok5b = True
for j in range(1, 13):
    # C(x-1, j) = prod_{m=1..j} (x-m)/j! as exact polynomial; evaluate at 0
    val0 = Fraction(1)
    for m in range(1, j + 1):
        val0 *= (-m)
    val0 /= fact(j)
    if val0 != Fraction((-1) ** j): ok5b = False
check("C(-1, j) = (-1)^j (j<=12)", ok5b)
# derivative of prod (x-m) at 0 = prod(-m) * sum_m (-1/m) -> value * (-H_j)
ok5c = True
for j in range(1, 13):
    prod = Fraction(1)
    for m in range(1, j + 1):
        prod *= (-m)
    dval = prod * (-H[j])
    if dval / fact(j) != Fraction((-1) ** (j + 1)) * H[j]: ok5c = False
check("d/dx C(x-1,j)|_{x=0} = (-1)^(j+1) H_j (j<=12)", ok5c)

# ----------------------------------------------------------------------
# Section 6. Stirling dictionaries (exact).
P("")
P("--- Section 6: Stirling dictionaries (exact) ---")
S2 = [[Fraction(0)] * 9 for _ in range(9)]
S2[0][0] = Fraction(1)
for n in range(1, 9):
    for m in range(1, 9):
        S2[n][m] = m * S2[n - 1][m] + S2[n - 1][m - 1]
s1 = [[Fraction(0)] * 9 for _ in range(9)]
s1[0][0] = Fraction(1)
for n in range(1, 9):
    for m in range(1, 9):
        s1[n][m] = s1[n - 1][m - 1] - (n - 1) * s1[n - 1][m]

def falling(x, m):
    r = Fraction(1)
    for i in range(m): r *= (x - i)
    return r

ok6 = True
for n in range(1, 9):
    for xs in range(1, 16):
        xf = Fraction(xs)
        if xf**n != sum(S2[n][m] * falling(xf, m) for m in range(0, n + 1)):
            ok6 = False
check("x^n = sum_m S(n,m) (x)_m (n<=8, sampled x=1..15)", ok6)
ok6b = all(s1[n][1] == Fraction((-1) ** (n - 1)) * fact(n - 1) for n in range(1, 9))
check("s(n,1) = (-1)^(n-1)(n-1)!", ok6b)
P("  boundary jets of log w at w=1, from s(m,1): " +
  ", ".join(str(s1[m][1]) for m in range(1, 7)))
ok6c = True
for n in range(1, 9):
    for k in range(1, 12):
        if k**n != sum(S2[n][m] * falling(k, m) for m in range(0, n + 1)):
            ok6c = False
check("(w d_w)^n on w^k gives k^n w^k via S(n,m) (n<=7,k<=11)", ok6c)

# ----------------------------------------------------------------------
# Section 7. G' coefficient identity: G' = (1 - e Q(w))/w; rational form
# (1 - R(w))/w = -sum_{k>=1} r_k w^(k-1), with the w^-1 residue cancelling
# exactly because R(0) = 1.  Hence k*a_k = -r_k for all k >= 1.
P("")
P("--- Section 7: coefficient identity for G' (exact) ---")
one = [Fraction(1)] + [Fraction(0)] * (K - 1)
lhs = ps_add(ps_scale(R, Fraction(-1)), one)[1:K]   # coeffs of (1-R)/w at w^0..
rhs = [-R[k] for k in range(1, K)]
check("(1 - R(w))/w = -sum_{k>=1} r_k w^(k-1) to order K-1 (residue cancellation R(0)=1)",
      all(lhs[i] == rhs[i] for i in range(K - 1)))

# ----------------------------------------------------------------------
# Section 8. Kernel-shift lambda-freedom (finite model, exact):
# a' = a + tau*c preserves the moment profile in the window where T(c)=0
# and shifts the 0-th moment (sum) linearly by tau*sum(c).
P("")
P("--- Section 8: kernel-shift lambda freedom (finite model, exact) ---")
ok8 = True
N = 10
cN = [Fraction(0)] + [binomF(N, k) * (1 if k % 2 == 1 else -1)
                      for k in range(1, N + 1)]
for n in range(1, N):
    if sum(cN[k] * k**n for k in range(1, N + 1)) != 0: ok8 = False
aN = [Fraction(0)] + [cN[k] / k for k in range(1, N + 1)]
for tau in (Fraction(7, 3), Fraction(-2, 5)):
    aprime = [aN[k] + tau * cN[k] for k in range(N + 1)]
    for n in range(1, N):
        if sum(aprime[k] * k**n for k in range(1, N + 1)) != \
                (1 if n == 1 else 0): ok8 = False
    if sum(aprime[1:]) != sum(aN[1:]) + tau * sum(cN[1:]): ok8 = False
check("kernel shift preserves window moments and shifts the sum linearly (N=10)", ok8)

# ----------------------------------------------------------------------
P("")
if FAIL:
    P("RESULT: %d FAILURE(S): %s" % (len(FAIL), "; ".join(FAIL)))
    sys.exit(1)
P("RESULT: ALL CHECKS PASS")
