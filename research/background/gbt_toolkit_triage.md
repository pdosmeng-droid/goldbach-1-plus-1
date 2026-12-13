# 外部仓库甄别：goldbach-grh-circle-toolkit

> 人类负责人提供：https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit
> 负责人明确要求：**「里面会有很多好东西，也会有很多垃圾，你需要让 GPT 或者你进行区辩论证以后能确定使用再审慎使用」**
> 执行层整理时间：2026-12-14

---

## 一、仓库基本事实（执行层已核验）

| 项目 | 值 |
|---|---|
| 全名 | `goldbach-proofs-resources/goldbach-grh-circle-toolkit` |
| 可见性 | public |
| 描述 | Pure-Mathlib Lean 4.36.0 Farey/Sobolev & GreedyHittingSet library + fast GRH incremental dev/verification toolkit (Apache-2.0) |
| 星标 | 28 |
| 文件条目 | 2213 |
| 体积 | 7.2 MB |
| 创建 | 2026-11-30 |
| 最后推送 | 2026-12-13 |
| Lean 模块 | `lean/GoldbachCircleToolkit/` 下 **353 个 `.lean` 文件**（最大 231 KB） |
| 文档 | `docs/` 下 10 MB，含 19 条结构化障碍条目 |

### ⚠️ 版本不兼容（红线）

仓库基于 **Lean 4.36.0**，我们的环境是 **Lean 4.33.1**。

仓库自己的失败教训文档明确警告：
> **「把新版代码原样搬到旧 Mathlib，会遇到 API 与可约性差异；两份库里同名的根级定义必须改名才能同时导入」**（[F-LEAN-020]）

**结论：353 个 Lean 模块不能直接复用，只能作为「这个结论已被形式化过」的参考。**

### ⚠️ GRH 红线

仓库名与描述都带 **GRH**。README 出现 16 次「GRH」。

但 README 第 53 行明确声明：
> 全部已通过 Lean `v4.36.0` 编译与 `#print axioms` 审计，公理严格仅为 `[propext, Classical.choice, Quot.sound]`（**不依赖 GRH**）

**执行层判断**：需要区分两类内容——
- **纯 Mathlib 模块**（声称不依赖 GRH）：可能可用
- **GRH 条件结果**（如 `TwistedPrimeSumGRH`、P01/P02/P03 靶点）：**违反我们的研究原则第 2 条**（不得将 GRH 当作已知定理），只能标为 CONDITIONAL

---

## 二、19 条障碍条目（结构化数据）

来源：`docs/route_barriers_2026.json`，更新于 2026-12-03。

### blocked（14 条）

| ID | 标题 | 定量死点（摘要） |
|---|---|---|
| B01 | 粗糙整数对抽屉原理 | 线性筛在任意 $\theta<1$ 下严格失败，$\theta=1$ 时恰好 1:1 打平 |
| B02 | Chebyshev 乘积取对数拆分 | 需加权半素数上界不超过真实值 1/0.69 倍，筛法因奇偶性至少损失因子 2 |
| B03 | GPY 对称截断在单点 $N$ | 反射余项在单个目标 $N$ 上不是平方和，非负性完全失效 |
| B04 | 假定 Elliott–Halberstam 压缩 | Part II 粗糙部分本身含 $+1$ 倍 $G(N)$，与非粗糙部分对消 |
| B05 | 潘承洞双 Möbius 区域 $\mathcal Q$ | 区域 $\mathcal Q$ 平凡界约 $N(\log N)^4/16$，要求每块一致节省超 $(\log N)^{-4}$ |
| B06 | 标记/未标记拆分 | 大于块上界的素数恒无块素因子；$G(N)$ 在两侧以相同系数 1 精确对消 |
| B07 | 第三变量双 Type-II | 双重 Cauchy–Schwarz 仅控对角线；第二个素数依赖乘积 $a\cdot q$ |
| B08 | 轨道和容斥 | 容斥要求 $\sum 1/\ell<0.35$，伸缩图相消要求 $\sum 1/\ell\to\infty$，**定量互斥** |
| B09 | GRH 逐点圆法 | 余项 $O(N\log N)$，距主项**恰好差 1 个 $\log N$**；Tao 删减素数反例 |
| B10 | 模 $N$ 偶/奇特征差 | 需相关系数 $>-1/\log N$，Cauchy–Schwarz 仅给 $\ge-1$ |
| B11 | 超越 GRH 的零点猜想 | 零点对关联仅在关于 $N$ 平均时省 1 个 log |
| B12 | Green–Tao 与高阶矩 | 二元型线性部成比例，属无穷复杂度退化 |
| **B13** | **Kloosterman 分数与超 1/2 分布水平** | **见下方详述——可能直接判死我们 round23** |
| B14 | Frey 曲线/θ³/Walsh–Hadamard | 二次互反律使 $a$ 与 $N-a$ 交叉局部符号完全抵消 |

### B13 的完整表述（**最关键**）

> **标题**：Kloosterman 分数界与固定剩余类超 1/2 分布水平（BFI / Maynard / Lichtman / Pascadi）
>
> **定量死点**：
> 即便处处平方根相消也仅覆盖 $\beta+2\beta'>1$（当 $b,b'\le N^{1/3}$ 时 $(d,d')$ 对数超过解数）；
> **BFI/Maynard/Lichtman 超 1/2 水平均要求固定非零剩余类，而哥猜剩余类为随模增长的 $N$，指数退化失效。**

### C01（candidate-new）

> **余因子符号盲性推论**：在 Lichtman（arXiv:2611.28392 §6）与 OpenAI 011 框架中，Ramaré 拆分并按余因子 $q=v/a$ 取 Cauchy–Schwarz 后，**上界右侧不含 $c(q)$ 的符号**。
>
> **定量死点**：当 $k=0$ 时块乘积集退化为 $\{1\}$，双线性伸缩图消失，**故无法压至纯素数 $N=p+q$**。

### P01–P04（可证靶点）

| ID | 标题 | 状态 | 关键缺口 |
|---|---|---|---|
| P01 | GRH 下素数倍目标的反射 Liouville 相关幂次节省 | audited-ready | 乘子需 $P\ge N^\eta$，不足以供给 $N^{o(1)}$ 乘子 |
| P02 | GRH 下存在 $j\le(\log N)^c$ 使 $jN=p+p'$ | likely-provable | **无法固定 $j=1$** |
| P03 | GRH 下素数商覆盖模 $N$ 既约类 | likely-provable | 例外集 $O((\log N)^5)$ 无法排除单一类 $-1\bmod N$ |
| **P04** | **固定大偶数 $N$ 上的移位 Möbius 相消与反射二点 Chowla** | **open-route** | **大移位转移（Shift Transfer）**：移位 $h=N$ 使伸缩图行列式满足 $bmn\equiv ars\pmod N$** |

---

## 三、我们已核验的两篇关键预印本（真实存在）

### Lichtman, arXiv:2611.28392（2026-11-20，36 页）

**标题**：Improved bounds for the binary Chowla conjecture

**主结果**：
$$\sum_{n\le x}\mu(n)\mu(n+1)\ll_\epsilon\frac{x}{(\log x)^{1-\epsilon}},$$
$$\sum_{p\le x}\mu(p+2)\ll_\epsilon\frac{\pi(x)}{(\log x)^{1/2-\epsilon}}.$$

**摘要原话**：
> This improves on **OpenAI's recent bound of $x/(\log x)^c$**, where $c>0$ is a tiny absolute constant.
> ... We replace the averaged prime weights of **Lü–Wang–Wu** with an exact partition of prime intervals.

> **执行层判断**：这**改进了我们 round24 评估的 Family 007**。但它是**固定移位**（$h=1$ 或 $h=2$），不是我们需要的 $h=N$。

### Lü–Wang–Wu, arXiv:2610.20242（2026-10-14 v1 / 2026-11-19 v2）

**标题**：On the Hardy–Littlewood–Chowla conjecture

**主结果**：
$$\sum_{p\le x}\mu(p+2)=o(\pi(x)).$$

**摘要原话**：
> An old conjecture dating back at least to Hildebrand's work in 1989, asserts that the Möbius function exhibits cancellation on shifted primes... **This is also a well-known model case for the parity problem in sieve theory. In this paper, we prove this conjecture.**

> **执行层判断**：这是**奇偶性障碍的模型情形被证明**。但注意——**移位固定为 2**，而我们需要的是移位 $h=N$ 随 $N$ 增长。

---

## 四、垃圾值清单（`docs/JUNK_VALUES.md`）

仓库列出的 Mathlib 垃圾值约定：

| 构造 | 垃圾值 |
|---|---|
| 发散 `∑' n, f n` | 0 |
| 不可积 `∫ x, f x` | 0 |
| `deriv f x`（不可微） | 0 |
| `Real.log 0`、`Real.sqrt (-1)` | 0 |
| `(3-5 : ℕ)`、`(7/0 : ℕ)` | 0 |
| `riemannZeta 1` | $(\gamma-\log4\pi)/2\approx-0.98$ |
| `ContDiff ℝ ⊤ f` | **在当前 Mathlib 表示实解析**，实解析又紧支则恒为零 |

**执行层已核验我们的 7 个 Lean 文件**：
- 无 `ContDiff ⊤`、无 `riemannZeta`、无 `tsum`/`sSup`/`∫`、无 `MOD 0`、无空指标集求和
- import 仅：`Parity`、`ExpDeriv`、`Log.Basic`、`Factorization.Basic`、`Prime.Basic`、`Tactic`
- **结论：未踩任何垃圾值陷阱 ✅**

---

## 五、失败教训清单（`docs/FAILED_ROUTE_LESSONS.md`）

三条总经验：

1. **反例和壁垒都有适用范围**。奇偶障碍也是如此：粗糙度恰为零、权的阶数固定时，奇偶消去论证成立；但**不能由这个端点推出"对每个 $\varepsilon>0$ 都排除 $X^\varepsilon$"**，因为粗糙度为正时，所用光滑权的阶数可以随所求指数变化（[F-EXP-012]）。

2. **台账里查不到，不等于没人试过**。台账两次记录了协调者只搜台账、就误判某类方法"从未尝试"（[F-TF-002]、[F-GRH-002]）。

3. **引用已发表的定理，要把它的假设与归一化一起照搬**。台账记录过把一个 Kloosterman 分数定理的乘子读错（[F-EXP-116]）。

> **第 1 条对我们尤其重要**：我们 round8 的「任何单因子权：$81/170>\log(49/32)$」与 round9 的「逐块非负上界成本 $0.06207>\Delta$」都是**在特定参数与权类下**的壁垒，**不能外推为「对一切 $\varepsilon$ 都不可能」**。

---

## 六、执行层初步甄别（待 GPT 复核）

### 可能直接改变我们判断的三条

| 条目 | 与我们的关系 | 初步判断 |
|---|---|---|
| **B13** | round23 需要模数 $ahr\asymp X^{0.2205}$ 相对 $t\asymp X^{1/3}$ 的分布指数 **0.6615**；B13 说超 1/2 水平**均要求固定非零剩余类**，而我们的剩余类是随模增长的 $N$ | **若成立，可能直接判死 round23 的路线** |
| **Lichtman / Lü–Wang–Wu** | 借鉴包判死结论说「需要 $\sum\mu(b)\mathbf1_{N-sb\text{ 素}}$ 的带符号渐近，筛法给不了」；而这两篇声称**证明了模型情形** | **需严格核对移位是否固定**：他们的是 $h=2$，我们要的是 $h=N$ |
| **P04 大移位转移** | 与 round23 的 $ah\,s+pq\,t=N$ 结构高度相似：P04 说移位 $h=N$ 使行列式满足 $bmn\equiv ars\pmod N$，需模 $N$ Kloosterman 和 | **可能就是我们的缺口，需核对是否同一问题** |

### 明确不能用的

1. **353 个 Lean 模块**——版本 4.36.0 vs 我们的 4.33.1，仓库自己警告 API 与可约性差异
2. **所有 GRH 条件结果**——违反研究原则第 2 条，只能标 CONDITIONAL
3. **P01/P02/P03**——都是 GRH 下的结果，且 P02 明确「无法固定 $j=1$」，P03「例外集无法排除单一类 $-1\bmod N$」

### 明确有价值的（与数学内容无关）

1. **垃圾值清单**——我们已核验未踩坑，但可作为后续形式化的检查表
2. **失败教训三条**——尤其第 1 条（壁垒有适用范围）
3. **19 条障碍条目**——可与我们 17 条 REFUTED 交叉核对

---

## 七、给 GPT 的评估任务

见 `research/run_round25.py` 的任务书。核心问题：

1. **B13 是否判死 round23 的 $0.6615$ 路线？** 我们的剩余类是否确实"随模增长"？
2. **Lichtman/Lü–Wang–Wu 的移位固定性** 是否使它们无法用于 $h=N$？
3. **P04 与 round23 的 $ah\,s+pq\,t=N$** 是否同一问题？
4. 19 条障碍中**哪些已覆盖我们 17 条 REFUTED**？哪些我们还没发现？
5. 哪些内容**不应采用**（GRH 红线、版本不兼容、未经核验的候选推论）？

---

## 八、执行层的诚实提醒

> 这个仓库自称「通用纯 Mathlib 定理库 + GRH 增量开发工具包」。
>
> 但它的核心文档 `PARITY_BARRIERS_AND_2026_ROUTES.md` 明确写着：
>
> **「本模块并未形式化 Lichtman 或 Lü–Wang–Wu 中的解析 Type II 双线性色散估计、主次弧积分界，亦未形式化移位素数或 $N=p+a\cdot q$ 候选渐近定理本身。Agent 在调用本模块时，切勿误认为破奇偶所需的 Type II 核心估计已在 Lean 中证毕。」**
>
> 综述来源是「2026 年 12 月 3 日在 AI4S 哥德巴赫维护协作群内流转的**未署名综述手稿**」。
>
> **所以：这个仓库的价值主要在「排雷」（告诉我们哪些路已死），不在「供弹」（可直接用的证明）。**
