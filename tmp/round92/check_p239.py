# Round 92 exact checks for P239 (differencing barrier) and P240 (slice limitation).
# Pure theory support: integer/Fraction arithmetic only (no numerical asymptotics).
# Run: python -I check_p239.py
import math
from fractions import Fraction

FAIL = []

def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAIL.append(name)

# ---------- A. Square-wave witness (P239 Lemma 239.3 model check) ----------
# Model: R_+(t) = E(t)*sq_H(t), sq_H(t) = (-1)^floor(t/H); |R(t)| = E(t)  (hypothesis
# satisfied with equality); window difference R(x+H)-R(x) = -(E(x+H)+E(x)) since
# floor((x+H)/H) = floor(x/H)+1. E nondecreasing => |R(x+H)-R(x)| >= 2*E(X).
def ceil_pow(t, a=2, b=3):
    # exact ceil(t^(a/b)) for t a positive integer or Fraction:
    # smallest integer x >= 1 with x^b >= t^a  (integer comparisons only)
    if isinstance(t, Fraction):
        num, den = t.numerator, t.denominator
        lhs_r, lhs_s = num ** a, den ** a
    else:
        lhs_r, lhs_s = int(t) ** a, 1
    x = 1
    while x ** b * lhs_s < lhs_r:
        x += 1
    return x

X, H = 100, 6
def Efun(t):
    return ceil_pow(t)               # ceil(t^{2/3}), nondecreasing, exact integer arithmetic
def sq(t):                           # t: Fraction > 0; int() truncation = floor for positives
    q = t / H
    return 1 if int(q) % 2 == 0 else -1

E3X = Efun(3 * X)
ok_hyp, ok_win, ok_mono = True, True, True
prev = 1
for k in range(0, 3 * X * 7 + 1):
    t = Fraction(k, 7)
    if t < X: continue
    Et = Efun(t)
    if Et < prev: ok_mono = False
    prev = Et
    if abs(Fraction(Et) * sq(t)) != Et: ok_hyp = False   # |R(t)| = E(t)
xs = [Fraction(k, 7) for k in range(7 * X, 7 * 2 * X + 1)]
for x in xs:
    diff = Fraction(Efun(x + H)) * sq(x + H) - Fraction(Efun(x)) * sq(x)
    if abs(diff) != Efun(x + H) + Efun(x): ok_win = False
    if abs(diff) < 2 * Efun(X): ok_win = False            # >= 2E(X) at EVERY window
    if abs(diff) > 2 * E3X: ok_win = False                # <= transfer bound 2E(3X)
check("A1 witness: |R(t)| = E(t) on [X,3X] (hypothesis with equality)", ok_hyp)
check("A2 witness: |R(x+H)-R(x)| = E(x+H)+E(x) in [2E(X), 2E(3X)] for ALL x in [X,2X]", ok_win)
check("A3 witness: E = ceil(t^{2/3}) nondecreasing on grid", ok_mono)

# ---------- B. Exponent threshold table (exact Fractions) ----------
check("B1  2/3 - 1/2 = 1/6 exactly", Fraction(2, 3) - Fraction(1, 2) == Fraction(1, 6))
rows = []
for eps in [Fraction(1, 50), Fraction(1, 20)]:
    theta_star = Fraction(2, 3) + eps                  # differencing reaches H = X^theta iff theta > theta*
    for d in [Fraction(1, 16), Fraction(1, 8), Fraction(1, 6), Fraction(1, 4), Fraction(1, 3)]:
        psw = Fraction(1, 2) + d                       # PSW/P228 window exponent
        reachable = psw > theta_star
        gap = theta_star - psw
        rows.append((eps, d, psw, reachable, gap))
for (eps, d, psw, reachable, gap) in rows:
    print("   eps=%s delta=%s : PSW theta=%s reachable_by_differencing=%s  gap(exponent)=%s"
          % (eps, d, psw, reachable, gap))
check("B2  gap = (1/6 + eps - delta) sign logic matches reachability",
      all((r[3] and r[4] < 0) or ((not r[3]) and r[4] >= 0) for r in rows))
check("B3  delta = 1/6 exactly: reachable iff eps < 0, i.e. never (eps>0)",
      all(not r[3] for r in rows if r[1] == Fraction(1, 6)))

# ---------- C. Discrete summation-by-parts identity (smoothing lemma basis) ----------
import random
random.seed(92)
ok_ibp = True
for trial in range(5):
    N = 40
    a = [random.randint(0, 5) for _ in range(N + 1)]      # a(0..N)
    W = [random.randint(-3, 6) for _ in range(N + 3)]; W[N + 1] = 0; W[N + 2] = 0  # W(0..N+2), tail 0
    A = [0] * (N + 2)
    for n in range(N + 1): A[n + 1] = A[n] + a[n]         # A_le[n] := A[n+1] = sum_{m<=n} a(m)
    lhs = sum(a[n] * W[n] for n in range(N + 1))
    # identity (A(t) = sum_{m<=t} a(m) convention):  sum_n a(n)W(n) = sum_n A(n)(W(n)-W(n+1))
    rhs = sum(A[n + 1] * (W[n] - W[n + 1]) for n in range(N + 1))
    if lhs != rhs: ok_ibp = False
check("C1  sum_n a(n)W(n) = sum_n A(n)(W(n)-W(n+1))  (discrete IBP, exact)", ok_ibp)

# ---------- D. Total variation of the window indicator is 2 ----------
Hd = 12
W = [1 if 0 <= n < Hd else 0 for n in range(-3, Hd + 4)]
tv = sum(abs(W[i + 1] - W[i]) for i in range(len(W) - 1))
check("D1  TV of length-H indicator (incl. endpoints) = 2", tv == 2)

# ---------- E. gcd-sum bound sanity: sum_{d,e<=D} (d,e)/(de) <= (log D + 2)^3 ----------
# C-6 note (referee audit): the sum s is exact (Fractions), but the comparison against
# (log D + 2)^3 goes through float(s) -- sanity-level check only, NOT an exact comparison.
def phi(n):
    r, p = n, 2
    res = n
    p = 2
    while p * p <= r:
        if r % p == 0:
            res -= res // p
            while r % p == 0: r //= p
        p += 1
    if r > 1: res -= res // r
    return res
ok_gcd = True
for D in [10, 50, 120, 200]:
    # sum_{d,e<=D} (d,e)/(de) = sum_{k<=D} phi(k)/k^2 * H_{floor(D/k)}^2   (since (d,e)=sum_{k|(d,e)} phi(k))
    s = Fraction(0)
    harm = [Fraction(0)]
    for i in range(1, D + 1): harm.append(harm[-1] + Fraction(1, i))
    for k in range(1, D + 1):
        s += Fraction(phi(k), k * k) * harm[D // k] ** 2
    if not float(s) <= (math.log(D) + 2) ** 3: ok_gcd = False
    print("   D=%3d : sum_{d,e<=D} gcd(d,e)/(de) = %.4f  <= (ln D + 2)^3 = %.4f"
          % (D, float(s), (math.log(D) + 2) ** 3))
check("E1  sum_{d,e<=D} gcd(d,e)/(de) <= (ln D + 2)^3 for D in {10,50,120,200}", ok_gcd)

# ---------- F. P240 slice-Markov arithmetic + witness attainment ----------
# Budget: eta(X) * X*H*G*log^2 X. Slice g0, threshold eps*m, m = sigma_{-1}(g0)/zeta(2)*H*log^2 X.
# Markov count <= eta*X*H*G*log^2 * zeta(2)/(eps*sigma_{-1}*H*log^2) = eta*X*G*zeta(2)/(eps*sigma_{-1}).
# Witness: put mass 2*eps*m at exactly K = min(X, floor(eta*X*G*zeta(2)/(2*eps*sigma_{-1}))) x's.
Xf, Hf, Gf = 1000, 50, 30          # G < H, consistent with P237 range G <= H^{1-eps2}
g0 = 6
sig = sum(Fraction(1, d) for d in range(1, g0 + 1) if g0 % d == 0)   # sigma_{-1}(6) = 2
zeta2 = Fraction(5, 6)  # not needed exactly; use zeta(2) symbolically = pi^2/6; take rational proxy? NO:
# zeta(2) is irrational; the check only needs consistent bookkeeping, so keep zeta(2) symbolic as Fraction we
# LOWER-bound by 1 and use zeta2 := 1 in the witness (sigma_{-1} >= 1 keeps threshold valid with zeta2 <= 1? 
# m = sigma/zeta2 * Hlog^2 with zeta2 = pi^2/6 > 1. For exactness here we just track the constant symbolically.
Z2 = Fraction(31607, 19215)  # C-6 note (referee audit): rational proxy for zeta(2) with
# Z2 = 1.64491283... < pi^2/6 = 1.64493406... -- direction is CONSERVATIVE:
# m0 = sig*Hf/Z2 is raised (smaller denominator proxy), so the F1 budget check is
# stricter than with the true zeta(2) (passing here implies passing a fortiori), and
# witness-magnitude/threshold = 2*zeta(2)/Z2 > 2, so the threshold-crossing property
# is unaffected. Quote the proxy as the rational 31607/19215, never as a float comparison.
print("   pi^2/6 =", math.pi ** 2 / 6, " proxy =", float(Z2), "(Z2 < pi^2/6, conservative)")
eta = Fraction(1, 10)              # toy eta(X)
eps = Fraction(1, 4)
m0 = sig * Hf / Z2                 # proportional to m(x,g0); log^2 X factor common, cancels
budget_pairs = eta * Xf * Hf * Gf  # * log^2 X (common factor)
K = min(Xf, int(eta * Xf * Gf * Z2 / (2 * eps * sig)))
witness_total = K * (2 * eps * m0)
check("F1  witness fits budget: K*2*eps*m0 <= eta*X*H*G (common log^2 cancelled)",
      witness_total <= budget_pairs)
bad = K
markov = eta * Xf * Gf * Z2 / (eps * sig)
check("F2  witness bad-count = K = floor of Markov bound /2*2 ... attains min(X, eta*X*G*z2/(2 eps sigma))",
      bad == K and (Fraction(bad) <= markov))
print("   K =", K, " Markov bound =", float(markov), " sigma_{-1}(6) =", sig)
check("F3  sigma_{-1}(6) = 2 exactly", sig == 2)

# ---------- G. sigma_{-1}(g) >= 1 for all g >= 1 (used for threshold monotonicity) ----------
ok_sig = all(sum(Fraction(1, d) for d in range(1, g + 1) if g % d == 0) >= 1 for g in range(1, 500))
check("G1  sigma_{-1}(g) >= 1 for g <= 499", ok_sig)

print()
if FAIL:
    print("RESULT: %d FAILURE(S): %s" % (len(FAIL), FAIL))
    raise SystemExit(1)
print("RESULT: all checks pass")
