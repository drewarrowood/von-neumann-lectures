import QuantumLogic.Lattice

/-!
# Orthocomplement laws and the orthomodular law, in finite dimension

Mathlib (v4.34.1) has no bundled class for ortholattices or orthomodular lattices: there is
no `Ortholattice`, `OrthocomplementedLattice` or `OrthomodularLattice`, and the word
"orthomodular" does not occur in it. It does have every ingredient as a theorem about
`Submodule.orthogonal` (file `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean` and
`Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`), including the orthomodular
law itself, under the name `Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection`.

So the structure below is defined here, not taken from Mathlib, and its fields are filled
from those Mathlib theorems.
-/

namespace QuantumLogic

/-- An orthomodular lattice structure on a bounded lattice: an involutive, order-reversing
complement `perp` with `x ⊓ xᗮ = ⊥`, `x ⊔ xᗮ = ⊤`, and the orthomodular law.
(Defined in this project; Mathlib has no such class.) -/
structure IsOrthomodular (α : Type*) [Lattice α] [BoundedOrder α] (perp : α → α) : Prop where
  perp_perp : ∀ x, perp (perp x) = x
  perp_antitone : ∀ {x y}, x ≤ y → perp y ≤ perp x
  inf_perp : ∀ x, x ⊓ perp x = ⊥
  sup_perp : ∀ x, x ⊔ perp x = ⊤
  orthomodular : ∀ {x y}, x ≤ y → x ⊔ (perp x ⊓ y) = y

variable {𝕜 E : Type*} [RCLike 𝕜] [NormedAddCommGroup E] [InnerProductSpace 𝕜 E]
  [FiniteDimensional 𝕜 E]

/-- In any finite-dimensional inner product space, the subspaces with `ᗮ` form an
orthomodular lattice. Every field is a Mathlib theorem. -/
theorem submodule_isOrthomodular :
    IsOrthomodular (Submodule 𝕜 E) (fun K => Kᗮ) where
  perp_perp K := Submodule.orthogonal_orthogonal K
  perp_antitone h := Submodule.orthogonal_le h
  inf_perp K := Submodule.inf_orthogonal_eq_bot K
  sup_perp _ := Submodule.sup_orthogonal_of_hasOrthogonalProjection
  orthomodular h := Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection h

omit [FiniteDimensional 𝕜 E] in
/-- De Morgan, from Mathlib: (K ⊔ M)ᗮ = Kᗮ ⊓ Mᗮ. -/
theorem orth_sup (K M : Submodule 𝕜 E) : (K ⊔ M)ᗮ = Kᗮ ⊓ Mᗮ :=
  (Submodule.inf_orthogonal K M).symm

/-- The other De Morgan law, which needs `perp_perp`: (K ⊓ M)ᗮ = Kᗮ ⊔ Mᗮ. -/
theorem orth_inf (K M : Submodule 𝕜 E) : (K ⊓ M)ᗮ = Kᗮ ⊔ Mᗮ := by
  conv_lhs => rw [← Submodule.orthogonal_orthogonal K, ← Submodule.orthogonal_orthogonal M,
    Submodule.inf_orthogonal, Submodule.orthogonal_orthogonal]

/-- Mathlib's own instance: subspaces form a modular lattice (`IsModularLattice`). -/
example : IsModularLattice (Submodule 𝕜 E) := inferInstance

/-! ## On ℂ² -/

/-- The propositions of a spin-½ particle form an orthomodular lattice. -/
theorem L_isOrthomodular : IsOrthomodular L (fun K => Kᗮ) := submodule_isOrthomodular

/-- And a modular one (Mathlib's instance). -/
example : IsModularLattice L := inferInstance

/-- But not a distributive one (`not_distributive`, in `Lattice.lean`). Orthomodular and
modular, not distributive: the three statements together. -/
theorem L_summary :
    IsOrthomodular L (fun K => Kᗮ) ∧ IsModularLattice L ∧
      ¬ ∀ x y z : L, x ⊓ (y ⊔ z) = (x ⊓ y) ⊔ (x ⊓ z) :=
  ⟨L_isOrthomodular, inferInstance, not_distributive⟩

end QuantumLogic
