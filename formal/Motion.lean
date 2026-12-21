import Erdos99
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Topology.Algebra.Monoid.Defs
import Mathlib.Topology.Continuous
import Mathlib.Topology.Order.Basic
import Mathlib.Topology.Order.Real
open Set Metric Filter
open scoped Topology
local notation "ℝ²" => EuclideanSpace ℝ (Fin 2)
namespace Erdos99
theorem affine_dist_sq_expand (p q v w : ℝ²) (t : ℝ) :
    dist (p + t • v) (q + t • w) ^ 2 =
      dist p q ^ 2 + 2 * t * inner ℝ (p - q) (v - w) +
        t ^ 2 * dist v w ^ 2 := by
  have hm : p + t • v - (q + t • w) = (p - q) + t • (v - w) := by
    calc
      p + t • v - (q + t • w) = (p - q) + (t • v - t • w) :=
        add_sub_add_comm _ _ _ _
      _ = (p - q) + t • (v - w) := by rw [smul_sub]
  have hs : ‖t • (v - w)‖ ^ 2 = t ^ 2 * ‖v - w‖ ^ 2 := by
    rw [← real_inner_self_eq_norm_sq (t • (v - w)), real_inner_smul_left,
      real_inner_smul_right, real_inner_self_eq_norm_sq]
    ring
  repeat rw [dist_eq_norm]
  rw [hm, norm_add_sq_real, real_inner_smul_right, hs]
  ring
theorem separated_of_nonneg_contact_derivative
    (p q v w : ℝ²) (hpq : 1 ≤ dist p q)
    (hderiv : 0 ≤ inner ℝ (p - q) (v - w)) {t : ℝ} (ht : 0 ≤ t) :
    1 ≤ dist (p + t • v) (q + t • w) := by
  have hd0 : 0 ≤ dist p q := dist_nonneg
  have hd0sq : 1 ≤ dist p q ^ 2 := by
    have hsq : (1 : ℝ) ^ 2 ≤ dist p q ^ 2 := by
      apply sq_le_sq.mpr
      rw [abs_one, abs_of_nonneg hd0]
      exact hpq
    simpa using hsq
  have hcross : 0 ≤ 2 * t * inner ℝ (p - q) (v - w) :=
    mul_nonneg (mul_nonneg zero_le_two ht) hderiv
  have hquad : 0 ≤ t ^ 2 * dist v w ^ 2 :=
    mul_nonneg (sq_nonneg t) (sq_nonneg (dist v w))
  have hs : 1 ≤ dist (p + t • v) (q + t • w) ^ 2 := by
    rw [affine_dist_sq_expand p q v w t]
    exact hd0sq.trans
      ((le_add_of_nonneg_right hcross).trans (le_add_of_nonneg_right hquad))
  have hsq : (1 : ℝ) ^ 2 ≤ dist (p + t • v) (q + t • w) ^ 2 := by
    simpa using hs
  have habs : |(1 : ℝ)| ≤ |dist (p + t • v) (q + t • w)| := sq_le_sq.mp hsq
  have hdm : 0 ≤ dist (p + t • v) (q + t • w) := dist_nonneg
  rwa [abs_one, abs_of_nonneg hdm] at habs
theorem dist_sq_eventually_decrease_of_negative_derivative
    (p q v w : ℝ²) (hderiv : inner ℝ (p - q) (v - w) < 0) :
    ∀ᶠ t in 𝓝[>] (0 : ℝ),
      dist (p + t • v) (q + t • w) ^ 2 < dist p q ^ 2 := by
  have hc2 : 2 * inner ℝ (p - q) (v - w) < 0 :=
    mul_neg_of_pos_of_neg zero_lt_two hderiv
  have hcont : ContinuousAt (fun t : ℝ =>
      2 * inner ℝ (p - q) (v - w) + t * dist v w ^ 2) 0 :=
    continuousAt_const.add ((continuousAt_id' (0 : ℝ)).mul continuousAt_const)
  have htend : Filter.Tendsto (fun t : ℝ =>
      2 * inner ℝ (p - q) (v - w) + t * dist v w ^ 2)
      (𝓝 (0 : ℝ)) (𝓝 (2 * inner ℝ (p - q) (v - w))) := by
    simpa using hcont.tendsto
  have hn0 : ∀ᶠ t in 𝓝 (0 : ℝ),
      2 * inner ℝ (p - q) (v - w) + t * dist v w ^ 2 < 0 :=
    htend.eventually (gt_mem_nhds hc2)
  have hn : ∀ᶠ t in 𝓝[>] (0 : ℝ),
      2 * inner ℝ (p - q) (v - w) + t * dist v w ^ 2 < 0 :=
    mem_inf_of_left hn0
  have ht0 : ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 < t :=
    mem_inf_of_right (mem_principal_self (Set.Ioi (0 : ℝ)))
  filter_upwards [hn, ht0] with t hn ht
  have hf : dist (p + t • v) (q + t • w) ^ 2 = dist p q ^ 2 +
      t * (2 * inner ℝ (p - q) (v - w) + t * dist v w ^ 2) := by
    rw [affine_dist_sq_expand p q v w t]
    ring
  have hmul : t * (2 * inner ℝ (p - q) (v - w) + t * dist v w ^ 2) < 0 :=
    mul_neg_of_pos_of_neg ht hn
  calc
    dist (p + t • v) (q + t • w) ^ 2 = dist p q ^ 2 +
        t * (2 * inner ℝ (p - q) (v - w) + t * dist v w ^ 2) := hf
    _ < dist p q ^ 2 + 0 := add_lt_add_right hmul _
    _ = dist p q ^ 2 := add_zero _
theorem dist_eventually_decrease_of_negative_derivative
    (p q v w : ℝ²) (hderiv : inner ℝ (p - q) (v - w) < 0) :
    ∀ᶠ t in 𝓝[>] (0 : ℝ), dist (p + t • v) (q + t • w) < dist p q := by
  filter_upwards [dist_sq_eventually_decrease_of_negative_derivative p q v w hderiv]
    with t hs
  have habs : |dist (p + t • v) (q + t • w)| < |dist p q| := sq_lt_sq.mp hs
  have hm : 0 ≤ dist (p + t • v) (q + t • w) := dist_nonneg
  have hd : 0 ≤ dist p q := dist_nonneg
  rwa [abs_of_nonneg hm, abs_of_nonneg hd] at habs

theorem diam_attained (A : Finset ℝ²) (hA : A.Nonempty) :
    ∃ p ∈ A, ∃ q ∈ A, dist p q = diam (A : Set ℝ²) := by
  let P := A ×ˢ A
  have hP : P.Nonempty := hA.product hA
  obtain ⟨⟨p, q⟩, hpq, hdist⟩ := Finset.exists_mem_eq_sup' hP fun x => dist x.1 x.2
  obtain ⟨hp, hq⟩ := Finset.mem_product.mp hpq
  have hub : dist p q ≤ diam (A : Set ℝ²) :=
    Metric.dist_le_diam_of_mem A.finite_toSet.isBounded hp hq
  have hlb : diam (A : Set ℝ²) ≤ dist p q := by
    have hm : diam (A : Set ℝ²) ≤ P.sup' hP fun x => dist x.1 x.2 := by
      refine Metric.diam_le_of_forall_dist_le_of_nonempty ⟨p, hp⟩ ?_
      intro x hx y hy
      have hxy : (x,y) ∈ P := Finset.mem_product.mpr ⟨hx,hy⟩
      exact Finset.le_sup' (fun x => dist x.1 x.2) hxy
    exact hdist ▸ hm
  exact ⟨p, hp, q, hq, le_antisymm hub hlb⟩

theorem optimal_no_smaller_image {n : ℕ} {A : Finset ℝ²} (hc : A.card = n)
    (hm : HasMinDist1 A)
    (hmin : IsMinOn (fun B : Finset ℝ² => diam (B : Set ℝ²))
      {B : Finset ℝ² | B.card = n ∧ HasMinDist1 B} A) :
    ¬∃ f : ℝ² → ℝ²,
      (∀ p ∈ A, ∀ q ∈ A, p ≠ q → 1 ≤ dist (f p) (f q)) ∧
      diam ((A.image f : Finset ℝ²) : Set ℝ²) < diam (A : Set ℝ²) := by
  classical
  rintro ⟨f, hsep, hsmall⟩
  obtain ⟨p, hp, q, hq, hunit⟩ := hm.2
  have hpq : p ≠ q := by intro h; simp [h] at hunit
  have hinj : Set.InjOn f (A : Set ℝ²) := by
    intro x hx y hy hxy
    by_contra hne
    have h := hsep x hx y hy hne
    simp [hxy] at h
    exact (not_le_of_gt (zero_lt_one : (0:ℝ) < 1)) h
  let B := A.image f
  let S := (A ×ˢ A).filter fun x => x.1 ≠ x.2
  let d : ℝ² × ℝ² → ℝ := fun x => dist (f x.1) (f x.2)
  have hS : S.Nonempty :=
    ⟨(p, q), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hp, hq⟩, hpq⟩⟩
  let m := S.inf' hS d
  obtain ⟨⟨a, b⟩, habS, habdist⟩ := Finset.exists_mem_eq_inf' hS d
  obtain ⟨ha, hb⟩ := Finset.mem_product.mp (Finset.mem_filter.mp habS).1
  have hab : a ≠ b := (Finset.mem_filter.mp habS).2
  have habdist' : dist (f a) (f b) = m := habdist.symm
  have hm1 : 1 ≤ m := habdist' ▸ hsep a ha b hb hab
  have hmpos : 0 < m := zero_lt_one.trans_le hm1
  have hscaleinj : Function.Injective fun z : ℝ² => m⁻¹ • z := by
    intro x y h
    simpa [smul_smul, mul_inv_cancel₀ hmpos.ne'] using congrArg (fun z : ℝ² => m • z) h
  let g : ℝ² → ℝ² := fun x => m⁻¹ • f x
  let C := A.image g
  have hginj : Set.InjOn g (A : Set ℝ²) :=
    fun x hx y hy h => hinj hx hy (hscaleinj h)
  have hCcard : C.card = n := by
    dsimp [C]; rw [Finset.card_image_of_injOn hginj, hc]
  have hgdist (x y : ℝ²) : dist (g x) (g y) = m⁻¹ * dist (f x) (f y) := by
    dsimp [g]; rw [dist_smul₀, Real.norm_of_nonneg (inv_nonneg.2 hmpos.le)]
  have hgsep (x : ℝ²) (hx : x ∈ A) (y : ℝ²) (hy : y ∈ A) (hne : x ≠ y) : 1 ≤ dist (g x) (g y) := by
    rw [hgdist]
    have hdmem : (x, y) ∈ S :=
      Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hx, hy⟩, hne⟩
    calc
      1 = m⁻¹ * m := (inv_mul_cancel₀ hmpos.ne').symm
      _ ≤ m⁻¹ * dist (f x) (f y) :=
        mul_le_mul_of_nonneg_left (Finset.inf'_le d hdmem) (inv_nonneg.2 hmpos.le)
  have hgcontact : dist (g a) (g b) = 1 := by
    rw [hgdist, habdist']; exact inv_mul_cancel₀ hmpos.ne'
  have hCmin : HasMinDist1 C := by
    refine ⟨?_, ⟨g a, Finset.mem_image_of_mem g ha, g b, Finset.mem_image_of_mem g hb, hgcontact⟩⟩
    intro x hx y hy hxy
    obtain ⟨x₀, hxA, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨y₀, hyA, rfl⟩ := Finset.mem_image.mp hy
    exact hgsep x₀ hxA y₀ hyA fun h => hxy (by rw [h])
  have hle : diam (A : Set ℝ²) ≤ diam (C : Set ℝ²) := isMinOn_iff.mp hmin C ⟨hCcard, hCmin⟩
  have hupper : diam (C : Set ℝ²) ≤ m⁻¹ * diam (B : Set ℝ²) := by
    refine Metric.diam_le_of_forall_dist_le
      (mul_nonneg (inv_nonneg.2 hmpos.le) Metric.diam_nonneg) ?_
    intro x hx y hy
    obtain ⟨x₀, hxA, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨y₀, hyA, rfl⟩ := Finset.mem_image.mp hy
    rw [hgdist]
    exact mul_le_mul_of_nonneg_left (Metric.dist_le_diam_of_mem B.finite_toSet.isBounded
      (Finset.mem_image_of_mem f hxA) (Finset.mem_image_of_mem f hyA)) (inv_nonneg.2 hmpos.le)
  have hCdiam : diam (C : Set ℝ²) ≤ diam (B : Set ℝ²) := by
    apply hupper.trans
    exact (mul_le_mul_of_nonneg_right (inv_le_one_of_one_le₀ hm1) Metric.diam_nonneg).trans_eq
      (one_mul _)
  exact (not_lt_of_ge hle) (lt_of_le_of_lt hCdiam (by simpa [B] using hsmall))

end Erdos99

#print axioms Erdos99.optimal_no_smaller_image
#print axioms Erdos99.dist_eventually_decrease_of_negative_derivative
