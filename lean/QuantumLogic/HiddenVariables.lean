import Mathlib

/-!
# The 1932 argument against dispersion-free ensembles, in a qubit toy model

**Model.** An observable of a qubit is a Hermitian 2×2 matrix
`a₀·I + x·σx + y·σy + z·σz` with real coefficients; `Obs` records the four coefficients and
`Obs.toMatrix` gives the matrix. Its eigenvalues are `a₀ ± √(x² + y² + z²)`
(`spectrum_iff`, proved from the characteristic polynomial). Two observables commute exactly
when their vectors (x, y, z) have zero cross product (`commute_iff`).

**Hypotheses.**
* `DispersionFree v`: the value assignment `v` gives each observable one of its eigenvalues.
* `Additive v`: `v (A + B) = v A + v B` for **all** A, B, commuting or not. This is the
  hypothesis the 1932 argument needed for non-commuting observables.
* `CommutingAdditive v`: the same, but **only** for commuting A, B.

**Results.**
* `no_dispersionFree_additive`: no `v` is both dispersion-free and additive. The witnesses are
  σx, σz and σx + σz, with values ±1, ±1 and ±√2.
* `toyModel_dispersionFree`, `toyModel_commutingAdditive`: an explicit hidden-variable
  assignment is dispersion-free and additive on commuting pairs.
* `scope`: the two together. The argument rules out exactly the models that grant
  additivity for non-commuting observables, and no others.

This is a finite toy, not the infinite-dimensional argument of the *Grundlagen*, and the toy
model is a single value assignment: no claim is made here that a distribution over such
assignments reproduces quantum statistics.
-/

namespace QuantumLogic.HiddenVariables

open Matrix Complex

/-- The observable `a₀·I + x·σx + y·σy + z·σz`, by its real coefficients. -/
@[ext]
structure Obs where
  a₀ : ℝ
  x : ℝ
  y : ℝ
  z : ℝ

namespace Obs

instance : Add Obs := ⟨fun A B => ⟨A.a₀ + B.a₀, A.x + B.x, A.y + B.y, A.z + B.z⟩⟩

@[simp] lemma add_a₀ (A B : Obs) : (A + B).a₀ = A.a₀ + B.a₀ := rfl
@[simp] lemma add_x (A B : Obs) : (A + B).x = A.x + B.x := rfl
@[simp] lemma add_y (A B : Obs) : (A + B).y = A.y + B.y := rfl
@[simp] lemma add_z (A B : Obs) : (A + B).z = A.z + B.z := rfl

/-- The Hermitian matrix: [[a₀ + z, x − iy], [x + iy, a₀ − z]]. -/
noncomputable def toMatrix (A : Obs) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(A.a₀ + A.z : ℂ), A.x - A.y * I; A.x + A.y * I, A.a₀ - A.z]

/-- The parametrization is additive: the matrix of a sum is the sum of the matrices. -/
theorem toMatrix_add (A B : Obs) : (A + B).toMatrix = A.toMatrix + B.toMatrix := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [toMatrix] <;> ring

/-- The length of the vector (x, y, z). -/
noncomputable def r (A : Obs) : ℝ := Real.sqrt (A.x ^ 2 + A.y ^ 2 + A.z ^ 2)

/-- The characteristic polynomial: det(A − t·I) = (a₀ − t)² − (x² + y² + z²). -/
theorem det_sub (A : Obs) (t : ℝ) :
    (A.toMatrix - (t : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)).det =
      (((A.a₀ - t) ^ 2 - (A.x ^ 2 + A.y ^ 2 + A.z ^ 2) : ℝ) : ℂ) := by
  rw [Matrix.det_fin_two]
  simp [toMatrix]
  ring_nf
  simp [Complex.ext_iff, pow_two]
  ring

/-- `t` is an eigenvalue of A (as a real number) iff `t = a₀ ± r`. -/
def IsEigenvalue (A : Obs) (t : ℝ) : Prop := t = A.a₀ + A.r ∨ t = A.a₀ - A.r

theorem spectrum_iff (A : Obs) (t : ℝ) :
    (A.toMatrix - (t : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)).det = 0 ↔ IsEigenvalue A t := by
  rw [det_sub, Complex.ofReal_eq_zero, IsEigenvalue]
  have hr : A.r ^ 2 = A.x ^ 2 + A.y ^ 2 + A.z ^ 2 :=
    Real.sq_sqrt (by positivity)
  constructor
  · intro h
    have : (t - (A.a₀ + A.r)) * (t - (A.a₀ - A.r)) = 0 := by nlinarith
    rcases mul_eq_zero.mp this with h1 | h1
    · left; linarith
    · right; linarith
  · rintro (h | h) <;> subst h <;> nlinarith

/-- Compatibility: the vectors (x, y, z) are parallel (zero cross product). -/
def Compatible (A B : Obs) : Prop :=
  A.y * B.z - A.z * B.y = 0 ∧ A.z * B.x - A.x * B.z = 0 ∧ A.x * B.y - A.y * B.x = 0

/-- Compatible observables are exactly the commuting matrices. -/
theorem commute_iff (A B : Obs) : Commute A.toMatrix B.toMatrix ↔ Compatible A B := by
  rw [Commute, SemiconjBy, ← Matrix.ext_iff]
  simp only [Fin.forall_fin_two]
  simp [toMatrix, Matrix.mul_apply, Fin.sum_univ_two, Complex.ext_iff, Compatible]
  constructor
  · rintro ⟨⟨⟨-, h00⟩, ⟨h01r, h01i⟩⟩, -⟩
    exact ⟨by linear_combination h01i / 2, by linear_combination h01r / 2,
      by linear_combination h00 / 2⟩
  · rintro ⟨h1, h2, h3⟩
    refine ⟨⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩, ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩⟩ <;> nlinarith

end Obs

open Obs

/-- A dispersion-free assignment: every observable gets one of its eigenvalues. -/
def DispersionFree (v : Obs → ℝ) : Prop := ∀ A, IsEigenvalue A (v A)

/-- The 1932 hypothesis, here explicit: expectation values add for **all** pairs,
commuting or not. On a dispersion-free state the expectation is the value itself. -/
def Additive (v : Obs → ℝ) : Prop := ∀ A B, v (A + B) = v A + v B

/-- The weaker hypothesis: additivity only for commuting (compatible) pairs. -/
def CommutingAdditive (v : Obs → ℝ) : Prop := ∀ A B, Compatible A B → v (A + B) = v A + v B

/-- σx -/
def σx : Obs := ⟨0, 1, 0, 0⟩
/-- σz -/
def σz : Obs := ⟨0, 0, 0, 1⟩

lemma r_σx : σx.r = 1 := by simp [Obs.r, σx]
lemma r_σz : σz.r = 1 := by simp [Obs.r, σz]
lemma r_σx_σz : (σx + σz).r = Real.sqrt 2 := by
  simp [Obs.r, σx, σz]; norm_num

/-- σx and σz do not commute. -/
theorem σx_σz_not_compatible : ¬ Compatible σx σz := by
  simp [Compatible, σx, σz]

/-- **The toy version of the 1932 argument.** No assignment is both dispersion-free and
additive: v(σx) = ±1 and v(σz) = ±1, so their sum is in {−2, 0, 2}, but v(σx + σz) = ±√2. -/
theorem no_dispersionFree_additive : ¬ ∃ v, DispersionFree v ∧ Additive v := by
  rintro ⟨v, hdf, hadd⟩
  have hx := hdf σx
  have hz := hdf σz
  have hs := hdf (σx + σz)
  rw [IsEigenvalue, r_σx] at hx
  rw [IsEigenvalue, r_σz] at hz
  rw [IsEigenvalue, r_σx_σz] at hs
  rw [hadd] at hs
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  simp [σx, σz] at hx hz hs
  rcases hx with hx | hx <;> rcases hz with hz | hz <;> rcases hs with hs | hs <;>
    rw [hx, hz] at hs <;> nlinarith [h2, Real.sqrt_nonneg 2]

/-! ## A hidden-variable assignment that is additive on commuting pairs -/

/-- An orientation of the vector (x, y, z): the sign of its first nonzero coordinate
(1 for the zero vector). It plays the part of the hidden variable: it fixes, for each
line of observables, which end of the spectrum is realized. -/
noncomputable def o (x y z : ℝ) : ℝ :=
  if x ≠ 0 then SignType.sign x
  else if y ≠ 0 then SignType.sign y
  else if z ≠ 0 then SignType.sign z else 1

/-- The part of the model that sees the vector: f(v) = o(v) · |v|. -/
noncomputable def f (x y z : ℝ) : ℝ := o x y z * Real.sqrt (x ^ 2 + y ^ 2 + z ^ 2)

/-- The toy hidden-variable model: v(A) = a₀ + o(x, y, z) · √(x² + y² + z²). -/
noncomputable def toyModel (A : Obs) : ℝ := A.a₀ + f A.x A.y A.z

lemma o_cases (x y z : ℝ) : o x y z = 1 ∨ o x y z = -1 := by
  unfold o
  split_ifs with h1 h2 h3
  · rcases lt_or_gt_of_ne h1 with h | h <;> simp [h]
  · rcases lt_or_gt_of_ne h2 with h | h <;> simp [h]
  · rcases lt_or_gt_of_ne h3 with h | h <;> simp [h]
  · simp

/-- It is dispersion-free. -/
theorem toyModel_dispersionFree : DispersionFree toyModel := by
  intro A
  unfold toyModel f IsEigenvalue Obs.r
  rcases o_cases A.x A.y A.z with h | h <;> rw [h]
  · left; ring
  · right; ring

lemma toyModel_eq (A : Obs) : toyModel A = A.a₀ + f A.x A.y A.z := rfl

lemma sign_mul_abs (k : ℝ) : (SignType.sign k : ℝ) * |k| = k := by
  rcases lt_trichotomy k 0 with h | h | h
  · simp [h, abs_of_neg h]
  · simp [h]
  · simp [h, abs_of_pos h]

lemma o_smul {k : ℝ} (hk : k ≠ 0) (x y z : ℝ) (h0 : ¬ (x = 0 ∧ y = 0 ∧ z = 0)) :
    o (k * x) (k * y) (k * z) = SignType.sign k * o x y z := by
  unfold o
  simp only [ne_eq, mul_eq_zero, hk, false_or, sign_mul, SignType.coe_mul]
  split_ifs <;> simp_all

/-- f is homogeneous of degree one: f(k·v) = k·f(v), for every real k. -/
lemma f_smul (k x y z : ℝ) : f (k * x) (k * y) (k * z) = k * f x y z := by
  have hs : Real.sqrt ((k * x) ^ 2 + (k * y) ^ 2 + (k * z) ^ 2) =
      |k| * Real.sqrt (x ^ 2 + y ^ 2 + z ^ 2) := by
    rw [show (k * x) ^ 2 + (k * y) ^ 2 + (k * z) ^ 2 = k ^ 2 * (x ^ 2 + y ^ 2 + z ^ 2) by ring,
      Real.sqrt_mul (sq_nonneg k), Real.sqrt_sq_eq_abs]
  by_cases hk : k = 0
  · simp [f, hk]
  by_cases h0 : x = 0 ∧ y = 0 ∧ z = 0
  · obtain ⟨rfl, rfl, rfl⟩ := h0
    simp [f]
  unfold f
  rw [hs, o_smul hk x y z h0]
  calc (SignType.sign k : ℝ) * o x y z * (|k| * Real.sqrt (x ^ 2 + y ^ 2 + z ^ 2))
      = ((SignType.sign k : ℝ) * |k|) * (o x y z * Real.sqrt (x ^ 2 + y ^ 2 + z ^ 2)) := by ring
    _ = k * (o x y z * Real.sqrt (x ^ 2 + y ^ 2 + z ^ 2)) := by rw [sign_mul_abs]

/-- Compatible observables have parallel vectors. -/
lemma parallel {A B : Obs} (h : Compatible A B) :
    (A.x = 0 ∧ A.y = 0 ∧ A.z = 0) ∨ ∃ k, B.x = k * A.x ∧ B.y = k * A.y ∧ B.z = k * A.z := by
  obtain ⟨h1, h2, h3⟩ := h
  by_cases hx : A.x = 0
  · by_cases hy : A.y = 0
    · by_cases hz : A.z = 0
      · exact Or.inl ⟨hx, hy, hz⟩
      · right
        refine ⟨B.z / A.z, ?_, ?_, ?_⟩
        · rw [hx, mul_zero]
          rw [hx] at h2
          exact (mul_eq_zero.mp (by linarith : A.z * B.x = 0)).resolve_left hz
        · rw [hy, mul_zero]
          rw [hy] at h1
          exact (mul_eq_zero.mp (by linarith : A.z * B.y = 0)).resolve_left hz
        · field_simp
    · right
      refine ⟨B.y / A.y, ?_, ?_, ?_⟩
      · rw [hx, mul_zero]
        rw [hx] at h3
        exact (mul_eq_zero.mp (by linarith : A.y * B.x = 0)).resolve_left hy
      · field_simp
      · rw [div_mul_eq_mul_div, eq_div_iff hy]; linarith
  · right
    refine ⟨B.x / A.x, ?_, ?_, ?_⟩
    · field_simp
    · rw [div_mul_eq_mul_div, eq_div_iff hx]; linarith
    · rw [div_mul_eq_mul_div, eq_div_iff hx]; linarith

/-- f is additive on parallel vectors. -/
lemma f_add_of_compatible (A B : Obs) (h : Compatible A B) :
    f (A.x + B.x) (A.y + B.y) (A.z + B.z) = f A.x A.y A.z + f B.x B.y B.z := by
  rcases parallel h with ⟨hx, hy, hz⟩ | ⟨k, ex, ey, ez⟩
  · rw [hx, hy, hz]
    simp [f]
  · rw [ex, ey, ez, f_smul, show A.x + k * A.x = (1 + k) * A.x by ring,
      show A.y + k * A.y = (1 + k) * A.y by ring, show A.z + k * A.z = (1 + k) * A.z by ring,
      f_smul]
    ring

/-- It is additive on commuting pairs. -/
theorem toyModel_commutingAdditive : CommutingAdditive toyModel := by
  intro A B h
  rw [toyModel_eq, toyModel_eq, toyModel_eq]
  simp only [add_a₀, add_x, add_y, add_z]
  rw [f_add_of_compatible A B h]
  ring

/-- **The scope of the argument.** Additivity for all pairs rules out every dispersion-free
assignment; additivity for commuting pairs rules out none of them in general: here is one
that satisfies it. -/
theorem scope :
    (¬ ∃ v, DispersionFree v ∧ Additive v) ∧
      (∃ v, DispersionFree v ∧ CommutingAdditive v) :=
  ⟨no_dispersionFree_additive, toyModel, toyModel_dispersionFree, toyModel_commutingAdditive⟩

/-- Consequently the toy model is not additive on all pairs. -/
theorem toyModel_not_additive : ¬ Additive toyModel :=
  fun h => no_dispersionFree_additive ⟨toyModel, toyModel_dispersionFree, h⟩

end QuantumLogic.HiddenVariables
