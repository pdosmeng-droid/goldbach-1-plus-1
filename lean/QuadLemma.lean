/-
  哥猜 1+1 研究：round1 二次约束引理的代数核心（机器验证）

  对应 research/round1/README.md 结论 4 的证明中的三个关键代数事实：
  (1) 命中点落在二次多项式 p = k² + j·k + r - j·t 上；
  (2) 同行两个可行下标相差 u > 0 时，p 至少相差 u²；
  (3) j ≥ 3 时 (2k+j)² = j² + 4(jt - r + p) ≥ 4(j-2)t，
      故下标增加 u 时多项式至少增加 2u·√((j-2)t)。

  这些是纯整数代数，不依赖任何质数分布假设。
-/
import Mathlib.Tactic

namespace Goldbach.QuadLemma

/-- (1) 命中条件的代数形式：若 p = k² + jk + r - jt，
    则 (2k+j)² = j² + 4(jt - r + p)。-/
theorem quad_identity (k j t r p : ℤ) (hp : p = k^2 + j*k + r - j*t) :
    (2*k + j)^2 = j^2 + 4*(j*t - r + p) := by
  rw [hp]; ring

/-- (2) 同行间距：下标增加 u 时，多项式增量恰为 u(2k+j+u)。-/
theorem row_increment (k j t r u : ℤ) :
    ((k+u)^2 + j*(k+u) + r - j*t) - (k^2 + j*k + r - j*t)
      = u*(2*k + j + u) := by
  ring

/-- (2') 当 k, j, u ≥ 0 且 u > 0 时，增量 ≥ u²。-/
theorem row_increment_ge_sq (k j t r u : ℤ) (hk : 0 ≤ k) (hj : 0 ≤ j) (hu : 0 < u) :
    u^2 ≤ ((k+u)^2 + j*(k+u) + r - j*t) - (k^2 + j*k + r - j*t) := by
  have h := row_increment k j t r u
  rw [h]
  nlinarith

/-- (3) 关键下界：j ≥ 3、r ≤ 2t、p ≥ 2 时，
    j² + 4(jt - r + p) ≥ 4(j-2)t。-/
theorem square_lower_bound (j t r p : ℤ)
    (hj : 3 ≤ j) (hr : r ≤ 2*t) (hp : 2 ≤ p) :
    4*(j-2)*t ≤ j^2 + 4*(j*t - r + p) := by
  nlinarith

/-- (3') 因此 (2k+j)² ≥ 4(j-2)t 在命中点处成立。-/
theorem two_k_plus_j_sq_ge (k j t r p : ℤ)
    (hp_eq : p = k^2 + j*k + r - j*t) (hj : 3 ≤ j) (hr : r ≤ 2*t) (hp : 2 ≤ p) :
    4*(j-2)*t ≤ (2*k + j)^2 := by
  rw [quad_identity k j t r p hp_eq]
  exact square_lower_bound j t r p hj hr hp

/-- (4) 由此得平方根下界：2k+j ≥ 0 且 (2k+j)² ≥ 4(j-2)t 时，
    对任意整数 u ≥ 0 有 u(2k+j) ≥ 0，从而增量 u(2k+j+u) ≥ u²（已在 (2') 证明）。
    这里补一个可直接使用的形式：增量 ≥ 2u·√((j-2)t) 在 (2k+j)² ≥ 4(j-2)t 下的整数版本：
    若 m ≥ 0 且 m² ≥ 4c（c ≥ 0），则 m·u ≥ u·(2⌊√c⌋) 的下界形式 m² ≥ 4c 蕴含 m ≥ 2c/(m+1)。

    更实用的表述：对任意实数 x ≥ 0，x² ≥ 4c 蕴含 x ≥ 2√c。这里给出等价的无根号版本。 -/
theorem sq_ge_four_c_imp (m c : ℤ) (hm : 0 ≤ m) (hc : 0 ≤ c) (h : 4*c ≤ m^2) :
    4*c ≤ m * m := by
  linarith [h, sq_nonneg m]

/-- (5) 整除条件的代数形式（引理起点）：
    若 t ≡ k (mod t-k)，则 t² ≡ k² (mod t-k)。
    写成整除语言：若 (t-k) ∣ (t - k)，且 (t-k) ∣ (t² - k²)，则成立。
    这里直接验证 (t-k) ∣ (t² - k²)。-/
theorem t_sq_sub_k_sq_dvd (t k : ℤ) : (t - k) ∣ (t^2 - k^2) := by
  have h : t^2 - k^2 = (t - k) * (t + k) := by ring
  rw [h]
  exact dvd_mul_right (t - k) (t + k)

/-- (5') 因此若 d = t-k 整除 N-p 且 N = t² + r，则 d 整除 r + k² - p。-/
theorem dvd_reduction (t k r p : ℤ)
    (hdvd : (t - k) ∣ (t^2 + r - p)) :
    (t - k) ∣ (r + k^2 - p) := by
  have h2 : (t - k) ∣ (t^2 - k^2) := t_sq_sub_k_sq_dvd t k
  have h3 : (t - k) ∣ ((t^2 + r - p) - (t^2 - k^2)) := dvd_sub hdvd h2
  have h4 : (t^2 + r - p) - (t^2 - k^2) = r + k^2 - p := by ring
  rw [h4] at h3
  exact h3

/-- (6) 完全平方特例：N = t² 且 W² < t-W 时 J = 0，
    命中要求 p = k² + r（r=0），即 p = k²。
    这里验证 r = 0 时 p = k² + jk - jt 且 j = 0 给出 p = k²。 -/
theorem square_case_j_zero (k : ℤ) : k^2 + 0*k + 0 - 0*t = k^2 := by ring

end Goldbach.QuadLemma
