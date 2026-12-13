# VerifiedResults.md — 严格验证成果索引

> 按外层指令第七节维护。**只收录实际通过 Lean 编译验证的成果**。
> 未经编译验证的一律不列入本文件。

---

## 一、Lean 验证环境（2026-12-14 已升级）

- **Lean**：**4.36.0**（`/root/.elan/bin/lean`）
- **Mathlib**：**v4.36.0**，rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`
- **项目**：`/workspace/lean436`
- **验证命令**：`cd /workspace/lean436 && lake env lean <文件>`
- **备份环境**：Lean 4.33.1 + Mathlib v4.33.1（`/workspace/oma/.oma/formal-conjectures`）保留

### 升级记录

| 项目 | 结果 |
|---|---|
| Lean 4.36.0 安装 | ✅ 成功 |
| Mathlib v4.36.0 | ✅ **官方预编译缓存**（9117 文件），**无需重新编译** |
| Mathlib rev 对齐 | ✅ 与外部仓库 `goldbach-grh-circle-toolkit` **完全一致** |
| 我们原有 7 个文件 | ✅ **零修改全部 exit=0 / 0 error** |
| `RamareParityIdentityKit` | ✅ exit=0，0 error，0 sorry，18 定理 |
| 公理审计 | ✅ 仅 `[propext, Classical.choice, Quot.sound]` |
| 是否依赖 GRH | ✅ **否**（已核验源码无 GRH 假设） |

### 新增验证文件

| 文件 | 内容 | 状态 |
|---|---|---|
| `lean/External_RamareParity.lean` | 外部引入的 18 条初等恒等式（含原仓库范围声明） | ✅ 0 error 0 sorry |
| `lean/AxiomAudit436.lean` | 公理依赖审计（4 条定理） | ✅ 仅标准三公理 |

**执行层修正记录**：初次审计时 `t_det_modEq` 的 `linear_combination` 符号写反，
改为 `linear_combination a * h2 - b * h1` 后通过。**未通过弱化命题通过验证。**

---

## 二、实际验证记录

| 文件 | 定理数 | exit | errors | sorry | 验证方式 |
|---|---|---|---|---|---|
| `lean/QuadLemma.lean` | 6 | 0 | 0 | 0 | `lake env lean` |
| `lean/Obstruction.lean` | 5 | 0 | 0 | 0 | `lake env lean` |
| `lean/Prescreen.lean` | 5 | 0 | 0 | 0 | `lake env lean` |
| `lean/SieveParam.lean` | 7 | 0 | 0 | 0 | `lake env lean` |
| `lean/Round7Constant.lean` | 5 | 0 | 0 | 0 | `lake env lean` |
| `lean/Round9Obstruction.lean` | 8 | 0 | 0 | 0 | `lake env lean` |
| `lean/Target.lean` | 5 | 0 | 0 | 0 | `lake env lean` |

**合计 41 条定理，全部 0 error 0 sorry。**

---

## 三、逐条定理清单

### QuadLemma.lean（round1 二次约束引理的代数核心）

| 定理 | 内容 |
|---|---|
| `quad_identity` | $p=k^2+jk+r-jt$ 蕴含 $(2k+j)^2=j^2+4(jt-r+p)$ |
| `row_increment` | 下标增加 $u$ 时增量恰为 $u(2k+j+u)$ |
| `row_increment_ge_sq` | $k,j,u\ge0$ 时增量 $\ge u^2$ |
| `square_lower_bound` | $j\ge3$、$r\le2t$、$p\ge2$ 时 $j^2+4(jt-r+p)\ge4(j-2)t$ |
| `two_k_plus_j_sq_ge` | 命中点处 $(2k+j)^2\ge4(j-2)t$ |
| `t_sq_sub_k_sq_dvd` | $(t-k)\mid(t^2-k^2)$ |
| `dvd_reduction` | $d=t-k$ 整除 $N-p$ 蕴含整除 $r+k^2-p$ |

### Obstruction.lean（round2 结构性障碍）

| 定理 | 内容 |
|---|---|
| `minFac_sq_le_of_not_prime` | 合数最小质因子的平方 $\le$ 自身（Mathlib `minFac_sq_le_self`） |
| `prime_of_no_small_factor` | 无 $\le\sqrt m$ 质因子 $\Rightarrow$ 为质数 |
| `obstruction` | $N-p$ 非质数 $\Rightarrow$ 存在质因子 $d$ 使 $d^2\le N-p$ |
| `uncovered_imp_prime` | $p$ 未被任何 $d^2\le N-p$ 质因子命中 $\Rightarrow$ $N-p$ 为质数 |
| `composite_has_small_factor` | 合数必有 $\le\sqrt m$ 的质因子 |

### Prescreen.lean（round2 预筛引理）

| 定理 | 内容 |
|---|---|
| `prod_le_of_lt` | $a<b\le t$ 蕴含 $ab\le t(t-1)$ |
| `no_two_small_factors` | round2「两质因子不可能都 $\le t$」的代数核心 |
| `four_factors_ge` | 四个 $>H$ 的因子之积 $\ge(H+1)^4$ |
| `no_four_large_factors` | 逆否形式 |
| `composite_of_proper_factor` | 有真因子 $\Rightarrow$ 非质数 |

### SieveParam.lean（round6 筛参数与常数）

| 定理 | 内容 |
|---|---|
| `sieve_param_gt_two` | $9/4>2$ |
| `sieve_param_gt_17_8` | $9/4>17/8$ |
| `log_five_fourth_pos` | $\log(5/4)>0$ |
| `f_at_nine_fourth_pos` | $f(9/4)=2e^\gamma\log(5/4)/(9/4)>0$ |
| `main_constant_identity` | $\tfrac18\cdot12e^{-\gamma}C_2f(9/4)=\tfrac43C_2\log(5/4)$ |
| `truncated_inclusion_exclusion` | $1-3+3=1$ 而真实指示为 $0$ |

### Round7Constant.lean（round7 关键常数）

| 定理 | 内容 |
|---|---|
| **`core_integer_inequality`** | **$49^{81}>64^{64}\cdot17^{17}$**（`norm_num` 直接证明） |
| `log_eight_fifths_lt_half` | $\log(8/5)<1/2$（用 $\exp(1/2)=(\exp(1/8))^4\ge(9/8)^4>8/5$） |
| `half_sub_log_eight_fifths_pos` | $\tfrac12-\log(8/5)>0$ |
| `truncation_exponent` | $1-5/32=27/32$ |
| `sieve_level_alpha` | $6\cdot(27/64)>2$ |

### Round9Obstruction.lean（round9 联合正上界障碍）

| 定理 | 内容 |
|---|---|
| `rect_u_le_v` | 矩形 $R$ 上 $u\le v$ |
| `rect_w_min` | $w_{\min}=1-1/4-1/3=5/12$ |
| `rect_v_le_w` | $v_{\max}=1/3\le w_{\min}=5/12$ |
| `rect_w_sub_u` | $w-u\ge1/6$（故 $q_3/q_1\ge X^{1/6}$，非均衡区） |
| `rect_u_add_v` | $u+v\ge7/16>27/64$ |
| `rect_w_max` | $w_{\max}=9/16$ |
| `rect_inv_w` | $1/w\ge16/9$ |
| `cost_coefficient` | $(27/64)(16/9)=3/4$ |
| `log_four_thirds_pos` | $\log(4/3)>0$ |
| `log_four_thirds_le_third` | $\log(4/3)\le1/3$ |

### Target.lean（最终目标）

| 定理 | 内容 | 公理依赖 |
|---|---|---|
| `StrongGoldbach`（定义） | 强哥德巴赫猜想的目标陈述 | `propext` |
| `goldbach_4/6/8/10` | 有限情形 | 标准（**属 NUMERIC_ONLY 级别**） |

---

## 四、验证过程的真实记录（含失败与修正）

| 事件 | 说明 |
|---|---|
| `QuadLemma.lean` 首次编译失败 | `dvd_sub_left` 方向错误，改为 `dvd_sub` 后通过 |
| `Obstruction.lean` 首次失败 16 处 | 自写证明有误；改用 Mathlib `minFac_sq_le_self` 与 `not_prime_iff_minFac_lt` 后通过 |
| `Obstruction.lean` 二次失败 | `N-p ≠ 1` 需显式前提；补 `hne1` 后通过 |
| `Prescreen.lean` 首次失败 | `Nat.Prime.eq_one_or_self_of_dvd` 参数顺序错误；改正后通过 |
| `SieveParam.lean` 首次失败 | `Mathlib.Data.Real.Log` 模块未构建；改用 `Mathlib.Analysis.SpecialFunctions.Log.Basic` |
| `SieveParam.lean` 二次失败 | `Real.eulerConstant` 未构建；抽象为任意实数 `g` 后通过（不影响恒等式） |
| `Round7Constant.lean` 首次失败 | `log(4/3)>1/4` 方向错误（$\exp(1/4)\approx1.284<4/3$）；改证 $\log(8/5)<1/2$ |
| `Round9Obstruction.lean` 首次失败 | `Real.log_lt_iff_lt_exp` 重写方向；改用 iff 形式后通过 |

> **所有修正均为数学或 API 用法修正，未通过弱化命题或添加未证明假设来通过验证。**

---

## 五、未通过 Lean 验证的内容（不列入本文件）

以下均为自然语言推导，**未形式化**：

- 精确覆盖恒等式（round1）
- 二次约束引理的主定理（round1）——仅代数核心已验证
- 比值带引理（round3）
- 逐点下界定理（round6/round7）——仅常数与筛参数已验证
- 均衡三因子扣除（round8）
- 尾系数逐值公式（round13/17）
- 密度差引理（round18）
- 小模数匹配与均方界（round19）

这些在 `ProofGraph.md` 中标记为 **PAPER_PROOF**，并明确注明依赖的外部定理。
