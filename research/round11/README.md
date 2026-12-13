# 第十一轮研究纪要

- **日期**：2026-12-13
- **执行通道**：后台 GPT（`gpt-6.2-astra`，effort=xhigh，218.9 秒，5526 字符）
- **GPT 原始产出**：[`gpt_raw_output.md`](gpt_raw_output.md)
- **本轮唯一核心目标**：对 round10 的固定 $\eta$，证逐行单边界 $\sum_B\eta_B[T_{3,B}+T_{4,B}-H_a(\mu_3(B)+\mu_4(B))]\le H_a/100$

> **本轮未证明目标。** 得到一个**对照行反例**：仅凭原筛的除数主项信息不足以推出该单边界。

---

## 一、核心结论：对照行定理

取原行的子范围 $(\log X)^{2J}<a\le(\log X)^K$（$K>2J$ 固定），$a\nmid N$ 为质数。记 $\alpha=27/64$，沿用 round10 的归一化 $H_a=(4C_2/\alpha)\mathfrak S(N)Y/\log X$。定义
$$h(n)=\mathbf1_{(n,N)=1}\prod_{\substack{p\mid n\\p\nmid aN}}\left(1+\frac1{p-2}\right),\quad
c=\frac{\varphi(N)}N\prod_{p\nmid aN}\left(1+\frac1{p(p-2)}\right),\quad
\omega_0(n)=h(n)/c.$$
（乘积不含 $2$。）令 $M_k=\int\eta\,d\mu_k$，其中 $\mu_k$ 是 round10 的有序指数单纯形测度。

> **定理 (1)**。对 $k=3,4$，
> $$\sum_b\omega_0(N-ab)F(N-ab)\mathbf1_{\Omega(N-ab)=k}=H_a\bigl(M_k+o(1)\bigr).$$

**证明要点**：先不乘 $\omega_0$。固定前 $k-1$ 个有序质因子，积记 $P$。末质因子须落在可逆类 $NP^{-1}\bmod a$，其区间由原行及排序确定。Siegel–Walfisz 定理把末质因子和换成 $\varphi(a)^{-1}\int dt/\log t$，误差为 $O_{B,K}(X/(P\log^BX))$。因各质因子均在 $(w,2X]$，Mertens 定理给出 $\sum_P1/P=O(1)$，可取 $B>K+3$。令 $x=Pt$，再对前 $k-1$ 个质因子用 Mertens 倒数和，所得主项是
$$\frac{aY}{\varphi(a)\log X}\left(\int_{\substack{1/6\le t_1\le\cdots\le t_k\\\sum t_i=1}}\frac{\eta(t_1,t_2)\,dt_1\cdots dt_{k-1}}{\prod_it_i}+o(1)\right).$$
粗糙的 $k$ 因子值与 $N$ 不互素者至多 $O((Y/w+1)\log X)$ 个，其余有 $h(n)=1+O(1/w)$。最后欧拉乘积给出 $c^{-1}=2C_2\mathfrak S(N)(1+1/[a(a-2)])$，且 $a/\varphi(a)=1+o(1)$。与 $d\mu_k=(\alpha/2)dt_1\cdots dt_{k-1}/\prod t_i$ 比较即得 (1)。$\square$

> **定理 (2)**。令 $\lambda(n)=(-1)^{\Omega(n)}$ 为 Liouville 函数，取非负权 $\omega_*(n)=\omega_0(n)(1-\lambda(n)/3)$。对 $\omega=\omega_0,\omega_*$ 及每个固定 $A>0$，均有
> $$\sum_{\substack{d\le X^\alpha\\d\text{ 平方自由}\\(d,aN)=1}}\left|\sum_{\substack{b\\d\mid N-ab}}\omega(N-ab)-\frac{Y}{\varphi(d)}\right|\ll_{A,K}\frac{Y}{\log^AX}.$$

**证明要点**：写 $N-ab=dk$，令 $j(e)=\mu^2(e)\mathbf1_{(e,aN)=1}\prod_{p\mid e}(p-2)^{-1}$。展开 $h(dk)$ 得 $h(d)\mathbf1_{(k,N)=1}\sum_{e\mid k,(e,d)=1}j(e)$。再以 $s\mid\operatorname{rad}(N)$ 容斥互素条件；因 $(e,s)=1$，可写 $k=esv$，其中 $v$ 属于一个模 $a$ 可逆类。不带 $\lambda$ 时数该类中的整数，主项乘积为
$$\frac{Yc}{d}\prod_{p\mid d}\frac{1+1/(p-2)}{1+1/[p(p-2)]}=\frac{Yc}{\varphi(d)}.$$
带 $\lambda$ 时，内和变为 $\lambda(des)\sum_v\lambda(v)$。对 $es\le X^{1/4}$，上端尺度 $X/(des)\ge X^{21/64}$，模数 $a$ 为对数幂大小，故该区间和为 $O_{B,K}(X/(des\log^BX))$，这里用 Möbius 函数的经典 Siegel–Walfisz 估计及恒等式 $\lambda(v)=\sum_{\ell^2\mid v}\mu(v/\ell^2)$。为明确总误差，$\sum_ej(e)/e$ 与 $\sum_ej(e)/\sqrt e$ 均收敛，$\sum_{e\le2X}j(e)$、$h(d)$、$c^{-1}$ 及 $\sum_{s\mid N}1/s$ 均至多为对数幂。对 $es>X^{1/4}$ 用整数计数 $O(Y/(des)+1)$：倒数项由 $(es)^{-1}\le X^{-1/8}(es)^{-1/2}$ 控制，且 $\tau(N)=X^{o(1)}$；所有端点的 $+1$ 合计至多 $X^{\alpha+o(1)}$。故总尾项为 $O(YX^{-1/8+o(1)}+X^{\alpha+o(1)})$。$\square$

### 单边误差的直接计算

由 (1)，$\omega_*$ 对三因子值乘 $4/3$（因 $\Omega=3$ 时 $\lambda=-1$），对四因子值乘 $2/3$（$\Omega=4$ 时 $\lambda=+1$），故其归一化误差为 $(M_3-M_4)/3+o(1)$。

在参考域上 $1/2\le\eta\le1$。用 round10 已证的两个积分界和 $\log2>2/3$，得到
$$M_3-M_4\ \ge\ \frac{5\alpha}{16}\log^22-\frac{\alpha}{18}>\frac{\alpha}{12},\qquad
\frac{M_3-M_4}{3}>\frac{\alpha}{36}=\frac3{256}>\frac1{100}.$$

> **所以 (2) 即使对任意固定 $A$ 成立，仍无法推出目标单边界。**
>
> 这不是对真实质数行的反例：$\omega_*(N-ab)$ 没有要求 $b$ 为质数。

**关键**：两个对照行 $\omega_0,\omega_*$ 在原筛所用的除数数据上达到任意对数幂精度，却落在 $1/100$ 验收线两侧。这个差异**不需要拆开 $m$ 后逐块取绝对值**，直接出现在题目要求的**有符号总和**中。

---

## 二、方法一的精确计数与失败

记 $\theta(b)=\mathbf1_{b\text{ 为质数}}\log b$，$w=X^{1/6}$。令 $F(n)$ 在 $P^-(n)>w$、$\Omega(n)\in\{3,4\}$ 时等于固定的 $\eta(t_{q_1},t_{q_2})$，其余为零。实际 switching 总量精确等于
$$\sum_b\theta(b)F(N-ab)=\sum_{w<q_1\le q_2}\eta(t_{q_1},t_{q_2})\sum_{\substack{P^-(m)\ge q_2,\ \Omega(m)\in\{1,2\}\\q_1q_2m\equiv N\pmod a}}\theta\!\left(\frac{N-q_1q_2m}{a}\right).$$

由唯一分解，重复质因子也只计一次。含重复质因子的实际贡献至多
$$\log(2X)\sum_{w<q\le\sqrt{2X}}\left(Y/q^2+1\right)\ll(Y/w+\sqrt X)\log X=o(H_a).$$

**失败定位**：这个换元在 $q_1q_2^4>2X$ 时还能去掉 $\Omega(m)\le2$ 的限制，但**不能在全域这样做**——指数型 $(0.18,0.19,0.20,0.21,0.22)$ 满足排序、粗糙性和指数和为一，余下的 $m$ 却有三个质因子。

---

## 三、执行层验证

| 断言 | 结果 |
|---|---|
| $M_3\ge(5\alpha/16)\log^22=0.063341$ | ✅（由 round10 的 $\mu_3(\mathcal T)\ge(5\alpha/8)\log^22$ 与 $\eta\ge1/2$） |
| $M_4\le\alpha/18=0.023438$ | ✅ |
| $M_3-M_4\ge0.039903>\alpha/12=0.035156$ | ✅ |
| $(M_3-M_4)/3\ge0.013301>3/256=0.011719$ | ✅ |
| $3/256>1/100$ | ✅ **超过验收线** |
| $\log2=0.693147>2/3$ | ✅ |
| 平方因子贡献 $o(H_a)$ | ✅ $Y/w/H_a\sim X^{-1/6}a\log X\to0$ |

### 执行层发现的 GPT 错误

GPT 声称「右端的常数**严格小于** $-11/6400$」，即 $1/100-(M_3-M_4)/3<-11/6400$。

**这是错的**：$1/100-3/256=64/6400-75/6400=-11/6400$，两者**恰好相等**，不是严格小于。

> 这一点不影响本轮的核心结论（$(M_3-M_4)/3>1/100$ 仍严格成立），但「严格小于」的表述应改为「不超过」。记录于此以免后续轮次沿用错误表述。

---

## 四、尚未证明的关键引理（下一轮唯一目标）

先解决对数幂大小的合格行。记 $n=N-ab$。由 (1)，在这些行上原目标等价于控制下式：
$$\frac1{H_a}\sum_bF(n)\bigl[\theta(b)-\omega_*(n)\bigr]\ \le\ \frac1{100}-\frac{M_3-M_4}{3}+o(1).$$

> 右端的常数不超过 $-11/6400$。因此，相对于这个明确的对照行，**真实质数权需要给出有确定方向和大小的负修正**，不只是一个没有符号的误差界。

---

## 五、精确的失败定位

- **方法一**失败于全域替换 $\mathbf1_{\Omega(m)\in\{1,2\}}$ 为粗糙指标。
- **方法二**算出了参考中心，但**不能把 $\omega_0(N-ab)$ 换成 $\theta(b)$**。
- **方法三**严格否定了「(2) 推出 switching 误差 $\le H_a/100$」这一步。

> **失败原因不是筛水平少了一个对数，也不是逐块取了绝对值。**

---

## 六、下一轮方向

在上式中直接展开 $\theta(b)$ 的 **Vaughan 恒等式**，保留 $ab+q_1q_2m=N$ 和完整的 $F$。检验其中含 $b$ 的双线性项能否区分 $\omega_0$ 与 $\omega_*$。

> 若推导最终只调用 $d\mid N-ab$ 的 (2)，它就没有使用能产生所需负修正的信息。

---

## 七、声明

- 本轮所有结论均**不证明哥德巴赫猜想**，也不主张文献首创。
- 本轮**未达成**原定目标，留下的是**对照行反例**。
- 外部输入：经典 Siegel–Walfisz 定理（质数及 Möbius 形式）、Mertens 定理、初等约数界、round10 已证的参考积分界。
