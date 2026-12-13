#!/usr/bin/env python3
"""独立检验 GPT 第一轮的两条渐近断言在大 N 下的表现。

(A) Φ2 否定结论：固定模数 M 与固定分层时，Φ2 = Σ_C (h_C + h_ρ(C) - |C|)_+
    对充分大的偶数为 0（因为 |C| ≈ N/M ≫ π(N) = o(N)）。
(B) Φ3 渐近：取 H=⌊t^{1/2}⌋, W=⌊t^{2/3}⌋（t=⌊√N⌋）时 Φ3 = O(t^{1/3}) = o(π(H))。

用法：python3 verify_asymptotics.py
"""
from __future__ import annotations
from math import isqrt, log


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
        i += 1
    return s


def phi2(N, sp, M=30, zones=3):
    """与 GPT 脚本同口径：格 = (x mod M, 三段空间分区)，ρ(x)=N-x。"""
    cells = {}
    for x in range(2, N - 1):
        key = (x % M, int(zones * (2 * x - N) > N) - int(zones * (2 * x - N) < -N))
        cells.setdefault(key, []).append(x)
    h = {c: sum(1 for x in v if sp[x]) for c, v in cells.items()}
    total = 0
    for c, v in cells.items():
        rc = ((N - c[0]) % M, -c[1])
        total += max(0, h[c] + h.get(rc, 0) - len(v))
    return total


def phi3(N, sp):
    t = isqrt(N)
    H = isqrt(t)
    W = max(1, int(t ** (2 / 3)))
    if not (2 <= H < t - W):
        return None
    r = N - t * t
    J = (r + W * W) // (t - W)
    band = 0
    for p in range(2, H + 1):
        if not sp[p]:
            continue
        m = N - p
        for d in range(max(2, t - W), t + 1):
            if sp[d] and m % d == 0 and m > d:
                band += 1
                break
    bound = J + 1 + 3 * (H ** 0.5) + H * ((J / t) ** 0.5)
    piH = sum(1 for x in range(2, H + 1) if sp[x])
    return dict(N=N, t=t, H=H, W=W, J=J, phi3=band, bound=bound, piH=piH)


def main():
    # (A) Φ2：M=30、三分区
    print("== (A) Φ2 是否随 N 归零（M=30, 三分区）==")
    print(f"{'N':>9} {'Φ2':>7} {'A(N)':>7} {'Φ2/A':>8} {'π(N)':>8} {'N/(M*3)':>9}")
    for N in (400, 2000, 10000, 50000, 200000, 1000000):
        sp = primes_upto(N)
        A = sum(1 for p in range(2, N - 1) if sp[p] and sp[N - p])
        p2 = phi2(N, sp)
        piN = sum(1 for x in range(2, N + 1) if sp[x])
        print(f"{N:>9} {p2:>7} {A:>7} {p2/A:>8.4f} {piN:>8} {N//90:>9}")

    # (B) Φ3：H=⌊t^{1/2}⌋, W=⌊t^{2/3}⌋
    print("\n== (B) Φ3 与上界、π(H) 的对比 ==")
    print(f"{'N':>9} {'t':>5} {'H':>5} {'W':>5} {'J':>5} {'Φ3':>5} {'上界':>8} {'π(H)':>7} {'Φ3/π(H)':>9}")
    for N in (10**4, 10**5, 10**6, 10**7):
        sp = primes_upto(N)
        res = phi3(N, sp)
        if res:
            ratio = res["phi3"] / res["piH"] if res["piH"] else float("nan")
            print(f"{N:>9} {res['t']:>5} {res['H']:>5} {res['W']:>5} {res['J']:>5} "
                  f"{res['phi3']:>5} {res['bound']:>8.2f} {res['piH']:>7} {ratio:>9.4f}")


if __name__ == "__main__":
    main()
