我会先固定配对的计数口径和过滤器的边界，再检验一个关键问题：即使知道每个过滤器覆盖多少、每两层重叠多少，还能不能漏掉决定性的高阶信息？实验脚本会与数学证明分开，运行结果留待执行层回传。已得到一个对单个 \(N\) 有效的局部估计：把靠近 \(\sqrt N\) 的因子写成 \(t-k\) 后，这些过滤器能击中的小质数落在少数条二次多项式上。由此可以严格限制这一段的总覆盖量；剩下要区分的是，这个上界削弱了哪些反例约束，又有哪些较小因子完全不受它控制。陈氏路线还有一个可直接判定的分支：按题目不限制半素数小因子的 \(B(N)\) 定义，不存在统一的正常数 \(\varepsilon\) 使 \(A(N)\ge\varepsilon T(N)\) 对所有充分大偶数成立。证明只需在一个二倍区间内分别计数质数配对和半素数配对；这不否定较弱的目标 \(A(N)>0\)。先给出本轮的实验交付件，便于执行层单独运行。**未在本机执行**。脚本只用 Python 3 标准库；默认上限为 2000，可用第一个命令行参数调整。标准输出为 JSON Lines，每个偶数一条，末行汇总异常样本；两两交集中未列出的项均为零。

```python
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
```**第一轮结论**
本轮得到两个可以独立验证的结论。第一，按题目对全部半素数的计数口径，**不存在**统一的 $\varepsilon>0$ 使 $A(N)\ge\varepsilon T(N)$ 对所有充分大的偶数成立。第二，对每个充分大的偶数 $N$，在一段明确的小质数区间内，靠近 $\sqrt N$ 的一整段过滤器合起来也只能覆盖占比趋于零的候选质数。第一条排除了一条研究路线；第二条给出了反例必须满足的局部结构约束。两者均不证明哥德巴赫猜想，亦不主张文献首创。

**问题与口径**
令 $P_N=\{p:p\text{ 为质数},\,2\le p\le N-2\}$，$t=\lfloor\sqrt N\rfloor$。以第一个质数 $p$ 为索引计数：$p\ne q$ 时 $p+q$ 的两个方向各计一次；$p=q$ 时计一次。对 $B(N)$，每个 $p$ 至多贡献一次。这样 $A(N)=R(N)$，并且题给的 $D=B-A$ 严格成立。本轮的具体问题是：**反例需要哪些过滤器承担覆盖，而哪些过滤器即使协同也不够用？**

**精确覆盖**
对每个质数 $d\le t$ 定义 $F_d=\{p\in P_N:d\mid N-p,\ N-p>d\}$。有不含误差项的恒等式
$$A(N)=|P_N|-\left|\bigcup_{d\le t}F_d\right|.$$
证明：合数 $m=N-p$ 有质因子 $d\le\sqrt m\le t$ 且 $d<m$；反过来，有这样的真因子便是合数。因此反例与完全覆盖等价。特别地，$N-p=d$ 不计入 $F_d$。以下过滤器下标均取质数。

设 $\pi(x;q,a)$ 计数不超过 $x$ 且模 $q$ 同余于 $a$ 的质数，则 $|F_d|=\pi(N-2d;d,N)$。若 $d\mid N$，唯一可能被覆盖的候选是 $p=d$。若 $d\nmid N$ 且 $x=N-2d>d$，Brun–Titchmarsh 不等式给出 $|F_d|\le 2x/((d-1)\log(x/d))$。对至少两个不同过滤器组成的集合 $S$，令 $Q=\prod_{d\in S}d$，则 $|\bigcap_{d\in S}F_d|=\pi(N-Q;Q,N)$：此时 $Q\mid N-p$ 已自动保证每个因子都是真因子。中国剩余定理在这里确定的是**一个同余类**，不是该类中的质数数量。

**成本一：重复覆盖**
令 $I=\sum_d|F_d|$，$U=|\bigcup_dF_d|$，定义 $\Phi_1=I-U$。反例要求 $\Phi_1=I-|P_N|$。对过滤器顶点集上的任意森林 $G$，有
$$\sum_{\{d,e\}\in E(G)}|F_d\cap F_e|\ \le\ \Phi_1\ \le\ \sum_{d<e}|F_d\cap F_e|.$$
证明：一个被 $k\ge1$ 个过滤器命中的 $p$ 对 $\Phi_1$ 贡献 $k-1$。这 $k$ 个顶点在森林中至多诱导 $k-1$ 条边，在完全图中则诱导 $\binom{k}{2}\ge k-1$ 条边。逐点求和即得。故可安全地从 $I$ 中减去最大权森林的边权来估计 $U$ 的上界，**不能**减去所有边权仍称其为上界。

严格反例检验：取 $N=108,p=3$，则 $N-p=105=3\cdot5\cdot7$，三个因子都不超过 $t$。仅此一点就使 $\sum_{d<e}|F_d\cap F_e|>\Phi_1$，因为其他点不可能抵消这个严格差。这是手算证明，不是程序观测。更一般地，精确容斥虽可恢复答案，却需要高阶交集；小模数分布估计并不自动控制这些乘积模数。经典一维线性筛的下界函数在 $s=\log D/\log z\le2$ 时为零；筛到 $z\asymp\sqrt N$，即使形式上取 $D=N$ 也仅到临界值。这说明该下界为何失效，不是说任何利用整除信息的方法都必然失效。

**成本二：同余信息强迫的配对**
将 $[2,N-2]\cap\mathbb Z$ 分成若干格，要求反射 $\rho(x)=N-x$ 将每格 $C$ 映到另一格或自身。写 $h_C=|P_N\cap C|$。定义 $\Phi_2$ 为所有保持各格计数 $h_C$ 的人工集合 $S$ 中，$|S\cap\rho(S)|$ 的最小值。这个优化问题有精确解：
$$A(N)\ \ge\ \Phi_2=\sum_C\bigl(h_C+h_{\rho(C)}-|C|\bigr)_+.$$
证明：在 $C$ 内，$S$ 和 $\rho(S)$ 分别占据 $h_C$ 和 $h_{\rho(C)}$ 个位置，故交集至少为该正部。为同时取到所有下界，在每格选最小的 $h_C$ 个整数即可：反射把对面格中最小的元素送到本格最大的元素。此证明包括自反格和中点 $N/2$。

这是对一种研究路线的严格反例。固定模数 $M$，按模 $M$ 的余数分格。每格大小为 $N/M+O(1)$，而每格质数数目至多为 $\pi(N)=o(N)$。故对所有充分大的偶数，$\Phi_2=0$：存在与真质数**各余数类计数完全相同、却没有一对和为 $N$** 的人工集合。再按固定个数、长度与 $N$ 同阶的反射对称区间分层，结论仍成立。在傅里叶语言中，这些集合甚至保留了分母整除 $M$ 的所有有理频率上的指数和。它们不必保留这些频率**附近**的值，因此上述结论既指出有限频率数据缺什么，也不否定圆法。

**成本三：近平方根覆盖**
这是本轮选定深入研究的方向。写 $N=t^2+r$，$0\le r\le2t$。取整数 $0\le W<t$、$2\le H<t-W$。定义 $\Phi_3(N;H,W)$ 为 $p\le H$ 的质数中，被至少一个 $t-W\le d\le t$ 的过滤器命中的个数。与分别估计各 $F_d$ 不同，下面直接估计它们的**并集**。

**二次约束引理。** 令 $J=\lfloor(r+W^2)/(t-W)\rfloor$。对每个满足上述条件的 $N,H,W$，有
$$\boxed{\displaystyle \Phi_3(N;H,W)\le J+1+3\sqrt H+H\sqrt{J/t}.}$$
证明：写命中的因子为 $d=t-k$，其中 $0\le k\le W$。由于 $t\equiv k\pmod{t-k}$，整数 $j=(r+k^2-p)/(t-k)$ 存在。分子大于 $-(t-k)$，故 $j\ge0$；由分子和分母的界又得 $j\le J$。因此所有命中都满足
$$p=k^2+jk+r-jt,\qquad 0\le j\le J.$$
固定 $j$。若两个可行下标相差 $u>0$，相应 $p$ 至少相差 $u^2$。故 $j=0,1,2$ 每行至多有 $1+\lfloor\sqrt{H-2}\rfloor$ 个下标。若 $j\ge3$，则在任一可行下标处，
$$(2k+j)^2=j^2+4(jt-r+p)\ge4(j-2)t.$$
从此下标增加 $u$，多项式增加 $u(2k+j)+u^2\ge2u\sqrt{(j-2)t}$。故这一行至多有 $1+(H-2)/(2\sqrt{(j-2)t})$ 个下标。对各行求和，使用 $\sum_{v=1}^{m}v^{-1/2}\le2\sqrt m$，即得所示上界。跨行重复只会使上界偏大。**引理本身只依赖整数整除、平方差和求和比较，不依赖任何质数分布假设。**

取 $H=\lfloor t^{1/2}\rfloor$、$W=\lfloor t^{2/3}\rfloor$。对充分大的 $t$，有 $J=O(t^{1/3})$，从而 $\Phi_3=O(t^{1/3})=o(\pi(H))$，最后一步用素数定理。这个上界对**每个** $N$ 成立。其意义是：即使把宽度大于 $H$ 的这整段因子都用于覆盖，它们也只能命中 $p\le H$ 中占比趋于零的一部分。若 $N$ 是反例，则至少 $\pi(H)-O(t^{1/3})$ 个这样的 $p$ 必须使 $N-p$ 具有一个**严格小于 $t-W$** 的质因子。

一个可精确检验的特例：若 $N=t^2$ 且 $W^2<t-W$，则 $J=0$，命中要求 $p=k^2$，故 $\Phi_3=0$。不能把这条零覆盖结论推广到任意平方数附近：取 $N=146=12^2+2$、$H=3,W=1$，则 $p=3$ 给出 $143=11\cdot13$，正好被 $d=11$ 命中。这两个断言均由整除直接验证。

**陈氏路线的否定结果**
对题设的 $B$，可严格证明，当 $X$ 充分大时，
$$\min_{\substack{X/2<N\le X,\;2\mid N\\T(N)>0}}\frac{A(N)}{T(N)}\ \ll\ \frac1{\log\log X}.$$
证明：该区间的 $\sum_N A(N)\le\pi(X)^2\ll X^2/\log^2X$。下估 $\sum_N B(N)$ 时，只取 $X/4<p\le X/2$ 的质数，并取奇质数 $a\le X^{1/4}$ 和 $X/(4a)<b\le X/(2a)$ 的质数。于是 $X/2<p+ab\le X$，其和为偶数，且充分大时 $b>a$，故每个 $(N,p)$ 只计一次。由素数定理，$p$ 有 $\gg X/\log X$ 种选择，每个 $a$ 对应的 $b$ 有 $\gg X/(a\log X)$ 种选择；后一估计一致成立，因为区间下端至少为 $X^{3/4}/4$。再用 $\sum_{a\le X^{1/4},\,a\ {\rm prime}}1/a\gg\log\log X$，得到 $\sum_N B(N)\gg X^2\log\log X/\log^2X$。用 $T(N)$ 加权取平均即证。这是用平均计数**证明坏比例样本存在**，不是用平均结果代替逐点正性。

因此，要求 $D\le(1-c)T$ 且 $c>0$ 固定也走不通。上述证明明确指出了原因：允许小质因子 $a$ 在许多尺度取值，累积产生了 $\log\log X$ 因子。它不排除逐点的严格不等式 $D<T$。二次约束引理可以限制小 $p$、近平方根因子这一部分半素数的贡献，却控制不了造成上述累积的小因子。

**实验与验证状态**
完整 Python 脚本已在本轮上一条消息中给出，**未在本机执行**，也未使用 Lean。脚本逐个偶数记录 $A,B,A/T$、过滤器大小、两两交集、多重命中率和三个成本，并输出归一化后最异常的样本及其分解。人工集合同时保持模 $30$ 和三个空间分区的联合计数；脚本分别检查“人工集合没有自身配对”和“真因子过滤器覆盖人工候选”，以免把这两件不同的事混为一谈。目前没有实测排名；上述反例与引理均不依赖待回传的输出。

**缺口与下一步**
令 $C_{<}(N;H,W)$ 表示在 $p\le H$ 中实际被 $d<t-W$ 命中的质数数目。反例迫使 $C_{<}\ge\pi(H)-\Phi_3$。本轮得到的是这个**必要下界**；没有得到与之矛盾的独立上界。特别是，引理的主体对整数候选也成立，因此它利用了因子之间的二次约束，却尚未充分利用候选 $p$ 的质性。直接要求在 $p\le H$ 内保证一组配对，还比原猜想更强。

下一轮最值得检验的是：对已避开一段小因子的候选，再按互补因子的比值分段，在 $N-p=(a-k)(u(a+k)+j)$ 中固定整数 $u$，推导类似的逐行上界。首要检验不是能否写出更多二次多项式，而是**对 $u$ 求和后，上界是否仍小于剩余候选数**。若求和损失吃掉全部节省，这条推广就不能推进反证。