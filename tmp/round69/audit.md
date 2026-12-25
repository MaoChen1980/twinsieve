# Independent adversarial audit of P221 (Round 69)

## Verdict

**ACCEPT WITH CORRECTIONS.** Theorem 1.3 and its two explicit rate-range
instances are correct. One displayed divisor bound used in §4.6 is not valid for
arbitrary slowly varying delta_X; the required conclusion nevertheless follows
from a simpler bound. There is also an O-subscript slip in (1.5).

## (i) Refined model error

From (3.9), divide by the main term M = (sigma_{-1}(g)/zeta(2)) t^2.

- (1/zeta(2)) sum_{d|g} A_d^2/d = t^2 sigma_{-1}(g)(1+O(delta)) + O(t sigma_{-1}(g));
  relative error O(delta)+O(1/t).
- O_eta(t^2 sigma_0(g)/R) divided by M is
  O_eta(sigma_0(g)/(R sigma_{-1}(g))) <= O_eta(sigma_0(g)/R), since sigma_{-1}(g)>=1.
- O(t sigma_{-1}(g)) divided by M is O(1/t), with absolute constant.

Hence
  S_g(t) = (sigma_{-1}(g)/zeta(2)) t^2
    (1+O(delta)+O_eta(sigma_0(g)/R)+O(1/t))
is a valid consequence of (3.9). The hypotheses delta<eta/2 used for
|A_d|<<t and for the tail estimates remain satisfied in §4.6 because
delta_X<=c0<=eta/4. No issue.

## (ii) Arbitrary delta_X -> 0 and sigma_0(g)/R

The conclusion sigma_0(g)/R <= 1/log X is true, but the displayed proof
  sigma_0(g) <= exp(O(log g/log log g))
             <= exp(O(delta_X log X/log log X))
is not uniformly valid. Take delta_X=1/log X (which tends to 0) and g=2. The
right side would be exp(O(1/log log X)) -> 1, contradicting sigma_0(2)=2.
The second inequality also fails for a fixed large g along delta_X=1/log X,
and for arbitrary delta_X with delta_X log X -> 0. The difficulty is that log g
can be much smaller than delta_X log X.

The needed bound has a simple uniform repair. Since sigma_0(g)<=2 sqrt(g) and
delta_X<=c0<=eta/4,
  sigma_0(g)/R <= 2 X^{delta_X/2}/X^eta <= 2 X^{eta/8-eta}
                 = 2 X^{-7 eta/8} <= 1/log X
for all sufficiently large X (and all g<=X^{delta_X}). Alternatively use the
standard bound sigma_0(g)<=exp(O(log X/log log X))=X^{o(1)} for g<=X^{c0};
both are independent of the rate of delta_X. Thus no uniformity in the
progress of delta_X is required, and the threshold for X is independent of
delta_X. Replace the two displayed inequalities in §4.6 accordingly.

Everything else is absorbable uniformly: the cross terms are
O(H X^{-c}(log X)^{15/4})=o(H/log X); the freezing error is
O_eta(H^2(log X)^2/(X eta))=o(H/log X); the CRT term is
R^4=X^{4 eta}=o(H/log X); O(1/t)<=1/log X; and O_eta(sigma_0/R) is covered
above. The only remaining parameter error is O(delta_X), with absolute
constant. The union bound with delta_X<=c0<=c_*/8 gives
|E|<<X^{delta_X}+X^{1-c+delta_X}=O_epsilon(X^{1-c_*/2}) uniformly. So the
statement of Theorem 1.3 is unaffected.

## (iii) The two explicit choices

1. delta_X=(log X)^{-alpha}, 0<alpha<1. Then
   G=X^{delta_X}=exp((log X)^{1-alpha}), delta_X->0 and eventually
   delta_X<=c0. Since alpha<1, (log X)^{-1}=o((log X)^{-alpha}), so the error
   is O((log X)^{-alpha}); the constant also depends on epsilon. Thus the
   statement should read O_{epsilon,alpha}((log X)^{-alpha}), not O_alpha
   (likewise in the abstract), unless dependence on the fixed epsilon is
   explicitly allowed by convention. The shift range is correct.
2. delta_X=(log log X)^{-A}, A>0. Then
   G=X^{1/(log log X)^A}, delta_X->0, and
   O(delta_X)+O_epsilon(1/log X)=O_{epsilon,A}((log log X)^{-A}), because
   1/log X=o((log log X)^{-A}). Correct. The shift range is correct.

For both explicit choices delta_X log X -> infinity, so the sharper form of the
sigma_0 bound would happen to be valid; it is still not valid for arbitrary
delta_X->0 claimed in Theorem 1.3, hence the repair in (ii) is required.

## Unconditionality

The new theorem is a conditional-free quantitative corollary of the previous
unconditional input chain; no unproved conjecture is used.
