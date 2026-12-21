/-
Copyright 2026 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
-- Adapted from FormalConjectures/ErdosProblems/99.lean.
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Topology.MetricSpace.Bounded
import Mathlib.Order.Filter.Extr

open Set Metric
local notation "ℝ²" => EuclideanSpace ℝ (Fin 2)

namespace Erdos99

/-- A set has minimum distance $1$ if all pairwise distances are at least $1$,
and the minimum is achieved. -/
def HasMinDist1 (A : Finset ℝ²) : Prop :=
  (∀ᵉ (p ∈ A) (q ∈ A), p ≠ q → dist p q ≥ 1) ∧
  (∃ᵉ (p ∈ A) (q ∈ A), dist p q = 1)

/-- Three points form an equilateral triangle of side length 1. -/
def FormsEquilateralTriangle (p q r : ℝ²) : Prop :=
  dist p q = 1 ∧ dist q r = 1 ∧ dist p r = 1

def Statement : Prop :=
    ∀ᶠ n in Filter.atTop, ∀ A : Finset ℝ²,
      A.card = n → HasMinDist1 A →
      (IsMinOn (fun B: Finset ℝ² => diam (B : Set ℝ²)) {B : Finset ℝ² | B.card = n ∧ HasMinDist1 B} A) →
      ∃ᵉ (p ∈ A) (q ∈ A) (r ∈ A), FormsEquilateralTriangle p q r

theorem gap {ι : Type} (s : Finset ι) (f : ι → ℝ) :
    ∃ e : ℝ, 0 < e ∧ ∀ i ∈ s, 1 ≤ f i → f i ≤ 1 + e → f i = 1 := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert a s _ ih =>
    obtain ⟨e, he, h⟩ := ih
    have aux : ∃ d : ℝ, 0 < d ∧ (1 ≤ f a → f a ≤ 1 + d → f a = 1) := by
      by_cases ha : 1 < f a
      · obtain ⟨d, hd, hd'⟩ := exists_between (sub_pos.mpr ha)
        exact ⟨d, hd, fun _ hu => False.elim
          ((not_le.mpr (by rw [add_comm]; exact lt_sub_iff_add_lt.mp hd' : 1 + d < f a)) hu)⟩
      · exact ⟨1, one_pos, fun hl _ => le_antisymm (le_of_not_gt ha) hl⟩
    obtain ⟨d, hd, hd'⟩ := aux
    refine ⟨min d e, lt_min hd he, ?_⟩
    intro i hi hl hu
    rcases Finset.mem_insert.mp hi with rfl | hs
    · exact hd' hl (hu.trans (add_le_add_right (min_le_left _ _) _))
    · exact h i hs hl (hu.trans (add_le_add_right (min_le_right _ _) _))

def Near (A : Finset ℝ²) (e : ℝ) : Prop :=
  ∃ p ∈ A, ∃ q ∈ A, ∃ r ∈ A,
    dist p q ∈ Icc 1 (1+e) ∧ dist q r ∈ Icc 1 (1+e) ∧ dist p r ∈ Icc 1 (1+e)

theorem fixed (A : Finset ℝ²) :
    (∀ e : ℝ, 0 < e → Near A e) ↔
    ∃ p ∈ A, ∃ q ∈ A, ∃ r ∈ A, FormsEquilateralTriangle p q r := by
  constructor
  · intro h
    obtain ⟨e, he, H⟩ := gap (A ×ˢ A) (fun x => dist x.1 x.2)
    obtain ⟨p,hp,q,hq,r,hr,u,v,w⟩ := h e he
    exact ⟨p,hp,q,hq,r,hr,H (p,q) (Finset.mem_product.mpr ⟨hp,hq⟩) u.1 u.2,
      H (q,r) (Finset.mem_product.mpr ⟨hq,hr⟩) v.1 v.2,
      H (p,r) (Finset.mem_product.mpr ⟨hp,hr⟩) w.1 w.2⟩
  · rintro ⟨p,hp,q,hq,r,hr,u,v,w⟩ e he
    have l : (1:ℝ) ∈ Icc 1 (1+e) := ⟨le_rfl, le_add_of_nonneg_right he.le⟩
    exact ⟨p,hp,q,hq,r,hr,u.symm ▸ l,v.symm ▸ l,w.symm ▸ l⟩

def UniformStatement : Prop :=
  ∀ᶠ n in Filter.atTop, ∀ A : Finset ℝ²,
    A.card = n → HasMinDist1 A →
    IsMinOn (fun B : Finset ℝ² => diam (B : Set ℝ²))
      {B : Finset ℝ² | B.card = n ∧ HasMinDist1 B} A →
    ∀ e : ℝ, 0 < e → Near A e

theorem reduction : Statement ↔ UniformStatement := by
  constructor
  · intro h
    exact h.mono fun _ hn A hc hm hd => (fixed A).mpr (hn A hc hm hd)
  · intro h
    exact h.mono fun _ hn A hc hm hd => (fixed A).mp (hn A hc hm hd)

#print axioms reduction
end Erdos99

namespace Erdos99

/-- Algebraic step of near99.md. The area and planar graph estimates
    are hypotheses here, not axioms or verified geometric results. -/
theorem count_step (n m B c T : ℝ) (hc : 0 < c)
    (area : c * (6*n - 2*m) ≤ B) (faces : 2*m - 4*n ≤ T) :
    2*n - B/c ≤ T := by
  have h : 6*n - 2*m ≤ B/c :=
    (le_div_iff₀ hc).mpr (by rw [mul_comm]; exact area)
  calc
    2*n - B/c ≤ 2*n - (6*n - 2*m) := sub_le_sub_left h _
    _ = 2*m - 4*n := by ring
    _ ≤ T := faces

/-- Every sufficiently close but inexact triangle spends a positive edge gap. -/
theorem nonunit (A : Finset ℝ²) (e : ℝ) (h : Near A e)
    (no : ¬ ∃ p ∈ A, ∃ q ∈ A, ∃ r ∈ A, FormsEquilateralTriangle p q r) :
    ∃ p ∈ A, ∃ q ∈ A, dist p q ∈ Ioc 1 (1+e) := by
  obtain ⟨p,hp,q,hq,r,hr,u,v,w⟩ := h
  rcases u.1.eq_or_lt with a | a
  · rcases v.1.eq_or_lt with b | b
    · rcases w.1.eq_or_lt with d | d
      · exact (no ⟨p,hp,q,hq,r,hr,a.symm,b.symm,d.symm⟩).elim
      · exact ⟨p,hp,r,hr,d,w.2⟩
    · exact ⟨q,hq,r,hr,b,v.2⟩
  · exact ⟨p,hp,q,hq,a,u.2⟩

#print axioms count_step
#print axioms nonunit
end Erdos99

namespace Erdos99
/-- m counts close pairs, u counts exact unit pairs. For a triangle-free
contact graph the Euler bound on u forces many strictly nonunit pairs. -/
theorem surplus (n m u B c : ℝ) (hc : 0 < c)
    (area : c * (6*n - 2*m) ≤ B) (euler : u ≤ 2*n - 4) :
    2*n + 8 - B/c ≤ 2*(m-u) := by
  have h := count_step n m B c (2*m - 4*n) hc area le_rfl
  calc
    2*n + 8 - B/c = (2*n - B/c) + 8 := by ring
    _ ≤ (2*m - 4*n) + 8 := add_le_add_left h _
    _ = 2*(m-(2*n-4)) := by ring
    _ ≤ 2*(m-u) := mul_le_mul_of_nonneg_left (sub_le_sub_left euler _) zero_le_two
#print axioms surplus
end Erdos99
