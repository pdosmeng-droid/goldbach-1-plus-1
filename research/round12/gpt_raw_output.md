我会把所需负修正拆成两项：一项由对照权精确给出，另一项必须用真实的 \(\theta(b)\) 估计。这样可以检验 Vaughan 展开中的哪些项真正用到了 \(b\) 的乘法结构，以及剩余误差离 \(H_a/100\) 还有多远。固定前 \(k-1\) 个质因子后，条件 \(h\mid b\) 把末质因子放进模 \(ah\) 的一个剩余类。对 \(h\le X^{1/16}\)，Bombieri–Vinogradov 的范围够用。这是关于 \(b\) 的新信息，可以用来计算 Vaughan 的 Type I 项，且不必拆掉 \(F\) 中的排序条件。删去 \(n<X^{49/50}\) 的部分只造成幂次小误差；其余三、四因子值的末质因子至少为 \(X^{49/200}\)。这把可处理的 \(h\) 从 \(X^{1/16}\) 提到 \(X^{3/25}\)，也使一段逐项取绝对值会超出预算的 Type II 和，可以通过比较两个 Vaughan 截断严格消去。本轮算出了一个有确定符号的修正，但只算到 Vaughan 的 Type I 部分。对 round11 指定的对数幂大小的行，固定 \(F\) 不变，Type I 相对于 \(\omega_*\) 的修正为
\[
-\frac{M_3-M_4}{3}H_a+o(H_a)\ \le\ -\frac{3}{256}H_a+o(H_a).
\]
因此，剩余 Type II 项**不必再产生负主项**，只须证明其有符号总量不超过 \(H_a/100\)。下面把这项严格局限到 \(d>X^{11/100},\ \ell>X^{1/100}\) 的范围。本轮没有证明它满足验收线。

**方法一：从末质因子得到 \(b\) 的除数信息**
固定 \(J,K\)，取合格质数行 \((\log X)^{2J}<a\le(\log X)^K,\ a\nmid N\)。记 \(I\) 为原行区间，\(n=N-ab\)，\(A_h(I')=\sum_{b\in I',\,h\mid b}F(n)\)，其中 \(I'\subset I\) 为任意子区间。令
\[
D=X^{3/25},\qquad \rho(h)=\mathbf1_{(h,N)=1}\frac{\varphi(a)}{\varphi(ah)}.
\]
则对每个固定 \(B>0\)，一致有
\[
\sum_{h\le D}\tau(h)\sup_{I'\subset I}|A_h(I')-\rho(h)A_1(I')|\ll_{B,J,K}Y(\log X)^{-B}. \tag{1}
\]
这里是 \(h\mid b\)，不是 round11 反例所保留的 \(h\mid n\)。

**证明。** 先删去 \(n<X^{49/50}\)。这些 \(b\) 至多有 \(O(X^{49/50}/a+1)\) 个，每个 \(b\) 对左侧实际计数的总权至多 \(\sum_{h\mid b}\tau(h)\le\tau(b)^2=X^{o(1)}\)；参考项用 \(\sum_{h\le D}\tau(h)\rho(h)\ll(\log X)^{O(1)}\)，故可删。若 \((h,N)>1\)，则 \(h\mid b\) 迫使 \(n\) 有质因子 \(\le D<w\)，两项均为零。否则，对 \(k=3,4\) 按含重数的顺序固定前 \(k-1\) 个质因子，积记为 \(P\)。此时 \(\eta\) 已固定，末质因子 \(q\) 落在一个区间，且
\[
h\mid b\quad\Longleftrightarrow\quad q\equiv NP^{-1}\pmod{ah}.
\]
这是可逆类，因为 \(P\) 的所有质因子都大于 \(w>\max(a,D)\)。令 \(T=2X/P\)。非空区间满足 \(T\ge q\ge n^{1/k}\ge X^{49/200}\)，而 \(aD\le(\log X)^KX^{48/400}\)，严格低于 \(T^{1/2}\) 一个固定幂次。故可用带端点最大值的 Bombieri–Vinogradov 定理及部分求和，对模数 \(ah\) 求和。权 \(\tau(h)\) 由 Cauchy–Schwarz 吸收：若 \(E_h\) 为该模数的最大质数计数误差，则 \(\sum E_h\ll_C T/\log^C X\)，而平凡整数计数给出 \(\sum\tau(h)^2 E_h\ll T(\log X)^{O(1)}\)。模 \(ah\) 的积分主项恰为模 \(a\) 主项的 \(\rho(h)\) 倍。最后 \(\sum_P1/P=O(1)\)，由 Mertens 定理及 \(w=X^{1/6}\) 得到；选充分大的 \(C\) 即得 (1)。排序及 \(F\) 的阶梯边界均未放松。

**方法二：计算有符号 Type I 主项**
取 \(V=X^{1/100}\)，令 \(U=X^{1/100}\) 或 \(X^{11/100}\)。用 \(*\) 表示 Dirichlet 卷积，Vaughan 恒等式写为
\[
\Lambda=I_U+R_U,\qquad I_U=\Lambda_{\le V}+\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le V}*1,\qquad
R_U=\mu_{>U}*\Lambda_{>V}*1 .
\]
对两种 \(U\) 都有
\[
\sum_{b\in I}F(n)I_U(b)=\kappa A_1(I)+o(H_a),\qquad
\kappa=2C_2\mathfrak S(N)\left(1+\frac1{a(a-2)}\right). \tag{2}
\]

**证明。** 对 \(\rho(m)>0\)，设 \(S_m(U)=\sum_{d\le U}\mu(d)\rho(dm)/\rho(m)\)，\(L_1(U)=\sum_{d\le U}\mu(d)\rho(d)\log d\)。因 \(UV\le D\)，对两个卷积用 (1)，对 \(\log b\) 作部分求和。小项 \(\Lambda_{\le V}\) 至多贡献 \(O(V\log X)\)。于是 (2) 左侧等于
\[
\sum_{b\in I}F(n)\left[\log b\,S_1(U)-L_1(U)
-\sum_{\substack{m\le V\\\rho(m)>0}}\Lambda(m)\rho(m)S_m(U)\right]+o(H_a).
\]
关键是 \(S_m(U)\ll_C\log^{-C}X\) 对 \(m\) 一致，而 \(L_1(U)=-\kappa+O_C(\log^{-C}X)\)。为验证，令 \(c_m(p)=\rho(pm)/\rho(m)\)：在 \(p\mid N\) 时为零，在 \(p\nmid N,\ p\mid am\) 时为 \(1/p\)，其余为 \(1/(p-1)\)。于是 \(\mu(d)\rho(dm)/\rho(m)\) 是 \(\mu(j)/j\) 与一乘法函数 \(h_m\) 的卷积，其中
\[
h_m(p^i)=(1/p-c_m(p))p^{1-i}\quad(i\ge1).
\]
取 \(\sigma=1/\log\log X\)，则 \(\sum_j|h_m(j)|j^\sigma\ll(\log X)^{O(1)}\) 一致成立：普通质数的局部增量为 \(O(p^{-2+\sigma})\)；对 \(p\mid N\) 的 \(O(p^{-1+\sigma})\)，在 \((\log X)^2\) 处分开，用 Mertens 界和 \(\#\{p:p\mid N\}\ll\log X\) 即可。故卷积中 \(j>\sqrt U\) 的尾部即使带对数也小于任意负对数幂。对 \(j\le\sqrt U\)，经典素数定理的 Möbius 形式及部分求和给出 \(\sum_{k\le t}\mu(k)/k=O_C(\log^{-C}t)\)、\(\sum_{k\le t}\mu(k)\log k/k=-1+O_C(\log^{-C}t)\)，其中 \(t=U/j\)。这给出上述两式，且 \(\kappa=\sum_jh_1(j)=\prod_p(1-\rho(p))/(1-1/p)\)，化简即 (2)。由于 \(\sum_{m\le V}\Lambda(m)\rho(m)\ll\log^2 X\)，总误差仍为 \(o(H_a)\)。

在 \(F\) 的支撑上，除 \((n,N)>1\) 外，round11 的 \(\omega_0(n)=\kappa(1+O(1/w))\)；例外至多 \(O((Y/w+1)\log X)\) 个，因为必有某个 \(p\mid N,\ p>w\) 整除 \(b\)。所以 (2) 的中心确是 \(\sum F\omega_0\)。由 round11 的对照行积分，得到
\[
\frac{\sum_{b\in I} F(n)[I_U(b)-\omega_*(n)]}{H_a}
=-\frac{M_3-M_4}{3}+o(1). \tag{3}
\]
这是相对于指定对照权的负修正；它不是把 \(\theta(b)\) 当作独立随机权得到的。

**方法三：检验 Type II 能否取绝对值**
记 \(U_0=X^{1/100},\,U_1=X^{11/100}\)。由两次 (2) 和精确恒等式，\(\sum F(n)[R_{U_0}(b)-R_{U_1}(b)]=o(H_a)\)。但在同一条带 \(U_0<d\le U_1\) 中，若将 \(\mu(d)\) 换为 \(|\mu(d)|\)，总量却是 \(\gg A_1(I)\log X\)。

证明这个反差只需取不同质数 \(d,\ell\in(X^{1/100},X^{1/50}]\)，排除 \(N\) 的质因子。此时 \(d\ell\le X^{1/25}<D\)，由 (1)，这部分贡献为 \(A_1(I)\sum_{d,\ell}(\log\ell)\rho(d\ell)+o(H_a)\)。因 \(\rho(d\ell)\ge1/(d\ell)\)，而这段的质数倒数和趋于 \(\log2\)、带 \(\log\ell\) 的倒数和渐近于 \((\log X)/100\)，下界成立；删去对角线和 \(N\) 的质因子不影响主阶。由 round11 及 (2) 的中心比较，\(\kappa A_1(I)/H_a=M_3+M_4+o(1)\) 有正常数下界，且 \(\kappa\ll\log\log X\)。所以这里逐项绝对值的损失甚至是 \(\gg H_a\log X/\log\log X\)。这给出了具体反例：**同一条带的有符号和是 \(o(H_a)\)，其绝对值上界却不能用于 \(H_a/100\) 的预算。**

**本轮严格证明的部分**
得到真实 \(b\) 变量的除数估计 (1)、两个截断处相同的 Type I 主项 (2)，以及相对于 \(\omega_*\) 的负修正 (3)。外部输入为 Bombieri–Vinogradov 定理、经典带误差素数定理、Mertens 定理、初等约数界，以及题给的 round11 对照行定理。没有使用未证明的分布假设。

**尚未证明的关键引理（下一轮的唯一目标）**
令 \(U=U_1\)。扣除质数幂造成的 \(O(\sqrt X\log^2 X)=o(H_a)\) 后，原验收条件在 \(o(H_a)\) 精度下只剩
\[
\sum_{\substack{d> X^{11/100},\ \ell>X^{1/100}\\dt\ell\in I}}
\mu(d)\Lambda(\ell)\,F(N-adt\ell)\ \le\ (1/100+o(1))H_a .
\]
若要对所有充分大 \(X\) 按字面达到原来的 \(H_a/100\)，一个充分条件是将此处 \(1/100\) 换成严格较小的固定常数。

**精确的失败定位（哪一个不等式/逻辑步骤）**
方法一的 (1) 无法直接作用于剩余模数，因为每一项都有 \(d\ell>X^{3/25}\)。方法二若由 (3) 直接推出真实行满足验收线，就漏掉了整项 \(R_{U_1}\)。方法三证明了逐项取绝对值会毁掉已经可以严格验证的抵消；它没有证明更大模数上的有符号估计不可能。

**下一轮最值得研究的方向**
在剩余和中按 \(v=t\ell\) 合并为系数 \(\sum_{\ell\mid v,\,\ell>V}\Lambda(\ell)\)，保留 \(\mu(d)\) 的符号，估计 \(F(N-adv)\) 与这两个系数的相关。验收对象现在是明确的一个尾和：小模数部分及其负修正不需要重算。