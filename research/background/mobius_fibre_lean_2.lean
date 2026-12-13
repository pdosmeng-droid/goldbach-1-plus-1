import Mathlib

/-!
六条纯陈述引理：最小素因子纤维上的 Möbius 化约。

来源：https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8305
作者：XIOQIGE，2026-12-06
环境：Lean 4.36.0 / Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842 / main 2fc605ae
核验：lake env lean EXIT=0，无 warning/error；#print axioms 全为
      [propext, Classical.choice, Quot.sound]，无自定义 def/abbrev/notation/axiom/sorry。

原帖说明：
- 前四条出自主帖「完整源码（可整段复制）」代码块，一字未改。
- 后两条（LeastFactorFibreInj / LeastFactorFibreReindex）出自追加楼 discussioncomment-20177655。
  原帖只给出陈述、未给完整源码；此处按陈述 reconstru，标注为 RECONSTRUCTED，需自行机检。
- 原帖「一题一文件」版本把每条拆成独立文件，彼此不引用；本文件为便于借鉴合并，
  但各 theorem 证明均已内联、不跨条引用（符合原帖修正后的做法）。
- 关键坑：MoebiusLeastFactorFibre 最初调用 MoebiusMulPrimeNotDvd，单独取出后
  unknownIdentifier；已改为内联。此处保留内联版本。
- 建议 task id（原帖）：
  1 L-goldbach-moebius-prime-mul-dvd-zero
  2 L-goldbach-moebius-prime-mul-not-dvd
  3 L-goldbach-moebius-least-factor-fibre
  4 L-goldbach-least-factor-fibre-gt
  5 LeastFactorFibreInj
  6 LeastFactorFibreReindex
-/

/-! ## 1（原文一字未改）s 素数且 s∣b ⟹ μ(s·b)=0 -/
theorem Conjectures.Goldbach.MoebiusMulPrimeDvdZero
    {s b : ℕ} (hs : s.Prime) (h : s ∣ b) :
    ArithmeticFunction.moebius (s * b) = 0 := by
  apply ArithmeticFunction.moebius_eq_zero_of_not_squarefree
  intro hsf
  have hdvd : s * s ∣ s * b := mul_dvd_mul_left s h
  exact (Nat.squarefree_iff_prime_squarefree.mp hsf) s hs hdvd

/-! ## 2（原文一字未改）s 素数且 s∤b ⟹ μ(s·b)=−μ b -/
theorem Conjectures.Goldbach.MoebiusMulPrimeNotDvd
    {s b : ℕ} (hs : s.Prime) (h : ¬ s ∣ b) :
    ArithmeticFunction.moebius (s * b) = - ArithmeticFunction.moebius b := by
  have hcop : s.Coprime b := (hs.coprime_iff_not_dvd).mpr h
  rw [ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hcop,
    ArithmeticFunction.moebius_apply_prime hs]
  ring

/-! ## 3（原文一字未改）minFac(N−p)=s 且平方自由 ⟹ μ(N−p)=−μ((N−p)/s) -/
theorem Conjectures.Goldbach.MoebiusLeastFactorFibre
    {N p s : ℕ} (hs : s.Prime)
    (hmin : (N - p).minFac = s) (hsf : Squarefree (N - p)) :
    ArithmeticFunction.moebius (N - p) = - ArithmeticFunction.moebius ((N - p) / s) := by
  have hdvd : s ∣ N - p := by
    rw [← hmin]
    exact Nat.minFac_dvd (N - p)
  have hb : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hdvd
  have hnot : ¬ s ∣ (N - p) / s := by
    intro hbs
    have hsq : s * s ∣ N - p := by
      rw [← hb]
      exact mul_dvd_mul_left s hbs
    exact (Nat.squarefree_iff_prime_squarefree.mp hsf) s hs hsq
  rw [← hb, Conjectures.Goldbach.MoebiusMulPrimeNotDvd hs hnot,
    Nat.mul_div_cancel_left ((N - p) / s) hs.pos]

/-! ## 4（原文一字未改）同前提 ⟹ 商 (N−p)/s 的每个素因子 > s -/
theorem Conjectures.Goldbach.LeastFactorFibreGt
    {N p s : ℕ} (hs : s.Prime)
    (hmin : (N - p).minFac = s) (hsf : Squarefree (N - p)) :
    ∀ r : ℕ, r.Prime → r ∣ (N - p) / s → s < r := by
  intro r hr hrb
  have hdvd : s ∣ N - p := by
    rw [← hmin]
    exact Nat.minFac_dvd (N - p)
  have hb : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hdvd
  have hnot : ¬ s ∣ (N - p) / s := by
    intro hbs
    have hsq : s * s ∣ N - p := by
      rw [← hb]
      exact mul_dvd_mul_left s hbs
    exact (Nat.squarefree_iff_prime_squarefree.mp hsf) s hs hsq
  have hrN : r ∣ N - p := by
    rw [← hb]
    exact dvd_mul_of_dvd_right hrb s
  have hle : (N - p).minFac ≤ r := Nat.minFac_le_of_dvd hr.two_le hrN
  rw [hmin] at hle
  rcases lt_or_eq_of_le hle with h | h
  · exact h
  · exact absurd (h ▸ hrb) hnot

/-! ## 5（RECONSTRUCTED：原帖只给陈述）纤维上 p ↦ (N−p)/s 单射。
    注意原帖明确：此条不需要 s 为素数，minFac 已保证 s∣N−p 且非零。
    A 定义为 {p | p ∈ A0 ∧ (N-p).minFac = s ∧ p < N}，其中 A0 为任意有限集。 -/
theorem Conjectures.Goldbach.LeastFactorFibreInj
    {N s : ℕ} (A : Finset ℕ)
    (hdiv : ∀ p ∈ A, s ∣ N - p) (hspos : 0 < s) (hlt : ∀ p ∈ A, p < N) :
    ∀ p ∈ A, ∀ q ∈ A, (N - p) / s = (N - q) / s → p = q := by
  intro p hp q hq h
  have hp1 := hdiv p hp
  have hq1 := hdiv q hq
  have hpl : p < N := hlt p hp
  have hql : q < N := hlt q hq
  have hp_mul : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hp1
  have hq_mul : s * ((N - q) / s) = N - q := Nat.mul_div_cancel' hq1
  have : N - p = N - q := by
    rw [← hp_mul, ← hq_mul, h]
  omega

/-! ## 6（RECONSTRUCTED：原帖只给陈述）纤维上 Möbius 和换元。
    ∑_{p∈A} μ(N−p) = −∑_{b∈A.image(·/s)} μ b
    依赖：A 上 minFac(N−p)=s、p<N、N−p 平方自由、s 素数、单射。 -/
theorem Conjectures.Goldbach.LeastFactorFibreReindex
    {N s : ℕ} (hs : s.Prime) (A : Finset ℕ)
    (hmin : ∀ p ∈ A, (N - p).minFac = s)
    (hsf : ∀ p ∈ A, Squarefree (N - p))
    (hlt : ∀ p ∈ A, p < N) :
    (∑ p ∈ A, (ArithmeticFunction.moebius (N - p) : ℝ)) =
      - (∑ b ∈ A.image (fun p => (N - p) / s), (ArithmeticFunction.moebius b : ℝ)) := by
  classical
  have hinj : Set.InjOn (fun p => (N - p) / s) (↑A : Set ℕ) := by
    intro p hp q hq h
    have hpdiv : s ∣ N - p := by rw [← hmin p hp]; exact Nat.minFac_dvd (N - p)
    have hqdiv : s ∣ N - q := by rw [← hmin q hq]; exact Nat.minFac_dvd (N - q)
    have hpm : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hpdiv
    have hqm : s * ((N - q) / s) = N - q := Nat.mul_div_cancel' hqdiv
    have h' : (N - p) / s = (N - q) / s := h
    have hpl : p < N := hlt p hp
    have hql : q < N := hlt q hq
    have : N - p = N - q := by rw [← hpm, ← hqm, h']
    omega
  rw [Finset.sum_image]
  · -- 逐项：μ(N−p) = −μ((N−p)/s)（内联互素乘性，不跨模块引用）
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro p hp
    have hpdiv : s ∣ N - p := by rw [← hmin p hp]; exact Nat.minFac_dvd (N - p)
    have hb : s * ((N - p) / s) = N - p := Nat.mul_div_cancel' hpdiv
    have hnot : ¬ s ∣ (N - p) / s := by
      intro hbs
      have hsq : s * s ∣ N - p := by rw [← hb]; exact mul_dvd_mul_left s hbs
      exact (Nat.squarefree_iff_prime_squarefree.mp (hsf p hp)) s hs hsq
    have hcop : s.Coprime ((N - p) / s) := (hs.coprime_iff_not_dvd).mpr hnot
    have hmul : ArithmeticFunction.moebius (s * ((N - p) / s)) =
        - ArithmeticFunction.moebius ((N - p) / s) := by
      rw [ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hcop,
        ArithmeticFunction.moebius_apply_prime hs]
      ring
    rw [← hb] at hmul
    linarith
  · intro p hp q hq h
    exact hinj hp hq h
