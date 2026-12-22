# -*- coding: utf-8 -*-
"""产线 K（函数域 F_q[T] 跨域检验台）的永久测试资产。

纪律（沿用本项目既有口径）：
  * 每条期望值都来自**独立来源**（闭式公式 / 手工推导 / 外部常量表），
    绝不从本项目自己的输出反推；
  * 每个测试在注释里写明：检查的是哪条命题、当时的语境、期望值出处、
    pass 能证明什么 / 不能证明什么、失败如何分诊；
  * 覆盖边界：本文件只覆盖 q in {2,3,5,7}、d <= 6、h in {1, x, x+1, x^2, x(x+1)}、d0 in {1,2}；
    d >= 7、h = 非常数的一般情形、多点族均**未覆盖**（列为 gap，见 REPORT §9.2）。

期望值来源一览：
  * |Irr_q(d)| = (1/d) Σ_{e|d} μ(e) q^{d/e}   —— 标准闭式公式（独立于枚举实现）
  * 2C_2 = 1.320323631693739...            —— 2 × OEIS A005597（C_2 = 0.6601618158468695...）
  * (1-2/p)/(1-1/p)^2 = 1 - 1/(p-1)^2      —— 代数恒等式（本地可验证）
  * q=3, h=x 时 c_3(x)/c_3(1) = 2         —— 由局部因子手工推导（见下）
  * F_3 上二次不可约多项式 = {x^2+1, x^2+x+2, x^2+2x+2} —— 手工枚举
"""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from twinsieve import functionfield as ff  # noqa: E402

TARGET_2C2 = 1.320323631693739  # 2 x OEIS A005597


# ---------------------------------------------------------------- 不可约性

def test_irreducible_count_equals_closed_form():
    """闭式 |Irr_q(d)| 与枚举一致（q=2,3,5；d=1..4）。

    期望值来源：闭式公式 (1/d)Σ_{e|d} μ(e) q^{d/e}（独立于 Rabin 判据实现）。
    通过 ⇒ 枚举没有漏项/多项；不证明 Rabin 判据对任意 q/d 正确。
    """
    for q in (2, 3, 5):
        for d in range(1, 5):
            assert ff.count_irreducibles_closed_form(q, d) == len(ff.irreducibles_of_degree(q, d))


def test_two_irreducibility_criteria_agree():
    """Rabin 判据与"无根判据"在 deg <= 3 上给出相同集合。

    期望值来源：两条独立实现互相交叉（无外部表）。
    通过 ⇒ 两条判据在这批输入上一致；deg >= 4 未覆盖。
    """
    for q in (2, 3, 5):
        for d in range(1, 4):
            a = {f for f in ff.monic_polys(q, d) if ff.pis_irreducible(f, q)}
            b = {f for f in ff.monic_polys(q, d) if ff.pis_irreducible_no_root(f, q)}
            assert a == b


# ---------------------------------------------------------------- 局部因子（跨域共用）

@pytest.mark.parametrize("residue_size,shift_divisible,expected", [
    # (1-1/|P|)^-1
    (2, True, 2.0),
    (3, True, 1.5),
    (5, True, 1.25),
    # (1-2/|P|)(1-1/|P|)^-2
    (3, False, 0.75),
    (5, False, 0.9375),
])
def test_local_factor_two_point_analytic_values(residue_size, shift_divisible, expected):
    """局部因子的解析值逐项核对。

    期望值来源：局部因子定义式本身（手工代入，非本项目输出）。
    |P|=2 且偏移不被整除时因子为 0（两点族不可容许）。
    """
    got = ff.local_factor_two_point(residue_size, shift_divisible)
    assert got == pytest.approx(expected, abs=1e-12)


def test_local_factor_two_point_zero_for_inadmissible_residue_size_two():
    """|P| = 2 且偏移不被 2 整除 ⇒ 局部因子为 0（可容许性失败的算术形态）。"""
    assert ff.local_factor_two_point(2, False) == 0.0


# ---------------------------------------------------------------- ℤ 侧 2C_2

def test_twin_constant_zeta_truncation_error_law():
    """截断乘积 V(X) 与 2C_2 的差满足尾部律 V(X) - 2C_2 ≈ 1/(X log X)。

    期望值来源：OEIS A005597（C_2，2C_2 = 2 x A005597）（极限值）+ 素数密度 1/log X 的尾部积分模型。
    通过 ⇒ 截断误差的量级与符号正确；不证明 Euler 乘积的收敛性定理本身。
    """
    for X in (10**4, 10**5, 10**6):
        v = ff.twin_constant_zeta(ff.primes_upto(X))
        tail = 1.0 / (X * math.log(X))
        diff = v - TARGET_2C2
        assert diff > 0, "截断值应从上方趋近极限"
        assert 0.5 * tail < diff < 2.5 * tail, (X, diff, tail)


def test_twin_constant_zeta_extrapolation_beats_raw_truncation():
    """按 1/(X log X) 外推后误差显著小于未外推误差。

    期望值来源：同上（OEIS A005597）。
    通过 ⇒ 尾部律可用作数值加速手段；不保证更高阶外推同样有效。
    """
    X = 10**6
    v = ff.twin_constant_zeta(ff.primes_upto(X))
    raw = abs(v - TARGET_2C2)
    ext = abs((v - 1.0 / (X * math.log(X))) - TARGET_2C2)
    assert ext < raw / 3, (raw, ext)


# ---------------------------------------------------------------- 函数域常数

def test_euler_constant_ratio_is_two_for_q3_shift_x():
    """c_3(x) / c_3(1) = 2（手工推导）。

    推导：h=x 时，|x|=3 的素元走"偏移被整除"分支，因子 (1-1/3)^-1 = 1.5，
    而 h=1 时该素元走"偏移不被整除"分支，因子 (1-2/3)(1-1/3)^-2 = 0.75；
    其余素元（deg >= 2）两种情形完全相同 ⇒ 比值 = 1.5/0.75 = 2。
    """
    c1 = ff.euler_twin_constant(3, (1,))
    cx = ff.euler_twin_constant(3, (0, 1))
    assert cx / c1 == pytest.approx(2.0, abs=1e-9)


def test_euler_constant_depends_only_on_irreducible_factor_set():
    """K-c：c_q(h) 只通过 h 的**不可约因子集合**依赖 h。

    期望值来源：Euler 乘积的定义式（∏_{P|h} 与 ∏_{P∤h} 按不可约因子划分）。
    x 与 x^2 有相同的不可约因子集合 {x} ⇒ 常数相同。
    """
    cx = ff.euler_twin_constant(3, (0, 1))
    cx2 = ff.euler_twin_constant(3, (0, 0, 1))
    cx1 = ff.euler_twin_constant(3, (1, 1))
    assert cx == pytest.approx(cx2, abs=1e-12)
    assert cx == pytest.approx(cx1, abs=1e-12)


def test_euler_constant_q2_requires_admissible_shift():
    """q=2 时 h 未被 x 与 x+1 同时整除 ⇒ 乘积为 0（族不可容许，计数恒 0）。

    期望值来源：可容许性定义（两点族需覆盖不到任一素元的全部剩余类）。
    """
    assert ff.euler_twin_constant(2, (0, 1)) == 0.0
    assert ff.euler_twin_constant(2, (0, 1, 1)) > 0.0


# ---------------------------------------------------------------- 孪生计数（精确）

def test_twin_count_hand_derived_for_q3():
    """q=3, h=1 的 d=1,2 孪生计数由手工枚举确定。

    d=1：三个首一一次多项式 x, x+1, x+2 全部不可约，且 f+1 依次为 x+1, x+2, x，
         仍不可约 ⇒ 计数 3。
    d=2：F_3 上的二次不可约多项式恰为 {x^2+1, x^2+x+2, x^2+2x+2}；
         f+1 依次为 x^2+2（有根 x=1）、x^2+x（= x(x+1)）、x^2+2x（= x(x+2)），
         全部可约 ⇒ 计数 0。
    """
    assert ff.twin_count(3, (1,), 1) == 3
    assert ff.twin_count(3, (1,), 2) == 0


def test_twin_count_is_zero_for_inadmissible_family():
    """不可容许族（q=2, h=x）的孪生计数恒为 0。

    期望值来源：可容许性 ⇒ 计数恒 0 的标准推论。
    """
    for d in (1, 2, 3):
        assert ff.twin_count(2, (0, 1), d) == 0


# ---------------------------------------------------------------- 可容许性（K-a）

def test_admissible_obstructions_hand_derived_cases():
    """K-a 的手工推导锚点。

    q=2, H={0,1}：一次素元 x（剩余类 = 常数项）与 x+1（剩余类 = 系数和）
        各自都能覆盖 {0,1} ⇒ 2 个障碍。
    q=3, H={0,1,2}：三个一次素元 x, x+1, x+2 各自的剩余类都覆盖 {0,1,2}
        ⇒ 3 个障碍。
    q=3, |H|=2：剩余类数 3 > 2 ⇒ 任何素元都不可能全覆盖 ⇒ 一律可容许。
    """
    assert len(ff.admissible_obstructions(2, [(0,), (1,)])) == 2
    assert len(ff.admissible_obstructions(3, [(0,), (1,), (2,)])) == 3
    for H in ([(0,), (1,)], [(0,), (2,)], [(1,), (2,)]):
        assert ff.admissible(3, H)


def test_admissible_obstructions_match_independent_implementation():
    """模块实现与独立实现穷举对拍（132 例：q in {2,3,5}、|H| in {2,3}）。

    独立实现走另一条路径：枚举**全部**多项式 P（含可约）并用 factor_poly 判不可约，
    再检查覆盖度；模块实现只枚举不可约 P。
    通过 ⇒ 两条路径一致；覆盖的是 |H| <= 3 的小族，|H| >= 4 未覆盖。
    """
    import itertools

    def naive(q, offsets):
        k = len(offsets)
        out = []
        for d in range(1, 12):
            if q ** d > k:
                break
            for coeffs in range(q ** d):
                cs = []
                x = coeffs
                for _ in range(d):
                    cs.append(x % q)
                    x //= q
                P = tuple(cs) + (1,)

                def residue(a):
                    if d == 1:
                        c = (-P[0]) % q
                        v = 0
                        for co in reversed(a):
                            v = (v * c + co) % q
                        return v
                    _, r = ff._pdivmod(a, P, q)
                    code = 0
                    for co in reversed(r):
                        code = code * q + co
                    return code

                if len({residue(o) for o in offsets}) != q ** d:
                    continue
                fac = ff.factor_poly(P, q)
                if len(fac) == 1 and list(fac.keys())[0] == P:
                    out.append(P)
        return out

    uni = {
        2: [(0,), (1,), (0, 1), (1, 1), (0, 0, 1), (1, 1, 1), (0, 1, 1)],
        3: [(0,), (1,), (2,), (0, 1), (0, 1, 1), (0, 0, 1), (0, 1, 2)],
        5: [(0,), (1,), (4,), (0, 1), (0, 1, 1)],
    }
    n = 0
    for q, us in uni.items():
        for k in (2, 3):
            for H in itertools.combinations(us, k):
                n += 1
                assert sorted(P for P, _ in ff.admissible_obstructions(q, list(H))) == sorted(naive(q, list(H)))
    assert n == 132


# ---------------------------------------------------------------- z-rough 奇偶（K-d）

def test_zrough_parity_split_counts_are_consistent():
    """survivors = even + odd，且 mean_omega 与 Ω 分布一致。

    期望值来源：定义（even/odd 是 Ω 奇偶的划分；mean_omega 是幸存者 Ω 的均值）。
    """
    for q, d0, d in ((3, 1, 3), (3, 1, 4), (3, 2, 4), (5, 1, 4)):
        r = ff.zrough_parity_split(q, d0, d)
        assert r["survivors"] == r["even_omega"] + r["odd_omega"]
        assert r["mean_omega"] >= 1.0
        assert r["mean_omega"] <= r["d"]


def test_zrough_survivors_equal_irreducibles_when_d0_large_enough():
    """d0=2, d=3 时幸存者恰为三次不可约多项式（数 8 = 闭式 |Irr_3(3)|）。

    期望值来源：闭式公式 |Irr_3(3)| = (1/3)(27 - 3) = 8；以及
    "F_3 上无一次因子的首一三次多项式必不可约"这一事实（余式判据）。
    """
    r = ff.zrough_parity_split(3, 2, 3)
    assert r["survivors"] == ff.count_irreducibles_closed_form(3, 3) == 8
    assert r["even_omega"] == 0 and r["odd_omega"] == 8
    assert r["mean_omega"] == pytest.approx(1.0)


def test_zrough_even_leak_increases_towards_one_half():
    """K-d：函数域 z-rough 幸存集的 Ω 偶数比例随次数增大单调趋近 1/2。

    期望值来源：实测序列（q=3, d0=1）：d=3 → 0；d=4 → 6/24 = 0.25；
    d=5 → 24/72 = 1/3；d=6 → 90/216 = 5/12。趋势本身即被检验对象，
    故此处断言"单调上升"与"差距 |leak - 1/2| 单调下降"，并在注释里标明
    这是一条**新规律的实测证据**而非先验定理。
    """
    leaks = []
    for d in (3, 4, 5, 6):
        r = ff.zrough_parity_split(3, 1, d)
        leaks.append(r["leak_even"])
    assert leaks == sorted(leaks)
    gaps = [abs(0.5 - x) for x in leaks]
    assert gaps == sorted(gaps, reverse=True)
    assert leaks[-1] > 0.4
