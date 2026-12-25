# Independent adversarial audit of P220 (Round 68)

## Verdict

**ACCEPT WITH CORRECTIONS.** The two main theorems are correct and unconditional.
There is one false intermediate equality in the Gronwall passage; replacing it by
the valid relative-asymptotic statement leaves both theorems unchanged.

## 1. The kappa-refined proof of Theorem 1.1

Fix epsilon and kappa, then eta = epsilon/40, c = c(epsilon,eta), c_* = min(c,1/2),
delta = min{c_*/8, eta/4, kappa/100}. The parameters are all fixed before X -> infinity.

- The only error proportional to a parameter that is retained in the final
  O(kappa) is the O(delta) term. In the model lemma its constant is absolute:
  after d | g and d <= X^delta, |log d - gamma| <= delta*t + gamma, giving
  sum_{d|g} A_d^2/d = t^2 sigma_{-1}(g)(1 + O(delta)) + O(t sigma_{-1}(g)),
  with absolute implied constants (delta < 1/2, gamma absolute). Hence
  O(delta) = O(kappa) with an absolute implied constant by delta <= kappa/100.
- All errors carrying eta or c dependencies are absorbed after eta, delta (hence
  epsilon, kappa) are fixed: O_eta(de/R), O_eta(t^2 sigma_0(g)/R), and
  O_eta(sigma_0(g)/t); sigma_0(g) <= X^{o(1)} uniformly for g <= X^delta; the
  cross term X^{-c}(log X)^{15/4}; the freezing error
  H(log X)^3/(X eta log X) <= X^{-epsilon}(log X)^3/eta; R^4 = X^{4 eta} = o(H);
  O(1/log X) from t = log x = log X + O(1); and O(1/t). For fixed epsilon,kappa,
  each tends to zero, uniformly in g <= X^delta, and X may be taken large relative
  to kappa. The final absolute C in (4.4) is therefore justified; the proof does
  not silently need constants uniform as epsilon -> 0.
- delta <= eta/4 gives delta < eta/2, so d <= g <= X^delta < R in the model
  lemma and g <= X^delta <= H in the freezing step; delta small also gives
  g <= H and keeps the union-bound exponents valid. No gap found.

## 2. Min, average, max

The three singular-series facts are all correct:

- sigma_{-1}(g) >= 1 = sigma_{-1}(1), with equality at g=1;
- sum_{g<=G} sigma_{-1}(g) = zeta(2)G + O(log G), exactly as displayed;
- Gronwall (max form): max_{g<=G} sigma_{-1}(g) = (e^gamma + o(1)) log log G.

Because the O(kappa) in (4.16) is uniform over g, min and max can be sandwiched:
max_g C(g)(1+O(kappa)) = (max_g C(g))(1+O(kappa)), and similarly for the min
(using C(g)>=1/zeta(2)). No positivity issue: for fixed kappa the implied constant
can be enlarged so the bound holds for all kappa. The average sums the same uniform
error divided by G. Correct.

**Correction.** In (4.5), and in Round68 section 2, the line

  (e^gamma+o(1)) log log G = e^gamma log log X + O(1)

is false as written: the o(1) term times log log X may be o(log log X), not O(1).
The valid statement is

  max sigma_{-1}(g) = (e^gamma+o(1)) log log G = e^gamma log log X (1+o(1)),

using log log G = log log X + log delta + o(1) = log log X + O(1).
This suffices for the theorem, since the final assertion only needs relative
o(1); absorb it into O(kappa). Replace the offending display accordingly.

## 3. Uniformity / circularity

No circularity. The single set E = tail union all integer shifts E_0-g works for
every g <= X^delta simultaneously; outside E both x and x+g avoid E_0. The maximum
or minimising g may depend on x, but the error bound is uniform in g, so taking
extremes over the finite set is legitimate. Same E for all three assertions.

## 4. Unconditionality

Theorem 1.2 is unconditional: it is a corollary of Theorem 1.1, whose inputs
(MRTT quantitative U^2, the dual Gowers lemma, Shiu, the elementary model and
Gronwall) are all unconditional. No twin-prime or other unproved conjecture is
used. It does not prove the twin prime conjecture.
