# -*- coding: utf-8 -*-
"""产线 K CLI：函数域 F_q[T] 跨域检验台。

用法：
    python run_functionfield.py --out results/functionfield.json

口径声明：
    - 本脚本产出的孪生计数是**精确计数**（枚举）；
    - c_q(h)、2C_2 是**模型常数**（Euler 乘积），不是定理；
    - 所有期望值来源写在 tests/test_functionfield.py 的注释里，本脚本只负责产出数据。
"""
import argparse
import json
import math
import os
import platform
import sys
import time
from datetime import datetime, timezone, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from twinsieve import functionfield as ff  # noqa: E402

CST = timezone(timedelta(hours=8))


def section_zeta():
    """ℓ 侧 2C_2 的 Euler 乘积与截断误差律。

    独立期望值：OEIS A005597（C_2 = 0.6601618158468695...）→ 2C_2 = 2 × A005597 = 1.320323631693739...
    截断误差模型：V(X) - 2C_2 ≈ 1/(X log X)（尾部素数密度 1/log X 的积分）。
    """
    target = 1.320323631693739
    rows = []
    for X in (10**4, 10**5, 10**6):
        v = ff.twin_constant_zeta(ff.primes_upto(X))
        tail = 1.0 / (X * math.log(X))
        rows.append({
            "X": X,
            "value": v,
            "diff": v - target,
            "tail_model_1_over_XlogX": tail,
            "diff_over_tail": (v - target) / tail,
            "extrapolated": v - tail,
            "extrapolated_abs_err": abs(v - tail - target),
        })
    return {
        "target_2C2": target,
        "target_source": "OEIS A005597 (C_2 = 0.6601618158468695...); 2C_2 = 2 x A005597",
        "rows": rows,
        "law": "V(X) - 2C_2 ~ 1/(X log X); 截断值从上方单调趋近极限",
    }


def section_function_field(max_d=8):
    closed_ok = True
    cross_ok = True
    irr_counts = []
    for q in (2, 3, 5):
        for d in range(1, 5):
            n_enum = len(ff.irreducibles_of_degree(q, d))
            n_closed = ff.count_irreducibles_closed_form(q, d)
            closed_ok = closed_ok and (n_enum == n_closed)
            irr_counts.append({"q": q, "d": d, "enumerated": n_enum, "closed_form": n_closed})
    for q in (2, 3, 5):
        for d in range(1, 4):
            a = {f for f in ff.monic_polys(q, d) if ff.pis_irreducible(f, q)}
            b = {f for f in ff.monic_polys(q, d) if ff.pis_irreducible_no_root(f, q)}
            cross_ok = cross_ok and (a == b)

    constants = []
    for q, h, tag in ((3, (1,), "h=1"), (3, (0, 1), "h=x"), (3, (1, 1), "h=x+1"),
                       (3, (0, 0, 1), "h=x^2"), (5, (1,), "h=1"), (5, (0, 1), "h=x"),
                       (7, (1,), "h=1"), (2, (0, 1), "h=x (inadmissible)"),
                       (2, (0, 1, 1), "h=x(x+1)")):
        constants.append({"q": q, "h": "".join(str(c) for c in h), "tag": tag,
                          "deg_cut": 60, "c_q_h": ff.euler_twin_constant(q, h, deg_cut=60)})

    twins = []
    for q, h, tag, dmax in ((3, (1,), "h=1", max_d), (2, (0, 1, 1), "h=x(x+1)", max_d - 1)):
        c = ff.euler_twin_constant(q, h, deg_cut=60)
        for d in range(1, dmax + 1):
            t = ff.twin_count(q, h, d)
            model = c * (q ** d) / (d * d)
            twins.append({"q": q, "h": tag, "d": d, "twin_count": t,
                          "model_c_q_d2": model,
                          "ratio_measured_over_model": (t / model) if model else None})

    parity = []
    for q, d0, dmax in ((3, 1, 7), (3, 2, 6), (5, 1, 5)):
        for d in range(3, dmax + 1):
            r = ff.zrough_parity_split(q, d0, d)
            parity.append({
                "q": q, "d0": d0, "d": d, "survivors": r["survivors"],
                "even_omega": r["even_omega"], "odd_omega": r["odd_omega"],
                "leak_even": r["leak_even"], "mean_omega": r["mean_omega"],
            })

    return {
        "irreducible_counts": irr_counts,
        "closed_form_equals_enumeration": closed_ok,
        "two_criteria_agree": cross_ok,
        "constants": constants,
        "twin_counts": twins,
        "zrough_parity": parity,
    }


def section_admissibility():
    """K-a：可容许性障碍的穷举对拍（模块 vs 独立实现）。"""
    import itertools

    def naive(q, offsets):
        """独立实现：枚举全部次数 d（q^d <= k）的多项式 P，覆盖全部剩余类且 P 不可约者。"""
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
    n_cases = 0
    mismatches = []
    for q, us in uni.items():
        for k in (2, 3):
            for H in itertools.combinations(us, k):
                mod = sorted(P for P, _ in ff.admissible_obstructions(q, list(H)))
                nai = sorted(naive(q, list(H)))
                n_cases += 1
                if mod != nai:
                    mismatches.append({"q": q, "H": [list(o) for o in H],
                                       "module": [list(p) for p in mod],
                                       "independent": [list(p) for p in nai]})
    return {
        "cases": n_cases,
        "mismatches": mismatches,
        "all_match": not mismatches,
        "hand_derived": {
            "q2_H_0_1_obstructions": len(ff.admissible_obstructions(2, [(0,), (1,)])),
            "q3_H_0_1_2_obstructions": len(ff.admissible_obstructions(3, [(0,), (1,), (2,)])),
            "q3_k2_always_admissible": all([
                ff.admissible(3, [(0,), (1,)]), ff.admissible(3, [(0,), (2,)]),
                ff.admissible(3, [(1,), (2,)]),
            ]),
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/functionfield.json")
    ap.add_argument("--max-d", type=int, default=8)
    args = ap.parse_args()

    t0 = time.time()
    started = datetime.now(CST).isoformat()
    data = {
        "meta": {
            "tool": "run_functionfield.py",
            "line": "K（函数域 F_q[T] 跨域检验台）",
            "started_at": started,
            "python": platform.python_version(),
            "platform": platform.platform(),
            "scope": ("精确计数 = 枚举所得；c_q(h) 与 2C_2 = Euler 乘积模型，非定理；"
                      "覆盖 q in {2,3,5,7}、d <= max_d、h in {1, x, x+1, x^2, x(x+1)}、d0 in {1,2}"),
        },
        "zeta_twin_constant": section_zeta(),
        "function_field": section_function_field(args.max_d),
        "admissibility": section_admissibility(),
    }
    data["meta"]["elapsed_s"] = round(time.time() - t0, 3)
    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    print("wrote %s (%d bytes, elapsed %.1fs)" % (out, os.path.getsize(out), data["meta"]["elapsed_s"]))


if __name__ == "__main__":
    main()
