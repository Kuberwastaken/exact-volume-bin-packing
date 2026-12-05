import Mathlib.Tactic
import Mathlib.Data.Fintype.Powerset

namespace ExactPacking

/-- A real assignment to a finite set of exactly three times m labelled items. -/
structure Assignment where
  V : Type
  finite : Fintype V
  decEq : DecidableEq V
  m : ℕ
  a : V → ℝ
  card_eq : @Fintype.card V finite = 3 * m

attribute [instance] Assignment.finite Assignment.decEq

def Assignment.Fractional (X : Assignment) : Prop :=
  ∃ weight : Finset X.V → ℝ,
    (∀ T, 0 ≤ weight T) ∧
    (∀ T, 0 < weight T → T.card = 3 ∧ ∑ x ∈ T, X.a x = 0) ∧
    ∀ x : X.V, ∑ T ∈ Finset.univ.filter (fun T => x ∈ T), weight T = 1

def Assignment.Matching (X : Assignment) (P : Finset (Finset X.V)) : Prop :=
  (∀ T ∈ P, T.card = 3) ∧
  (P : Set (Finset X.V)).PairwiseDisjoint id ∧
  (∀ T ∈ P, ∑ x ∈ T, X.a x ≤ 0)

/-- Conjecture 9.1 of Yuan, Teng and Sun, in its labelled matching formulation. -/
def YuanTengSun91 : Prop :=
  ∀ X : Assignment, 0 < X.m → (∑ x, X.a x) = 0 → X.Fractional →
    ∃ P, X.Matching P ∧ X.m - 2 ≤ P.card

end ExactPacking
