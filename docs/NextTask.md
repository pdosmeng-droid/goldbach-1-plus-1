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

## 三、下一轮唯一目标（round23）

> **在方程 $ahs+pqt=N$ 上保留 $c(h)w(s)$ 的符号，直接处理三个素因子的联合条件。**

### round22 的转向结论（务必先读）

**GPT 明确评估：应当转向。**
> 保留 round1 的覆盖恒等式和已有分层结果，
> **停止扩大负族、复算密度常数及单纯提高除数水平**。
> 只继续上述能区分 $K$ 与 $\nu$ 的定点相关问题。

**round22 判死结论的适用性：部分**
- **应停止**：继续用逐对无符号筛界或只升级 (20.1) 来闭合
- **尚未判死也尚未证明**：利用真实 $K$ 的联合相关

**round22 新增的三条 REFUTED**（务必避开）：
1. **简写版 P9**（缺 C2/C4）：$U=10,h=11,s=13$ 时 $R(143)=-\log143\ne\mu(11)\log13$
2. **外包裸主项近似式当作已证常数**：$u=4$ 时 $d_4=0.04860839$，近似给 $1/4=0.25$
3. **外包带条能补 round21 反例**：round21 支撑满足 $P^-(n)>N^{1/5}$，故带条上任意 $J$ 与 $\nu$ 内积为零

### round23 的具体任务

**精确命题**（round22 提出）：
> 固定 $\varepsilon$，令 $\mathscr B_\varepsilon$ 为 round21 第 4 节的均衡三质数指数区域。
> 对每个允许的 $N,a$，证明
> $$\sup_{B\subset\mathscr B_\varepsilon\text{ 矩形子盒}}\left|\sum_{\substack{(p,q,t)\in B,\ p<q<t\text{ 均素}\\b=(N-pqt)/a\in I\cap\mathbb Z}}K(b)\right|=o_\varepsilon(H_a)$$
> 对 $N,a$ 一致。
>
> 先取盒内权为 $1$，使命题不依赖未给出的有序权系数；
> **即使证成，向实际权转移也须另核其变差，不能宣称已得 G1。**

### round23 已完成的部分（务必先读）

**PAPER_PROOF — 有限粗糙因子分层（精确）**：$s$ 平方自由、$P^-(s)>U=X^{11/100}$、$s\le X^{0.8895}/(2a)$ $\Rightarrow$ **$\Omega(s)\le8$**（若 $\ge9$ 则 $s>U^9=X^{0.99}$ 矛盾）。故 $w(s)$ 精确拆成 8 层，**无需短除数近似**。

**PAPER_PROOF — $K$-纤维化（关键，22 轮来首次满足 round22 判据）**：
$$S_B=\sum_{\substack{h,s,(p,q,t)\in B\\ahs+pqt=N}}c(h)w(s),\qquad ah\,s+pq\,t=N,$$
$$t\equiv N(pq)^{-1}\pmod{ah},\qquad r\mid s\iff t\equiv N(pq)^{-1}\pmod{ahr}.$$

**PAPER_PROOF — 模 $a$ 预筛降到主尺度**：
$b\in\mathbb Z$ 强迫 $pqt\equiv N\pmod a$，故 $\|G\|_2^2\ll X/(a\log^3X)$，$|S_B|\ll X/(a\log X)\asymp H_a$。
> **联合条件没有造成幂次缺口；剩余缺口恰是把 $O(H_a)$ 降为 $o(H_a)$ 的真正相关性消除。**
> Cauchy–Schwarz 抛弃 $c(h)$ 符号，**只能写 $O(H_a)$，绝不能写 $o(H_a)$**。

**尺度定位**：直接筛 $r\asymp U$ 需模数 $ahr\asymp X^{0.2205}$，相对 $t\asymp X^{1/3}$ 是 **$0.6615$**；BV 的 $1/2$ 不够，Runbo Li 最新多线性最高 $5/8=0.625$ 也不够（缺口 $0.0365$）。

### round24 已完成的部分（OpenAI Family 007 评估）

**REFUTED**：Family 007 不能直接用于我们的目标，五重障碍（对象不匹配 / 图方法恒等式不保留 / 量词 / 斜率 / 精度）。

**但两个实质收获**：
1. $\sum\nu(b)\lambda(N-ab)=-6M\ne0$——**round21 反例对 Liouville 可见**（修正此前可能的误判）；
2. 四次单位根正交表示：$\mathbf1_{\{m=pqt\}}=4^{-k}\sum_{\zeta\in\mathcal U_4^k}\overline{\prod\zeta_j^{e_j}}f_\zeta(m)$，至多 64 个有界乘法权**精确**保留三因子联合条件。

### round25 已完成的部分（最新，务必先读）

**外部仓库甄别结论**（goldbach-grh-circle-toolkit）：
| 问题 | 判决 |
|---|---|
| B13 是否判死 round23？ | 卡「直接引用现成超 1/2 定理」，**不卡 $K$-纤维化本身** |
| 固定移位预印本能否填补？ | **不能**（$E(x,h)=\mathbf1_{h=\lfloor x\rfloor}$ 量词反例） |
| P04 与 round23 同问题？ | **不是**（P04 留模数是 $N$；round23 留模数是 $ahr$） |
| 仓库价值 | **主要是排雷，不供应缺失的解析证明** |

**本轮新严格结果**：
1. $h$ 由 $b$ 唯一确定：$h=\prod_{\ell\le U}\ell^{v_\ell(b)}$，卷积至多一项，$\|K\|_\infty\le\log(2Y)$；
2. **乘积尺度盒无条件得 $|S_B|\ll H_a/\log X$**（$P_+Q_+T_+\ll X$ 时），依赖仅唯一分解 + PNT + Siegel–Walfisz；
3. 宽盒反例：仅凭「三变量均为 $X^{1/3+O(\varepsilon)}$」推不出统一 (23.9)。

**GPT 的关键自我约束**：
> 若 round23 的 (23.9) 已对其全部目标盒一致成立，则同一个 $\ell^\infty\times\ell^1$ 论证已证明 (23.1)。
> **不能一面把 (23.9) 用于所有盒，一面断言所有盒都还缺 dispersion。**

### round26 已完成的部分（最新，务必先读）

**精确盒分解**：$D_{ij}=(J_i	imes J_j	imes[m_-2^{-i-j-2},m_+2^{-i-j}])\cap[X^eta,X^\gamma]^3$，
每个非空盒 $P_+Q_+T_+\le4m_+\le7X$，**没有超尺度盒**。
盒数 $M=O((1+arepsilon L)^2)$；直接累加 round25 的界只给 $O_arepsilon(H_aL)$，**失败**。

**GPT 证明平方对数不是网格人为损失**：覆盖该截面至少需 $\gg L^2$ 个矩形，**即使允许重叠**。

**PAPER_PROOF — 跨盒绝对质量界（最实质进展）**：
$$A_D\ll_arepsilonrac{\mathfrak S(N)P_+Q_+T_+}{aL^3}\ll_arepsilonrac{H_a}{L^2},\qquad \sum_{i,j}A_{D_{ij}}\ll_arepsilon H_a.$$
比 round25 的 $H_a/L$ **多省一个对数**，来源是真实的 $P^-(s)>U$（二维上界筛）。
执行层核验：$A_D/(H_a/L^2)=1.0000$ ✅。

**PAPER_PROOF — 绝对质量的极限（最重要负面结果）**：
> $O_arepsilon(H_a)$ **不能**对所有行改为 $o_arepsilon(H_a)$。

构造：$h$ 指数 $[0.042,0.0421]+[0.0686,0.0687]\subset J$，$s$ 取素数，$K(b)=+\log s$ 绝对质量 $\gg Y$；
独立选 $n=pqt\in[X,5X/4]$ 得 $\gg X/L$ 个；对允许行累加得 $\gg YX/L$，而 $\sum_NH_a\ll YX/L$
=> **必有一行绝对质量 $\gg_arepsilon H_a$**。

> **GPT 限定**：这不是有符号和的反例（单盒内部可能相消）。
> **结论**：$O_arepsilon(H_a)$ 在无符号意义下已是正确量级；**再改盒形或加强无符号上界都不能降成 $o(H_a)$**。

**四条形式化恒等式的可用性**：
| 恒等式 | 判定 |
|---|---|
| (a) 标记/未标记对消 | 可精确嵌入但**无估计收益**（两混合卷积各等于目标和，合计 $2S_B$） |
| (b) 潘承洞双 Möbius | **不给出所需截断余项界**（直接套用会消掉要保留的项） |
| (c) Liouville 卷积=平方数 | **能处理相等质因子边界**，贡献 $O(LX^{(1+\gamma)/2})=o(H_a)$ |
| (d) 行列式模 $N$ 同余 | 能描述共享 $s$ 对但**不给二阶矩上界** |

**round10 的 $\eta$ 转移成本结清**：系数绝对值之和**至多 2**（核验 $1+0.5+0.5=2$ ✅）。
一般充分条件：系数总变差 $V_X$ 满足 $V_X\delta_X=o(1)$；**仅有权的上确界有界不够**。

### round27 的唯一目标（GPT 提出）

> **证明固定指数端点矩形上的逐行有符号 $o_arepsilon(H_a)$。**

**GPT 的归约**：
> 不必同时处理移动端点：宽度为 $\delta$ 的任一坐标边界条只需 $O_\varepsilon((1+\delta L)L)$ 个盒
> （将该坐标作为前两个二进坐标之一），故本轮绝对质量界给它
> $$O_\varepsilon\big((\delta+L^{-1})H_a\big).$$
> **先用固定有理网格逼近矩形，再令网格宽度趋零**，即从固定端点得到所需上确界。

**关键约束**：绝对质量已达 $\gg H_a$，所以**必须利用 $c(h)$ 的符号抵消**，
不能靠加强无符号上界。

### round26 的原目标（已被本轮结果修改）

### round26 的唯一目标（GPT 提出）

> 对实际允许的完整均衡区域与乘积截面 $pqt\in N-aI$，将其**不交**分成乘积尺度盒 $D$，证明
> $$\sup_{N,a,B}H_a^{-1}\left|\sum_D S_{B\cap D}(N,a)\right|=o_\varepsilon(1),$$
> 其中上确界取 $X$ 尺度的允许参数。

**GPT 明确**：
> 已经满足 $P_+Q_+T_+\ll X$ 的**单盒不再列为开放引理**。
> 若原始盒定义全满足此条件，则无权盒版 (23.1) 已结清，
> 剩下的是**向实际有序块权的合计转移**，不能再把单盒估计作为缺口。

### 判断是否有进展的标准（round22 原文）

> **证明中哪一步对实际 $K=c*w$ 成立、对 round21 的 $\nu$ 不成立。**

这是关键判据：round21 的 $\nu$ 是人为构造的测试序列，能骗过短除数数据；
若证明只用到短除数信息，则它对 $\nu$ 也成立，从而无效。

---

## 三（续）、round21 的原目标（已被 round22 取代）

> ~~**估计末质因子展开中 $u\ell>D$ 的贡献**~~ —— round22 表明外包带条对此不可见。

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

- **有效轮次**：26 轮（round1–26）
- **Lean 验证**：7 个文件 41 条定理，全部 0 error 0 sorry
- **核心缺口**：G1 逐点版 + G2 + G3
- **最近进展**：round25 **乘积尺度盒无条件得 $O(H_a/\log X)$**；单盒不再是开放引理
- **阻塞点**：跨盒求和（$|\sum_D S_{B\cap D}|=o_\varepsilon(H_a)$）；向实际有序块权的合计转移
- **REFUTED 累计**：17 条（round1–25）+ 4 条外部仓库新提醒（B06/B08/B13/C01）
- **外部材料**：goldbach-grh-circle-toolkit 已甄别（价值主要在排雷）；ATG、Family 007 已评估不适用
- **文献纠错**：round23 GPT 引用的三线性/五线性指数不在 arXiv:2611.29075 中，且漏了最高极限 $5/8$
- **原创性更正**：round17/18 的 P9/P10/R11 与外部材料重合，**不主张优先权**
