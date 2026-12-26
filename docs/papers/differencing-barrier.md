# The differencing barrier: exact transfer obstruction from global to window-scale divisor correlations

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-26 (Round 92; §6–§7 extended 2026-12-26, Round 93). A short methods/limitation note: two unconditional theorems (P239, P240) showing that a global size-bound asymptotic for the shifted additive divisor correlation cannot be transferred to pointwise window statements, with the exact class supremum of the transfer error attained by explicit abstract witnesses, and an exact accounting of what any restoration of the withdrawn Theorem 1.2 of [M20] must supply. The Round-93 extension (§6–§7) is a literature-scoped tool inventory: all 17 fetchable published candidates for window-scale dispersion are classified GLOBAL-ONLY / L²-ONLY (none WINDOW-SCALE for the binary problem), and the missing input is named precisely as the open lemma ML-B (with sub-lemmas ML-B1/ML-B2 and the pre-spectral equivalent ML-C). Does not prove or disprove the twin prime conjecture; no claim is made about the true divisor sequence attaining the barrier constants (hypothesis-level witnesses only); no claim is made that ML-B is true (only that it is unproven and unobstructed by known Ω-results).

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
4. **The missing object, named.** Any restoration must assume structure (not size) of \(R=A_g-M_g\) at the window scale — window-scale dispersion for fixed \(g\), of the strength delivered by Kloosterman/spectral large-sieve cancellation (the Linnik–Deshoullers–Iwaniec dispersion machinery; on disk, the strongest available raw input is the refined submultiplicative Kloosterman large sieve of Drappeau [D1504, Theorem 2.1]). The barrier proves exactly that this structural input is **not optional**. Round 93 names the structural input precisely: Lemma ML-B below (§7). See the Round-92 referee audit [A92], the Round-93 scout report [S93], and the accompanying Chinese round reports for the three-tier ladder (boxed \(L^1\) < a.e.-\(x\) fixed-shift density < pointwise sup) with the precise gap at each tier.

## 6. Tool inventory: the full 17-candidate classification (Round 93, verified anchors)

Round 93 scouted the published spectral toolbox for **any** window-scale dispersion input usable for fixed-\(g\) pointwise window asymptotics of \(S(x,g)\) at \(H\ge X^{1/2+\delta}\) (the P228-restoration target). Every row below was checked against a fetched statement (live fetch 2026-12-26, archived under `tmp/round93-scout/raw/`, or the Round-89 local archives re-parsed the same day); verbatim quote verification is logged in [S93, round doc §verification]. Class definitions: **GLOBAL-ONLY** = the error is a function of the global endpoint/shift only, no window-position parameter (unusable per P239); **L²-ONLY** = a second moment over the spectrum and/or over window positions/shifts (zero fixed-\(g\) density content per Round 92); **WINDOW-SCALE** = a \(\sup_x\) or per-window statement (usable). The condensed table; full statements and provenance per row in [S93, sources/\*.md].

| # | candidate | what it actually gives | class | anchor |
|---|---|---|---|---|
| 1 | DI82a global binary ADP (1982; via [D1504, Thm B]) | \(\mathcal T_2(x)=xP_2(\log x)+O_\varepsilon(x^{2/3+\varepsilon})\); sum \(n\le x\), no window parameter | GLOBAL-ONLY | drappeau_full.txt:249 (verbatim) |
| 2 | DI82b spectral large sieve, basic + \(q\)-switched (Thm 5/6; [D1504, Lem 4.8/4.9]) | \(q\)-averaged spectral \(L^2\): \(\sum_q E_{q,\infty}(Y,(a_n))\ll(Qq_0^{-1}+N+NY^{1/2})\|a_N\|_2^2\) | L²-ONLY | drappeau_full.txt:1244 (verbatim) |
| 3 | **DI82b Thm 7 — interval-input large sieve** ([D1504, Lem 4.10]) | \(q\)-averaged spectral \(L^2\) with enhanced \(Y\)-limit \(\ll(Qq_0^{-1}+N+(NY)^{1/2})N\) for interval input, \(Y\le Q^2/N\) — **the only published spectral statement with window-shape input**; Q/N-parts carry the full block size \(N\), not \(H\) | L²-ONLY (interval-input special case) | drappeau_full.txt:1252–1258 (verbatim) |
| 4 | DI82b Thm 12 + congruence conditions ([D1504, Thm 2.1]) | quintilinear Kloosterman form \(\ll(qCDNRS)^{\varepsilon}q^{3/2}K(C,D,N,R,S)\|b\|_2\) | L²-ONLY | drappeau_full.txt:378,406,413 (verbatim) |
| 5 | Drappeau Thm 5.1 (dispersion-method output) | \(\sum_{Q<q\le2Q}\sum\alpha_m\beta_n\,\mathfrak u_R(mn\bar a_1a_2;q)\ll x(\log x)^{O(1)}R^{-1}\), \(q\)-averaged | L²-ONLY | drappeau_full.txt:2037–2050 (verbatim) |
| 6 | **Motohashi 1994 Thm 3/4 — weighted Kuznetsov trace formula** (full PDF, numdam) | exact spectral identity for \(\sum d(n)d(n+f)W(n)\) with \(W\) **any** \(C^\infty_c\) weight: main + continuous (\(|\zeta(1/2+ir)|^4\)) + discrete (\(\alpha_j\bar t_j(f)H_j^2\Theta\)) + holomorphic | identity WINDOW-AGNOSTIC; error bounds GLOBAL-ONLY | motohashi1994.txt:553, 664 (verbatim, OCR-cleaned) |
| 7 | Motohashi 1994 Thm 1; Meurman (via BF 1612.01143 restatement) | \(D(N;f)=\int m(x;f)dx+O((N(N+f))^{1/3+\varepsilon}+\cdots)\), uniform in \(f\le N^{2/(1+2\alpha)}\) | GLOBAL-ONLY (uniformity in the shift \(f\)) | motohashi1994.txt:192 (OCR artifacts as marked) + bf_full.html:102–111 |
| 8 | Balkanova–Frolenkov arXiv:1612.01143 | Motohashi's and Meurman's methods "yield the same upper bound"; zero occurrences of "short interval" in the full text; no windowed version anywhere in the BF line (19+ papers checked) | GLOBAL-ONLY | bf_full.html:67 (verbatim); grep count 0 |
| 9 | Topacogullari 1605.02364 (\(k\ge4\)), 1506.02608, 1512.05770, 1807.09569, 1909.11517 | Thm 1.1/1.2: \(xP(\log x)\)+power saving, uniform in shift \(h\ll x^{15/19}\); weights \(w(n/x)\) are GLOBAL smooth windows of scale \(x\) | GLOBAL-ONLY (uniform-in-shift) | topac_1605_full.html (alttext verbatim); topac_all.xml (complete author list, 5 papers) |
| 10 | Walsh arXiv:2610.40439v2 Thm 1.1 | \(\sum\Phi(n/x)d_kd_l(n+h)=\) main \(+O_{k,l,h,\Phi}(x(\log x)^{k+l-2-\eta})\) — fixed weight, constant not uniform over windows | GLOBAL-ONLY | walsh_full.txt:315 (verbatim) |
| 11 | MRT I (1707.01315) / II (1712.08840) | II's "short ranges" = short SHIFTS \(h\) (almost all \(h\in[-H,H]\), \(H=(\log X)^{10000k\log k}\)), window \([X,2X]\) global; circle method | GLOBAL-ONLY in the window variable | mrt2_full.html:213 (verbatim) |
| 12 | PSW arXiv:2503.02962 (almost-all short intervals) | \(L^1\)-box over \((x,h)\); zero "Kuznetsov"/"spectral" occurrences (grep-verified) | L¹-BOX (almost-all \(x\) AND \(h\)) | psw_full.html grep count 0; Theorem 2 above computes its exact per-shift content |
| 13 | **Ivić–Zhai arXiv:1209.0872 Thm 1 (unary)** | \(\Delta(x+U)-\Delta(x)\ll_\varepsilon x^{1/4+\varepsilon}U^{1/4}\) (\(1\ll U\ll x^{3/5}\)) — POINTWISE in \(x\), windows to \(U\asymp x^{1/3}\); truncated Voronoï tool; \(\Omega\)-scale \(V\gg U^{1/2}\) sub-main-term at \(H\ge X^{1/2+\delta}\) | **WINDOW-SCALE (unary precedent)** | ivic_zhai_full.html (alttext verbatim) |
| 14 | Qi–Qiao arXiv:2608.29558 (2026), "Luo's spectral large sieve on short intervals" | twisted spectral large sieve restricted to SPECTRAL windows \(T<t_j\le T+M\), \(\sqrt T<M\le T\) — "short intervals" are in \(t_j\), not in \(n\) | L²-ONLY | abs_2608.29558.html (abstract verbatim) |
| 15 | BFKM-line bilinear Kloosterman bounds (1601.05123, 1608.06160, 1612.05905, 1801.05880) | cancellation between Kloosterman sums with arguments in short intervals — object-level algebraic-geometry bounds; no Kuznetsov content, no fixed-\(g\) windowed-correlation application published | object-level; NOT spectral; NOT pointwise-ADP | q_kloo_short.xml (18 hits, all object-level) |
| 16 | Linnik dispersion method; Sarnak's Linnik–Selberg | second moments over shifts; Kloosterman-sum variance (mean-square) — dispersion = averaging over the shift, the exact operation P240 shows cannot slice to fixed \(g\) | L²-ONLY | kuznetsov-spectral-large-sieve-modern.md §5 |
| 17 | Estermann zeta literature | cotangent sums / Nyman–Beurling (9 arXiv hits); no window-scale \(\Omega\) machinery for the binary problem from pole structure | (none found) | q_estermann.xml (9 hits) |

Negative-coverage checks (live 2026-12-26, raw files on disk): arXiv abs "additive divisor"+"short interval" → exactly 1 irrelevant hit (Rudnick's function-field ICM survey, 1501.01769); "divisor problem"+"short intervals"+"Omega" → 0 hits; au:Kumar divisor+short → 0 hits; Titchmarsh-divisor titles (8) → all global sums over primes, none short-interval in the prime position. Rows 1–12 and 14–16 jointly cover every published spectral input we could find; **none is WINDOW-SCALE for the binary problem**.

## 7. The missing input: ML-B (windowed Motohashi error bound; Round 93)

The inventory has a positive residue. Three fetchable facts make a Prover route well-defined: (a) the identities are already window-agnostic — Motohashi's Thm 3/4 hold for arbitrary compactly supported weights (his own remark: the compactness requirement "is by no means restrictive"), so choosing \(W_{x,H}\) gives an exact spectral decomposition of each individual window, and no new identity is needed; (b) the spectral \(L^2\) cost of window input is already controlled at window scale — DI82b Thm 7 ([D1504, Lem 4.10]) shows a length-\(H\) window costs no excess spectrally (\(Y\) up to \(Q^2/N\)); the large-sieve half of any windowed spectral proof is available today; (c) no \(\Omega\)-barrier — see the Ivić–Zhai observation at the end of this section. P239 does not obstruct these lemmas: P239 blocks only inference from GLOBAL size bounds, and ML-B is a genuinely pointwise analytic input (a different object, exactly as Ivić–Zhai's Thm 1 is for the unary problem).

**Lemma ML-B (target gate; "windowed Motohashi error bound").** Fix \(g\ge1\) and \(\delta\in(0,1/2)\). In the notation of Motohashi 1994, Thm 3 [Mot94], let \(W\in C^\infty_c(0,1)\) with \(\|W^{(k)}\|_\infty\ll_k1\), put \(W_{x,H}(u)=W((u-x)/H)\), and let \(e_{\mathrm{cont}}(x,H,g)\), \(e_{\mathrm{disc}}(x,H,g)\), \(e_{\mathrm{hol}}(x,H,g)\) denote the continuous, discrete and holomorphic spectral terms of the identity applied to \(W_{x,H}\), e.g.
\[
e_{\mathrm{cont}}=\int_0^\infty\frac{|\zeta(1/2+ir)|^4}{|\zeta(1+2ir)|^2}\,\sigma_{2ir}(g)\,g^{-ir}\,\Theta(r;W_{x,H})\,dr,\qquad
e_{\mathrm{disc}}=g^{1/2}\sum_{j\ge1}\alpha_j\,\overline{t_j(g)}\,H_j^2(1/2)\,\Theta(\kappa_j;W_{x,H}).
\]
Then there exist \(\gamma=\gamma(\delta)>0\) and \(C\) such that for all \(X\ge2\), all \(H\in[X^{1/2+\delta},X]\), uniformly in the window position:
\[
\sup_{x\in[X,2X]}\bigl(|e_{\mathrm{cont}}|+|e_{\mathrm{disc}}|+|e_{\mathrm{hol}}|\bigr)\ \ll_{g,\delta,\varepsilon}\ H(\log X)^2\,X^{-\gamma+\varepsilon}.
\]

**Lemma ML-A (P228-restoration; what ML-B buys).** For every fixed \(g\ge1\), \(\delta\in(0,1/2)\) there are \(\gamma=\gamma(\delta)>0\), \(C\) such that for all \(X\ge2\), \(x\in[X,2X]\), \(H\in[X^{1/2+\delta},X]\):
\[
\textstyle\sum_{x<n\le x+H}d_2(n)d_2(n+g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2+O_{g,\delta}\bigl(C\,H(\log X)^2X^{-\gamma}\bigr)\quad\text{pointwise in }x.
\]
**ML-B \(\Longrightarrow\) ML-A directly**: the identity is exact (window-agnostic per row 6), so only the error estimate is new. Any fixed \(\gamma>0\) suffices; nothing better should be expected given the unary \(\Omega\) precedent. Note the \(L^2\)-over-\(x\) version of ML-B is essentially known (that is P237's content via the classical machinery); ML-B is its pointwise counterpart.

The new analytic content is **phase-sensitive**: the Bessel transforms \(\Theta(\kappa_j;W_{x,H})\) oscillate in \(\kappa_j\) with the window position \(x\), and the lemma asserts this oscillation produces cancellation effective on each individual window — precisely the "window-scale dispersion" object named by Round 92 (§5, item 4). The published large sieve destroys the \(t_j\)-phase that a pointwise statement must keep: it bounds \(\sum_j|\sum_na_n\rho_j(n)|^2\) and is blind to phases, so plugging it in pointwise costs the full spectral density — exactly where every published proof stops (they sum over \(x\) or over \(h\), i.e. exactly the operations P239/P240 disallow for the fixed-\(g\) pointwise target). Two sub-lemmas a Prover would have to establish inside ML-B:

- **ML-B1 (phase-sensitive spectral sum).** A pointwise bound for \(\sum_{|\kappa_j|\le K}\alpha_j\overline{t_j(g)}H_j^2(1/2)\Theta(\kappa_j;W_{x,H})\) with the \(\Theta\)-phase retained — a "\(\sup_x\) spectral large sieve". No published analogue exists (rows 2, 3, 14 are all \(L^2\)); the nearest tool is the DI large sieve plus the observation that \(\Theta(\kappa_j;W_{x,H})\) is a Bessel transform of a scale-\(H\) test function, so the sum is spectrally localized at \(K\asymp X/H\) — plausible but unproven.
- **ML-B2 (continuous spectrum at window scale).** Pointwise-in-\(x\) bounds for the \(|\zeta(1/2+ir)|^4\)-integral against \(\Theta(r;W_{x,H})\): the zeta fourth-moment integrand must be bounded on the actual oscillation range of \(\Theta(r;W_{x,H})\); the window scale \(H\ge X^{1/2+\delta}\) is exactly what makes this range finite (frequency cutoff \(\asymp X/H\le X^{1/2-\delta}\)).

**Lemma ML-C (pre-spectral equivalent; the same gate before spectralization).** Fixed-\(g\) windowed Kloosterman large sieve. For fixed \(g\), \(H\in[X^{1/2+\delta},X]\), \(W\) as above, and any coefficients \(|a_m|,|b_n|\ll d(\cdot)^A\) at scale \(\asymp X\), let \(\mathcal W_{x,H}(m,n,c)\) denote the Voronoi-transformed window weights (the archimedean Bessel/Vandermonde factors produced by Poisson/Kuznetsov from \(w_{x,H}(n)=W((n-x)/H)\); explicit shapes as in Topacogullari's §4 / Drappeau's §4). Then, uniformly in \(x\in[X,2X]\):
\[
\sup_x\Bigl|\sum_{c\ge1}\frac1{c^2}\sum_{m,n\asymp X}S(m,n+g;c)\,a_m b_n\,\mathcal W_{x,H}(m,n,c)\Bigr|\ \ll_\varepsilon\ X^\varepsilon H(\log X)^2X^{-\gamma},
\]
i.e. the DI spectral large sieve must hold with the \(L^2\)-over-window-positions **replaced by a sup over window positions**, at window scale, with a power saving over the trivial differencing transfer (P239 gives \(\sup_x\le X^{2/3+\varepsilon}\); ML-C asks for \(\ll H(\log X)^2X^{-\gamma}\), a saving of \(X^{1/6+\delta-\gamma}\) at \(H=X^{1/2+\delta}\)). For \(H=X\) (full dyadic window) ML-C must degenerate to the known global statements (DI82a / [D1504, Thm 5.1]) — a built-in consistency check for any Prover attempt.

**Traps recorded (named for future searchers; all live-checked 2026-12-26).**

1. Qi–Qiao arXiv:2608.29558 (2026) "Luo's spectral large sieve inequality on short intervals": the "short intervals" are intervals of the **spectral parameter** \(t_j\) (\(T<t_j\le T+M\)), not of the arithmetic variable — the closest published TITLE-level match for "spectral large sieve + short intervals" and the wrong kind of interval (L²-ONLY).
2. BFKM-line "Kloosterman sums with parameters in short intervals" (1601.05123, 1608.06160, 1612.05905, 1801.05880): object-level algebraic bounds between Kloosterman sums; no Kuznetsov/trace-formula content, not pointwise statements about the shifted convolution.
3. Linnik's dispersion method (and Sarnak's Linnik–Selberg): the dispersion is a second moment **averaged over the shift** — the exact operation P240 shows cannot slice to fixed \(g\).
4. No Estermann-zeta window-scale \(\Omega\) machinery exists on arXiv (9 hits, all cotangent-sum/Nyman–Beurling); the pole structure has never been translated into a window-scale \(\Omega\) result for the binary problem.

**The Ivić–Zhai no-\(\Omega\)-barrier observation.** The unary sibling has pointwise window asymptotics proven [IZ14, Thm 1] with tool the truncated Voronoï formula (their Lem 3.1) — a window-scale dispersion of the Kloosterman/Voronoï expansion that the binary case lacks (the binary expansion IS the spectral one, so the binary route must pass through ML-B). Their known \(\Omega\)-scale for the windowed unary error is \(V\gg U^{1/2}\) (their (3.3) hypothesis; large values \(|\Delta(x)|\ge c_3T^{1/4}\) are global-scale): at \(U=X^{1/2+\delta}\) this is \(\Omega(X^{1/4+\delta/2+o(1)})\) against main scale \(X^{1/2+\delta}\) — **sub-main-term**, so no known \(\Omega\)-result obstructs the binary target. Scope: no claim is made that ML-B is true — only that it is unproven, unobstructed by known \(\Omega\)-results, and the unique viable gate (the round-92 abstract witnesses do not construct an adversarial arithmetic sequence; a failure of ML-B would itself be a new obstruction result, not a known barrier).

## 8. Scope and limitations

- Witnesses are abstract functions satisfying (0.1) with equality; no adversarial arithmetic sequence is constructed, and nothing is claimed about the true \(d_2\) correlations in any window (Limit 1).
- The barrier does not obstruct window-scale dispersion attacks — it proves such attacks are the only route; the withdrawn Theorem 1.2 of [M20] remains withdrawn and open.
- No power-saving fixed-shift \(L^2\) and no fixed-shift density is proved; the conditional bridge (a power-saving \(L^2\ll X^{1-\gamma}H^2\log^4X\) at some fixed \(g_0\) would imply density \(O(X^{-\gamma})\) there) is registered but no current tool produces it.
- No \(\Lambda\)/prime content, no parity-barrier interaction, no twin-prime implication.
- **Inventory scope (Round 93, Limit 2).** The §6 classification is literature-scoped to fetchable sources: DI82a/DI82b, Meurman, Motohashi 1994 and Linnik are pre-arXiv and are anchored via fetched secondary restatements (Drappeau, Balkanova–Frolenkov, Topacogullari) and via the fetched numdam full text of Motohashi 1994 (OCR artifacts marked; quote-verification log in the Round-93 round doc). Items that could not be fetched verbatim were dropped, not classified. The inventory covers what was reachable on 2026-12-26; a single counterexample paper would falsify the "none WINDOW-SCALE" summary, and the search (arXiv API + ar5iv + numdam) is documented well enough to re-run.
- No claim is made that ML-B/ML-B1/ML-B2/ML-C are true; they are named open gates (ledger P241, status 开放).

## References

- [A92] Round 92 referee audit, `tmp/round92/audit.md` (ACCEPT WITH CORRECTIONS; C-1..C-3 mandatory, C-4..C-6 minor, all landed).
- [D1504] B. Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, arXiv:1504.05549; Theorem B (DI82a anchor), Lemma 4.9/4.10 (DI82b Thm 5/7 anchors), Theorem 2.1 (Kloosterman large sieve), Theorem 5.1 (dispersion output). Archived full text `tmp/round89/drappeau_full.txt` (line anchors in §6 table).
- [DI82] J.-M. Deshouillers and H. Iwaniec, *An additive divisor problem*, J. London Math. Soc. (2) **26** (1982), 1–14; *Kloosterman sums and Fourier coefficients of cusp forms*, Invent. Math. **70** (1982), 219–288 (both paywalled; not cited directly — anchored via [D1504] verbatim).
- [Mot94] Y. Motohashi, *The binary additive divisor problem*, Ann. Sci. École Norm. Sup. (4) **27** (1994), 529–572; full PDF fetched from numdam 2026-12-26, `tmp/round93-scout/raw/motohashi1994.pdf` (+ `.txt`; OCR imperfect in formulas, artifacts marked).
- [IZ14] A. Ivić and Wenguang Zhai, *On the Dirichlet divisor problem in short intervals*, Ramanujan J. **33** (2014), 447–465; arXiv:1209.0872 (full text via ar5iv, `tmp/round93-scout/raw/ivic_zhai_full.html`).
- [QQ26] Z. Qi and R. Qiao, *Luo's spectral large sieve inequality on short intervals*, arXiv:2608.29558 (abstract fetched verbatim, `tmp/round93-scout/raw/abs_2608.29558.html`).
- [M20] Round 88–92 companion note: *An elementary short-interval lower bound for additive divisor correlations*, `docs/papers/short-interval-additive-divisor-minorant.md` (Theorem 1.2 withdrawn; erratum and cross-reference in its §4.4).
- [M25] Round 89–91 companion results: P237 (boxed averaged asymptotic, imported from PSW arXiv:2503.02962v1) and P238 (all-order averaged singular series), `docs/ROUND89-psw-averaged-short-interval-asymptotic.md`, `docs/ROUND91-psw-all-order-averaged-constant.md`.
- [T18] B. Topacogullari, *The shifted convolution of generalized divisor functions*, Int. Math. Res. Not. **2018** (2018), no. 24, 7681–7724; arXiv:1605.02364 (full text fetched, `tmp/round93-scout/raw/topac_1605_full.html`; abstract previously fetched in Round 92).
- [BF16] O. Balkanova and F. Frolenkov, arXiv:1612.01143 ("the same upper bound" on the binary ADP error term; archived `tmp/round89/bf_full.html`).
- [W26] M. P. A. Walsh, correlation sums of divisor functions, arXiv:2610.40439 (Thm 1.1 archived `tmp/round89/walsh_full.txt`).
- [S93] Round 93 scout report: `tmp/round93-scout/report.md` + `summary.md`; anchor records `tmp/round93-scout/sources/*.md` (6 files); raw fetches `tmp/round93-scout/raw/` (18 files, live 2026-12-26). Quote-verification log: `docs/ROUND93-window-scale-tool-inventory.md`.
- [W92] Round 92 proof document `tmp/round92/proof.md` with exact-arithmetic checks `tmp/round92/check_p239.py` (13/13 PASS, `python -I`).
