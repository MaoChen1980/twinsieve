# round98 summary (≤10 lines) — Prover self-report, POST-AUDIT state
# (2026-12-26; independent Referee verdict: **ACCEPT WITH CORRECTIONS** — all
# five corrections C-1..C-5 applied to proof.md/sources; headline CONFIRMED)

1. **HEADLINE (PROVED, referee-confirmed): hierarchy Problem 2.5 (2.3) is CLOSED —
   answer YES.** Explicit exactly-rational superpolynomially-decaying solution:
   $a_k=-r_k/k$, $r_k=[w^k]\exp(1-(1-w)^{-1/2})=e\,q_k$ ($q$ = the P244 kernel
   function's coefficients, $q_0=e^{-1}$): $a_1{=}1/2, a_2{=}1/8, a_3{=}7/144,\dots$
   with $\sum|a_k|k^R<\infty\ \forall R$ and $\sum a_kk^n=\delta_{n,1}$ absolutely.
2. **Mechanism (Lemma 98.1)**: dividing coefficients by $k$ shifts moments down
   one; P244's kernel element $c=(q_k)_{k\ge1}$ has all $n{\ge}1$ moments 0 and
   nonzero sum $-e^{-1}$ ⟹ $-e\cdot c/k$ is a solution. The round-96 truncation
   family was the finitary model of exactly this construction (fails at moment
   $N{+}1$; the infinite flat kernel never fails).
3. **All four leads verified**; one correction: Lead C(iii)'s premise "Q ∉ Wiener"
   is FALSE — $q\in\ell^1$, so $Q$ IS a Wiener function; the P244 kernel IS a
   Wiener null-jet function (all boundary jets at $w{=}1$ vanish).
4. **Round-96 Abel residue CLOSED (YES)** + erratum: its "necessarily
   $\sum|a_k|=\infty$" line used the non-existent converse of Abel's theorem
   (fetched anchor; Tauberian caveat verbatim).
5. **New structure (PROVED)**: solution set $=a^0+\ker T_{n\ge1}$; λ-freedom
   (every $\lambda\in\mathbb C$ realized as $\sum a_k$); shift orbit of $Q$ lies in
   the full ($n\ge0$) kernel; continuum family $a^{(\alpha)}$, $\alpha\in(0,1)$,
   with $a_1=\alpha$ exactly; jets⇄Abel⇄moments dictionary (Stirling);
   explicit $G\in$ Wiener-$s$ with the exact boundary jet of $\lambda+\log w$
   at $w=1$; exact Newton/binomial moments $c_j=(-1)^j(\lambda-H_j)$ (Lead D).
6. **Consequence recorded**: on squarefree $n$, $f(n)=\sum a_kd_k(n)=\mathbf 1_{\{
   n\text{ prime}\}}$ exactly (absolutely convergent): a moment-series prime
   detector with rational superpolynomially-decaying coefficients EXISTS
   (no polynomial-time/ computational claim).
7. Consistency: Prop 2.4 (exponential impossible) stands — solution is
   subexponential as forced; P245 stands (truncations were the wrong
   approximants); Step-1 sharpened (Lemma 98.0: convergent moments force $s$
   automatically, so (2.3)'s two conditions coincide).
8. Verification: `verify_round98.py` (python -I, Fractions only, zero floats;
   8 sections) ALL PASS — P_n recursion exact to n=6, finitary kernel-shift
   model N≤12, rational parametrization + ODE check to order 40, Stirling
   dictionaries, $G'$ residue cancellation, λ-freedom; partial sums displayed
   as exact Fractions (convergence is proved, not numerics).
9. Sources: `sources/abel-summability.md` (verbatim, used only for the
   erratum); `sources/wiener-algebra.md` (terminology-only; arXiv
   definitional quotes after Wikipedia/curl TLS failures — honest fetch log
   inside; NO classical Wiener theorem load-bearing). *Post-audit C-2*: the
   1310.3496 quote's tail was corrected to the verbatim "so-called Gevrey
   norms" (the pre-audit "s[tandard iterative schemes]" splice was
   non-verbatim); C-3 inserted the omitted "radius of convergence 1" clause;
   C-4 fixed the raw-XML path.
10. Residue OPEN: kernel structure (is $\ker T$ the span of $Q$'s shift
    orbit? drop/forced-fill bijection $\ker_{n\ge0}\cong\ker_{n\ge1}$ recorded),
    general surjectivity $T(s)=\mathbb C^{\mathbb N}$?, asymptotics of $r_k$
    (only $|r_k|\le C_Nk^{-N}$ proved), closed form for $\lambda=\int_0^1(1-R)/t>0$.
