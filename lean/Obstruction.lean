/-
  哥猜 1+1 研究：执行层发现的 round2 逐点目标的结构性障碍（机器验证）

  对应 experiments/probe_round2_obstruction.py 的严格推理链。

  核心论证（逆否命题）：
    若 round2 的逐点条件成立，即存在质数 p ≤ H 使 N-p 没有 ≤ t 的真质因子，
    则 N-p 为质数，从而 p_min(N) ≤ H。
    逆否：凡 p_min(N) > H 的偶数，round2 的逐点条件必然失败。

  这里机器验证其中最关键的一步：**合数必有 ≤ √m 的质因子**，
  即 round1 精确覆盖恒等式所用的那个事实。
  全部基于 Mathlib 现成定理，无 sorry。
-/
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic

namespace Goldbach.Obstruction

/-- 合数的最小质因子的平方不超过其自身：
    若 0 < m 且 m 非质数，则 m.minFac ^ 2 ≤ m。
    （Mathlib: Nat.minFac_sq_le_self） -/
theorem minFac_sq_le_of_not_prime (m : ℕ) (hm : 0 < m) (hnp : ¬ Nat.Prime m) :
    m.minFac ^ 2 ≤ m :=
  Nat.minFac_sq_le_self hm hnp

/-- 推论（round1 精确覆盖恒等式的逆蕴含）：
    若 m > 1 且没有质因子 d 满足 d² ≤ m，则 m 为质数。
    这正是「p ≤ H 未被任何 d ≤ t 的过滤器命中 ⇒ N-p 为质数」的形式化。-/
theorem prime_of_no_small_factor (m : ℕ) (hm1 : m ≠ 1) (hm : 0 < m)
    (hno : ∀ d : ℕ, Nat.Prime d → d ∣ m → d * d ≤ m → False) :
    Nat.Prime m := by
  by_contra hnp
  have hd_prime : Nat.Prime m.minFac := Nat.minFac_prime hm1
  have hd_dvd : m.minFac ∣ m := Nat.minFac_dvd m
  have hsq : m.minFac ^ 2 ≤ m := Nat.minFac_sq_le_self hm hnp
  have hsq' : m.minFac * m.minFac ≤ m := by
    simpa [sq] using hsq
  exact hno m.minFac hd_prime hd_dvd hsq'

/-- round2 逐点障碍（形式化陈述）：
    若 p < N 且 N-p 不是质数，则 p 必被某个质因子 d ≤ √(N-p) 的过滤器命中。
    即「逐点条件要求 N-p 为质数」这一蕴含成立。-/
theorem obstruction (N p : ℕ) (hp : p < N) (hne1 : N - p ≠ 1)
    (hnotprime : ¬ Nat.Prime (N - p)) :
    ∃ d : ℕ, Nat.Prime d ∧ d ∣ (N - p) ∧ d * d ≤ (N - p) := by
  have hm : 0 < N - p := by omega
  have hsq : (N - p).minFac ^ 2 ≤ N - p := Nat.minFac_sq_le_self hm hnotprime
  have hsq' : (N - p).minFac * (N - p).minFac ≤ N - p := by
    have : (N - p).minFac ^ 2 = (N - p).minFac * (N - p).minFac := sq _
    omega
  exact ⟨(N - p).minFac, Nat.minFac_prime hne1, Nat.minFac_dvd (N - p), hsq'⟩

/-- 逆否形式：若 p < N 且 p 未被任何 d² ≤ N-p 的质因子命中，则 N-p 为质数。-/
theorem uncovered_imp_prime (N p : ℕ) (hp : p < N) (hne1 : N - p ≠ 1)
    (hno : ∀ d : ℕ, Nat.Prime d → d ∣ (N - p) → d * d ≤ (N - p) → False) :
    Nat.Prime (N - p) := by
  have hm : 0 < N - p := by omega
  exact prime_of_no_small_factor (N - p) hne1 hm hno

/-- 过滤器命中的等价刻画（round1 精确覆盖恒等式的核心）：
    对 m > 0，m 为合数当且仅当存在质因子 d 满足 d² ≤ m。
    这里给出「合数 ⇒ 存在」的显式形式。-/
theorem composite_has_small_factor (m : ℕ) (hm : 0 < m) (hm1 : m ≠ 1)
    (hnp : ¬ Nat.Prime m) :
    ∃ d : ℕ, Nat.Prime d ∧ d ∣ m ∧ d * d ≤ m := by
  have hsq : m.minFac ^ 2 ≤ m := Nat.minFac_sq_le_self hm hnp
  have hsq' : m.minFac * m.minFac ≤ m := by
    have : m.minFac ^ 2 = m.minFac * m.minFac := sq _
    omega
  exact ⟨m.minFac, Nat.minFac_prime hm1, Nat.minFac_dvd m, hsq'⟩

end Goldbach.Obstruction
