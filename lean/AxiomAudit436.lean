import Mathlib.Tactic
-- 载入被引入模块的核心定理（从文件复制签名验证）
theorem t_det_modEq {a b m n r s q N : ℤ}
    (h1 : m * n + N = a * q) (h2 : r * s + N = b * q) :
    b * m * n ≡ a * r * s [ZMOD N] := by
  rw [Int.modEq_iff_dvd]
  refine ⟨b - a, ?_⟩
  linear_combination a * h2 - b * h1

-- 验证我们的核心不等式在新版本仍成立
theorem t_core_integer : 64 ^ 64 * 17 ^ 17 < 49 ^ 81 := by norm_num

theorem t_sieve_param : (2 : ℝ) < 9 / 4 := by norm_num

theorem t_rect : (1 : ℚ) / 6 ≤ 5 / 12 - 1 / 4 := by norm_num

#print axioms t_det_modEq
#print axioms t_core_integer
#print axioms t_sieve_param
#print axioms t_rect
