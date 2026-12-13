# 第九轮研究纪要

- **日期**：2026-12-13
- **执行通道**：后台 GPT（`gpt-6.2-astra`，effort=xhigh，177.9 秒，8449 字符）
- **GPT 原始产出**：[`gpt_raw_output.md`](gpt_raw_output.md)
- **本轮唯一核心目标**：利用 $(q_1,q_2)$ 联合信息，把 round8 剩余的非均衡三因子贡献压到 round7 预算 $\Delta H_a$ 以下

> **本轮未证明目标。** 得到一个比「$q_1q_2>X^{27/64}$」更强的**方法级不可能定理**。

---

## 一、核心结论：联合正上界障碍引理

沿用 round7 的截短 $a\le X^{5/32}$、$\alpha=27/64$。考虑指数矩形
$$\mathcal R=\left[\frac3{16},\frac14\right]\times\left[\frac14,\frac13\right],\qquad w=1-u-v.$$

> **引理**。
> 1. 对所有 $(u,v)\in\mathcal R$，$u\le v\le w$，$w-u\ge1/6$，故该矩形完全属于**非均衡三因子区**；
> 2. 同时 $u+v\ge7/16>27/64$，故这一整块满足 $q_1q_2>X^{27/64+o(1)}$；
> 3. 若固定 $q_1q_2$ 后，以质数 $q_3$ 为底集，对 $b=(N-q_1q_2q_3)/a$ 使用 Rosser–Iwaniec 一维上线筛，有效筛水平记作 $D=X^\lambda$，则该模板在 $\mathcal R$ 上产生的归一化主项成本至少为
>    $$\frac{\alpha}{\lambda}\frac{16}{9}\log^2\frac43.$$

因此即使理想化取 $\lambda=1$，也有
$$\frac{\text{成本}}{H_a}\ge\frac{27}{64}\frac{16}{9}\log^2\frac43\approx0.06207>0.01413\approx\Delta.$$

> **故「固定 $q_1q_2$、逐块非负上线、最后求和」的 switching 模板，无法仅靠提高分布水平把非均衡三因子扣到 round7 的预算内。**

这里没有断言实际三因子贡献至少为 $0.06207H_a$；证明的是**这一特定正上界机制所输出的主项预算下限**。二者必须严格区分。

---

## 二、三种方法的精确失败定位

### 方法一：固定 $d=q_1q_2$ 的二维换元筛 —— 失败在几何量

沿用 round8 的换元 $q_3=q_0+ak$、$b=(N-dq_0)/a-dk$。

**首先纠正 round8 建议中的一个潜在误判**：

> $d=q_1q_2>X^{27/64}$ **并不意味着联合处理失效**。

因为 $d$ 在这里不是被塞进原线性筛的模数，而是成为**线性式的系数**。固定 $d$ 后可以直接对变量 $k$ 的两条线性式作二维上线筛，round8 在均衡区已严格使用过该机制。

**失败定位**：均衡区成功依靠 $\iint_{\text{均衡区}}du\,dv/(uv)=O(\varepsilon^2)$。但非均衡区包含固定正面积矩形 $\mathcal R$，且
$$\iint_{\mathcal R}\frac{du\,dv}{uv}=\log^2\frac43,$$
这是**固定正常数**，不能通过令 $\varepsilon\to0$ 消失。失败在 $O(\varepsilon^2)\to$ 固定正主项这一变化，不是余项控制。

**主动寻找的尺度反例**：指数型 $(q_1,q_2,q_3)\asymp(X^{1/4},X^{1/3},X^{5/12})$ 满足
$$q_1q_2=X^{7/12+o(1)}>X^{27/64},\qquad q_3/q_1=X^{1/6+o(1)}.$$
由质数定理可在相应固定比例区间中选真实质数，故不是仅形式上的指数三元组。

### 方法二：Chen 式 switching，以 $q_3$ 的质数分布为底集 —— 失败在主项常数

由 $N-ab=dq_3$ 知 $q_3\equiv Nd^{-1}\pmod a$。筛 $b=(N-dq_3)/a$ 的小质因子：若 $\ell\nmid aNd$，条件 $\ell\mid b$ 等价于 $q_3$ 落入模 $a\ell$ 的一个允许剩余类。这是 switching 后的一维筛结构（底集已是质数 $q_3$，只筛另一线性式）。

设 switched sieve 的有效水平理想化为 $D=X^\lambda$。Mertens 乘积给出 $V(z)\sim2e^{-\gamma}C_2\mathfrak S(N)/\log z$，故线性上线筛主项规模为 $F(s)V(z)\sim4C_2\mathfrak S(N)/(\lambda\log X)$。由于目标计数带 $\log b$ 而 $q_3$ 在质数底集中，固定 $(u,v)$ 后还出现 $1/w$ 的对数尺度因子。换回 $H_a$ 单位，RI-switching 模板产生的局部上界成本为
$$\frac{\alpha}{\lambda}\frac{du\,dv}{uvw}.$$

在 $\mathcal R$ 中 $w\le9/16$，故 $1/w\ge16/9$。于是
$$\frac{\text{矩形上界成本}}{H_a}\ge\frac{\alpha}{\lambda}\frac{16}{9}\log^2\frac43.$$

**即使给予极端乐观的 $\lambda=1$**，代入 $\alpha=27/64$ 得 $\approx0.06207$；而 round7 全部净预算只有 $\Delta\approx0.01413$。

在真实的 Bombieri–Vinogradov 型 $\lambda\le1/2+o(1)$ 情形中，成本至少翻倍到约 $0.12414H_a$。

**所以失败的并不是 $\lambda<27/64$ 之类的水平问题**——即使假定达到 $D=X$ 的理想分布定理，逐块非负一维上线筛策略仍无法塞进 round7 预算。

### 方法三：引入真正的二变量权 —— 失败在取绝对值的步骤

构造带符号权
$$\mathcal W(n)=W_0(n)-\sum_{\substack{q_1q_2\mid n\\(\log q_1/\log X,\log q_2/\log X)\in\mathcal R}}\eta(q_1,q_2),\qquad\eta\ge0.$$
若为消去矩形内三因子值而要求逐点 $\sum_{q_1q_2\mid n}\eta(q_1,q_2)\ge1$，然后对右侧每一项分别应用方法二的正上界，则 (2)-(3) 的障碍立即重现。

**失败的精确逻辑步骤**：
$$\sum_{q_1,q_2}\eta(q_1,q_2)T(q_1,q_2)\le\sum_{q_1,q_2}\eta(q_1,q_2)U(q_1,q_2),$$
其中每个 $U(q_1,q_2)\ge0$ 由独立上线筛产生。一旦使用它，任何来自不同 $(q_1,q_2)$ 块之间的**负相关、重叠或主项抵消都被彻底丢掉**，矩形 $\mathcal R$ 的固定正几何质量就重新出现。

> **这准确指出需要增加什么新信息**：
> $$\boxed{\text{需要控制 }\sum_{q_1,q_2}\eta(q_1,q_2)E(q_1,q_2)\text{，而不是 }\sum_{q_1,q_2}|\eta(q_1,q_2)E(q_1,q_2)|.}$$
> 需要的是双线性或 dispersion 型的**有符号平均**，而非更高的单纯分布水平。

---

## 三、执行层验证

| 断言 | 结果 |
|---|---|
| 矩形上 $u\le v\le w$ | ✅ $u_{\max}=1/4\le v_{\min}=1/4$；$v_{\max}=1/3\le w_{\min}=5/12$ |
| $w-u\ge1/6$ | ✅ $5/12-1/4=1/6$，故 $q_3/q_1\ge X^{1/6}$，非均衡区 |
| $u+v\ge7/16>27/64$ | ✅ 故 $q_1q_2>X^{27/64}$ |
| $\iint_{\mathcal R}du\,dv/(uv)=\log^2(4/3)$ | ✅ $=0.082761$，固定正常数 |
| $1/w\ge16/9$ | ✅ $w_{\max}=9/16$ |
| **成本 $\alpha\cdot\frac{16}{9}\log^2\frac43$** | ✅ **$=0.062071$** |
| round7 预算 $\Delta$ | ✅ $=0.014130$ |
| **$0.062071>0.014130$** | ✅ **即使 $\lambda=1$ 也失败** |
| $\lambda\le1/2$ 时成本 | ✅ $\ge0.124141$ |

**Lean 机器验证**：[`../../lean/Round9Obstruction.lean`](../../lean/Round9Obstruction.lean)（0 error）
- `rect_u_le_v` / `rect_v_le_w` / `rect_w_sub_u` / `rect_u_add_v`：矩形几何性质
- `rect_w_max` / `rect_inv_w`：$1/w\ge16/9$
- `cost_coefficient`：$(27/64)(16/9)=3/4$，故成本 $=(3/4)\log^2(4/3)$
- `log_four_thirds_pos` / `log_four_thirds_le_third`：成本为正且有界

---

## 四、尚未证明的关键引理（下一轮唯一目标）

> **带符号双线性 switching 引理**。构造显式二变量权 $\eta(u,v)$ 和与 round7 下界筛共享主项的权函数 $W$，使三因子区域的联合修正项可写成
> $$\mathcal E_a=\sum_{q_1,q_2}\eta(q_1,q_2)E_a(q_1,q_2),$$
> 并证明一个**不取逐项绝对值**的估计 $\mathcal E_a=o(H_a)$ 或至少 $\mathcal E_a<cH_a$，其中主项组合后的剩余常数严格为正。

关键要求是不能退化为 $|\mathcal E_a|\le\sum_{q_1,q_2}|\eta(q_1,q_2)E_a(q_1,q_2)|$，否则本轮的 $0.06207>\Delta$ 障碍立即重新出现。

---

## 五、下一轮方向

停止继续优化 $27/64$、$D$、$z$ 或单个 Richert 参数——**即使把这些参数理想化，本轮常数障碍仍然存在**。

最值得研究的是**重新构造 round7 的权函数本身**，把 $P_3$ switching 项同时放进下界权，而不是从已经很小的 $\Delta H_a$ 中事后扣除。具体应从一个有限维、分段常数的二变量权 $\eta(u,v)$ 开始，把指数三角形划分成若干矩形或梯形，对每块同时写出
$$\text{原线性筛正主项}+\text{switching 主项}+\text{联合误差}.$$

**首先解决一个最小可验证问题**：是否存在哪怕一个显式权函数，使合并后的主项常数严格为正，而不使用逐块绝对值上界。

- 若失败，可给出更强的「整个 Chen-style 权类不够」的**线性规划对偶证书**；
- 若成功，则会是从 $\Omega\le3$ 向 $\Omega\le2$ 真正不同于 round8 单因子框架的第一个严格突破。

---

## 六、声明

- 本轮所有结论均**不证明哥德巴赫猜想**，也不主张文献首创。
- 本轮**未达成**原定目标（$\Omega\le2$），留下的是一个**方法级不可能定理**。
- 依赖的经典结果：质数定理、Mertens 乘积公式、Rosser–Iwaniec 一维线性筛、Bombieri–Vinogradov 型质数平均分布。
- Chen 经典方法确实使用 switching 处理三质因子坏项；现代 weighted-switching 框架也把「先得到 $P_3$，再通过交换变量控制三因子部分」作为核心机制。本轮结果说明：在这里若把 switching 仅当作一个更强的**独立正上界**插入 round7，则常数仍然不够。
