# Referee audit: §6 and Proposition 6.1

**Target:** `docs/papers/short-interval-all-divisor-correlations.md`, §6 (lines 299–351).

**Verdict: ACCEPT.** The identity
\[
\mathfrak S_{k,\ell}(1)=\prod_p(1-r_{p,k}r_{p,\ell})=C_{k,\ell}
\]
is correct for all fixed \(k,\ell\ge2\), including \(p=2\), with the stated conventions. I found no sign error or missing normalization factor.

## 1. Walsh's normalization

I checked the displayed definition in Walsh, arXiv:2610.40439v2, equation (1.2), at
<https://arxiv.org/html/2610.40439v2>. It reads
\[
\mathfrak S_{k,\ell}(h)
 =\prod_p(1-p^{-1})^{k+\ell-2}I_{p,h},
\qquad
I_{p,h}=\int_{\mathbb Z_p}d_k(p^{v_p(u)})\,d_\ell(p^{v_p(u+h)})\,du,
\]
with normalized Haar measure. Setting \(h=1\) gives exactly (6.1), term for term. The hypotheses in Walsh are \(k,\ell\ge1\), so the restriction \(k,\ell\ge2\) in the proposition is harmless. There is no extra Euler factor, power of \(p\), or normalization constant to insert.

As a normalization check, for \(k=\ell=2\),
\[
I_{p,1}=x^{-1}+x^{-1}-1,\qquad x^{2}I_{p,1}=1-p^{-2},
\]
so \(\mathfrak S_{2,2}(1)=\prod_p(1-p^{-2})=\zeta(2)^{-1}=6/\pi^2\). This is the familiar leading constant \(\zeta(2)^{-1}\) in
\(\sum_{n\le X}d(n)d(n+1)\sim \zeta(2)^{-1}X\log X\), and matches the coefficient in Walsh's Theorem 1.1. Thus the normalization is independently consistent.

## 2. The p-adic partition and all measures

Put \(x=1-p^{-1}\). For \(a\ge1\),
\[
\mu_p(v_p(u)=a)=p^{-a}-p^{-(a+1)}=p^{-a}x.
\]
Also \(\mu_p(v_p(u)=0)=x\). The partition used in the proof is:

* **\(p\mid u\):** \(v_p(u)=a\ge1\), while \(u+1\) is a unit. Hence \(d_\ell(p^{v_p(u+1)})=d_\ell(1)=1\), and the contribution is
  \[
  \sum_{a\ge1}d_k(p^a)\mu_p(v_p(u)=a)
  =x\sum_{a\ge1}d_k(p^a)p^{-a}.
  \]
* **\(p\mid u+1\), with \(u\) a unit:** automatically \(u\equiv-1\pmod p\), so \(v_p(u)=0\) and \(v_p(u+1)=b\ge1\). The contribution is
  \[
  \sum_{b\ge1}d_\ell(p^b)\mu_p(v_p(u+1)=b)
  =x\sum_{b\ge1}d_\ell(p^b)p^{-b}.
  \]
* **Neither:** there are \(p-2\) residue classes modulo \(p\), the measure is
  \[
  \frac{p-2}{p}=1-\frac2p,
  \]
  and both valuations vanish, so the integrand is \(d_k(1)d_\ell(1)=1\). For \(p=2\) this set is empty and its measure is correctly \(0\); no division by \(p-2\) occurs.

The three measures sum to
\[
x\sum_{a\ge1}p^{-a}+x\sum_{b\ge1}p^{-b}+(1-2/p)
 =p^{-1}+p^{-1}+1-2/p=1.
\]
The exceptional points \(u=0\) and \(u=-1\), where a valuation is \(+\infty\), form a set of Haar measure zero and do not affect the integral. The convention \(d_k(p^0)=d_k(1)=1\) is the standard one for the \(k\)-fold divisor function (counting ordered factorizations), and it is exactly what makes the two unit cases above read \(d_k(1)=d_\ell(1)=1\).

## 3. The generating-function evaluation and signs

For \(a\ge0\),
\[
d_k(p^a)=\binom{a+k-1}{k-1}.
\]
The binomial series converges absolutely at \(t=1/p\):
\[
\sum_{a\ge0}\binom{a+k-1}{k-1}t^a=(1-t)^{-k}\qquad(|t|<1),
\]
so, with \(x=1-1/p\),
\[
x\sum_{a\ge1}d_k(p^a)p^{-a}
 =x\left(x^{-k}-1\right)=x^{1-k}-x.
\]
Similarly the second sum is \(x^{1-\ell}-x\). Therefore
\[
\begin{aligned}
I_p
 &= (x^{1-k}-x)+(x^{1-\ell}-x)+\left(1-\frac2p\right)\\
 &=x^{1-k}+x^{1-\ell}-2x+(2x-1)
  =x^{1-k}+x^{1-\ell}-1.
\end{aligned}
\]
The sign in the last term is \(-1\), not \(+1\) or \(-2\): the middle term is \(1-2/p=2x-1\), and its \(+2x\) cancels the two \(-x\)'s. This check is exact for every prime, including \(p=2\).

Multiplying by \(x^{k+\ell-2}\) gives
\[
\begin{aligned}
x^{k+\ell-2}I_p
 &=x^{\ell-1}+x^{k-1}-x^{k+\ell-2}\\
 &=1-(1-x^{k-1})(1-x^{\ell-1})\\
 &=1-r_{p,k}r_{p,\ell},
\end{aligned}
\]
because \(r_{p,k}=1-x^{k-1}\) and \(r_{p,\ell}=1-x^{\ell-1}\). This is precisely the local Euler factor used in \(C_{k,\ell}\) at (2.9)/(0.2).

## 4. Explicit check at \(p=2\)

Here \(x=1/2\) and the middle measure is zero. Directly,
\[
I_{2,1}=\sum_{a\ge1}\binom{a+k-1}{k-1}2^{-(a+1)}
       +\sum_{b\ge1}\binom{b+\ell-1}{\ell-1}2^{-(b+1)}
 =2^{k-1}+2^{\ell-1}-1.
\]
Since \(r_{2,k}=1-2^{-(k-1)}\),
\[
2^{-(k+\ell-2)}I_{2,1}
 =1-(1-2^{-(k-1)})(1-2^{-(\ell-1)})
 =1-r_{2,k}r_{2,\ell}.
\]
For example, at \(k=\ell=2\), \(I_{2,1}=3\) and \(2^{-2}I_{2,1}=3/4=1-(1/2)^2\). The formula therefore remains valid at the only prime where the number of excluded residues is zero.

## 5. Convergence and positivity

For fixed \(k\), the series used above is absolutely convergent because
\[
\binom{a+k-1}{k-1}\ll_{k}a^{k-1},\qquad
\sum_{a\ge1}a^{k-1}p^{-a}<\infty.
\]
Thus the local integral is absolutely convergent and the interchange of sum and integral is justified (equivalently, the partition integrand is bounded by an integrable function).

For the Euler product, \(0<r_{p,k}<1\), so every local factor lies in \((0,1)\). Moreover, using \(1-(1-t)^{k-1}\le(k-1)t\) for \(0\le t\le1\),
\[
0<r_{p,k}r_{p,\ell}\le\frac{(k-1)(\ell-1)}{p^2}.
\]
Since \(\sum_p p^{-2}<\infty\), we have \(\sum_p r_{p,k}r_{p,\ell}<\infty\). Hence
\[
\prod_p(1-r_{p,k}r_{p,\ell})
\]
converges absolutely to a finite strictly positive number (the finite set of primes where the crude lower bound is negative is harmless, since each individual factor is already positive). No conditional convergence or limiting argument is needed.

## 6. Independent numerical spot check

As a mechanical sanity check, I evaluated the two finite sums defining \(I_p\) over the rationals for \(p\in\{2,3,5,7,11\}\) and \(2\le k,\ell\le5\), truncated at \(a,b\le80\). Every truncated value agreed with \(x^{1-k}+x^{1-\ell}-1\) up to the explicit geometrically small tail, and the exact rational identity
\[
x^{k+\ell-2}\bigl(x^{1-k}+x^{1-\ell}-1\bigr)
 =1-\bigl(1-x^{k-1}\bigr)\bigl(1-x^{\ell-1}\bigr)
\]
held in all cases. (The proof itself is algebraic and does not rely on this computation.)

## 7. Conclusion

The partition is disjoint up to measure-zero sets, its three measures sum to one, \(d_k(p^0)=d_\ell(p^0)=1\) is used consistently, the middle measure is exactly \(1-2/p\), the signs in \(I_p=x^{1-k}+x^{1-\ell}-1\) are correct, the \(p=2\) case is valid, and both the local generating series and the global Euler product converge absolutely. Finally, the normalization agrees exactly with Walsh (1.2), including the factor \((1-p^{-1})^{k+\ell-2}\) and normalized Haar measure. **ACCEPT, with no corrections required.**
