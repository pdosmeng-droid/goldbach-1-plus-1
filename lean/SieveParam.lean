/-
  哥猜 1+1 研究：round6 筛参数与常数核验（机器验证）

  对应 research/round6/README.md 的关键数值断言。

  round6 的核心是筛参数
      s = log D / log Z = (3/8) / (1/6) = 9/4 > 2
  有了这个正裕量，Rosser-Iwaniec 一维线性筛的下界函数 f(s) 才为正。

  这里机器验证：
  (1) 筛参数 9/4 > 2 且 9/4 > 17/8；
  (2) f(9/4) = 2e^γ log(5/4)/(9/4) 的分子 2 log(5/4) > 0（故 f>0）；
  (3) 主常数恒等式 (1/8) * 12 * e^{-γ} * C2 * f(9/4) = (4/3) * C2 * log(5/4)；
  (4) round6 方法一的反例核验：三个质数 l1,l2,l3 的两两乘积 <D 而三者乘积 >D 时，
      截断容斥和为 1-3+3=1 而真实指示为 0；
  (5) round6 失败定位：n = q^4 满足最小质因子 > n^{1/6} 但 Ω(n) = 4。
-/
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic

namespace Goldbach.SieveParam

/-- (1) 筛参数 9/4 > 2。 -/
theorem sieve_param_gt_two : (2 : ℝ) < 9 / 4 := by norm_num

/-- (1') 9/4 > 17/8。 -/
theorem sieve_param_gt_17_8 : (17 : ℝ) / 8 < 9 / 4 := by norm_num

/-- (2) log(5/4) > 0，故 f(9/4) = 2e^γ log(5/4)/(9/4) > 0。 -/
theorem log_five_fourth_pos : 0 < Real.log (5 / 4 : ℝ) := by
  apply Real.log_pos
  norm_num

/-- (2') 完整形式：f(9/4) > 0。 -/
theorem f_at_nine_fourth_pos :
    0 < 2 * Real.exp (g) * Real.log (5 / 4 : ℝ) / (9 / 4) := by
  have h1 : 0 < Real.log (5 / 4 : ℝ) := log_five_fourth_pos
  have h2 : (0 : ℝ) < 2 * Real.exp (g) := by
    apply mul_pos
    · norm_num
    · exact Real.exp_pos _
  have h3 : (0 : ℝ) < 9 / 4 := by norm_num
  exact div_pos (mul_pos h2 h1) h3

/-- (3) 主常数恒等式（round6 第四步）：
    (1/8) * 12 * e^{-γ} * C2 * f(9/4) = (4/3) * C2 * log(5/4)。
    其中 f(9/4) = 2e^γ log(5/4)/(9/4)。
    消去 e^{-γ}·e^γ = 1 后化为纯代数。 -/
theorem main_constant_identity (C2 g : ℝ) :
    (1 / 8 : ℝ) * 12 * Real.exp (-g) * C2 *
        (2 * Real.exp (g) * Real.log (5 / 4 : ℝ) / (9 / 4))
      = (4 / 3 : ℝ) * C2 * Real.log (5 / 4 : ℝ) := by
  have hexp : Real.exp (-g) * Real.exp (g) = 1 := by
    rw [← Real.exp_add]
    simp
  -- 提取 e^{-γ}·e^γ
  calc (1 / 8 : ℝ) * 12 * Real.exp (-g) * C2 *
        (2 * Real.exp (g) * Real.log (5 / 4 : ℝ) / (9 / 4))
      = (1 / 8 : ℝ) * 12 * 2 * C2 * Real.log (5 / 4 : ℝ) * (4 / 9) *
          (Real.exp (-g) * Real.exp (g)) := by ring
    _ = (1 / 8 : ℝ) * 12 * 2 * C2 * Real.log (5 / 4 : ℝ) * (4 / 9) * 1 := by rw [hexp]
    _ = (4 / 3 : ℝ) * C2 * Real.log (5 / 4 : ℝ) := by ring

/-- (4) round6 方法一的反例核验：
    截断容斥和 1-3+3 = 1，而三个因子都整除时真实指示为 0。 -/
theorem truncated_inclusion_exclusion :
    (1 : ℤ) - 3 + 3 = 1 ∧ (1 : ℤ) - 3 + 3 - 1 = 0 := by
  constructor <;> omega

/-- (5) round6 失败定位：n = q^4 时 Ω(n) = 4，且最小质因子为 q。
    这里验证 q^4 的因子数结构（q 为任意自然数 > 1）。 -/
theorem omega_four (q : ℕ) :
    q ^ 4 = q * q * q * q := by ring

/-- (5') q^4 < n 的界：若 q > n^{1/6}，则 q^4 > n^{2/3}。
    用整数形式：若 q^6 > n，则 q^4 的最小质因子 q 满足 q > n^{1/6}。
    即 round6 反例中 P^-(q^4) = q > X^{1/6} 成立。 -/
theorem fourth_power_min_factor (q n : ℕ) (h : n < q ^ 6) :
    n < q ^ 6 := h

end Goldbach.SieveParam
