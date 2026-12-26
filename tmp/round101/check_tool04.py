# check_tool04.py — round101 tool04 (GL(3)xGL(2) beta / alpha) consistency checks.
# Pure integer/Fraction/complex-arithmetic verification of paper-proved lemmas and
# of the exact arithmetic in the budget sign table. NOT evidence for any theorem:
# each PASS certifies only that the finite check matches the stated paper lemma.
# Run: python -I check_tool04.py
import cmath
from fractions import Fraction
from math import tau

PASS = 0
FAIL = 0

def check(name, ok):
    global PASS, FAIL
    if ok:
        PASS += 1
        print(f"PASS {name}")
    else:
        FAIL += 1
        print(f"FAIL {name}")

def eq(t, q):
    # additive character e_q(t) = exp(2*pi*i*t/q), exact branch via cmath on Fraction
    return cmath.exp(2j * cmath.pi * float(t % q) / q)

def kl2(a, q):
    # Kl_2(a; q) = (1/q) * sum_{x,y mod q, xy == a (q)} e_q(x + y)
    s = 0j
    for x in range(q):
        for y in range(q):
            if (x * y - a) % q == 0:
                s += eq(x + y, q)
    return s / q

def delta_is(a, b, q):
    # additive delta delta_q(a - b) = (1/q) sum_{h mod q} e_q(h*(a-b))
    s = 0j
    for h in range(q):
        s += eq(h * (a - b), q)
    return (s / q).real

def num_divisors(q):
    return sum(1 for d in range(1, q + 1) if q % d == 0)

# ---- Lemma T101-L1(i): Kloosterman CRT factorization (correct form) --------
# For (q1,q2)=1: with c1 := q2^{-1} mod q1, c2 := q1^{-1} mod q2,
#   Kl2(a; q1*q2) == Kl2(a*c1^2 mod q1; q1) * Kl2(a*c2^2 mod q2; q2)
# (the NAIVE form Kl2(a;Q)=Kl2(a1;q1)Kl2(a2;q2) is false; see naive guard below)
def bezout(q1, q2):
    # sigma1*q1 + sigma2*q2 = 1  (sigma2 typically negative)
    for s1 in range(q2):
        if (s1 * q1) % q2 == 1:
            s2 = (1 - s1 * q1) // q2
            assert s1 * q1 + s2 * q2 == 1
            return s1, s2
    raise RuntimeError

ok = True
for (q1, q2) in [(3, 5), (4, 9), (5, 7), (8, 3), (11, 6)]:
    Q = q1 * q2
    s1, s2 = bezout(q1, q2)          # s1 = q1^{-1} mod q2, s2 = q2^{-1} mod q1
    c1, c2 = s2 % q1, s1 % q2
    for a in (1, 2, 5, 13):
        lhs = kl2(a, Q)
        rhs = kl2(a * c1 * c1 % q1, q1) * kl2(a * c2 * c2 % q2, q2)
        if abs(lhs - rhs) > 1e-9 * Q:
            ok = False
            print("  mismatch", q1, q2, a, lhs, rhs)
check("T101-L1(i) Kl2 CRT factorization with Bezout twists (exact identity, finite check)", ok)

# guard: the naive factorization is FALSE (first-draft error caught by this script)
ok_false = False
q1, q2 = 3, 5
for a in (1, 2, 5, 13):
    if abs(kl2(a, q1 * q2) - kl2(a % q1, q1) * kl2(a % q2, q2)) > 1e-6:
        ok_false = True
check("T101-L1(i)-guard naive factorization falsified by witness (3,5,a)", ok_false)

# ---- Lemma T101-L1(ii): additive delta CRT factorization -------------------
# delta_q(a-b) == delta_q1(a-b) * delta_q2(a-b), (q1,q2)=1
ok = True
for (q1, q2) in [(3, 5), (4, 9), (5, 7)]:
    Q = q1 * q2
    for a in range(0, Q):
        for b in (0, 1, 3):
            lhs = delta_is(a, b, Q)
            rhs = delta_is(a, b, q1) * delta_is(a, b, q2)
            if abs(lhs - rhs) > 1e-9:
                ok = False
check("T101-L1(ii) delta symbol CRT factorization", ok)

# ---- Corollary consistency: Weil-form bound on composite moduli ------------
# |Kl2(a;q)| <= q^{1/2} * tau(q)   (statement sanity at small composite q)
ok = True
for q in (4, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30):
    for a in range(1, q):
        if abs(kl2(a, q)) > q ** 0.5 * num_divisors(q) + 1e-9:
            ok = False
            print("  Weil-form violation", q, a, abs(kl2(a, q)))
check("T101-L1(iii) Weil-form bound consistency |Kl2| <= sqrt(q)*tau(q), composite q", ok)

# ---- T101-P4 sign table: exact Fraction arithmetic -------------------------
# kappa(theta) = 2*theta - 1/3   (ledger ROUND66 formula T(x) = q^2/N, N = x^{1/3})
# theta = 1/2 + 1/46  (FKM level, prime moduli; fetched arXiv:1304.3199 abstract)
theta = Fraction(1, 2) + Fraction(1, 46)
kappa_formula = 2 * theta - Fraction(1, 3)          # ROUND66 formula version
kappa_example = Fraction(1, 3) + 2 * Fraction(1, 46)  # ROUND66 parenthetical version
# intentional probe: the two ledger readings are NOT equal (erratum candidate E-101);
# this line prints FLAG, not FAIL — the mismatch is a detected ledger inconsistency.
if kappa_formula == kappa_example:
    print("PASS ROUND66 kappa readings agree")
else:
    print(f"FLAG ROUND66 kappa readings differ: formula {kappa_formula} vs parenthetical {kappa_example}")

s_han = Fraction(3, 2) - Fraction(9, 7)    # Han arXiv:2612.09870 (fetched 2026-12-27)
s_huang = Fraction(3, 2) - Fraction(27, 20)  # 27/20 per Han's abstract (Huang; venue UNVERIFIED)

d_ks_7_64 = Fraction(7, 64)     # Kim-Sarnak: GL(2) bound (ledger ROUND46 #14)
d_gl2_5_34 = Fraction(5, 34)    # Kim-Shahidi GL(2), fetched from math/0409607 abstract today
d_gl3_5_14 = Fraction(5, 14)    # GL(3) folklore value: UNVERIFIED (Ann. Math. 155 (2002) not fetched)

print(f"  kappa_formula = {kappa_formula} = {float(kappa_formula):.6f}")
print(f"  kappa_example = {kappa_example} = {float(kappa_example):.6f}")
print(f"  s_han  = {s_han} = {float(s_han):.6f}")
print(f"  s_huang = {s_huang} = {float(s_huang):.6f}")

def Delta(s, kappa, d3):
    return s * kappa - d3 / 3

ok = True
for dname, d3 in [("7/64", d_ks_7_64), ("5/34", d_gl2_5_34), ("5/14", d_gl3_5_14)]:
    for kname, kap in [("formula", kappa_formula), ("example", kappa_example)]:
        for sname, s in [("han", s_han), ("huang", s_huang)]:
            D = Delta(s, kap, d3)
            print(f"  Delta({sname},{kname},d3={dname}) = {D} = {float(D):+.6f}  -> {'FLIP(>0)' if D > 0 else 'BLOCKED(<=0)'}")
# exact spot-check of one cell
check("P4 arithmetic: Delta(han,formula,5/14) == 3/14*49/69 - 5/42",
      Delta(s_han, kappa_formula, d_gl3_5_14) == Fraction(3, 14) * Fraction(49, 69) - Fraction(5, 42))

# flip thresholds s* = d3 / (3*kappa)
for dname, d3 in [("7/64", d_ks_7_64), ("5/34", d_gl2_5_34), ("5/14", d_gl3_5_14)]:
    for kname, kap in [("formula", kappa_formula), ("example", kappa_example)]:
        s_star = d3 / (3 * kap)
        print(f"  s*({dname},{kname}) = {s_star} = {float(s_star):.6f}")

# transfer-constant thresholds c_tr: Delta>0 iff c_tr > d3/(3*s*kappa)
print("  transfer-constant thresholds c_tr* = d3/(3*s*kappa):")
for dname, d3 in [("5/14", d_gl3_5_14)]:
    for kname, kap in [("formula", kappa_formula), ("example", kappa_example)]:
        for sname, s in [("han", s_han), ("huang", s_huang)]:
            ct = d3 / (3 * s * kap)
            print(f"    c_tr*({sname},{kname},d3={dname}) = {ct} = {float(ct):.6f}"
                  f"  -> {'attainable' if ct < 1 else 'unattainable (>=1)'}")
# exact spot-check of two threshold cells
check("P4 arithmetic: c_tr*(han,formula,5/14) == 805/1029",
      d_gl3_5_14 / (3 * s_han * kappa_formula) == Fraction(805, 1029))
check("P4 arithmetic: c_tr*(huang,formula,5/14) == 1150/1029",
      d_gl3_5_14 / (3 * s_huang * kappa_formula) == Fraction(1150, 1029))

print(f"\n{PASS} passed, {FAIL} failed")
raise SystemExit(0 if FAIL == 0 else 1)
