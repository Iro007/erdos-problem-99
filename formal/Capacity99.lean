import Bridge
import Threshold
open Metric
namespace Erdos99


theorem cover (K : Set P) (S : Finset P)
    (hSK : ↑S ⊆ K) (hS : Threshold.Strict S)
    (hcap : Threshold.Capacity
      (fun T : Finset P => ↑T ⊆ K ∧ Threshold.Strict T) S.card) :
    ∀ x ∈ K, ∃ s ∈ S, dist x s ≤ 1 := by
  classical
  intro x hx
  by_cases hxS : x ∈ S
  · exact ⟨x, hxS, by rw [dist_self]; exact zero_le_one⟩
  · by_contra hnone
    have hfar : ∀ s ∈ S, 1 < dist x s := by
      intro s hs
      exact lt_of_not_ge fun hle => hnone ⟨s, hs, hle⟩
    have hsubK : ↑(insert x S) ⊆ K := by
      simpa only [Finset.coe_insert, Set.insert_subset_iff] using And.intro hx hSK
    have hstrict : Threshold.Strict (insert x S) := by
      intro u hu v hv huv
      rcases Finset.mem_insert.mp hu with rfl | huS <;>
        rcases Finset.mem_insert.mp hv with rfl | hvS
      · exact (huv rfl).elim
      · exact hfar v hvS
      · rw [dist_comm]
        exact hfar u huS
      · exact hS u huS v hvS huv
    have hcard := hcap.2 (insert x S) ⟨hsubK, hstrict⟩
    rw [Finset.card_insert_of_notMem hxS] at hcard
    omega



open Classical in
theorem strict_hall_surplus
    (A : Finset P) (sep : Threshold.Sep A 1)
    (K : Set P) (cv : Convex ℝ K) (hAK : ↑A ⊆ K)
    (cap : Threshold.Capacity
      (fun T : Finset P => ↑T ⊆ K ∧ Threshold.Strict T) (A.card - 1))
    (hA : A.Nonempty)
    (U : Finset P) (hUK : ↑U ⊆ K) (hUstrict : Threshold.Strict U)
    (N : Finset P) (hNA : N ⊆ A)
    (hN : ∀ x ∈ A, (∃ y ∈ U, dist x y ≤ 1) → x ∈ N)
    (peel : Threshold.Peels K (A \ N)) : U.card < N.card := by
  have hdiffK : ↑(A \ N) ⊆ K := by
    intro x hx
    exact hAK (Finset.mem_sdiff.mp hx).1
  have hdiffsep : Threshold.Sep (A \ N) 1 := by
    intro x hx y hy hxy
    exact sep x (Finset.mem_sdiff.mp hx).1 y (Finset.mem_sdiff.mp hy).1 hxy
  have cross : ∀ x ∈ A \ N, ∀ y ∈ U, 1 < dist x y := by
    intro x hx y hy
    by_contra hnot
    exact (Finset.mem_sdiff.mp hx).2
      (hN x (Finset.mem_sdiff.mp hx).1 ⟨y, hy, le_of_not_gt hnot⟩)
  obtain ⟨T, hTK, hTstrict, hTcard⟩ :=
    Threshold.strip_contacts cv (A \ N) hdiffK hdiffsep peel U hUK hUstrict cross
  have hcapacity : T.card ≤ A.card - 1 := cap.2 T ⟨hTK, hTstrict⟩
  have hsum : (A \ N).card + U.card ≤ A.card - 1 := by
    simpa [hTcard] using hcapacity
  have hcards : (A \ N).card = A.card - N.card :=
    Finset.card_sdiff_of_subset hNA
  have hNle : N.card ≤ A.card := Finset.card_le_card hNA
  have hApos : 0 < A.card := Finset.card_pos.mpr hA
  omega


-- Ordered pairs counted twice, with diagonals removed.
noncomputable def edges (A : Finset P) (e : ℝ) : ℝ := by
  classical
  exact (((A ×ˢ A).filter fun z => z.1 ≠ z.2 ∧ dist z.1 z.2 ≤ 1+e).card : ℝ) / 2



theorem combined_necessary_condition [DecidableEq P]
    (A : Finset P) (hm : HasMinDist1 A)
    (hmin : IsMinOn (fun B : Finset P => diam (B : Set P))
      {B : Finset P | B.card = A.card ∧ HasMinDist1 B} A)
    (hn : 1 < A.card)
    (K : Set P) (cv : Convex ℝ K) (ki : (interior K).Nonempty)
    (bd : Bornology.IsBounded K) (sub : ↑A ⊆ K) (eq : diam K = Threshold.D A)
    (v0 : P) (hv0 : v0 ∈ A) (release : Threshold.Peels K (A.erase v0)) :
    (∀ v : P → P,
      (∀ p ∈ A, ∀ q ∈ A, dist p q = 1 → 0 ≤ inner ℝ (p - q) (v p - v q)) →
      (∀ p ∈ A, ∀ q ∈ A, dist p q = diam (A : Set P) →
        inner ℝ (p - q) (v p - v q) < 0) → False) ∧
    (∃ T : Finset P, ↑T ⊆ interior K ∧ Threshold.Strict T ∧ T.card = A.card - 1 ∧
      Threshold.Capacity (fun U : Finset P => ↑U ⊆ K ∧ Threshold.Strict U) T.card ∧
      (∀ x ∈ K, ∃ y ∈ T, dist x y ≤ 1) ∧
      (∀ e B c : ℝ, 0 < c → c * (6 * (T.card : ℝ) - 2 * edges T e) ≤ B →
         2 * (T.card : ℝ) - B/c ≤ 2 * edges T e - 4 * (T.card : ℝ))) ∧
    (∀ e B c : ℝ, let m := edges A e; let u := edges A 0; 0 < c → c * (6 * (A.card : ℝ) - 2 * m) ≤ B →
      u ≤ 2 * (A.card : ℝ) - 4 → 2 * (A.card : ℝ) + 8 - B / c ≤ 2 * (m - u)) := by
  have gl : Threshold.Global A := ⟨hm, hmin⟩
  obtain ⟨_, capint, capK, _⟩ :=
    Threshold.critical_capacity A gl hn K cv ki bd sub eq v0 hv0 release
  refine ⟨?_, ?_, ?_⟩
  · intro v contact shrink
    exact no_motion A hm hmin v contact shrink
  · obtain ⟨⟨T, hT, hcard⟩, _⟩ := capint
    have hcapK : Threshold.Capacity
        (fun U : Finset P => ↑U ⊆ K ∧ Threshold.Strict U) T.card := by
      simpa [hcard] using capK
    refine ⟨T, hT.1, hT.2, hcard, hcapK, cover K T (hT.1.trans interior_subset) hT.2 hcapK, ?_⟩
    intro e B c hc area
    exact count_step _ _ _ _ _ hc area le_rfl
  · intro e B c m u hc area euler
    exact surplus (A.card : ℝ) m u B c hc area euler


#print axioms combined_necessary_condition
#print axioms strict_hall_surplus
end Erdos99

namespace Erdos99
open Classical in
theorem deleted_cover (A : Finset P) (gl : Threshold.Global A)
    (hn : 1 < A.card) (K : Set P) (cv : Convex ℝ K) (ki : (interior K).Nonempty)
    (bd : Bornology.IsBounded K) (sub : ↑A ⊆ K) (eq : diam K = Threshold.D A)
    (v : P) (hv : v ∈ A) (release : Threshold.Peels K (A.erase v))
    (x : P) (hx : x ∈ K) : ∃ y ∈ A.erase v, dist x y ≤ 1 := by
  by_contra h
  have cap := (Threshold.critical_capacity A gl hn K cv ki bd sub eq v hv release).2.2.1
  have peel : Threshold.Peels K (A \ {v}) := by
    simpa only [Finset.sdiff_singleton_eq_erase] using release
  have one : Threshold.Strict ({x} : Finset P) := by
    intro a ha b hb ne
    exact (ne ((Finset.mem_singleton.mp ha).trans (Finset.mem_singleton.mp hb).symm)).elim
  have clash := strict_hall_surplus A gl.1.1 K cv sub cap ⟨v,hv⟩ {x}
    (by simpa using hx) one {v} (Finset.singleton_subset_iff.mpr hv) (by
      intro y hy hit
      obtain ⟨z,hz,hzy⟩ := hit
      have hz' := Finset.mem_singleton.mp hz
      subst z
      apply Finset.mem_singleton.mpr
      by_contra ne
      exact h ⟨y,Finset.mem_erase.mpr ⟨ne,hy⟩,by rwa [dist_comm]⟩) peel
  simp at clash

theorem blocker (A : Finset P) (v x : P)
    (sep : Threshold.Sep A 1) (hv : v ∈ A)
    (hit : ∃ y ∈ A.erase v, dist x y ≤ 1)
    (free : ∀ y ∈ A.erase v, dist v y = 1 → 1 < dist x y) :
    ∃ y ∈ A.erase v, 1 < dist v y ∧ dist v y ≤ 1 + dist v x := by
  obtain ⟨y, hy, hxy⟩ := hit
  obtain ⟨hne,hA⟩ := Finset.mem_erase.mp hy
  refine ⟨y,hy,lt_of_le_of_ne (sep v hv y hA (Ne.symm hne)) ?_, ?_⟩
  · exact fun he => (free y hy he.symm).not_ge hxy
  · rw [add_comm]
    exact (dist_triangle v x y).trans (add_le_add_right hxy _)

#print axioms deleted_cover
#print axioms blocker
end Erdos99
