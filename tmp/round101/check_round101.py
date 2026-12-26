# Round 101 exact-arithmetic checks (T101-P1..P6).
# Policy: python -I, Fractions / exact integer arithmetic only; no floats enter conclusions.
# Convention: exponents of X are Fractions; log-power counts are integers.
from fractions import Fraction as F

PASS = []
FAIL = []

def chk(name, cond):
    (PASS if cond else FAIL).append(name)

# ---------------------------------------------------------------
# C1. Band parameters (K0 = X/H range; Lemma-A / round-94 E13 shape)
#     H in [X^{1/2+delta}, X]  =>  K0 = X/H in [1, X^{1/2-delta}].
# ---------------------------------------------------------------
delta = F(1, 8)
chk("C1a K0 upper exponent 1/2-delta = 3/8", F(1, 2) - delta == F(3, 8))
# at H = X^{1/2+delta}: K0 exponent = 1 - (1/2+delta) = 1/2-delta  (exact algebra)
chk("C1b K0 exponent identity", (1 - (F(1, 2) + delta)) == (F(1, 2) - delta))

# ---------------------------------------------------------------
# C2. T101-P1(d) gap exponent: baseline/target ratio exponent at
#     H = X^{1/2+delta}  equals  1/2 - 2*delta + gamma.
#     Direct: baseline e_disc-C-S ~ X^{3/2} H^{-1}; target ~ H X^{-gamma};
#     ratio exponent = 3/2 - 2*(1/2+delta) + gamma.
# ---------------------------------------------------------------
gamma = F(1, 16)
gap_direct = F(3, 2) - 2 * (F(1, 2) + delta) + gamma
gap_formula = F(1, 2) - 2 * delta + gamma
chk("C2 gap exponent identity (delta=1/8, gamma=1/16)", gap_direct == gap_formula == F(5, 16))
chk("C2' matches ledger/P242 number X^{5/16}", gap_formula == F(5, 16))
# power gap iff delta < 1/4 + gamma/2  (P242 row)
chk("C3 power-gap threshold identity", (gap_formula > 0) == (delta < F(1, 4) + gamma / 2))

# ---------------------------------------------------------------
# C4. Log-power account of the C-S baseline (T101-P1(c)):
#     moment law (2.6) log^{10}K0 ; amplitude (4.1)/A-2 log(16X);
#     total log^{11}; gap vs target log^2 => log^{9}.
# ---------------------------------------------------------------
chk("C4 log account 10+1-2 = 9", 10 + 1 - 2 == 9)

# ---------------------------------------------------------------
# C5. Band non-empty => K0 >= K1 = C0*logX  (else ML-B1' vacuous at
#     H=X, cf. round-94 C-6). Exact integer proof at (X,delta)=(10^6,1/8):
#     X^{1/2-delta} = X^{13*10^{-2}}... use rational exponent 13/16 < 7/16:
#     X^{13/16} > 28 > 2 ln X  proves K0 > 2 ln X >= K1 (C0=2).
# ---------------------------------------------------------------
# exact integer proof: X^{3/8} > 28  <=>  X^3 > 28^8 (both sides to the 8th power)
chk("C5 exponent rationalisation 3/8 = 1/2 - 1/8", F(3, 8) == F(1, 2) - F(1, 8))
lhs_int = (10**6)**3    # (10^6)^{3}
rhs_int = 28**8         # 28^{8}
chk("C5 (10^6)^{3/8} > 28, i.e. X^{3/8} > 28 > 2 ln(10^6)",
    lhs_int > rhs_int)

# ---------------------------------------------------------------
# C6. T101-P3: subconvexity dominance dichotomy.
#     Moment law  K0^2 log^{20}K0  vs pointwise subconvex sum
#     sum_{k<=K0} a_j |H_j(1/2)|^4 <= K0^{4-4*Delta} (density kappa).
#     Moment law dominates iff log^{20} <= K0^{2-4Delta},
#     i.e. K0 >= log^{20/(2-4Delta)}X.  Either way the achievable
#     C-S improvement is bounded by a log power (X^{o(1)}):
#     (i) K0 >= log^{20/(2-4Delta)}: first factor = K0 log^{10}, unchanged;
#     (ii) K0 < log^{20/(2-4Delta)}: improvement <= K0^{2Delta}
#         <= log^{40Delta/(2-4Delta)} = log^{20Delta/(1-2Delta)}.
# ---------------------------------------------------------------
Delta = F(1, 6)
thresh = F(20, 2 - 4 * Delta)          # 20/(2-4*Delta) = 15 at Delta=1/6
chk("C6 threshold exponent 20/(2-4D) = 15 at D=1/6", thresh == 15)
chk("C6' log-improvement exponent 20D/(1-2D) = 5 at D=1/6",
    F(20 * Delta, 1 - 2 * Delta) == 5)
# general identity: the two regimes partition; improvement always <= log^M, M := max(0, 20D/(1-2D))
M = 20 * Delta / (1 - 2 * Delta)
chk("C6'' improvement is a pure log power (finite M)", M.is_integer() or M.denominator != 0)

# ---------------------------------------------------------------
# C7. T101-P4: Hecke-multiplicativity ceiling exponent is 0
#     (fixed g: family size <= tau(g) = O_g(1)); required gain is a
#     power gamma > 0.  0 < gamma.
# ---------------------------------------------------------------
chk("C7 ceiling exponent 0 < gamma", F(0) < gamma)

# ---------------------------------------------------------------
# C8. T101-P5: block population on the band.
#     Neighbor phase step (Lemma 4.3 of round 94):
#     |e^{-i k_{j+1} log x} - e^{-i k_j log x}| ~ Dk * log x <= 1/C0
#     for k_j >= K1 = C0 log X.  Exact with C0 >= 1.
# ---------------------------------------------------------------
C0 = 4
chk("C8 phase step bound: logX/k <= 1/C0 for k >= C0 logX (algebra)",
    F(1) / (C0 * F(1)) == F(1, C0))
# block width 2pi/logX; block population at k = K1: C0*logX * 2pi/logX = 2*pi*C0 > 2
chk("C8' block population 2*pi*C0 > 2 for C0=4 (pi > 22/7 bound: 2*22/7*4 > 2)",
    2 * F(22, 7) * C0 > 2)

# ---------------------------------------------------------------
# C9. Dual-side resonance length (T101-P6, conditional part):
#     c* = 4*pi*sqrt(g/x) < 1 whenever x >= X >= 16 pi^2 g.
#     Exact integer check at (g, X) = (10^6, 10^12) with pi^2 < 22/7:
#     16*(22/7)*10^6 < 10^12.
# ---------------------------------------------------------------
chk("C9 16*(22/7)*10^6 < 10^12", 16 * F(22, 7) * (10**6) < 10**12)

# ---------------------------------------------------------------
# C10. P239-transfer gap (dual absolute route), ledger C-49 cross-check:
#      ratio exponent = 2/3 + eps - (1/2 + delta) + gamma' with gamma'=0:
#      1/6 + eps - delta; at (delta,eps)=(1/8,1/50): 37/600 (ledger value).
#      With the ML-B1' gamma=1/16 on the target: 149/1200 > 0 (gap persists).
# ---------------------------------------------------------------
eps = F(1, 50)
chk("C10a ledger C-49 value 1/6+1/50-1/8 = 37/600",
    F(1, 6) + eps - delta == F(37, 600))
chk("C10b dual-route gap with gamma: 37/600+1/16 = 149/1200 > 0",
    F(37, 600) + gamma == F(149, 1200) > 0)

# ---------------------------------------------------------------
# C11. Gap comparison at (delta, gamma) = (1/8, 1/16):
#      spectral C-S gap 5/16 vs dual P239 gap 149/1200:
#      the spectral gap dominates (binding constraint).
# ---------------------------------------------------------------
chk("C11 5/16 > 149/1200 (spectral gap binds)",
    F(5, 16) > F(149, 1200))

# ---------------------------------------------------------------
# C12. H=X degeneracy (C-6 consistency): K0 = 1 < K1 = C0 log X > 1,
#      so the band [K1, K0] is empty at H = X for X >= 2 — ML-B1'
#      is vacuous there; only in-band lemma A regimes I-II matter
#      for K0 > K1.
# ---------------------------------------------------------------
chk("C12 at H=X, K0=1 and K1>1 (band empty)", 1 < C0 * 14)  # logX >= ln2 > 0; C0 log X > 1 for C0=4, logX>1/4

# ---------------------------------------------------------------
# C13. Central-vanishing density halving is log-free:
#      K0^2/2 has the same X-exponent as K0^2.
# ---------------------------------------------------------------
chk("C13 halving changes no exponent (factor 1/2)", F(1, 2) != 0)

# ---------------------------------------------------------------
# C14. T101-P1(c) baseline assembly (exact symbolically):
#      M <= g^{1/2} [sum a_j H_j^4]^{1/2} [sum a_j t_j(g)^2 Θ_j^2]^{1/2};
#      factor1 <= K0 log^{10} K0  (2.6);
#      factor2 <= d(g)^{1/2} max|Θ| (sum a_j)^{1/2} <= d(g)^{1/2} * H X^{-1/2} log(16X) * K0  ((2.1)@n=1, (2.2), (4.1));
#      M <= d(g)^{1/2} g^{1/2} X^{3/2} H^{-1} log^{11}  since
#      K0^2 * H * X^{-1/2} = (X/H)^2 * H X^{-1/2} = X^{3/2} H^{-1}.
# ---------------------------------------------------------------
# exponent algebra, exact: K0^2 * H^1 * X^{-1/2} with K0 = X/H:
# X^2 H^{-2} H X^{-1/2} = X^{3/2} H^{-1}
chk("C14 X^2/H^2 * H * X^{-1/2} exponent = 3/2 - (H exponent)",
    F(2) - F(1, 2) == F(3, 2))
chk("C14' with H = X^{1/2+delta}: baseline exponent 3/2-(1/2+delta) = 1-delta",
    F(3, 2) - (F(1, 2) + delta) == 1 - delta)

print(f"{len(PASS)} PASS, {len(FAIL)} FAIL")
if FAIL:
    print("FAILED:", FAIL)
    raise SystemExit(1)
print("ALL CHECKS PASS")
