import QuantumLogic.Lattice
import QuantumLogic.Orthomodular
import QuantumLogic.HiddenVariables

/-! # What each main theorem rests on

`lake build` prints one line per theorem. `sorryAx` would appear here if any proof had a
hole; the expected axioms are Lean's three: `propext`, `Classical.choice`, `Quot.sound`. -/

open QuantumLogic QuantumLogic.HiddenVariables

-- Part 1: the lattice of subspaces of ℂ²
#print axioms QuantumLogic.closedSpan_eq_span
#print axioms QuantumLogic.sup_eq_closedSpan_union
#print axioms QuantumLogic.b_sup_c
#print axioms QuantumLogic.a_inf_b
#print axioms QuantumLogic.a_inf_c
#print axioms QuantumLogic.distributivity_fails
#print axioms QuantumLogic.not_distributive
#print axioms QuantumLogic.orth_b
#print axioms QuantumLogic.submodule_isOrthomodular
#print axioms QuantumLogic.orth_inf
#print axioms QuantumLogic.L_summary
-- Part 3: the 1932 argument in a qubit toy model
#print axioms QuantumLogic.HiddenVariables.Obs.spectrum_iff
#print axioms QuantumLogic.HiddenVariables.Obs.commute_iff
#print axioms QuantumLogic.HiddenVariables.no_dispersionFree_additive
#print axioms QuantumLogic.HiddenVariables.toyModel_dispersionFree
#print axioms QuantumLogic.HiddenVariables.toyModel_commutingAdditive
#print axioms QuantumLogic.HiddenVariables.scope
