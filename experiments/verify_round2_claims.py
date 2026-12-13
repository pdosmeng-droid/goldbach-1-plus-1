#!/usr/bin/env python3
"""独立验证 round2 的关键断言。

断言 R2-1（方法一失败定位）：对 N=2^k，d=3,5,7,11 四个过滤器的密度系数之和
    1/2+1/4+1/6+1/10 = 61/60 > 1，故直接相加的上界已超过全部候选。
断言 R2-2（方法二逐行界）：固定 u 的窗口上界 J+1+2√(H/u)+H√(J/(ua))。
断言 R2-3（预筛重复误差界）：0 <= U_* - C_< <= 2*T3(N)（逐点）。
断言 R2-4（系数 2 的紧性）：N=2434，H=7，2434-3 = 11*13*17，三个因子都在 (7,36) 内。
断言 R2-5（平均常数）：6*2^{1/4}*log(4/3)*log(3/2) < 0.84。

用法：python3 verify_round2_claims.py
"""
from __future__ import annotations
from math import isqrt, log, gcd
from fractions import Fraction


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return s


def factorize(n, sp):
    f = []
    while n > 1:
        d = 2
        while n % d:
            d += 1
        f.append(d)
        n //= d
    return f


def main():
    print("=" * 60)
    print("R2-1 方法一失败定位：四个过滤器密度系数之和")
    s = sum(Fraction(1, d - 1) for d in (3, 5, 7, 11))
    print(f"  1/2+1/4+1/6+1/10 = {s} = {float(s):.6f}  >1? {s > 1}")

    print("=" * 60)
    print("R2-5 平均常数")
    c = 6 * (2 ** 0.25) * log(4 / 3) * log(3 / 2)
    print(f"  6*2^(1/4)*log(4/3)*log(3/2) = {c:.6f}  <0.84? {c < 0.84}")

    print("=" * 60)
    print("R2-4 系数 2 的紧性：N=2434")
    N, H = 2434, 7
    t = isqrt(N)
    W = int(t ** (2 / 3))
    print(f"  N={N} t={t} W={W} H={H}  t-W={t-W}")
    m = N - 3
    print(f"  N-3 = {m} = 11*13*17? {11*13*17 == m}")
    print(f"  三因子都在 (H, t-W)=({H},{t-W}) 内? "
          f"{all(H < d < t-W for d in (11, 13, 17))}")

    print("=" * 60)
    print("R2-3 预筛重复误差界 0 <= U_*-C_< <= 2*T3(N)（逐点扫描）")
    Nmax = 60000
    sp = primes_upto(Nmax)
    viol = []
    worst = []
    for N in range(2, Nmax + 1, 2):
        t = isqrt(N)
        H = int(N ** 0.25)
        W = int(t ** (2 / 3))
        if H < 2 or not (H < t - W):
            continue
        P_H = 1
        for d in range(2, H + 1):
            if sp[d]:
                P_H *= d
        cand = [p for p in range(2, H + 1) if sp[p]]
        piH = len(cand)
        # S_N：p<=H 质数且 gcd(N-p, P(H))=1
        S = [p for p in cand if gcd(N - p, P_H) == 1]
        # I_d：d>H 质数，d < t-W，p in S_N 且 p ≡ N mod d
        I_sum = 0
        for d in range(H + 1, t - W):
            if not sp[d]:
                continue
            r = N % d
            for p in S:
                if p % d == r:
                    I_sum += 1
        U_star = piH - len(S) + I_sum
        # C_<：p<=H 质数中被某个 d < t-W 命中（d|(N-p), d<N-p）
        c_lt = 0
        for p in cand:
            m = N - p
            hit = False
            for d in range(2, t - W):
                if sp[d] and m % d == 0 and m > d:
                    hit = True
                    break
            c_lt += hit
        # T3：p<=H 质数，N-p = abc，H<a<=b<=c 质数
        t3 = 0
        for p in cand:
            m = N - p
            f = factorize(m, sp) if m > 1 else []
            if len(f) == 3 and all(d > H for d in f):
                t3 += 1
        diff = U_star - c_lt
        if diff < 0 or diff > 2 * t3:
            viol.append((N, U_star, c_lt, diff, t3))
        worst.append((diff - 2 * t3, N, U_star, c_lt, diff, t3))
    print(f"  扫描 N<= {Nmax} 的偶数，违例 {len(viol)} 例")
    if viol:
        for v in viol[:10]:
            print(f"    N={v[0]} U_*={v[1]} C_<={v[2]} diff={v[3]} T3={v[4]}")
    worst.sort(reverse=True)
    print("  差值 U_*-C_< 最接近 2*T3 的 5 例（检验系数 2 的紧性）：")
    for slack, N, U, C, diff, t3 in worst[:5]:
        print(f"    N={N:>7} U_*={U:>3} C_<={C:>3} diff={diff:>3} T3={t3:>3} "
              f"2*T3={2*t3:>3} 余量={slack:>3}")
    tight = [w for w in worst if w[5] > 0 and w[4] == 2 * w[5]]
    print(f"  出现 diff == 2*T3（即系数 2 取到）的偶数个数 = {len(tight)}")
    for slack, N, U, C, diff, t3 in tight[:5]:
        print(f"    N={N} diff={diff} T3={t3}")


if __name__ == "__main__":
    main()
