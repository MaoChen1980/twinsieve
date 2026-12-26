# Round 18 prover：由 \(M_k(F)>T\) 与一个可容许 \(k\)-元组直径 \(D\) 到无条件 \(H_1\) 上界

- 目录：`tmp/round18/prover/`（本文件、`h1_from_Mk.py`；只读引用的原文快照仍在 `tmp/round17/prover/sources/`）。
- 本文件只做**公式、阈值与取整换算**；不联网重算文献表，不声称任何新纪录，也不重新构造可容许元组。
- 主要一手来源：
  - J. Maynard, *Small gaps between primes*, arXiv:1311.4600v3（下称 M），25 pp.
  - D. H. J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, arXiv:1407.4897v4（下称 P8b），80 pp.
- 页码均指 arXiv PDF 的页脚页码；以下引用已和本地 PDF 原文核对。

---

## 0. 结论先写

设 \(k\ge2\)，\(H=\{h_1,\dots,h_k\}\) 是一个可容许 \(k\)-元组，直径为
\[
D:=\max_{1\le i,j\le k}(h_i-h_j).
\]
设我们已有一个**严格**下界
\[
M_k(F)>T\qquad\text{（某个对称 \(F\ne0\) 的固定比值；于是全局 \(M_k\ge M_k(F)>T\)）}.
\]
若 \(T\ge4\)（\(T=4\) 时依靠严格 \(>\)），则用 Bombieri–Vinogradov 定理和
Maynard Prop. 4.2 可得
\[
\boxed{\ H_1:=\liminf_{n\to\infty}(p_{n+1}-p_n)\le D.\ }
\tag{0.1}
\]
这里：

- 若 \(T>4\)，可取**显式**的
  \[
  \theta=\frac14+\frac1T\in(2/T,1/2);
  \]
  事实上任意 \(2/T\le\theta<1/2\) 都可以。
- 若 \(T=4\)，不能仅由数值 \(T=4\) 给出一个固定的 \(\theta<1/2\)；但由严格假设 \(M_k(F)>4\)，可取任意
  \[
  \frac{2}{M_k(F)}<\theta<\frac12
  \qquad\text{（例如 }\theta=\tfrac14+\tfrac1{M_k(F)}\text{）}.
  \]
  该区间非空正是严格 \(>4\) 的用途。
- 结果就是 \(H_1\le D\)，**没有** \(D+O(\varepsilon)\) 或对数损失；\(\theta\) 的选择只进入证明中的 \(r_k\)，不进入最后的常数 \(D\)。
- **只用 m=1（至少两个素数，即 DHL[k,2]）**；\(M_k>4\) 是 \(\theta\to1/2\) 时的阈值。若换成 m=2（至少三个素数，DHL[k,3]），阈值是 \(M_k>8\)，不是这里需要的东西。
- **不需要把 DHL[k,m+1] 当作额外假设输入**；Maynard Prop. 4.2 本身就是从 \(M_k\) 与 level \(\theta\) 推出“至少 \(r_k\) 个素数”的定理。说“得到 DHL[k,2]”只是把这个结论换个名字。

---

## 1. 一手文本中的两条事实

### 1.1 Maynard Prop. 4.2（M, p.5）

Maynard 定义（M, p.5）
\[
M_k=\sup_{F\in\mathcal S_k}
 \frac{\sum_{m=1}^kJ_k^{(m)}(F)}{I_k(F)},\qquad
r_k:=\Bigl\lceil\frac{\theta M_k}{2}\Bigr\rceil,
\tag{1.1}
\]
并证明：若 primes 有 level of distribution \(\theta>0\)，则对任意可容许
\(H=\{h_1,\dots,h_k\}\)，存在无穷多个 \(n\) 使至少 \(r_k\) 个 \(n+h_i\)（\(1\le i\le k\)）是素数。
同一命题还给
\[
\liminf_n(p_{n+r_k-1}-p_n)\le\max_{1\le i,j\le k}(h_i-h_j).
\tag{1.2}
\]
注意 \(M_k\) 这里是**全局上确界**；固定 \(F\) 的 \(M_k(F)=kJ_k(F)/I_k(F)\) 只给
\(M_k\ge M_k(F)\)。

### 1.2 Level of distribution：只能取 \(\theta<1/2\)

- Maynard p.2 定义 level of distribution（式 (1.3)）并指出：Bombieri–Vinogradov 定理给每个
  \(\theta<1/2\)；不证明 \(\theta=1/2\) 本身。
- P8b p.6 Theorem 2.3 的原话是：
  “The Bombieri-Vinogradov theorem ... \(EH[\vartheta]\) holds for every fixed
  \(0<\vartheta<1/2\).”
- 因而在无条件证明中必须取 \(\theta<1/2\)，不能把 \(\theta=1/2\) 当作已知输入。
  但因为只需要严格不等式（见 §2），取一个足够接近 \(1/2\) 的 \(\theta<1/2\) 就够了。

### 1.3 P8b 的等价阈值表述（用于交叉核对）

P8b p.13 Theorem 3.8：若存在固定的 \(0<\vartheta<1\) 使 \(EH[\vartheta]\) 成立，且
\[
M_k>\frac{2m}{\vartheta},
\tag{1.3}
\]
则 \(DHL[k,m+1]\) 成立（\(DHL[k,j]\)：每个可容许 \(k\)-元组有无穷多个平移，其中至少 \(j\) 个为素数）。
取 \(m=1\) 并用 BV 的 \(\vartheta<1/2\)：若 \(M_k>4\) 严格，选
\(\vartheta\in(4/M_k,1/2)\)，便有 \(M_k>2/\vartheta\)，于是 \(DHL[k,2]\)。
这与 Maynard Prop. 4.2 的 \(r_k\ge2\) 条件完全一致；二选一即可，不必同时作为假设。

---

## 2. 推导、阈值与取整

### 2.1 为什么“至少两个素数”给出 \(H_1\le D\)

固定可容许 \(H\)，直径 \(D=\max_i h_i-\min_i h_i\)。若无穷多个 \(n\) 使至少两个
\(n+h_i\)（\(h_i\in H\)）为素数，则对每个这样的 \(n\)，这两个素数的差不超过 \(D\)。
由于所得 \(n\) 无界，落入的素数间隙也无界地出现，因此
\[
\liminf_{n\to\infty}(p_{n+1}-p_n)\le D
\quad\Longleftrightarrow\quad H_1\le D.
\tag{2.1}
\]
这里不要求两个素数之间没有其他素数；只要区间内有至少两个素数，其中必有一个相邻素数间隙
\(\le D\)（该区间长度 \(\le D\)）。

### 2.2 需要 \(r_k\ge2\)；这是 \(m=1\)

Maynard 的 \(r_k\) 是至少出现的素数个数。要得到 \(H_1\) 的界，只需
\[
r_k=\Bigl\lceil\frac{\theta M_k}{2}\Bigr\rceil\ge2
\quad\Longleftrightarrow\quad
\frac{\theta M_k}{2}>1.
\tag{2.2}
\]
（\(\lceil x\rceil\ge2\iff x>1\)；\(x=1\) 时 \(\lceil x\rceil=1\) 不够。）
这就是 P8b 的 \(m=1\) 情形：\(DHL[k,1+1]=DHL[k,2]\)。
若用 \(m=2\)，条件会变成 \(M_k>2m/\theta=4/\theta\)，在 \(\theta\to1/2\) 时需要 \(M_k>8\)，
那会保证三个素数；但对 \(H_1\) 不需要，且 \(M_k>4\) 不能推出 \(M_k>8\)。

### 2.3 \(\theta<1/2\) 时的严格阈值是 \(M_k>4\)

在 BV 下可取任意 \(\theta<1/2\)。条件 (2.2) 等价于
\[
M_k>\frac{2}{\theta}.
\tag{2.3}
\]
存在 \(\theta<1/2\) 满足它当且仅当
\[
M_k>\inf_{\theta<1/2}\frac{2}{\theta}=4,
\tag{2.4}
\]
这里下确界是 \(4\) 但不在 \(\theta<1/2\) 内取到，所以是严格 \(>\)：
- 若 \(M_k>4\)，取 \(\theta\) 满足 \(2/M_k<\theta<1/2\) 即得 (2.3)。
- 若 \(M_k=4\)，则对所有 \(\theta<1/2\)，\(\theta M_k/2=\theta\cdot2<1\)，从而 \(r_k=1\)；不能推出两个素数。
- 若 \(M_k<4\)，更不可能。

**结论：在“\(\theta=1/2\) 归一化”下阈值写作 \(M_k>4\)；在真正无条件可用的 BV 下，严格 \(M_k>4\) 仍然足够，因为可取 \(\theta\to1/2\)。**

### 2.4 给定严格下界 \(M_k>T\) 时如何处理取整

真实关系是 \(r_k=\lceil\theta M_k/2\rceil\)。若只知道严格下界 \(M_k>T\)，则因为
\(\theta M_k/2>\theta T/2\)，任意整数大于 \(\theta T/2\) 至少为
\(\lfloor\theta T/2\rfloor+1\)，所以
\[
\boxed{\quad
r_k\ge\Bigl\lfloor\frac{\theta T}{2}\Bigr\rfloor+1.
\quad}
\tag{2.5}
\]
特别地，若 \(\theta T/2\ge1\)，则 \(r_k\ge2\)。注意这里用的是**严格** \(M_k>T\)：
- 若 \(M_k=T\)（或只给弱下界 \(M_k\ge T\)），则只能用 \(\lceil\theta T/2\rceil\)；当
  \(\theta T/2=1\) 时它等于 \(1\)，不够。
- 因而“\(M_k>4\) 严格”在边界 \(\theta\to1/2\)、\(T=4\) 时是必要的；弱 \(M_k\ge4\) 不可。

### 2.5 \(T>4\) 时的显式 \(\theta\)

若 \(T>4\)，取
\[
\boxed{\ \theta:=\frac14+\frac1T\ }.
\tag{2.6}
\]
则
\[
0<\frac{2}{T}<\frac14+\frac1T<\frac12
\quad\Longleftrightarrow\quad T>4,
\]
且
\[
\frac{\theta T}{2}
=\frac{T}{8}+\frac12
=1+\frac{T-4}{8}>1.
\tag{2.7}
\]
于是对真实 \(M_k>T\)，
\[
\frac{\theta M_k}{2}>\frac{\theta T}{2}>1
\quad\Longrightarrow\quad
r_k=\Bigl\lceil\frac{\theta M_k}{2}\Bigr\rceil\ge2.
\tag{2.8}
\]
这是完全显式且只用有理数 \(T\) 的选择。也可以用任意
\(\theta\in[2/T,1/2)\)：其中 \(\theta=2/T\) 是边界，此时 \(\theta T/2=1\)，
要靠严格 \(M_k>T\) 才得到 \(\theta M_k/2>1\)；取 (2.6) 则连 \(\theta T/2>1\) 也是严格的。
当写 \(\theta=1/2-\varepsilon\) 时，
\[
\varepsilon:=\frac12-\theta=\frac14-\frac1T=\frac{T-4}{4T}>0,
\tag{2.9}
\]
而 \(\theta T/2>1\) 恰好是 \(T>4\)。若用另一种“允许 \(\varepsilon\)”的写法，
阈值是 \(M_k>2/(1/2-\varepsilon)=4/(1-2\varepsilon)=4+8\varepsilon+O(\varepsilon^2)\)；
\(T>4\) 后可允许的 \(\varepsilon\) 为 \(0<\varepsilon\le1/2-2/T\)（或取 (2.9) 的中点值）。
**这些 \(\varepsilon\) 不进入最后 \(H_1\) 的界；最后仍然是精确的 \(D\)。**

### 2.6 关键边界：\(T=4\) 只有严格 \(M_k>4\) 时

若仅知道 \(T=4\)，不存在一个固定的 \(\theta<1/2\) 仅由数值 \(4\) 保证 (2.8)：
对任何固定 \(\theta<1/2\)，都有 \(\theta\cdot4/2<1\)，而 \(M_k\) 可能只比 4 大任意小。
但**假设是严格** \(M_k(F)>4\)。此时可以按真实 \(M_k(F)\) 选
\[
\theta:=\frac14+\frac1{M_k(F)}
\in\Bigl(\frac{2}{M_k(F)},\frac12\Bigr)
\]
（因为 \(1/M_k(F)<1/4\) 且
\(1/4+1/M_k(F)-2/M_k(F)=1/4-1/M_k(F)>0\)）。所以仍然得到 \(r_k\ge2\)。
要给出**数值** \(\theta\)，只要有某个比 4 大的有理下界 \(R\)（例如将来某个精确有理证书给出的
\(R=k\,c^TBc/c^TAc>4\)），就用 \(T=R\) 代入 (2.6)。Round17 当前证书只给出
\(M_6>15/7<4\) 与 \(M_5>2<4\)，不能作为这个 \(R>4\) 的例子。
若只知道“\(M_k(F)>4\)”这个严格事实而不知道任何具体余量，则 \(\theta\) 是存在性选择；
不过最终结论 \(H_1\le D\) 不需要知道 \(\theta\) 的数值。

### 2.7 完整计算模板（输入 \(k,T,D\)）

前提：\(k\ge2\)，\(D\ge0\) 是某个给定可容许 \(k\)-元组的直径，且已知严格 \(M_k(F)>T\)。

1. 若 \(T<4\)：本定理链不能认证（\(M_k>T\) 本身不保证 \(M_k>4\)）；输出“不充分”。
2. 若 \(T>4\)：
   - 取 \(\theta=\frac14+\frac1T\)（满足 \(2/T<\theta<1/2\)）；
   - 则 \(\theta T/2=1+(T-4)/8>1\)；
   - 因为 \(M_k>T\)，\(\theta M_k/2>\theta T/2>1\)，故
     \(r_k=\lceil\theta M_k/2\rceil\ge2\)；
   - 由 Maynard Prop. 4.2 得：无穷多 \(n\) 使至少两个 \(n+h_i\) 为素数；
   - 由 §2.1 得 `H1_upper_bound = D`。
3. 若 \(T=4\)（且严格 \(M_k(F)>4\)）：
   - 取 \(\theta\in(2/M_k(F),1/2)\)（存在，但无统一数值）；
   - 得 \(r_k\ge2\)；
   - 同样输出 `H1_upper_bound = D`。
4. 若 \(T=4\) 但只知道弱 \(M_k(F)\ge4\)：拒绝（边界的 \(r_k=1\) 不够）。
5. \(k\) 只在“是否存在 \(M_k>4\) 的可行 \(T\)”及给定元组中出现；最终换算
   \(T\ge4\Rightarrow H_1\le D\) 不含 \(k\) 的显式函数（\(D\) 已随元组给定）。
6. 可选：把 \(T\) 换成更大的严格下界（例如精确证书算出的 \(R\)）会使 \(r_k\) 下界更大，
   但不会改变 \(H_1\le D\)；若 \(D\) 换成不小于原直径的数，结论仍成立（更差）。

---

## 3. Python 计算器

文件：`tmp/round18/prover/h1_from_Mk.py`。它只用 Python 标准库 `fractions.Fraction` 做精确有理数运算，
没有浮点取整误差；输入即 \(k,T,D\)，输出是否认证以及 \(H_1\) 上界。

### 3.1 用法

```text
python tmp/round18/prover/h1_from_Mk.py --k 105 --T 4 --D 600
python tmp/round18/prover/h1_from_Mk.py --k 105 --T 5 --D 600
python tmp/round18/prover/h1_from_Mk.py --k 105 --T 4.001 --D 600
python tmp/round18/prover/h1_from_Mk.py --k 105 --T 3999/1000 --D 600
python tmp/round18/prover/h1_from_Mk.py --k 105 --T 4 --D 600 --json
```

`--T` 接受整数、分数（如 `3999/1000`）或小数（如 `4.001`）。
脚本按 `strict M_k(F) > T` 解释输入。退出码：`0` 表示已认证；`2` 表示不充分/无效。
**不要在没有严格余量时用 \(T=4\) 的数值来暗示一个固定的 \(\theta\)**；脚本对 \(T=4\) 会明确返回
“theta 存在但不从 \(T=4\) 单独给出数值”。

### 3.2 文献示例：\(k=105,\ M_{105}>4,\ D=600\)

Maynard (M, p.6) 的 Prop. 4.3(2) 给
\[
M_{105}>4.
\]
同一页取 \(k=105\)，用 Bombieri–Vinogradov 的 \(\theta=1/2-\varepsilon\)（\(\varepsilon\) 足够小）和
一个直径 \(600\) 的可容许 \(105\)-元组（M, p.6 脚注 2 给出的 Engelsma 元组；这里只引用其直径
\(D=600\)，不重算表），得到 Theorem 1.3 的
\[
H_1\le 600.
\]
用本模板复核：

```text
$ python tmp/round18/prover/h1_from_Mk.py --k 105 --T 4 --D 600
CERTIFIED (under the stated strict hypothesis M_k(F) > T)
k = 105
T = 4   (strict lower bound: M_k(F) > T)
D = 600   (diameter of the given admissible k-tuple)
theta: no fixed numerical value from T=4 alone;
       existential: choose any rational theta with 2/M_k(F) < theta < 1/2; this interval is nonempty because M_k(F) > 4
r_k >= 2  (>= 2)
Maynard Prop. 4.2 => infinitely many n with at least 2 primes among n+h_i
H_1 = liminf (p_{n+1}-p_n) <= 600
```

也就是说：因为 \(M_{105}>4\) 是严格的，存在（依赖于实际 \(M_{105}\) 的）\(\theta<1/2\) 使
\(\theta M_{105}/2>1\)；Prop. 4.2 给 \(r_k\ge2\)；由 \(D=600\) 得 \(H_1\le600\)。
若要看到**显式数值** \(\theta\)，需要某个有理的严格下界 \(R>4\)（例如将来把某个
精确有理证书比值 \(R\) 作为输入 \(T=R\)），然后 \(\theta=1/4+1/R\)；Round17 的
两份证书都低于 4，不能用作数值示例。
下面这条只是验证模板的合成算例，不是 Maynard 原文给出的更强的数值结论：

```text
$ python tmp/round18/prover/h1_from_Mk.py --k 105 --T 5 --D 600
theta used = 9/20  (< 1/2)
theta*T/2 = 9/8 > 1, and M_k > T strictly
r_k >= 2
H_1 <= 600
```

以及不充分的反例：

```text
$ python tmp/round18/prover/h1_from_Mk.py --k 105 --T 3.9 --D 600
INSUFFICIENT (no H_1 bound certified)
... reason: M_k(F) > T with T < 4 does not imply M_k > 4 ...
exit code 2
```

### 3.3 计算器对应的公式（可手工复核）

对于 \(T>4\)，`h1_from_Mk.py` 内部取
\[
\theta=\frac14+\frac1T,\qquad
x=\frac{\theta T}{2}=\frac T8+\frac12,\qquad
r_k^{\rm lower}=\lfloor x\rfloor+1.
\]
当 \(T>4\) 时 \(x>1\)，所以 \(r_k^{\rm lower}\ge2\)；当 \(T=4\) 时脚本不取这个公式，
而是走“严格 \(M_k>4\) 的存在性 \(\theta\)”分支。这避免了把 \(\theta=1/2\) 偷偷当作 BV 的输入。

---

## 4. 常见错误与 caveat

1. **不要把 \(M_k(F)>4\) 解读为 \(DHL[k,3]\)。**  
   \(r_k\ge2\) 对应 \(DHL[k,2]\)（Maynard/P8b 的 \(m=1\)）。要三个素数（\(DHL[k,3]\)）需
   \(M_k>8\)（在 \(\theta\to1/2\) 下），这是另一件事。题中的 \(m=2\) 若是指“至少两个素数”，
   应改成 \(m=1\)，阈值仍是 4。

2. **不需要额外的 DHL 假设。**  
   Maynard Prop. 4.2 已经是“对任意可容许 \(k\)-元组、无穷多个 \(n\) 至少 \(r_k\) 个素数”的结论；
   取 \(r_k\ge2\) 就是 \(DHL[k,2]\)。P8b Thm. 3.8 只是同一结论的另一种表述（用 \(EH[\vartheta]\) 与
   \(M_k>2m/\vartheta\) 表达）。两者不是叠加使用的额外条件。

3. **\(\theta=1/2\) 本身不是已知 level。**  
   无条件只有 BV 的 \(\theta<1/2\)。但因为 \(M_k>4\) 是严格不等式，可以取足够接近 \(1/2\) 的
   \(\theta\)；若只有 \(M_k=4\)，则所有 \(\theta<1/2\) 都只给 \(r_k=1\)。因此“严格 \(>\)”不可省。

4. **\(T=4\) 时 \(\theta\) 不存在统一的数值选择。**  
   对任何固定 \(\theta<1/2\)，都有 \(\theta\cdot4/2<1\)。只有知道实际 \(M_k(F)>4\)（或更强的有理下界
   \(R>4\)）后才能选 \(\theta\in(2/M_k,1/2)\)。这不影响最终 \(H_1\le D\)，但若声称“给定 \(T=4\) 时
   我选 \(\theta=0.499\)”而不看实际余量，就是错误的。

5. **取整要严格。**  
   \(r_k=\lceil\theta M_k/2\rceil\)。由严格 \(M_k>T\) 得
   \(r_k\ge\lfloor\theta T/2\rfloor+1\)（不是 \(\lceil\theta T/2\rceil\) 当边界时）。
   若 \(\theta T/2=1\)，严格性让 \(r_k\ge2\)；若只有弱 \(M_k\ge T\)，此时 \(r_k=1\)。
   在使用 \(T>4\) 的显式 \(\theta=1/4+1/T\) 时，\(\theta T/2>1\)，没有边界歧义。

6. **没有额外 \(\varepsilon\) 的损失。**  
   取 \(\theta=1/2-\varepsilon\) 后，
   \(r_k\ge2\) 的充分条件是 \(M_k>2/\theta=4/(1-2\varepsilon)\)。
   若给定 \(T>4\)，允许的 \(\varepsilon\) 满足
   \(0<\varepsilon\le1/2-2/T\)；例如取 (2.9) 的 \(\varepsilon=(T-4)/(4T)\) 可行。
   但 \(\varepsilon\) 只是证明中的选择，最后上界仍是精确的 \(D\)，不是 \(D+\varepsilon\) 或
   \(D+O(\varepsilon)\)。Maynard Prop. 4.2 证明中的小参数 \(\delta\) 也只用于使
   \(o(1)\) 项足够小；定理陈述给出的 \(r_k\) 和 \(H_1\le D\) 都是精确的、没有 \(\delta\) 加项。

7. **\(D\) 必须是给定可容许元组的直径，不是目前文献最优的 \(H(k)\)。**  
   本模板不重算元组表，也不声称 \(D\) 最小。若只给 \(k\) 而没有指定可容许元组，不能从本模板得到
   数值 \(D\)；需要额外的元组构造/引用。反过来，若给定多个元组，取最小的可用直径即可给出更好
   的 \(H_1\) 上界。

8. **\(k\) 不进入最后的函数关系。**  
   公式是 \(D\mapsto H_1\le D\)；\(k\) 只通过“是否存在该 \(k\) 的 \(M_k>4\)”起作用。
   只要 \(T\ge4\) 严格可行，任意 \(k\ge2\) 都走同一换算。\(T>8\) 还可再给出更多素数，
   但这并不降低同一个 \(D\) 所给的 \(H_1\) 上界。

9. **不要把这与本文件之前的 \(M_k\) 归一化混淆。**  
   这里 \(M_k=\sup\sum_{m=1}^kJ_k^{(m)}/I_k\)（Maynard 的全局量），固定 \(F\) 的题设
   \(M_k(F)=kJ_k(F)/I_k\) 只给下界 \(M_k\ge M_k(F)\)。因此“\(M_k(F)>4\)”已经足够推出
   “全局 \(M_k>4\)”。若用的是证书中的单坐标比值 \(\lambda\)，要换算为
   \(M_k(F)=k\lambda\)，即目标阈值 \(T=4\) 对应 \(\lambda>4/k\)；Round17 的两份
   certificate 只有 \(M_6>15/7\)、\(M_5>2\)，未达到 \(T=4\)，只能作为证书格式
   的例子，不是达到阈值的例子。

---

## 5. 引用位置（一手）

### Maynard, arXiv:1311.4600v3

- p.2：level of distribution 的定义 (1.3)；Bombieri–Vinogradov 给每个 \(\theta<1/2\)。
- p.5：Prop. 4.1（\(I_k,J_k^{(m)}\) 的定义）；Prop. 4.2（\(M_k\) 与
  \(r_k=\lceil\theta M_k/2\rceil\)，以及至少 \(r_k\) 个素数的结论）。
- p.6：Prop. 4.3（\(M_5>2,\ M_{105}>4,\ M_k>\log k-2\log\log k-2\) 充分大 \(k\)）；
  Theorem 1.3 的推导：\(k=105,\ M_{105}>4\)，取
  \(\theta=1/2-\varepsilon\) 小使 \(\theta M_{105}/2>1\)，再用一个直径 600 的可容许
  \(105\)-元组，得到 \(H_1\le600\)。
- p.7：式 (4.5) 的 \(\theta M_k/2\) 下界与 \(k\ge Cm^2e^{4m}\)（较大 \(m\) 时存在性）。

### D. H. J. Polymath, arXiv:1407.4897v4

- p.1（摘要）：\(H_m=\liminf(p_{n+m}-p_n)\) 的记号；p.2：已知 \(EH[\vartheta]\) 只由 BV 给到 \(\vartheta<1/2\)。
- p.6：Theorem 2.3（BV 给所有固定 \(0<\vartheta<1/2\) 的 \(EH[\vartheta]\)）。
- p.13：式 (31)–(33)（\(I,J_i,M_k\)）；Theorem 3.8（若 \(M_k>2m/\vartheta\) 且
  \(EH[\vartheta]\)，则 \(DHL[k,m+1]\)）。
- p.14：Theorem 3.9 的显式 \(M_k\) 下界（本任务不需要重算；例如 \(M_{41588}>8\) 对应
  更强的三素数阈值，而不是 \(H_1\) 所需的 \(m=1\)）。

### 本地原文快照

- `tmp/round17/prover/sources/maynard-1311.4600v3.pdf`
  / `.html` / `.txt`
- `tmp/round17/prover/sources/polymath8b-1407.4897v4.pdf`
  / `.html` / `.txt`
- 本文件没有新增网络引用，也没有重算任何文献表；上述页码已核对原文。
