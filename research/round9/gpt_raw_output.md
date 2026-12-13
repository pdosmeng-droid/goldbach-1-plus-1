我把本轮唯一目标收紧为：**为非均衡三因子区构造一个真正使用 \((q_1,q_2)\) 联合结构的逐行上界，并检验它能否压到 round7 的预算 \(\Delta H_a\) 以下。** 我会避免任何单因子权重重参数化，因为 round8 已经证明那条路在当前筛水平上方法级不可能。一个关键点已经浮现：\((q_1q_2)>X^{27/64}\) **并不自动禁止联合处理**。round8 的换元 \(q_3=q_0+ak\) 已经绕过了“把 \(q_1q_2\) 当作筛模数”的限制；真正的问题是，若覆盖整个非均衡区域，二维上线筛产生的指数区域积分不再有 \(O(\varepsilon^2)\) 的小面积。下面我先把这个常数障碍算成严格形式，再检验 Chen 式 switching 是否改变这个主常数。第二个结论更强：即使我“免费”把 switching 的分布水平理想化到 \(D=X^\lambda\) 且允许 \(\lambda=1\)，只要仍然是**对每个 \(q_1q_2\) 分块作非负的一维上线筛，再把各块相加**，一个显式指数矩形就已经需要至少约 \(0.08436H_a\) 的预算，而 round7 只有 \(\Delta H_a\)（\(\Delta\approx0.01413\)）。所以障碍不再是 \(27/64\) 的模数水平本身，而是“逐块正上界”的主项几何成本。# Round 9：联合 \((q_1,q_2)\) 信息的极限与新的严格障碍

本轮只研究一个核心目标：**能否利用 \((q_1,q_2)\) 的联合信息，把 round8 剩余的非均衡三因子贡献压到 round7 的逐行预算 \(\Delta H_a\) 以下，其中**
\[
\alpha=\frac{27}{64},\qquad 
\Delta\simeq 0.014130.
\]

结论是：**目标尚未证明，但得到一个比“\(q_1q_2>X^{27/64}\)”更强的方法级障碍。**  
真正失败的不是联合变量无法处理，而是只要仍采用“把不同 \((q_1,q_2)\) 块分别作非负上线筛，然后相加”的结构，即便把可用分布水平理想化到 \(D=X\)，一个显式的非均衡指数矩形本身就消耗至少
\[
0.06207\,H_a>\Delta H_a.
\]
因此，仅仅提高筛水平或换成 Bombieri–Vinogradov 型 switching 不足以完成 \(\Omega\le2\)。需要让**下界主项和三因子扣除项在同一个带符号权中发生结构性抵消**，而不能先得到 round7 的小正余量，再独立扣三因子。

Chen 的经典方法确实使用 switching 来处理“三个质因子”的坏项；现代 weighted-switching 框架也明确把“先得到 \(P_3\)，再通过交换变量控制三因子部分”作为核心机制。 本轮结果说明：在这里若把 switching 仅当作一个更强的**独立正上界**插入 round7，则常数仍然不够。

## 三种证明尝试与核心推导

### 方法一：固定 \(d=q_1q_2\) 的二维换元筛

沿用 round8 的换元。写
\[
n=N-ab=q_1q_2q_3,\qquad d=q_1q_2,
\]
并令
\[
q_3=q_0+ak,\qquad
b=\frac{N-dq_0}{a}-dk.
\]

这一点首先纠正了上一轮建议中的一个潜在误判：

> \(d=q_1q_2>X^{27/64}\) 并不意味着联合处理失效。

因为 \(d\) 在这里不是被塞进原线性筛的模数，而是成为线性式的系数。固定 \(d\) 后，可以直接对变量 \(k\) 的两条线性式作二维上线筛。round8 在均衡区域已经严格使用过这个机制。

问题变成：当把指数区域从
\[
q_3/q_1\le X^\varepsilon
\]
扩大到整个非均衡区域时，几何积分是否仍然小？

置
\[
u=\frac{\log q_1}{\log X},\qquad
v=\frac{\log q_2}{\log X},\qquad
w=\frac{\log q_3}{\log X},
\]
则
\[
u+v+w=1+o(1),\qquad
\frac16\le u\le v\le w.
\]

round8 的固定 \(d\) 上界导致的双质数倒数测度为
\[
\frac{du\,dv}{uv}.
\]

考虑整个有序三因子区域
\[
\mathcal T=
\left\{
\frac16\le u\le\frac13,\quad
u\le v\le\frac{1-u}{2}
\right\}.
\]
其几何质量为
\[
I_{\mathcal T}
=
\int_{1/6}^{1/3}
\frac1u
\log\frac{1-u}{2u}\,du>0.
\]

更重要的是，无需知道其精确值。取显式矩形
\[
\mathcal R=
\left[\frac{3}{16},\frac14\right]
\times
\left[\frac14,\frac13\right].
\]
对其中任意 \((u,v)\)，
\[
w=1-u-v\ge\frac5{12}>v,
\]
故 \(\mathcal R\subset\mathcal T\)，并且
\[
w-u\ge\frac16.
\]
因此这一整块都满足
\[
\frac{q_3}{q_1}\ge X^{1/6-o(1)},
\]
是非常明确的**非均衡区**。

同时
\[
u+v\ge\frac7{16}>\frac{27}{64}.
\]
所以整个矩形还满足
\[
q_1q_2>X^{27/64+o(1)}.
\]

这给出了主动寻找的尺度反例：例如指数型
\[
(q_1,q_2,q_3)
\asymp
\left(X^{1/4},X^{1/3},X^{5/12}\right)
\]
满足
\[
q_1q_2=X^{7/12+o(1)}>X^{27/64},
\qquad
q_3/q_1=X^{1/6+o(1)}.
\]
利用质数定理，可以在相应固定比例区间中选择真实质数，因此这不是一个仅形式上的指数三元组。

**失败的精确位置：**

均衡区成功依靠
\[
\iint_{\text{均衡区}}\frac{du\,dv}{uv}
=O(\varepsilon^2).
\]
但非均衡区包含固定正面积矩形 \(\mathcal R\)，且
\[
\iint_{\mathcal R}\frac{du\,dv}{uv}
=
\log\frac43\log\frac43
=
\log^2\frac43.
\]
这是固定正常数，不能通过令 \(\varepsilon\to0\) 消失。

所以方法一失败在
\[
O(\varepsilon^2)
\quad\longrightarrow\quad
\text{固定正主项}
\]
这一变化，而不是余项控制。

### 方法二：Chen 式 switching，以 \(q_3\) 的质数分布为底集

现在真正使用 \(q_3\) 的质性，而不是把 \(q_3\) 当普通整数筛掉。

固定
\[
a,\quad d=q_1q_2.
\]
由
\[
N-ab=dq_3
\]
知
\[
q_3\equiv Nd^{-1}\pmod a
\]
（在相关互素情形）。

筛 \(b=(N-dq_3)/a\) 的小质因子。若 \(\ell\nmid aNd\)，条件
\[
\ell\mid b
\]
等价于 \(q_3\) 落入模 \(a\ell\) 的一个允许剩余类。

这正是 switching 后的一维筛结构：底集已经是质数 \(q_3\)，只筛另一线性式。Bombieri–Vinogradov 给出质数在平均模数中的 \(1/2\) 型分布水平；Rosser–Iwaniec 线性筛在 \(1\le s\le3\) 的上线函数为
\[
F(s)=\frac{2e^\gamma}{s}.
\]
这种“prime base + linear sieve”的 switching 正是 Chen 型论证的标准构件。

设这一 switched sieve 的有效水平理想化为
\[
D=X^\lambda.
\]
Mertens 乘积给出
\[
V(z)\sim
\frac{2e^{-\gamma}C_2\mathfrak S(N)}{\log z},
\]
故线性上线筛的主项规模为
\[
F(s)V(z)
\sim
\frac{4C_2\mathfrak S(N)}
     {\lambda\log X}.
\]

由于目标计数带 \(\log b\) 而 \(q_3\) 在质数底集中，固定 \((u,v)\) 后还出现
\[
\frac1w
\]
的对数尺度因子。因此，把贡献换回 round7 的
\[
H_a=
\frac{4C_2Y\mathfrak S(N)}
     {\alpha\log X}
\]
单位，RI-switching 模板产生的局部上界成本为
\[
\frac{\alpha}{\lambda}
\frac{du\,dv}{uvw}.
\tag{1}
\]

现在只看上面的矩形 \(\mathcal R\)。

在 \(\mathcal R\) 中
\[
w=1-u-v\le
1-\frac3{16}-\frac14
=\frac9{16},
\]
因此
\[
\frac1w\ge\frac{16}{9}.
\]
于是由 (1)
\[
\frac{\text{矩形上界成本}}{H_a}
\ge
\frac{\alpha}{\lambda}
\frac{16}{9}
\log^2\frac43.
\tag{2}
\]

这是本轮最关键的严格常数计算。

即使给予极端乐观的
\[
\lambda=1,
\]
(2) 仍给出
\[
\frac{\text{成本}}{H_a}
\ge
\alpha\frac{16}{9}\log^2\frac43.
\]
代入
\[
\alpha=\frac{27}{64}
\]
得
\[
\boxed{
\alpha\frac{16}{9}\log^2\frac43
\approx0.06207
}.
\]

而 round7 的全部净预算只有
\[
\Delta\approx0.01413.
\]

因此
\[
0.06207>0.01413.
\tag{3}
\]

特别地，在真实的 Bombieri–Vinogradov 型
\[
\lambda\le\frac12+o(1)
\]
情形中，成本至少进一步翻倍到约
\[
0.12414H_a.
\]

所以这里失败的并不是
\[
\lambda<27/64
\]
之类的水平问题。

即使假定一个远强于现有输入、达到 \(D=X\) 的理想分布定理，**逐 \((q_1,q_2)\) 块作非负一维上线筛的策略仍无法塞进 round7 的 \(\Delta H_a\) 预算。**

这是一个新的严格负面结论。

### 方法三：引入真正的二变量权，而不是独立扣除

既然逐块正上界失败，下一种自然尝试是构造带符号权
\[
W(u,v)
\]
同时参与原下界筛，使三因子项不是在最后被独立减去。

这与 Chen switching 的真正精神更接近：经典 Chen 论证不是单纯先证明一个很小的 \(P_3\) 余量，再用一个完全独立的正上界把所有 \(P_3\) 减掉，而是安排筛权与 switching，使不同主项的组合保持正值。相关现代工作也明确把 switching 与可调权函数联合优化，而非仅作为最后一个独立减项。

考虑最简单的二变量修正
\[
\mathcal W(n)
=
W_0(n)
-
\sum_{\substack{q_1q_2\mid n\\
(\log q_1/\log X,\log q_2/\log X)\in\mathcal R}}
\eta(q_1,q_2),
\qquad \eta\ge0.
\]

若为了消去矩形 \(\mathcal R\) 内的三因子值而要求逐点
\[
\sum_{q_1q_2\mid n}\eta(q_1,q_2)\ge1,
\tag{4}
\]
然后对右侧每一项分别应用方法二的正上界，那么 (2)-(3) 立即重现。

所以这种“形式上是二变量、估计时又拆成正项”的方案没有突破。

失败的精确逻辑步骤是：
\[
\sum_{q_1q_2}\eta(q_1,q_2)T(q_1,q_2)
\le
\sum_{q_1q_2}\eta(q_1,q_2)U(q_1,q_2),
\tag{5}
\]
其中每个
\[
U(q_1,q_2)\ge0
\]
由独立上线筛产生。

一旦使用 (5)，任何来自不同 \((q_1,q_2)\) 块之间的负相关、重叠或主项抵消都被彻底丢掉；矩形 \(\mathcal R\) 的固定正几何质量就重新出现。

因此，二变量权本身还不够。必须证明一个**整体的 signed asymptotic / signed sieve inequality**，不能逐块取绝对值。

这也准确指出需要增加什么新信息：

\[
\boxed{
\text{需要控制 }
\sum_{q_1,q_2}\eta(q_1,q_2)E(q_1,q_2)
\text{，而不是 }
\sum_{q_1,q_2}|\eta(q_1,q_2)E(q_1,q_2)|.
}
\]

也就是说，需要的是双线性或 dispersion 型的**有符号平均**，而非更高的单纯分布水平。

## 本轮严格证明的部分

本轮证明了如下新的方法级引理。

**联合正上界障碍引理。**  
沿用 round7 的截短
\[
a\le X^{5/32},
\qquad
\alpha=\frac{27}{64},
\]
考虑指数矩形
\[
\mathcal R=
\left[\frac3{16},\frac14\right]
\times
\left[\frac14,\frac13\right],
\qquad
w=1-u-v.
\]

则：

1. 对所有 \((u,v)\in\mathcal R\)，
   \[
   u\le v\le w,\qquad
   w-u\ge\frac16,
   \]
   故该矩形完全属于非均衡三因子区；

2. 同时
   \[
   u+v\ge\frac7{16}>\frac{27}{64},
   \]
   因而这一整块满足
   \[
   q_1q_2>X^{27/64+o(1)};
   \]

3. 若固定 \(q_1q_2\) 后，以质数 \(q_3\) 为底集，对
   \[
   b=(N-q_1q_2q_3)/a
   \]
   使用 Rosser–Iwaniec 一维上线筛，且有效筛水平记作
   \[
   D=X^\lambda,
   \]
   则该模板在 \(\mathcal R\) 上产生的归一化主项成本至少为
   \[
   \frac{\alpha}{\lambda}
   \frac{16}{9}\log^2\frac43.
   \]

因此即使理想化取
\[
\lambda=1,
\]
也有
\[
\frac{\text{成本}}{H_a}
\ge
\frac{27}{64}\frac{16}{9}\log^2\frac43
\approx0.06207
>
0.01413
\approx\Delta.
\]

故：

\[
\boxed{
\text{“固定 }q_1q_2\text{、逐块非负上线、最后求和”的 switching 模板}
}
\]
\[
\boxed{
\text{无法仅靠提高分布水平，把非均衡三因子扣到 round7 的预算内。}
}
\]

这里没有断言实际三因子贡献至少为 \(0.06207H_a\)；证明的是**这一特定正上界机制所输出的主项预算下限**。二者必须严格区分。

依赖的经典结果只有：质数定理、Mertens 乘积公式、Rosser–Iwaniec 一维线性筛及 Bombieri–Vinogradov 型质数平均分布。线性筛与 switching 在 Chen 型问题中的这些用法都有标准文献依据。

## 尚未证明的关键引理（下一轮的唯一目标）

下一轮不应再把核心目标写成泛泛的
\[
L_{\le2}(N,r)\gg
\frac{X\mathfrak S(N)}{\log X}.
\]

更精确、也更可能产生新信息的唯一目标应是：

> **带符号双线性 switching 引理。**  
> 构造一个显式二变量权
> \[
> \eta(u,v)
> \]
> 和与 round7 下界筛共享主项的权函数 \(W\)，使得三因子区域的联合修正项可写成
> \[
> \mathcal E_a
> =
> \sum_{q_1,q_2}
> \eta(q_1,q_2)E_a(q_1,q_2),
> \]
> 并证明一个不取逐项绝对值的估计
> \[
> \mathcal E_a=o(H_a)
> \quad\text{或至少}\quad
> \mathcal E_a<cH_a
> \]
> ，其中主项组合后的剩余常数严格为正。

关键要求是不能退化为
\[
|\mathcal E_a|
\le
\sum_{q_1,q_2}
|\eta(q_1,q_2)E_a(q_1,q_2)|,
\]
否则本轮的 \(0.06207>\Delta\) 障碍立即重新出现。

## 精确的失败定位（哪一个不等式/逻辑步骤）

方法一失败在几何量
\[
O(\varepsilon^2)
\]
消失：整个非均衡区包含固定正测度矩形，因此换元二维筛不再获得小参数。

方法二失败在主项常数比较
\[
\frac{\alpha}{\lambda}
\frac{16}{9}\log^2\frac43
<\Delta.
\]
即使令 \(\lambda=1\)，左边仍约为
\[
0.06207,
\]
而右边只有
\[
0.01413.
\]
所以失败不是 Bombieri–Vinogradov 的 \(1/2\) 水平；把水平提高到 \(1\) 仍失败。

方法三失败在取绝对值的步骤
\[
\left|
\sum_{q_1,q_2}\eta E_{q_1,q_2}
\right|
\le
\sum_{q_1,q_2}|\eta E_{q_1,q_2}|.
\]
这一步把真正可能有用的联合抵消全部抹掉，重新退化成方法二。

因此 round8 所指出的
\[
q_1q_2>X^{27/64}
\]
并非最终硬墙；本轮把硬墙进一步定位为：

\[
\boxed{
\text{非负、逐块、独立上界的几何主项成本大于现有正余量。}
}
\]

## 下一轮最值得研究的方向

下一轮应停止继续优化 \(27/64\)、\(D\)、\(z\) 或单个 Richert 参数。即使把这些参数理想化，本轮常数障碍仍然存在。

最值得研究的是**重新构造 round7 的权函数本身**，把 \(P_3\) switching 项同时放进下界权，而不是从已经很小的
\[
\Delta H_a
\]
中事后扣除。具体应从一个有限维、分段常数的二变量权
\[
\eta(u,v)
\]
开始，把指数三角形划分成若干矩形或梯形，对每块同时写出：

\[
\text{原线性筛正主项}
\;+\;
\text{switching 主项}
\;+\;
\text{联合误差}.
\]

首先解决一个最小可验证问题：**是否存在哪怕一个显式权函数，使合并后的主项常数严格为正，而不使用逐块绝对值上界。**

这一步若失败，就能给出更强的“整个 Chen-style 权类不够”的线性规划对偶证书；若成功，则会是从 \(\Omega\le3\) 向 \(\Omega\le2\) 真正不同于 round8 单因子框架的第一个严格突破。