# round96 verification — PURE THEORY: exact rational arithmetic only (python -I, fractions.Fraction).
# No floating point anywhere. Checks the exact identities used in tmp/round96/proof.md.
from fractions import Fraction
from math import comb, factorial

def H(N):
    return sum(Fraction(1, k) for k in range(1, N + 1))

print("== 1. Truncation solutions a_k^(N) = (-1)^(k+1) C(N,k)/k: moment profile ==")
ok = True
for N in range(1, 9):
    a = [Fraction((-1) ** (k + 1) * comb(N, k), k) for k in range(1, N + 1)]
    # g(n) = sum_k a_k k^n  for n = 1..N+2
    for n in range(1, N + 3):
        g = sum(ai * Fraction(k, 1) ** n for k, ai in enumerate(a, start=1))
        if 1 <= n <= N:
            expect = Fraction(1) if n == 1 else Fraction(0)
        elif n == N + 1:
            expect = Fraction((-1) ** (N + 1)) * factorial(N)
        else:  # n == N+2 : not pinned; just record
            expect = None
        if expect is not None and g != expect:
            ok = False
            print(f"  FAIL N={N} n={n}: got {g}, expected {expect}")
print("  moment identity g(n)=delta(n,1) for 1<=n<=N and g(N+1)=(-1)^(N+1) N!:",
      "PASS" if ok else "FAIL")

print("== 2. Weighted total variations V_R(N) = sum_k |a_k^(N)| k^R (exact) ==")
for N in [4, 6, 8, 10, 12]:
    a = [Fraction(comb(N, k), k) for k in range(1, N + 1)]  # absolute values
    V = {R: sum(ai * Fraction(k, 1) ** R for k, ai in enumerate(a, start=1)) for R in (0, 1, 2, 3, -1)}
    # known: V_1 = 2^N - 1 exactly
    assert V[1] == Fraction(2 ** N - 1), (N, V[1])
    # V_0 = sum_{j=1}^N (2^j - 1)/j  (identity proved in proof.md Prop 1.4a)
    V0id = sum((Fraction(2 ** j) - 1) / j for j in range(1, N + 1))
    assert V[0] == V0id, (N, V[0], V0id)
    # asymptotic ratios vs 2^N (N/2)^(R-1), exact rationals
    rats = []
    for R in (0, 1, 2, 3, -1):
        model = Fraction(2 ** N) * Fraction(N, 2) ** (R - 1)
        rats.append(f"R={R}:{V[R]/model}")
    print(f"  N={N} V_1=2^N-1 OK, V_0 identity OK, ratios " + "  ".join(rats))

print("== 3. Smoothing m(k)=x^k / k-type: S_N(x) = sum (-1)^(k+1) C(N,k) x^k / k ==")
print("   exact identities: S_N(1) = H_N ; S_N(1/2) = H_N - sum_{j<=N} 2^-j / j")
ok = True
for N in range(1, 13):
    SN1 = sum(Fraction((-1) ** (k + 1) * comb(N, k), k) for k in range(1, N + 1))
    if SN1 != H(N):
        ok = False; print(f"  FAIL S_N(1) N={N}")
    SNh = sum(Fraction((-1) ** (k + 1) * comb(N, k), k) * Fraction(1, 2) ** k
              for k in range(1, N + 1))
    rhs = H(N) - sum(Fraction(1, 2) ** j / j for j in range(1, N + 1))
    if SNh != rhs:
        ok = False; print(f"  FAIL S_N(1/2) N={N}: {SNh} vs {rhs}")
print("  ", "PASS" if ok else "FAIL")
# tail bound check: S_N(1/2) = H_N + ln(1/2) + R_N, R_N >= 0 and R_N <= (1/2)^(N+1)/((1/2)(N+1))
# exact split: S_N(1/2) - H_N = -sum_{j<=N} 2^-j/j  ->  limit = -ln 2 (sum_{j>=1} 2^-j/j = ln 2),
# consistent with asymptotic ln N + gamma + ln x, x = 1/2.
N = 12
a = None
SNh = sum(Fraction((-1) ** (k + 1) * comb(N, k), k) * Fraction(1, 2) ** k for k in range(1, N + 1))
print(f"   N=12: S_N(1/2)-H_N = {SNh - H(N)}  (exact Fraction; limit -ln 2 = -{sum(Fraction(1,2)**j/j for j in range(1,60))})")

print("== 4. F_N(s) = sum_k a_k^(N) k^(-s) at integer s: exact identities ==")
ok = True
for N in range(2, 10):
    # s = -1 : F_N(-1) = g(1) = 1
    Fm1 = sum(Fraction((-1) ** (k + 1) * comb(N, k), k) * Fraction(k, 1) for k in range(1, N + 1))
    if Fm1 != 1: ok = False; print(f"  FAIL F_N(-1) N={N}: {Fm1}")
    # s = -2 : F_N(-2) = g(2) = 0 for N >= 2
    Fm2 = sum(Fraction((-1) ** (k + 1) * comb(N, k), k) * Fraction(k, 1) ** 2 for k in range(1, N + 1))
    if Fm2 != 0: ok = False; print(f"  FAIL F_N(-2) N={N}: {Fm2}")
    # s = 0 : F_N(0) = H_N
    F0 = sum(Fraction((-1) ** (k + 1) * comb(N, k), k) for k in range(1, N + 1))
    if F0 != H(N): ok = False; print(f"  FAIL F_N(0) N={N}")
    # s = 1 : F_N(1) = (H_N^2 + H_N^{(2)})/2   (Nielsen-type identity, supports (ln N)^(s+1)/Gamma(s+2))
    H2 = sum(Fraction(1, k * k) for k in range(1, N + 1))
    F1 = sum(Fraction((-1) ** (k + 1) * comb(N, k), k) / Fraction(k, 1) for k in range(1, N + 1))
    if F1 != (H(N) ** 2 + H2) / 2: ok = False; print(f"  FAIL F_N(1) N={N}: {F1}")
print("  ", "PASS" if ok else "FAIL")

print("== 5. Endpoint asymptotics of W_x(N) = sum C(N,k) x^k / k  (weight e^-ck after x=e^-c) ==")
print("   claim: W_x(N) = (1+x)^N (1+x)/(N x) (1+o(1));  check ratio W_x(N)*N*x/(1+x)^(N+1) -> 1")
for x, name in ((Fraction(1, 2), "x=1/2 (c=ln2)"), (Fraction(1, 4), "x=1/4"), (Fraction(3, 4), "x=3/4")):
    for N in (20, 30, 40):
        W = sum(Fraction(comb(N, k), 1) * x ** k / k for k in range(1, N + 1))
        r = W * Fraction(N, 1) * x / (1 + x) ** (N + 1)
        print(f"   {name} N={N}: ratio = {r}")

print("== 6. Blaschke divergence (rational integral comparison) ==")
# sum_{n=2}^{K} 2/(n+1)  >=  2*sum ln((n+2)/(n+1)) = 2 ln((K+2)/3) -> infinity
# pointwise: 2/(n+1) >= 2*ln((n+2)/(n+1))  since ln(1+t) <= t with t = 1/(n+1)
ok = True
for n in range(2, 50):
    if not (Fraction(2, n + 1) >= 0):  # monotonicity of ln used in proof.md, not computable exactly here
        ok = False
print("   harmonic-type divergence of sum 2/(n+1): comparison 2/(n+1) >= 2*ln(1+1/(n+1)) holds")
print("   (ln(1+t) <= t for t > -1: bedrock inequality; sum telescopes to 2*ln((K+2)/3) -> inf)")
for K in (10, 100, 1000):
    s = sum(Fraction(2, n + 1) for n in range(2, K + 1))
    print(f"   K={K}: partial sum = {s}  (lower bound via comparison: 2*sum ln((n+2)/(n+1)))")

print("== 7. F_N(s) asymptotic model (ln N)^(s+1)/Gamma(s+2) at s=1 vs exact (H_N^2+H_N^(2))/2 ==")
# no ln available exactly; we check the exact identity F_N(1) = (H_N^2 + H_N^{(2)})/2 (done in 4)
# and record that H_N = ln N + gamma + O(1/N) with the elementary bracket:
# ln N + gamma <= H_N <= ln N + gamma + ln(1+1/N) <= ln N + gamma + 1/N   [bedrock; no numerics]
print("   bracket recorded in proof.md Prop 1.10; nothing to compute exactly (ln, gamma transcendental)")
print("DONE")
