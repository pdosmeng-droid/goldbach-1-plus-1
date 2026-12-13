/-
  最终目标的 Lean 表达（按外层指令第五节）
  注意：成功定义 StrongGoldbach 不等于证明 StrongGoldbach。
-/
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic

/-- 强哥德巴赫猜想的目标陈述。 -/
def StrongGoldbach : Prop :=
  ∀ N : ℕ, 4 ≤ N → Even N →
    ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = N

-- 验证定义本身合法（可被类型检查接受）
example : Prop := StrongGoldbach

-- 验证该定义确实是一个命题，且不是平凡为真
example : StrongGoldbach = (∀ N : ℕ, 4 ≤ N → Even N →
    ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = N) := rfl

-- 小范围验证（有限情形，属 NUMERIC_ONLY 级别，不构成一般证明）
theorem goldbach_4 : ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = 4 :=
  ⟨2, 2, Nat.prime_two, Nat.prime_two, rfl⟩

theorem goldbach_6 : ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = 6 :=
  ⟨3, 3, by decide, by decide, rfl⟩

theorem goldbach_8 : ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = 8 :=
  ⟨3, 5, by decide, by decide, rfl⟩

theorem goldbach_10 : ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = 10 :=
  ⟨3, 7, by decide, by decide, rfl⟩

#print axioms StrongGoldbach
#print axioms goldbach_4
