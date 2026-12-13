import sys, json, random
from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt, log, prod

X = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
if X < 4:
    raise SystemExit("upper limit must be >= 4")
spf = list(range(X + 1))
for d in range(2, isqrt(X) + 1):
    if spf[d] == d:
        for m in range(d*d, X + 1, d):
            if spf[m] == m:
                spf[m] = d
fac = [()] * (X + 1)
for m in range(2, X + 1):
    fac[m] = (spf[m],) + fac[m // spf[m]]
primes = [m for m in range(2, X + 1) if spf[m] == m]
rank, first_bad = [], None
for N in range(4, X + 1, 2):
    t = isqrt(N)
    W = max(k for k in range(t//2 + 1) if k**3 <= t*t)
    H = min(isqrt(t), t-W-1)
    P = [p for p in primes if p <= N-2]
    cnt = {d: 0 for d in primes if d <= t}
    pair = Counter()
    A = B = multi = band = 0
    for p in P:
        m = N-p
        ds = sorted(d for d in set(fac[m]) if d <= t and d < m)
        A += len(fac[m]) == 1
        B += len(fac[m]) == 2
        assert bool(ds) == (len(fac[m]) >= 2)
        for d in ds:
            cnt[d] += 1
        pair.update(combinations(ds, 2))
        multi += len(ds) >= 2
        band += p <= H and any(d >= t-W for d in ds)
    U, I = len(P)-A, sum(cnt.values())
    star = max((sum(v for edge,v in pair.items() if d in edge) for d in cnt), default=0)
    assert star <= I-U <= sum(pair.values())
    if first_bad is None and I-sum(pair.values()) < U:
        first_bad = N
    J = (N-t*t+W*W)//(t-W)
    bound = 0 if H < 2 else sum(1 + (isqrt(H-2) if j <= 2 else
            isqrt((H-2)**2//(4*t*(j-2)))) for j in range(J+1))
    assert band <= bound
    cells, score = defaultdict(list), {}
    rng = random.Random(N)
    for x in range(2, N//2):
        v = rng.choice((-x, x))
        score[x], score[N-x] = v, -v
    score[N//2] = 0
    for x in range(2, N-1):
        cells[(x%30, int(3*(2*x-N)>N)-int(3*(2*x-N)<-N))].append(x)
    h = {c: sum(spf[x]==x for x in v) for c,v in cells.items()}
    fake = {x for c,v in cells.items() for x in sorted(v,key=score.get)[:h[c]]}
    coarse = sum(max(0,h[c]+h[((N-c[0])%30,-c[1])]-len(v)) for c,v in cells.items())
    assert sum(N-x in fake for x in fake) == coarse <= A
    norm = A*log(N)**2/(N*prod((d-1)/(d-2) for d in set(fac[N]) if d>2))
    ratio = A/(A+B) if A+B else None
    row = dict(N=N, factors=fac[N], A=A, B=B, T=A+B, ratio=ratio, norm=norm,
               filters=cnt, pairs={f"{d},{e}":v for (d,e),v in pair.items()},
               multi_rate=multi/U if U else 0, phi1=I-U, phi2=coarse, phi3=band,
               H=H, W=W, band_bound=bound, fake_A=coarse,
               fake_uncovered_by_true_filters=sum(spf[N-x]==N-x for x in fake))
    print(json.dumps(row))
    if 2*N > X:
        rank.append((norm,N,fac[N],ratio))
print(json.dumps(dict(low_normalized=sorted(rank)[:8], low_ratio=sorted(
    (r for r in rank if r[3] is not None), key=lambda r:r[3])[:8],
    first_failure_of_pair_subtraction_upper_bound=first_bad)))
