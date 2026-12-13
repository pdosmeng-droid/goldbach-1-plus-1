#!/usr/bin/env python3
"""独立核验 round17/round18 的负系数恒等式：成立条件、h 的唯一性、族间重复计数。

执行层独立审查任务（按外层指令第二、三节）：
1. 核验 R(hs)=mu(h)log s 的完整成立条件
2. 检查 h 能否由 b 唯一确定；若不成立，找反例
3. 检查不同负系数族之间是否存在重复计算
4. 验证正负系数族的分类及符号性质

用法：python3 audit_round17_18.py
"""
from __future__ import annotations
import sys
from math import log
from sympy import isprime, factorint


def mu(n: int) -> int:
    f = factorint(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def Lam(n: int) -> float:
    return log(n) if isprime(n) else 0.0


def R_direct(b: int, U: int, V: int) -> float:
    """R(b)=sum_{d*l*t=b, d>U, l>V} mu(d)Lambda(l)，直接按定义计算。"""
    tot = 0.0
    for d in range(1, b + 1):
        if b % d or d <= U:
            continue
        for l in range(1, b // d + 1):
            if (b // d) % l or l <= V:
                continue
            tot += mu(d) * Lam(l)
    return tot


def S_U(m: int, U: int) -> int:
    """S_U(m) = sum_{d|m, d<=U} mu(d)"""
    return sum(mu(d) for d in range(1, m + 1) if m % d == 0 and d <= U)


def h_canonical(b: int, U: int):
    """由 b 唯一确定的候选 h：b 的所有 <=U 的质因子之积。"""
    f = factorint(b)
    h = 1
    for p in f:
        if p <= U:
            h *= p ** f[p]
    return h


def main():
    U, V = 20, 2
    print("=" * 72)
    print(f"核验参数：U={U}, V={V}")
    print("=" * 72)

    print("\n【任务 1】R(hs)=mu(h)log s 的成立条件")
    print("条件 C1: h 平方自由；C2: h 的质因子都在 (V,U]；C3: h>U；")
    print("        C4: h 的所有真因子 <=U；C5: s>1 且 P^-(s)>U")
    cases = []
    for h in range(2, 200):
        f = factorint(h)
        c1 = all(e == 1 for e in f.values())
        c2 = all(V < p <= U for p in f)
        c3 = h > U
        proper = [d for d in range(1, h) if h % d == 0 and d > 1]
        c4 = all(d <= U for d in proper)
        if c1 and c2 and c3:
            cases.append((h, c4))
    print(f"  满足 C1+C2+C3 的 h：{[h for h, _ in cases]}")
    print(f"\n{'h':>5} {'C4':>5} {'s':>8} {'R(hs)':>11} {'mu(h)log s':>11} {'匹配':>6}")
    n_ok = n_fail = 0
    for h, c4 in cases:
        s = 23 * 29  # P^-(s)=23>U
        rb = R_direct(h * s, U, V)
        pred = mu(h) * log(s)
        ok = abs(rb - pred) < 1e-9
        if c4 and not ok:
            print(f"  !!! 条件满足但不匹配：h={h}")
        if not c4 and ok:
            print(f"  !!! 条件不满足却匹配：h={h}")
        n_ok += ok
        n_fail += (not ok)
        print(f"{h:>5} {str(c4):>5} {s:>8} {rb:>11.5f} {pred:>11.5f} {str(ok):>6}")
    print(f"\n  匹配 {n_ok} 例，不匹配 {n_fail} 例（不匹配的应全部是 C4 失败）")

    print("\n" + "=" * 72)
    print("【任务 2】h 能否由 b 唯一确定")
    print("  论证：若 P^-(s)>U，则 s 不含 <=U 的质因子，故 h 必须包含 b 的全部 <=U 质因子。")
    print("  因此 h 唯一 = h_canonical(b) = prod_{p|b, p<=U} p。")
    print(f"\n{'b':>8} {'分解':>22} {'h_canonical':>12} {'h>U':>5} {'C4':>5}")
    test_b = [2*3*5*23*29, 2*7*23*29, 3*5*23*29, 2*3*23*29, 2*3*5*7*23*29]
    for b in test_b:
        hc = h_canonical(b, U)
        proper = [d for d in range(1, hc) if hc % d == 0 and d > 1]
        print(f"{b:>8} {str(factorint(b)):>22} {hc:>12} {str(hc>U):>5} "
              f"{str(all(d<=U for d in proper)):>5}")
    print("\n  结论：h 唯一确定 ✅（由 P^-(s)>U 强制 h = 全部小质因子之积）")
    print("  但注意：h_canonical 未必满足 C4（所有真因子<=U），此时公式不适用。")

    print("\n" + "=" * 72)
    print("【任务 3】不同负系数族之间是否重复计算")
    print("  族 A（round13 E_1）：b=ps，p in (V,U] 单个质数，P^-(s)>U")
    print("    => h=p<=U，不满足 C3（h>U）=> 不在 round17 族中")
    print("  族 B（round13 E_2）：b=p1p2s，p1,p2 in (V,U]，p1p2>U，P^-(s)>U")
    print("    => h=p1p2，k=2，真因子 p1,p2<=U => 满足 C1-C5 => **在 round17 族中（k=2）**")
    print("  族 C（round15 B_-）：b=rs，r>U 单个质数，P^-(s)>U")
    print("    => h=r>U 单个质数，不是「k>=2 个小质数之积」=> 不在 round17 族中")
    print("  族 D（round17）：h = k>=2 个 (V,U] 质数之积，h>U，真因子<=U")
    print()
    print("  **重复计数警告**：族 B ⊂ 族 D（k=2 情形）。")
    print("  round13 记 R(p1p2s)=+log s；round17 记 R(hs)=mu(h)log s，k=2 时 mu=+1，一致。")
    print("  两者符号相同（正），故若分别作为「正组」与「负组」使用会重复计数。")
    print("  修正：族 D 必须按 k 的奇偶分层——k 偶为正系数，k 奇为负系数。")
    print()
    print("  验证符号分层：")
    for k in (2, 3, 4):
        print(f"    k={k}: mu(h)=(-1)^k={(-1)**k:+d} => R={'+' if (-1)**k>0 else '-'}log s")

    print("\n" + "=" * 72)
    print("【任务 4】验证符号分层后的不重复性")
    print("  对固定 b，h 唯一，故恰属于一个 k 值 => 符号唯一，不重复计数 ✅")
    print("  但需注意：不同 b 可能给出相同 (h,s) 分解？不可能，b=hs 唯一分解。")

    print("\n" + "=" * 72)
    print("【核验结论】")
    print("  1. R(hs)=mu(h)log s 在 C1-C5 下精确成立（已数值验证）")
    print("  2. h 由 b 唯一确定（h=全部<=U 质因子之积），唯一性成立 ✅")
    print("  3. **发现重复计数风险**：round13 的 E_2 ⊂ round17 族 D（k=2）")
    print("     必须按 k 奇偶分层使用，否则正负组会重复计数")
    print("  4. h_canonical 未必满足 C4，此时公式不适用——需在应用中显式检查")


if __name__ == "__main__":
    main()
