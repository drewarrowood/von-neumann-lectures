import Mathlib

/-!
# The lattice of closed subspaces of ℂ², and the spin-½ failure of distributivity

* The Hilbert space is `H = EuclideanSpace ℂ (Fin 2)`, that is ℂ² with the standard
  inner product.
* A proposition is a closed subspace. In finite dimension every subspace is closed
  (`isClosed_subspace`), so the lattice of closed subspaces is Mathlib's
  `Submodule ℂ H`.
* Meet is intersection (`coe_inf`). Join is the closed linear span of the union; in finite
  dimension the span is already closed (`closedSpan_eq_span`), so the join is just the span
  (`sup_eq_span_union`).
* Negation is the orthogonal complement `Kᗮ` (`Submodule.orthogonal`).

What this file certifies is a fact about this lattice and nothing else. It does not certify
that propositions about measurements behave this way (a physical claim), nor Putnam's 1968
claim that logic is empirical (a philosophical claim).
-/

open Submodule

namespace QuantumLogic

/-- ℂ² with its standard inner product. -/
abbrev H := EuclideanSpace ℂ (Fin 2)

/-- The propositions: subspaces of ℂ², all of them closed. -/
abbrev L := Submodule ℂ H

/-! ## The lattice operations -/

/-- In finite dimension every subspace is closed. -/
theorem isClosed_subspace (K : L) : IsClosed (K : Set H) :=
  K.closed_of_finiteDimensional

/-- So the closed span of any set is just its span. -/
theorem closedSpan_eq_span (s : Set H) : (span ℂ s).topologicalClosure = span ℂ s :=
  (isClosed_subspace _).submodule_topologicalClosure_eq

/-- Meet is intersection. -/
theorem coe_inf (K M : L) : ((K ⊓ M : L) : Set H) = (K : Set H) ∩ M :=
  Submodule.coe_inf

/-- Join is the span of the union (already closed, by `closedSpan_eq_span`). -/
theorem sup_eq_span_union (K M : L) : K ⊔ M = span ℂ ((K : Set H) ∪ M) := by
  rw [Submodule.span_union, span_eq, span_eq]

/-- Join is the *closed* span of the union, as Birkhoff and von Neumann define it. -/
theorem sup_eq_closedSpan_union (K M : L) :
    K ⊔ M = (span ℂ ((K : Set H) ∪ M)).topologicalClosure := by
  rw [closedSpan_eq_span, sup_eq_span_union]

/-! ## Three spin states -/

/-- `|S_z = +½⟩`, the vector (1, 0). -/
noncomputable def zUp : H := !₂[1, 0]
/-- `|S_x = +½⟩` up to normalization, the vector (1, 1). -/
noncomputable def xUp : H := !₂[1, 1]
/-- `|S_x = −½⟩` up to normalization, the vector (1, −1). -/
noncomputable def xDown : H := !₂[1, -1]

/-- a = "S_z = +½" -/
noncomputable def a : L := ℂ ∙ zUp
/-- b = "S_x = +½" -/
noncomputable def b : L := ℂ ∙ xUp
/-- c = "S_x = −½" -/
noncomputable def c : L := ℂ ∙ xDown

/-- b ⊔ c is the whole plane: (x₀, x₁) = ((x₀+x₁)/2)(1,1) + ((x₀−x₁)/2)(1,−1). -/
theorem b_sup_c : b ⊔ c = ⊤ := by
  rw [eq_top_iff]
  intro x _
  rw [Submodule.mem_sup]
  refine ⟨((x 0 + x 1) / 2) • xUp, mem_span_singleton.mpr ⟨_, rfl⟩,
    ((x 0 - x 1) / 2) • xDown, mem_span_singleton.mpr ⟨_, rfl⟩, ?_⟩
  ext i
  fin_cases i <;> simp [xUp, xDown] <;> ring

/-- Two distinct lines through the origin meet only in 0: a ⊓ b = ⊥. -/
theorem a_inf_b : a ⊓ b = ⊥ := by
  rw [eq_bot_iff]
  intro x hx
  rw [Submodule.mem_inf] at hx
  obtain ⟨s, rfl⟩ := mem_span_singleton.mp hx.1
  obtain ⟨t, ht⟩ := mem_span_singleton.mp hx.2
  have h0 : t = s := by simpa [zUp, xUp] using congrArg (fun v : H => v 0) ht
  have h1 : t = 0 := by simpa [zUp, xUp] using congrArg (fun v : H => v 1) ht
  rw [Submodule.mem_bot, ← h0, h1, zero_smul]

/-- a ⊓ c = ⊥. -/
theorem a_inf_c : a ⊓ c = ⊥ := by
  rw [eq_bot_iff]
  intro x hx
  rw [Submodule.mem_inf] at hx
  obtain ⟨s, rfl⟩ := mem_span_singleton.mp hx.1
  obtain ⟨t, ht⟩ := mem_span_singleton.mp hx.2
  have h0 : t = s := by simpa [zUp, xDown] using congrArg (fun v : H => v 0) ht
  have h1 : t = 0 := by simpa [zUp, xDown] using congrArg (fun v : H => v 1) ht
  rw [Submodule.mem_bot, ← h0, h1, zero_smul]

theorem a_ne_bot : a ≠ ⊥ := by
  intro h
  have : zUp ∈ a := mem_span_singleton_self zUp
  rw [h, Submodule.mem_bot] at this
  have h0 := congrArg (fun v : H => v 0) this
  simp [zUp] at h0

/-- Left side: a ⊓ (b ⊔ c) = a. -/
theorem left_side : a ⊓ (b ⊔ c) = a := by
  rw [b_sup_c, inf_top_eq]

/-- Right side: (a ⊓ b) ⊔ (a ⊓ c) = ⊥. -/
theorem right_side : (a ⊓ b) ⊔ (a ⊓ c) = ⊥ := by
  rw [a_inf_b, a_inf_c, sup_bot_eq]

/-- **The spin-½ failure of distributivity.** -/
theorem distributivity_fails : a ⊓ (b ⊔ c) ≠ (a ⊓ b) ⊔ (a ⊓ c) := by
  rw [left_side, right_side]
  exact a_ne_bot

/-- So the lattice of subspaces of ℂ² is not distributive. -/
theorem not_distributive :
    ¬ ∀ x y z : L, x ⊓ (y ⊔ z) = (x ⊓ y) ⊔ (x ⊓ z) :=
  fun h => distributivity_fails (h a b c)

/-! ## Negation: c is the orthogonal complement of b -/

theorem mem_orth_xUp (x : H) : x ∈ bᗮ ↔ x 0 + x 1 = 0 := by
  rw [b, Submodule.mem_orthogonal_singleton_iff_inner_right,
    EuclideanSpace.inner_eq_star_dotProduct]
  simp [xUp, dotProduct, Fin.sum_univ_two]

/-- "S_x = −½" is the negation of "S_x = +½": bᗮ = c. -/
theorem orth_b : bᗮ = c := by
  apply le_antisymm
  · intro x hx
    rw [mem_orth_xUp] at hx
    refine mem_span_singleton.mpr ⟨x 0, ?_⟩
    ext i
    fin_cases i
    · simp [xDown]
    · simp [xDown]
      linear_combination -hx
  · intro x hx
    obtain ⟨t, rfl⟩ := mem_span_singleton.mp hx
    rw [mem_orth_xUp]
    simp [xDown]

end QuantumLogic
