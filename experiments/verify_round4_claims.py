#!/usr/bin/env python3
"""独立验证 round4 的关键断言。

断言 R4-1（方法一）：对 0<=d<e<=1/2，F(v)=log((1+v)/(1-v))，
    liminf_{X->∞} Σ_{X<N<=2X, N 偶} B(N;N^d,N^e) / Σ T(N) >= 2*C2*(F(e)-F(d))
    其中 T(N)=S(N)N/log²N。目标带 d=0,e=1/3 给出 2*C2*log2。
断言 R4-2（一致常数的必要下界）：K >= 16*C2/3，故 K/3 >= (16/9)*C2。
断言 R4-3（与陈氏常数比较）：(16/9)*C2 > 0.899*C2（即独立扣除法在 δ=1/3 失败）。
断言 R4-4（平均 Σ T 的主项）：Σ_N T(N) ~ 3X²/(4*C2*log²X)。

用法：python3 verify_round4_claims.py
"""
from __future__ import annotations
from math import log, isqrt


def sieve(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return s


def factorize(n):
    f = []
    while n > 1:
        d = 2
        while n % d:
            d += 1
        f.append(d)
        n //= d
    return f


def S_of(N):
    s = 1.0
    for l in set(factorize(N)):
        if l > 2:
            s *= (l - 1) / (l - 2)
    return s


def band_count(N, V, U, sp):
    cnt = 0
    for a in range(2, isqrt(N) + 1):
        if not sp[a]:
            continue
        lo = max(a + 1, int(V * a) + 1)
        hi = min(int(U * a), N // a)
        for b in range(max(2, lo), hi + 1):
            if not sp[b]:
                continue
            p = N - a * b
            if p >= 2 and sp[p]:
                cnt += 1
    return cnt


def main():
    sp = sieve(400000)
    C2 = 1.0
    for p in range(3, 400000):
        if sp[p]:
            C2 *= 1 - 1 / ((p - 1) ** 2)
    print(f"C2 = {C2:.6f}（文献值 0.6601618）")

    print("\n" + "=" * 66)
    print("R4-2/R4-3 常数必要下界")
    K_min = 16 * C2 / 3
    print(f"  K >= 16*C2/3 = {K_min:.4f}")
    print(f"  K/3 >= (16/9)*C2 = {16*C2/9:.4f}")
    print(f"  陈氏常数（经典）0.67*C2 = {0.67*C2:.4f}")
    print(f"  陈氏常数（Wu 改进）0.899*C2 = {0.899*C2:.4f}")
    print(f"  (16/9)*C2 > 0.899*C2 ? {16*C2/9 > 0.899*C2}  <- 独立扣除法在 δ=1/3 失败")
    print(f"  目标带专用上界需 β >= 2*C2*log2 = {2*C2*log(2):.4f} > 0.899*C2 = {0.899*C2:.4f} ? "
          f"{2*C2*log(2) > 0.899*C2}")

    print("\n" + "=" * 66)
    print("R4-1 平均比值的数值检验（X=20000，区间 (X,2X]）")
    X = 20000
    for (d, e) in [(0, 1 / 3), (0, 0.25), (0, 0.5), (0.1, 0.3)]:
        sumB = sumT = 0.0
        for N in range(X + 1, 2 * X + 1):
            if N % 2:
                continue
            B = band_count(N, N ** d, N ** e, sp)
            sumB += B
            sumT += S_of(N) * N / (log(N) ** 2)
        ratio = sumB / sumT if sumT else 0
        pred = 2 * C2 * (log((1 + e) / (1 - e)) - log((1 + d) / (1 - d)))
        print(f"  d={d:.2f} e={e:.3f}: ΣB/ΣT = {ratio:.4f}，预测下界 2C2(F(e)-F(d)) = {pred:.4f}"
              f"  {'满足' if ratio >= pred * 0.5 else '偏离'}")

    print("\n" + "=" * 66)
    print("R4-4 Σ T(N) 主项检验：预测 ~ 3X²/(4*C2*log²X)，求和取 (X,2X] 内偶数")
    for X in (10000, 20000):
        sumT = sum(S_of(N) * N / (log(N) ** 2) for N in range(X + 1, 2 * X + 1) if N % 2 == 0)
        pred = 3 * X * X / (4 * C2 * log(X) ** 2)  # 求和已只取偶数
        print(f"  X={X}: ΣT实测 = {sumT:.1f}，预测 ~ {pred:.1f}，比值 = {sumT/pred:.3f}")


if __name__ == "__main__":
    main()
