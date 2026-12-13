# 第四轮研究纪要

- **日期**：2026-12-13
- **执行通道**：后台 GPT（`gpt-6.2-astra`，effort=xhigh，268.7 秒，5161 字符）
- **GPT 原始产出**：[`gpt_raw_output.md`](gpt_raw_output.md)
- **运行记录**：[`run_record.json`](run_record.json)
- **本轮唯一核心目标**：把 round3 的 $\delta$ 推进到 $1/3$，即证 $D(N)-B(N;1,N^{1/3})\ge cT(N)$

> 本目录内容是**研究草稿**，不是已发表的数学结论。

---

## 一、本轮结论

### 结论 1：独立扣除法在 $\delta=1/3$ 严格失败（负面结果）

记 $C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})$，$T(N)=\mathfrak S(N)N/\log^2N$。

**陈氏保证常数**（可用值，非最优常数断言）：
- 经典：$c_{\rm Ch}=0.67C_2$
- Wu 改进：$c_{\rm Ch}=0.899C_2$

> **必要条件**。对 round3 的一致比值带引理，
> $$K\ge\frac{16}{3}C_2,\qquad \frac K3\ge\frac{16}{9}C_2>0.899C_2.$$
> 甚至放弃一致性、只给目标带做专用上界 $B(N;1,N^{1/3})\le(\beta+o(1))T(N)$，也必须有
> $$\beta\ge 2C_2\log 2>0.899C_2.$$

**证明**：设 $0\le d<e\le1/2$，$F(v)=\log\frac{1+v}{1-v}$。求和取 $X<N\le2X$ 中的偶数，则
$$\liminf_{X\to\infty}\frac{\sum_N B(N;N^d,N^e)}{\sum_N T(N)}\ \ge\ 2C_2\bigl(F(e)-F(d)\bigr).\tag{1}$$

固定小量 $\varepsilon>0$，只数三个奇质数 $p,a,b$，使 $s=p/X$、$t=ab/X$ 满足 $s,t\ge\varepsilon$、$1<s+t\le2$，且
$$\frac{1-e}{2}+\varepsilon\le u=\frac{\log a}{\log X}\le\frac{1-d}{2}-\varepsilon.$$
此时 $N=p+ab$，且 $b/a=tX/a^2$ 严格落在所需比值带内；由唯一分解没有重计。记上述 $(s,t)$ 区域面积为 $L_\varepsilon$。固定 $a$，素数定理给出的 $(p,b)$ 数为 $(L_\varepsilon+o(1))X^2/[a(1-u)\log^2X]$，对这些 $a$ 一致（先用固定网格矩形从内外逼近该区域，矩形两边的计数尺度分别为 $X$ 和 $X/a$，二者一致趋于无穷）。再由素数定理分部求和，$\sum_a 1/[a(1-u)]$ 趋于对应区间上 $\int du/[u(1-u)]$。让 $\varepsilon\downarrow0$，面积趋于 $3/2$，积分趋于 $F(e)-F(d)$。

另一方面，$\mathfrak S(N)$ 在偶数上的均值为 $\prod_{\ell>2}(1+1/[\ell(\ell-2)])=1/C_2$（展开为平方自由除数和，对每个奇除数取整除密度 $1/d$，所得级数绝对收敛）。分部求和得 $\sum_N T(N)\sim 3X^2/(4C_2\log^2X)$，证明了 (1)。

目标带取 $d=0,e=1/3$，得 $F(e)=\log2$。一致引理则要求 $K(e-d)\ge2C_2(F(e)-F(d))$；令 $d\uparrow e=1/2$，用 $F'(1/2)=8/3$ 即得所称下界。$\square$

> **这排除的是两条独立估计的常数比较，不是对 $D-B$ 的反例。**

### 结论 2：方法二（固定小质因子直接计数）——失败

若 $N-p=ab$ 且 $a$ 很小、$ab\asymp N$，则自动有 $b/a>N^{1/3}$。但任何**预先固定的有限奇质数集 $E$** 都不够：取 $N=2k\prod_{a\in E}a$。对每个 $a\in E$，由 $a\mid N-p$ 得 $p=a$，整个子族至多贡献 $|E|$。

例如 $E=\{3,5,7\}$ 在每个 $210$ 的倍数上至多给出三个候选。

**失败定位**：小因子区间必须能够移动；这不否定直接计数本身。

### 结论 3：移动小因子区间 + 傅里叶法 —— 几乎处处版本成立

> **定理**。存在绝对常数 $c>0$，对每个固定 $A>0$，除去 $(X,2X]$ 内至多 $O_A(X/\log^AX)$ 个偶数，其余偶数均满足
> $$D(N)-B(N;1,N^{1/3})\ \ge\ c\,T(N)\log\log N.\tag{2}$$

实际上左边只数**不平衡半素数**就够，不用任何哥德巴赫配对。

**证明**：写 $e(x)=e^{2\pi ix}$，取 $Q=(\log X)^J$（$J$ 依 $A$ 选充分大）。设
$$P(\alpha)=\sum_{X/2\le p\le2X}\log p\,e(p\alpha),\quad
G(\alpha)=\sum_{\substack{Q^2<a\le X^{1/4}\\ X/4\le ab\le X/2}}\log b\,e(ab\alpha),\quad
H=\sum_{Q^2<a\le X^{1/4}}\frac1a\sim\log\log X.$$
每个乘积都满足 $b/a\ge X^{1/2}/4>(2X)^{1/3}$，且只有一种这样的分解。因此 $PG$ 的第 $N$ 个傅里叶系数只数目标留下的候选，每个权重至多 $\log^2(2X)$。

**主弧**：取 $|\alpha-h/q|\le Q/X$，$q\le Q$、$(h,q)=1$。由 Siegel–Walfisz 定理与分部求和，对任意固定 $L$：
$$P=\frac{\mu(q)}{\varphi(q)}I_1(\lambda)+O_{J,L}(X\log^{-L}X),\qquad
G=H\frac{\mu(q)}{\varphi(q)}I_2(\lambda)+O_{J,L}(X\log^{-L}X).$$
第二式是逐个 $a$ 对 $b$ 使用该定理：$a>Q$ 保证 $ha$ 与 $q$ 互素，$b\gg X^{3/4}$ 保证一致性，积分换元产生 $1/a$。分部求和损失 $O(1+Q)$，由定理中任意固定的对数节省吸收。

记 $g_N(q)=\mu^2(q)c_q(N)/\varphi(q)^2$（$c_q$ 为 Ramanujan 和）。求和积分后主弧贡献为
$$M_N=H\bigl(X/4+O(X/Q)\bigr)\sum_{q\le Q}g_N(q)+o(X).$$
完整奇异积分是 $X/4$，因为对每个 $t\in[X/4,X/2]$ 都有 $N-t\in[X/2,2X]$；截尾误差由 $|I_j(\lambda)|\ll1/|\lambda|$ 得到。主弧总测度 $O(Q^3/X)$，取 $L>3J+5$ 足以控制近似误差。

**截短奇异级数对每个偶数仍为正**：欧拉积给出 $\sum_q g_N(q)=2C_2\mathfrak S(N)$、$\sum_q|g_N(q)|\ll\mathfrak S(N)$（在 $\ell\mid N$ 处局部项为正，其余奇质数处取绝对值只引入绝对收敛乘积）。再对绝对值乘积逐质数计入 $\log q$：
$$\frac{\sum_q|g_N(q)|\log q}{\sum_q|g_N(q)|}\le O(1)+\sum_{\ell\mid N}\frac{\log\ell}{\ell-1}\ll\log\log X.$$
最后一步在 $\ell=\log X$ 分段，小质数用 Mertens 估计，大质数用 $\sum_{\ell\mid N}\log\ell\le\log N$。故 $q>Q$ 的绝对尾和为 $O(\mathfrak S(N)/J)$，取 $J$ 足够大即一致有 $M_N\gg XH\mathfrak S(N)$。

**余弧**：记贡献为 $m_N=\int_{\mathfrak m}PG\,e(-N\alpha)d\alpha$。由 Dirichlet 逼近与经典 Vaughan 素数指数和估计，$\sup_{\mathfrak m}|P|\ll(XQ^{-1/2}+X^{4/5})\log^4X$；所用逼近分母介于 $Q$ 与 $\lceil X/Q\rceil$ 之间。又由乘积唯一性 $\int_0^1|G|^2\le X\log^2X$。Bessel 不等式给出
$$\sum_N|m_N|^2\le\sup_{\mathfrak m}|P|^2\int_0^1|G|^2\ll_A X^3/\log^AX.$$
所以至多 $O_A(X/\log^AX)$ 个 $N$ 有 $|m_N|>X$。其余偶数的加权计数 $M_N+m_N\gg XH\mathfrak S(N)$，除以最大权重即得 (2)。$\square$

> 证明只用了上述经典定理与傅里叶正交性，**没有质数独立性假设**。

---

## 二、执行层验证（`experiments/verify_round4_claims.py`）

### R4-2/R4-3 常数比较

| 量 | 值 |
|---|---|
| $C_2$ | 0.660162（文献 0.6601618）✅ |
| $K\ge 16C_2/3$ | **3.5209** |
| $K/3\ge(16/9)C_2$ | **1.1736** |
| 陈氏经典 $0.67C_2$ | 0.4423 |
| 陈氏 Wu 改进 $0.899C_2$ | 0.5935 |
| $(16/9)C_2>0.899C_2$ | **True —— 独立扣除法在 $\delta=1/3$ 失败** ✅ |
| 目标带需 $\beta\ge2C_2\log2$ | **0.9152** $> 0.5935$ ✅ |

> 这与我（执行层）在 round3 结束后独立查证的陈氏常数一致：Li–Cai 论文给出 $S(N)\ge0.67C(N)N/\log^2N$，其中 $C(N)=C_2\mathfrak S(N)$，故以 $\mathfrak S(N)$ 归一化得 $c_{\rm Ch}=0.67C_2=0.4423$。

### R4-1 平均比值检验（$X=20000$）

| $(d,e)$ | $\Sigma B/\Sigma T$ 实测 | 预测下界 $2C_2(F(e)-F(d))$ | 判定 |
|---|---|---|---|
| $(0,1/3)$ | 1.0773 | 0.9152 | ✅ 满足 |
| $(0,0.25)$ | 0.7998 | 0.6745 | ✅ 满足 |
| $(0,0.5)$ | 1.6921 | 1.4505 | ✅ 满足 |
| $(0.1,0.3)$ | 0.6558 | 0.5524 | ✅ 满足 |

### R4-4 $\sum T(N)$ 主项检验

| $X$ | 实测 | 预测 $3X^2/(4C_2\log^2X)$ | 比值 |
|---|---|---|---|
| 10000 | 1225431.5 | 1339243.1 | **0.915** |
| 20000 | 4264941.5 | 4633343.0 | **0.920** |

比值稳定在 0.92 附近，符合渐近主项（有限 $X$ 下偏小属正常）。

---

## 三、尚未证明的关键引理（下一轮唯一目标）

仍是**逐点下界**：存在绝对 $c>0$，使每个充分大的偶数都有
$$D(N)-B(N;1,N^{1/3})\ge cT(N).$$

式 (2) 大幅压缩了需要处理的集合（例外集仅 $O_A(X/\log^AX)$），但对其中任何一个指定的 $N$ 都不作保证。

---

## 四、精确的失败定位

- **独立扣除法**失败在主项：即使只估目标带，也需要 $2C_2\log2<0.899C_2$，这个不等式是**假的**（0.9152 > 0.5935）。
- **移动因子法**只差一个**单侧逐点估计**：均方界不能排除某个 $N$ 上 $m_N=-M_N+o(X\mathfrak S(N))$。一个大小为 $X\log\log X$ 的孤立负系数完全符合已证均方预算。

---

## 五、下一轮方向

只在上述负偏差上重新引入质数配对。令
$$W(N)=\sum_{p+q=N}\log p\log q\qquad(p,q\text{ 质数}).$$
足够证明：当 $M_N+m_N<X\mathfrak S(N)$ 时，
$$W(N)+M_N+m_N\gg X\mathfrak S(N).$$
两项数的是互不重叠的目标候选。这把下一步限定为一个明确的问题：

> **不平衡半素数计数出现接近全部主项的负偏差时，质数配对能否补偿它？**

单独压低平衡带上界，或继续提高均方界中的固定对数幂，都不能回答这个问题。

---

## 六、声明

- 本轮所有结论均**不证明哥德巴赫猜想**，也不主张文献首创。
- 依赖的经典结果：素数定理、算术级数素数定理、Siegel–Walfisz 定理、Mertens 定理、Vaughan 素数指数和估计、Bessel 不等式、Ramanujan 和的欧拉积。
- 陈氏常数引用自 Li–Cai《Chen's Theorem with Small Primes》（$0.67C(N)$）与 Cai《A remark on Chen's theorem》（Wu 改进至 $1.0974C$ 等系列）。
- 本轮未使用 Lean 形式化验证。
