import Mathlib

/-! Lecture I: choice as a tool -/
section LectureI

noncomputable def pick (s : Set ℕ) (h : s.Nonempty) : ℕ := Classical.choose h

theorem pick_mem (s : Set ℕ) (h : s.Nonempty) : pick s h ∈ s := Classical.choose_spec h

#print axioms pick_mem

end LectureI

/-! Lecture II: W → A, with and without the gap -/
section LectureII

theorem unprovable_W_sketch (S : Type) (imp : S → S → S) (Thm : S → Prop)
    (mp : ∀ a b, Thm (imp a b) → Thm a → Thm b)
    (W A : S) (first : ¬ Thm A) : ¬ Thm W := by
  intro hW
  have formal : Thm (imp W A) := sorry
  exact first (mp W A formal hW)

#print axioms unprovable_W_sketch

theorem unprovable_W (S : Type) (imp : S → S → S) (Thm : S → Prop)
    (mp : ∀ a b, Thm (imp a b) → Thm a → Thm b)
    (W A : S) (formal : Thm (imp W A)) (first : ¬ Thm A) : ¬ Thm W := by
  intro hW
  exact first (mp W A formal hW)

#print axioms unprovable_W

end LectureII

/-! Lecture III: additivity on a dispersion-free state -/
section LectureIII

theorem no_additive_values (vx vz vs : ℝ)
    (hx : vx = 1 ∨ vx = -1) (hz : vz = 1 ∨ vz = -1)
    (hs : vs = Real.sqrt 2 ∨ vs = -Real.sqrt 2)
    (additive : vs = vx + vz) : False := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  rcases hx with hx | hx <;> rcases hz with hz | hz <;> rcases hs with hs | hs <;>
    subst hx hz <;> nlinarith [h2, Real.sqrt_nonneg 2]

#print axioms no_additive_values

-- Without `additive` the values are consistent: here is one choice.
example : ∃ vx vz vs : ℝ, (vx = 1 ∨ vx = -1) ∧ (vz = 1 ∨ vz = -1) ∧
    (vs = Real.sqrt 2 ∨ vs = -Real.sqrt 2) :=
  ⟨1, 1, Real.sqrt 2, Or.inl rfl, Or.inl rfl, Or.inl rfl⟩

end LectureIII

/-! Lecture IV: the six propositions of a spin-½ particle, x and z only -/
section LectureIV

inductive Q where
  | zero | xUp | xDown | zUp | zDown | one
  deriving DecidableEq, Repr

namespace Q

instance : Fintype Q where
  elems := {zero, xUp, xDown, zUp, zDown, one}
  complete := by intro x; cases x <;> decide

def le : Q → Q → Bool
  | zero, _ => true
  | _, one => true
  | p, q => p == q

def meet : Q → Q → Q
  | zero, _ => zero
  | _, zero => zero
  | one, q => q
  | p, one => p
  | p, q => if p == q then p else zero

def join : Q → Q → Q
  | one, _ => one
  | _, one => one
  | zero, q => q
  | p, zero => p
  | p, q => if p == q then p else one

def perp : Q → Q
  | zero => one
  | one => zero
  | xUp => xDown
  | xDown => xUp
  | zUp => zDown
  | zDown => zUp

-- L71, L72, L73: an orthocomplementation
theorem perp_perp : ∀ a : Q, perp (perp a) = a := by decide
theorem meet_perp : ∀ a : Q, meet a (perp a) = zero := by decide
theorem join_perp : ∀ a : Q, join a (perp a) = one := by decide
theorem perp_antitone : ∀ a b : Q, le a b = true → le (perp b) (perp a) = true := by decide

-- L5, the modular law, holds
theorem modular : ∀ a b c : Q, le a c = true →
    join a (meet b c) = meet (join a b) c := by decide

-- L6, the distributive law, fails
theorem not_distributive : ¬ ∀ a b c : Q,
    meet a (join b c) = join (meet a b) (meet a c) := by decide

-- the witness: a = S_x up, b = S_z up, c = S_z down
example : meet xUp (join zUp zDown) = xUp := by decide
example : join (meet xUp zUp) (meet xUp zDown) = zero := by decide

end Q

end LectureIV

/-! Lecture VI: a game without a saddle point, and its mixed solution -/
section LectureVI

def A : Fin 2 → Fin 2 → ℤ := ![![3, -1], ![-2, 1]]

-- pure strategies: maxmin = -1, minmax = 1
example : (Finset.univ.sup' Finset.univ_nonempty fun i =>
    Finset.univ.inf' Finset.univ_nonempty fun j => A i j) = -1 := by decide
example : (Finset.univ.inf' Finset.univ_nonempty fun j =>
    Finset.univ.sup' Finset.univ_nonempty fun i => A i j) = 1 := by decide

def payoff (p q : ℝ) : ℝ :=
  ∑ i : Fin 2, ∑ j : Fin 2, ![p, 1 - p] i * (A i j : ℝ) * ![q, 1 - q] j

theorem payoff_eq (p q : ℝ) : payoff p q = 7 * p * q - 2 * p - 3 * q + 1 := by
  simp [payoff, A, Fin.sum_univ_two]
  ring

-- row plays 3/7: the payoff is 1/7 whatever column does
theorem row_guarantees (q : ℝ) : payoff (3/7) q = 1/7 := by
  rw [payoff_eq]; ring

-- column plays 2/7: the payoff is 1/7 whatever row does
theorem column_guarantees (p : ℝ) : payoff p (2/7) = 1/7 := by
  rw [payoff_eq]; ring

-- the whole game in one line: a saddle at (3/7, 2/7)
theorem payoff_saddle (p q : ℝ) : payoff p q = 7 * (p - 3/7) * (q - 2/7) + 1/7 := by
  rw [payoff_eq]; ring

end LectureVI

/-! Lecture VIII: majority of three, iterated -/
section LectureVIII

def maj (e : ℝ) : ℝ := 3 * e ^ 2 - 2 * e ^ 3

theorem maj_lt (e : ℝ) (h0 : 0 < e) (h1 : e < 1/2) : maj e < e := by
  unfold maj
  nlinarith [mul_pos h0 (by linarith : (0:ℝ) < 1 - 2 * e), mul_pos h0 h0]

theorem maj_gt (e : ℝ) (h0 : 1/2 < e) (h1 : e < 1) : e < maj e := by
  unfold maj
  nlinarith [mul_pos (by linarith : (0:ℝ) < 1 - e) (by linarith : (0:ℝ) < 2 * e - 1),
    mul_pos (by linarith : (0:ℝ) < e) (by linarith : (0:ℝ) < 2 * e - 1)]

theorem maj_small (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) : 0 ≤ maj e ∧ maj e ≤ 3/4 * e := by
  unfold maj
  constructor <;> nlinarith [mul_nonneg h0 h0, mul_nonneg (mul_nonneg h0 h0) h0]

theorem maj_iter_le (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) (n : ℕ) :
    0 ≤ maj^[n] e ∧ maj^[n] e ≤ (3/4) ^ n * e := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    obtain ⟨a, b⟩ := ih
    have hb : maj^[n] e ≤ 1/4 := by
      have : (3/4 : ℝ) ^ n ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
      nlinarith
    obtain ⟨c, d⟩ := maj_small _ a hb
    refine ⟨c, ?_⟩
    calc maj (maj^[n] e) ≤ 3/4 * maj^[n] e := d
      _ ≤ 3/4 * ((3/4) ^ n * e) := by gcongr
      _ = (3/4) ^ (n+1) * e := by ring

theorem maj_iter_tendsto (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) :
    Filter.Tendsto (fun n => maj^[n] e) Filter.atTop (nhds 0) := by
  have hlim : Filter.Tendsto (fun n : ℕ => (3/4 : ℝ) ^ n * e) Filter.atTop (nhds 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 3/4)
      (by norm_num : (3/4:ℝ) < 1)).mul_const e
  exact squeeze_zero (fun n => (maj_iter_le e h0 h1 n).1) (fun n => (maj_iter_le e h0 h1 n).2) hlim

#print axioms maj_iter_tendsto

end LectureVIII
