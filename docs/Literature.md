# Literature.md — 文献来源与原创性对比

> 按外层指令第七节维护。**禁止虚构文献**。只收录实际查阅过的来源。

---

## 一、经典解析数论（真实存在，已引用）

| 定理 | 用途 | 本项目引用位置 |
|---|---|---|
| 素数定理（PNT） | 主项计算 | round3–19 |
| 算术级数素数定理（AP-PNT） | 模数主项 | round3, 4, 13, 17 |
| Siegel–Walfisz 定理 | 小模数一致分布 | round4, 11, 13, 19 |
| Bombieri–Vinogradov 定理 | 大模数平均分布（$\vartheta$ 形式） | round6, 7, 12, 15, 19 |
| Mertens 乘积定理 | 筛乘积、倒数和 | round3–19 |
| Rosser–Iwaniec 一维线性筛 | 下界/上界筛函数 $f(s),F(s)$ | round6, 7, 9, 13, 15, 19 |
| 二维上界筛基本引理 | $R_H(N)$ 上界 | round4 |
| Burgess 角色和界 | 二次非剩余倒数和 | round5 |
| Vaughan 素数指数和估计 | 次弧上确界 | round4, 12 |
| 二维组合筛基本引理 | 均衡三因子扣除 | round8 |
| Bessel 不等式、Parseval 恒等式 | 均方界 | round4, 11, 19 |
| Ramanujan 和的欧拉积 | 截短奇异级数 | round4 |
| 中国剩余定理 | 联合剩余类 | round1, 11, 17 |
| Möbius 反演、Bonferroni 不等式 | 截断 Möbius 和 | round13, 16, 17 |
| 二次 Gauss 和 | 加性傅里叶展开 | round5 |

---

## 二、陈景润定理及其定量改进（已查证）

| 结果 | 常数 | 来源 |
|---|---|---|
| 陈氏定理定量形式 | $S(N)\ge\frac{0.67\,C(N)N}{\log^2N}$ | Li–Cai《Chen's Theorem with Small Primes》（复旦学报） |
| Wu 改进（孪生素数型） | $\pi_{1,2}(x)>\frac{1.0974\,Cx}{\log^2x}$ | Cai《A remark on Chen's theorem》（IMPAN） |
| 短区间形式 | $S(N,U)\ge\frac{0.001\,C(N)U}{\log^2N}$ | Cai–Lu《Chen's theorem in short intervals》 |

其中
$$C(N)=\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}=C_2\mathfrak S(N).$$

**执行层核算**：$C_2\approx0.660162$（文献值 0.6601618）；以 $\mathfrak S(N)$ 归一化得 $c_{\rm Ch}=0.67C_2=0.442308$，Wu 改进为 $0.899C_2=0.5935$。

**用途**：round4 的常数比较 $K/3\ge(16/9)C_2=1.1736>0.899C_2$。

---

## 二（补）、OpenAI Family 007：Liouville 两点相关（2026-09-24）

**来源**：https://github.com/openai/math （Family 007）
**标题**：Ordinary two-point correlations of multiplicative functions

**主定理 1.1**：存在绝对常数 $c>0$，使对每个固定 $a_1,a_2\ge1$、$b_1,b_2\ge0$（$a_1b_2-a_2b_1\ne0$），
$$\sum_{1\le n\le X}\lambda(a_1n+b_1)\lambda(a_2n+b_2)\le C\frac{X}{(\log X)^c}.$$

**适用条件（关键）**：
- 系数**固定**，不随 $X$ 增长
- 隐含常数**不必有效**
- 只给 $O(X/\log^cX)$，**仅知 $c>0$**
- 论文 18.3 节标题为「Liouville and Möbius correlations」

**本项目评估**（round24）：**不能直接用于我们的目标**，五重障碍：
1. 对象不匹配：$\mathbf1_{\mathbb P}$ 不是 $1,\lambda,\mu$ 的线性组合（质数与三质数积同为 $(-1,-1)$）
2. 图方法恒等式不保留：$\mathbf1_{\mathbb P}(dm)=0$，而 $\lambda(dn)\lambda(d(n+h))$ 保留
3. 量词：固定系数 vs 我们的移动区间 $(\log X)^{2J}<a\le(\log X)^K$
4. 斜率：$b$ 与 $N-sb$ 斜率异号，定理要求正斜率
5. 精度：$O(X/\log^cX)$ 不蕴含 $o(X/\log^2X)$

**但有间接价值**：round24 证明 round21 的测试序列对 Liouville **不是不可见**——
$\sum\nu(b)\lambda(N-ab)=-6M\ne0$。这修正了此前「round21 反例对 Liouville 信息不可见」的可能误判。

---

## 三、算术张量几何（OpenAI Math Release，2026-11/12）

**来源**：https://github.com/openai/math

| 论文 | 日期 | 状态 |
|---|---|---|
| Euclidean geometry in the asymptotic spectrum of tensors | 2026-11-24（86 页） | 已下载，摘录见 `research/background/oai_euclidean_*.txt` |
| Arithmetic tensor geometry | 2026-12-11 | 摘要已读（PDF 未能下载，仓库稀疏检出限制） |
| Adelic comparison for tensors and Hodge filtrations | 2026-12-09 | 已下载，摘录见 `research/background/oai_adelic_*.txt` |

**核心内容**：放置张量、谱点、价格（price）、共享标签公式 $H(\Delta_S(q))=W(S)\log_2q$、谱平坦存在性、ATG 主界（$nw-o(n)$ 型）、阿代尔比较定理 A.1。

**OpenAI 自己的定位**（仓库 README 原文）：
> these manuscripts are best understood as a form of **raw research data, rather than polished academic papers**. We defer to the math community completely on matters of credit, precedence, and concurrent work.

全库约 42% 的顶层结论完成 Lean 形式化。

**本项目评估**（round17）：**不适用于当前障碍**。四方案全部失败，见 `Counterexamples.md` R10。

**执行层转录错误**：材料初版把高斯公式前因子写成 $2/\sqrt\pi$，正确为 $\sqrt{2\pi}$（原论文正确）。由 round17 的 GPT 指出，已修正。

---

## 三（补）、Runbo Li 大模数素数分布（2026-02 / 2026-11）

| 论文 | arXiv | 页数 | 关键指数 |
|---|---|---|---|
| Primes in APs to large moduli and refinements of Harman's sieve | 2602.20917 | 87 | 双线性 $9/17$、三线性 $17/32$ |
| **Primes in APs to large moduli with multilinear weights** | **2611.29075v2** | 39 | 见下表 |

**2611.29075v2 摘要的实际指数**（执行层核对）：

| 权类型 | 指数 | 数值 |
|---|---|---|
| 任意权（绝对值） | $10/19$ | 0.5263 |
| 双线性，不平衡 $q_1,q_2$ | $8/15$ | 0.5333 |
| 双线性，平衡 $q_1,q_2$ | $13/24$ | 0.5417 |
| 三线性 | $73/127$ | 0.5748 |
| 四线性 | $8693/14627$ | 0.5943 |
| 五线性 | $872/1433$ | 0.6085 |
| 极限：仅双线性 Type-II | $4/7$ | 0.5714 |
| 极限：全部 Type-II | $7/12$ | 0.5833 |
| **极限：Heath-Brown 恒等式** | **$5/8$** | **0.6250** |

改进的既有结果：Maynard $11/21$（绝对值）、Li $9/17$（双线性不平衡）、BFI–Fouvry–Baker–Harman $29/56$（双线性平衡）；$5/8$ 对应 Pascadi 的三重 well-factorable。

**与本项目的关系**（round23）：(23.7) 把问题变成素数 $t$ 对结构化模数 $ahr$ 的分布，所需指数 $0.6615\sim0.663$。**论文最高可达 $5/8=0.625$ 仍不足**，缺口 $0.0365$。

> **执行层纠错记录**：round23 的 GPT 声称三线性 $145/266$、五线性 $3614/6353$——**这两个数值不在论文中**，且 GPT 漏了论文的最高极限 $5/8$。结论方向不变，但 GPT 低估了可达上限。

---

## 四、**原创性重大更正（2026-12-14）**

### ⚠️ round17/18 的发现**不构成原创**

人类负责人提供的《Möbius 纤维归约 · 借鉴包》（来源：GitHub Discussions #8304/#8305，
整理时间 2026-12-13）包含以下内容，与本项目 round17/round18 **数值完全相同**：

| 内容 | 本项目 | 借鉴包 | 核验 |
|---|---|---|---|
| 负系数族 | $R(hs)=\mu(h)\log s$（round17） | 同一公式，同一条件 | ✅ 完全相同 |
| 密度差常数 | $\kappa=0.198009$（round18） | $\kappa=0.198009372$ | ✅ 完全相同 |
| 反例常数 | $0.004723$（round18） | $0.004723182$ | ✅ 完全相同 |
| 密度比 | （round18 未显式给出） | $1.488351$ | ✅ |
| $U=10$ 的 $h$ 穷举 | $14,15,21,35$（执行层核验） | 同一组，$\mu$ 全 $=+1$ | ✅ 完全相同 |
| $U=20$ 的 $\mu=-1$ | $h=30$（执行层核验） | 同一结论 | ✅ 完全相同 |

**执行层核验记录**（`experiments/audit_round17_18.py` 及本轮核验）：
- $U=10$：满足条件的 $h$ 恰好 $[14,15,21,35]$，$\mu$ 全为 $+1$；
- $U=20$：24 个满足条件的 $h$ 中**只有 $h=30$ 的 $\mu=-1$**；
- $s=\exp(6.50279)=667$，$\mu(30)\log 667=-6.50279$。

> **结论**：本项目 round17/18 的「负系数族」与「密度差常数」**不构成原创发现**。
> 本项目是**独立重新发现**（这本身有价值：两条独立路径得到同一结果），
> 但不得作为原创突破主张。

### 借鉴包的重要澄清（对本项目 round17 的修正）

借鉴包指出：
> 图中称「负系数族」，但 U=10 的例子全是 $\mu=+1$；真正的 $\mu=-1$ 只此 h=30 一个。
> 其「负」应来自 #8305 引理 $\mu(N-p)=-\mu((N-p)/s)$ 的**递推负号**，而非 $\mu(h)$ 本身为负。

> **这个区分若含糊，后续补偿权重差的推导会出问题。**

本项目 round17 把该族称为「负系数族」时应补充这一说明。

### 借鉴包的判死结论（决定性）

> 需要 $\sum_{b\le X,\ P^-(b)>s}\mu(b)\cdot\mathbf1_{N-sb\text{ 素}}$ 的带符号渐近，
> 主项 $G(X,s)\approx -X/(u^2\log s)<0$；**误差须 $o(X/\log^2X)$**，
> 而筛法的奇偶误差是 $O(X/\log)$ —— **差一个完整 log，parity barrier**。
>
> 因此 `E_total ≤ M/6` 在现有筛法下不可达；
> 图片的「新负系数族 $R(hs)=\mu(h)\log s$」给出的是**主项符号**，没有触及**误差项**。

具体数字：
- 二维线性筛逐对 $\lambda=16.2\sim41.1$，闭合只需 $\lambda\le1.166$，**差 14–35 倍**
- $\lambda\approx2$（奇偶因子，不可去）$\times2.66$（筛深压到 $X^{0.376}$）$\times4.61$（第二线性形式活在 $\log N$ 尺度）
- 绝对常数路线可证明地不可能：`hlayer/(M_max/6) ≈ 1.21 > 1`

### 借鉴包提供的可借鉴内容

| 内容 | 状态 |
|---|---|
| 代数归约链 | 8+6+10 条引理，Lean 4.36.0，三公理，0 sorry（**已机检闭合**） |
| 被抓到的错误 | $N-p=11^3\cdot13\cdot17=294151$（$p=294157,N=588308$），$\Omega=5$、$\mu=0$、不平方自由，可由 Bertrand 构造任意大 |
| 数值锚点 | 实测 `LHS/M` 最大仅 0.0042（额度 1/6）；无符号 `band/M` 最高 0.3803 |

**执行层核验反例**：$11^3\cdot13\cdot17=294151$ ✓；$p=294157$ 质数 ✓；$N=588308$ 偶数 ✓；
$\Omega=5$、$\mu=0$、不平方自由 ✓；$\text{minFac}=11\in(n^{1/6},n^{1/5}]=(8.16,12.41]$ ✓

### 可能仍具原创性的结果（需进一步检索确认）

| 结果 | 内容 | 轮次 | 评估 |
|---|---|---|---|
| 截短 $a\le X^{5/32}$ | 使筛水平从 $3/8$ 提到 $27/64$，反转常数比较 | 7 | 技术性创新，**未见文献记载** |
| 联合正上界障碍引理 | 逐块非负上界成本 $0.06207>\Delta=0.01413$ | 9 | 方法级负面结果 |
| 投影核构造 | $D=\bigotimes(e_{c_i}-e_{c'_i})$ | 17 | 概念性工具 |
| 欧拉乘积精确相消 | $W_ZC(g)=C(\rho)$ | 14 | 技术性 |
| 乘法大筛估计 (20.1) | 对每个 $N$ 成立，不平均 $N$ | 20 | 需检索 |
| round21 定量障碍 | 即使延伸到 $X^{2/3-\varepsilon}$ 仍漏掉 $Y/\log X$ | 21 | 需检索 |

### 明确不主张原创的

- 精确覆盖恒等式（round1）——筛法标准
- 二次约束引理（round1）——但其作为**纯整数代数**的表述可能有新意
- 比值带引理（round3）——上界筛标准应用
- 逐点下界（round6/7）——基于 Rosser–Iwaniec 与 BV，方法标准，**常数与截短策略可能新颖**
- 所有基于 PNT/Mertens/BV/Siegel–Walfisz 的估计

### 必须避免的误判

> **禁止**：把已有经典数学结果冒充原创突破。
> **禁止**：把条件性结论冒充无条件结论。
> **禁止**：虚构文献、编译结果或研究成果。

本项目的所有「原创性」标注均为**待进一步文献检索确认**的初步判断，不构成优先权主张。
