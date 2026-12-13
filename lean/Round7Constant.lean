/-
  哥猜 1+1 研究：round7 的关键常数（机器验证）

  对应 research/round7/README.md 的核心。

  round7 的净系数正性 Δ > 0 等价于整数不等式
      49^81 > 64^64 * 17^17
  推导：
      Δ = log(49/32) - I(27/64, 1/3) > 0
      其中 I(27/64,1/3) = log 2 - (17/64) log(49/17)
      ⟺ log(49/32) - log 2 + (17/64) log(49/17) > 0
      ⟺ log(49/64) + (17/64) log(49/17) > 0
      ⟺ 64 log(49/64) + 17 log(49/17) > 0
      ⟺ log(49^81 / (64^64 * 17^17)) > 0

  另验证截短后倒数和仍为正所需的 log(8/5) < 1/2。
-/
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic

namespace Goldbach.Round7

/-- (1) 核心整数不等式：49^81 > 64^64 * 17^17。
    round7 的净系数 Δ > 0 完全依赖此式，不依赖浮点实验。 -/
theorem core_integer_inequality : 64 ^ 64 * 17 ^ 17 < 49 ^ 81 := by
  norm_num

/-- (2) 截短后倒数和仍为正所需：log(8/5) < 1/2。
    即 1/2 - log(8/5) > 0（round7 式 (2) 的关键因子）。
    证明：exp(1/2) = (exp(1/8))^4 ≥ (1+1/8)^4 = (9/8)^4 = 6561/4096 > 8/5。 -/
theorem log_eight_fifths_lt_half : Real.log (8 / 5 : ℝ) < 1 / 2 := by
  rw [Real.log_lt_iff_lt_exp (by norm_num)]
  have h1 : (9 / 8 : ℝ) ≤ Real.exp (1 / 8) := by
    linarith [Real.add_one_le_exp (1 / 8 : ℝ)]
  have h2 : (9 / 8 : ℝ) ^ 4 ≤ (Real.exp (1 / 8 : ℝ)) ^ 4 :=
    pow_le_pow_left₀ (by norm_num) h1 4
  have h3 : Real.exp (1 / 8 : ℝ) ^ 4 = Real.exp (1 / 2 : ℝ) := by
    rw [← Real.exp_nat_mul]
    norm_num
  have h4 : (8 / 5 : ℝ) < (9 / 8 : ℝ) ^ 4 := by norm_num
  linarith

/-- (3) 推论：1/2 - log(8/5) > 0。 -/
theorem half_sub_log_eight_fifths_pos : 0 < (1 / 2 : ℝ) - Real.log (8 / 5) := by
  linarith [log_eight_fifths_lt_half]

/-- (4) 截短指数关系：a ≤ X^{5/32} 时 Y = X/(4a) ≥ X^{27/32}/4。
    即 1 - 5/32 = 27/32，筛水平可提高到 α = 27/64。 -/
theorem truncation_exponent : (1 : ℚ) - 5 / 32 = 27 / 32 := by norm_num

/-- (5) 筛水平：α = 27/64 时 s = 6α = 81/32 > 2。 -/
theorem sieve_level_alpha : (2 : ℚ) < 6 * (27 / 64) := by norm_num

end Goldbach.Round7
