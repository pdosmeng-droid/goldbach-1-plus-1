#!/usr/bin/env python3
"""执行层主动探索：round1 的 Φ3 引理只用了整数整除结构。
本脚本检验「把候选 p 的质性加入约束」后，Φ3 的真实值能被压到多低，
并检查缺口引理 G（π(H)-Φ3 > U）的可行形式。

核心观察（执行层）：
  round1 引理对整数候选成立，故对质数候选也成立，但上界很松。
  若候选 p 必须同时是质数，则 p = k²+jk+r-jt 还需落在质数上，
  这是「二次多项式取质数」问题，可尝试用筛法/密度给出更紧的界。

用法：python3 probe_gap.py [Nmax]
"""
from __future__ import annotations
import sys
from math import isqrt


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return s


def analyze(N, sp):
    """返回 (t, H, W, J, phi3_actual, phi3_int_bound, piH, C_lt)。
    phi3_actual : p<=H 的质数中被 d∈[t-W,t] 命中的个数
    phi3_int_bound : round1 引理给出的上界
    C_lt : p<=H 的质数中被某个 d < t-W 命中的个数
    """
    t = isqrt(N)
    H = isqrt(t)
    W = max(1, int(t ** (2 / 3)))
    if not (2 <= H < t - W):
        return None
    r = N - t * t
    J = (r + W * W) // (t - W)
    bound = J + 1 + 3 * (H ** 0.5) + H * ((J / t) ** 0.5)

    phi3 = c_lt = 0
    for p in range(2, H + 1):
        if not sp[p]:
            continue
        m = N - p
        hit_near = hit_far = False
        for d in range(2, t + 1):
            if sp[d] and m % d == 0 and m > d:
                if d >= t - W:
                    hit_near = True
                else:
                    hit_far = True
        phi3 += hit_near
        c_lt += hit_far
    piH = sum(1 for x in range(2, H + 1) if sp[x])
    return dict(N=N, t=t, H=H, W=W, J=J, phi3=phi3, bound=bound, piH=piH,
                c_lt=c_lt, need=piH - phi3)


def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    sp = primes_upto(Nmax)
    print("缺口引理 G 的检验：C_< 实际值 vs 反例所需的 π(H)-Φ3")
    print(f"{'N':>9} {'t':>6} {'H':>5} {'W':>5} {'J':>4} {'π(H)':>6} "
          f"{'Φ3实测':>8} {'引理上界':>9} {'C_<实测':>8} {'反例需≥':>8} {'余量':>7}")
    worst = []
    for N in range(10**4, Nmax + 1, 2):
        res = analyze(N, sp)
        if not res:
            continue
        slack = res["need"] - res["c_lt"]
        worst.append((slack, res))
        if N % 20000 == 0 or N < 12000:
            print(f"{N:>9} {res['t']:>6} {res['H']:>5} {res['W']:>5} {res['J']:>4} "
                  f"{res['piH']:>6} {res['phi3']:>8} {res['bound']:>9.2f} "
                  f"{res['c_lt']:>8} {res['need']:>8} {slack:>7}")
    print("\n== 余量（反例需求 - 实际 C_<）最小的 10 个偶数 ==")
    for slack, res in sorted(worst, key=lambda x: x[0])[:10]:
        print(f"  N={res['N']:>8} π(H)={res['piH']:>3} Φ3={res['phi3']:>2} "
              f"C_<={res['c_lt']:>3} 反例需≥{res['need']:>3} 余量={slack:>4}")
    print("\n说明：余量为正表示实际 C_< 尚未达到反例要求（该 N 不是反例，属正常）；")
    print("      余量为负才说明覆盖成立。本脚本只用于观察 C_< 与 π(H)-Φ3 的实际差距。")
    print("\n== Φ3 实测 / 引理上界 的紧度 ==")
    ratios = [(res["phi3"] / res["bound"], res) for _, res in worst if res["bound"] > 0]
    ratios.sort(reverse=True, key=lambda x: x[0])
    for r, res in ratios[:5]:
        print(f"  N={res['N']:>8} Φ3={res['phi3']:>3} 上界={res['bound']:>8.2f} 紧度={r:.4f}")
    print(f"  平均紧度 = {sum(r for r, _ in ratios)/len(ratios):.4f}")


if __name__ == "__main__":
    main()
