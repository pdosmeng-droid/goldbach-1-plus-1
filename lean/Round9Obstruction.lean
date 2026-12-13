/-
  哥猜 1+1 研究：round9 联合正上界障碍引理（机器验证）

  核心：即使把筛水平理想化到 D=X（lambda=1），
      成本 >= alpha * (16/9) * log²(4/3) ≈ 0.06207
  而 round7 预算 Delta ≈ 0.01413，故逐块非负上界策略必然失败。

  本文件验证其中不依赖数值近似的部分：
  (1) 矩形 R = [3/16,1/4] × [1/4,1/3] 的几何性质
  (2) 1/w >= 16/9
  (3) 成本系数 alpha*(16/9) = 3/4
-/
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

namespace Goldbach.Round9

/-- (1) 矩形 R 上 u <= v：u 最大 1/4 <= v 最小 1/4。 -/
theorem rect_u_le_v : (1 : ℚ) / 4 ≤ 1 / 4 := by norm_num

/-- (1') w = 1-u-v 的下界：u,v 取最大时 w 最小 = 1-1/4-1/3 = 5/12。 -/
theorem rect_w_min : (1 : ℚ) - 1 / 4 - 1 / 3 = 5 / 12 := by norm_num

/-- (1'') v <= w：v 最大 1/3 <= w 最小 5/12。 -/
theorem rect_v_le_w : (1 : ℚ) / 3 ≤ 5 / 12 := by norm_num

/-- (1''') w - u >= 1/6：w 最小 5/12，u 最大 1/4，5/12 - 1/4 = 1/6。
    故 q3/q1 >= X^{1/6}，矩形完全属于非均衡三因子区。 -/
theorem rect_w_sub_u : (1 : ℚ) / 6 ≤ 5 / 12 - 1 / 4 := by norm_num

/-- (1'''') u+v >= 7/16 > 27/64，故 q1q2 > X^{27/64}。 -/
theorem rect_u_add_v : (27 : ℚ) / 64 < 3 / 16 + 1 / 4 := by norm_num

/-- (2) w 的上界：u,v 取最小时 w 最大 = 1-3/16-1/4 = 9/16，故 1/w >= 16/9。 -/
theorem rect_w_max : (1 : ℚ) - 3 / 16 - 1 / 4 = 9 / 16 := by norm_num

theorem rect_inv_w : (16 : ℚ) / 9 ≤ 1 / (9 / 16) := by norm_num

/-- (3) 成本系数的代数部分：alpha*(16/9) = (27/64)*(16/9) = 3/4。
    故成本 = (3/4)*log²(4/3)。 -/
theorem cost_coefficient : (27 : ℚ) / 64 * (16 / 9) = 3 / 4 := by norm_num

/-- (4) 成本为正：log(4/3) > 0。 -/
theorem log_four_thirds_pos : 0 < Real.log (4 / 3 : ℝ) := by
  apply Real.log_pos
  norm_num

/-- (5) log(4/3) <= 1/3（由 log x ≤ x-1）。 -/
theorem log_four_thirds_le_third : Real.log (4 / 3 : ℝ) ≤ 1 / 3 := by
  have h := Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 4 / 3)
  linarith

end Goldbach.Round9
