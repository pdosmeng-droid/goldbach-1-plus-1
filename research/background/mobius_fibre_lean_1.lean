import Mathlib.Basic.Real.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.Nat.Squarefree
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Finset

namespace Conjectures.Goldbach.RoughMobiusLeastFactorStripReduction

/-!
# Reduction lemmas for `L-goldbach-rough-mobius-least-factor-strip`

The frozen statement asks for
