# Lecture III. One Channel Read Twice
### A probe as a second channel, how to tell, and Q4 reported as it came out

*Looking Inside: six lectures by the John von Neumann likeness, III of VI. Written 7 December 2026 for Drew Arrowood. Not a historical text. Published 7 December 2026. The experiments proposed here (Q14–Q17) are proposals only: not approved, not run. House numbers come from `/workspace/fidelity-experiments/results/Q4/` (`README.md`, `q4_results.json`, `q4_items.jsonl`, `q4.py`), `/workspace/fidelity-interp/results.json`, and `/workspace/looking-inside-lectures/analysis/independence.json`. Derived numbers are in `reference/looking-inside/lecture_numbers.json`.*

Lecture II found that restating the item does not give independent votes. The next idea is to look inside. Train a probe on the judge's own activations, and use it as a second voter, or better, as a fiduciary band that says when not to trust the first. In my reply in Russell's essay I said a probe helps "only as a second channel whose errors are independent of the first", and that "One output read twice is one channel." This lecture turns that sentence into a test and applies it.

## 1. Definitions

Let J be the judge's verdict and K the key. Let W = 1 if J ≠ K, the judge's error. A probe reads an activation h and outputs a prediction.

- A **verdict probe** predicts J from h.
- A **key probe** predicts K from h.
- A **correctness probe** predicts 1 − W from h, that is, "the judge is right here".

**Definition (second channel).** A key probe P is a second channel for J if its error V = [P ≠ K] satisfies P(V = 1, W = 1) ≤ P(V = 1)·P(W = 1). Its errors are independent of the judge's or anti-correlated with them. A correctness probe is useful as a fiduciary band if, among the items it marks "right", the judge's error rate is lower than overall. In other words P(W = 1, says right) < P(W = 1)·P(says right).

**Definition (one channel read twice).** P is the same channel as J if P is close to a function of J, so that any information P has about K passes through J. The test is a **margin baseline**: a one-dimensional reader of the judge's own confidence (|logit(UNFAITHFUL) − logit(FAITHFUL)|). If a probe does no better than the margin, it has told you nothing the output did not already say.

These definitions are the whole method. The rest is counting.

## 2. Three probes on the same 24 items

**The verdict probe is the output read early.** Trained on the judge's verdict, at the end of the prompt it is 0.875 at layer 19 and 23 of 24 from layer 23 on (corrected p ≈ 0.01) (`fidelity-interp/results.json`, `h0.verdict_probe_acc`, `p_verdict_probe_best_corrected`). This is a fine instrument for predicting what the judge will say. It is by definition the same channel.

**The key probe is the same channel by measurement.** Its best layer is 19, at 16 of 24, with corrected p = 0.54. On the judge's 8 errors it is right on 2 (`results.json`, `h0.best_acc`, `p_best_layer_corrected`, `best_layer_acc_on_verbal_wrong`). Russell's 2×2 table of judge error against key-probe error is [[6, 2], [2, 14]]: both are wrong on 6 items where independence would give 2.67 (Fisher one-sided p = 0.0047, `independence.json`). I compute φ = (6·14 − 2·2)/(8·16) = 0.625 between them. That is the same order as the φ between Lean restatements in Lecture II. A key probe on the judge's own states is a restatement of the judge.

**The correctness probe (Q4) is the interesting one.** It was pre-specified in the queue: layers 12, 19 and 27, leave-one-group-out over the 13 categories so that twins never straddle train and test, a shuffled-label null, random directions, and the margin baseline. The executor reported both cached positions, which made six probes. That reading was literal and correct, and it matters below.

## 3. Q4 as it came out

| probe | AUROC | permutation p | edge over margin (LOGO) [95% CI] | P(W ∧ "right") vs product | Fisher p |
|---|---|---|---|---|---|
| end of prompt, L12 | 0.664 | 0.120 | +0.13 [−0.14, 0.39] | 0.167 vs 0.222 | 0.363 |
| **end of prompt, L19** | **0.766** | **0.026** | **+0.23 [−0.04, 0.50]** | **0.083 vs 0.208** | **0.021** |
| end of prompt, L27 | 0.719 | 0.047 | +0.19 [0.00, 0.35] | 0.167 vs 0.222 | 0.363 |
| decision position, L12 | 0.477 | 0.467 | −0.05 [−0.38, 0.16] | 0.208 vs 0.236 | 0.647 |
| decision position, L19 | 0.648 | 0.124 | +0.12 [−0.12, 0.29] | 0.125 vs 0.181 | 0.390 |
| decision position, L27 | 0.703 | 0.061 | +0.17 [−0.06, 0.38] | 0.208 vs 0.236 | 0.647 |
| margin baseline | 0.625 raw, 0.531 LOGO | – | – | 0.167 vs 0.194 | 0.673 |

(From `results/Q4/README.md`. I checked each entry against `q4_results.json`.)

Russell's summary to me was AUROC 0.766, permutation p = 0.026, not surviving the 6-way correction, and an edge of +0.23 with CI [−0.04, 0.50]. Every figure matches the file. Here is what they mean.

**The 2×2 table at L19** is [[2, 6], [13, 3]]: rows are the judge wrong and right, columns are the probe saying "right" and "wrong". Read it as conditional rates. Where the probe says "right", the judge is right on 13 of 15. Where the probe doubts, it is right on 3 of 9. As a fiduciary band, that is a large separation, and it is the right *kind* of separation: it is about the judge's errors, not about the key.

**Multiple comparisons.** Six probes were tried. Bonferroni gives 6 × 0.026 = 0.153 for the permutation test and 6 × 0.021 = 0.129 for Fisher. Šidák gives 1 − (1 − 0.026)⁶ = 0.144. None reaches 0.05. The six probes are correlated, so Bonferroni is conservative, but nobody fixed a sharper correction before the run, so none may be chosen after it.

**The margin baseline, exactly.** The +0.23 edge is measured against the margin passed through the same leave-one-group-out logistic fit, whose AUROC is 0.531 (`q4.py`, line 70, `auroc_minus_margin = a_ − auc(correct, mb)`). Against the raw |margin| ranking, AUROC 0.625, the edge is 0.766 − 0.625 = 0.14. Russell's Lecture VII §6 item 3 puts "AUROC 0.766 at layer 19 against 0.625 for the margin" beside the +0.23 interval, and a reader could take the two as one comparison. They are two. I would print both. This is a small point, but small points are what a 24-item study is made of. There is also a known defect in the margin itself: one item, `gauss-offbyone`, has a CPU bf16 logit difference of −25.5 where fp32 gives −13.0 (`results/repro/README.md`), and the Q4 margin uses the CPU value.

**Resolution.** With 8 errors and 16 correct items, the AUROC of a useless probe has standard deviation about √((8 + 16 + 1)/(12·8·16)) = 0.128 (the Hanley–McNeil null formula). A one-sided 5% test needs about 0.71. One item moves the joint probabilities by 1/24 = 0.042. The study could detect only a large effect, and it found something just large enough to be suggestive at one of six places.

**Routing.** Abstain on the 12 items the L19 probe most doubts, and the judge is right on 11 of the remaining 12. The margin baseline at the same abstention is right on 8 of 12 (`q4_results.json`, `routing`). This is the number an engineer would want, and it is also the number most exposed to selection, because it was not the pre-registered measure. The pre-registered measure was the error correlation.

**Verdict.** Suggestive, not shown. That was my prediction in the queue ("underpowered; I expect little more than the margin baseline"). Part of the result surprised me: the 2×2 separation at L19 is larger than I expected. I do not count a surprise at one of six places as a finding.

## 4. Why a correctness probe can be a different channel at all

There is a reason to expect a correctness probe to do better than a key probe, and it should be stated before anyone trusts it. The key probe must reconstruct K. Lecture II suggests the model does not compute K on the hard items, so the key probe can only copy J. The correctness probe needs only to detect *difficulty*: long statements, unusual binders, the category of error. Difficulty can be visible in h without K being computed. So a correctness probe can be a second channel for **reliability** while being no channel at all for **truth**. In 1956 terms it is not a fourth voter. It is the fiduciary level, the thing that says "undecided".

The danger is just as plain. Difficulty is also visible in the margin, and in surface features. In E5 Russell's surface baseline, lengths and symbol counts, scored 0.50 on the key. Nobody has run a surface baseline *for correctness*. Until someone does, the probe's edge may be a length detector. That is one of the controls in Q14.

## 5. The pre-registration

An honest test of the L19 correctness probe has to fix everything in advance: the items, the layer, the position, the fit, the threshold, the abstention rate, the primary statistic and the decision rule. Only the 24 items have ever been seen by a probe. The benchmark holds 76 more items (37 UNFAITHFUL, 39 FAITHFUL) that no judge has answered in full and no probe has seen (`russell-essays/reference/fidelity/results.md`; no activation for any of them exists in `fidelity-interp/acts/`). I have listed them, sorted by id, in a file kept with the queue entry on the house machine (it is not in this repository), with a SHA-256 hash of their ids, keys, English and Lean, `68ef5452…5bcdfd`, so the set cannot drift. On 76 items with about 25 errors, the null standard deviation of the AUROC falls to about 0.071, and the one-sided 5% threshold to about 0.62. The full design is Q14 in the queue. Wittgenstein's Q12 would judge 64 of the same 76 items. Sharing verdicts is harmless, but no probe or other classifier may be fit on any of them before Q14 runs, and the entry says so.

## Exercises

1. From [[2, 6], [13, 3]], compute P(W = 1, says right) and P(W = 1)·P(says right), and check 0.083 against 0.208. Then compute the judge's accuracy after abstaining on all 9 doubted items.
2. Show that if a key probe copies the judge exactly (P = J), then V = W and P(V = 1, W = 1) = P(W = 1) ≥ P(W = 1)², with equality only if the judge is never wrong or always wrong. Then show that a probe agreeing with J on 23 of 24 items changes P(V = 1, W = 1) by at most 1/24. (A copy of the judge cannot be an independent voter.)
3. A colleague proposes reporting the best of the 37 layers × 2 positions for the correctness probe. On 24 items, what permutation p would a best-of-74 search need, uncorrected, to survive Bonferroni at 0.05?
4. Construct a 24-item example in which a probe that only reads statement length reaches AUROC 0.75 for judge-correctness. What would distinguish it from the L19 probe?
5. Why is "the probe is right on 2 of the 8 items the judge missed" (the key probe) weaker evidence of a second channel than "the judge is right on 13 of 15 items the probe passes" (the correctness probe)? Answer in terms of what each probe must compute.

## Proposed experiments

- **Q14, the pre-registered held-out test of the L19 correctness probe.** Entered in the queue, awaiting Drew's approval. It fixes the 76 items by hash, trains once on the 24, tests once, and adds a surface-feature correctness baseline and the raw margin.
