我只处理 round23 指定的联合相关命题：固定矩形子盒 \(B\)，研究方程
\[
a h s+pqt=N
\]
中 \(K(b)=c(h)w(s)\) 与三素数条件的真实相关；不会回到扩大负族、短除数水平或旧密度常数。第一步是把这个和式精确改写成可分析的双线性/多线性形式，并立刻检查这种改写是否真的利用了 \(K=c*w\) 而不是也适用于 round21 的任意 \(\nu\)。一个立即可检验的新结构出现了：把三素数条件写成乘积指数和后，round19 已有的 \(\sup_\theta|T_I(\theta)|\) 虽然仍不够，但这里的另一侧不是任意 \(F_X\)，而是
\[
P_B(\theta)=\sum_{(p,q,t)\in B}e(pqt\theta).
\]
由于 \(p<q<t\) 且素因子分解唯一，\(\|P_B\|_2^2\) 的对角碰撞是可精确控制的。这确实利用了三素数联合结构；不过初步量纲显示单纯的 \(L^\infty\!\times L^1\) 或 \(L^2\!\times L^2\) 仍差一个幂/至少 \(\sqrt a\) 量级，不能据此声称目标成立。我把 \(w(s)\) 的定义也纳入了联合条件，而不是把它当作“末质数”：由于 \(P^-(s)>U=X^{0.11}\)、\(s\asymp X^{0.889}/\mathrm{polylog}\) 且 \(s\) 平方自由，实际上 \(\Omega(s)\le 8\)。因此 round23 的相关和可**精确**拆成有限个 \(4+k\) 个素变量的方程
\[
a h r_1\cdots r_k+pqt=N,\qquad 1\le k\le8,
\]
并由 \(\log s=\sum_i\log r_i\) 保留权重。这避开了把 \(w(s)\) 错当成质数指示函数，也说明不能用一个低水平筛余项把 \(s\) 的粗糙性“近似掉”。下一步我在检查这些有限层中是否有至少一层能由现有多线性分布定理无条件覆盖，以及哪个层仍携带真正的新障碍。目前最重要的区分点已经很清楚：固定 \(p,q,h\) 后，目标不是一般的“短除数统计”，而变成一条二元线性关系
\[
ah\,s+pq\,t=N,
\]
其中 \(s\) 是 \(U\)-粗糙平方自由数、\(t\) 是素数。这个纤维化是 **\(K=c*w\) 特有的**，round21 的任意测试序列 \(\nu(b)\) 没有可对应的 \(h,s\) 纤维，因此它通过了本轮要求的“哪一步只对真实 \(K\) 成立”的判据。现在需要审查的是：现有素数分布定理是否足以在这条纤维上把 \(P^-(s)>U\) 保留下来。# Round23：联合三素数条件下真实乘子 \(K=c*w\) 的定点相关

## 本轮实际研究的问题

本轮只研究指定命题。令 \(B\subset\mathscr B_\varepsilon\) 为任意矩形子盒，定义

\[
S_B(N,a):=
\sum_{\substack{(p,q,t)\in B\\p<q<t\ {\rm prime}\\
b=(N-pqt)/a\in I\cap\mathbb Z}}
K(b),
\qquad K=c*w .
\]

目标是对所有允许的 \(N,a\) 一致证明

\[
\sup_B |S_B(N,a)|=o_\varepsilon(H_a).
\tag{23.1}
\]

本轮**没有证明 (23.1)**。得到的实质性进展是把它精确化成一个只对真实 \(K=c*w\) 有意义的二元纤维问题，并定量定位目前已知分布定理与该问题之间的缺口。

本轮没有使用 \(\mathcal B_-\)，没有增加 round15 的节省常数 \(c\)，没有使用族 D，因此不存在 A1 所指出的 \(k=2\) 重复计数；也没有调用 P9，所以 C4 问题没有被偷偷绕过。

工作区中用户给出的 `/workspace/goldbach-1-plus-1` 路径在当前执行环境不存在，因此本轮**没有实际运行 Lean，也没有修改项目文件**。以下没有任何新结果标为 `LEAN_VERIFIED`。

## 新发现的数学结论及精确前提

### 有限粗糙因子分层

**状态：PAPER_PROOF**

令

\[
w(s)=
\begin{cases}
\log s,& \mu^2(s)=1,\ P^-(s)>U,\\
0,&\text{otherwise},
\end{cases}
\qquad U=X^{11/100}.
\]

若 \(hs=b\in I\subset[Y,2Y]\)、\(t_h\in[0.1105,0.111]\)，则充分大的 \(X\) 下

\[
\Omega(s)\le 8.
\tag{23.2}
\]

事实上

\[
s\le \frac{2Y}{X^{0.1105}}
=\frac{X^{0.8895}}{2a},
\]

而若 \(\Omega(s)\ge9\)，由于 \(s\) 平方自由且所有素因子 \(>U\)，

\[
s>U^9=X^{0.99},
\]

矛盾。

因此 \(w\) 可以**精确而非筛近似地**拆成有限层：

\[
w(s)
=
\sum_{k=1}^{8}
\mathbf1_{\substack{s=r_1\cdots r_k\\
U<r_1<\cdots<r_k\ {\rm prime}}}
\sum_{j=1}^{k}\log r_j .
\tag{23.3}
\]

这避免了 round20 已否定的“以短除数数据替换真实权重”。

### 精确的 \(K\)-纤维化

**状态：PAPER_PROOF**

把卷积定义写开：

\[
K(b)=\sum_{hs=b}c(h)w(s).
\]

于是

\[
S_B(N,a)
=
\sum_{\substack{h,s,p,q,t\\
ahs+pqt=N\\
hs\in I,\ (p,q,t)\in B}}
c(h)w(s).
\tag{23.4}
\]

再固定 \(p,q,h\)。在当前尺度上 \(p,q\asymp X^{1/3+O(\varepsilon)}\)，而 \(a\) 为 polylog 大小、\(h\asymp X^{0.111}\)，故充分大 \(X\) 时

\[
(pq,ah)=1.
\]

因此每一纤维都是

\[
ah\,s+pq\,t=N,
\tag{23.5}
\]

其中 \(s\) 是平方自由 \(U\)-粗糙数，\(t\) 是素数。

等价地，

\[
t\equiv N(pq)^{-1}\pmod{ah},
\tag{23.6}
\]

而对任意素数 \(r\nmid ahpq\)，

\[
r\mid s
\quad\Longleftrightarrow\quad
t\equiv N(pq)^{-1}\pmod{ahr}.
\tag{23.7}
\]

**这是本轮第一次出现满足 round22 判据的信息：** (23.4)–(23.7) 明确使用真实乘子的给定卷积结构 \(K=c*w\)。它不能从 round21 对任意测试序列 \(\nu(b)\) 所满足的短除数估计推出。这里没有声称 round21 的具体 \(\nu\) 在抽象意义上绝不可能具有任何卷积表示；严格结论只是：此前关于 \(\nu\) 的假设并不提供 (23.4) 所需的指定 \(c,w\) 纤维。

### 模 \(a\) 预筛将朴素二范数障碍降到主尺度

**状态：PAPER_PROOF，使用 EXTERNAL_THEOREM：Siegel–Walfisz**

令

\[
G_{B,N,a}(b)
=
\mathbf1_{\{N-ab=pqt,\ (p,q,t)\in B,\ p<q<t\}} .
\]

唯一分解保证其系数为 \(0\) 或 \(1\)，且

\[
S_B=\sum_bK(b)G_{B,N,a}(b).
\tag{23.8}
\]

由于 \(a\) 本身是素数且 \(a\nmid N\)，对固定 \(p,q\)，条件
\(pqt\equiv N\pmod a\) 把 \(t\) 限制在一个非零剩余类。因为
\(a\le(\log X)^K\)，Siegel–Walfisz 可对这些剩余类一致使用。因此对固定矩形盒，

\[
\|G_{B,N,a}\|_2^2
=
\#\{(p,q,t)\in B:pqt\equiv N\bmod a\}
\ll_\varepsilon
\frac{X}{a\log^3X}.
\tag{23.9}
\]

这里的 \(1/a\) 非常重要：若忘掉 \(b\in\mathbb Z\) 已强迫
\(pqt\equiv N\pmod a\)，二范数估计会虚假地损失约 \(\sqrt a\)。

另一方面，由 \(U\)-粗糙数标准上界及 \(w(s)\le\log X+O(1)\)，

\[
\|K\|_2^2\ll Y\log X.
\tag{23.10}
\]

所以 Cauchy–Schwarz 给出

\[
|S_B|
\ll
\sqrt{Y\log X}
\sqrt{\frac{X}{a\log^3X}}
\asymp
\frac{X}{a\log X}
\asymp H_a
\tag{23.11}
\]

（忽略固定奇异因子常数）。

这是比最初直接 Fourier 二范数估计更精确的定位：**联合条件并没有造成一个幂次缺口；剩余缺口恰恰是把 \(O(H_a)\) 降为 \(o(H_a)\) 所需的真正相关性消除。**

### 直接筛纤维所要求的分布指数

**状态：PAPER_PROOF 的尺度计算；关于现有定理覆盖范围为 EXTERNAL_THEOREM**

若试图直接从 (23.5) 筛掉 \(s\) 中的素因子 \(r\le U\)，那么 (23.7) 要求处理素数 \(t\) 在模数

\[
q_{\rm fib}=ahr
\]

下的分布。最困难的单素因子已经在 \(r\asymp U\) 出现，此时

\[
q_{\rm fib}
\asymp X^{0.1105+0.11+o(1)}
=X^{0.2205+o(1)}
\]

至

\[
X^{0.221+o(1)}.
\]

由于 \(t\asymp X^{1/3+O(\varepsilon)}\)，相对于 \(t\) 的分布指数约为

\[
\frac{0.2205}{1/3}=0.6615,
\qquad
\frac{0.221}{1/3}=0.663.
\tag{23.12}
\]

2026 年 11 月 Runbo Li 的最新多线性模数结果中，双线性权达到 \(8/15\)，三线性权达到 \(145/266\approx0.5451\)，五线性权达到 \(3614/6353\approx0.5689\)，并指出随着因子数增加相关指数趋向经典 well-factorable 的 \(4/7\approx0.5714\)。这些都低于这里直接纤维筛自然要求的约 \(0.662\)。

因此：

\[
\boxed{\text{“固定 }p,q,h\text{ 后直接筛 }s\text{”不能由这些现成分布定理闭合。}}
\]

这**不是不可能性定理**。特殊模数 \(ahr\)、对 \(p,q,h\) 的联合平均、Buchstab 分解或新的 dispersion 结构仍可能绕开 (23.12)。

## 可以形式化的完整数学命题

以下三个命题不需要 Goldbach、RH、GRH 或概率独立假设。

**命题 A，状态：PAPER_PROOF**

设 \(X>1\)，\(U=X^{11/100}\)，
\(a\ge1\)，\(Y=X/(4a)\)，且

\[
X^{0.1105}\le h,\qquad
hs\le2Y,\qquad
\mu^2(s)=1,\qquad
P^-(s)>U.
\]

则充分大的 \(X\) 有

\[
\Omega(s)\le8.
\]

**命题 B，状态：PAPER_PROOF**

对任意有限集合 \(B\) 的有序不同素数三元组和任意有限支撑函数
\(c,w\)，若

\[
K(b)=\sum_{hs=b}c(h)w(s),
\]

则

\[
\sum_{\substack{(p,q,t)\in B\\
a\mid N-pqt}}
K\!\left(\frac{N-pqt}{a}\right)
=
\sum_{\substack{h,s,(p,q,t)\in B\\
ahs+pqt=N}}
c(h)w(s).
\tag{23.13}
\]

这是纯有限和重排，不涉及极限交换。

**命题 C，状态：PAPER_PROOF**

若 \((ah,pq)=1\)，则在满足 \(ahs+pqt=N\) 的整数上，对任何
\(r\nmid ahpq\)，

\[
r\mid s
\iff
t\equiv N(pq)^{-1}\pmod{ahr}.
\tag{23.14}
\]

其中逆元在 \(\mathbb Z/(ahr)\mathbb Z\) 中理解。

这三个命题合在一起把 round23 的未知部分精确压缩成：

> 控制素数 \(t\) 与粗糙变量 \(s\) 在同一条线性纤维
> \(ah s+pq t=N\) 上的**有符号 \(h\)-平均**，且必须从
> \(c(h)\) 的正负抵消中得到相对于 (23.11) 的 \(o(1)\) 节省。

## 自然语言证明或详细推导

先展开 \(K=c*w\)。所有和均有限，因此不存在 Fubini 或无限级数交换问题：

\[
\begin{aligned}
S_B
&=\sum_{(p,q,t)\in B}
\sum_{hs=(N-pqt)/a}c(h)w(s)\\
&=\sum_{h,s,(p,q,t)\in B\atop ahs+pqt=N}
c(h)w(s).
\end{aligned}
\]

这证明 (23.4)。

由于 \(w(s)\ne0\) 时 \(s\) 平方自由且 \(P^-(s)>U\)，写

\[
s=r_1\cdots r_k,\qquad U<r_1<\cdots<r_k.
\]

若 \(k\ge9\)，则

\[
s>U^9=X^{99/100},
\]

但另一方面

\[
s=\frac bh
\le\frac{2Y}{X^{0.1105}}
=\frac{X^{0.8895}}{2a},
\]

充分大 \(X\) 时两式冲突。因此 \(k\le8\)，且

\[
\log s=\sum_{j=1}^k\log r_j
\]

给出 (23.3)。这里没有使用筛法近似，也没有误差项。

再固定 \(p,q,h\)。从

\[
ah s=N-pqt
\]

得到

\[
pq\,t\equiv N\pmod{ah}.
\]

当 \((pq,ah)=1\) 时可逆，得到 (23.6)。进一步 \(r\mid s\) 当且仅当

\[
ahr\mid N-pqt,
\]

在 \((pq,ahr)=1\) 时正是 (23.7)。

二范数方面，最初容易犯的错误是把三素数乘积全部算入
\(\|G\|_2^2\)。但 \(b=(N-pqt)/a\) 为整数已经给出

\[
pqt\equiv N\pmod a.
\]

固定 \(p,q\) 后，这是 \(t\) 的单个可逆剩余类。由于
\(a\) 只有 polylog 大小，Siegel–Walfisz 给出所需的一致性，因此约只有 \(1/\varphi(a)\sim1/a\) 的三元组留下。Siegel–Walfisz 正是针对 polylog 级模数的一致素数算术级数估计；此处不需要假设 GRH。round23 的矩形盒仅改变各素变量的区间，分部相减即可处理。关于该经典输入，本项目原有 Literature 已列出；近期文献仍以 Bombieri–Vinogradov及其大模数推广为更强平均版本。

于是普通 Cauchy–Schwarz 已经从此前可能出现的 \(\sqrt a\) 损失降到恰好 \(H_a\) 尺度。反方审查后，这一步只能写成

\[
O(H_a),
\]

**绝不能写成 \(o(H_a)\)**：Cauchy–Schwarz 抛弃了 \(c(h)\) 的符号，恰好丢失了本轮真正需要的信息。

最后检查能否在每个 \(p,q,h\) 纤维上直接筛 \(s\)。哪怕只检测一个
\(r\asymp U\) 是否整除 \(s\)，素变量 \(t\) 的模数也升至
\(ahr\asymp X^{0.221}\)，相对于 \(t\asymp X^{1/3}\) 是约
\(t^{0.663}\)。目前检索到的 2026 年多线性大模数结果没有达到这个范围；Li 的论文明确把所取得的多线性指数列在约 \(0.545\)–\(0.569\)，极限参照点为 \(4/7\)。

这说明直接纤维筛的失败点已经从模糊的“parity barrier”细化为一个具体尺度：

\[
\boxed{ahU=X^{0.221+o(1)}
\quad\text{vs. 当前可直接调用的素数大模数范围。}}
\]

## 对应的 Lean 代码或具体形式化任务

**状态：尚未形式化；不是 LEAN_VERIFIED。**

本轮最值得形式化的不是解析估计，而是三个无分析依赖的代数节点。

第一项是 `rough_omega_le_eight`：

```lean
-- schematic only; not compiled in this round

theorem rough_omega_le_eight
    (X a h s : ℕ)
    (hX : X ^ 221 ≤ h ^ 2000)       -- rationalized h ≥ X^0.1105
    (hs_upper : 2 * a * h * s ≤ X)
    (rough : ∀ p, Nat.Prime p → p ∣ s → X ^ 11 < p ^ 100)
    (sqfree : Squarefree s)
    (Xlarge : ...)
    : s.factorization.support.card ≤ 8 := by
  ...
```

实际形式化时应避免实数幂，把所有指数乘到共同分母后改写成整数幂不等式，例如 \(0.1105=221/2000\)、\(0.11=11/100\)。

第二项是有限卷积展开：

```lean
theorem correlation_expand
    (K : ℕ → ℤ)
    (hweights sweights : ℕ → ℤ)
    (hK : ∀ b, K b = ∑ hs ∈ divisors b,
      hweights hs * sweights (b / hs))
    :
    -- finite restricted sum over p,q,t
    -- equals finite sum over h,s,p,q,t with a*h*s+p*q*t=N
    ...
```

第三项是纯模同余命题：

```lean
theorem fiber_prime_divisor_iff
    (a h p q r s t N : ℕ)
    (eqn : a*h*s + p*q*t = N)
    (cop : Nat.Coprime (p*q) (a*h*r))
    (hr : r ∣ s ↔ a*h*r ∣ a*h*s) :
    r ∣ s ↔ p*q*t ≡ N [MOD a*h*r] := by
  ...
```

形式化时应直接用 `Nat.ModEq` 与 `Nat.Coprime` 的逆元/消去引理，而不是引入除法。

本轮没有实际编译这些代码，因此状态只能是 `PAPER_PROOF → formalization task`。

## 主动发现的漏洞与反例

**漏洞一：REFUTED**

> “round19 的任意次弧小性，加上三素数条件，就自动得到 \(o(H_a)\)。”

错误。Fourier 写法

\[
S_B=\int T(a\theta)P_B(\theta)e(-N\theta)\,d\theta
\]

若直接使用 \(\|T\|_\infty\) 与 \(\|P_B\|_1\)，仍有幂次损失；用
\(L^2\times L^2\) 时，在正确纳入模 \(a\) 条件后只能降至
\(O(H_a)\)，没有 \(o(1)\) 因子。因此 round19 的对任意频率
log-saving 本身仍不足。

**漏洞二：REFUTED**

> “因为 \(w(s)\) 支持粗糙数，可用一个短截断除数筛近似它。”

这会重犯 round20 的错误。这里更强：\(s\) 的 \(\Omega\le8\) 分解本来就是有限且精确的，没有理由把它换成丢失质因子联合信息的短除数模型。

**漏洞三：REFUTED**

> “直接固定 \(p,q,h\) 后使用 Bombieri–Vinogradov 即可筛至 \(U\)。”

错误。检测 \(r\asymp U\) 已要求模数 \(ahr\asymp X^{0.221}\)，而素变量 \(t\) 只有约 \(X^{1/3}\)，即所需指数约 \(0.663\)。标准 BV 的 \(1/2\) 明显不够；检索到的最新多线性大模数结果也没有覆盖该尺度。

**漏洞四：已检查，无反例但需保留限制**

本轮“\(K\)-纤维化区别于 \(\nu\)”不能加强成“round21 的 \(\nu\) 绝无任何卷积表示”。我们没有证明后者。严格区别仅在于：本轮下一步可以使用**指定的**
\(c(h)\)、指定的粗糙平方自由 \(w(s)\) 以及其有限素因子分解，而 round21 的短除数假设没有这些信息。

**重复计数审查**

(23.3) 中一个 \(s=r_1\cdots r_k\) 出现 \(k\) 个“指定素因子”项，但对应权重总和恰为

\[
\sum_{j=1}^{k}\log r_j=\log s;
\]

因此这是权重分解，不是把 \(s\) 的贡献重复乘以 \(k\)。此外没有调用 round13 的 \(\mathcal E_2\) 或族 D，A1 风险本轮未触发。

## 与已有数学文献的关系

本轮检索的最相关新文献是 Runbo Li 2026 年 11 月的 *Primes in arithmetic progressions to large moduli with multilinear weights*。该工作研究的是带多线性模数权的素数算术级数分布，双线性权达到 \(x^{8/15-\varepsilon}\)，更高多线性结构给出约 \(0.545\)–\(0.569\) 的指数，并把 Type-II/Kloosterman 型估计作为关键工具。

这与 round23 有真实关系，因为 (23.7) 把问题变成了素数 \(t\) 对结构化模数 \(ahr\) 的分布；但其参数不直接落入上述现成结果的范围，所需自然指数约 \(0.662\)。

Matomäki–Teräväinen 对“模 \(q\) 的每个可逆类是否可由三个素数之积表示”建立了很强的三素数乘积结果，方法涉及素数角色和及乘法稠密模型。它说明三素数乘积的**乘法剩余类结构**确实可以比单素数更灵活，但其问题是表示给定剩余类，而本轮要求的是固定平移方程
\(ahs+pqt=N\) 中与指定符号权 \(c(h)w(s)\) 的定点相关，因此不能直接移植为 (23.1)。

经典 shifted ternary divisor 文献能够处理某些 \(d_3(n)d(n+h)\) 型相关并取得幂次误差；例如 Topaçoğullari 给出了统一于一定 shift 范围的 \(d_3\)-\(d\) 渐近。但把 \(d_3\) 换成“三个指定尺度的素因子”，同时另一侧换成平方自由粗糙权并要求每个 \(N\) 一致，是明显不同的算术对象。

因此没有发现一条现成文献定理可以直接推出 round23 目标，也没有发现应把本轮有限分层或纤维恒等式视为已有重大定理的依据。

## 对最终研究目标的实际贡献

本轮没有缩小 G1 的已证明误差，因此对 Strong Goldbach 的证明状态仍是：

\[
\boxed{\text{CONJECTURE，未证明。}}
\]

但 round23 的阻塞位置比 round22 更精确了。

此前只知道需要“直接处理三个素因子的联合条件”。现在可以写成：

\[
\boxed{
\text{必须在 }
ah\,s+pq\,t=N
\text{ 上利用 }c(h)\text{ 的符号，
同时保留 }P^-(s)>U.
}
\tag{23.15}
\]

而普通 Hilbert 空间估计已经做到正确主尺度 \(O(H_a)\)。因此下一步所需的不是再取得一个大幅幂次节省，而是证明一个真正的**渐近正交性**

\[
\frac{S_B(N,a)}{H_a}\longrightarrow0
\]

并保持对 \(N,a,B\) 一致。

### 奇偶性障碍检查

**获得了传统筛法缺乏的什么信息？**  
本轮新增的是 \(K=c*w\) 的真实纤维结构及 \(s\) 的精确有限素因子分层，而不是新的短除数统计。

**为什么这些信息能区分质数与某些合数？**  
目前仍不能区分最终的 \(\Omega=1\) 与 \(\Omega=2,3\)。它只允许区别“真实 \(K\)”与能够伪装短除数数据的任意 \(\nu\)。

**经典奇偶性反例是否仍适用？**  
是。round5、round11 的 parity 型反例没有被推翻。本轮也没有得到素数与奇数个合数之间的决定性判别。

**新结论如何严格推进最终猜想？**  
只推进了 G1 内部的任务定位：把未知相关从抽象
\(\sum_bK(b)f_b\) 具体化为 (23.15)，并证明朴素二范数已经达到但不能突破 \(H_a\) 主尺度。G2、G3 完全没有推进。

因此：

\[
\boxed{\text{本轮没有突破奇偶性障碍。}}
\]

## 下一轮最值得探索的具体问题

唯一值得继续的子问题应进一步收窄为下面这个 **CONJECTURE**：

对固定 balanced \(p,q\) 盒及 \(h\)-族，证明一个带符号的纤维 dispersion 估计

\[
\sum_{h} c(h)
\sum_{\substack{s,t\\
ah s+pq t=N\\
P^-(s)>U,\ \mu^2(s)=1\\
t\ {\rm prime}}}
\log s
=
o_\varepsilon(\text{对应主尺度})
\tag{23.16}
\]

在对 \(p,q\) 求和后仍对每个允许的 \(N,a\) 一致。

最关键的技术问题不是再把模数水平从 \(1/2\) 提高一些，而是：

\[
\boxed{
\text{能否先对 }h\text{ 的正负权 }c(h)
\text{ 做 dispersion，使 }r\le U
\text{ 的筛模数不以完整乘积 }ahr
\text{ 出现？}
}
\]

这正是下一轮应尝试的判据。若任何推导最终仍只得到

\[
\sum_{ahr}\bigl|\text{prime AP error}(ahr)\bigr|,
\]

那么它又退化成逐模取绝对值的路线，并被 (23.12) 的约 \(0.663\) 门槛阻塞；不应继续。

反之，真正的新进展必须在平方展开后保留类似

\[
c(h_1)c(h_2)
\]

的符号，并产生只对指定 \(c(h)\) 成立、对 round21 的任意 \(\nu\) 不成立的非对角消去。现阶段这是从 \(O(H_a)\) 降到 \(o(H_a)\) 最具体、且尚未被既有反例排除的缺口。