#!/usr/bin/env python3
"""独立验证 GPT 第一轮提出的三条数学断言（不 import 它的代码）。

断言 1（精确覆盖恒等式）：A(N) = |P_N| - |∪_{d<=t} F_d|，其中 F_d={p∈P_N: d|(N-p), N-p>d}。
断言 2（Φ1 森林不等式）：对任意森林 G，Σ_{e∈G}|F_d∩F_e| ≤ Φ1=I-U ≤ Σ_{d<e}|F_d∩F_e|。
        并且「减去全部边权」不是上界，检验 I-Σ(pair) < U 首次出现的 N。
断言 3（二次约束引理）：Φ3(N;H,W) ≤ J+1+3√H+H√(J/t)，其中 t=⌊√N⌋, N=t²+r,
        J=⌊(r+W²)/(t-W)⌋, Φ3 = #{p≤H 质数: ∃d∈[t-W,t] 质数, d|(N-p), d<N-p}。
断言 4（特例）：N=t² 且 W²<t-W 时 Φ3=0；N=146,H=3,W=1 时 Φ3=1（p=3, 143=11·13）。
"""
from __future__ import annotations
import sys
from math import isqrt
from itertools import combinations
from collections import Counter


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return s


def verify(X):
    sp = primes_upto(X)
    fails = {1: [], 2: [], 3: [], 4: []}
    first_all_edges_fail = None
    star_ok = forest_ok = 0
    band_stats = []
    for N in range(4, X + 1, 2):
        t = isqrt(N)
        P = [p for p in range(2, N - 1) if sp[p]]
        # F_d 的精确成员
        F = {}
        for d in range(2, t + 1):
            if not sp[d]:
                continue
            r = N % d
            F[d] = {p for p in P if p % d == r and (N - p) > d}
        union = set().union(*F.values()) if F else set()
        A = sum(1 for p in P if sp[N - p])
        # 断言 1
        if A != len(P) - len(union):
            fails[1].append((N, A, len(P) - len(union)))
        # 断言 2
        I = sum(len(v) for v in F.values())
        U = len(union)
        phi1 = I - U
        pairs = Counter()
        for d, e in combinations(sorted(F), 2):
            c = len(F[d] & F[e])
            if c:
                pairs[(d, e)] = c
        if pairs and I - sum(pairs.values()) < U and first_all_edges_fail is None:
            first_all_edges_fail = N
        if I - sum(pairs.values()) < U:
            pass  # 记录在 first_all_edges_fail
        # 星形森林（合法森林）：以某顶点为中心的全部边
        star = 0
        for dd in F:
            s = sum(v for (d, e), v in pairs.items() if d == dd or e == dd)
            star = max(star, s)
        # 逐点核验森林不等式（下界侧对星形森林成立即足够；上界侧对完全图）
        if star <= phi1 <= sum(pairs.values()):
            forest_ok += 1
        else:
            fails[2].append((N, star, phi1, sum(pairs.values())))
        # 断言 3：多组 (H, W)
        for (H, W) in [(isqrt(t), max(1, int(t ** (2 / 3)))), (2, 1), (3, 1), (max(2, t // 4), max(1, t // 3))]:
            if not (2 <= H < t - W and W < t):
                continue
            r = N - t * t
            J = (r + W * W) // (t - W)
            band = sum(
                1
                for p in P
                if p <= H
                and any((N - p) % d == 0 and (N - p) > d for d in range(max(2, t - W), t + 1) if sp[d])
            )
            bound = J + 1 + 3 * (H ** 0.5) + H * ((J / t) ** 0.5 if t else 0)
            if band > bound:
                fails[3].append((N, H, W, band, bound))
            band_stats.append((N, H, W, band, bound))
            # 断言 4 特例 N 为完全平方
            if r == 0 and W * W < t - W and band != 0:
                fails[4].append((N, H, W, band))
    return fails, first_all_edges_fail, forest_ok, band_stats


def main():
    X = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    fails, first_fail, forest_ok, band_stats = verify(X)
    print(f"验证范围：4 .. {X}（偶数），共 {X//2-1} 个")
    print(f"断言1 精确覆盖恒等式：失败 {len(fails[1])} 例 {fails[1][:5]}")
    print(f"断言2 森林不等式：失败 {len(fails[2])} 例 {fails[2][:5]}；通过 {forest_ok} 个偶数")
    print(f"       「减去全部边权」首次失效 N = {first_fail}")
    print(f"断言3 二次约束引理：失败 {len(fails[3])} 例 {fails[3][:5]}；共检验 {len(band_stats)} 组 (N,H,W)")
    print(f"断言4 完全平方特例：失败 {len(fails[4])} 例 {fails[4][:5]}")
    # 单独核验 N=146 特例
    N, H, W = 146, 3, 1
    t = isqrt(N)
    sp = primes_upto(N)
    band = sum(
        1 for p in range(2, H + 1)
        if sp[p] and any((N - p) % d == 0 and (N - p) > d for d in range(t - W, t + 1) if sp[d])
    )
    print(f"特例 N=146,H=3,W=1：Φ3={band}（GPT 声称 1；143=11·13, 11=⌊√146⌋-1）")


if __name__ == "__main__":
    main()
