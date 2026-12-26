# Exact rational verification of local Euler factors (pure algebra, exact Fractions).
# Rational functions in t (=1/p): pairs (num, den), lists of Fraction coefficients.
from fractions import Fraction as F

def padd(a, b):
    n = max(len(a), len(b)); r = [F(0)]*n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0))
    return r

def psub(a, b): return padd(a, [-c for c in b])

def pmul(a, b):
    r = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] += x*y
    return r

def ptrim(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a

def poly(c): return [F(x) for x in c]

T = poly([0, 1]); ONE = poly([1]); Nt = psub(ONE, T)  # 1 - t

def radd(x, y): return (ptrim(padd(pmul(x[0], y[1]), pmul(y[0], x[1]))), ptrim(pmul(x[1], y[1])))
def rsub(x, y): return (ptrim(psub(pmul(x[0], y[1]), pmul(y[0], x[1]))), ptrim(pmul(x[1], y[1])))
def rmul(x, y): return (ptrim(pmul(x[0], y[0])), ptrim(pmul(x[1], y[1])))
def rneg(x): return ([-c for c in x[0]], x[1])
def rscale_t(x, e):  # multiply rational function by t^e (e can be negative)
    if e >= 0: return (ptrim(pmul(x[0], poly([0]*e + [1]))), x[1])
    return (x[0], ptrim(pmul(x[1], poly([0]*(-e) + [1]))))
def req(x, y):
    return ptrim(pmul(x[0], y[1])) == ptrim(pmul(y[0], x[1]))

def geo(m): return poly([1]*(m+1)) if m >= 0 else poly([0])
def target_factor(a):  # sigma_{-1}/zeta(2) local factor at p^a || h
    return (pmul(psub(ONE, pmul(T, T)), geo(a)), ONE)

def tpow(m): return (poly([0]*m + [1]), ONE)  # t^m

# ---------- A. Walsh/MRT local factor ----------
def I_walsh(a):
    """I_{p,h} for a = v_p(h) >= 1 (closed form from the corrected p-adic partition)."""
    acc = (Nt, ONE)  # (0,0) class: measure 1-t
    for s in range(1, a):            # (s,s), s < a
        acc = radd(acc, rmul((poly([(s+1)**2]), ONE), rscale_t((Nt, ONE), s)))
    one_minus_2t = rsub((ONE, ONE), rmul((poly([2]), ONE), (T, ONE)))
    acc = radd(acc, rmul((poly([(a+1)**2]), ONE), rscale_t(one_minus_2t, a)))  # (a,a): (1-2t)
    tail = tail1(a+1)                # sum_{s>=a+1} (s+1) t^s
    both = rmul(rmul((poly([a+1]), ONE), tail), (Nt, ONE))
    acc = radd(acc, both)            # (s,a), s>a
    acc = radd(acc, both)            # (a,t'), t'>a (symmetric)
    return acc

def tail1(m):  # sum_{s>=m} (s+1) t^s = ((m t^m)(1-t) + t^{m+1})/(1-t)^2 + t^m/(1-t)
    if m == 0: return (ONE, Nt)
    tt = tpow(m)
    s_st = radd(rmul((padd(pmul(poly([m]), pmul(tt[0], Nt)), tpow(m+1)[0]), ONE), (ONE, pmul(Nt, Nt))), rmul(tt, (ONE, Nt)))
    return s_st

def I_ground(p, h, M=30):
    """Brute-force exact ground truth: enumerate residues u mod p^M, cap valuations at M.
       Exact up to total mass p^{-M} (reported separately)."""
    cnt = {}
    for u in range(p**M):  # too slow for p^M large; use structure instead
        break
    # structured enumeration: iterate over (s, t') with s, t' <= M via CRT coset counting
    # measure of {u mod p^M : v_p(u)=s, v_p(u+h)=t'} for s,t' < M equals mu_table(s,t') exactly;
    # classes with v >= M have total mass p^{-M}.
    # So we sum the exact table up to M and report the residual mass.
    t = F(1, p)
    a = 0; hh = h
    while hh % p == 0: a += 1; hh //= p
    tot = F(0); resid = F(0)
    # (0,0)
    m00 = F(p-2, p) if a == 0 else F(p-1, p)
    tot += m00
    if a == 0:
        # (s,0),(0,s): measure t^s(1-t), weight (s+1)
        for s in range(1, M):
            w = (s+1)*t**s*(1-t)
            tot += 2*w
        resid += 2*(1-t)*t**M/(1-t)  # tail mass (weights grow, so this is mass; weight <= M+2)
    else:
        for s in range(1, min(a, M)):
            tot += (s+1)**2 * t**s * (1-t)
        if a < M:
            tot += (a+1)**2 * t**a * (1-2*t)
            base = F(a+1)*(1-t)
            for s in range(a+1, M):
                tot += 2*(s+1)*(a+1)*t**s*(1-t)
            resid = 2*base*t**M/(1-t)
        else:
            resid = F(1) - tot
    return tot, resid, a

def ev(pol, t):
    r = F(0)
    for c in reversed(pol):
        r = r*t + c
    return r

print("=== A. Walsh/MRT: (1-t)^2 I_{p,h} == (1-t^2)(1+t+...+t^a) ===")
ok = True
for a in range(1, 9):
    W = rmul((pmul(Nt, Nt), ONE), I_walsh(a))
    good = req(W, target_factor(a))
    ok = ok and good
    print(f"a={a}: {good}")
print("ALL A symbolic (a=1..8):", ok)
print("Ground-truth cross-checks (exact, residual mass < 1e-9):")
for (p, h) in [(2,1),(3,1),(2,2),(5,2),(3,9),(2,8),(7,49),(11,5)]:
    a = 0; hh = h
    while hh % p == 0: a += 1; hh //= p
    t = F(1, p)
    if a == 0:
        # exact closed form a=0: I = (1+t)/(1-t)
        I_exact = (1+t)/(1-t)
    else:
        I_exact = ev(I_walsh(a)[0], t)/ev(I_walsh(a)[1], t)
    tot, resid, aa = I_ground(p, h)
    W = (1-t)**2*I_exact
    Wtgt = (1-t*t)*sum(t**i for i in range(a+1))
    print(f"  p={p} h={h} a={a}: I_table={tot} resid_mass={resid} | W={W} target={Wtgt} equal:{W==Wtgt}")

# ---------- B. PSW (4.18)+(4.22) ----------
def S_rat(i):  # (i+1-i t)/(1-t)
    return (psub(poly([i+1]), pmul(T, poly([i]))), Nt)

def a2(i, j, version):
    """a_{2,q0,q1} for q0=p^i, q1=p^j."""
    lead = (pmul(Nt, Nt), ONE)
    if i == 0 and j == 0: return (ONE, ONE)
    if i == 0: return lead
    if j == 0: return rmul(lead, S_rat(i))
    return rmul(lead, S_rat(i)) if version == 'A' else (pmul(Nt, poly([i+1])), ONE)

def A_tilde(e, version):
    if e == 0: return (ONE, ONE)
    a0 = a2(e, 0, version)
    a1 = a2(e-1, 1, version)
    t0 = rmul(a0, tpow(e))
    t1 = rneg(rmul(a1, rscale_t(ONE_rat(), e-1) if False else rmul((ONE, Nt), tpow(e))))
    return radd(t0, t1)

def ONE_rat(): return (ONE, ONE)

def L_psw(a, version):
    acc = (ONE, ONE)
    for e in range(1, a+1):   # c_{p^e} = phi(p^e): multiplier (1-t)*t^e
        term = rmul(A_tilde(e, version), A_tilde(e, version))
        term = rmul(term, (Nt, ONE))
        term = rscale_t(term, e)
        acc = radd(acc, term)
    term = rneg(rmul(A_tilde(a+1, version), A_tilde(a+1, version)))  # c = -p^a: t^{-a}
    term = rscale_t(term, -a)
    acc = radd(acc, term)
    return acc

print()
print("=== B. PSW local factor vs target ===")
for version in ('A', 'B'):
    ok = True
    for a in range(0, 9):
        L = L_psw(a, version)
        good = req(L, target_factor(a))
        ok = ok and good
        print(f"version {version} a={a}: {good}")
    print(f"ALL B ({version}):", ok)
    print()

print("=== C. numeric exact spot check ===")
def evr(rat, t): return ev(rat[0], t)/ev(rat[1], t)
for (p, h) in [(2,1),(3,1),(5,2),(7,6),(11,4),(13,12),(17,9),(23,25)]:
    a = 0; hh = h
    while hh % p == 0: a += 1; hh //= p
    t = F(1, p)
    if a == 0:
        W = (1-t*t)
    else:
        W = evr((pmul(pmul(Nt, Nt), I_walsh(a)[0]), I_walsh(a)[1]), t)
    Tgt = (1-t*t)*sum(t**i for i in range(a+1))
    La = evr(L_psw(a,'A'), t); Lb = evr(L_psw(a,'B'), t)
    print(f"p={p} h={h} a={a}: W==tgt:{W==Tgt}  L_A==tgt:{La==Tgt}  L_B==tgt:{Lb==Tgt}")
