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

## 三、下一轮唯一目标（round21）

> **估计末质因子展开中 $u\ell>D$ 的贡献**，即补全 round20 的 CONDITIONAL 结果。

### round20 已完成的部分

**PAPER_PROOF (20.1)**：乘法大筛估计
$$\sum_{d\le X^{1/2-\delta}}\tau(d)^CE_d(N,a)\ll_{A,C,\delta,K}YL^{-A},\qquad
E_d(N,a)=\sup_{I'\subset[Y,2Y]}\left|\sum_{\substack{b\in I'\\d\mid N-ab}}K(b)\right|.$$
**对每个 $N$ 成立，不平均 $N$。**

**CONDITIONAL**：末质因子展开中**前缀乘除数 $u\ell\le D$** 的部分，在次弧上逐点 $o(H_a)$。可把 $\mathcal R(N,a)$ 完整保留一次。

**未估计**：$u\ell>D$ 的贡献。

### round21 的具体任务

1. **正面处理 $u\ell>D$ 的部分**。注意均衡三因子情形 $u\asymp X^{2/3}$，连 $\ell=1$ 都不属于已估部分——**不能把 $u\ell>D$ 称为低阶余项，也不能默认支付给 $\mathcal R$**。
2. **必须先解决权的问题**：round20 的 REFUTED 表明，截断除数权与三/四质因子权**不能等同**。若目标涉及实际三、四质因子权，必须先给出该权的截断除数表示，或另证它有可用展开。
3. 若 $u\ell>D$ 部分无法控制，明确记录这是当前方法的极限，并说明缺少什么信息。

### round20 的诚实限制（GPT 自评，不得回避）

> 新增信息只是两个乘子族与这部分权的逐点相关估计；它**不能区分末变量为质数还是具有相同小除数数据的合数**。**经典奇偶性反例仍适用。**

### 必须避免的推理（round19/20 已严格排除）

1. **「(2) 加 $F_X$ 有界即可逐点控制」**（round19 反例排除）
2. **「两种 $F_X$ 定义可等同」**（round20 REFUTED：$D=X^{0.221}$ 时质数与三质数积的 $\le D$ 除数都是 $\{1\}$）
3. **「$u\ell>D$ 是低阶余项」**（round20 指出均衡三因子 $u\asymp X^{2/3}$ 时连 $\ell=1$ 都不满足）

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

- **有效轮次**：20 轮（round1–20）
- **Lean 验证**：7 个文件 41 条定理，全部 0 error 0 sorry
- **核心缺口**：G1 逐点版 + G2 + G3
- **最近进展**：round20 乘法大筛估计（对每个 N 成立）+ 截断除数权下次弧逐点界
- **阻塞点**：$u\ell>D$ 部分的贡献；实际三/四质因子权无截断除数表示
- **REFUTED 累计**：12 条（round1–20）
