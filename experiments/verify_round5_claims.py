#!/usr/bin/env python3
"""独立验证 round5 的关键断言。

断言 R5-1（方法二加权模型反例）：
    固定 r≡3 (mod 4) 质数，加权 f_r(p)=2*1_{p mod r 是非零平方}。
    对每个 r|N，修改后的 W_r(N)=R_r(N)=0。
    依据：非零平方的乘积仍是平方，而两个非零平方之和不可能模 r 为零。

断言 R5-2（方法三 Burgess 型倒数和）：
    对每个固定 J>1，一致于所有奇质数 r<=2X，
    Σ_{z<a<=X^{1/4}, a 质数, χ_r(a)=-1} 1/a >= 1/2 - o_J(1)，其中 z=Q^2。

断言 R5-3（符号检验的计数含义）：
    当 r|N, r≡3 mod 4 时，对 a 满足 χ_r(a)=-1 及任意质数 b≠r，
    有 χ_r(N-ab) = χ_r(b)，故符号冲突消失。

用法：python3 verify_round5_claims.py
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


def is_nonzero_square(p, r, sq):
    """p mod r 是否为非零平方"""
    m = p % r
    return m != 0 and m in sq


def squares_mod(r):
    return {(x * x) % r for x in range(1, r)}


def main():
    sp = sieve(300000)

    print("=" * 70)
    print("R5-1 加权模型反例：W_r(N)=R_r(N)=0")
    print("检验：对 r|N, r≡3 mod 4，两个非零平方之和不可能模 r 为零")
    bad = 0
    tested = 0
    for r in range(3, 400):
        if not sp[r] or r % 4 != 3:
            continue
        sq = squares_mod(r)
        for x in sq:
            for y in sq:
                tested += 1
                if (x + y) % r == 0:
                    bad += 1
                    if bad <= 3:
                        print(f"  违例 r={r} x={x} y={y}")
    print(f"  检验 {tested} 对非零平方，违例 {bad} 例")
    print(f"  判定：{'成立' if bad == 0 else '失败'}（两个非零平方之和不可能 ≡0 mod r，r≡3 mod4）")

    print("\n  加权后 W_r(N) 与 R_r(N) 是否为零（具体 N）")
    for r in (7, 11, 19, 23, 31, 43):
        if not sp[r]:
            continue
        sq = squares_mod(r)
        for k in (1, 2, 3):
            N = 2 * k * r
            # W_r(N) = Σ_{p+q=N} f_r(p) f_r(q)
            W = 0
            for p in range(2, N - 1):
                q = N - p
                if sp[p] and sp[q]:
                    if is_nonzero_square(p, r, sq) and is_nonzero_square(q, r, sq):
                        W += 4
            # R_r(N) = Σ_{N-p=ab} f_r(p) f_r(a) f_r(b)
            R = 0
            for p in range(2, N - 1):
                if not sp[p]:
                    continue
                m = N - p
                if m < 4:
                    continue
                for a in range(2, isqrt(m) + 1):
                    if sp[a] and m % a == 0:
                        b = m // a
                        if b > a and sp[b]:
                            if (is_nonzero_square(p, r, sq) and
                                    is_nonzero_square(a, r, sq) and
                                    is_nonzero_square(b, r, sq)):
                                R += 8
            if W or R:
                print(f"    违例 r={r} N={N}: W_r={W} R_r={R}")
    print("  （无输出表示全部为 0，反例模型成立）")

    print("\n" + "=" * 70)
    print("R5-2 二次非剩余质数倒数和 >= 1/2 - o(1)")
    print(f"{'r':>6} {'X':>8} {'z':>6} {'上限':>7} {'Σ非剩余1/a':>12} {'判据':>8}")
    for r in (7, 11, 19, 43, 67, 103):
        if not sp[r]:
            continue
        sq = squares_mod(r)
        for X in (20000, 100000):
            Q = log(X) ** 1.5  # J=1.5
            z = int(Q * Q)
            upper = int(X ** 0.25)
            tot = 0.0
            tot_all = 0.0
            for a in range(z + 1, upper + 1):
                if sp[a]:
                    tot_all += 1.0 / a
                    if not is_nonzero_square(a, r, sq):
                        tot += 1.0 / a
            print(f"{r:>6} {X:>8} {z:>6} {upper:>7} {tot:>12.4f} "
                  f"{'>=0.5' if tot >= 0.5 else '<0.5':>8}")

    print("\n" + "=" * 70)
    print("R5-3 符号恒等式 χ_r(N-ab)=χ_r(b) 当 r|N")
    bad = 0
    for r in (7, 11, 19):
        sq = squares_mod(r)
        for k in (1, 2):
            N = 2 * k * r
            for a in range(2, 60):
                if not sp[a]:
                    continue
                for b in range(2, 60):
                    if not sp[b] or b == r:
                        continue
                    m = (N - a * b) % r
                    if m == 0:
                        continue  # χ_r(N-ab)=0，不在 ±1 断言范围内
                    # χ_r(N-ab) = χ_r(-1)χ_r(a)χ_r(b)，r≡3 mod4 时 χ_r(-1)=-1
                    if not is_nonzero_square(a, r, sq):
                        cb = 1 if is_nonzero_square(b, r, sq) else -1
                        cm = 1 if (m in sq) else -1
                        if cb != cm:
                            bad += 1
    print(f"  检验 χ_r(N-ab)=χ_r(b)（χ_r(a)=-1 时）：违例 {bad} 例")
    print(f"  判定：{'成立' if bad == 0 else '失败'}")


if __name__ == "__main__":
    main()
