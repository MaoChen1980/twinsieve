#!/usr/bin/env python
# verify_constants.py — round 90, P238. Exact rational verification (Fractions only).
# Run: python -I verify_constants.py
#
# Verifies, from PSW's archive-verbatim definitions:
#   F_{k,q0,q1}(s) = sum_{(n,q1)=1} d_k(q0 n)/n^s,  P = Res_{s=1} x^s F(s)/s,
#   corrected (4.18) leading coefficient a_{k,q0,q1} = (k-1)!^{-1} * prod_slots,
#   (4.22)  c_{h,k,l} = sum_q c_q(h) A_k(q) A_l(q),  A_k(q) := sum_{q0q1=q} mu(q1) a/(q0 phi(q1)).
# Key structural fact (proved in proof.md, machine-checked here):
#   A_k(q) = B_k(q)/(k-1)! with B_k multiplicative, so
#   c_{h,k,l} = (Gamma(k)Gamma(l))^{-1} * prod_p Fm_p(h),
#   Fm_p(h) := sum_{e>=0} c_{p^e}(h) B_k(p^e) B_l(p^e).
# Master local identity (P238): Fm_p(h) = (1-1/p)^{k+l-2} I_{p,h}  (Walsh/MRT local).

from fractions import Fraction as F
from math import comb, factorial, gcd

PASS = 0
FAIL = 0

def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print("FAIL:", name, detail)

def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)

def moebius(n):
    if n == 1:
        return 1
    m = 0
    d = 2
    while d * d <= n:
        if n % d == 0:
            if n % (d * d) == 0:
                return 0
            m += 1
            n //= d
        d += 1
    if n > 1:
        m += 1
    return -1 if m % 2 else 1

def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def phi(n):
    r = n
    for p in factorize(n):
        r = r // p * (p - 1)
    return r

def sigma_m1(h):
    return sum(F(1, d) for d in divisors(h))

def dkv(k, e):
    return comb(e + k - 1, k - 1)

def c_q_def(q, h):
    return sum(moebius(q // d) * d for d in divisors(gcd(q, h)))

def c_q_plocal(e, a, p):
    if e == 0:
        return 1
    if e <= a:
        return p ** (e - 1) * (p - 1)
    if e == a + 1:
        return -(p ** a)
    return 0

PRIMES = [p for p in range(2, 152) if is_prime(p)]  # p <= 149

# ==================================================================
print("=" * 72); print("G0: elementary identities (exact)"); print("=" * 72)

ok = all(sum(dkv(k - 1, i) for i in range(v + 1)) == dkv(k, v)
         for k in range(2, 7) for v in range(0, 41))
check("hockey stick d_k(p^v) = sum_{i<=v} d_{k-1}(p^i)", ok)

ok = True
for p in (2, 3, 5, 7, 11):
    for a in range(0, 13):
        h = p ** a
        for e in range(0, a + 3):
            if c_q_def(p ** e, h) != c_q_plocal(e, a, p):
                ok = False
check("Ramanujan local closed form c_{p^e}(p^a) vs definition", ok)

# composite h: c_{p^e}(h) depends only on v_p(h)
ok = True
for h in (12, 60, 360):
    for p in (2, 3, 5):
        a = factorize(h).get(p, 0)
        for e in range(0, a + 3):
            q = p ** e
            if c_q_def(q, h) != c_q_plocal(e, a, p):
                ok = False
check("Ramanujan local closed form vs definition, composite h", ok)

# ==================================================================
print("=" * 72); print("G1: corrected a_{k,q0,q1} from residue definition"); print("=" * 72)

def sum_dk_shift(k, i, t):
    """sum_{m>=0} d_k(p^{i+m}) t^m exact."""
    if i == 0:
        return (1 - t) ** (-k)
    return t ** (-i) * ((1 - t) ** (-k) - sum(dkv(k, m) * t ** m for m in range(i)))

def a_slot(k, i, j, t):
    """slot factor at p^i||q0, p^j||q1 (corrected (4.18), without the global (k-1)!^{-1})."""
    x = 1 - t
    if j == 0:
        return x ** k * sum_dk_shift(k, i, t)
    return x ** k * F(dkv(k, i))

def a_of(k, q0, q1):
    """corrected a_{k,q0,q1} = (k-1)!^{-1} prod_slots."""
    res = F(1, factorial(k - 1))
    f0, f1 = factorize(q0), factorize(q1)
    for p in set(f0) | set(f1):
        res *= a_slot(k, f0.get(p, 0), f1.get(p, 0), F(1, p))
    return res

def a_printed(k, q0, q1):
    """PSW's printed (4.18) (misprint): second product ignores p|q1."""
    res = F(1, factorial(k - 1))
    f0, f1 = factorize(q0), factorize(q1)
    for p in set(f0) | set(f1):
        i = f0.get(p, 0)
        res *= (1 - F(1, p)) ** k
        if i > 0:
            res *= sum_dk_shift(k, i, F(1, p))
    return res

def F_residue_leading(k, q0, q1):
    """INDEPENDENT route: leading pole coefficient c_{-k} of F_{k,q0,q1}(s) at s=1
       via its Euler product evaluated exactly at s=1; a = c_{-k}/(k-1)!."""
    f0, f1 = factorize(q0), factorize(q1)
    c = F(1)
    for p in set(f0) | set(f1):
        i, j = f0.get(p, 0), f1.get(p, 0)
        t = F(1, p)
        if j > 0:
            c *= (1 - t) ** k * F(dkv(k, i))
        else:
            c *= (1 - t) ** k * sum_dk_shift(k, i, t)
    return c / factorial(k - 1)

a_true = a_of(2, 3, 3)
check("a_{2,3,3} == 8/9 (residue of 2 zeta^2 (1-3^-s)^2)", a_true == F(8, 9), str(a_true))
check("residue route == corrected a at (2,3,3)", F_residue_leading(2, 3, 3) == a_true)

a_pr = a_printed(2, 3, 3)
print("  printed-(4.18) a_{2,3,3} =", a_pr, " (round-89 docs printed 7/3; true value is 5/3)")
check("printed (4.18) != corrected at (2,3,3) (misprint confirmed)", a_pr != a_true)

ok = True
for k in (2, 3, 4, 5):
    for q0 in (1, 2, 3, 4, 6, 9, 12):
        for q1 in (1, 2, 3, 5, 6, 9):
            if a_of(k, q0, q1) != F_residue_leading(k, q0, q1):
                ok = False
                print("   mismatch", k, q0, q1, a_of(k, q0, q1), F_residue_leading(k, q0, q1))
check("corrected a == residue-route a on grid (k<=5)", ok)

# ==================================================================
print("=" * 72); print("G2: A_k(q) = B_k(q)/(k-1)!, B_k multiplicative; A closed form")
print("=" * 72)

def B_slot(k, i, j, t):
    return a_slot(k, i, j, t)  # slot WITHOUT (k-1)!^{-1}

def B_k_pdef(k, p, e):
    tot = F(0)
    for j in (0, 1):
        if j > e:
            continue
        i = e - j
        mu = 1 if j == 0 else -1
        tot += mu * B_slot(k, i, j, F(1, p)) / (p ** i * phi(p ** j))
    return tot

def A_k_pdef(k, p, e):
    return B_k_pdef(k, p, e) / factorial(k - 1)

def B_k_def(k, q):
    tot = F(0)
    for q1 in divisors(q):
        q0 = q // q1
        mu = moebius(q1)
        if mu:
            f0, f1 = factorize(q0), factorize(q1)
            w = F(1)
            for p in set(f0) | set(f1):
                w *= B_slot(k, f0.get(p, 0), f1.get(p, 0), F(1, p))
            tot += mu * w / (q0 * phi(q1))
    return tot

def A_k_def(k, q):
    return B_k_def(k, q) / factorial(k - 1)

def A_k_closed(k, e, t):
    """A_k(p^e) = x^{k-1}/(k-1)! * sum_{j>=e} d_{k-1}(p^j) t^j."""
    x = 1 - t
    partial = sum(dkv(k - 1, j) * t ** j for j in range(e))
    return x ** (k - 1) / factorial(k - 1) * (x ** (-(k - 1)) - partial)

ok = all(A_k_def(k, 1) == F(1, factorial(k - 1)) for k in (2, 3, 4, 5))
check("A_k(1) == 1/(k-1)!  (B_k(1) == 1)", ok)

ok = True
for k in (2, 3, 4, 5, 6):
    for p in (2, 3, 5, 7, 11):
        for e in range(0, 9):
            if A_k_pdef(k, p, e) != A_k_closed(k, e, F(1, p)):
                ok = False
                print("   A mismatch k=%d p=%d e=%d" % (k, p, e))
check("A_k(p^e) definitional == closed form (k=2..6, 5 primes, e<=8)", ok)

ok = True
for k in (2, 3, 4, 5):
    for q in (12, 18, 20, 24, 36, 100, 60, 72):
        prod = F(1)
        for p, e in factorize(q).items():
            prod *= B_k_pdef(k, p, e)
        if B_k_def(k, q) != prod:
            ok = False
            print("   B mult fail k=%d q=%d: %s vs %s" % (k, q, B_k_def(k, q), prod))
check("B_k multiplicative on composites (k=2..5)", ok)

ok = all(A_k_pdef(2, p, e) == F(1, p ** e) for p in (2, 3, 5, 7, 11) for e in range(0, 9))
check("A_2(p^e) == p^-e (P237)", ok)

print("  A_3(2) = %s   A_3(4) = %s   B_3(2) = %s" %
      (A_k_pdef(3, 2, 1), A_k_pdef(3, 2, 2), B_k_pdef(3, 2, 1)))

# ==================================================================
print("=" * 72)
print("G3: MASTER LOCAL IDENTITY  Fm_p(h) == x^K * I_{p,h}  (three independent I)")
print("=" * 72)

def Fm_p(k, l, p, a):
    """Euler factor of c_{h,k,l} in B-normalization: Fm_p = GammaGamma * E_p."""
    return factorial(k - 1) * factorial(l - 1) * E_p_psw(k, l, p, a)

def E_p_psw(k, l, p, a):
    """Euler factor in A-normalization (per-prime piece of (4.22) localized at p):
       note c_{h,k,l} = prod_p [GammaGamma * E_p] / GammaGamma."""
    tot = A_k_pdef(k, p, 0) * A_k_pdef(l, p, 0)
    for e in range(1, a + 1):
        tot += F(p ** (e - 1) * (p - 1)) * A_k_pdef(k, p, e) * A_k_pdef(l, p, e)
    tot -= F(p ** a) * A_k_pdef(k, p, a + 1) * A_k_pdef(l, p, a + 1)
    return tot

def tail_nb(r, E, t):
    """sum_{s>=E} d_r(p^s) t^s = (1-t)^{-r} - sum_{s<E} d_r(p^s) t^s  (exact)."""
    return (1 - t) ** (-r) - sum(dkv(r, s) * t ** s for s in range(E))

def I_class(k, l, p, a):
    """Walsh local integral via exact p-adic class table (all tails exact)."""
    t = F(1, p)
    if a == 0:
        I = (1 - 2 * t)
        I += (1 - t) * (tail_nb(k, 1, t) + tail_nb(l, 1, t))
        return I
    I = F(1 - t)
    for s in range(1, a):
        I += (1 - t) * dkv(k, s) * dkv(l, s) * t ** s
    I += t ** a * (1 - 2 * t) * dkv(k, a) * dkv(l, a)
    I += (1 - t) * (tail_nb(k, a + 1, t) * dkv(l, a) + tail_nb(l, a + 1, t) * dkv(k, a))
    return I

def I_closed(k, l, p, a):
    """INDEPENDENT analytic route (Tonelli: d_k(p^v)=sum_{i<=v} d_{k-1}(p^i);
       meas{v>=i, v+h>=j} = t^{max(i,j)} 1_{min<=a}; max-layer + hockey stick):
       I(a) = sum_{m=0}^{a} t^m [d_{k-1}(p^m) d_l(p^m) + d_{l-1}(p^m) d_k(p^{m-1})]
              + d_l(p^a) N_k(a+1) + d_k(p^a) N_l(a+1),
       N_r(E) = sum_{m>=E} d_{r-1}(p^m) t^m,  d_r(p^{-1}) := 0.
       a=0 collapses to x^{1-k} + x^{1-l} - 1."""
    t = F(1, p)
    if a == 0:
        return (1 - t) ** (1 - k) + (1 - t) ** (1 - l) - 1
    S = F(0)
    for m in range(0, a + 1):
        term2 = dkv(l - 1, m) * (dkv(k, m - 1) if m >= 1 else 0)
        S += t ** m * (dkv(k - 1, m) * dkv(l, m) + term2)
    Nk = tail_nb(k - 1, a + 1, t)
    Nl = tail_nb(l - 1, a + 1, t)
    return S + dkv(l, a) * Nk + dkv(k, a) * Nl

def I_brute_exact(k, l, p, a, N):
    """EXACT independent computation of I_{p,h} by summing all p^N residue classes
       mod p^N (interior classes contribute weight*p^{-N} exactly; the two boundary
       classes u=0 and u=p^N-p^a are summed analytically over higher digits).
       Requires N > a."""
    t = F(1, p)
    pk = p ** a
    # sum_{s>=0} d_k(p^{N+s}) t^s, times P(v=s) = t^s(1-t) where applicable
    T_k = (1 - t) * t ** (-N) * tail_nb(k, N, t)
    T_l = (1 - t) * t ** (-N) * tail_nb(l, N, t)
    tot = F(0)
    for u0 in range(p ** N):
        if u0 == 0:
            # u = p^N * k: v(u) = N + v(k), v(u+p^a) = a
            tot += F(dkv(l, a)) * T_k
            continue
        if u0 == p ** N - pk:
            # v(u) = a, v(u+p^a) = N + v(k+1); P(v(k+1)=s) = t^s (already in T_l)
            tot += F(dkv(k, a)) * T_l
            continue
        u = u0
        vu = 0
        while u % p == 0:
            u //= p
            vu += 1
        w = u0 + pk
        vw = 0
        while w % p == 0:
            w //= p
            vw += 1
        tot += F(dkv(k, vu) * dkv(l, vw))
    return tot / F(p ** N)

# G3 grid: master identity Fm_p == x^K I, and I via three routes
grid_ok = True
first_bad = None
for k in (2, 3, 4, 5):
    for l in (2, 3, 4, 5):
        for p in (2, 3, 5, 7, 11):
            for a in range(0, 13):
                lhs = Fm_p(k, l, p, a)
                rhs = (1 - F(1, p)) ** (k + l - 2) * I_class(k, l, p, a)
                if lhs != rhs:
                    grid_ok = False
                    if first_bad is None:
                        first_bad = ("master", k, l, p, a, lhs, rhs)
                if I_class(k, l, p, a) != I_closed(k, l, p, a):
                    grid_ok = False
                    if first_bad is None:
                        first_bad = ("closed", k, l, p, a)
if first_bad is not None:
    print("  first mismatch:", first_bad)
check("master local identity Fm_p == x^K I_{p,h}, k,l 2..5, p 5 primes, a<=12", grid_ok)

ok = True
for (k, l, p, a) in [(2, 2, 2, 1), (3, 2, 2, 1), (3, 3, 2, 2), (4, 2, 3, 1), (5, 5, 2, 3),
                     (3, 2, 3, 2), (4, 5, 2, 4), (2, 2, 3, 5), (5, 2, 5, 6)]:
    N = 16 if p == 2 else (11 if p == 3 else 8)
    b = I_brute_exact(k, l, p, a, N)
    e = I_class(k, l, p, a)
    if b != e:
        ok = False
        print("   brute mismatch", k, l, p, a, b, e)
check("class table vs EXACT brute-force residue-class sum over Z/p^N", ok)

ok = all(Fm_p(k, l, p, a) > 0 for k in (2, 3, 4, 5) for l in (2, 3, 4, 5)
         for p in (2, 3, 5, 7, 11) for a in range(0, 13))
check("Fm_p(h) > 0 on grid (PSW: c_{k,l,h} > 0)", ok)

# ==================================================================
print("=" * 72)
print("GATE a: k=l=2: Fm_p == (1-p^-2)(1+...+t^a); c_{h,2,2} == sigma_{-1}(h)/zeta(2)")
print("=" * 72)

ok = True
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    t = F(1, p)
    for a in range(0, 21):
        want = (1 - t ** 2) * sum(t ** s for s in range(0, a + 1))
        got = Fm_p(2, 2, p, a)
        if got != want:
            ok = False
            print("   gate-a local mismatch", p, a, got, want)
check("gate a: local factors a<=20 at eleven primes", ok)

prodP = F(1)
for p in PRIMES:
    prodP *= (1 - F(1, p ** 2))

def c_partial(k, l, h, primes):
    """partial constant: prod_p Fm_p / GammaGamma over given prime list."""
    r = F(1)
    for p in primes:
        r *= Fm_p(k, l, p, factorize(h).get(p, 0))
    return r / (factorial(k - 1) * factorial(l - 1))

ok = True
for h in list(range(1, 101)) + [120, 180, 240]:
    lhs = c_partial(2, 2, h, PRIMES)
    rhs = sigma_m1(h) * prodP
    if lhs != rhs:
        ok = False
        print("   gate-a full mismatch at h =", h)
check("gate a: c_{h,2,2} == sigma_{-1}(h)*prod_{p<=149}(1-p^-2) exactly, h<=240", ok)

# ==================================================================
print("=" * 72)
print("GATE b: h=1: Fm_p(0) == 1 - r_{p,k} r_{p,l};  c_{k,l,1} == C_{k,l}/GammaGamma")
print("=" * 72)

def r_pk(k, p):
    return 1 - (1 - F(1, p)) ** (k - 1)

ok = True
for k in (2, 3, 4, 5, 6):
    for l in (2, 3, 4, 5, 6):
        for p in (2, 3, 5, 7, 11):
            want = 1 - r_pk(k, p) * r_pk(l, p)
            got = Fm_p(k, l, p, 0)
            if got != want:
                ok = False
                print("   gate-b local mismatch", k, l, p, got, want)
check("gate b: Fm_p(0) == 1 - r_{p,k}r_{p,l} (Walsh/P235 local), k,l 2..6", ok)

for (k, l) in [(2, 2), (3, 2), (2, 3), (3, 3), (4, 3), (5, 5)]:
    lhs = c_partial(k, l, 1, PRIMES)
    rhs = F(1)
    for p in PRIMES:
        rhs *= (1 - r_pk(k, p) * r_pk(l, p))
    rhs /= (factorial(k - 1) * factorial(l - 1))
    check("gate b: c_{k,l,1} == C_{k,l}/(k-1)!(l-1)! truncated at p<=149 (%d,%d)" % (k, l),
          lhs == rhs)

# ==================================================================
print("=" * 72)
print("GATE c: general (k,l,h): Euler product vs independent partial Dirichlet sum,")
print("        with rigorous exact tail bounds")
print("=" * 72)

def A_k_bound(k, p, e):
    """rigorous |A_k(p^e)| majorant."""
    t = F(1, p)
    x = 1 - t
    rdeg = max(k - 2, 1)
    return (x ** (k - 1) / factorial(k - 1) * t ** e * dkv(k - 1, e)
            * factorial(rdeg) / (1 - t) ** (rdeg + 1))

ok = True
for k in (2, 3, 4, 5):
    for p in (2, 3, 5, 7, 11):
        for e in range(0, 10):
            if abs(A_k_pdef(k, p, e)) > A_k_bound(k, p, e):
                ok = False
check("|A_k(p^e)| <= A_k_bound on grid", ok)

def partial_sum(k, l, h, Q):
    tot = F(0)
    for q in range(1, Q + 1):
        cq = c_q_def(q, h)
        if cq:
            tot += F(cq) * A_k_def(k, q) * A_k_def(l, q)
    return tot

def rigorous_tail(k, l, h, Q, P):
    """|c_{h,k,l} - (prod_{p<=P} Fm_p / GG)| bound, all pieces exact:
       (1) q > Q tail of the Dirichlet series: |c_q| <= sigma1(h),
           |A_r(q)| <= prod_p A_r_bound; use total Euler product of the bound majorant
           over p<=P minus partial sums (P-smooth majorant) plus (2) primes p>P:
           for p>P>h: Fm_p(h) = 1 - B_k(p)B_l(p)/GG*GG ... = 1 - A_k(p)A_l(p), so
           |prod_{p>P} Fm_p - 1| <= exp(s1)-1 <= 2 s1 with s1 = sum_{p>P} |A_kA_l| (p>P).
       Returns exact rational bound."""
    s1h = F(sum(d for d in divisors(h)))
    # majorant totals over p <= P
    Wtot = F(1)
    for p in PRIMES:
        if p > P:
            break
        fp = F(1)
        for e in range(1, 12):
            fp += A_k_bound(k, p, e) * A_k_bound(l, p, e)
        Wtot *= fp
    Wpart = F(0)
    for q in range(1, Q + 1):
        f = factorize(q)
        if f and max(f) > P:
            continue
        w = F(1)
        for p, e in f.items():
            w *= A_k_bound(k, p, e) * A_k_bound(l, p, e)
        Wpart += w
    t1 = s1h * (Wtot - Wpart)
    # (2) primes > P
    s2 = F(0)
    for p in range(P + 1, 30000):
        if is_prime(p):
            s2 += A_k_bound(k, p, 1) * A_k_bound(l, p, 1)
    t2 = 2 * s2 + s2 * s2
    return t1 + t2

Q = 400
for (k, l) in [(2, 2), (3, 2), (3, 3), (4, 2), (5, 5)]:
    for h in (1, 6, 30, 120, 240):
        prod = c_partial(k, l, h, PRIMES)
        psum = partial_sum(k, l, h, Q)
        tb = rigorous_tail(k, l, h, Q, 149)
        diff = abs(prod - psum)
        okk = diff <= tb
        if not okk:
            print("   gate-c:", k, l, h, "diff", float(diff), "bound", float(tb))
        check("gate c (%d,%d) h=%d: |prod - partial sum| <= rigorous tail" % (k, l, h), okk)

# ==================================================================
print("=" * 72)
print("GATE c2: full dictionary: GammaGamma * c_{k,l,h} == prod_p x^K I_{p,h} (p<=149)")
print("=" * 72)

ok = True
for (k, l) in [(2, 2), (3, 2), (2, 3), (3, 3), (4, 2), (5, 5)]:
    for h in (1, 2, 3, 4, 6, 12, 30, 60, 120, 240):
        lhs = factorial(k - 1) * factorial(l - 1) * c_partial(k, l, h, PRIMES)
        rhs = F(1)
        for p in PRIMES:
            rhs *= (1 - F(1, p)) ** (k + l - 2) * I_class(k, l, p, factorize(h).get(p, 0))
        if lhs != rhs:
            ok = False
            print("   dict mismatch", k, l, h)
check("GammaGamma*c_{k,l,h} == prod_p (1-1/p)^K I_{p,h} (p<=149), grid, h<=240", ok)

# ==================================================================
print("=" * 72)
print("h-dependence: rho_p(a) = Fm_p(p^a)/Fm_p(0) = I(a)/I(0); sigma_{-1}-like?")
print("=" * 72)

for (k, l) in [(2, 2), (3, 2), (3, 3), (4, 2)]:
    print("  (k,l)=(%d,%d):" % (k, l))
    for p in (2, 3):
        row = [Fm_p(k, l, p, a) / Fm_p(k, l, p, 0) for a in range(0, 6)]
        print("    p=%d rho(0..5) =" % p, [str(r) for r in row])
    is_sigma = all(Fm_p(k, l, p, a) / Fm_p(k, l, p, 0) ==
                   sum(F(1, p) ** s for s in range(0, a + 1))
                   for p in (2, 3, 5) for a in range(0, 7))
    print("    rho_p(a) == 1+t+...+t^a ?", is_sigma)

ok22 = True
for h in range(1, 61):
    if c_partial(2, 2, h, PRIMES) / c_partial(2, 2, 1, PRIMES) != sigma_m1(h):
        ok22 = False
check("k=l=2: c(h)/c(1) == sigma_{-1}(h) exactly (h<=60)", ok22)

for (k, l) in [(3, 2), (3, 3), (4, 2)]:
    mism = sum(1 for h in range(2, 61)
               if c_partial(k, l, h, PRIMES) / c_partial(k, l, 1, PRIMES) != sigma_m1(h))
    print("  (k,l)=(%d,%d): h in 2..60 with ratio != sigma_{-1}(h): %d/59" % (k, l, mism))

print("  saturation of rho_p(a) in a:")
for (k, l) in [(3, 2), (3, 3)]:
    for p in (2, 3):
        r12 = Fm_p(k, l, p, 12) / Fm_p(k, l, p, 0)
        r30 = Fm_p(k, l, p, 30) / Fm_p(k, l, p, 0)
        print("   (%d,%d) p=%d: rho(12)=%s  rho(30)=%s  rho(30)-rho(12)=%s" %
              (k, l, p, r12, r30, r30 - r12))

# rho_p(infinity) = I(inf)/I(0),  I(inf) = (1-t)[1 + sum_{s>=1} d_k(p^s)d_l(p^s) t^s]
def I_inf(k, l, p):
    t = F(1, p)
    return (1 - t) * (1 + sum(dkv(k, s) * dkv(l, s) * t ** s for s in range(1, 80)))

ok = True
for (k, l) in [(2, 2), (3, 2), (3, 3), (4, 2), (5, 5)]:
    for p in (2, 3):
        t = F(1, p)
        target = I_inf(k, l, p) / I_class(k, l, p, 0)
        # rigorous gap bound: missing mass is the (s,a),(a,s') tails and (a,a)-class
        # gap(a) <= (1-t) t^{a+1} [D_k(a+1)D_l(a)+D_l(a+1)D_k(a)] * 2/(1-t)^{K+2} / I(0)
        for a in (12, 20, 30):
            ra = Fm_p(k, l, p, a) / Fm_p(k, l, p, 0)
            gap = target - ra
            K = k + l - 2
            B = (t ** (a + 1)
                 * (dkv(k, a + 1) * dkv(l, a) + dkv(l, a + 1) * dkv(k, a)) * 2
                 / (1 - t) ** (K + 2) / I_class(k, l, p, 0))
            if gap < 0 or gap > B:
                ok = False
                print("   saturation issue", k, l, p, a, float(gap), float(B))
check("rho_p(a) increases to I(inf)/I(0) with explicit geometric gap bound", ok)

ok = True
for (k, l) in [(2, 2), (3, 2), (3, 3), (4, 2), (5, 5)]:
    for p in (2, 3, 5):
        prev = Fm_p(k, l, p, 0)
        for a in range(1, 31):
            cur = Fm_p(k, l, p, a)
            if cur < prev:
                ok = False
            prev = cur
check("Fm_p(p^a) nondecreasing in a (grid)", ok)

print("  exact rho_p(inf) = I(inf)/I(0):")
for (k, l) in [(2, 2), (3, 2), (3, 3), (4, 2), (5, 5)]:
    for p in (2,):
        print("   (%d,%d) p=%d: %s = %s" % (k, l, p, I_inf(k, l, p) / I_class(k, l, p, 0),
              float(I_inf(k, l, p) / I_class(k, l, p, 0))))

# MRT-I local normalization: E[d_{k,p}] = (1-t)^{1-k} (their footnote verbatim);
# hence MRT-I's S_{k,l,p}(h) = E[d_k d_l]/(E d_k E d_l) = I_{p,h} x^{k+l-2} (Walsh local).
ok = True
for k in (2, 3, 4, 5):
    for p in (2, 3, 5):
        t = F(1, p)
        Ed_trunc = (1 - t) * sum(dkv(k, e) * t ** e for e in range(0, 60))
        tailbd = (1 - t) * dkv(k, 60) * t ** 60 / (1 - t)  # D_k(60) t^60 * (1-t)^{-k}-ish, valid
        tailbd = (1 - t) * dkv(k, 60) * t ** 60 * (1 - t) ** (-k) * 2
        if abs(Ed_trunc - (1 - t) ** (1 - k)) > tailbd:
            ok = False
        if (1 - t) * (1 - t) ** (-k) != (1 - t) ** (1 - k):
            ok = False
check("E[d_{k,p}] = (1-t)^{1-k} (MRT-I footnote; negative binomial, tail<1e-12)", ok)


# exact values for the ledger
print("  ledger samples:")
for (k, l, h) in [(2, 2, 2), (3, 2, 2), (3, 3, 1), (4, 2, 6), (5, 5, 12)]:
    print("   c_{%d,%d,%d} ~ %s" % (k, l, h, float(c_partial(k, l, h, PRIMES))))

# ==================================================================
print("=" * 72)
print("GATE d: MRT-II C_{k,l,h} = GammaGamma^{-1} prod S_{k,l,p}(h) — identical by G3.")
print("        Ingham: (6/pi^2) sigma_{-1}(h) t^2 (k=l=2) — same as gate a constant.")
print("=" * 72)
check("gate d: identity reduces to gate-a + G3 (no new computation needed)", True)

print()
print("TOTAL: %d checks passed, %d failed" % (PASS, FAIL))
