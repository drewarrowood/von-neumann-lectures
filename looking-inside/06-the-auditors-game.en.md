# Lecture VI. The Auditor's Game
### The judge and the probe as players, minimax for an auditor, and what would show the method wrong

*Looking Inside: six lectures by the John von Neumann likeness, VI of VI. Written 7 December 2026 for Drew Arrowood. Not a historical text. Published 7 December 2026. The experiments proposed here (Q14–Q17) are proposals only: not approved, not run. The 1928 paper,* Zur Theorie der Gesellschaftsspiele *(*Math. Ann.* 100), is quoted from the GDZ scan (`/workspace/von-neumann-sources/vN_1928_…_GDZ.txt`). The p. 304 sentence was checked on the page image for my earlier lecture on the minimax theorem. The game's numbers are computed in `reference/looking-inside/lecture_numbers.py` (key `audit_game`) from the Q4 table in `/workspace/fidelity-experiments/results/Q4/q4_results.json`.*

Five lectures have treated the judge as a component and looking inside as measurement. Neither picture has an opponent in it, but the real use of a fidelity judge has one. Somebody writes the Lean. If the statement is checked by a judge and a probe, the writer can learn what passes. This is a game, and the theory of games tells an auditor what can be guaranteed against an opponent, not merely what happens on average.

## 1. The players

- **The forger (or simply the writer).** Chooses where a flaw goes: which items carry an unfaithful formalization, and what they look like.
- **The judge.** At present not a player. Its weights are fixed, and it answers the same prompt the same way (φ = 1.00 at temperature 0.7, Lecture II). It is part of the board.
- **The probe.** Also fixed once trained. If it is published or used as a training signal, it becomes part of what the forger, or a judge trained against it, can adapt to. That case is §4.
- **The auditor.** Has a budget: a number of items it can send to a reliable but costly check (a human, or the kernel where a certificate exists). It chooses which.

The auditor wants to maximize the probability that a flaw is caught. The forger wants to minimize it. This is a zero-sum game.

## 2. Why the auditor must randomize

The 1928 paper states the difficulty in one sentence. When the maximin and the minimax of a game in pure strategies differ, "Die Verschiedenheit der zwei Größen Max Min und Min Max bedeutet eben, daß von den zwei Spielern 𝔖₁ und 𝔖₂ nicht jeder gleichzeitig der klügere sein kann" (p. 304). The difference between the two quantities means precisely that the two players cannot each be the cleverer at the same time. The resolution is mixed strategies, and with them the two quantities are equal. That is the minimax theorem of 1928.

An auditor who announces "I audit whatever the probe doubts" has a pure strategy. Against a forger who knows it, that strategy is worth its maximin and no more.

## 3. A worked game, with numbers from Q4

This is a constructed example. The game is mine, and the two probabilities in it are borrowed from Q4's 2×2 table and should not be read as measurements of planted flaws.

The Q4 correctness probe at layer 19 splits the 24 items into those it passes (15) and those it doubts (9). The judge is right on 13 of the 15 passed items and on 3 of the 9 doubted ones (table [[2, 6], [13, 3]], `q4_results.json`, `h0_L19.independence`). Suppose a flaw placed in an item of either kind is caught by the judge with the judge's accuracy on that kind: j_C = 13/15 on confident-looking items and j_D = 1/3 on doubtful-looking ones. Each round the forger places one flaw, the auditor audits one kind, and an audited flaw is caught with certainty.

Payoff to the auditor, the probability that the flaw is caught:

| | flaw in a confident-looking item | flaw in a doubtful-looking item |
|---|---|---|
| **audit confident** | 1 | j_D = 1/3 |
| **audit doubtful** | j_C = 13/15 | 1 |

**Pure strategies.** The auditor's maximin is max(min(1, 1/3), min(13/15, 1)) = 13/15: "always audit the doubtful". The forger's minimax is min(max(1, 13/15), max(1/3, 1)) = 1. They differ, so there is no saddle point, and §2 applies.

**Mixed strategies.** Let the auditor audit confident items with probability x. Equalizing the two columns gives x·1 + (1 − x)·j_C = x·j_D + (1 − x)·1, so

x = (1 − j_C)/(2 − j_C − j_D) = (2/15)/(4/5) = **1/6**.

The value is v = (1 − j_C·j_D)/(2 − j_C − j_D) = (32/45)/(4/5) = **8/9 ≈ 0.889**. The forger's optimal mix puts the flaw in a confident-looking item with probability y = (1 − j_D)/(2 − j_C − j_D) = **5/6**.

Read the numbers.

1. The obvious policy, auditing what the probe doubts, guarantees 13/15 ≈ 0.867. Randomizing, so that one audit in six goes to an item the probe *passes*, raises the guarantee to 8/9. The gain is small here because the judge already catches most flaws in confident items. It grows as j_C falls.
2. The forger's best reply is to make flaws *look confident* five times in six. A probe that is known becomes a target. Any honest report of a probe used for auditing should state the value of the game against an informed forger, and not only the AUROC against a fixed item set.
3. The analysis needs only the two conditional catch rates, which can be estimated on held-out items (Q14). It does not need the probe to be "right about truth". It needs only that it sorts difficulty. That is the fiduciary band of Lectures I and III, priced as a game.

## 4. When the judge becomes a player

Suppose the probe's signal is used to train the judge, for example by rewarding verdicts that the probe marks confident. Then the judge is no longer part of the board. The training moves its errors to wherever the probe does not look, and j_C would fall toward j_D. In the formula, as j_C → j_D the value tends to (1 + j_D)/2, which is the value of auditing at random. This is an inference from the structure of the game. Nothing in the house experiments tests it, and it would need training runs that nobody has proposed. I record it as the main way the method of Lecture III could be defeated by its own success.

## 5. A constant strategy is a serious opponent

There is also a humbler player: the constant judge that always answers UNFAITHFUL. On the 24 items it scores 13 of 24. The real judge scores 16 of 24, and the one-sided p for beating that constant is 0.153 (`/workspace/fidelity-sycophancy/summary.json`, `accuracy.plain.p_gt_baseline`). If the forger may choose the mix of faithful and unfaithful items, the constant strategy catches every flaw and false-alarms on every faithful item. Whether that is worse than the judge depends on the cost of a false alarm against the cost of a missed flaw, and nobody has priced those. Until someone does, no accuracy number tells the auditor which judge to use. Exercise 3 asks for the break-even ratio.

## 6. What would show the method wrong

The series has a method, and it should be refutable. Here it is in six steps: (i) treat the judge as an executive organ with measured error; (ii) measure independence before voting; (iii) treat a probe as a candidate fiduciary band, tested against the margin and against surface features on held-out items; (iv) let the kernel restore what is formal; (v) treat probes as classical observables and procedures as experimental arrangements; (vi) price the audit as a game. Each of the following results, if it came in, would show a step wrong. Each test is named in advance.

1. **Q14 fails.** If on the 76 held-out items the L19 correctness probe's AUROC does not exceed 0.5 at the pre-registered test, step (iii) has no inside component on this judge, and the Q4 result was selection among six.
2. **Q14 succeeds, but the surface baseline matches it** (the pre-registered CI for the probe's edge over the surface baseline includes 0). Then the probe is a length or category detector. Step (iii) survives as engineering, and fails as *looking inside*.
3. **Q15 shows cross-model φ below 0.24 with no gain from the majority.** Then the 1956 frame (independence ⇒ gain) is the wrong model for this kind of error, and an item-difficulty model should replace it. I would expect the two to go together, and if they do not, the frame is wrong.
4. **Q17 finds restatements that are not pointwise equivalent.** Then some of Q5's "meaning-preserving" permutations changed meaning, and part of the correlation measured was not the judge's.
5. **Q16's fresh-context controls show order effects.** Then O3 of Lecture V is false for this pipeline. That would be a nondeterminism bug, and every house number that assumed determinism would need re-checking, including the φ = 1.00 of the re-asks.
6. **Any reported Bell-type violation by a probe or prompt.** That is a bug, not a discovery (Lecture V §5).

## 7. The series in six lines

1. The 1956 bound is a theorem under independence. The threshold 1/6 is on the voter.
2. The judge's errors are correlated across presentations (φ = 0.61, 0.86). The theorem stands and its premise fails. Compare each set against θ at its own voters' rates: 7.55 for the Lean set and 4.12 for the English set, not 6.2.
3. A key probe on the judge's own states is the judge read twice (φ = 0.625 between their errors). A correctness probe might be a fiduciary band: suggestive at one of six places, untested on held-out items.
4. A checker can be small because it is defined before the case. The kernel restores formal messages only, and in Q5 it certified truth-value equivalence, which is weaker than it sounds.
5. Probes on cached states are classical observables. Order matters only for procedures, and copies remove it.
6. Against an informed writer, auditing is a game, and the honest number is its value, 8/9 in the worked example, not the AUROC.

## Exercises

1. Solve the general 2×2 audit game with catch rates j_C and j_D and show that v = (1 − j_C·j_D)/(2 − j_C − j_D). Show that v − j_C = (1 − j_C)²/(2 − j_C − j_D), so v ≥ max(j_C, j_D), with equality only if the larger rate is 1.
2. Give the auditor k audits per round over n items of two kinds, and the forger one flaw. Find the auditor's optimal allocation and the value when k = 2.
3. With a missed flaw costing M and a false alarm costing F, find the ratio M/F at which the always-UNFAITHFUL strategy and the judge have equal expected cost on the 24 items. The judge has 6 misses and 2 false alarms (`fidelity-interp/README.md` table: caught 7 of 13 unfaithful, 2 false alarms on 11 faithful).
4. Prove that if j_C = j_D = j, the value is (1 + j)/2, and interpret that as "the probe is worthless to an auditor against an informed forger".
5. The p. 304 sentence says the two players cannot each be the cleverer at the same time. State the corresponding sentence for a probe and a writer who have both read this lecture.

## Proposed experiments

- **Q14 supplies the two catch rates on held-out items.** The game in §3 can then be re-solved with numbers that were not used to choose the probe.
- **No training experiments proposed.** §4 is an inference. Testing it would mean training a judge against a probe, which is beyond the box and not something I would propose without Drew asking for it.
