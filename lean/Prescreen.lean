/-
  哥猜 1+1 研究：round2 方法三的关键引理（机器验证）

  对应 research/round2/README.md 结论 3 的证明核心。

  round2 断言（GPT）：
    通过预筛（避开所有 d<=H）后，N-p 至多有三个计重质因子（因为 (H+1)^4 > N）；
    若 N-p 只有两个质因子，则不可能有两个不同的因子都不超过 t（否则 N-p <= t(t-1) < N-H）。

  这里机器验证后一个不等式：
    若 m = a*b，a<b，a,b 均为质数，a > H，且 a,b <= t，则 m <= t*(t-1)。
    结合 m >= N - H（当 p <= H 时）即得矛盾。
-/
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

namespace Goldbach.Prescreen

/-- 关键不等式：若 a < b 且 b <= t，则 a*b <= t*(t-1)。
    这是 round2「两个质因子不可能都 <= t」的代数核心。 -/
theorem prod_le_of_lt (a b t : ℕ) (hab : a < b) (hbt : b ≤ t) :
    a * b ≤ t * (t - 1) := by
  have h1 : a ≤ t - 1 := by omega
  have h2 : b ≤ t := hbt
  calc a * b ≤ (t - 1) * t := Nat.mul_le_mul h1 h2
    _ = t * (t - 1) := by ring

/-- 推论：若 m = a*b（a<b<=t）且 m >= N - H > t*(t-1)，则矛盾。
    即 round2 的「不可能有两个不同因子都不超过 t」。 -/
theorem no_two_small_factors (N H a b t : ℕ)
    (hab : a < b) (hbt : b ≤ t) (hlt : t * (t - 1) < N - H)
    (hm : N - H ≤ a * b) : False := by
  have h1 : a * b ≤ t * (t - 1) := prod_le_of_lt a b t hab hbt
  omega

/-- round2 预筛的算术基础：若 m 避开所有 <=H 的质因子，且 (H+1)^4 > N >= m，
    则 m 至多有三个计重质因子。
    这里给出等价的乘法形式：若 m 有至少四个计重质因子且每个 > H，则 m >= (H+1)^4。 -/
theorem four_factors_ge (H m a b c d : ℕ)
    (ha : H < a) (hb : H < b) (hc : H < c) (hd : H < d)
    (hm : m = a * b * c * d) : (H + 1) ^ 4 ≤ m := by
  have h1 : H + 1 ≤ a := ha
  have h2 : H + 1 ≤ b := hb
  have h3 : H + 1 ≤ c := hc
  have h4 : H + 1 ≤ d := hd
  have hmul : (H + 1) * (H + 1) * (H + 1) * (H + 1) ≤ a * b * c * d := by
    have : (H+1)*(H+1) ≤ a*b := Nat.mul_le_mul h1 h2
    have : (H+1)*(H+1)*(H+1) ≤ a*b*(H+1) := Nat.mul_le_mul_right (H+1) this
    have : (H+1)*(H+1)*(H+1) ≤ a*b*c := le_trans this (Nat.mul_le_mul_left (a*b) h3)
    have : (H+1)*(H+1)*(H+1)*(H+1) ≤ a*b*c*(H+1) := Nat.mul_le_mul_right (H+1) this
    exact le_trans this (Nat.mul_le_mul_left (a*b*c) h4)
  rw [hm]
  calc (H + 1) ^ 4 = (H+1)*(H+1)*(H+1)*(H+1) := by ring
    _ ≤ a * b * c * d := hmul

/-- 逆否形式：若 (H+1)^4 > m，则 m 不可能有四个都 > H 的计重质因子。 -/
theorem no_four_large_factors (H m a b c d : ℕ)
    (hm4 : (H + 1) ^ 4 > m) (hm : m = a * b * c * d)
    (ha : H < a) (hb : H < b) (hc : H < c) (hd : H < d) : False := by
  have h := four_factors_ge H m a b c d ha hb hc hd hm
  omega

/-- round1 精确覆盖恒等式的算术核心（与 Obstruction.lean 互补）：
    若 m > 1 且 d | m，d 质数，d < m，则 m 为合数。
    即「有真质因子」蕴含「合数」。 -/
theorem composite_of_proper_factor (m d : ℕ) (hm_prime : Nat.Prime m)
    (hd_dvd : d ∣ m) (hd_lt : d < m) (hd2 : 2 ≤ d) : False := by
  have h : d = 1 ∨ d = m := Nat.Prime.eq_one_or_self_of_dvd hm_prime d hd_dvd
  rcases h with h1 | h2
  · omega
  · omega

end Goldbach.Prescreen
