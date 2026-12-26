# The differencing barrier: exact transfer obstruction from global to window-scale divisor correlations

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-26 (Round 92). A short methods/limitation note: two unconditional theorems (P239, P240) showing that a global size-bound asymptotic for the shifted additive divisor correlation cannot be transferred to pointwise window statements, with the exact class supremum of the transfer error attained by explicit abstract witnesses, and an exact accounting of what any restoration of the withdrawn Theorem 1.2 of [M20] must supply. Does not prove or disprove the twin prime conjecture; no claim is made about the true divisor sequence attaining the barrier constants (hypothesis-level witnesses only).

## Abstract

Let \(A_g(t)=\sum_{n\le t}d_2(n)d_2(n+g)\) for fixed \(g\ge1\), \(d_2=\tau\) the divisor function, and suppose the only available global information is a size bound
\[
|A_g(t)-M_g(t)|\le E(t)\qquad(E\ \text{nondecreasing},\ t\in[X_0,3X]) \tag{0.1}
\]
for some main-term function \(M_g\). Writing \(S(x,g)=\sum_{x<n\le x+H}d_2(n)d_2(n+g)\) and \(m_g(x)=M_g(x+H)-M_g(x)\), we prove: (i) the exact identity \(S(x,g)-m_g(x)=R(x+H)-R(x)\) with \(R=A_g-M_g\); (ii) the uniform transfer \(\sup_{x\in(X,2X]}|S-m_g|\le E(2X)+E(2X+H)\le 2E(3X)\); (iii) the **exact** class supremum over \(\mathcal C=\{A:|A-M|\le E\}\) equals \(B^*(X,H):=E(2X)+E(2X+H)\), attained at \(x=2X\) by an \(H\)-adic square-wave witness satisfying (0.1) with equality — so no inference from (0.1) as its sole hypothesis can undercut \(B^*\) by any \(\eta(X)\gg1\); and (iv) TV-optimality of differencing among window-supported linear functionals, with exact worst case \(\sum_n E(n)|\Delta W(n)|\). Instantiating the best known global error \(E=X^{2/3+\varepsilon}\) (Deshouillers–Iwaniec 1982, via Drappeau [D1504, Theorem B]) shows that pointwise windows of relative-error quality are reachable if and only if \(H\gg X^{2/3+\varepsilon}/(\log X)^2\); at the withdrawn-theorem range \(H=X^{1/2+\delta}\) the shortfall is one \(X\)-exponent \(1/6+\varepsilon-\delta\) plus a \((\log X)^2\) factor. A second theorem (P240) computes the exact per-fixed-shift content of any boxed \(L^1\) average of P237 type and shows its slicing criterion \(\eta(X)G(X)=o(1)\) fails irreparably at the current shape. Together with the sharp Wigert trivial baselines \(S\ll H\,X^{o(1)}\) and \(L^2\asymp X^{2+2\delta+o(1)}\), all comparisons flip at the same threshold \(\delta=1/6+\varepsilon\): the barrier is exponent-uniform. The missing input — window-scale dispersion for fixed \(g\) — cannot be substituted by any smarter reading of the global formula.

## 1. Setup and notation

Fix an integer \(g\ge1\); \(d_2(n)=\sum_{d\mid n}1\). For real \(t\ge1\) let
\[
A_g(t):=\sum_{n\le t}d_2(n)d_2(n+g)\qquad(\text{right-continuous step function}),
\]
and for large \(X\), \(x\in(X,2X]\), integer \(1\le H\le X\),
\[
S(x,g):=\sum_{x<n\le x+H}d_2(n)d_2(n+g),\qquad m_g(x):=M_g(x+H)-M_g(x),\qquad R:=A_g-M_g .
\]
The sole hypothesis throughout is (0.1) with \(E:[X_0,\infty)\to[1,\infty)\) nondecreasing. It constrains **size only**; no assumption on the structure (spectral expansion, sign, scale) of \(R\) is made — that is precisely the scope of the barrier statements. The canonical instantiation is DI82a via [D1504, Theorem B] (verified verbatim against the archived full text, line 249):
\[
\mathcal T_2(x)=xP_2(\log x)+O_\varepsilon(x^{2/3+\varepsilon})\qquad(\text{fixed }g),
\]
i.e. \(M_g(t)=tP_2(\log t)\), \(E(t)=C_{g,\varepsilon}t^{2/3+\varepsilon}\).

## 2. Theorem 1 (differencing barrier; P239)

**Theorem 1.** Under (0.1) with \(E\) nondecreasing:

**(i) (exact identity).** For all real \(x\) and \(H>0\),
\[
S(x,g)-m_g(x)=R(x+H)-R(x). \tag{1.1}
\]
(No boundary corrections: the half-open interval convention matches the step structure of \(A_g\) verbatim, including non-integer \(x\).)

**(ii) (uniform transfer).** For all \(x\in(X,2X]\), \(1\le H\le X\),
\[
|S(x,g)-m_g(x)|\ \le\ E(x)+E(x+H)\ \le\ E(2X)+E(2X+H)\ \le\ 2E(3X). \tag{1.2}
\]
The coarse bound \(2E(3X)\) wastes only a constant factor (ratio \(2E(3X)/B^*=1.134\) at \(H=X\) for power-type \(E\)); no exponent is lost.

**(iii) (attainment / no-go, hypothesis level).** On the class \(\mathcal C=\{A:|A(t)-M(t)|\le E(t),\ t\in[X_0,3X]\}\),
\[
\sup_{x\in(X,2X]}\bigl|S(x,g)-m_g(x)\bigr|\;=\;B^*(X,H):=E(2X)+E(2X+H). \tag{1.3}
\]
Indeed the \(H\)-adic square wave \(\operatorname{sq}_H(t)=(-1)^{\lfloor t/H\rfloor}\) satisfies \(\operatorname{sq}_H(t+H)=-\operatorname{sq}_H(t)\) for all real \(t\), so \(R^\pm(t):=\pm E(t)\operatorname{sq}_H(t)\) (with \(A^\pm=M+R^\pm\in\mathcal C\), (0.1) holding with equality) gives \(|R^\pm(x+H)-R^\pm(x)|=E(x+H)+E(x)\) at **every** window simultaneously, attaining \(B^*(X,H)\) at \(x=2X\). For a single specified window \(x_0\) the two-point spike
\[
R^0(t):=-E(x_0)\,\mathbf 1_{[x_0,\,x_0+H)}(t)+E(x_0+H)\,\mathbf 1_{[x_0+H,\,3X]}(t)
\]
is admissible (\(|R^0(t)|\le E(t)\) everywhere, by monotonicity) and attains the exact one-window constant \(E(x_0)+E(x_0+H)\). Consequently, for every \(\eta(X)\gg1\) (e.g. \(\eta\equiv1\)) there is **no** valid inference from (0.1) as its sole hypothesis yielding
\(\sup_{x\in(X,2X]}|S-m_g|\le B^*(X,H)-\eta(X)\).

**Scope restriction (explicit, Limit 1).** Statement (iii) is a no-go about the *inference class* whose only premise is (0.1); the witnesses are abstract functions in \(\mathcal C\), not the arithmetic sequence \(A_g\). It does not assert that the true \(d_2\) correlations attain the barrier constants in any window, and it does not contradict the withdrawn Theorem 1.2 of [M20] — whose statement, not its premise set, is at issue.

**(iv) (TV-optimality).** Let \(W:\mathbb Z\to\mathbb R\) be finitely supported with \(\operatorname{TV}_{\mathbb Z}(W)=\sum_n|W(n)-W(n+1)|\), and \(\Lambda_W(A)=\sum_n a(n)W(n)\) where \(A(t)=\sum_{m\le t}a(m)\). Then:

1. (discrete summation by parts) \(\sum_n a(n)W(n)=\sum_n A(n)\,[W(n)-W(n+1)]\);
2. \(|\Lambda_W(A)-\Lambda_W(M)|=|\sum_n R(n)\Delta W(n)|\le E(3X)\operatorname{TV}(W)\);
3. (exact worst case) with the admissible witness \(R(n):=-E(n)\operatorname{sgn}(W(n)-W(n+1))\) (\(|R(n)|=E(n)\) at lattice points, right-continuous step extension), the worst-case error equals
   \[
   \sum_n E(n)\,|W(n)-W(n+1)|\ \in\ \bigl[E(x_0)\operatorname{TV}(W),\ E(3X)\operatorname{TV}(W)\bigr],
   \]
   both ends \(\asymp E(3X)\operatorname{TV}(W)\) for \(E\asymp t^{2/3+\varepsilon}\). (An earlier draft used the inadmissible witness \(R(n)=-E(3X)\operatorname{sgn}(\Delta W(n))\), which violates (0.1) at every lattice point with \(E(n)<E(3X)\); corrected per the referee audit [A92, C-2]. For the difference weight \(W_D=\mathbf 1_{(x_0,x_0+H]}\) the exact worst case is \(E(x_0)+E(x_0+H)\), matching (iii) verbatim.)
4. (class infimum) any window-supported weight reproducing the window sum of constants has \(\max|W|\ge1\), hence \(\operatorname{TV}(W)\ge2\); the difference weight attains \(\operatorname{TV}(W_D)=2\). Smoothing cannot improve the \(E\)-scale of the error.

**(v) (two-sided threshold).** A global asymptotic of shape (0.1) yields pointwise window statements \(S(x,g)=m_g(x)(1+o(1))\) **if and only if**
\[
E(3X)=o\Bigl(\inf_{x\in(X,2X]}|m_g(x)|\Bigr). \tag{1.4}
\]

## 3. Theorem 2 (slicing limitation of boxed \(L^1\); P240)

Let P237 [M25, Theorem 1.3] hold in the form \(\sum_{X<x\le2X}\sum_{1\le g\le G}|S(x,g)-m(x,g)|\le\eta(X)\,XHG(\log X)^2\) with \(m(x,g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\), parameters \(\delta\in(0,1/2)\), \(H\in[X^{1/2+\delta},X^{1-\varepsilon_1}]\), \(G\in[(\log X)^{2000\log 2},H^{1-\varepsilon_2}]\), and \(\eta(X)\) merely some function tending to 0 (P237 does not quantify it).

**Theorem 2.**

**(i) (exact slice content).** For every fixed \(g_0\le G\) and fixed \(\varepsilon\in(0,1)\),
\[
\#\bigl\{x\in(X,2X]:\ |S(x,g_0)-m(x,g_0)|>\varepsilon\,m(x,g_0)\bigr\}
\ \le\ \eta(X)\cdot X\cdot\frac{G\,\zeta(2)}{\varepsilon\,\sigma_{-1}(g_0)} .
\]
Since \(G\to\infty\) and \(\eta\) is unquantified, \(\eta(X)G(X)\) need not tend to 0: P237 as it stands yields **no** fixed-shift density statement.

**(ii) (attainment).** The bound is sharp as a consequence of the boxed budget: for any specified \(\eta\) there is a nonnegative error profile with total mass \(\le\eta XHG\log^2X\) concentrating on a single slice so that \(\#\{\text{bad }x\}=\min\bigl(X,\lfloor\eta XG\zeta(2)/(2\varepsilon\sigma_{-1}(g_0))\rfloor\bigr)\) — in particular \(K=X\) is attainable.

**(iii) (slicing criterion).** P237 implies "for every fixed \(g_0\le G\), \(S(x,g_0)=m(x,g_0)(1+o(1))\) for a.e. \(x\)" **if and only if** \(\eta(X)G(X)=o(1)\) (equivalently: box error \(o(XH(\log X)^2)\) with a \(G\)-independent constant). The current shape fails this irreparably.

**Heuristic remark (range-restricted).** If a boxed \(L^1\) error had its conjectural natural size \(\asymp XGH^{1/2}\mathrm{polylog}\), then \(\eta\asymp H^{-1/2}\mathrm{polylog}\). For \(G\gtrsim H^{1/2}\) (including the top of P237's range, \(G\asymp H^{1-\varepsilon_2}\)) this gives \(\eta G\to\infty\): even a conjecturally-sized boxed average would not slice. For **small** \(G\) — e.g. \(G=(\log X)^{2000\log2}\), which P237 allows — one has \(\eta G\asymp H^{-1/2}\mathrm{polylog}\to0\) and slicing **succeeds**: the trivial "average nearly per-shift" regime. The remark is a heuristic, not a theorem, and is only claimed for \(G\gtrsim H^{1/2}\).

## 4. Sharp trivial baselines and the exponent-uniform threshold (Corollary)

**Lemma (Wigert termwise trivial bounds).** For all \(x\in(X,2X]\), \(1\le H\le X\), \(1\le g\le X\):
\[
S(x,g)\ \ll\ H\cdot X^{o(1)}
\]
termwise, since \(\max_{m\le4X}\tau(m)=\exp((\log2+o(1))\log X/\log\log X)=X^{o(1)}\) (Wigert; the same bound is used verbatim in the Round-88 report, `docs/ROUND88-p228-erratum-nearfull-asymptotic.md`, Stage 3) and \(n+g\le4X\). Together with the honest pointwise remainder \(O(X)\) of the minorant bound ([M20, Lemma 4.1-type]), the sharp pointwise trivial baseline is
\[
|S-m|\ \ll\ m+\min\bigl(X,\ H\,X^{o(1)}\bigr)\ \overset{\text{PSW}}{=}\ X^{1/2+\delta+o(1)},
\]
and the sharp trivial \(L^2\) over \(X\) window positions is
\[
\sum_{x\in(X,2X]}|S-m|^2\ \le\ X\bigl(m+\min(X,\ H X^{o(1)})\bigr)^2\ \overset{\text{PSW}}{\asymp}\ X^{2+2\delta+o(1)} .
\]
(A legal but unsharp coarse version is \(O(X^3+Xm^2)\); the mission's nominal \(XH^2(\log X)^4\) underestimates the trivial \(L^2\) and is unprovable, since \(X^{o(1)}\gg\log^4X\). The earlier "m+X" pointwise baseline is retired as suboptimal.)

**Corollary (exponent-uniform threshold).** In the PSW range \(H=X^{1/2+\delta}\), \(\delta\in(0,1/2)\):

| comparison | flip point |
|---|---|
| differencing (pointwise \(X^{2/3+\varepsilon}\)) vs. main-term scale \(H(\log X)^2\) | \(\delta>1/6+\varepsilon\) |
| differencing vs. sharp Wigert pointwise trivial \(X^{1/2+\delta+o(1)}\) | \(\delta>1/6+\varepsilon\) |
| differencing \(L^2\) \(X^{7/3+2\varepsilon}\) vs. sharp trivial \(L^2\) \(X^{2+2\delta+o(1)}\) | \(\delta>1/6+\varepsilon\) (saving \(X^{1/3+2\varepsilon-2\delta+o(1)}\)) |

For \(\delta\le1/6+\varepsilon\) the elementary Wigert trivial bound **beats** the DI differencing bound (at \(\delta=1/8\) the DI pointwise bound is worse by \(X^{1/24+\varepsilon-o(1)}\)), and the best provable \(L^2\) is the trivial \(X^{2+2\delta+o(1)}\) itself. The density vacuity accounting is unchanged: Markov at threshold \(\varepsilon m\) gives density exponent \(4/3+2\varepsilon-2\delta>0\) for \(\delta\le1/2\), and \(1/3+2\varepsilon-2\delta=2\times(1/6+\varepsilon-\delta)\) exactly — the barrier is exponent-uniform under both the pointwise and \(L^2\) formulations, and trivial-vs-main comparisons flip at the same point.

## 5. Applications: exact accounting for the withdrawn Theorem 1.2

Theorem 1.2 of [M20] (withdrawn in Round 88 after a CRT sign error) claimed, for fixed \(g\), pointwise two-sided asymptotics at \(H=X^{1/2+\delta}\). What any restoration must supply is now exactly localized:

1. **The global size information is exhausted.** By Theorem 1(iii), no reading of the best global error \(O(X^{2/3+\varepsilon})\) — however clever — produces pointwise window asymptotics in that range: the transfer shortfall is the exponent \(1/6+\varepsilon-\delta\) plus \((\log X)^2\) (at \(\delta=1/8,\ \varepsilon=1/50\): the exact fraction \(37/600\approx1/16\) of an exponent; an erratum against the informal "two powers of \(X\)" phrasing, registered as C-49 in the report's change history).
2. **Averaged results cannot substitute.** By Theorem 2, the boxed \(L^1\) average of [M25] has per-shift content \(\eta XG\zeta(2)/(\varepsilon\sigma_{-1}(g_0))\), which is vacuous for density because \(\eta(X)G(X)\not\to0\) is forced by the current unquantified shape; and the failure is shape-irreparable.
3. **Smoothing cannot rescue.** By Theorem 1(iv), Montgomery–Vaaler-type smoothing leaves the \(E\)-scale of the worst-case error unchanged.
4. **The missing object, named.** Any restoration must assume structure (not size) of \(R=A_g-M_g\) at the window scale — window-scale dispersion for fixed \(g\), of the strength delivered by Kloosterman/spectral large-sieve cancellation (the Linnik–Deshoullers–Iwaniec dispersion machinery; on disk, the strongest available raw input is the refined submultiplicative Kloosterman large sieve of Drappeau [D1504, Theorem 2.1]). The barrier proves exactly that this structural input is **not optional**. See the Round-92 referee audit [A92] and the accompanying Chinese round report for the scout inventory and the three-tier ladder (boxed \(L^1\) < a.e.-\(x\) fixed-shift density < pointwise sup) with the precise gap at each tier.

## 6. Tool inventory (verified anchors)

| tool | status | precise input type |
|---|---|---|
| DI82a global binary error \(O_\varepsilon(X^{2/3+\varepsilon})\) | paywalled; accessed verbatim via Drappeau [D1504, Theorem B] (archived full text, line 249; PSW-introduction paraphrase on record) | global size bound of shape (0.1) — the only premise Theorem 1 needs |
| Balkanova–Frolenkov arXiv:1612.01143 | fetched (local re-extraction, Round 89 archive) | states Motohashi/Meurman yield "the same upper bound" on the binary ADP error — no exponent improvement |
| Topacogullari arXiv:1605.02364 = IMRN 2018, no. 24, 7681–7724 (DOI 10.1093/imrn/rnx111) | fetched this round (arXiv API, totalResults=1, abstract verbatim on disk) | \(d_k\cdot d\) shifted convolution with \(k\ge4\) — **not** binary \(k=\ell=2\), **not** short intervals; completes the Round-89 failed-leads verification (that round listed it but did not fetch the abstract); no contradiction with the "best binary error is DI's \(O_\varepsilon(X^{2/3+\varepsilon})\)" conclusion |
| PSW arXiv:2503.02962v1, Theorem 1.2 | preprint (unrefereed); source of P237 | boxed \((x,h)\)-averaged \(L^1\); Theorem 2 above computes its exact per-shift content |
| Drappeau [D1504, Theorem 2.1] | fetched (Round 89 archive) | refined submultiplicative Kloosterman large sieve for character-supported multipliers — the only on-disk raw material of dispersion strength; assembling it into window-scale dispersion for fixed \(g\) is the named open problem |

## 7. Scope and limitations

- Witnesses are abstract functions satisfying (0.1) with equality; no adversarial arithmetic sequence is constructed, and nothing is claimed about the true \(d_2\) correlations in any window (Limit 1).
- The barrier does not obstruct window-scale dispersion attacks — it proves such attacks are the only route; the withdrawn Theorem 1.2 of [M20] remains withdrawn and open.
- No power-saving fixed-shift \(L^2\) and no fixed-shift density is proved; the conditional bridge (a power-saving \(L^2\ll X^{1-\gamma}H^2\log^4X\) at some fixed \(g_0\) would imply density \(O(X^{-\gamma})\) there) is registered but no current tool produces it.
- No \(\Lambda\)/prime content, no parity-barrier interaction, no twin-prime implication.

## References

- [A92] Round 92 referee audit, `tmp/round92/audit.md` (ACCEPT WITH CORRECTIONS; C-1..C-3 mandatory, C-4..C-6 minor, all landed).
- [D1504] B. Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersed distribution of divisor correlations*, arXiv:1504.05549; Theorem B (DI82a anchor) and Theorem 2.1 (Kloosterman large sieve).
- [DI82] J.-M. Deshouillers and H. Iwaniec, *An additive divisor problem*, J. London Math. Soc. (2) **26** (1982), 1–14 (paywalled; not cited directly).
- [M20] Round 88–92 companion note: *An elementary short-interval lower bound for additive divisor correlations*, `docs/papers/short-interval-additive-divisor-minorant.md` (Theorem 1.2 withdrawn; erratum and cross-reference in its §4.4).
- [M25] Round 89–91 companion results: P237 (boxed averaged asymptotic, imported from PSW arXiv:2503.02962v1) and P238 (all-order averaged singular series), `docs/ROUND89-psw-averaged-short-interval-asymptotic.md`, `docs/ROUND91-psw-all-order-averaged-constant.md`.
- [T18] B. Topacogullari, *The shifted convolution of generalized divisor functions*, Int. Math. Res. Not. **2018** (2018), no. 24, 7681–7724; arXiv:1605.02364 (abstract fetched verbatim, `tmp/round92/src_1605.02364.xml`).
- [BF16] O. Balkanova and F. Frolenkov, arXiv:1612.01143 ("the same upper bound" on the binary ADP error term).
- [W92] Round 92 proof document `tmp/round92/proof.md` with exact-arithmetic checks `tmp/round92/check_p239.py` (13/13 PASS, `python -I`).
