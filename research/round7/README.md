# 第七轮研究纪要

- **日期**：2026-12-13
- **执行通道**：后台 GPT（`gpt-6.2-astra`，effort=xhigh，153.8 秒，4315 字符）
- **GPT 原始产出**：[`gpt_raw_output.md`](gpt_raw_output.md)
- **运行记录**：[`run_record.json`](run_record.json)
- **本轮唯一核心目标**：在 round6 的 $L(N,r)$ 中再要求 $\Omega(N-ab)\le3$，仍证逐点下界

> 本目录内容是**研究草稿**，不是已发表的数学结论。

---

## 一、本轮结论：$\Omega\le3$ 的逐点下界

令 $L_{\le3}(N,r)$ 为 round6 的 $L(N,r)$ 加上 $\Omega(N-ab)\le3$ 后的权重和，$\Omega$ 按重数计。

> **定理**。对固定 $J>1$、所有充分大的 $X$、每个偶数 $X<N\le2X$ 和每个允许的 $r$，一致有
> $$L_{\le3}(N,r)\ge(c_7-o_J(1))\frac{X\mathfrak S(N)}{\log X},$$
> $$c_7=\frac{64C_2}{27}\left(\frac12-\log\frac85\right)\left(\log\frac{49}{64}+\frac{17}{64}\log\frac{49}{17}\right)>0.$$
> 没有 $r$ 时同样成立。

**关键**：在原统一筛水平 $3/8$ 上，Richert 扣分确实超预算；但**无需保留所有 $a$ 行**。截到 $a\le X^{5/32}$ 后，符号检验留下的质量仍为正，而筛水平提高到 $27/64$，足以反转常数比较。

### 三种方法共用的逐行估计

写 $l=1/6$、$w=X^l$、$Y=X/(4a)$、$n=N-ab$，其中 $Y<b\le2Y$，$b$ 为质数。设 $S_a$ 为该行满足 $P^-(n)>w$ 的原权重和。取 $D=X^\alpha/(\log X)^B$，其中 $\alpha=3/8$（全部行）或 $\alpha=27/64$（截短行）。以
$$H_a(\alpha)=\frac{4C_2Y\mathfrak S(N)}{\alpha\log X}$$
为单位。对固定 $l<u<\alpha$ 和非负有界分段光滑函数 $h$，记 $T_a(h)$ 为在 $S_a$ 中对每项额外乘上 $\sum_{q\mid n,\ w<q\le X^u}h(\log q/\log X)$ 的权重和（$q$ 只取质数）。则
$$\frac{S_a}{H_a(\alpha)}\ge\log(6\alpha-1)-o_J(1),\qquad
\frac{T_a(h)}{H_a(\alpha)}\le\int_l^u\frac{\alpha h(t)}{t(\alpha-t)}\,dt+o_J(1).\tag{1}$$

**证明 (1)**：两种水平都满足 $D\le\sqrt Y/(\log X)^{B-O(1)}$。下界由 round6 的逐行线性筛直接代入 $s=6\alpha+o(1)$ 得到，两种情形均在 $2<s<4$。

上界须重新检查：固定 $q\mid n$，若 $q\mid aN$，该行无贡献（因为 $a\nmid N$ 且 $b>q$）。其余 $q$ 指定一个可逆剩余类，底集主项为 $Y/(q-1)$。把粗糙条件放宽到只筛 $Z_q=(D/q)^{1/2}$ 以下；因 $(\alpha-l)/2<l$，有 $Z_q<w$，又因 $u<\alpha$，有 $Z_q>X^{c(u,\alpha)}$。水平 $D/q$ 的上界筛参数恰为 $2$。由 $F(2)=e^\gamma$ 和 round6 的筛乘积公式，该 $q$ 的上界主项为
$$(1+o_J(1))\frac{4C_2Y\mathfrak S(N)}{(q-1)\log(D/q)}.$$
筛余项对应模数 $m=qd\le D$ 的一个可逆类。每个 $m$ 至多含两个大于 $X^{1/6}$ 的不同质因子（因为 $D<X^{1/2}$），故合并所有 $q$ 的绝对余项只使 Bombieri–Vinogradov 界增加常数倍。取 $B$ 充分大，合计为 $O_h(Y/\log^4X)$，**不需对 $N$ 平均**。最后对 $q$ 用 Mertens 定理分部求和即得积分。$\square$

---

## 二、两个失败方法

### 方法一：按最小质因子直接剔除 —— 失败

若 $\Omega(n)\ge4$，则至少有一个质因子不超过 $(2X)^{1/4}$。对这些 $q$ 不加权地使用并集上界，在原水平 $\alpha=3/8$ 上，(1) 给出的扣分系数为
$$\int_{1/6}^{1/4}\frac{\alpha\,dt}{t(\alpha-t)}=\log\frac52>\log\frac54.$$

**失败定位**：不能靠删除平方因子来替代——取四个不同质数 $q_i\in(T,2T)$，令 $X=n=\prod_iq_i$，则对充分大 $T$，这个平方自由整数仍满足 $P^-(n)>X^{1/6}$ 且 $\Omega(n)=4$。

### 方法二：保留原统一水平，优化 Richert 参数 —— 失败

取 $y=X^\beta$，$1/4<\beta<\alpha$。对平方自由坏值 $\Omega(n)\ge4$，有 $\sum_{q\mid n}(1-\log q/\log y)_+\ge4-\log(2X)/\log y$。故 (1) 给出的归一化扣分上界主项系数为
$$I(\alpha,\beta)=\int_l^\beta\frac{\alpha}{t(\alpha-t)}\frac{\beta-t}{4\beta-1}\,dt.$$

**失败定位**（不必数值优化）：在 $t\le1/4$ 上，$(\beta-t)/(4\beta-1)$ 关于 $\beta$ 单调不增。只保留这段积分并用 $\beta=\alpha$ 压低被积函数，得
$$I(3/8,\beta)\ge\frac{\log(3/2)}{4-1/(3/8)}=\tfrac34\log\frac32>\log\frac54.$$

所以对这整族参数，所得扣分上界均超过 round6 预算。**这比较的是同一行质量下的主项系数，不是声称实际坏值有这么多。**

### 方法三：利用符号质量的分布截短 $a$ —— 成功

round5 倒数和引理已给出允许行的总质量至少为 $1/2-o_J(1)$。而被删区间中，即使把所有质数都计入，倒数和也只有 $\log(8/5)+o(1)$。因此
$$\sum_{\substack{a\text{ 允许}\\a\le X^{5/32}}}\frac1a\ge\frac12-\log\frac85-o_J(1)>0.\tag{2}$$

现在 $Y\ge X^{27/32}/4$，可用 $\alpha=27/64$。取 $\beta=1/3$，则每个平方自由坏值的最低扣分是 $1-O(1/\log X)$。非平方自由粗糙值另行删除：若 $q^2\mid n$，则 $w<q\le\sqrt{2X}$ 且 $q\nmid a$，所以逐行损失至多
$$\log(2X)\sum_{w<q\le\sqrt{2X}}(Y/q^2+1)\ll\log X\,(Y/w+\sqrt X)=o(Y/\log X).$$

于是可按重数处理 $\Omega$，没有把它偷换成不同质因子数。由 (1)，保留下来的逐行净系数至少为 $\Delta-o_J(1)$，其中
$$\Delta=\log\frac{49}{32}-I(27/64,1/3)=\log\frac{49}{32}-\left(\log2-\frac{17}{64}\log\frac{49}{17}\right)>0.$$

**最后的严格符号等价于整数不等式 $49^{81}>64^{64}17^{17}$，不依赖浮点实验。** 对截短行求和，用 $Y=X/(4a)$ 和 (2)，即得 $c_7$。$\square$

> **外部依赖**：Mertens 定理、Bombieri–Vinogradov 定理、Rosser–Iwaniec 一维线性筛、round5 的倒数和引理。

---

## 三、执行层验证

| 断言 | 结果 |
|---|---|
| $c_7>0$ | **0.000663** ✅ |
| $1/2-\log(8/5)>0$ | **0.029996** ✅ |
| $\log(49/64)+(17/64)\log(49/17)>0$ | **0.014130** ✅ |
| **整数不等式 $49^{81}>64^{64}17^{17}$** | **True**（log 比值 0.904300）✅ |
| $\Delta=0.014130>0$ | ✅，与整数不等式一致 |
| 方法一扣分 $\log(5/2)=0.916291>\log(5/4)=0.223144$ | ✅ 超预算 |
| 方法二 $\tfrac34\log(3/2)=0.304099>\log(5/4)$ | ✅ 超预算 |
| $c_7=0.000663 <$ round6 常数 $0.196414$ | ✅ 加约束后常数变小，合理 |

**Lean 机器验证**：[`../../lean/Round7Constant.lean`](../../lean/Round7Constant.lean)（0 error）
- `core_integer_inequality`：$49^{81}>64^{64}17^{17}$（`norm_num` 直接证明）
- `log_eight_fifths_lt_half`：$\log(8/5)<1/2$（用 $\exp(1/2)=(\exp(1/8))^4\ge(9/8)^4>8/5$）
- `half_sub_log_eight_fifths_pos`：$1/2-\log(8/5)>0$
- `truncation_exponent`：$1-5/32=27/32$
- `sieve_level_alpha`：$6\cdot(27/64)>2$

---

## 四、尚未证明的关键引理（下一轮唯一目标）

保留相同的符号条件、粗糙条件和逐点量词，把 $\Omega(N-ab)\le3$ 改为 $\Omega(N-ab)\le2$，证明权重仍为 $\gg X\mathfrak S(N)/\log X$。

**本轮没有证明这一点，更没有证明 $N-ab$ 为质数。**

---

## 五、精确的失败定位

本轮原目标已证。向两因子推进时，当前权在 $\beta=1/3$ 给三因子值的保证只有
$$3-\frac{\log(2X)}{\log y}=-O(1/\log X),$$
**不能归一化成单位扣分**。

这不是余项精度问题：三个质因子都接近 $X^{1/3}$ 时，每一项 $(1-\log q/\log y)_+$ 本来就接近零。

---

## 六、下一轮方向

单独处理三个质因子都接近 $X^{1/3}$ 的区间。将 $n=q_1q_2q_3$ 排序后，利用 $N-q_1q_2q_3=ab$ 中 $b$ 为真质数这一独立条件，尝试换元筛；首先要算清它对同一批截短行的净主项贡献。

**仅把本轮 Richert 权中的 $4$ 改成 $3$，无法控制这个区间。**

---

## 七、声明

- 本轮所有结论均**不证明哥德巴赫猜想**，也不主张文献首创。
- $L_{\le3}(N,r)$ **仍不是哥德巴赫配对**——它只保证 $N-ab$ 至多 3 个质因子（按重数）。距离质数（$\Omega=1$）还有两步。
- 依赖的经典结果：Mertens 定理、Bombieri–Vinogradov 定理、Rosser–Iwaniec 一维线性筛、round5 的倒数和引理。
