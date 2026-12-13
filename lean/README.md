# Lean 形式化验证

本目录的 Lean 文件由**执行层**（Claude）编写并验证，全部通过 `lean` 检查（0 error，0 sorry）。

## 环境

- Lean 4.33.1（`/root/.elan/bin/lean`）
- Mathlib v4.33.1（项目 `/workspace/oma/.oma/formal-conjectures` 已构建）
- 验证命令：`cd /workspace/oma/.oma/formal-conjectures && lake env lean <文件>`

## 文件

| 文件 | 验证的内容 | 定理数 | 状态 |
|---|---|---|---|
| `QuadLemma.lean` | round1 二次约束引理的代数核心 | 6 | ✅ 0 error |
| `Obstruction.lean` | 执行层发现的结构性障碍（合数必有 ≤√m 质因子） | 5 | ✅ 0 error |
| `Prescreen.lean` | round2 预筛引理（两因子不可能都 ≤t；四因子 ≥(H+1)⁴） | 5 | ✅ 0 error |

## 各文件验证的具体定理

### QuadLemma.lean
- `quad_identity`：$p=k^2+jk+r-jt$ 蕴含 $(2k+j)^2=j^2+4(jt-r+p)$
- `row_increment` / `row_increment_ge_sq`：同行下标增加 $u$ 时增量 $\ge u^2$
- `square_lower_bound` / `two_k_plus_j_sq_ge`：$j\ge3$ 时 $(2k+j)^2\ge4(j-2)t$
- `t_sq_sub_k_sq_dvd` / `dvd_reduction`：$(t-k)\mid(t^2-k^2)$，故 $d\mid N-p$ 蕴含 $d\mid r+k^2-p$

### Obstruction.lean
- `minFac_sq_le_of_not_prime`：合数最小质因子的平方 ≤ 自身（Mathlib `minFac_sq_le_self`）
- `prime_of_no_small_factor`：无 ≤√m 质因子 ⇒ 为质数
- `obstruction`：$N-p$ 非质数 ⇒ 存在质因子 $d$ 使 $d^2\le N-p$
- `uncovered_imp_prime`：$p$ 未被任何 $d^2\le N-p$ 的质因子命中 ⇒ $N-p$ 为质数
- `composite_has_small_factor`：合数必有 ≤√m 的质因子

### Prescreen.lean
- `prod_le_of_lt`：$a<b\le t$ ⇒ $ab\le t(t-1)$
- `no_two_small_factors`：round2「两质因子不可能都 ≤t」的代数核心
- `four_factors_ge`：四个 >H 的因子之积 ≥ $(H+1)^4$
- `no_four_large_factors`：逆否形式
- `composite_of_proper_factor`：有真因子 ⇒ 非质数

## 说明

这些验证覆盖的是各轮证明中的**纯整数代数核心**，不涉及质数分布的渐近估计。
数值与渐近部分见 `../experiments/` 与 `../research/roundN/README.md`。
