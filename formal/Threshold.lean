import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Convex.Topology
import Mathlib.Analysis.Normed.Module.Convex
import Mathlib.Topology.MetricSpace.Bounded
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Ring

/- Critical capacities in a convex carrier. All sets of sites are actual finite point sets.
   No import from the open problem or the previous reductions. -/
open Finset Metric Filter Topology
open scoped RealInnerProductSpace
namespace Threshold
noncomputable section
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def Sep (S : Finset E) (r : ℝ) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, x ≠ y → r ≤ dist x y
def Strict (S : Finset E) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, x ≠ y → 1 < dist x y
def MinimumOne (S : Finset E) : Prop :=
  Sep S 1 ∧ ∃ x ∈ S, ∃ y ∈ S, dist x y = 1
def D (S : Finset E) := diam (S : Set E)
def Global (S : Finset E) : Prop :=
  MinimumOne S ∧ IsMinOn D {U : Finset E | U.card = S.card ∧ MinimumOne U} S

def Capacity (P : Finset E → Prop) (k : ℕ) : Prop :=
  (∃ T, P T ∧ T.card = k) ∧ ∀ T, P T → T.card ≤ k

/-- After a vacancy, in every remaining nonempty subset some point admits
    a nonzero chord in K making nonnegative work on all remaining unit rows. -/
def Peels (K : Set E) (S : Finset E) : Prop :=
  ∀ U ⊆ S, U.Nonempty → ∃ x ∈ U, ∃ a ∈ K, a ≠ x ∧
   ∀ y ∈ U, dist x y = 1 → 0 ≤ ⟪x-y,a-x⟫

theorem strip_contacts {K : Set E} (cv : Convex ℝ K)
    (S : Finset E) (hs : ↑S ⊆ K) (sep : Sep S 1) (peel : Peels K S)
    (B : Finset E) (hb : ↑B ⊆ K) (good : Strict B)
    (cross : ∀ x ∈ S, ∀ y ∈ B, 1 < dist x y) :
    ∃ T : Finset E, ↑T ⊆ K ∧ Strict T ∧ T.card = S.card + B.card := by
  classical
  induction S using Finset.strongInductionOn generalizing B with
  | _ S ih =>
    by_cases emp : S.Nonempty
    · obtain ⟨x,hx,a,ha,hne,hd⟩ := peel S (by rfl) emp
      let f := fun t : ℝ => x + t • (a-x)
      have lim : Tendsto f (𝓝[>] 0) (𝓝 x) := by
        have cn : Continuous f := by unfold f; fun_prop
        simpa [f] using (cn.continuousWithinAt (x := 0) (s := Set.Ioi 0)).tendsto
      have near (y : E) (h : 1 < dist x y) :
          ∀ᶠ t in 𝓝[>] (0:ℝ), 1 < dist (f t) y :=
        (lim.dist tendsto_const_nhds).eventually (lt_mem_nhds h)
      have keep : ∀ᶠ t in 𝓝[>] (0:ℝ), ∀ y ∈ B, 1 < dist (f t) y :=
        (eventually_all_finset B).mpr fun y hy => near y (cross x hx y hy)
      have pos : ∀ᶠ t in 𝓝[>] (0:ℝ), 0 < t := self_mem_nhdsWithin
      have free : ∀ᶠ t in 𝓝[>] (0:ℝ), ∀ y ∈ S.erase x, 1 < dist (f t) y := by
        refine (eventually_all_finset _).mpr ?_
        intro y hy
        obtain ⟨hyx,hys⟩ := mem_erase.mp hy
        rcases (sep x hx y hys hyx.symm).eq_or_lt with eq|lt
        · filter_upwards [pos] with t ht
          have hp : 0 < ‖t • (a-x)‖ := norm_pos_iff.mpr
            (smul_ne_zero ht.ne' (sub_ne_zero.mpr hne))
          have hu := mul_nonneg ht.le (hd y hys eq.symm)
          rw [dist_eq_norm] at eq
          rw [dist_eq_norm, show f t-y = (x-y)+t • (a-x) by unfold f; abel]
          have h2 := norm_add_sq_real (x-y) (t • (a-x))
          rw [real_inner_smul_right] at h2
          nlinarith [norm_nonneg ((x-y)+t • (a-x))]
        · exact near y lt
      have small : ∀ᶠ t in 𝓝[>] (0:ℝ), t < 1 :=
        mem_nhdsWithin_of_mem_nhds (gt_mem_nhds zero_lt_one)
      obtain ⟨t,⟨hk,hf⟩,ht,h1⟩ := ((keep.and free).and (pos.and small)).exists
      have hkf := cv.add_smul_sub_mem (hs hx) ha (t := t) ⟨ht.le,h1.le⟩
      have fresh : f t ∉ B := by
        intro h
        have h0 := hk _ h
        rw [dist_self] at h0
        linarith
      have good' : Strict (insert (f t) B) := by
        intro u hu v hv huv
        rcases mem_insert.mp hu with rfl|hu <;> rcases mem_insert.mp hv with rfl|hv
        · exact (huv rfl).elim
        · exact hk v hv
        · rw [dist_comm]; exact hk u hu
        · exact good u hu v hv huv
      have sub := erase_subset x S
      obtain ⟨T,hT,hsT,hc⟩ := ih (S.erase x) (erase_ssubset hx)
        (fun _ h => hs (sub h)) (fun u hu v hv => sep u (sub hu) v (sub hv))
        (fun U h => peel U (h.trans sub)) (insert (f t) B)
        (by simpa only [coe_insert, Set.insert_subset_iff] using And.intro hkf hb)
        good' (by
          intro u hu v hv
          rcases mem_insert.mp hv with rfl|hv
          · rw [dist_comm]; exact hf u hu
          · exact cross u (sub hu) v hv)
      rw [card_insert_of_notMem fresh] at hc
      exact ⟨T,hT,hsT,by have := card_erase_add_one hx; omega⟩
    · rw [not_nonempty_iff_eq_empty.mp emp]
      exact ⟨B,hb,good,by simp⟩

omit [InnerProductSpace ℝ E] in
theorem min_pair (T : Finset E) (h : 1 < T.card) :
    ∃ x ∈ T, ∃ y ∈ T, x ≠ y ∧ Sep T (dist x y) := by
  classical
  let P := (T ×ˢ T).filter fun p => p.1 ≠ p.2
  obtain ⟨x,hx,y,hy,hne⟩ := one_lt_card.mp h
  have hn : P.Nonempty := ⟨(x,y),mem_filter.mpr ⟨mem_product.mpr ⟨hx,hy⟩,hne⟩⟩
  obtain ⟨p,hp,hm⟩ := exists_min_image P (fun p => dist p.1 p.2) hn
  obtain ⟨h0,h1⟩ := mem_filter.mp hp
  obtain ⟨h2,h3⟩ := mem_product.mp h0
  exact ⟨_,h2,_,h3,h1,fun u hu v hv huv =>
    hm (u,v) (mem_filter.mpr ⟨mem_product.mpr ⟨hu,hv⟩,huv⟩)⟩

theorem ratio_bound (A T : Finset E) (gl : Global A) (hn : 1 < A.card)
    (hc : T.card = A.card) (ht : Sep T 1) :
    D A ≤ D T ∧ (Strict T → D A < D T) := by
  classical
  obtain ⟨x,hx,y,hy,ne,md⟩ := min_pair T (by omega)
  let r := dist x y
  have hr : 1 ≤ r := ht x hx y hy ne
  have hp : 0 < r := by linarith
  let f := fun p : E => r⁻¹ • p
  have law (u v : E) : dist (f u) (f v) = dist u v / r := by
    unfold f
    rw [dist_smul₀, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hp),div_eq_inv_mul]
  have hi : Function.Injective f := by
    intro u v huv
    have := law u v
    rw [huv,dist_self] at this
    exact dist_eq_zero.mp ((div_eq_zero_iff.mp this.symm).resolve_right hp.ne')
  have he : MinimumOne (T.image f) := by
    constructor
    · intro u hu v hv huv
      obtain ⟨i,hi,rfl⟩ := mem_image.mp hu
      obtain ⟨j,hj,rfl⟩ := mem_image.mp hv
      rw [law, le_div_iff₀ hp, one_mul]
      exact md i hi j hj (fun hij => huv (congrArg f hij))
    · exact ⟨f x,mem_image_of_mem _ hx,f y,mem_image_of_mem _ hy,
          (law x y).trans (div_self hp.ne')⟩
  have bound : D (T.image f) ≤ D T/r := by
    refine diam_le_of_forall_dist_le (div_nonneg diam_nonneg hp.le) ?_
    intro u hu v hv
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hu
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hv
    rw [law]
    exact div_le_div_of_nonneg_right (dist_le_diam_of_mem T.finite_toSet.isBounded hi hj) hp.le
  have opt : D A ≤ D (T.image f) := gl.2 (show T.image f ∈ {B : Finset E | B.card = A.card ∧ MinimumOne B} from
    ⟨(card_image_of_injective T hi).trans hc,he⟩)
  have h := (le_div_iff₀ hp).mp (opt.trans bound)
  have pos : 0 < D A := by
    obtain ⟨a,ha,b,hb,e⟩ := gl.1.2
    exact lt_of_lt_of_le (by rw [e]; norm_num : 0 < dist a b)
      (dist_le_diam_of_mem A.finite_toSet.isBounded ha hb)
  constructor
  · nlinarith
  · intro s
    have : 1 < r := s x hx y hy ne
    nlinarith



theorem contract_inside {K : Set E} (cv : Convex ℝ K)
    (ki : (interior K).Nonempty) (bd : Bornology.IsBounded K)
    {U : Finset E} (sub : ↑U ⊆ K) (sep : Strict U)
    (hd : 0 < diam K) :
    ∃ T : Finset E, ↑T ⊆ interior K ∧ Strict T ∧ D T < diam K ∧ T.card = U.card := by
  classical
  obtain ⟨p,hp⟩ := ki
  let f := fun (r : ℝ) (x : E) => (1-r) • p + r • x
  have law (r : ℝ) (hr : 0 < r) (x y : E) :
      dist (f r x) (f r y) = r * dist x y := by
    unfold f
    rw [dist_add_left,dist_smul₀,Real.norm_eq_abs,abs_of_pos hr]
  have go : ∀ᶠ r in 𝓝 (1:ℝ), ∀ x ∈ U, ∀ y ∈ U, x ≠ y → 1 < r * dist x y := by
    refine (eventually_all_finset U).mpr ?_
    intro x hx
    refine (eventually_all_finset U).mpr ?_
    intro y hy
    by_cases ne : x = y
    · exact Eventually.of_forall fun _ h => (h ne).elim
    have pre : Tendsto (fun t : ℝ => t * dist x y) (𝓝 1) (𝓝 (1*dist x y)) :=
      tendsto_id.mul tendsto_const_nhds
    have h : 1 < 1 * dist x y := by simpa using sep x hx y hy ne
    filter_upwards [pre.eventually (lt_mem_nhds h)] with t ht _
    exact ht
  have ok : ∀ᶠ r in 𝓝[<] (1:ℝ), 0 < r ∧ r < 1 :=
    (show ∀ᶠ r in 𝓝[<] (1:ℝ), 0 < r from
       mem_nhdsWithin_of_mem_nhds (lt_mem_nhds zero_lt_one)).and self_mem_nhdsWithin
  obtain ⟨r,⟨h0,h1⟩,hs⟩ := (ok.and (go.filter_mono nhdsWithin_le_nhds)).exists
  have inj : Function.Injective (f r) := by
    intro x y hxy
    have := law r h0 x y
    rw [hxy,dist_self] at this
    exact dist_eq_zero.mp ((mul_eq_zero.mp this.symm).resolve_left h0.ne')
  refine ⟨U.image (f r),?_,?_,?_,card_image_of_injective U inj⟩
  · intro y hy
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
    exact cv.combo_interior_self_mem_interior hp (sub hx) (sub_pos.mpr h1) h0.le (by ring)
  · intro a ha b hb hab
    obtain ⟨x,hx,rfl⟩ := mem_image.mp ha
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hb
    rw [law r h0]
    exact hs x hx y hy (fun he => hab (congrArg (f r) he))
  · refine lt_of_le_of_lt (b := r * diam K) ?_ (mul_lt_of_lt_one_left hd h1)
    refine diam_le_of_forall_dist_le (mul_nonneg h0.le hd.le) ?_
    intro a ha b hb
    obtain ⟨x,hx,rfl⟩ := mem_image.mp ha
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hb
    rw [law r h0]
    exact mul_le_mul_of_nonneg_left (dist_le_diam_of_mem bd (sub hx) (sub hy)) h0.le

/-- Exact capacities, with arbitrary weakly separated rivals. -/
theorem critical_capacity [DecidableEq E] (A : Finset E) (gl : Global A) (hn : 1 < A.card)
    (K : Set E) (cv : Convex ℝ K) (ki : (interior K).Nonempty)
    (bd : Bornology.IsBounded K) (sub : ↑A ⊆ K) (eq : diam K = D A)
    (v : E) (hv : v ∈ A) (release : Peels K (A.erase v)) :
    Capacity (fun T : Finset E => Sep T 1 ∧ D T < D A) (A.card-1) ∧
    Capacity (fun T : Finset E => ↑T ⊆ interior K ∧ Strict T) (A.card-1) ∧
    Capacity (fun T : Finset E => ↑T ⊆ K ∧ Strict T) (A.card-1) ∧
    (∀ T : Finset E, T.card = A.card → Strict T → D A < D T) := by
  have weak (T : Finset E) (h : Strict T) : Sep T 1 :=
    fun u hu w hw e => (h u hu w hw e).le
  have sharp (T : Finset E) (hc : T.card = A.card) (h : Strict T) : D A < D T :=
    (ratio_bound A T gl hn hc (weak T h)).2 h
  have small (T : Finset E) (h : Sep T 1) (hi : D T < D A) : T.card ≤ A.card-1 := by
    by_contra! bad
    obtain ⟨S,ss,cs⟩ := exists_subset_card_eq (show A.card ≤ T.card by omega)
    have hle := (ratio_bound A S gl hn cs (fun x hx y hy => h x (ss hx) y (ss hy))).1
    exact hi.not_ge (hle.trans (diam_mono (coe_subset.mpr ss) T.finite_toSet.isBounded))
  have smallK (T : Finset E) (hs : ↑T ⊆ K) (h : Strict T) : T.card ≤ A.card-1 := by
    by_contra! bad
    obtain ⟨S,ss,cs⟩ := exists_subset_card_eq (show A.card ≤ T.card by omega)
    have gt := sharp S cs (fun x hx y hy => h x (ss hx) y (ss hy))
    exact gt.not_ge ((diam_mono (Set.Subset.trans (coe_subset.mpr ss) hs) bd).trans_eq eq)
  have pos : 0 < diam K := by
    obtain ⟨a,ha,b,hb,hab⟩ := gl.1.2
    exact lt_of_lt_of_le (by rw [hab]; norm_num : 0 < dist a b)
      (dist_le_diam_of_mem bd (sub ha) (sub hb))
  have sm := erase_subset v A
  obtain ⟨U,hu,su,cu⟩ := strip_contacts cv (A.erase v)
    (fun _ h => sub (sm h)) (fun x hx y hy => gl.1.1 x (sm hx) y (sm hy)) release ∅
    (by simp) (by simp [Strict]) (by simp)
  obtain ⟨T,ht,st,dt,ct⟩ := contract_inside cv ki bd hu su pos
  rw [eq] at dt
  have count : T.card = A.card-1 := by have := card_erase_add_one hv; simp at cu; omega
  exact ⟨⟨⟨T,⟨weak T st,dt⟩,count⟩,fun B h => small B h.1 h.2⟩,
     ⟨⟨T,⟨ht,st⟩,count⟩,fun B h => smallK B (h.1.trans interior_subset) h.2⟩,
     ⟨⟨T,⟨ht.trans interior_subset,st⟩,count⟩,fun B h => smallK B h.1 h.2⟩,sharp⟩



/-- A deleted cyclic wall supplies this ordering by starting after the vacancy.
    Arbitrarily many noncontact sites can have any rank. -/
theorem ordered_wall_threshold [DecidableEq E] (A : Finset E) (gl : Global A)
    (hn : 1 < A.card) (K : Set E) (cv : Convex ℝ K) (ki : (interior K).Nonempty)
    (bd : Bornology.IsBounded K) (sub : ↑A ⊆ K) (eq : diam K = D A)
    (v : E) (hv : v ∈ A) (rank : E → ℕ) (prev : E → E)
    (anchor : ∀ x ∈ A.erase v, prev x ∈ A ∧ prev x ≠ x)
    (angle : ∀ x ∈ A.erase v, ∀ y ∈ A.erase v, rank x ≤ rank y →
        dist x y = 1 → 0 ≤ ⟪x-y,prev x-x⟫) :
    Capacity (fun T : Finset E => Sep T 1 ∧ D T < D A) (A.card-1) ∧
    Capacity (fun T : Finset E => ↑T ⊆ interior K ∧ Strict T) (A.card-1) ∧
    Capacity (fun T : Finset E => ↑T ⊆ K ∧ Strict T) (A.card-1) ∧
    (∀ T : Finset E, T.card = A.card → Strict T → D A < D T) := by
  apply critical_capacity A gl hn K cv ki bd sub eq v hv
  intro U hU he
  obtain ⟨x,hx,low⟩ := exists_min_image U rank he
  obtain ⟨p,q⟩ := anchor x (hU hx)
  exact ⟨x,hx,prev x,sub p,q,fun y hy => angle x (hU hx) y (hU hy) (low y hy)⟩

#print axioms ordered_wall_threshold
end
end Threshold
