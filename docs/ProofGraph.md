# ProofGraph.md — 证明依赖图

> 按外层指令第五节维护。状态标签：
> - **LEAN_VERIFIED**：经实际 Lean 编译验证且公理依赖合规
> - **PAPER_PROOF**：存在完整数学证明，尚未形式化
> - **EXTERNAL_THEOREM**：依赖已知外部文献定理
> - **CONDITIONAL**：依赖尚未证明的条件
> - **CONJECTURE**：尚未证明的猜想
> - **NUMERIC_ONLY**：仅存在数值实验支持
> - **REFUTED**：已被反例否定
>
> **进度判据**：不是文件数量或引理数量，而是核心证明缺口是否缩小、最终目标的必要依赖是否被严格消除。

---

## 最终目标

```lean
def StrongGoldbach : Prop :=
  ∀ N : ℕ, 4 ≤ N → Even N →
    ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = N
```

**状态**：定义已验证（`lean/Target.lean`，exit=0，0 error，仅依赖 `propext`）。
**注意**：成功定义不等于证明。当前无任何证明路径。

---

## 一、已严格验证的成果（正向）

### LEAN_VERIFIED

| 节点 | 内容 | 文件 | 公理依赖 |
|---|---|---|---|
| T1 | $p=k^2+jk+r-jt$ 蕴含 $(2k+j)^2=j^2+4(jt-r+p)$ | `QuadLemma.lean` | 标准 |
| T2 | 同行下标增加 $u$ 时增量 $\ge u^2$ | `QuadLemma.lean` | 标准 |
| T3 | $j\ge3$ 时 $(2k+j)^2\ge4(j-2)t$ | `QuadLemma.lean` | 标准 |
| T4 | $(t-k)\mid(t^2-k^2)$，故 $d\mid N-p$ 蕴含 $d\mid r+k^2-p$ | `QuadLemma.lean` | 标准 |
| T5 | 合数必有 $\le\sqrt m$ 的质因子 | `Obstruction.lean` | 标准 |
| T6 | 无 $\le\sqrt m$ 真质因子 $\Rightarrow$ 为质数 | `Obstruction.lean` | 标准 |
| T7 | $a<b\le t$ 蕴含 $ab\le t(t-1)$ | `Prescreen.lean` | 标准 |
| T8 | 四个 $>H$ 的因子之积 $\ge(H+1)^4$ | `Prescreen.lean` | 标准 |
| T9 | 筛参数 $9/4>2$ 且 $9/4>17/8$ | `SieveParam.lean` | 标准 |
| T10 | $f(9/4)=2e^\gamma\log(5/4)/(9/4)>0$ | `SieveParam.lean` | 标准 |
| T11 | 主常数恒等式 $\tfrac18\cdot12e^{-\gamma}C_2f(9/4)=\tfrac43C_2\log(5/4)$ | `SieveParam.lean` | 标准 |
| T12 | **$49^{81}>64^{64}\cdot17^{17}$**（round7 净系数正性的整数核） | `Round7Constant.lean` | 标准 |
| T13 | $\log(8/5)<1/2$ | `Round7Constant.lean` | 标准 |
| T14 | 矩形 $R$ 几何：$u\le v\le w$、$w-u\ge1/6$、$u+v\ge7/16>27/64$ | `Round9Obstruction.lean` | 标准 |
| T15 | 成本系数 $(27/64)(16/9)=3/4$ | `Round9Obstruction.lean` | 标准 |
| T16 | `StrongGoldbach` 定义合法性 | `Target.lean` | `propext` |
| T17 | 有限情形 $N=4,6,8,10$ | `Target.lean` | 标准（**属 NUMERIC_ONLY 级别**） |

### PAPER_PROOF（完整证明，未形式化）

| 节点 | 内容 | 依赖 | 出处 |
|---|---|---|---|
| P1 | 精确覆盖恒等式 $A(N)=\lvert P_N\rvert-\lvert\bigcup_{d\le t}F_d\rvert$ | 整数整除 | round1 |
| P2 | 二次约束引理 $\Phi_3\le J+1+3\sqrt H+H\sqrt{J/t}$ | T1–T4 | round1 |
| P3 | $\Phi_1$ 森林不等式（双侧） | 容斥 | round1 |
| P4 | 比值带引理 $B(N;V,U)\le K\mathfrak S(N)\frac{N}{\log^3N}(1+\log(U/V))$ | PNT、Mertens、上界筛 | round3 |
| P5 | 逐点下界：$P^-(N-ab)>X^{1/6}$，常数 $\tfrac43C_2\log\frac54=0.196414$ | BV、Rosser–Iwaniec | round6 |
| P6 | 逐点下界：$\Omega(N-ab)\le3$，常数 $c_7=0.000663$ | T12、P5 | round7 |
| P7 | 均衡三因子可扣除，代价 $O(\varepsilon^2)$ | 组合筛 | round8 |
| P8 | 尾系数逐值公式 $R(ps)=-\log p$、$R(p_1p_2s)=+\log s$ | Möbius 反演 | round13 |
| P9 | $R(hs)=\mu(h)\log s$（条件 C1–C5） | P8、Möbius 除数和 | round17 ⚠️ **与外部材料重合，不主张优先权** |
| P10 | 共同权重密度差 $\kappa=\tfrac12\log^23-\log\frac32=0.198009>0$ | Mertens、初等积分 | round18 ⚠️ **与外部材料重合，不主张优先权** |
| P11 | 截短 $a\le X^{5/32}$ 后倒数和 $\ge\tfrac12-\log(8/5)>0$ | Mertens | round7 |

### EXTERNAL_THEOREM（依赖外部文献）

| 节点 | 内容 | 地位 |
|---|---|---|
| E1 | 素数定理、算术级数素数定理 | 经典 |
| E2 | Siegel–Walfisz 定理 | 经典 |
| E3 | Bombieri–Vinogradov 定理 | 经典 |
| E4 | Rosser–Iwaniec 一维线性筛 | 经典 |
| E5 | Mertens 乘积定理 | 经典 |
| E6 | 陈景润定理定量形式 $S(N)\ge0.67C(N)N/\log^2N$ | Li–Cai；Wu 改进至 $0.899C_2$ |
| E7 | Burgess 角色和界 | 经典 |
| E8 | Vaughan 素数指数和估计 | 经典 |
| E9 | **算术张量几何**（OpenAI 2026-11/12） | 未消化；**本项目评估为不适用** |

---

## 二、已被否定的路线（REFUTED）

| 节点 | 内容 | 反例 / 原因 | 出处 |
|---|---|---|---|
| R1 | 逐点小窗口方案（$H=N^{1/4}$ 内保证配对） | 蕴含 $p_{\min}(N)\le N^{1/4}$，但 30.58% 偶数违反 | round2 |
| R2 | 独立扣除法（常数比较） | $K/3\ge(16/9)C_2=1.1736>0.899C_2=0.5935$ | round4 |
| R3 | 任何单因子权 | 覆盖成本 $81/170=0.4765>\log(49/32)=0.4261$ | round8 |
| R4 | 逐块非负上界 switching | 成本 $0.06207>\Delta=0.01413$，与分布水平无关 | round9 |
| R5 | 固定截断傅里叶补偿 | 加权模型使 $W_r=R_r=0$ 且保留全部主弧/次弧/均方估计 | round5 |
| R6 | 只凭除数信息的单边界 | 对照行 $\omega_0,\omega_*$ 除数精度相同但误差分居验收线两侧 | round11 |
| R7 | Type II 逐项取绝对值 | 同一条带有符号和 $o(H_a)$，绝对值 $\gg H_a\log X/\log\log X$ | round12 |
| R8 | 只改进重数（宽正组） | $\log(5/4)=0.2231>\log(111/110)=0.0091$，差 24.7 倍 | round16 |
| R9 | 照搬原筛水平做二阶矩 | 合并模数 $0.4425>1/3$（BV 平方根指数） | round16 |
| R10 | **算术张量几何用于当前障碍** | 四方案全部失败；GPT 结论：「所给 ATG 定理没有提供可用的负主项或超出 BV 范围的误差估计」 | round17 |
| R11 | 裸乘子密度推出真实加权和符号 | 两族平均权重差 $3/2$ 时 $(3/2)\log(3/2)-\tfrac12\log^23=0.004723>0$ | round18 ⚠️ **与外部材料重合** |
| R12 | **简写版 P9（缺 C2/C4）** | $U=10,h=11,s=13$：$R(143)=-\log143\ne\mu(11)\log13$ | round22 |
| R13 | **外包裸主项近似式当作已证常数** | $u=4$ 时 $d_4=0.04860839$，而近似给 $1/4=0.25$ | round22 |
| R14 | **外包带条能补 round21 反例** | round21 支撑满足 $P^-(n)>N^{1/5}$，故带条上任意 $J$ 与 $\nu$ 内积为零 | round22 |

---

## 三、当前核心缺口（CONJECTURE / 未完成）

### 缺口 G1：剩余集 $\mathcal C$ 的尾和（**最大缺口**）

需证
$$\sum_{b\in\mathcal C}F(N-ab)R(b)\le(1/100+c)H_a+(e^\gamma/12000)B_X\log X+o(H_a).$$

**当前状态**：round19 取得部分进展——两族可在所有小模数可逆类中匹配，对**几乎所有** $N$ 给出 $o(H_a)$，且三因子族剩余 $\ge1/4$ 未用。**未证明对每个 $N$ 成立。**

### 缺口 G2：$\Omega(N-ab)\le2$

round7 已证 $\Omega\le3$；round8 排除了均衡三因子；**非均衡三因子与 $\Omega=2$ 仍未控**。

### 缺口 G3：$\Omega(N-ab)=1$（即 $N-ab$ 为质数）

这是哥德巴赫猜想本身。

### 缺口 G4：有符号条件平均之差

round18 精确定位：需要的**不是裸乘子密度，而是两族的有符号条件平均之差**。
- 换元法：需控制 $\sum_d\lambda_d(E_{2,d}-E_{3,d})$
- 傅里叶法：需控制协方差项 $\sum_bK(b)f_b$

---

## 四、依赖图（文本形式）

```
StrongGoldbach (CONJECTURE)
  └─ G3: Ω(N-ab)=1  [= 猜想本身]
       └─ G2: Ω(N-ab)≤2
            └─ G1: 剩余集 C 尾和  ← 当前主攻
                 ├─ P6 (PAPER_PROOF): Ω≤3 逐点下界 c7=0.000663
                 │    └─ P5 (PAPER_PROOF): P^->X^{1/6} 逐点下界 0.196414
                 │         ├─ T9-T12 (LEAN_VERIFIED): 筛参数与常数
                 │         ├─ E3, E4 (EXTERNAL): BV、Rosser–Iwaniec
                 │         └─ P11 (PAPER_PROOF): 截短 a≤X^{5/32}
                 ├─ P9 (PAPER_PROOF): R(hs)=μ(h)log s
                 │    └─ P8 (PAPER_PROOF): 逐值公式
                 ├─ P10 (PAPER_PROOF): 密度差 κ=0.198>0
                 │    └─ R11 (REFUTED): 裸密度不足以定符号
                 ├─ G4: 有符号条件平均之差  ← 核心新信息需求
                 └─ R4, R6, R7, R8, R9 (REFUTED): 已排除的路线
```

---

## 五、奇偶性障碍检查（按指令第五节）

**当前方法是否仍受奇偶性障碍限制？** —— **是，尚未突破。**

| 判据 | 现状 |
|---|---|
| 获得了传统筛法缺乏的什么信息？ | 截断 Möbius 和的**逐值符号**（round13/17），这是经典筛法主项中不出现的 |
| 为什么能区分质数与某些合数？ | **尚不能**。当前只控制 $N-ab$ 的质因子**个数上界**（$\Omega\le3$），未区分 $\Omega=1$ 与 $\Omega=2,3$ |
| 经典奇偶性反例是否仍适用？ | **仍适用**。round11 的对照行 $\omega_*$ 表明：仅凭除数主项信息无法区分；round18 的反例表明裸密度优势不足以定符号 |
| 新结论如何严格推进最终猜想？ | 当前只推进到「逐点保证 $\Omega\le3$」，距 $\Omega=1$ 仍差三步（G1、G2、G3） |

> **明确记录**：找到大量负系数、改善权重、获得局部密度优势，**均不构成突破奇偶性障碍**。
> 经典奇偶性反例（round5 的加权模型、round11 的对照行）仍然适用。

---

## 六、执行层独立审查发现

| 编号 | 发现 | 影响 |
|---|---|---|
| A1 | **round13 的 $\mathcal E_2$ ⊂ round17 族 D（$k=2$）** | 重复计数风险；必须按 $k$ 奇偶分层（$k$ 偶正、$k$ 奇负） |
| A2 | $h_{\rm canonical}(b)$ 未必满足 C4（所有真因子 $\le U$） | 公式 $R(hs)=\mu(h)\log s$ 不适用时需显式检查 |
| A3 | $h$ 由 $b$ 唯一确定（$h=\prod_{p\mid b,p\le U}p$） | 唯一性成立 ✅ |
| A4 | 执行层转录 ATG 高斯公式漏根号（$2/\sqrt\pi$ 应为 $\sqrt{2\pi}$） | 已修正；由 round17 的 GPT 指出 |
| A5 | round11 GPT 声称 $1/100-3/256$ 严格小于 $-11/6400$ | 实为**恰好相等**，已记录修正 |
| A6 | **round17/18 的 P9/P10/R11 与外部借鉴包数值完全相同** | **不构成原创**；已改为「不主张优先权」 |
| A7 | 借鉴包称「负系数族」的「负」来自递推负号 $\mu(N-p)=-\mu((N-p)/s)$ | round17 的表述需补充：$U=10$ 的例子 $\mu$ 全为 $+1$ |
| A8 | 借鉴包裸主项近似 $-x/(u^2\log z)$ | **不能当作已证首项常数**（$u=4$ 时 $d_4=0.0486$ vs $0.25$） |
