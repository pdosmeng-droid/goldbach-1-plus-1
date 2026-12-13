from math import isqrt
from itertools import combinations

N = 108
t = isqrt(N)
sp = bytearray(b"\x01") * (N + 1)
sp[0:2] = b"\x00\x00"
k = 2
while k * k <= N:
    if sp[k]:
        sp[k * k : N + 1 : k] = b"\x00" * (((N - k * k) // k) + 1)
    k += 1

P = [q for q in range(2, N - 1) if sp[q]]
F = {}
for d in range(2, t + 1):
    if sp[d]:
        F[d] = {q for q in P if q % d == N % d and (N - q) > d}

union = set().union(*F.values())
I = sum(len(v) for v in F.values())
U = len(union)
pairs = {}
for d, e in combinations(sorted(F), 2):
    c = len(F[d] & F[e])
    if c:
        pairs[(d, e)] = c

print("N=%d t=%d |P|=%d I=%d U=%d phi1=I-U=%d" % (N, t, len(P), I, U, I - U))
print("sum of all pair intersections =", sum(pairs.values()))
print("pairs:", pairs)
print("N-3 =", N - 3, "; filters hitting p=3:", [d for d in sorted(F) if 3 in F[d]])
print("claim: sum(pairs) > phi1 ->", sum(pairs.values()) > I - U)
