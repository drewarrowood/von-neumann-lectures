# QuantumLogic: a Lean 4 + Mathlib check for Lecture X

Lean `v4.34.1` (pinned in `lean-toolchain`), Mathlib `v4.34.1` (commit `d13f23b`, pinned in `lake-manifest.json`).

This package is also published as a standalone repository, with the same code at the root, at https://github.com/drewarrowood/von-neumann-lean-quantum-logic (`axioms.txt` is generated from `QuantumLogic/Audit.lean`; `build_output.txt` records a successful `lake build`).

```bash
cd lean
lake exe cache get   # Mathlib's prebuilt files
lake build
```

`build_output.txt` is the output of the last build: 8929 jobs, no warnings, and the `#print axioms` report from `QuantumLogic/Audit.lean`.

## Files

- `QuantumLogic/Lattice.lean`: the lattice of closed subspaces of ℂ² (`Submodule ℂ (EuclideanSpace ℂ (Fin 2))`). Every subspace is closed in finite dimension (`isClosed_subspace`), so the closed span is the span (`closedSpan_eq_span`, `sup_eq_closedSpan_union`). Meet is intersection; negation is `Submodule.orthogonal`. With a = span{(1,0)} (S_z+), b = span{(1,1)} (S_x+), c = span{(1,−1)} (S_x−): `left_side : a ⊓ (b ⊔ c) = a`, `right_side : (a ⊓ b) ⊔ (a ⊓ c) = ⊥`, `distributivity_fails`, `not_distributive`, and `orth_b : bᗮ = c`.
- `QuantumLogic/Orthomodular.lean`: a structure `IsOrthomodular`, defined here because Mathlib has none, and `submodule_isOrthomodular`: in every finite-dimensional inner product space the subspaces with `ᗮ` satisfy Kᗮᗮ = K, antitonicity, K ⊓ Kᗮ = ⊥, K ⊔ Kᗮ = ⊤ and the orthomodular law. Each field is a Mathlib theorem. `L_summary`: on ℂ² the lattice is orthomodular, modular, and not distributive.
- `QuantumLogic/HiddenVariables.lean`: the 1932 argument in a qubit model. `Obs` holds the coefficients of a₀·I + x·σx + y·σy + z·σz, tied to the matrix by `spectrum_iff` (eigenvalues a₀ ± √(x²+y²+z²)) and `commute_iff` (commuting ⇔ parallel vectors). `no_dispersionFree_additive`: no assignment is both dispersion-free and `Additive` (additive for all pairs). `toyModel` is dispersion-free and `CommutingAdditive`. `scope` states both.
- `QuantumLogic/Audit.lean`: `#print axioms` for 17 main theorems.

## Sorry and axioms

There is no `sorry` in the project, and no `axiom` declaration. Every audited theorem depends only on `propext`, `Classical.choice` and `Quot.sound`.

## What Mathlib has (v4.34.1)

- No `Ortholattice`, `OrthocomplementedLattice` or `OrthomodularLattice` class; "orthomodular" occurs in no `.lean` file.
- `IsModularLattice` (`Mathlib/Order/ModularLattice.lean`), with an instance for `Submodule R M` (`Mathlib/LinearAlgebra/Span/Basic.lean:528`).
- `Submodule.orthogonal` with `inf_orthogonal_eq_bot`, `orthogonal_le`, `inf_orthogonal` (`Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`), `orthogonal_orthogonal`, `sup_orthogonal_of_hasOrthogonalProjection`, and the orthomodular law as `Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection` (`Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean:36`). The same for `ClosedSubmodule`.
- No Gleason theorem for quantum states (the "Gleason" hits are about projective topological spaces and Haar measure) and no Kochen–Specker.

## Scope

The machine certifies only the formal lattice and the toy model. It does not certify the physical claim that propositions about measurements behave this way, nor Putnam's 1968 claim that logic is empirical. The hidden-variable part rules out only the assignments that grant additivity for non-commuting observables (the point Hermann made in 1935 and Bell in 1966); `toyModel` is a single assignment, not Bell's model, and nothing here says it reproduces quantum statistics. Gleason's theorem (1957) and the Kochen–Specker theorem (1967) are later, separate results and are not formalized here.
