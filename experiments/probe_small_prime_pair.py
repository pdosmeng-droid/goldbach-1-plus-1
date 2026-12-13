#!/usr/bin/env python3
"""执行层发现与检验：round1 缺口引理 G 的结构性缺陷。

令 A_H(N) = #{p<=H 质数 : N-p 质数}。则
    C_<(N;H,W) = π(H) - A_H(N) - (Φ3 中被近因子命中但同时被远因子命中的部分)
粗略地 C_< ≈ π(H) - A_H(N)。

因此缺口引理 G（要证 π(H)-Φ3 > C_<）等价于要证 A_H(N) > Φ3，
即「在 p<=H 内存在质数配对」。由于 Φ3 引理要求 H < t-W <= t = √N，
这实际上要求：**存在质数对 (p,q)，p<=√N**。

这是比哥猜更强的命题（要求较小质数不超过 √N）。本脚本检验其真伪：
统计 p_min(N) = min{p 质数 : N-p 质数}，以及 p_min(N) > √N 是否发生。

用法：python3 probe_small_prime_pair.py [Nmax]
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


def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    sp = primes_upto(Nmax)
    print("检验「小质数版」命题：是否存在 p<=√N 使 N-p 为质数")
    print(f"{'N':>9} {'√N':>6} {'p_min':>6} {'A(N)':>7} {'p_min/√N':>9}")
    ratios = []
    violators = []
    cnt = 0
    for N in range(4, Nmax + 1, 2):
        t = isqrt(N)
        pmin = None
        A = 0
        for p in range(2, N - 1):
            if sp[p] and sp[N - p]:
                A += 1
                if pmin is None:
                    pmin = p
        cnt += 1
        if pmin is None:
            violators.append((N, t, None))
            continue
        ratios.append((pmin / t, N, t, pmin, A))
        if pmin > t:
            violators.append((N, t, pmin))
        if N <= 40 or N % 40000 == 0:
            print(f"{N:>9} {t:>6} {pmin:>6} {A:>7} {pmin/t:>9.4f}")

    print(f"\n扫描偶数 {cnt} 个（N<= {Nmax}）")
    print(f"p_min(N) > √N 的偶数个数 = {len(violators)}")
    if violators:
        print("前 20 个违例：")
        for N, t, pmin in violators[:20]:
            print(f"  N={N:>8} √N={t:>5} p_min={pmin}")
    ratios.sort(reverse=True)
    print("\n== p_min/√N 最大的 10 个偶数（最接近违例）==")
    for r, N, t, pmin, A in ratios[:10]:
        print(f"  N={N:>8} √N={t:>5} p_min={pmin:>5} p_min/√N={r:.4f} A(N)={A}")

    # 统计 p_min 的分布：有多大比例 p_min 极小
    small = sum(1 for r, *_ in ratios if r <= 0.1)
    print(f"\np_min <= 0.1·√N 的比例 = {small}/{len(ratios)} = {small/len(ratios):.4f}")
    # 对 H=√N 检验 A_H(N)>0 的比例
    print("\n结论用途：若 p_min > √N 对某些 N 成立，")
    print("则 Φ3 路线要求 H<√N 的限制使其无法覆盖这些 N，")
    print("即缺口引理 G 的形式必须修改（不能只在 H<√N 内要配对）。")


if __name__ == "__main__":
    main()
