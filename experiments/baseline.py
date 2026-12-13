#!/usr/bin/env python3
"""基线计算模块：与 GPT 第一轮产出无关的独立实现，用于交叉核验其不等式。

定义（按任务书第三节）：
  A(N) = #{p <= N-2 : p 质数, N-p 质数}
  B(N) = #{p <= N-2 : p 质数, N-p = ab, a,b 质数（半素数按数值计数，不重复分解）}
  T(N) = A(N) + B(N)
  D(N) = B(N) - A(N) = sum_{p<=N-2, N-p 为素数或半素数} lambda(N-p)

其中 lambda(n) = (-1)^Omega(n)，素数 lambda=-1，半素数 lambda=+1。
"""
from __future__ import annotations
import sys


def sieve(n: int) -> list[bool]:
    """返回长度 n+1 的布尔表，is_prime[k] 表示 k 是否为质数。"""
    is_prime = bytearray(b"\x01") * (n + 1)
    is_prime[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if is_prime[i]:
            is_prime[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return [bool(x) for x in is_prime]


def semiprime_sieve(n: int) -> list[bool]:
    """返回长度 n+1 的布尔表，is_semi[k] 表示 k 是否恰为两个质数之积（按重数）。"""
    is_prime = sieve(n)
    is_semi = bytearray(n + 1)
    primes = [i for i in range(2, n + 1) if is_prime[i]]
    for a in primes:
        if a * a > n:
            break
        for b in primes:
            m = a * b
            if m > n:
                break
            is_semi[m] = 1
    return [bool(x) for x in is_semi]


def ab_counts(N: int, is_prime: list[bool], is_semi: list[bool]) -> tuple[int, int, int]:
    """返回 (A, B, D)。p 遍历 2..N-2 的质数，统计 N-p 为质数 / 半素数的个数。"""
    A = B = 0
    for p in range(2, N - 1):
        if not is_prime[p]:
            continue
        q = N - p
        if q < 2:
            continue
        if is_prime[q]:
            A += 1
        elif is_semi[q]:
            B += 1
    return A, B, B - A


def small_prime_filters(N: int, is_prime: list[bool]) -> dict[int, int]:
    """统计每个小质数 d <= sqrt(N) 的过滤器覆盖数：
    覆盖 = 满足 p ≡ N (mod d) 的候选质数 p（2 <= p <= N-2）。"""
    import math

    limit = int(math.isqrt(N))
    cand = [p for p in range(2, N - 1) if is_prime[p]]
    out = {}
    d = 2
    while d <= limit:
        if is_prime[d]:
            r = N % d
            out[d] = sum(1 for p in cand if p % d == r)
        d += 1
    return out


def main() -> None:
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    is_prime = sieve(Nmax)
    is_semi = semiprime_sieve(Nmax)
    print(f"{'N':>8} {'A(N)':>7} {'B(N)':>7} {'T(N)':>7} {'D(N)':>7} {'A/T':>8}")
    worst = []
    for N in range(4, Nmax + 1, 2):
        A, B, D = ab_counts(N, is_prime, is_semi)
        T = A + B
        ratio = A / T if T else float("nan")
        worst.append((ratio, N, A, B, T, D))
        print(f"{N:>8} {A:>7} {B:>7} {T:>7} {D:>7} {ratio:>8.4f}")
    print("\n== A/T 最小的 10 个偶数 ==")
    for ratio, N, A, B, T, D in sorted(worst)[:10]:
        print(f"N={N:>7} A={A:>5} B={B:>5} T={T:>5} D={D:>6} A/T={ratio:.4f}")


if __name__ == "__main__":
    main()
