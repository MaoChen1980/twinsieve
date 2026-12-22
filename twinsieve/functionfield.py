"""产线 K：函数域 F_q[T] 上的孪生类比实验台（跨域检验 + 定量 Euler 常数）。

为什么做这条产线（用户要求：范围尽量宽、方法尽量多、组合出新进展）
------------------------------------------------------------------
整数侧（组 0/A–J）已建立的规律：
  - E1 / 组 I：二元组 {0, h} 的可容许性障碍只可能出现在"剩余类数 ≤ 族元数"的地方；
  - E17：密度抵消律（K_n 不进入密度权重）；
  - J2 / J5：Ω 奇偶泄漏与 Poisson 模型失真（负结果）；
  - J4：分布水平 θ 与筛法上界常数的 2/θ 关系。
这些规律是否只在整数成立？函数域是天然的第二个实验室：素数 = 首一不可约多项式，
孪生 = (f, f+h) 同时不可约，而且函数域的孪生猜想**已被证明**（见 §4.6 文献地图），
且在小 q、小次数下可完全枚举。

本模块只做两件事，都不涉及任何新的解析结论：
  (1) 结构检验：把整数侧"障碍位置"判据搬到函数域，用**枚举**验证它；
      并给出统一陈述：族 H 不可容许 ⟺ 存在素元 P 使 |F_q[T]/(P)| ≤ |H| 且 H 覆盖全部剩余类。
      ℤ 侧对应 "p ≤ k"；F_q[T] 侧对应 "q^deg(P) ≤ k"。
  (2) 定量对照：给出函数域孪生计数的 Euler 乘积模型常数 c_q(h)，与整数侧 HL 常数 2C_2
      做跨域对照，并报告实测/模型比值（模型不是定理，实测与模型之差单独列出）。

口径纪律（与 docs/REPORT.md §2.6 / §2.10 一致）
-----------------------------------------------
  - 本模块所有输出都是**精确整数计算**或**明确定义的 Euler 乘积模型**；
    模型值一律标注为「模型」，不写成定理，不与实测混同。
  - 期望值来源独立于本模块实现：不可约多项式计数用闭式
    |Irr_q(d)| = (1/d) * sum_{e|d} mu(e) q^{d/e}（数论标准公式），
    可容许性期望值用手工推导（见 tests/test_functionfield.py 注释）。
  - 不声称证明或证伪孪生素数猜想（整数侧猜想公开未解）。

文献依据（docs/REPORT.md §4.6）
------------------------------
  - C. Burrin & M. Issac, "Infinitely many twin prime polynomials of odd degree",
    Amer. Math. Monthly 128 (2021) 1051–1058, doi:10.1080/00029890.2021.1981738
    （arXiv:2101.08038）：对每个 q ≥ 3 存在无穷多对相差固定常数的首一不可约多项式。
  - W. Sawin & M. Shusterman, "On the Chowla and twin primes conjectures over F_q[T]",
    Annals of Math. 196 (2022) 1001–1035（arXiv:1808.04001）：函数域孪生猜想的定量形式；
    关键工具是 Möbius 函数在算术级数中的分布水平接近 1（几何方法）。
  - D. Koukoulopoulos, "On quantitative analogues of the Goldbach and twin prime
    conjectures over F_q[t]", J. Number Theory 129 (2009)（arXiv:0912.1702）。

last-change: 2026-12-22（新建）
"""

from __future__ import annotations

import math
from typing import Dict, Iterator, List, Sequence, Tuple

Poly = Tuple[int, ...]

__all__ = [
    "pdeg",
    "pmul",
    "pgcd",
    "pis_irreducible",
    "pis_irreducible_no_root",
    "count_irreducibles_closed_form",
    "irreducibles_of_degree",
    "factor_poly",
    "poly_omega",
    "poly_mobius",
    "twin_count",
    "admissible",
    "admissible_obstructions",
    "euler_twin_constant",
    "zrough_parity_split",
]


# ---------------------------------------------------------------- 多项式基础

def _norm(a: Sequence[int], q: int) -> Poly:
    """取模 q 并去掉高位零。零多项式表示为空元组。"""
    out = [int(c) % q for c in a]
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def pdeg(a: Sequence[int]) -> int:
    """多项式次数；零多项式返回 -1。"""
    a = _norm(a, 1 << 62)
    return len(a) - 1


def pmul(a: Sequence[int], b: Sequence[int], q: int) -> Poly:
    """F_q 上多项式乘法。"""
    a, b = _norm(a, q), _norm(b, q)
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                out[i + j] = (out[i + j] + ai * bj) % q
    return _norm(out, q)


def _pdivmod(a: Sequence[int], b: Sequence[int], q: int) -> Tuple[Poly, Poly]:
    """F_q 上多项式带余除法（b ≠ 0）。"""
    a, b = _norm(a, q), _norm(b, q)
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    if not a or pdeg(a) < pdeg(b):
        return a, a
    rem = list(a)
    db = pdeg(b)
    inv = pow(b[-1], q - 2, q)
    quot = [0] * (pdeg(rem) - db + 1)
    for i in range(pdeg(rem), db - 1, -1):
        c = rem[i]
        if c:
            f = (c * inv) % q
            quot[i - db] = f
            for j in range(db + 1):
                rem[i - db + j] = (rem[i - db + j] - f * b[j]) % q
    return _norm(quot, q), _norm(rem[:db], q)


def pgcd(a: Sequence[int], b: Sequence[int], q: int) -> Poly:
    """F_q 上多项式 gcd（首一）。"""
    a, b = _norm(a, q), _norm(b, q)
    while b:
        _, r = _pdivmod(a, b, q)
        a, b = b, r
    if not a:
        return ()
    inv = pow(a[-1], q - 2, q)
    return _norm([(c * inv) % q for c in a], q)


def ppowmod(base: Sequence[int], e: int, mod: Sequence[int], q: int) -> Poly:
    """F_q 上多项式快速幂取模。"""
    result = (1,)
    base = _norm(base, q)
    while e:
        if e & 1:
            result = _pdivmod(pmul(result, base, q), mod, q)[1]
        base = _pdivmod(pmul(base, base, q), mod, q)[1]
        e >>= 1
    return result


def _x_pow(qn: int, q: int) -> Poly:
    """x^(q^n) 作为模多项式用：直接返回 x^q^n 的稀疏形式。"""
    # q^n 可能巨大；只在 n 很小时直接展开，否则不调用（Rabin 内部用 ppowmod 递推）
    if qn > 4096:
        raise ValueError("exponent too large for direct expansion")
    out = [0] * (qn + 1)
    out[qn] = 1
    return tuple(out)


def pis_irreducible(f: Sequence[int], q: int) -> bool:
    """Rabin 判据：首一 f（deg ≥ 1）在 F_q 上不可约 ⟺
    x^{q^n} ≡ x (mod f) 且对每个素因子 p | n 有 gcd(f, x^{q^{n/p}} - x) = 1。

    期望值来源：本判据是有限域多项式可约性的标准算法（不是本项目自创），
    独立交叉检验见 pis_irreducible_no_root（仅对 deg ≤ 3 有效的另一条判据）。
    """
    f = _norm(f, q)
    n = pdeg(f)
    if n <= 0:
        return False
    if f[-1] != 1:
        f = _norm([(c * pow(f[-1], q - 2, q)) % q for c in f], q)
    if n == 1:
        # 一次首一多项式（x - a）在 F_q 上总是不可约
        return True
    # x^{q^n} ≡ x (mod f)
    xp = _pmod_xpow(f, n, q)
    if xp != (0, 1):
        return False
    for p in _prime_divisors(n):
        xq = _pmod_xpow(f, n // p, q)
        g = pgcd(f, _psub_x(xq, q), q)
        if pdeg(g) > 0:
            return False
    return True


def _prime_divisors(n: int) -> List[int]:
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def _pmod_xpow(f: Poly, n: int, q: int) -> Poly:
    """计算 x^{q^n} mod f（f 不可约时等于 x；若 f 不可约且 deg f = n，x^{q^n} ≡ x）。"""
    cur = (0, 1)  # x
    for _ in range(n):
        cur = ppowmod(cur, q, f, q)
    return cur


def _psub_x(a: Poly, q: int) -> Poly:
    """a - x。"""
    out = list(a)
    while len(out) < 2:
        out.append(0)
    out[1] = (out[1] - 1) % q
    return _norm(out, q)


def pis_irreducible_no_root(f: Sequence[int], q: int) -> bool:
    """独立交叉判据（仅 deg ≤ 3 有效）：deg ∈ {2,3} 的多项式在 F_q 上可约 ⟺ 有 F_q 中的根
    （deg 3 可约必有线性因子，因 3 = 1+2；deg 2 同理）。
    deg 1 例外：一次多项式总有根，但**总是不可约**，故单独返回 True。
    """
    f = _norm(f, q)
    d = pdeg(f)
    if d <= 0:
        return False
    if d == 1:
        return True
    if d > 3:
        raise ValueError("no-root criterion valid only for degree <= 3")
    for a in range(q):
        val = 0
        for c in reversed(f):
            val = (val * a + c) % q
        if val == 0:
            return False
    return True


# ------------------------------------------------------------ 计数与枚举

def count_irreducibles_closed_form(q: int, d: int) -> int:
    """首一不可约多项式（次数恰为 d）的个数闭式：
    |Irr_q(d)| = (1/d) * sum_{e|d} mu(e) q^{d/e}。
    这是标准公式，作为本模块枚举结果的**独立期望值来源**。
    """
    if d <= 0:
        return 0
    total = 0
    for e in range(1, d + 1):
        if d % e == 0:
            mu_e = _mobius_int(e)
            if mu_e:
                total += mu_e * (q ** (d // e))
    return total // d


def _mobius_int(n: int) -> int:
    m, p, s = 1, 2, 0
    nn = n
    while p * p <= nn:
        if nn % p == 0:
            nn //= p
            if nn % p == 0:
                return 0
            m *= -1
        p += 1
    if nn > 1:
        m *= -1
    return m


def monic_polys(q: int, d: int) -> Iterator[Poly]:
    """枚举所有次数恰为 d 的首一多项式（共 q^d 个：d 个自由系数 + 最高次系数为 1）。

    系数表示约定：tuple 的**低次在前**（index = 次数），与本模块其余函数一致。
    """
    if d == 0:
        yield (1,)
        return
    for coeffs in range(q ** d):
        cs = []
        x = coeffs
        for _ in range(d):
            cs.append(x % q)
            x //= q
        yield tuple(cs) + (1,)


def irreducibles_of_degree(q: int, d: int) -> List[Poly]:
    """次数恰为 d 的全部首一不可约多项式（Rabin 判据）。"""
    return [f for f in monic_polys(q, d) if pis_irreducible(f, q)]


def factor_poly(f: Sequence[int], q: int) -> Dict[Poly, int]:
    """分解为首一不可约因子及其重数（试除法，次数较小可用）。"""
    f = _norm(f, q)
    if not f:
        return {}
    factors: Dict[Poly, int] = {}
    rem = f
    d = pdeg(rem)
    while d >= 1:
        found = False
        for dd in range(1, d // 2 + 1):
            for P in irreducibles_of_degree(q, dd):
                if pdeg(rem) < pdeg(P):
                    break
                quo, r = _pdivmod(rem, P, q)
                if not r:
                    factors[P] = factors.get(P, 0) + 1
                    rem = quo
                    d = pdeg(rem)
                    found = True
                    break
            if found:
                break
        if not found:
            P = _norm(rem, q)
            if P[-1] != 1:
                P = _norm([(c * pow(P[-1], q - 2, q)) % q for c in P], q)
            factors[P] = factors.get(P, 0) + 1
            rem = ()
            break
    return factors


def poly_omega(f: Sequence[int], q: int) -> int:
    """Ω(f) = 不可约因子个数（计重数）。Ω(1) = 0。"""
    return sum(factor_poly(f, q).values())


def poly_mobius(f: Sequence[int], q: int) -> int:
    """F_q[T] 上的 Möbius 函数：μ(f) = 0 若含平方因子，否则 (-1)^Ω(f)。"""
    f = _norm(f, q)
    if not f:
        return 0
    if pdeg(f) == 0:
        return 1
    fac = factor_poly(f, q)
    for e in fac.values():
        if e > 1:
            return 0
    return -1 if (sum(fac.values()) % 2) else 1


# ------------------------------------------------------------ 孪生与可容许性

def twin_count(q: int, h: Sequence[int], d: int) -> int:
    """次数恰为 d 的首一不可约 f，使 f+h 也不可约的个数（函数域孪生对）。"""
    h = _norm(h, q)
    cnt = 0
    for f in irreducibles_of_degree(q, d):
        g = _padd(f, h, q)
        if pdeg(g) == d and pis_irreducible(g, q):
            cnt += 1
    return cnt


def _padd(a: Sequence[int], b: Sequence[int], q: int) -> Poly:
    out = [0] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] = (out[i] + c) % q
    for i, c in enumerate(b):
        out[i] = (out[i] + c) % q
    return _norm(out, q)


def admissible(q: int, offsets: Sequence[Sequence[int]]) -> bool:
    """H 在 F_q[T] 上可容许 ⟺ 不存在素元 P 使 H 覆盖 F_q[T]/(P) 的全部剩余类。

    实现上只需检查 |F_q[T]/(P)| = q^deg(P) ≤ |H| 的 P（剩余类数多于族元数时不可能全覆盖）。
    """
    return not admissible_obstructions(q, offsets)


def admissible_obstructions(q: int, offsets: Sequence[Sequence[int]]) -> List[Tuple[Poly, List[int]]]:
    """返回全部障碍素元 P 及被覆盖的剩余类（按剩余类数升序、族大小升序）。

    独立期望值（手工推导，见 tests/test_functionfield.py）：
      - |H| = k 时只有 q^deg(P) ≤ k 的 P 可能成为障碍；
      - ℤ 侧的对应判据是 p ≤ k（整数侧 E1）。
    """
    k = len(offsets)
    if k == 0:
        return []
    max_deg = 1
    while q ** max_deg <= k:
        max_deg += 1
    max_deg = max(max_deg - 1, 1)
    out: List[Tuple[Poly, List[int]]] = []
    for deg in range(1, max_deg + 1):
        for P in irreducibles_of_degree(q, deg):
            np = q ** deg
            residues = sorted({_poly_mod_value(off, P, q) for off in offsets})
            if len(residues) == np:
                out.append((P, residues))
    return out


def _poly_mod_value(a: Sequence[int], P: Poly, q: int) -> int:
    """a 在 F_q[T]/(P) 中的剩余类，用整数 0..q^deg(P)-1 编码（Horner + CRT 简化：按元素在 F_q 上的取值向量编码）。

    对 deg(P) = 1，P = x - c，剩余类由 c 决定；此处用「代入 P 的根 c」的近似：
    仅在 deg(P) = 1 时精确；deg(P) > 1 时改用标准基展开编码。
    """
    d = pdeg(P)
    if d == 1:
        c = (-P[0]) % q
        val = 0
        for coeff in reversed(_norm(a, q)):
            val = (val * c + coeff) % q
        return val
    # deg > 1：用除法余式的系数向量编码（唯一表示）
    _, r = _pdivmod(a, P, q)
    code = 0
    for coeff in reversed(r):
        code = code * q + coeff
    return code


def local_factor_two_point(residue_size: int, shift_divisible: bool) -> float:
    """两点计数（f 与 f+h 同时"素"）在单个素元上的局部因子。

    这是 ℤ 与 F_q[T] **共用**的局部因子代数（跨域对应的结构性载体）：

      - shift_divisible（P | h）：P | f ⟺ P | (f+h)，故"两者都不被 P 整除"的概率是
        1 - 1/|P|，相对独立模型 (1 - 1/|P|)^2 的比值是 (1 - 1/|P|)^{-1}；
      - 否则：事件 {P | f} 与 {P | f+h} 不相交，概率是 1 - 2/|P|，
        比值是 (1 - 2/|P|)(1 - 1/|P|)^{-2}。

    参数 residue_size = |O/P|（ℤ 中为 p，F_q[T] 中为 q^deg(P)）。

    口径：这是**局部因子模型**，不是定理；乘积的整体常数另由各自的全局密度给出。
    """
    if residue_size < 2:
        raise ValueError("residue size must be >= 2")
    if shift_divisible:
        return 1.0 / (1.0 - 1.0 / residue_size)
    if residue_size == 2:
        # 1 - 2/|P| = 0：此时两点族不可容许（两偏移覆盖全部剩余类）
        return 0.0
    return (1.0 - 2.0 / residue_size) / (1.0 - 1.0 / residue_size) ** 2


def twin_constant_zeta(primes: Sequence[int]) -> float:
    """ℤ 侧孪生计数常数 2C_2 的 Euler 乘积（**模型**，非定理）：

        2C_2 = 2 * prod_{p > 2} (1 - 2/p)(1 - 1/p)^{-2}。

    与 local_factor_two_point 同一套局部因子：p = 2 是"偏移整除"的特殊素数
    （2 | h = 2），因子 (1 - 1/2)^{-1} = 2；p > 2 走"偏移不整除"分支。

    独立期望值来源：OEIS A005597（C_2 = 0.6601618158468695...），2C_2 = 2 x A005597 = 1.320323631693739...
    有限乘积的尾部误差 ~ 1/(X log X)（X 为截断处的素数下界）。
    """
    log_c = 0.0
    for p in primes:
        if p == 2:
            log_c += math.log(local_factor_two_point(2, True))
        else:
            f = local_factor_two_point(p, False)
            if f == 0.0:
                continue
            log_c += math.log(f)
    return math.exp(log_c)


def primes_upto(n: int) -> List[int]:
    """埃氏筛取 ≤ n 的素数（升序）。"""
    if n < 2:
        return []
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


def euler_twin_constant(q: int, h: Sequence[int], deg_cut: int = 60) -> float:
    """函数域孪生计数模型常数 c_q(h) 的 Euler 乘积（**模型**，非定理）：

        c_q(h) = prod_{P | h} (1 - 1/|P|)^{-1}
               * prod_{P ∤ h} (1 - 2/|P|) (1 - 1/|P|)^{-2},
        |P| = q^deg(P)。

    局部因子与 ℤ 侧完全同构（见 local_factor_two_point）；差异只在全局密度
    （不可约性密度 1/D vs 1/(D log D)）与"偏移是否为素元的倍数"。

    q = 2 时，若 h 被所有 |P| = 2 的素元（x 与 x+1）整除，则族可容许，乘积有定义；
    否则该乘积为 0（对应"两点族不可容许 ⇒ 计数恒为 0"）。

    截断误差：deg > deg_cut 的素元贡献为 O(q^{-deg_cut})。
    """
    h = _norm(h, q)
    h_divs = set()
    if pdeg(h) > 0:
        h_divs = set(factor_poly(h, q).keys())
    log_c = 0.0
    for P in h_divs:
        n = q ** pdeg(P)
        log_c += math.log(local_factor_two_point(n, True))
    for deg in range(1, deg_cut + 1):
        nd = count_irreducibles_closed_form(q, deg)
        excl = sum(1 for P in h_divs if pdeg(P) == deg)
        nd -= excl
        if nd <= 0:
            continue
        n = q ** deg
        f = local_factor_two_point(n, False)
        if f == 0.0:
            return 0.0
        log_c += nd * math.log(f)
    return math.exp(log_c)


def zrough_parity_split(q: int, d0: int, d: int) -> Dict[str, object]:
    """J 线 Ω 奇偶泄漏的函数域对应量。

    记 S = { 首一次数恰为 d 的多项式 } 中不含任何次数 ≤ d0 的素元因子者（对应整数侧 z-rough
    幸存集），按 Ω 的奇偶拆分，给出 even / odd 计数与 leak_even = even / |S|。

    与整数侧 J2 的差别：函数域里"筛掉的"是低次不可约因子（数量级 q^deg），
    对应整数侧"筛掉的小素数"；奇偶屏障的算术形态因此可直接对照。
    """
    small = []
    for deg in range(1, d0 + 1):
        small.extend(irreducibles_of_degree(q, deg))

    def _is_survivor(f: Poly) -> bool:
        """幸存者 = 不含任何次数 <= d0 的素元因子（余式非空即为不被整除）。"""
        for P in small:
            if pdeg(f) < pdeg(P):
                continue
            if not _pdivmod(f, P, q)[1]:   # 余式为空 => 被 P 整除 => 非幸存者
                return False
        return True

    even = odd = total = 0
    omega_sum = 0
    for f in monic_polys(q, d):
        if not _is_survivor(f):
            continue
        total += 1
        om = poly_omega(f, q)
        omega_sum += om
        if om % 2 == 0:
            even += 1
        else:
            odd += 1
    lam = (omega_sum / total) if total else None
    return {
        "q": q,
        "d0": d0,
        "d": d,
        "survivors": total,
        "even_omega": even,
        "odd_omega": odd,
        "leak_even": (even / total) if total else None,
        "mean_omega": lam,
    }
