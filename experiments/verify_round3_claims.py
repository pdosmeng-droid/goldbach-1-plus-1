#!/usr/bin/env python3
"""独立验证 round3 的比值带引理与方法二反例。

断言 R3-1（比值带引理）：存在绝对常数 K，对充分大偶数 N 与 1<=V<=U<=√N，
    B(N;V,U) <= K S(N) N/log^3 N (1 + log(U/V))
    其中 B(N;V,U) = #{p : N-p = ab, p,a,b 质数, a<=b, V <= b/a <= U}
断言 R3-2（方法二反例）：去掉 p 的质性后，N=2^k 上固定比值带的计数
    是 >> N/log N，比 (1) 要求的 O(N/log^2 N) 大一个对数。
断言 R3-3（与陈氏下界比较）：D(N) >= c_Ch S(N) N/log^2 N，
    且 B(N;1,N^δ) <= D(N)/4 当 δ <= c_Ch/(8K)。

用法：python3 verify_round3_claims.py
"""
from __future__ import annotations
from math import isqrt, log, exp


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


def S_of(N, sp):
    """奇异级数 S(N) = prod_{l|N, l>2 质数} (l-1)/(l-2)"""
    f = set(factorize(N))
    s = 1.0
    for l in f:
        if l > 2:
            s *= (l - 1) / (l - 2)
    return s


def band_count(N, V, U, sp, require_p_prime=True):
    """B(N;V,U)：p=N-ab，p,a,b 质数，a<=b，V<=b/a<=U"""
    cnt = 0
    for a in range(2, isqrt(N) + 1):
        if not sp[a]:
            continue
        lo = max(a + 1, int(V * a) + (1 if V * a > int(V * a) else 0))
        hi = min(int(U * a), N // a)
        for b in range(max(2, lo), hi + 1):
            if not sp[b]:
                continue
            p = N - a * b
            if p < 2:
                continue
            if require_p_prime and not sp[p]:
                continue
            if a > b:
                continue
            cnt += 1
    return cnt


def main():
    print("=" * 66)
    print("R3-1/R3-3 比值带引理的数值检验（N <= 20000）")
    print(f"{'N':>7} {'V':>4} {'U':>5} {'B实测':>7} {'D(N)':>7} {'S(N)':>7} "
          f"{'N/log³N':>9} {'B/D':>7} {'隐含K':>8}")
    sp = sieve(20010)
    cases = [
        (10000, 1, 3), (10000, 1, 10), (12000, 1, 5), (16000, 2, 8),
        (20000, 1, 4), (20000, 1, 20), (18000, 1, 6), (14000, 1.5, 6),
    ]
    Ks = []
    for N, V, U in cases:
        B = band_count(N, V, U, sp)
        # D(N)：p 质数且 N-p 为质数或半素数
        D = 0
        for p in range(2, N - 1):
            if not sp[p]:
                continue
            m = N - p
            if m < 2:
                continue
            f = factorize(m)
            if len(f) <= 2:
                D += 1
        S = S_of(N, sp)
        norm = N / (log(N) ** 3)
        luv = log(U / V)
        K = B / (S * norm * (1 + luv)) if S * norm * (1 + luv) > 0 else 0
        Ks.append(K)
        print(f"{N:>7} {V:>4} {U:>5} {B:>7} {D:>7} {S:>7.4f} "
              f"{norm:>9.2f} {B/D if D else 0:>7.4f} {K:>8.2f}")
    print(f"\n隐含 K 的最大值 = {max(Ks):.3f}（引理断言存在绝对常数 K）")
    print(f"隐含 K 的最小值 = {min(Ks):.3f}")

    print("\n" + "=" * 66)
    print("R3-2 方法二反例：去掉 p 的质性后计数是否大一个对数")
    print(f"{'N':>8} {'带':>14} {'含p质性B':>10} {'去p质性':>9} {'比值':>8}")
    for N in (8192, 16384):
        V, U = 1, 8
        Bp = band_count(N, V, U, sp, require_p_prime=True)
        Bn = band_count(N, V, U, sp, require_p_prime=False)
        print(f"{N:>8} {'[1,8]':>14} {Bp:>10} {Bn:>9} {Bn/Bp if Bp else 0:>8.2f}")
    print("  预期：去掉 p 质性后计数显著增大（方法二断言大一个对数因子）")

    print("\n" + "=" * 66)
    print("R3-3 与陈氏下界的比较：是否存在 delta 使 B(N;1,N^delta) <= D/4")
    print(f"{'N':>7} {'delta':>7} {'U':>6} {'B':>6} {'D':>6} {'B/D':>7} {'<=D/4?':>8}")
    for N in (10000, 16000, 20000):
        D = 0
        for p in range(2, N - 1):
            if not sp[p]:
                continue
            m = N - p
            if m >= 2 and len(factorize(m)) <= 2:
                D += 1
        for delta in (0.25, 0.5, 0.75, 1.0):
            U = N ** delta
            B = band_count(N, 1, U, sp)
            print(f"{N:>7} {delta:>7.2f} {U:>6.1f} {B:>6} {D:>6} "
                  f"{B/D if D else 0:>7.4f} {str(B <= D/4):>8}")


if __name__ == "__main__":
    main()
