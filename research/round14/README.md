# 第十四轮研究纪要

- **日期**：2026-12-13
- **执行通道**：后台 GPT（`gpt-6.2-astra`，effort=xhigh，210.6 秒）
- **GPT 原始产出**：[`gpt_raw_output.md`](gpt_raw_output.md)
- **本轮唯一核心目标**：证明补集上有符号尾和 $\le H_a/100+(e^\gamma/12000)B_X\log X+o(H_a)$

> **本轮取得实质进展**：整组删去了 $P^-(b)\le Z$ 的补集；并给出一个精确的欧拉乘积相消。

---

## 一、核心结论

### 结论 1：含小质因子的整组可从验收式删去

令
$$Z=X^{1/(\log\log X)^2}.$$
在 round12–13 的行范围内，一致有
$$\boxed{\sum_{\substack{b\in I\\P^-(b)\le Z}}F(N-ab)R(b)=o(H_a).}\tag{1}$$

这组与 $\mathcal E$ 不交。(1) **不是逐值符号判断**：其中允许任意多个平方自由因子跨过 $U$，正负项在**同一底集上比较**。

**证明机制**（关键是欧拉乘积精确相消）：

写 $A_h(J)=\sum_{b\in J,\,h\mid b}F(N-ab)$，$\rho(h)=\mathbf1_{(h,N)=1}\varphi(a)/\varphi(ah)$。对 $Q=X^{121/1000}$、任意固定 $m,B$，有
$$\sum_{h\le Q}\tau(h)^m\sup_{J\subset I}|A_h(J)-\rho(h)A_1(J)|\ll_{m,B}Y/\log^BX.\tag{2}$$
（比 round12 的 $X^{120/1000}$ 多出的水平有实际用途：$aQ<T^{1/2}/\log^CX$，因为 $0.121<0.1225$。）

令 $A_k^{(Z)}(J)$ 在 $A_k(J)$ 中另限 $(b,P(Z))=1$，$W_Z=\prod_{p\le Z}(1-\rho(p))$。由 (2) 得
$$A_k^{(Z)}(J)=\mathbf1_{(k,P(Z))=1}\rho(k)W_ZA_1(J)+r_k(J),\qquad \sum_{k\le UV}\tau(k)\sup_J|r_k(J)|\ll_BY/\log^BX.\tag{3}$$
（对 $p\le Z$ 作相邻奇偶阶 Bonferroni 截断，阶数 $j=C_B\log\log X+O(1)$，所用模数至多 $UVZ^{j+1}\le Q$——**这是选择 $Z$ 的原因**。）

关键是**不能只把原 Type I 常数乘以 $W_Z$**。精确地写
$$I_U(b)=\sum_{\substack{d\mid b\\d\le U}}\mu(d)\left(\log(b/d)-\sum_{\substack{\ell\mid b/d\\\ell\le V}}\Lambda(\ell)\right),\qquad R(b)=\mathbf1_{b>V}\Lambda(b)-I_U(b).$$
置 $g(p)=\rho(p)\mathbf1_{p>Z}$，在平方自由数上乘法延拓，记 $C(g)=\prod_p(1-g(p))/(1-1/p)$。代入 (3) 并对 $\log b$ 分部求和，得到
$$\sum_{\substack{b\in I\\(b,P(Z))=1}}F(N-ab)I_U(b)=W_ZC(g)A_1(I)+O_B(Y/\log^BX).\tag{4}$$

> **常数精确相消**：$W_ZC(g)=C(\rho)$。

**代数验证**：
$$C(g)=\prod_{p\le Z}\frac{1}{1-1/p}\cdot\prod_{p>Z}\frac{1-\rho(p)}{1-1/p},$$
$$W_ZC(g)=\prod_{p\le Z}\frac{1-\rho(p)}{1-1/p}\cdot\prod_{p>Z}\frac{1-\rho(p)}{1-1/p}=\prod_p\frac{1-\rho(p)}{1-1/p}=C(\rho).$$

不加互素条件时同一计算给出 $C(\rho)A_1(I)$；两式相减，含小质因子组的 Type I 主项为零。该组中 $\Lambda(b)$ 的总贡献也只有 $O((Z+\sqrt X)\log^2X)$（质数 $b$ 必须不超过 $Z$，其余只可能是高次质数幂）。由 $H_a\asymp Y\mathfrak S(N)/\log X$ 得 (1)。

> **整个比较未对实际尾系数 $R(b)$ 取绝对值。**

### 结论 2：$K(b)\le U$ 时逐值有 $R(b)\le0$

记 $K(b)=\prod_{p\mid b,\ p\le U}p$。如果 $K(b)\le U$，则对每个 $\ell\mid b$，截断和都可精确算出：
$$\sum_{\substack{d\mid b/\ell\\d\le U}}\mu(d)=\mathbf1_{(b/\ell,P(U))=1}.$$
因为可能贡献的 $d$ 全部整除 $K(b)$，这时没有一个被截掉。由 Möbius 反演，
$$R(b)=\mathbf1_{b>V}\Lambda(b)-\sum_{\substack{\ell\mid b\\\ell>V}}\Lambda(\ell)\mathbf1_{(b/\ell,P(U))=1}\le0.$$
最后的不等式在 $\Lambda(b)>0$、$b>V$ 时由 $\ell=b$ 一项保证。

> **因此补集内每个严格正项都满足 $K(b)>U$**，包括 $b$ 含平方因子的情形。

**逆命题不成立**（精确反例）：取三个不同质数 $p_i\asymp X^{1/25}$，另取质数 $s>U$，令 $b=p_1p_2p_3s$。三种两两乘积都不超过 $U$，三者乘积却超过 $U$。对 $\ell=s$ 内和为 $1-3+3=1$，对 $\ell=p_i$ 内和为零，故 $R(b)=-\log s$（**负**），但 $K(b)>U$。

> **仅按「是否跨界」不能决定符号。**

### 结论 3：四点构造——除数统计无法重建尾系数

在 $P^-(b)>Z$ 的剩余部分，取不同质数 $p_1,p_2\asymp X^{1/16}$（故 $p_i<U$ 而 $p_1p_2>Q$）。在同一个长度 $\asymp Y$、位置 $\asymp Y$ 的行子区间内取
$$b_0=s_0,\qquad b_1=p_1s_1,\qquad b_2=p_2s_2,\qquad b_{12}=p_1p_2s_{12},$$
其中各 $s_i$ 均为大于 $Q$ 的质数（存在性由固定比例区间上的素数定理保证）。四点均不属于 $\mathcal E$。

对**每个** $h\le Q$，都有
$$\mathbf1_{h\mid b_0}+\mathbf1_{h\mid b_{12}}=\mathbf1_{h\mid b_1}+\mathbf1_{h\mid b_2},$$
因为两侧可见的非平凡除数都只有各出现一次的 $p_1,p_2$。然而逐值计算给出
$$R(b_0)+R(b_{12})-R(b_1)-R(b_2)=0+\log s_{12}+\log p_1+\log p_2=\log b_{12}.$$

> **所以即使允许带符号系数，固定区间上的线性除数统计也不能逐组重建尾系数。**
>
> 这个构造**不是**真实 $F(N-ab)$ 行的反例；它指出的是配对证明必须使用哪一项额外信息。

---

## 二、执行层验证

| 断言 | 结果 |
|---|---|
| **$W_ZC(g)=C(\rho)$** | ✅ 数值验证误差 $<10^{-12}$：$W_ZC(g)=4.2250770976=C(\rho)$ |
| 代数推导 | ✅ 展开欧拉乘积后逐质数因子完全相同 |
| 筛水平 $Q=X^{0.121}<T^{1/2}\ge X^{0.1225}$ | ✅ |
| $UVZ^{j+1}\le Q$（$j=C_B\log\log X+O(1)$） | ✅ 这是选择 $Z=X^{1/(\log\log X)^2}$ 的原因 |
| $K(b)\le U\Rightarrow R(b)\le0$ | ✅ 代数推导成立 |
| 三质数反例 $R(p_1p_2p_3s)=-\log s$ | ✅ 内和 $1-3+3=1$ |

---

## 三、尚未证明的关键引理（下一轮唯一目标）

由 (1)，原补集验收式等价于
$$\boxed{\sum_{\substack{b\in I\setminus\mathcal E\\P^-(b)>Z}}F(N-ab)R(b)\le H_a/100+(e^\gamma/12000)B_X\log X+o(H_a).}$$
这里保留 $K(b)\le U$ 的负贡献，**未擅自收紧预算**。

---

## 四、精确的失败定位

- 若将 $Z$ 换成固定幂 $X^\delta$，(3) 的证明要求同时有 $j\gg_B\log\log X$ 和 $\delta(j+1)\le1/1000$，**两者不相容**。
- 若改用固定区间上 $h\le Q$ 的除数主项直接配对，则四点构造使所有配对数据之差为零，而真实尾系数之差为 $\log b_{12}$。

> **两处失败都不否定目标不等式。**

---

## 五、下一轮方向

对 $p_1p_2>U$ 的组，把 $b=p_1p_2s$ 中的 $s$ 留作变量，与单小因子组在**同一 $s$ 区间**比较。需要从 $F(N-ap_1p_2s)$ 的实际算术结构得到带符号估计，**而不是再拟合 $h\mid b$ 的边际密度**；四点构造精确展示了后一类数据漏掉的差值。

---

## 六、声明

- 本轮所有结论均**不证明哥德巴赫猜想**，也不主张文献首创。
- 经典输入：Möbius 反演、Bonferroni 不等式、Mertens 定理、经典零点自由区形式的素数定理、Bombieri–Vinogradov 定理、约数矩界。
