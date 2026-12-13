# 第六轮研究纪要

- **日期**：2026-12-13
- **执行通道**：后台 GPT（`gpt-6.2-astra`，effort=xhigh，166.1 秒，4558 字符）
- **GPT 原始产出**：[`gpt_raw_output.md`](gpt_raw_output.md)
- **运行记录**：[`run_record.json`](run_record.json)
- **本轮唯一核心目标**：在 round5 的符号检验对上加独立约束 $P^-(N-ab)>X^{1/6}$，证逐点下界

> 本目录内容是**研究草稿**，不是已发表的数学结论。

---

## 一、本轮结论：**首个逐点下界（无例外集）**

记 $J>1$ 固定，$z=(\log X)^{2J}$，$w=X^{1/6}$，$\mathfrak S(N)=\prod_{\ell\mid N,\ \ell>2}(\ell-1)/(\ell-2)$。设 $L(N,r)$ 为通过符号检验且 $P^-(N-ab)>w$ 的质数对的 $\log b$ 权重和。

> **定理**。对每个偶数 $X<N\le2X$ 和每个符合条件的 $r$，一致有
> $$L(N,r)\ \ge\ \left(\frac43C_2\log\frac54-o_J(1)\right)\frac{X\mathfrak S(N)}{\log X},\qquad C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).$$
> 没有这种 $r$ 时，按题意取消符号条件，同一下界成立。

### 证明四步

**1. 筛水平与正裕量。** 对每个允许的 $a$，有 $Y=X/(4a)\ge X^{3/4}/4$。令 $Z=\lfloor w\rfloor+1$，使 $\ell<Z$ 恰等价于 $\ell\le w$。对固定 $A=4$ 取 $B$ 足够大，则 $D=X^{3/8}/(\log X)^B$ 对所有 $a$ 均落在长度尺度 $2Y$ 的 Bombieri–Vinogradov 水平内，且
$$s=\frac{\log D}{\log Z}=\frac94-O_B\!\left(\frac{\log\log X}{\log X}\right)>\frac{17}{8}>2.$$

**2. 局部密度与余项。** 若 $\ell\mid a$，则因 $a\nmid N$，不可能有 $\ell\mid N-ab$。若 $\ell\mid N$、$\ell\nmid a$、$\ell<Z$，则 $\ell\mid N-ab$ 要求 $b=\ell$，但 $b>Y>w$。故只需筛 $\ell\nmid aN$。对由这些素数组成的平方自由 $d$，条件 $d\mid N-ab$ 恰指定可逆类 $b\equiv Na^{-1}\pmod d$。于是
$$\sum_{\substack{Y<b\le2Y,\ b\text{ 质数}\\d\mid N-ab}}\log b=\frac{Y}{\varphi(d)}+E_a(d),\qquad
\sum_{\substack{d\le D\\(d,aN)=1\\\mu^2(d)=1}}|E_a(d)|\ll\frac{Y}{(\log X)^4}.$$
后式是 Bombieri–Vinogradov 定理的 $\vartheta$ 形式，在 $2Y,Y$ 两端相减。**定理对可逆剩余类取最大值，所以余项对当前的 $N$ 一致；平均的是 $d$，不是 $N$。**

**3. 筛乘积与正主项。** 置 $V_a(Z)=\prod_{\ell<Z,\ \ell\nmid aN}(1-1/(\ell-1))$。完整的奇素数乘积由恒等式 $1-1/(\ell-1)=(1-1/\ell)(1-1/(\ell-1)^2)$ 和 Mertens 乘积定理给出。去掉 $\ell\mid N$ 的因子引入 $\mathfrak S(N)$（其中 $\ell>w$ 的遗漏因子总乘积为 $1+O(1/w)$，因为这种质因子至多 $\log(2X)/\log w$ 个）；去掉 $a>z$ 至多再乘 $1+O(1/z)$。故一致有
$$V_a(Z)=(1+o_J(1))\frac{2e^{-\gamma}C_2\mathfrak S(N)}{\log w}.$$
应用经典 Rosser–Iwaniec 一维下界筛（其下界权绝对值不超过 $1$，故第二步的余项可直接使用），对固定 $a$ 所得粗糙值权重至少为
$$YV_a(Z)\bigl(f(9/4)-o(1)\bigr)-O\!\left(\frac{Y}{\log^4X}\right),\qquad f(9/4)=\frac{2e^\gamma}{9/4}\log\frac54>0.$$
这里用了 $2<s\le4$ 上的经典公式 $f(s)=2e^\gamma\log(s-1)/s$ 及其连续性。

**4. 对 $a$ 求和。** round5 已证的非剩余质数倒数和引理，扣除 $a\mid N$ 的至多 $\log(2X)/(z\log z)$ 后，给出 $\sum_{a\in\mathcal A_r(N)}1/a\ge1/2-o_J(1)$。故 $\sum_aY\ge(1/8-o_J(1))X$。删去 $b=r$ 的总代价至多 $X^{1/4}\log(2X)=o(X/\log X)$。代入 $\log w=(\log X)/6$，常数为 $\tfrac18\cdot12e^{-\gamma}C_2f(9/4)=\tfrac43C_2\log(5/4)$，证毕。$\square$

> **外部依赖**：只有 Mertens 定理、Bombieri–Vinogradov 定理、Rosser–Iwaniec 一维线性筛，以及 round5 已证的倒数和引理。**没有使用质数独立性假设。**

---

## 二、两个失败方法

### 方法一：直接截断容斥 —— 失败

不能直接把 $\sum_{d\mid(n,\prod_{\ell\le w}\ell)}\mu(d)$ 截到 $d\le D$ 当作下界。

**反例**：取三个不同质数 $\ell_i\in(w/2,w)$，令 $n=\ell_1\ell_2\ell_3t$，其中 $t>w$ 为质数。两两乘积均小于 $D$，三者乘积却大于 $D$，故截断和为 $1-3+3=1$，真实粗糙指示函数为 $0$。由素数定理可取 $t$ 使 $X<n<3X/2$。

### 方法二：以整数 $b$ 为底集，同时筛 $b$ 和 $N-ab$ —— 失败

固定 $a$，写 $Y=X/(4a)$，取 $Y<b\le2Y$。对 $\ell\nmid aN$，条件 $\ell\mid b(N-ab)$ 排除两个不同剩余类。对平方自由 $d$，记相应根数为 $\rho(d)$，逐类数整数给出主项 $Y\rho(d)/d$ 和误差 $O(\rho(d))$。因 $\rho(d)\le2^{\omega(d)}\le\tau(d)$，直接累加余项给出的水平为 $D_0=Y/(\log X)^C$。

**失败定位**：若用同一筛限并靠试除保证剩下的 $b$ 是质数，须筛到 $\sqrt{2Y}$；即使把水平放宽到 $Y$，仍有 $\log Y/\log\sqrt{2Y}<2$，**低于经典二维下界 $\beta$-筛的正值门槛**。失败的是这个**对称筛法**，并非所有使用整数底集的方法。

---

## 三、执行层验证

| 断言 | 结果 |
|---|---|
| 筛参数 $s=9/4>17/8>2$ | **2.25 > 2.125 > 2** ✅ |
| $f(9/4)=2e^\gamma\log(5/4)/(9/4)>0$ | **0.353275** ✅ |
| 主常数 $(4/3)C_2\log(5/4)$ | **0.196414** ✅ |
| 常数推导 $\tfrac18\cdot12e^{-\gamma}C_2f(9/4)=(4/3)C_2\log(5/4)$ | **两端均 0.196414，完全一致** ✅ |
| 失败定位 $N-ab=q^4$：$P^->X^{1/6}$ 但 $\Omega=4$ | q=101,103,107,109 全部确认 ✅ |

**Lean 机器验证**：[`../../lean/SieveParam.lean`](../../lean/SieveParam.lean)（0 error）
- `sieve_param_gt_two`：$9/4>2$
- `f_at_nine_fourth_pos`：$f(9/4)>0$
- `main_constant_identity`：主常数恒等式（抽象 $\gamma$ 后纯代数验证）
- `truncated_inclusion_exclusion`：$1-3+3=1$ 而真实指示为 $0$

---

## 四、尚未证明的关键引理（下一轮唯一目标）

在同一个 $L(N,r)$ 中再要求 $\Omega(N-ab)\le3$，证明剩余权重仍为 $\gg X\mathfrak S(N)/\log X$，其中 $\Omega$ 按重数计质因子。保留现有粗糙条件和逐点量词；不要求 $N-ab$ 为质数。

---

## 五、精确的失败定位

本轮原目标已证。向下一步推进时，
$$P^-(N-ab)>X^{1/6}\Rightarrow\Omega(N-ab)\le3$$
是**假的**，即使保留全部符号条件。

**反例**：取大质数 $q>3$，令 $X=q^4$，取 $a\equiv2\pmod3$ 的质数 $a\in(X^{1/8},2X^{1/8})$，再取 $b\equiv1\pmod3$ 的质数 $X/(4a)<b\le X/(2a)$（存在性由算术级数素数定理保证）。令 $N=X+ab$。则 $N$ 为区间内偶数，$r=3\mid N$，$a\nmid N$，且 $a$ 通过非剩余检验。然而 $N-ab=q^4$，其最小质因子为 $X^{1/4}>X^{1/6}$，而 $\Omega=4$。

> 这反驳的是逐项推论，不是下一轮的计数下界。

---

## 六、下一轮方向

单纯把筛限抬到 $(2X)^{1/4}$ 来排除四因子值行不通：即便逐行使用 $(X/a)^{1/2}$ 的分布水平，筛参数也小于 $2$。下一步应在已筛集合上使用按质因子数扣分的 **Richert 型权**。具体入口是对 $n=N-ab$、$y>(2X)^{1/4}$ 使用
$$\sum_{p^k\parallel n}k\left(1-\frac{\log p}{\log y}\right)_+\ge\Omega(n)-\frac{\log(2X)}{\log y}.$$
这样每个四因子坏值都有明确的最低扣分；待证的是**总扣分的上界常数是否小于本轮逐行下界常数**。

---

## 七、声明

- 本轮所有结论均**不证明哥德巴赫猜想**，也不主张文献首创。
- $L(N,r)$ **仍不是哥德巴赫配对**——它只保证 $N-ab$ 最小质因子 $>X^{1/6}$，即 $N-ab$ 是至多 5 个质因子之积（因为 $(X^{1/6})^6>2X$）。距离质数还有距离。
- 依赖的经典结果：Mertens 定理、Bombieri–Vinogradov 定理、Rosser–Iwaniec 一维线性筛、round5 的倒数和引理。
