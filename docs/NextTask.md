# NextTask.md — 下一轮可直接恢复的研究任务

> 按外层指令第七节维护。**新对话必须读取本文件即可恢复研究**，避免重新开始或重复探索。

---

## 一、恢复研究必读文件（按顺序）

1. `docs/ProofGraph.md` — 证明依赖图与状态标签
2. `docs/Frontier.md` — 当前核心瓶颈
3. `docs/VerifiedResults.md` — 已通过 Lean 验证的成果
4. `docs/Counterexamples.md` — 反例与已排除路线
5. `docs/Conjectures.md` — 待证猜想
6. `docs/Literature.md` — 文献与原创性对比
7. `research/loop_state.md` — 累积结论与失败定位总表
8. `research/round19/gpt_raw_output.md` — 最新一轮完整产出
9. `research/background/arithmetic_tensor_geometry.md` — ATG 材料（**已评估为不适用**）

---

## 二、当前核心符号定义（精确）

### 框架

- $N$：偶数，$X<N\le2X$；$a$：质数，$(\log X)^{2J}<a\le(\log X)^K$，$a\nmid N$
- $Y=X/(4a)$，行区间 $I\subset[Y,2Y]$，$b\in I$
- $n=N-ab$
- $U=X^{11/100}$，$V=X^{1/100}$，$w=X^{1/6}$，$Z=X^{1/(\log\log X)^2}$
- $H_a=(4C_2/\alpha)\mathfrak S(N)Y/\log X$，$\alpha=27/64$
- $\mathfrak S(N)=\prod_{\ell\mid N,\ell>2}(\ell-1)/(\ell-2)$，$C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\approx0.660162$

### 尾系数

$$R(b)=\sum_{\substack{d\ell t=b\\d>U,\ \ell>V}}\mu(d)\Lambda(\ell)$$

### 筛权

$$F(n)=\sum_{d\le D,\ d\mid n}\lambda_d$$

### 已排除的集合

- $\mathcal E$：round13 的显式子集（已扣去，净节省 $\ge cH_a$）
- $\mathcal B_+,\mathcal B_-$：round15 的正负组（已扣去，**$\mathcal B_-$ 不能再次使用**）
- $P^-(b)\le Z$：round14 整组删去（贡献 $o(H_a)$）
- 剩余：$\mathcal C=\{b\in I\setminus\mathcal E:\ P^-(b)>Z\}\setminus(\mathcal B_+\cup\mathcal B_-)$

### round19 的乘子族

$$\mathcal H_2=\{h=pq:\ t_h\in J,\ 0.04\le t_p\le0.05\},$$
$$\mathcal H_3'=\{h=p_1p_2q:\ t_h\in J,\ 0.01<t_{p_1}<t_{p_2}\le0.03\},$$
其中 $J=[0.1105,0.111]$，$t_z=\log z/\log X$。$\mathcal H_3'$ 中 $0.0505\le t_q<0.091$ 保证表示唯一。

$w(s)=\log s$ 当 $s$ 平方自由且 $P^-(s)>U$，否则 $0$。

$$\rho(t)=\frac{D_2(t)}{D_3(t)},\quad
D_2(t)=\int_{.04}^{.05}\frac{t\,du}{u(t-u)},\quad
D_3(t)=\frac12\int_{.01}^{.03}\int_{.01}^{.03}\frac{t\,du\,dv}{uv(t-u-v)}.$$

---

## 三、下一轮唯一目标（round20）

> **证明次弧积分的逐点界**：
> $$\operatorname{Re}\int_{\mathfrak m}T_I(\theta)\widehat f_r(\theta)e(-m\theta)\,d\theta\ \le\ \mathcal R(N,a)+o(H_a),$$
> $$\widehat f_r(\theta)=\sum_jf_r(j)e(j\theta),\qquad f_r(j)=F_X(r+aj).$$

**这是充分条件，不要求次弧积分本身为 $o(H_a)$。**

### 为什么这是正确的目标

round19 已证：
- **主弧可逐点删去**（测度 $O(Q^2/Y)$，$\|\widehat f_r\|_\infty\ll Y$）；
- 小模数主项已在所有可逆类中匹配（式 (1)）；
- 带符号指数和一致小性（式 (2)）；
- 均方界（式 (3)）给出几乎处处结论。

**所以问题完全在次弧积分。**

### round19 建议的做法

> 只在上述次弧积分中展开 $f_r$ 的末质因子，并把 (4) 的 $\mathcal R(N,a)$ 保留在不等式右侧。
> 这样需要区分的对象已经很具体：**是实际三、四质因子权与反例中集中在单个平移上的测试权**，而不再是两个乘子族的密度。小模数主项已经匹配，无需再次估计。

### 必须避免的推理（round19 已严格排除）

> **「(2) 加 $F_X$ 有界即可逐点控制」** —— 已被反例排除。

反例：取 $N_0$ 和一段 $I$ 使 $1\le N_0-ab\le2X$，令测试权在 $n=N_0-ab$、$b=hs\in I$、$h\in\mathcal H_2$、$s>U$ 为质数时等于 $1$。在 $N_0$ 上三因子子族贡献严格为零，正贡献 $\gg Y$，且该测试权**满足 (3)**。

---

## 四、硬性约束（不得违反）

1. **$\mathcal B_-$ 不能再次使用**（round15 已耗尽）。
2. **$c$ 只能取 round15 实际证明的节省**。
3. **必须按 $k$ 奇偶分层使用族 D**（执行层审查 A1：round13 的 $\mathcal E_2\subset$ 族 D 的 $k=2$ 情形）。
4. **必须显式检查 C4**（$h$ 的所有真因子 $\le U$；审查 A2 表明 $h_{\rm canonical}$ 未必满足）。
5. **不得逐项取绝对值**（round12 已证明会毁掉抵消）。
6. **不得只凭除数信息**（round11 对照行反例）。
7. **不得用单因子权**（round8：$81/170>\log(49/32)$）。
8. **不得用逐块非负上界 switching**（round9：$0.06207>\Delta$）。
9. **不得宣称突破奇偶性障碍**（反例仍适用）。

---

## 五、每轮必须执行的流程

1. **恢复上下文**：读取本文件与 `docs/` 全部文件。
2. **下达具体任务**：不得重复发送相同的「继续研究」指令。
3. **独立验证**：执行层独立重算常数、核验公式、运行 Lean。
4. **反方审查**：每得到关键引理，主动尝试推翻。
5. **保存成果**：更新 `docs/` 相应文件与 `research/loop_state.md`。
6. **生成下一轮任务**：更新本文件。

---

## 六、资源调度（当前）

| 方向 | 配比 | 说明 |
|---|---|---|
| 真实权重及误差控制 | **40%** | round18/19 反复指向的核心 |
| 新数学结构与负系数族 | 25% | 族 D 按 $k$ 奇偶分层后，$k$ 奇数部分是否足够 |
| 奇偶性障碍及替代路线 | 15% | 需持续检查 |
| Lean 形式化与独立审查 | 15% | 当前 7 文件 41 定理全部通过 |
| 算术张量几何等跨领域 | **5%** | round17 已评估为不适用，仅保留概念区分 |

---

## 七、环境信息

- **Lean**：4.33.1（`/root/.elan/bin/lean`）
- **Mathlib**：v4.33.1，项目 `/workspace/oma/.oma/formal-conjectures`
- **验证命令**：`cd /workspace/oma/.oma/formal-conjectures && lake env lean <文件>`
- **GPT 通道**：`gpt-6.2-astra`（kx-api），`/workspace/tcars/service/adapters.py`
- **轮次运行器**：`python3 /workspace/goldbach-1-plus-1/research/run_round.py <N>`
- **仓库**：https://github.com/pdosmeng-droid/goldbach-1-plus-1

---

## 八、当前真实运行状态

- **有效轮次**：19 轮（round1–19）
- **Lean 验证**：7 个文件 41 条定理，全部 0 error 0 sorry
- **核心缺口**：G1 逐点版 + G2 + G3
- **最近进展**：round19 几乎处处验收式，逐点未证
- **阻塞点**：次弧积分的逐点界
