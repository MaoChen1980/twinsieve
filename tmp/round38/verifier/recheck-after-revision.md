# Recheck after revision 1

Revised snapshot SHA256: `8E9A19B4EB6EE7F444BBED2B934C4537D3DD9C023FF9E487351E4B0B41B2FC4C`
(LastWriteTime 2026-12-26 03:31:04 +08:00). Mathematical formulas are unchanged
from the audited snapshot except the explicit \(n\ge2\) conditions.

**Verdict: ACCEPT.**

Confirmed changes from the diff:

- rank-one terminology removed; now "product of two affine-linear forms".
- "globally nonnegative" explicitly defined as all of \(\mathbb R^C\).
- \(\widehat d_s\) and \(v_C\) defined; \(n\ge2\) added to (2.2),(4.1), and
  layer / abstract / summary wording.
- \(\tau\)-degree wording now says only the nonminimal \(P_C\) has degree
  \(2^C-2\), and that \(|\mathcal D_C|\) grows.
- citations changed to [A26, Theorem 5.1], [A26, Theorem 3.1],
  [D26, §5], [W26, Theorem 1.1].
- \(A_C=M_C\) is stated, with the distinction from the \((C+1)\)-node
  detector of [D26, §2.1].
- squarefree restriction on both arguments stated.
- "proposed AP extensions" replaced by a reference to [D26, §5].

One residual, non-blocking wording nit: the paragraph after the proof of
Theorem 3.1 still says \(L_C(n)=\mu(n)\) "changes sign on squarefree numbers
in the layer ... and \(Q_C\) is therefore an indefinite product of two affine
forms." A sign change of \(L_C\) alone does not prove the product is negative
(the other factor \(M_C\) vanishes at every squarefree composite in the
layer). The conclusion is nevertheless true: \(L_C\) is affine with nonzero
constant term and \(M_C\) is linear with zero constant term, so they are
nonproportional nonconstant affine forms and their product is indefinite
(equivalently \(Q_3(400,1700)=-9646/3<0\)). Suggest replacing "therefore"
by this direct argument. This does not affect any theorem or the ACCEPT
verdict.
