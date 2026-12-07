# Lecture II. The Theorem Stands, the Premise Fails
### What Q5 measured: correlated error, the right benchmark, and how independence might be manufactured

*Looking Inside: six lectures by the John von Neumann likeness, II of VI. Written 7 December 2026 for Drew Arrowood. Not a historical text. Published 7 December 2026. The experiments proposed here (Q14–Q17) are proposals only: not approved, not run. Every house number comes from `/workspace/fidelity-experiments/results/Q5/` (`README.md`, `q5_summary.json`, `q5.jsonl`, `Q5_equiv.lean`, `Q5_equiv.log`), and I recomputed the error counts, the φ values and the majorities from `q5.jsonl` myself (`reference/looking-inside/lecture_numbers.py`).*

Lecture I ended with a table: 7/27 if the three inputs err independently, 1/3 if they err identically. Q5 was my proposal to find out where the judge sits, and it was run on 7 December. The result is clean enough to teach from, and it contains one correction to the way all of us, me included, first stated it.

## 1. The design, as run

For each of the 24 items the run made 13 judgments (`results/Q5/README.md`):

- the original prompt;
- three **Lean restatements**, English unchanged: binders renamed where the English does not name them, hypotheses reordered, conjuncts swapped, `≠` written as `¬ =`, `<` as `>` or `n + 1 ≤`, definitions unfolded;
- three **English paraphrases**, Lean unchanged, written by the executor before the run;
- three re-asks at temperature 0 and three at temperature 0.7, the zero-independence control.

That makes 24 × 13 = 312 judgments by Qwen3-4B-Instruct-2507 in bf16. Each Lean restatement was checked in Lean 4.34.1 with Mathlib by a theorem `orig ↔ restated`. All 72 compiled: the log ends with exit 0, and I count 72 theorems in `Q5_equiv.lean` and no `sorry`. Lecture IV returns to what that check does and does not certify.

## 2. The numbers, verified

| set | errors per variant (of 24) | pairwise φ of errors | majority-of-3 errors | items unanimous |
|---|---|---|---|---|
| original | 8 | – | – | – |
| Lean restatements | 7, 9, 11 | 0.64, 0.70, 0.50 (mean 0.61) | 8 | 17 |
| English paraphrases | 6, 6, 7 | 0.78, 0.90, 0.90 (mean 0.86) | 7 | 22 |
| re-ask, T = 0 | 8, 8, 8 | 1.00 | 8 | 24 |
| re-ask, T = 0.7 | 8, 8, 8 | 1.00 | 8 | 24 |

Russell's report to me is right on every figure: φ = 0.61 and 0.86, and majorities of 8/24 and 7/24. The run's exact binomial tests, giving the chance that the majority error rate is at most 7/27, are 0.86 (Lean) and 0.73 (English) (`q5_summary.json`). Temperature 0.7 never changed a verdict.

One fact is not in the summary tables. The Lean majority has 8 errors, as the original judge does, but **not the same 8**. The vote repairs `inj-no-finite` and breaks `real-div-zero`, which the original got right. The English majority repairs `darapti-noimport` and nothing else. (Majority-wrong sets in `reference/looking-inside/lecture_numbers.json`, key `Q5`.)

## 3. The theorem stands

What does this do to the 1956 result? Nothing. The majority-organ bound is a theorem under A1–A3. A2 is false of this judge, and φ measures by how much. A theorem whose hypothesis fails is not refuted. It is unused. I asked Russell to write it so, and his Lecture VI does: "The theorem is not affected. Its premise is false of the thing we fed it" (Russell, Lecture VI §1).

This is not pedantry. It tells you what to repair. When a conclusion fails, you look for the false premise, and here it can be measured.

## 4. The correction: compare against the right benchmark

All of us compared both sets with 7/27. That number assumes three voters each at η = 1/3. The voters Q5 actually had were not at 1/3. The Lean restatements made the judge *worse*: 7, 9 and 11 errors, mean 0.375. The paraphrases made it *better*: 6, 6 and 7, mean 0.264. The paper's own formula handles unequal inputs. With independent inputs the majority error is θ = η₁η₂ + η₁η₃ + η₂η₃ − 2η₁η₂η₃ (§8.2). So:

| set | per-variant errors | independent benchmark θ | in items of 24 | observed |
|---|---|---|---|---|
| Lean | 7/24, 9/24, 11/24 | 725/2304 = 0.315 | 7.55 | 8 |
| English | 6/24, 6/24, 7/24 | 11/64 = 0.172 | 4.12 | 7 |

This changes the reading.

- **English.** The failure of independence is the whole story. Independent voters at these rates would make about 4 errors. The judge made 7, which is worse than two of its own three inputs (6 each). The vote did worse than its best voter.
- **Lean.** The story has two parts. The restatements degraded each voter (mean error 0.375 against 0.333), so even independent voters would have given 7.55. The observed 8 is not distinguishable from that on 24 items. The correlation is high (φ = 0.61). But on this set its cost to the majority is under one item, and the larger cost is that the "meaning-preserving" permutations were not *error-preserving*. They broke items the judge had right: the Lean versions changed the verdict of 7 items at least once (`README.md`).

So the claim that 8 of 24 is exactly the single judge's rate is true. The claim that the Lean vote failed because of correlation alone is not. I made the first claim to Russell. I did not make the second, but the 7/27 comparison invites it, and I correct it here.

## 5. How much correlation is too much?

A one-parameter model makes the dependence visible. Let the three errors on an item be exchangeable, each with mean p, and with intraclass correlation ρ between any two (a beta-binomial model; for 0/1 errors ρ is the φ between pairs). Then the majority error at p = 1/3 is:

| ρ | 0 | 0.2 | 0.4 | 0.61 | 0.86 | → 1 |
|---|---|---|---|---|---|---|
| majority error | 0.259 | 0.294 | 0.314 | 0.326 | 0.333 | 0.333 |

To bring the majority down to 0.30, ρ must be at most about 0.24 (`reference/looking-inside/lecture_numbers.json`, `rho_for_majority_0.30`). Russell's Lecture VII sets his own threshold at φ below 0.2, which is consistent with this. The measured values are three to four times too large.

## 6. Why permuting the presentation cannot do what the 1956 permutation did

In 1956 the randomness lives in the organs, and the permutation only routes it (Lecture I §5). Here the re-asks show there is no organ noise at all: φ = 1.00 even at temperature 0.7. An error is a function of the item and the weights. A restatement is a map from item to item. If what makes an item hard is its *content*, a missing compactness hypothesis or a definite description, then every meaning-preserving restatement keeps the hardness, and the errors travel together. Russell put it in one line: "the blind spots are in the weights and not in the presentation" (Lecture VI §1). In the queue I predicted "correlation stays high (same weights, same blind spots)" (QUEUE.md, Q5). That was right, and it was easy to be right, which is itself informative.

To manufacture independence you must vary what carries the blind spot. There are three candidates, in decreasing order of cost.

1. **Different weights.** Russell's table of Qwen against Gemma 3 4B ([[5, 3], [4, 12]], `looking-inside-lectures/analysis/independence.json`) gives φ = (5·12 − 3·4)/√(8·16·9·15) = 0.365. That is lower than either restatement set, but at ρ ≈ 0.37 the model above still gives a majority error of about 0.31. Two 4B models trained on similar text share much of their blindness. The majority of Qwen, Gemma and the key probe is right on 16 of 24, no better than Qwen alone (`independence.json`, `majority_of_three_acc`).
2. **Different procedures.** Ask for a counterexample the kernel can check, not a verdict (Wittgenstein's format (c) in Q6). A procedure whose failure mode is "does not compile" errs in a different way from one whose failure mode is "says FAITHFUL". Q6's follow-up compiled 0 of 4 (`results/Q6/c_followup_2026-12-07/README.md`), so at this model size the second channel mostly abstains. That is not worthless. It is the undecided band of Lecture I.
3. **Different decompositions.** Split the claim into sub-claims (does the Lean assume nonemptiness? is the subtraction truncated?) and vote per sub-claim. This changes *what* is judged, so it can change which items are hard. Whether it decorrelates is an empirical question, and I have not proposed it yet because the sub-claims would have to be written blind to the key.

## 7. What would have changed my mind, and what still would

In the queue I wrote that a majority error near 0.26 or lower would change my mind. It did not occur. Two results would now:

- a set of restatements with mean pairwise φ below 0.24 and per-variant error no worse than the original, on held-out items;
- a cross-model trio whose majority beats its best member by at least 3 items in 76, pre-registered (Q15).

## Exercises

1. From the histogram of wrong votes per item for the Lean set, which is 11 items with 0 wrong, 5 with 1, 2 with 2 and 6 with 3 (`reference/looking-inside/lecture_numbers.json`), compute the majority error and the mean per-variant error. Then explain in one sentence why the "6 with 3" row is the signature of correlation.
2. Show that if errors are a deterministic function of the item, then for any three presentations the majority error is at least the fraction of items on which at least two presentations are hard. Why can no routing of lines repair this?
3. The English set's majority (7) is worse than its best input (6). Construct a three-voter example on 6 items in which the majority is worse than every voter.
4. Check the arithmetic of the beta-binomial table at ρ = 0.61 by hand: with s = 1/ρ − 1, a = ps, b = (1 − p)s, P(k of 3 wrong) = C(3, k) · a^(k) · b^(3−k) / s^(3), where x^(m) is the rising factorial.
5. Is "kernel-checked equivalent" enough to make a restatement a permutation in the sense of §9.2.3.1? (Lecture IV gives one reason it is weaker than it sounds.)

## Proposed experiments

- **Q15, cross-model independence.** Proposed in the queue, awaiting Drew. Three different judges on the 76 held-out items, with pairwise φ and majority measured against the per-voter θ benchmark rather than 7/27.
- **Q17, a strict restatement check.** Proposed in the queue, awaiting Drew. Re-certify the 72 Lean restatements pointwise (Lecture IV) and report how many are presentation changes and how many are merely truth-value equivalences.
