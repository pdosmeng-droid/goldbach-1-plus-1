# 第十三轮研究纪要

- **日期**：2026-12-13
- **执行通道**：后台 GPT（`gpt-6.2-astra`，effort=xhigh，280.1 秒，5092 字符）
- **GPT 原始产出**：[`gpt_raw_output.md`](gpt_raw_output.md)
- **本轮唯一核心目标**：round12 留下的尾和 $\sum_{d>X^{11/100},\ell>X^{1/100}}\mu(d)\Lambda(\ell)F(N-adt\ell)\le(1/100+o(1))H_a$

> **本轮未证明验收线。** 但首次在**原截断、原权 $F$** 下得到一个**有符号负估计**（显式子集上）。

---

## 一、核心结论

### 结论 1：尾系数的逐值公式（方法一）

沿用 round12 的行范围，记 $U=X^{11/100}$、$V=X^{1/100}$，设
$$R(b)=\sum_{\substack{d\ell t=b\\d>U,\ \ell>V}}\mu(d)\Lambda(\ell).$$
取质数区间 $\mathcal P=(X^{11/200},X^{1/18}]$。设 $b=ks$，$s>1$、$P^-(s)>U$，其中 $k$ 是 $\mathcal P$ 中一个质数或两个不同质数之积。则有**精确公式**
$$R(ps)=-\log p,\qquad R(p_1p_2s)=+\log s.\tag{1}$$

**证明**：由 $\sum_{d\mid m}\mu(d)=0$（$m>1$），
$$R(b)=-\sum_{\substack{\ell\mid b\\V<\ell<b}}\Lambda(\ell)\sum_{\substack{d\mid b/\ell\\d\le U}}\mu(d).$$
当 $k=p$ 时，仅 $\ell=p$ 的内和非零，值为 $1$。当 $k=p_1p_2$ 时，关键是 $p_1,p_2\le U<p_1p_2$：对每个 $\ell\mid s$ 的质数幂，内和恰为 $1-1-1=-1$；对 $\ell=p_i$ 则为零。再用 $\sum_{\ell\mid s}\Lambda(\ell)=\log s$ 即得。$\square$

> **第二式是「有小质因子就产生负修正」的具体反例**，且允许 $s$ 含重复质因子。
>
> **执行层独立核验**：取 $U=10,V=2,p=7,s=11\cdot13$ 得 $R(1001)=-1.94591015=-\log7$；取 $p_1=5,p_2=7$（$p_1p_2=35>U$）得 $R(5005)=+4.96284463=+\log143$。两式均精确成立。

### 结论 2：真实行上的净负界（方法二）

取 $I_0\subset I$ 使 $|I_0|\gg Y$、$b\asymp Y$、$N-ab\asymp X$。只取
$$n=N-ab=q_1q_2q,\qquad X^{1/6}<q_1<q_2\le X^{167/1000},$$
三者均为质数。写 $P=q_1q_2$、$J_P=(N-aI_0)/P$。此时 $q\asymp X/P\gg X^{666/1000}$，故 $F(n)=\eta_P\ge1/2$。定义 $\mathcal E_j$ 为此区域内满足 (1) 中 $k$ 恰有 $j$ 个质因子的 $b$，令 $\mathcal E=\mathcal E_1\cup\mathcal E_2$。

**筛水平是关键**：对 $j=1,2$ 分别取 $D_1=X^{27/100}$、$D_2=X^{221/1000}$。两种情形都严格满足
$$\max\{27/100+1/18,\ 221/1000+1/9\}<333/1000.$$
故 $akD_j$ 比 $(2X/P)^{1/2}$ 小一个固定幂次。对每个 $P$，Bombieri–Vinogradov 定理可对**全部 $k,d$ 合并后的模数**使用，不是对每个 $k$ 单独索取一次误差预算。

记
$$\mathcal V_1=\prod_{\ell\le U}(1-g_1(\ell)),\qquad B_X=\frac{\mathcal V_1}{\varphi(a)}\sum_P\eta_P\operatorname{Li}(J_P).$$
Mertens 定理给出 $\mathcal V_1\asymp\mathfrak S(N)/\log X$；又因 $q_i$ 区间的质数倒数和趋于 $\log(501/500)>0$，有 $B_X\log X\asymp Y\mathfrak S(N)/\log X\asymp H_a$。

现在对负项用一维线性**下界筛**，对正项用**上界筛**。记其标准函数为 $f,\mathcal F$。由 (1)、Mertens 定理及 $\log s\le\log(2X)$，得到
$$\frac{\sum_{b\in\mathcal E}F(N-ab)R(b)}{B_X\log X}\le-\frac{f(27/11)}{1800}+\frac{\mathcal F(221/110)}2\log^2\frac{100}{99}+o(1).\tag{2}$$

**常数比较不依赖数值实验**：$f(27/11)=(22e^\gamma/27)\log(16/11)$，$\mathcal F(221/110)<e^\gamma$。用 $\log(16/11)\ge5/16$、$\log(100/99)<1/99$，(2) 的右端小于
$$-e^\gamma\left(\frac{22\cdot5}{27\cdot16\cdot1800}-\frac1{2\cdot99^2}\right)+o(1)<-\frac{e^\gamma}{12000}+o(1).\tag{3}$$

> **正项也不是空集造成的假象**：同一个 $D_2$ 有 $221/110>2$，对 $\mathcal E_2$ 改用下界筛，因 $\log s\asymp\log X$，其正贡献本身就有 $\gg B_X\log X$。因此 (3) 比较的确实是两种真实贡献。

> **这是原截断、原权 $F$ 下的有符号估计**：在同时含正项和负项的显式子集 $\mathcal E$ 上，尾和至多为 $-cH_a$，其中 $c>0$ 与 $N,a,X$ 无关。这不是对照行的修正，也不需要把 Vaughan 截断移回小模数区。
>
> **尚不能控制的是 $\mathcal E$ 之外的正贡献。**

### 结论 3：补集上的双线性估计（方法三）——失败在非对角项

令 $G(b)=\mathbf1_{b\in I\setminus\mathcal E}F(N-ab)$，合并 $v=t\ell$，得 $c(v)=\sum_{\ell\mid v,\ell>V}\Lambda(\ell)\le\log v$。在二进块 $d\asymp D$、$v\asymp M$ 上，仅对 $v$ 作 Cauchy–Schwarz，块和 $S_{D,M}$ 满足
$$|S_{D,M}|^2\ll M\log^2X\left(DM+\sum_{d_1\ne d_2}\mu(d_1)\mu(d_2)\sum_{v\asymp M}G(d_1v)G(d_2v)\right).$$

对角部分开方再对块求和仅为 $O(YX^{-11/200}\log^3X)=o(H_a)$，因为 $DM\ll Y$、$D\gg U$。

> **失败在非对角项**：它同时涉及 $N-ad_1v$ 与 $N-ad_2v$ 的有序质因子结构；方法二的单个末质因子剩余类估计不给出这个相关和。将它逐项取绝对值只给出块和 $O(DM\log X)$ 的平凡尺度。

---

## 二、执行层验证

| 断言 | 结果 |
|---|---|
| **$R(ps)=-\log p$** | ✅ 独立核验：$R(1001)=-1.94591015=-\log7$ 精确成立 |
| **$R(p_1p_2s)=+\log s$** | ✅ 独立核验：$R(5005)=+4.96284463=+\log143$ 精确成立 |
| $27/100+1/18=0.325556<0.333$ | ✅ |
| $221/1000+1/9=0.332111<0.333$ | ✅ 筛水平够用 |
| $f(27/11)=(22e^\gamma/27)\log(16/11)=0.543772$ | ✅ |
| $\log(16/11)=0.374693\ge5/16$ | ✅ |
| $\log(100/99)=0.010050<1/99$ | ✅ |
| **常数比较：$-0.00016109<-e^\gamma/12000=-0.00014842$** | ✅ **严格成立** |

---

## 三、尚未证明的关键引理（下一轮唯一目标）

证明补集上的有符号尾和至多为
$$H_a/100+\frac{e^\gamma}{12000}B_X\log X+o(H_a).$$
由 (3)，这足以推出原验收式。

---

## 四、精确的失败定位

**没有得到方法三中非对角相关和的有效上界。**

尤其**不能把 $\mathcal E_1$ 的负号推广到有两个小质因子的 $b$**：当 $p_1p_2>U$ 时，被截掉的恰是 $\mu(p_1p_2)=+1$，尾系数因而变为 $+\log s$。

---

## 五、下一轮方向

保留 (1) 中的截断和 $\sum_{d\mid b/\ell,d\le U}\mu(d)$ 作为辅助变量，按哪些平方自由因子跨过 $U$ 对补集分组。优先检验这些组能否像 (2) 一样在同一底集主项下**成对比较**；目前只有上述窄区间的比较有严格符号。

---

## 六、声明

- 本轮所有结论均**不证明哥德巴赫猜想**，也不主张文献首创。
- 经典输入：Bombieri–Vinogradov 定理、Mertens 定理、Rosser–Iwaniec 一维线性筛、标准约数矩估计。
- **注意归一化**：这里的 $1/12000$ 是相对于 $B_X\log X$ 的常数，**不是**相对于 $H_a$ 的同一常数。因 $B_X\log X\asymp H_a$，量级可比但需注意。
