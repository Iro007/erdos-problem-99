import Motion

open Filter Topology Metric

theorem common_step {P : Type} (A : Finset P) (F : P → P → ℝ → Prop)
    (h : ∀ x ∈ A, ∀ y ∈ A, ∀ᶠ t in 𝓝[>] (0:ℝ), F x y t) :
    ∃ t : ℝ, 0 < t ∧ ∀ x ∈ A, ∀ y ∈ A, F x y t := by
  have hall : ∀ᶠ t in 𝓝[>] (0:ℝ), ∀ x ∈ A, ∀ y ∈ A, F x y t := by
    refine (Filter.eventually_all_finset A).mpr ?_
    intro x hx
    refine (Filter.eventually_all_finset A).mpr ?_
    intro y hy
    exact h x hx y hy
  have hpos : ∀ᶠ t in 𝓝[>] (0:ℝ), 0 < t :=
    self_mem_nhdsWithin
  have hfinal : ∀ᶠ t in 𝓝[>] (0:ℝ), 0 < t ∧ ∀ x ∈ A, ∀ y ∈ A, F x y t := by
    filter_upwards [hpos, hall] with t ht hx
    exact ⟨ht, hx⟩
  exact hfinal.exists

namespace Erdos99
abbrev P : Type := EuclideanSpace ℝ (Fin 2)
theorem pair_step (p q v w : P) (D : ℝ)
    (sep : p ≠ q → 1 ≤ dist p q) (upper : dist p q ≤ D)
    (contact : dist p q = 1 → 0 ≤ inner ℝ (p - q) (v - w))
    (shrink : dist p q = D → inner ℝ (p - q) (v - w) < 0) :
    ∀ᶠ t in 𝓝[>] (0 : ℝ), (p ≠ q → 1 ≤ dist (p + t • v) (q + t • w)) ∧
      dist (p + t • v) (q + t • w) < D := by
  have hp : Continuous fun t : ℝ => p + t • v :=
    continuous_const.add (continuous_id.smul continuous_const)
  have hq : Continuous fun t : ℝ => q + t • w :=
    continuous_const.add (continuous_id.smul continuous_const)
  have hcont : Continuous fun t : ℝ => dist (p + t • v) (q + t • w) :=
    hp.dist hq
  have hsep_ev : ∀ᶠ t in 𝓝[>] (0 : ℝ),
      p ≠ q → 1 ≤ dist (p + t • v) (q + t • w) := by
    by_cases hpq : p = q
    · filter_upwards with t; intro hne; exact (hne hpq).elim
    · have hr : 1 ≤ dist p q := sep hpq
      rcases lt_or_eq_of_le hr with hgt | h1
      · have hgt_ev : ∀ᶠ t in 𝓝 (0 : ℝ), 1 < dist (p + t • v) (q + t • w) :=
          (hcont.tendsto 0).eventually (lt_mem_nhds (by simpa using hgt))
        filter_upwards [hgt_ev.filter_mono nhdsWithin_le_nhds] with t ht
        intro _; exact ht.le
      · filter_upwards [self_mem_nhdsWithin] with t ht; intro _
        have hsep : 1 ≤ dist p q := hr
        have hinner : 0 ≤ inner ℝ (p - q) (v - w) := contact h1.symm
        exact separated_of_nonneg_contact_derivative p q v w hsep hinner (le_of_lt ht)
  have hupper_ev : ∀ᶠ t in 𝓝[>] (0 : ℝ), dist (p + t • v) (q + t • w) < D := by
    rcases lt_or_eq_of_le upper with hlt | hD
    · have hlt_ev : ∀ᶠ t in 𝓝 (0 : ℝ), dist (p + t • v) (q + t • w) < D :=
        (hcont.tendsto 0).eventually (gt_mem_nhds (by simpa using hlt))
      exact hlt_ev.filter_mono nhdsWithin_le_nhds
    · have hinner : inner ℝ (p - q) (v - w) < 0 := shrink hD
      have hdec := dist_eventually_decrease_of_negative_derivative p q v w hinner
      filter_upwards [hdec] with t ht; simpa [hD] using ht
  exact hsep_ev.and hupper_ev
end Erdos99

namespace Erdos99

theorem no_motion (A : Finset P) (hm : HasMinDist1 A)
    (hmin : IsMinOn (fun B : Finset P => diam (B : Set P))
      {B : Finset P | B.card = A.card ∧ HasMinDist1 B} A) (v : P → P)
    (contact : ∀ p ∈ A, ∀ q ∈ A, dist p q = 1 → 0 ≤ inner ℝ (p - q) (v p - v q))
    (shrink : ∀ p ∈ A, ∀ q ∈ A, dist p q = diam (A : Set P) →
      inner ℝ (p - q) (v p - v q) < 0) : False := by
  classical
  let f : ℝ → P → P := fun t p => p + t • v p
  let D : ℝ := diam (A : Set P)
  have ev : ∀ p ∈ A, ∀ q ∈ A, ∀ᶠ t in 𝓝[>] (0 : ℝ),
      (p ≠ q → 1 ≤ dist (f t p) (f t q)) ∧ dist (f t p) (f t q) < D := by
    intro p hp q hq
    exact pair_step p q (v p) (v q) D (hm.1 p hp q hq)
      (Metric.dist_le_diam_of_mem A.finite_toSet.isBounded hp hq)
      (contact p hp q hq) (shrink p hp q hq)
  obtain ⟨t, ht, hg⟩ := common_step A
    (fun p q t => (p ≠ q → 1 ≤ dist (f t p) (f t q)) ∧ dist (f t p) (f t q) < D) ev
  let g : P → P := fun p => f t p
  obtain ⟨p0, hp0, q0, hq0, hunit⟩ := hm.2
  have hne : (A.image g).Nonempty := ⟨g p0, Finset.mem_image.mpr ⟨p0, hp0, rfl⟩⟩
  obtain ⟨x, hx, y, hy, hxy⟩ := diam_attained (A.image g) hne
  obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨q, hq, rfl⟩ := Finset.mem_image.mp hy
  have hd : diam ((A.image g) : Set P) < D := by rw [← hxy]; exact (hg p hp q hq).2
  exact optimal_no_smaller_image rfl hm hmin ⟨g,
    fun p hp q hq hpq => (hg p hp q hq).1 hpq, hd⟩

end Erdos99

#print axioms Erdos99.no_motion
