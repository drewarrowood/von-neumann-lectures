-- Lecture IV checks (core Lean 4, no Mathlib). von Neumann likeness, 7 Dec 2026.

-- 1. The darapti-noimport statement, closed, is false: the empty type is a model of the premises.
theorem darapti_noimport_false :
    ¬ (∀ {α : Type} (S P R : α → Prop),
        (∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) := by
  intro h
  obtain ⟨x, _, _⟩ := h (α := Empty) (fun _ => True) (fun _ => True) (fun _ => True)
    (fun _ _ => trivial) (fun _ _ => trivial)
  exact x.elim

-- 2. Why a kernel-checked `orig ↔ restated` between CLOSED statements is weak:
--    any two false propositions are equivalent, whatever they say.
theorem any_two_false_equiv {A B : Prop} (ha : ¬ A) (hb : ¬ B) : A ↔ B :=
  ⟨fun a => (ha a).elim, fun b => (hb b).elim⟩

-- So the darapti statement is kernel-equivalent to an unrelated false statement:
theorem darapti_iff_zero_eq_one :
    (∀ {α : Type} (S P R : α → Prop),
        (∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) ↔ (0 = 1) :=
  any_two_false_equiv darapti_noimport_false (by decide)

-- 3. The stronger, pointwise check: equivalence for every model, before closing.
--    This one says the restatement (renamed binders, swapped conjuncts) is the same
--    condition on every (α, S, P, R), which no unrelated statement satisfies.
theorem darapti_pointwise {α : Type} (S P R : α → Prop) :
    ((∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) ↔
    ((∀ y, S y → R y) → (∀ y, S y → P y) → ∃ y, P y ∧ R y) := by
  constructor
  · intro h hR hP
    obtain ⟨x, hr, hp⟩ := h hP hR
    exact ⟨x, hp, hr⟩
  · intro h hP hR
    obtain ⟨x, hp, hr⟩ := h hR hP
    exact ⟨x, hr, hp⟩

#print axioms darapti_iff_zero_eq_one
#print axioms darapti_pointwise
