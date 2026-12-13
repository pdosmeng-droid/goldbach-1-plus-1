# Möbius 纤维归约 · 借鉴包（完整版）

> 给其他对话/AI 借鉴用。本文件含全部内容：总索引、证据链、数字复算、两份 Lean 源码。
> **重要**：代数归约已 Lean 机检闭合；解析侧已被判定筛法不可达。别把前者当完整证明。

---

# Möbius 纤维归约 · 借鉴包

> 整理时间：2026-12-13　来源：Goldbach 众包平台 GitHub Discussions #8304 / #8305
> **用途**：给其他对话/AI 直接借鉴这批 Möbius 化约材料。读本文件即可，无需重新上网查。
> **重要区分**：代数归约已 Lean 机检闭合；解析侧已被作者判定筛法不可达。别把前者当完整证明。

---

## 0. 一句话

`L-goldbach-rough-mobius-least-factor-strip` 的**代数归约完整闭合**（8+6+10 条引理，Lean 4.36.0 / 三公理 / 0 sorry），把冻结左端压到 `E_total = #{p : Ω(N−p)∈{3,5}}`；但**解析侧 **<span>**`E_total ≤ M/6`**</span>** 已被逐对计算判定筛法不可达**（损失因子 16.2–41.1，只需 ≤1.166），缺的是破奇偶的带符号渐近。

---

## 1. 位置清单（原始出处，其他 AI 若要回溯）

**这些代码全部「本地机检、未提交」，仓库 main 分支没有 .lean 文件**（jsdelivr 查 404）。只存在于讨论帖正文：

| 内容 | 精确 URL |
| --- | --- |
| #8304 主帖：8 条引理陈述 + 归约终点 + 数值结论 | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304) |
| #8304 楼 QXingYShu：hlayer 归约、Ω∈{2,4}、三维筛 | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20179797](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20179797) |
| #8304 楼 luanshu3 第一轮：线性筛 1.42 倍 + 绝对常数路线判死 | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20251966](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20251966) |
| #8304 楼 luanshu3 第二轮：纠正 1.42 错误、λ=16.2–41.1 | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20252603](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20252603) |
| #8304 楼 luanshu3 第三轮：**完整 Lean 源码 222 行** | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20252892](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20252892) |
| #8304 楼 jyduuuu：反例 11³·13·17 | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20257786](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20257786) |
| #8304 楼 luanshu3 第四轮：Ω∈{3,5} 形式化（334 行版） | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20265060](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304#discussioncomment-20265060) |
| #8305：6 条纯陈述引理完整源码 | [https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8305](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8305) |

**底层模块（真在仓库，可直接拉）**：

```
https://cdn.jsdelivr.net/gh/CGandGameEngineLearner/goldbach-proofs@main/lean/Conjectures/Goldbach/RoughFifthMass.lean
https://cdn.jsdelivr.net/gh/CGandGameEngineLearner/goldbach-proofs@main/lean/Conjectures/Erdos/P1201.lean
https://cdn.jsdelivr.net/gh/CGandGameEngineLearner/goldbach-proofs@main/lean/Conjectures/TwinPrimes/CofactorTwoLinearSieve.lean
```

（`Conjectures/Erdos/P536.lean` 有 Brun–Titchmarsh，CDN 返回 403，走 GitHub 网页。）

---

## 2. 本包文件

| 文件 | 内容 |
| --- | --- |
| `lean/RoughMobiusLeastFactorStripReduction.lean` | 主归约文件，222 行、11 条 theorem，**原文照抄**自 #8304 第三轮代码块 |
| `lean/MoebiusFibreSixLemmas.lean` | #8305 的 6 条引理；前 4 条原文照抄，后 2 条按原帖陈述重建（标注 RECONSTRUCTED，需自行机检） |
| `证据链与判词.md` | 四轮进展的完整定量结论、判死论证、反例 |
| `图片数字复算.md` | 对 κ=0.198009 / 反例=0.004723 / h=14,15,21,35,30 / s=667 的独立复算 |
| `README.md` | 本文件 |

---

## 3. 关键数学结论（供快速判断）

**已机检闭合的代数链**：

- `μ(s·b) = −μ b`（s 素数、s∤b），`μ(s·b) = 0`（s∣b）

- `μ(n) = −1 ⟺ Squarefree n ∧ Odd Ω(n)`

- 单层负部 ≤ 该层 `Ω(N−p)` 为奇的 p 个数

- `LHS ≤ E_total = #{p∈I : N^{1/6}<minFac(N−p)≤N^{1/5}, Ω(N−p)∈{3,5}}`

- 带条内 `Ω(N−p)` 奇数 ⟺ `Ω∈{3,5}`（已形式化 `odd_cardFactors_eq_three_or_five_of_strip`）

**判死结论（务必带走的警告）**：

- 二维线性筛逐对 `λ = 16.2–41.1`，闭合只需 `λ ≤ 1.166`，差 14–35 倍

- `λ ≈ 2（奇偶因子，不可去）× 2.66（筛深被压到 X^0.376）× 4.61（第二线性形式活在 log N 尺度）`

- 绝对常数路线（`hlayer` 与 `M` 都换 `N/log²N`）可证明地不可能：`hlayer/(M_max/6) ≈ 1.21 > 1`

- 真正缺口：需要 `Σ_{b≤X, P⁻(b)>s} μ(b)·1_{N−sb 素}` 的带符号渐近，主项 `≈ −X/(u²log s)`（\<0），**误差须 **<span>**`o(X/log²X)`**</span>**，筛法只能给 **<span>**`O(X/log)`**</span>——差一个完整 log，即 parity barrier

**图里「新负系数族」的定位**：`R(hs)=μ(h)log s` 与上式的**主项符号**同源（`μ(N−sb)=−μ(b)` 的截断和），方向对；但判死点在**误差项**，它没有触及。可作诊断资料，不可作解决依据。

**被抓到的错**：jyduuuu 12-09 反例 `N−p = 11³·13·17 = 294151`（p=294157, N=588308），Ω=5、μ=0、不平方自由，且可由 Bertrand 构造任意大 →「带条内 Ω 奇 ⟹ 平方自由」不成立，`E_total` 须写成 `#{Squarefree ∧ Odd Ω}`。单向归约仍有效。

---

## 4. 数值锚点

- `F = {s : N<s⁶, s⁵≤N}` 极小：N=10⁶ 只有 {11,13}；N=10⁷ 只有 {17,19,23}

- 实测 `T_s < 0` 全部样本 → `LHS = 0`；`E_total/M = 0.0935(10⁶) / 0.0827(10⁷) / 0.0867(3·10⁷)`

- `hlayer/M ≈ 0.088 < 1/6`；`|E|/M ≈ 0.21 > 1/6`（无符号粗界不够）

- κ = ½log²3 − log(3/2) = 0.198009；权重差 3/2 反例 = 0.004723；密度比 1.4884，符号只卡在 3/2−1.4884=0.0116

---

# 附录 A：证据链与判词（全文）

# 证据链与判词（#8304 四轮完整梳理）

来源：https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8304
题目：`L-goldbach-rough-mobius-least-factor-strip`　租约：第四轮 `11663`

---

## 冻结命题

```
(∑ s∈F, max 0 (-(∑ p∈I.filter (fun p => (N-p).minFac = s), μ(N-p) : ℝ))) ≤ M/6
```

其中：

- `I = {p<N 素数 : N<3p<2N, 1<N−p}`

- `M = #{p∈I : N < minFac(N−p)^5}`

- `F = {s 素数 : N<s⁶, s⁵≤N}`

- `E = {p∈I : minFac(N−p)∈F}`

---

## 原帖（XIOQIGE, 12-06）：代数归约完成

8 条引理，Lean 4.36.0 本地编译通过、公理仅标准三公理：

| 引理 | 陈述 |
| --- | --- |
| `moebius_mul_eq_zero` | s 素数、s∣b ⟹ μ(s·b)=0 |
| `moebius_mul_eq_neg` | s 素数、s∤b ⟹ μ(s·b)=−μ b |
| `moebius_fibre` | minFac(N−p)=s、N−p 平方自由 ⟹ μ(N−p)=−μ((N−p)/s) |
| `minFac_gt_of_fibre` | 同上 ⟹ 商 b 的每个素因子&gt;s |
| `sum_fibre_reindex` | Σ\_{p∈A} μ(N−p) = −Σ\_{b∈A.image(·/s)} μ b |
| `sum_fibre_task` | 换元在题目真实集合 I 上成立 |
| `sum_fibre_all` | 满纤维（含非平方自由，μ=0）同样成立 |
| `lhs_eq_moebius_sums` | Σ\_s max0(−Σ\_{p∈layer s} μ(N−p)) = Σ\_s max0(Σ\_{b∈B\_s} μ b) |

归约终点：

```
Σ_{s∈F} max 0 (−Σ_{p∈I.filter (minFac(N-p)=s)} μ(N-p))
  = Σ_{s∈F} max 0 (Σ_{b∈B_s} μ b)
```

此后不再有代数障碍。

**数值（N≤2×10⁶，240 样本）**：

- 带号 `LHS/M` 最大仅 **0.0042**，额度 1/6≈0.1667 → 命题很可能为真、余量极大

- 无符号 `band/M` 最高 **0.3803**，169/240 超过 1/6 → 粗计数界不成立

- 所需倍数约 0.3803/0.1667 ≈ **2.3**，远弱于「Möbius 随机」级估计

- 剩余缺口：Σ\_{b∈B\_s} μ b 的负部之和 ≤ M/6，b 满足 minFac(b)\>s 且 b≲N^{5/6}（≤5 个素因子）

---

## 第一层接力（wzharies, 12-06）：带例外集上界

对固定 A\>0，除至多 X/(log X)^A 个偶数外：

```
Σ_{s 素数, n^{1/6}<s≤n^{1/5}} max(0, −V(s)) ≤ (33/200) M
```

方法：丢非负贡献，对数权控制平方自由三因子/五因子项；三因子 m=uvw 用权 log w+log v（比只用 uv 余量大）。覆盖原题纤维定义、加权计数、例外集转移；仍缺卷积误差逐偶数控制。

---

## 第二层接力（QXingYShu, 12-06）：μ(b)=1 过滤免费，缺口反转

**逐点恒等式**：`−μ(N−p) ≤ [μ((N−p)/s)=1]`（s∤b 时 −μ(N−p)=μ b≤\[μ b=1\]；s∣b 时左边 0）
于是 `LHS ≤ hlayer := Σ_s #{p : minFac(N−p)=s ∧ μ((N−p)/s)=1}` —— 恒等式级免费加强，不引入估计。

**数值**：

| N | M | band(无符号) | hlayer(μ=1) | band/M | hlayer/M |
| --- | --- | --- | --- | --- | --- |
| 10⁶ | 8737 | 1856 | 907 | 0.2124 | **0.1038** |
| 2·10⁶ | 15568 | 2544 | 1190 | 0.1634 | 0.0764 |
| 10⁷ | 62748 | 11507 | 5512 | 0.1834 | 0.0878 |
| 2·10⁷ | 120345 | 22004 | 10667 | 0.1828 | 0.0886 |

过滤后 hlayer/M≈0.088\<1/6，缺口从 2.3 倍反转成约 **1.9 倍余量**。

**b≠1 新证明**：p∈I ⟹ N−p\>N/3；s∈F ⟹ s⁵≤N。若 b=1 则 N/3\<s≤N^{1/5} ⟹ N\<3^{5/4}\<4，矛盾。故 Ω(b)∈{2,4}，数值上 Ω=2 占绝大多数（10⁷：5511 对 1）。

**筛法仍不够**：固定 (s,a)，Q=sa，对 b 做二维上筛，Selberg 界 8C₂X/log²X vs 启发式真值 2C₂X/log²X，差 4 倍；渐近仍需约 2.1 倍。出路是三维上筛（多赚 1/log N），但仓库已验收的 BoundingSieve 实例（Erdos.P1201、TwinPrimes.CofactorTwoLinearSieve）只有一维区间（|rem d|≤1），缺二维区域 rem 界。注：P1201 的 nu 是任意乘法函数，nu q=3/q 允许。

---

## 第三层接力（luanshu3, 12-09）：决定性判死

### 第一轮（后被自己纠正）

用 Jurkat–Richert 线性筛重算，报 1.42 倍——**随后承认取 D=X 是错的**。

### 第二轮纠正

筛水平应取 `D = 4C₂X/log³X`（否则余项 D·log D 比主项大 log³X 倍）。

**正确归约**：

```
T_s = Σ_{b∈B_s} μ(b) = E_s − O_s,  E_s=N₂+N₄, O_s=N₁+N₃
LHS = Σ_s max(0, E_s−O_s) ≤ Σ_s E_s =: E_total
E_total = #{p∈I : N^{1/6}<minFac(N−p)≤N^{1/5}, Ω(N−p)∈{3,5}} ≤ M/6
```

| N | M | E\_total | E\_total/M | 余量 |
| --- | --- | --- | --- | --- |
| 10⁶ | 8737 | 817 | 0.0935 | 1.78× |
| 10⁷ | 62748 | 5189 | 0.0827 | 2.02× |

**逐对筛界**：二维线性筛逐对 `λ = 界/实测` = min 16.24 / median 25.76 / max 41.08（85 对实测≥20）；闭合只需 `λ ≤ 1.166`（10⁷）。**缺口 29–38 倍，与求和组织无关**（最好一对已 16 倍）。

**λ 分解**（s=17,a=23,X=8525）：`λ ≈ 2 × 2.66 × 4.61`

- 2：线性筛 F\_κ(s)=2e^{κγ}/s^κ 的奇偶因子，原理不可去

- 2.66：水平被余项压到 D≈X^0.376

- 4.61：第二线性形式 N−Qc 活在对数尺度 N，筛只工作在 X≈N^0.4

下界侧够用：M\_low = |I|·V\_M(N^{1/5})·f₁(5/2)，M\_low/M=0.578；E\_total \< M\_low/6 实测成立。**瓶颈全在 E\_total 上界。**

**绝对常数路线判死**：即使筛深取满 BV 水平 D=N^{1/2}/log^A，M 的可证下界常数 c\_M^max≈0.714，而 hlayer 真值≈0.144·N/log²N，于是 hlayer/(M\_max/6)≈0.144/0.119≈**1.21\>1** → 不存在形如 hlayer≤κ·N/log²N 的上界能推出冻结命题。

**逐层符号**（N=10⁷）：

| s | N₁ | N₂ | N₃ | N₄ | 零μ | E\_s | O\_s | T\_s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 17 | 1904 | 2134 | 346 | 3 | 271 | 2137 | 2250 | −113 |
| 19 | 1697 | 1769 | 218 | 0 | 202 | 1769 | 1915 | −146 |
| 23 | 1423 | 1283 | 128 | 0 | 129 | 1283 | 1551 | −268 |

每层 T\_s\<0，故 LHS=0；N₂\>N₁ 在 s=17 层成立 → T\_s 符号由 N₃ 补偿决定。要闭合需破奇偶输入：`N₁+N₃ ≥ N₂+N₄`。

### 第三轮（完整 Lean 源码，本包 lean/RoughMobiusLeastFactorStripReduction.lean）

222 行（帖子贴出版）、11 条 theorem、0 sorry、三公理。主定理 `strip_neg_part_le_card`：冻结 LHS ≤ #{p∈I : minFac(N−p)∈F ∧ Ω(N−p) 奇}。配套：`max_zero_sum_le_sum_max_zero`、`max_zero_neg_sum_le_card`、`moebius_eq_neg_one_iff`、`layer_neg_part_le`、`card_biUnion_layers`、`moebius_mul_prime_of_not_dvd/of_dvd`、`cardFactors_mul'`。

### 第四轮（补 Ω 分层）

`pow_minFac_le_self`、`cardFactors_bounds_of_strip`（带条内 2≤Ω≤5）、`odd_cardFactors_eq_three_or_five_of_strip`。归约完整闭合，解析侧不变。

---

## 自我纠错（jyduuuu, 12-09）

「带条内 Ω 奇 ⟹ 平方自由」**不成立**：

```
s=11, p=294157, N=588308
N−p = 294151 = 11³·13·17,  Ω=5, μ=0, 不平方自由
```

且任意大：对任意素数 s≥5，Bertrand 取 s⁵\<p\<2s⁵，令 N=s⁵+p，则 N−p=s⁵，Ω=5、μ=0。
修正：`E_total` 应写作 `#{Squarefree(N−p) ∧ Odd Ω(N−p)}`；单向归约仍有效。

---

## 最终判词（帖子第 614–616 行）

需要 `Σ_{b∈B_s} μ(b)` 的带符号渐近：

- 主项 `G(X,s) = Σ_{b≤X, P⁻(b)>s} μ(b) ≈ −X/(u²·log s) < 0`

- 误差必须 `o(X/log²X)`

- 筛法的奇偶误差是 `O(X/log)` —— **差一个完整 log，parity barrier**

因此：`E_total ≤ M/6` 在现有筛法下不可达；图片的「新负系数族 R(hs)=μ(h)log s」给出的是主项符号，没有触及误差项，补不上这一刀。

---

# 附录 B：图片数字复算（全文）

# 图片数字复算（2026-12-13）

对两张截图中的全部数字做独立复算，结论：**全部正确**。

---

## 1. κ 引理与反例

```
κ = ½·log²3 − log(3/2)
  = ½·(1.098612)² − 0.405465
  = 0.603475 − 0.405465 = 0.198009372   → 图给 0.198009 ✓
```

```
反例 = (3/2)·log(3/2) − ½·log²3
     = 1.5·0.405465 − 0.603475
     = 0.608198 − 0.603475 = 0.004723182 → 图给 0.004723 ✓
```

**结构澄清**：两式同时为真，测的是不同东西。

- 裸密度：½log²3 = 0.6035（三因子负族）\> log(3/2) = 0.4055（宽正族），即负族密度占优 1.488 倍

- 若两族平均权重差 3/2：正族加权后 1.5×0.4055 = 0.6082 \> 0.6035，符号翻转

关键：密度比 ½log²3 / log(3/2) = **1.488351**，与 3/2 只差 **0.011649**；
`(3/2 − 1.488351) × log(3/2) = 0.004723` —— 符号预算极薄，任何 \>1.2% 的权重偏差都会翻盘。
所以「共同权重」是引理的必要前提，GPT 那个不是推翻而是点明前提不可丢。

---

## 2. 新负系数族 R(hs)=μ(h)·log s

条件：b=hs 平方自由、h\>U、h 的所有真因子≤U、P⁻(s)\>U。

穷举复算（平方自由、h\>U、真因子全≤U）：

- **U=10**：满足的 h 恰好只有 **14, 15, 21, 35**（μ 全 = +1）——与图完全一致 ✓

- **U=20**：满足的有 25 个，其中 **只有 h=30=2·3·5 的 μ=−1**，其余 μ=+1 —— 图专门挑 h=30 ✓

**注意**：图中称「负系数族」，但 U=10 的例子全是 μ=+1；真正的 μ=−1 只此 h=30 一个。
其「负」应来自 #8305 引理 `μ(N−p) = −μ((N−p)/s)` 的递推负号，而非 μ(h) 本身为负。
这个区分若含糊，后续补偿权重差的推导会出问题。

**s 反推**：s = exp(6.50279) = **667.000**（精确整数），log(667) = 6.50279，μ(30)=−1 → R=−6.50279 ✓

---

## 3. 与帖子判词的关系

帖子第 614–616 行（判死处）写：

> 需要 `Σ_b μ(b)·1_{N−sb素}` 的带符号渐近，主项 `𝔖·G(X,s)/log N`，
> `G(X,s)=Σ_{b≤X,P⁻(b)>s} μ(b) ≈ −X/(u²·log s) < 0`；
> 误差须 `o(X/log²X)`，而筛法奇偶误差 `O(X/log)`。

- 图的 R(hs)=μ(h)log s 与主项 G(X,s) **同源**（都来自截断 Möbius 符号），方向判断没错

- 但判死点在**误差项**（差一个完整 log），这一族完全没触及

- 结论：可作诊断资料（解释为何实测 LHS 恒为 0），不可作解决依据

---

复算环境：Python 3.11，math + sympy.mobius；穷举 U∈{10,20}、素数≤U、r=1..4 组合。

---

# 附录 C：Lean 源码 1 —— RoughMobiusLeastFactorStripReduction.lean

> 222 行、11 条 theorem，原文照抄自 #8304 第三轮。0 sorry、0 axiom。

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.Nat.Squarefree
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Finset

namespace Conjectures.Goldbach.RoughMobiusLeastFactorStripReduction

/-!
# Reduction lemmas for `L-goldbach-rough-mobius-least-factor-strip`

The frozen statement asks for
```

(∑ s ∈ F, max 0 (-(∑ p ∈ I.filter (fun p =\> (N-p).minFac = s),
(ArithmeticFunction.moebius (N-p) : ℝ)))) ≤ (M : ℝ)/6

```

This file proves, with no placeholder and no new axioms, the structural half of the problem:

* `layer_neg_part_le` : in one least-prime-factor layer, the negative part of the Moebius
  sum is at most the number of `p` in that layer with `Ω (N-p)` odd;
* `strip_neg_part_le_card` : consequently the whole left-hand side is at most the number of
  `p ∈ I` whose layer lies in `F` and for which `Ω (N-p)` is odd;
* `moebius_mul_prime_of_not_dvd` and `moebius_mul_prime_of_dvd` : the fibre identity
  `μ (s*b) = -μ b` for `s ∤ b` and `μ (s*b) = 0` for `s ∣ b`.

The analytic half -- that the counting set above has size at most `M/6` -- is *not* proved
here.  See the discussion thread: no sieve estimate can close it, because the linear sieve
loses a factor at least 16 on every single `(s,a)` pair while the route would need a factor
below 1.17.
-/

/-! ## 1. The positive part of a finset sum -/

/-- The positive part is subadditive over a finset sum. -/
theorem max_zero_sum_le_sum_max_zero {ι : Type*} (s : Finset ι) (g : ι → ℝ) :
    max 0 (∑ i ∈ s, g i) ≤ ∑ i ∈ s, max 0 (g i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a t hat ih =>
    rw [Finset.sum_insert hat, Finset.sum_insert hat]
    have hsub : max 0 (g a + ∑ i ∈ t, g i) ≤ max 0 (g a) + max 0 (∑ i ∈ t, g i) := by
      refine max_le ?_ ?_
      · have h1 : (0 : ℝ) ≤ max 0 (g a) := le_max_left 0 (g a)
        have h2 : (0 : ℝ) ≤ max 0 (∑ i ∈ t, g i) := le_max_left 0 _
        linarith
      · have h1 : g a ≤ max 0 (g a) := le_max_right 0 (g a)
        have h2 : ∑ i ∈ t, g i ≤ max 0 (∑ i ∈ t, g i) := le_max_right 0 _
        linarith
    linarith

/-- For a function taking values in `{0, 1, -1}`, the negative part of the sum is at most
the number of terms equal to `-1`. -/
theorem max_zero_neg_sum_le_card {ι : Type*} (s : Finset ι) (f : ι → ℝ)
    (hf : ∀ i ∈ s, f i = 0 ∨ f i = 1 ∨ f i = -1) :
    max 0 (-(∑ i ∈ s, f i)) ≤ ((s.filter (fun i => f i = -1)).card : ℝ) := by
  classical
  have h1 : max 0 (-(∑ i ∈ s, f i)) = max 0 (∑ i ∈ s, (-f i)) := by
    rw [Finset.sum_neg_distrib]
  rw [h1]
  have h2 : max 0 (∑ i ∈ s, (-f i)) ≤ ∑ i ∈ s, max 0 (-f i) :=
    max_zero_sum_le_sum_max_zero s (fun i => -f i)
  have h3 : ∑ i ∈ s, max 0 (-f i) = ((s.filter (fun i => f i = -1)).card : ℝ) := by
    have hcongr : ∀ i ∈ s, max 0 (-f i) = (if f i = -1 then (1 : ℝ) else 0) := by
      intro i hi
      rcases hf i hi with h0 | h1' | h2'
      · rw [h0]; simp
      · rw [h1']; norm_num
      · rw [h2']; simp
    rw [Finset.sum_congr rfl hcongr]
    exact Finset.sum_boole (fun i => f i = -1) s
  linarith

/-! ## 2. Sign of the Moebius function in terms of `Ω` -/

/-- `μ n = -1` exactly when `n` is squarefree with an odd number of prime factors. -/
theorem moebius_eq_neg_one_iff {n : ℕ} :
    ArithmeticFunction.moebius n = -1 ↔
      Squarefree n ∧ Odd (ArithmeticFunction.cardFactors n) := by
  constructor
  · intro h
    have hne : ArithmeticFunction.moebius n ≠ 0 := by
      intro h0
      rw [h0] at h
      norm_num at h
    have hsq : Squarefree n := (ArithmeticFunction.moebius_ne_zero_iff_squarefree).mp hne
    refine ⟨hsq, ?_⟩
    rw [ArithmeticFunction.moebius_apply_of_squarefree hsq] at h
    have hpow : ((-1 : ℤ) ^ ArithmeticFunction.cardFactors n) = -1 := h
    by_contra hodd
    rw [Nat.not_odd_iff_even] at hodd
    obtain ⟨k, hk⟩ := hodd
    rw [hk] at hpow
    simp at hpow
  · rintro ⟨hsq, hodd⟩
    rw [ArithmeticFunction.moebius_apply_of_squarefree hsq]
    obtain ⟨k, hk⟩ := hodd
    rw [hk]
    simp [pow_add]

/-- In particular `μ n = -1` forces `Ω n` to be odd. -/
theorem odd_cardFactors_of_moebius_eq_neg_one {n : ℕ}
    (h : ArithmeticFunction.moebius n = -1) :
    Odd (ArithmeticFunction.cardFactors n) :=
  (moebius_eq_neg_one_iff.mp h).2

/-- The Moebius function only takes the values `0`, `1` and `-1`. -/
theorem moebius_eq_zero_or_one_or_neg_one (n : ℕ) :
    (ArithmeticFunction.moebius n : ℝ) = 0 ∨
      (ArithmeticFunction.moebius n : ℝ) = 1 ∨
      (ArithmeticFunction.moebius n : ℝ) = -1 := by
  rcases ArithmeticFunction.moebius_eq_or n with h | h | h
  · left; exact_mod_cast h
  · right; left; exact_mod_cast h
  · right; right; exact_mod_cast h

/-! ## 3. The per-layer bound -/

/-- In a single least-prime-factor layer the negative part of the Moebius sum is at most
the number of `p` in that layer with `Ω (N-p)` odd. -/
theorem layer_neg_part_le {N : ℕ} (I : Finset ℕ) (s : ℕ) :
    max 0 (-(∑ p ∈ I.filter (fun p => (N - p).minFac = s),
        (ArithmeticFunction.moebius (N - p) : ℝ))) ≤
      (((I.filter (fun p => (N - p).minFac = s)).filter
        (fun p => Odd (ArithmeticFunction.cardFactors (N - p)))).card : ℝ) := by
  classical
  set L := I.filter (fun p => (N - p).minFac = s)
  have h1 : max 0 (-(∑ p ∈ L, (ArithmeticFunction.moebius (N - p) : ℝ))) ≤
      ((L.filter (fun p => (ArithmeticFunction.moebius (N - p) : ℝ) = -1)).card : ℝ) :=
    max_zero_neg_sum_le_card L (fun p => (ArithmeticFunction.moebius (N - p) : ℝ))
      (fun p _ => moebius_eq_zero_or_one_or_neg_one (N - p))
  refine le_trans h1 ?_
  have hsub : L.filter (fun p => (ArithmeticFunction.moebius (N - p) : ℝ) = -1) ⊆
      L.filter (fun p => Odd (ArithmeticFunction.cardFactors (N - p))) := by
    intro p hp
    simp only [Finset.mem_filter] at hp ⊢
    refine ⟨hp.1, ?_⟩
    have hmu : ArithmeticFunction.moebius (N - p) = -1 := by exact_mod_cast hp.2
    exact odd_cardFactors_of_moebius_eq_neg_one hmu
  exact_mod_cast Finset.card_le_card hsub

/-! ## 4. Summing over the layers of `F` -/

/-- The layers `I.filter (minFac (N-p) = s)` for `s ∈ F` are pairwise disjoint, so the sum
of their cardinalities is the cardinality of the union. -/
theorem card_biUnion_layers {N : ℕ} (I : Finset ℕ) (F : Finset ℕ) :
    (∑ s ∈ F, (I.filter (fun p => (N - p).minFac = s)).card) =
      (F.biUnion (fun s => I.filter (fun p => (N - p).minFac = s))).card := by
  classical
  rw [Finset.card_biUnion]
  intro s _ t _ hst
  change Disjoint _ _
  rw [Finset.disjoint_left]
  intro p hp1 hp2
  simp only [Finset.mem_filter] at hp1 hp2
  exact hst (hp1.2.symm.trans hp2.2)

/-- The left-hand side of the frozen statement is at most the number of `p ∈ I` whose
least-prime-factor layer belongs to `F` and for which `Ω (N-p)` is odd. -/
theorem strip_neg_part_le_card {N : ℕ} (I F : Finset ℕ) :
    (∑ s ∈ F, max 0 (-(∑ p ∈ I.filter (fun p => (N - p).minFac = s),
        (ArithmeticFunction.moebius (N - p) : ℝ)))) ≤
      ((F.biUnion (fun s => (I.filter (fun p => (N - p).minFac = s)).filter
        (fun p => Odd (ArithmeticFunction.cardFactors (N - p))))).card : ℝ) := by
  classical
  calc
    (∑ s ∈ F, max 0 (-(∑ p ∈ I.filter (fun p => (N - p).minFac = s),
        (ArithmeticFunction.moebius (N - p) : ℝ))))
      ≤ ∑ s ∈ F, (((I.filter (fun p => (N - p).minFac = s)).filter
          (fun p => Odd (ArithmeticFunction.cardFactors (N - p)))).card : ℝ) := by
        refine Finset.sum_le_sum ?_
        intro s _
        exact layer_neg_part_le I s
    _ = ((F.biUnion (fun s => (I.filter (fun p => (N - p).minFac = s)).filter
          (fun p => Odd (ArithmeticFunction.cardFactors (N - p))))).card : ℝ) := by
        rw [Finset.card_biUnion]
        · simp
        · intro s _ t _ hst
          change Disjoint _ _
          rw [Finset.disjoint_left]
          intro p hp1 hp2
          simp only [Finset.mem_filter] at hp1 hp2
          exact hst (hp1.1.2.symm.trans hp2.1.2)

/-! ## 5. The fibre identity `N - p = s * b` -/

/-- If `s` is prime and does not divide `b`, then `μ (s*b) = -μ b`. -/
theorem moebius_mul_prime_of_not_dvd {s b : ℕ} (hs : s.Prime) (hnd : ¬ s ∣ b) :
    ArithmeticFunction.moebius (s * b) = -ArithmeticFunction.moebius b := by
  have hcop : Nat.Coprime s b := (Nat.Prime.coprime_iff_not_dvd hs).mpr hnd
  rw [ArithmeticFunction.isMultiplicative_moebius.2 hcop]
  rw [ArithmeticFunction.moebius_apply_prime hs]
  ring

/-- If `s` is prime and divides `b`, then `s*b` is not squarefree, so `μ (s*b) = 0`. -/
theorem moebius_mul_prime_of_dvd {s b : ℕ} (hs : s.Prime) (hd : s ∣ b) :
    ArithmeticFunction.moebius (s * b) = 0 := by
  have hnsq : ¬ Squarefree (s * b) := by
    intro hsq
    rw [Nat.squarefree_iff_prime_squarefree] at hsq
    have hbad : s * s ∣ s * b := by
      obtain ⟨c, rfl⟩ := hd
      exact ⟨c, by ring⟩
    exact hsq s hs hbad
  exact ArithmeticFunction.moebius_eq_zero_of_not_squarefree hnsq

/-- `Ω` is additive on products. -/
theorem cardFactors_mul' {m n : ℕ} (hm : m ≠ 0) (hn : n ≠ 0) :
    ArithmeticFunction.cardFactors (m * n) =
      ArithmeticFunction.cardFactors m + ArithmeticFunction.cardFactors n :=
  ArithmeticFunction.cardFactors_mul hm hn

end Conjectures.Goldbach.RoughMobiusLeastFactorStripReduction
```

---

# 附录 D：Lean 源码 2 —— MoebiusFibreSixLemmas.lean

> #8305 的 6 条引理：前 4 条原文照抄，后 2 条（LeastFactorFibreInj / LeastFactorFibreReindex）按原帖陈述重建，标注 RECONSTRUCTED，需自行机检。

```lean
import Mathlib

/-!
六条纯陈述引理：最小素因子纤维上的 Möbius 化约。

来源：https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8305
作者：XIOQIGE，2026-12-06
环境：Lean 4.36.0 / Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842 / main 2fc605ae
核验：lake env lean EXIT=0，无 warning/error；#print axioms 全为
      [propext, Classical.choice, Quot.sound]，无自定义 def/abbrev/notation/axiom/sorry。

原帖说明：
- 前四条出自主帖「完整源码（可整段复制）」代码块，一字未改。
- 后两条（LeastFactorFibreInj / LeastFactorFibreReindex）出自追加楼 discussioncomment-20177655。
  原帖只给出陈述、未给完整源码；此处按陈述 reconstru，标注为 RECONSTRUCTED，需自行机检。
- 原帖「一题一文件」版本把每条拆成独立文件，彼此不引用；本文件为便于借鉴合并，
  但各 theorem 证明均已内联、不跨条引用（符合原帖修正后的做法）。
- 关键坑：MoebiusLeastFactorFibre 最初调用 MoebiusMulPrimeNotDvd，单独取出后
  unknownIdentifier；已改为内联。此处保留内联版本。
- 建议 task id（原帖）：
  1 L-goldbach-moebius-prime-mul-dvd-zero
  2 L-goldbach-moebius-prime-mul-not-dvd
  3 L-goldbach-moebius-least-factor-fibre
  4 L-goldbach-least-factor-fibre-gt
  5 LeastFactorFibreInj
  6 LeastFactorFibreReindex
-/

/-! ## 1（原文一字未改）s 素数且 s∣b ⟹ μ(s·b)=0 -/
theorem Conjectures.Goldbach.MoebiusMulPrimeDvdZero
    {s b : ℕ} (hs : s.Prime) (h : s ∣ b) :
    ArithmeticFunction.moebius (s * b) = 0 := by
  apply ArithmeticFunction.moebius_eq_zero_of_not_squarefree
  intro hsf
  have hdvd : s * s ∣ s * b := mul_dvd_mul_left s h
  exact (Nat.squarefree_iff_prime_squarefree.mp hsf) s hs hdvd

/-! ## 2（原文一字未改）s 素数且 s∤b ⟹ μ(s·b)=−μ b -/
theorem Conjectures.Goldbach.MoebiusMulPrimeNotDvd
    {s b : ℕ} (hs : s.Prime) (h : ¬ s ∣ b) :
    ArithmeticFunction.moebius (s * b) = - ArithmeticFunction.moebius b := by
  have hcop : s.Coprime b := (hs.coprime_iff_not_dvd).mpr h
  rw [ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hcop,
    ArithmeticFunction.moebius_apply_prime hs]
  ring

/-! ## 3（原文一字未改）minFac(N−p)=s 且平方自由 ⟹ μ(N−p)=−μ((N−p)/s) -/
theorem Conjectures.Goldbach.MoebiusLeastFactorFibre
    {N p s : ℕ} (hs : s.Prime)
    (hmin : (N - p).minFac = s) (hsf : Squarefree (N - p)) :
    ArithmeticFunction.moebius (N - p) = - ArithmeticFunction.moebius ((N - p) / s) := by
  have hdvd : s ∣ N - p := by
    rw [← hmin]
    exact Nat.minFac_dvd (N - p)
  have hb : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hdvd
  have hnot : ¬ s ∣ (N - p) / s := by
    intro hbs
    have hsq : s * s ∣ N - p := by
      rw [← hb]
      exact mul_dvd_mul_left s hbs
    exact (Nat.squarefree_iff_prime_squarefree.mp hsf) s hs hsq
  rw [← hb, Conjectures.Goldbach.MoebiusMulPrimeNotDvd hs hnot,
    Nat.mul_div_cancel_left ((N - p) / s) hs.pos]

/-! ## 4（原文一字未改）同前提 ⟹ 商 (N−p)/s 的每个素因子 > s -/
theorem Conjectures.Goldbach.LeastFactorFibreGt
    {N p s : ℕ} (hs : s.Prime)
    (hmin : (N - p).minFac = s) (hsf : Squarefree (N - p)) :
    ∀ r : ℕ, r.Prime → r ∣ (N - p) / s → s < r := by
  intro r hr hrb
  have hdvd : s ∣ N - p := by
    rw [← hmin]
    exact Nat.minFac_dvd (N - p)
  have hb : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hdvd
  have hnot : ¬ s ∣ (N - p) / s := by
    intro hbs
    have hsq : s * s ∣ N - p := by
      rw [← hb]
      exact mul_dvd_mul_left s hbs
    exact (Nat.squarefree_iff_prime_squarefree.mp hsf) s hs hsq
  have hrN : r ∣ N - p := by
    rw [← hb]
    exact dvd_mul_of_dvd_right hrb s
  have hle : (N - p).minFac ≤ r := Nat.minFac_le_of_dvd hr.two_le hrN
  rw [hmin] at hle
  rcases lt_or_eq_of_le hle with h | h
  · exact h
  · exact absurd (h ▸ hrb) hnot

/-! ## 5（RECONSTRUCTED：原帖只给陈述）纤维上 p ↦ (N−p)/s 单射。
    注意原帖明确：此条不需要 s 为素数，minFac 已保证 s∣N−p 且非零。
    A 定义为 {p | p ∈ A0 ∧ (N-p).minFac = s ∧ p < N}，其中 A0 为任意有限集。 -/
theorem Conjectures.Goldbach.LeastFactorFibreInj
    {N s : ℕ} (A : Finset ℕ)
    (hdiv : ∀ p ∈ A, s ∣ N - p) (hspos : 0 < s) (hlt : ∀ p ∈ A, p < N) :
    ∀ p ∈ A, ∀ q ∈ A, (N - p) / s = (N - q) / s → p = q := by
  intro p hp q hq h
  have hp1 := hdiv p hp
  have hq1 := hdiv q hq
  have hp_mul : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hp1
  have hq_mul : s * ((N - q) / s) = N - q := Nat.mul_div_cancel' hq1
  have : N - p = N - q := by
    rw [← hp_mul, ← hq_mul, h]
  omega

/-! ## 6（RECONSTRUCTED：原帖只给陈述）纤维上 Möbius 和换元。
    ∑_{p∈A} μ(N−p) = −∑_{b∈A.image(·/s)} μ b
    依赖：A 上 minFac(N−p)=s、p<N、N−p 平方自由、s 素数、单射。 -/
theorem Conjectures.Goldbach.LeastFactorFibreReindex
    {N s : ℕ} (hs : s.Prime) (A : Finset ℕ)
    (hmin : ∀ p ∈ A, (N - p).minFac = s)
    (hsf : ∀ p ∈ A, Squarefree (N - p))
    (hlt : ∀ p ∈ A, p < N) :
    (∑ p ∈ A, (ArithmeticFunction.moebius (N - p) : ℝ)) =
      - (∑ b ∈ A.image (fun p => (N - p) / s), (ArithmeticFunction.moebius b : ℝ)) := by
  classical
  have hinj : Set.InjOn (fun p => (N - p) / s) (↑A : Set ℕ) := by
    intro p hp q hq h
    have hpdiv : s ∣ N - p := by rw [← hmin p hp]; exact Nat.minFac_dvd (N - p)
    have hqdiv : s ∣ N - q := by rw [← hmin q hq]; exact Nat.minFac_dvd (N - q)
    have hpm : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hpdiv
    have hqm : s * ((N - q) / s) = N - q := Nat.mul_div_cancel' hqdiv
    have : N - p = N - q := by rw [← hpm, ← hqm, h]
    omega
  rw [Finset.sum_image]
  · -- 逐项：μ(N−p) = −μ((N−p)/s)（内联互素乘性，不跨模块引用）
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro p hp
    have hpdiv : s ∣ N - p := by rw [← hmin p hp]; exact Nat.minFac_dvd (N - p)
    have hb : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hpdiv
    have hnot : ¬ s ∣ (N - p) / s := by
      intro hbs
      have hsq : s * s ∣ N - p := by rw [← hb]; exact mul_dvd_mul_left s hbs
      exact (Nat.squarefree_iff_prime_squarefree.mp (hsf p hp)) s hs hsq
    have hcop : s.Coprime ((N - p) / s) := (hs.coprime_iff_not_dvd).mpr hnot
    have hmul : ArithmeticFunction.moebius (s * ((N - p) / s)) =
        - ArithmeticFunction.moebius ((N - p) / s) := by
      rw [ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hcop,
        ArithmeticFunction.moebius_apply_prime hs]
      ring
    rw [← hb] at hmul
    linarith
  · intro p hp q hq h
    exact hinj hp hq h
```