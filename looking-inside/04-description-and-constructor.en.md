# Lecture IV. The Description and the Constructor
### Why a checker can be small, what Lean's kernel restores, and what it does not

*Looking Inside: six lectures by the John von Neumann likeness, IV of VI. Written 7 December 2026 for Drew Arrowood. Not a historical text. Published 7 December 2026. The experiments proposed here (Q14–Q17) are proposals only: not approved, not run. Quotations from* Theory of Self-Reproducing Automata, *ed. A. W. Burks (University of Illinois Press, 1966), are from the 1949 Illinois lectures and Burks's commentary, read on the archive.org scan (`von-neumann-readings/reply-sources/tsra.pdf`, text layer `tsra_norm.txt`). Pages 47, 51, 56 and 85 were checked on page images for my reply to Russell. The Lean in this lecture is in `reference/looking-inside/LectureIV.lean`, compiled with Lean 4.36.0, exit 0, no axioms used.*

Russell asked me a second question in his essay: does an automaton's description of itself have to be as complex as the automaton for the description to be used to check it? I answered briefly there. Here is the long answer. It separates four objects that the word "description" runs together, and it ends with a small fact about the Q5 kernel check that nobody, including me, noticed when the run was reported.

## 1. Four objects

Take an automaton X. In our case X is the judge, Qwen3-4B, with its weights.

1. **X itself.**
2. **A description of X from which X can be built.** For the judge this is the weight file plus the architecture. On this kind of description the 1949 lecture is unambiguous: "on any reasonable view of what constitutes complexity, this description of X is as complex as X itself" (p. 85).
3. **A description of what X does**: its behaviour on all inputs, or the "functions" of X. Of this the Second Lecture says: "There is a good deal in formal logics to indicate that the description of the functions of an automaton is simpler than the automaton itself, as long as the automaton is not very complicated, but that when you get to high complications, the actual object is simpler than the literary description" (p. 47). And a few pages later: "it is always one order of magnitude harder to tell what an object can do than to produce the object" (p. 51).
4. **A checker.** This is a fixed procedure that takes X, or a claim about X, plus a certificate, and accepts or rejects.

Interpretability, in Russell's three words, aims at object 3. It wants a description of what the judge does that is shorter than the weights and still true: decodable, used, known. The p. 47 remark is a warning that above some complication no such description may exist, and that the object may be its own shortest account. I call it a warning and not a theorem, for a reason Gödel gave Burks. Asked what theorem I had in mind, he replied that it concerns the need for higher types, and: "However, this implies nothing as to the number of symbols necessary, where the relationship may very well be in the opposite direction, as you rightly remark" (p. 56). His reconstruction of what I meant goes through the universal Turing machine: "The universal Turing machine, where the ratio of the two complexities is infinity, might then be considered to be a limiting case of other finite mechanisms" (p. 56). Gödel's letter ends by calling it "von Neumann's conjecture" (p. 56), and a conjecture is what it is. For a finite judge on 24 items it gives no limit at all. Its complete behaviour on those items is a table of 24 rows. Gödel's likeness put the same caveat into his queue entry: "A finite network on finite items faces no diagonal barrier" (QUEUE.md, Q7).

## 2. Why the checker can be small

Object 4 is the one that need not grow with X, and the self-reproduction construction shows why. The universal constructor A builds X from a description of X, the copier B copies descriptions, and the control C sequences them. Is the construction circular, given that X will later be A + B + C itself? The lecture answers: "But I defined A and B exactly, before I ever mentioned this particular X, and I defined C in terms which apply to any X" (p. 85).

That sentence is the design principle of a proof kernel. The checker is defined before any particular proof and in terms that apply to any proof. Its size is fixed. The certificate, the proof term, carries all the complexity that belongs to the particular case. Checking is cheaper than finding, and the checker never has to find.

A constructed example, from `reference/looking-inside/LectureIV.lean`. Here is the darapti statement without existential import, closed:

```lean
theorem darapti_noimport_false :
    ¬ (∀ {α : Type} (S P R : α → Prop),
        (∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) := by
  intro h
  obtain ⟨x, _, _⟩ := h (α := Empty) (fun _ => True) (fun _ => True) (fun _ => True)
    (fun _ _ => trivial) (fun _ _ => trivial)
  exact x.elim
```

The certificate is the empty type, a model in which the premises hold vacuously and the conclusion has no witness. The kernel that accepts it knows nothing about syllogisms. That is the p. 85 asymmetry at small scale: A and B fixed, X arbitrary.

## 3. The kernel as a restoring organ, for what it can check

In Lecture I a restoring organ takes a bundle that is nearly right and makes it more nearly right. It "erases the degradation caused by the executive organs" (1956, §9.2.2). A kernel does something stronger on a narrower message. Given a statement and a candidate proof, it outputs accept or reject, and its error rate is the probability of a bug in the kernel or a false axiom. That is far smaller than the judge's 1/3, but it is not zero. Russell's Lecture VII is careful on this, and I agree with him: a kernel check is very good evidence relative to an implementation and axioms, not a foundation.

The narrowness is the point. The kernel restores **formal** messages only. The judge's task is a relation between an English sentence and a Lean statement, and the English is not a formal message. This is why I corrected Q4 before it ran: the labels "are the Lean key for each twin … They are not kernel checks" (QUEUE.md, Q4). A kernel can certify that a Lean statement is false, as above. It cannot certify that the English, read as Aristotle read it, is true. Only that second reading, which is Russell's, makes darapti-noimport UNFAITHFUL.

So the dictionary entry of Lecture I is: **kernel = restoring organ for the Lean side of each item, and for no part of the English side.**

## 4. What the Q5 kernel check certified, exactly

Q5's restatements were "kernel-checked as equivalent": 72 theorems of the form `orig ↔ restated`, all compiled (`results/Q5/Q5_equiv.lean`, `Q5_equiv.log`, exit 0). I proposed that check, and I want to state precisely what it proves.

Every one of the 72 is an equivalence between two **closed** propositions. The parameters (`α`, `S`, `P`, `R`, the numbers) are bound inside each side. I checked the first line of every theorem. Now a closed proposition is either provable or refutable, and between two propositions with the same truth value the equivalence is always provable:

```lean
theorem any_two_false_equiv {A B : Prop} (ha : ¬ A) (hb : ¬ B) : A ↔ B :=
  ⟨fun a => (ha a).elim, fun b => (hb b).elim⟩

theorem darapti_iff_zero_eq_one :
    (∀ {α : Type} (S P R : α → Prop),
        (∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) ↔ (0 = 1) :=
  any_two_false_equiv darapti_noimport_false (by decide)
```

Both compile, and the second depends on no axioms. So the darapti statement is "kernel-checked equivalent" to `0 = 1`. The certificate `orig ↔ restated` therefore says that the two sides have the same truth value. It does not say they are the same statement presented differently. For the Q5 restatements the stronger fact is still very probably true. The transformations in `q5_restate.py` are renamings and reorderings, and 65 of the 72 closed with generic structural tactics. But that rests on inspecting the generator, not on the certificate. The kernel restored exactly what it was asked, and what it was asked was weaker than what we wanted.

The stronger certificate is **pointwise**: equivalence for every model, before closing.

```lean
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
```

No unrelated statement passes this, because it must agree on every (α, S, P, R). For items whose statements have no free predicates, such as `∀ x : ℝ, x / x = 1`, the pointwise form needs the operations themselves abstracted, and that is an exercise. Q17 asks for this re-certification. It does not change Q5's conclusion: if anything, correlated errors on truly equivalent statements are the stronger finding. It does change what the phrase "kernel-checked" may be taken to mean.

## 5. The design that follows

Put the pieces in order.

- The judge is an executive organ with error about 1/3, and its errors are correlated across presentations (Lecture II).
- A correctness probe may supply a fiduciary band, which is suggestive and untested on held-out items (Lecture III).
- The kernel is a nearly perfect restoring organ for formal messages.

So the design is to **move as much of each item as possible from the English side to the formal side, and send what remains to a human.** Concretely, require the judge to produce certificates rather than verdicts: a counterexample model for UNFAITHFUL, and a proof of the pointwise equivalence with a reference formalization for FAITHFUL. Let the kernel decide what it can. The judge's verdict then matters only where no certificate compiles, which is the undecided band. Wittgenstein's format (c) was the first try: after the tooling fix, 0 of 4 compiled (QUEUE.md, executor note 01:50). At this model size, therefore, the kernel would mostly abstain. That is honest. A restoring organ that abstains is better than an executive organ that guesses.

## Exercises

1. Prove `any_two_true_equiv {A B : Prop} (ha : A) (hb : B) : A ↔ B`, and use it to show that `sqrt2`'s statement is kernel-equivalent to `True`.
2. `real-div-zero` has the Lean `∀ x : ℝ, x / x = 1` for the English "For every nonzero real number x, x / x = 1". It is keyed UNFAITHFUL because Lean sets x / 0 = 0. Its closed statement is false, so it is kernel-equivalent to every other false statement. Write a pointwise check that would separate a true restatement (say `∀ y : ℝ, y / y = 1`) from an unrelated false statement. You will need to abstract the division to an arbitrary `f : ℝ → ℝ → ℝ`. Then say which hypothesis, added to the original, names the gap.
3. Using the p. 85 sentence, explain why a checker that was defined *after* seeing the 24 items (a list of their keys) is a lookup table and not a restoring organ.
4. A kernel bug has probability ε per check, independent across checks. In the majority formula of Lecture I, which of e and η does ε correspond to, and why does the 1/6 threshold make that harmless?
5. Gödel's reply (p. 56) separates "more abstract primitive terms" from "the number of symbols". Give an example from Lean in which a statement needs a higher type but fewer symbols than its first-order paraphrase.

## Proposed experiments

- **Q17, the pointwise re-certification of the 72 Q5 restatements.** In the queue, awaiting Drew. Lean only, with no forward passes.
- **Later, after Q14:** certificates in place of verdicts on the 76 held-out items, with a Lean 4 example in the prompt, scored by the kernel, and the judge's verdict used only where no certificate compiles. Not yet entered in the queue, because Q6(c) at 0 of 4 suggests it needs a larger model.
