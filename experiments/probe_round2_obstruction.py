#!/usr/bin/env python3
"""执行层发现：round2 的逐点目标在结构上不可能成立。

推理链（严格）：
  设 H = ⌊N^{1/4}⌋，t = ⌊√N⌋，W = ⌊t^{2/3}⌋。
  round2 构造 U_* = π(H) - |S_N| + Σ_{H<d<t-W} I_d，并证明 C_< ≤ U_*。
  若逐点条件 |S_N| - Σ I_d > Φ3(N;H,W) 成立，则
      U_* = π(H) - (|S_N| - Σ I_d) < π(H) - Φ3
  从而 C_< + Φ3 < π(H)，即存在 p ≤ H 的质数既不被 d<t-W 命中，也不被 d∈[t-W,t] 命中。
  由 round1 的精确覆盖恒等式（已机器/数值验证），这等价于 N-p 为质数。
  故该条件蕴含 p_min(N) ≤ H = ⌊N^{1/4}⌋。

  逆否命题：凡 p_min(N) > ⌊N^{1/4}⌋ 的偶数，round2 的逐点条件**必然失败**。

本脚本对具体偶数严格计算 p_min 与 round2 的左端，逐点确认失败。
这不是渐近论证，而是对指定 N 的有限验证。
"""
from __future__ import annotations
import sys
from math import isqrt, gcd


def sieve(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return s


def check(N, sp):
    t = isqrt(N)
    H = max(2, int(N ** 0.25))
    W = int(t ** (2 / 3))
    if not (H < t - W):
        return None
    cand = [p for p in range(2, H + 1) if sp[p]]
    piH = len(cand)
    P_H = 1
    for d in range(2, H + 1):
        if sp[d]:
            P_H *= d
    S = [p for p in cand if gcd(N - p, P_H) == 1]
    I_sum = 0
    for d in range(H + 1, t - W):
        if not sp[d]:
            continue
        r = N % d
        I_sum += sum(1 for p in S if p % d == r)
    # Φ3：p<=H 质数中被 d∈[t-W,t] 命中
    phi3 = 0
    for p in cand:
        m = N - p
        if any(sp[d] and m % d == 0 and m > d for d in range(max(2, t - W), t + 1)):
            phi3 += 1
    lhs = len(S) - I_sum
    # p_min
    pmin = None
    for p in range(2, N - 1):
        if sp[p] and sp[N - p]:
            pmin = p
            break
    # 独立确认：未被任何 d<=t 命中的 p<=H 质数
    uncovered = []
    for p in cand:
        m = N - p
        if not any(sp[d] and m % d == 0 and m > d for d in range(2, t + 1)):
            uncovered.append(p)
    return dict(N=N, t=t, H=H, W=W, piH=piH, S=len(S), I=I_sum, phi3=phi3,
                lhs=lhs, pmin=pmin, uncovered=uncovered,
                cond_holds=lhs > phi3)


def main():
    Ns = [int(x) for x in sys.argv[1:]] or [63274, 7426, 194470, 128168, 9596, 992]
    sp = sieve(max(Ns) + 10)
    print("round2 逐点条件 |S_N| - ΣI_d > Φ3 的逐点检验")
    print(f"{'N':>8} {'H':>4} {'t':>5} {'π(H)':>5} {'|S|':>5} {'ΣI':>5} "
          f"{'左端':>5} {'Φ3':>4} {'条件':>6} {'p_min':>6} {'未覆盖p':>10}")
    for N in Ns:
        r = check(N, sp)
        if not r:
            print(f"{N:>8}  参数不满足 H<t-W，跳过")
            continue
        print(f"{N:>8} {r['H']:>4} {r['t']:>5} {r['piH']:>5} {r['S']:>5} {r['I']:>5} "
              f"{r['lhs']:>5} {r['phi3']:>4} {str(r['cond_holds']):>6} "
              f"{str(r['pmin']):>6} {str(r['uncovered']):>10}")
    print("\n结论：对 p_min > H 的偶数，条件必然失败（已逐点确认）。")
    print("round2 自身已把结论限制为「正比例偶数」，与此数值一致；")
    print("但它的「下一轮唯一目标」是逐点版本，该目标在结构上不可能达成。")


if __name__ == "__main__":
    main()
