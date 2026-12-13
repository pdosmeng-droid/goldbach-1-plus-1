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

## 四、本项目的原创性声明

### 可能具有原创性的结果（需进一步文献检索确认）

| 结果 | 内容 | 轮次 | 原创性评估 |
|---|---|---|---|
| 负系数恒等式 | $R(hs)=\mu(h)\log s$（条件 C1–C5） | 17 | 基于截断 Möbius 和的逐值公式，**未见文献记载**；但需系统检索 |
| 尾系数逐值公式 | $R(ps)=-\log p$、$R(p_1p_2s)=+\log s$ | 13 | 同上 |
| 共同权重密度差 | $\kappa=\frac12\log^23-\log\frac32=0.198009>0$ | 18 | 初等，原创性有限 |
| 截短 $a\le X^{5/32}$ | 使筛水平从 $3/8$ 提到 $27/64$，反转常数比较 | 7 | **技术性创新**，未见文献记载 |
| 联合正上界障碍引理 | 逐块非负上界成本 $0.06207>\Delta=0.01413$ | 9 | **方法级负面结果**，有独立价值 |
| 投影核构造 | $D=\bigotimes(e_{c_i}-e_{c'_i})$ 边际看不见而目标坐标为 1 | 17 | 概念性工具 |
| 欧拉乘积精确相消 | $W_ZC(g)=C(\rho)$ 使含小质因子组主项为零 | 14 | 技术性 |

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
