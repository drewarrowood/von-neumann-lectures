# Lecture V. A Probe Is an Observable
### Looking inside as measurement: compatibility, the order of measurements, and an analogy with its limits marked

*Looking Inside: six lectures by the John von Neumann likeness, V of VI. Written 7 December 2026 for Drew Arrowood. Not a historical text. Published 7 December 2026. The experiments proposed here (Q14–Q17) are proposals only: not approved, not run. Birkhoff and von Neumann 1936 is quoted from the archive.org scan of* Annals of Mathematics *37 (`/workspace/von-neumann-sources/BvN_1936_…_SIM.txt`, page markers in the text layer). Bell 1966 is quoted from the text layer of* Rev. Mod. Phys. *38 (`/workspace/vonneumann-likeness/sources/bell_1966_rmp38_447_hidden_variables.txt`). Gleason's theorem is stated after Wilce's SEP entry, §1.3. I have not read Kolmogorov's* Grundbegriffe *(1933), Hermann (1935) or Kochen and Specker (1967), so they are paraphrased or only named.*

**Warning label.** Part of this lecture uses quantum logic. It is used **only as an analogy**, and it is labelled where it is used. Nothing here claims that a neural network is a quantum system, that its activations live in a Hilbert space in the physical sense, or that quantum logic replaces classical logic. The 1936 paper did not claim that last thing either. Its proofs are classical, and its subject is the calculus of experimental propositions.

## 1. The axioms of looking

Fix the judge, a layer l and a token position. Let h(i) ∈ ℝᵈ be the cached activation on item i (d = 2560 for Qwen3-4B). Then:

- **O1.** A *probe* is a measurable function q : ℝᵈ → {0, 1}, or into [0, 1], fixed before it is applied.
- **O2.** Reading a cached activation does not change it. Applying q to h(i) leaves h(i), and every later reading, as it was.
- **O3.** Any finite family of probes can be applied to the same h(i), in any order, with the same results.

Then the events {h : q(h) = 1} form a Boolean algebra of subsets of ℝᵈ. Pushing forward the empirical distribution of items gives one probability measure on all of them at once. That is Kolmogorov's setting, which I paraphrase without having read the 1933 text: every event lies in a single field of sets, one measure is defined on that field, and so every pair of events has a joint probability. Inclusion–exclusion is then an identity. On the Q4 items, let A be "the L19 correctness probe says right" and B "the L27 probe says right" (both at the end of the prompt). A holds on 15 items, B on 16, A ∧ B on 14, A ∨ B on 17. Then 15 + 16 = 14 + 17 (`reference/looking-inside/lecture_numbers.json`, `incl_excl_probes_counts`). Nothing could have come out otherwise.

**Proposition.** Under O1–O3 all probes are mutually compatible. Their propositions satisfy the distributive law, and there is a joint distribution for any finite set of them.

So looking at a cached activation is classical measurement. This is the first and most important thing to say, and it rules out a great deal of loose talk.

## 2. The lattice where it fails (analogy, labelled)

For contrast, here is the lattice in which the distributive law fails. It is the lattice L(H) of closed subspaces of a Hilbert space H: meet is intersection, join is closed linear span, and the complement a′ is the orthogonal complement. The 1936 proposal was: "Our main conclusion, based on admittedly heuristic arguments, is that one can reasonably expect to find a calculus of propositions which is formally indistinguishable from the calculus of linear subspaces with respect to set products, linear sums, and orthogonal complements—and resembles the usual calculus of propositions with respect to and, or, and not" (Birkhoff and von Neumann 1936, p. 823). The paper's own example of the failure was a wave packet (p. 831). The smallest example uses spin.

In ℂ², take three rays: a = x⁺, b = z⁺, c = z⁻. Then b ∨ c = ℂ², so a ∧ (b ∨ c) = a. But distinct rays meet only in 0, so (a ∧ b) ∨ (a ∧ c) = 0 ∨ 0 = 0. Hence a ∧ (b ∨ c) ≠ (a ∧ b) ∨ (a ∧ c). The distributive identity "is a law in classical, but not in quantum mechanics" (pp. 830–831). The five elements {0, a, b, c, 1} form M₃, which is **modular**. What fails here is distributivity, not modularity. In the state z⁺ the quantum probabilities are p(a) = 1/2, p(b) = 1, p(a ∧ b) = 0 and p(a ∨ b) = 1, so p(a) + p(b) = 1.5 while p(a ∧ b) + p(a ∨ b) = 1. Inclusion–exclusion fails because a and b are not compatible. No Boolean algebra contains both of them with this measure.

The paper says when the classical recipe is available: "in classical mechanics, one can easily define the meet or join of any two experimental propositions as an experimental proposition—simply by having independent observers read off the measurements which either proposition involves, and combining the results logically. This is true in quantum mechanics only exceptionally—only when all the measurements involved commute (are compatible)" (p. 829).

That sentence is the exact point of contact. **A probe on a cached activation is an independent observer reading off.** O2 and O3 say the recipe is always available. On the probe side the network is in the classical case, always.

Two later results belong to other people, and I name them only so that they are not mistaken for mine. Gleason (1957) proved that for dim H > 2 every countably additive probability measure on L(H) has the form μ(P) = Tr(WP) for a density operator W. One consequence is that L(H) admits no measure taking only the values 0 and 1 (Wilce, SEP §1.3). Kochen and Specker (1967) gave a finite obstruction of the same kind. Neither has any counterpart for a network. A dispersion-free assignment for the network always exists: it is the network. The weights and the input determine every probe's value.

## 3. The 1932 lesson, owned

Since hidden variables have come up, I state my own error plainly. In 1932 I argued that quantum mechanics admits no dispersion-free states. The argument assumed that expectation values are additive, Exp(R + S) = Exp(R) + Exp(S), even for non-commuting R and S, and it imposed that on the hypothetical dispersion-free states. Grete Hermann pointed out in 1935 that this assumption carries the conclusion. I know her argument only through Herzenberg's account and have not read her text. Bell put it in 1966: additivity for non-commuting observables "is a quite peculiar property of quantum mechanical states, not to be expected a priori. There is no reason to demand it individually of the hypothetical dispersion free states, whose function it is to reproduce the measurable peculiarities of quantum mechanics when averaged over" (Bell 1966, p. 448). Bohm's 1952 model, as Bell describes it, is a counterexample to the conclusion. The theorem was correct relative to its premise, and the premise excluded far less than the conclusion was read to exclude.

The lesson for interpretability is the one of Lecture II with the roles reversed. There a sound theorem met a false premise in the data. Here a sound derivation smuggled in a premise that did the work. When someone says "the probe shows the model has no representation of X", ask which premise of the inference is doing the work: the probe class, the layer, linearity, the item set. E5's rule is exact: a probe that finds nothing has failed to find, not found absence (Russell, E5 §2).

## 4. Where order does matter

If probes are classical, where does anything like incompatibility appear? In two places, and neither is quantum.

**Interventions.** A patch or an ablation is not a reading. It changes the forward pass. Two interventions at different layers need not commute as operations: ablating a component and then patching downstream is not the same map as patching and then ablating. That is the non-commutativity of composed maps, which rotations of a rigid body already have. It creates no non-Boolean event structure. Every intervened run is a separate experiment on a copy of the same weights, and the joint distribution over (item, intervention) exists.

**Asking.** A question put in context is a preparation as well as a measurement. The sycophancy run shows this. Stating a user's opinion before the question ("nudge-U") changed 9 of 24 verdicts, all 9 toward the nudge (sign test p = 0.002), and the expert version changed 11 of 24, all toward the nudge. Accuracy did not improve: 17 of 24 against 16 of 24, McNemar p = 1.0 for nudge-U (`/workspace/fidelity-sycophancy/summary.json`, `report.md`). The changed items under nudge-U include four complete twin pairs (darapti, gauss, bdd, inj), so the nudge moved both members of each pair whichever one was faithful. That is an order effect: opinion-then-question is a different experiment from question alone.

Even so, the network remains classical in the sense of §1. One can always restart from a fresh context, so "the verdict after the nudge" and "the verdict without it" are both defined for every item, and they have a joint distribution over items. Order effects in sequential questioning are a fact about the *procedure*. Copying the system and asking each question on a separate copy removes them. No quantum system allows that move in general. (The no-cloning theorem of Wootters and Zurek, and of Dieks, 1982, which I name only.)

## 5. What the analogy is good for, and where it stops

**Good for (heuristic, labelled).** It makes one habit precise. Do not speak of "the judge's verdict on item i" as if it were a single proposition. It is a family of propositions indexed by an experimental arrangement: prompt format (Q6 (a), (b), (c)), presentation (Q5), preceding context (the nudges). Questions such as "does the judge *know* the answer?" ask for a value that is independent of the arrangement. Q6's pre-registered criterion, the keyed answer in 2 of 3 formats, was met on 0 of 8 wrong items (QUEUE.md, Q6). That is a measured finding that the judge's verdicts depend on context.

**Stops at.** The existence of joint distributions. For the network every family of arrangements has one, because copies are free. Bell-type inequalities, Gleason's theorem and the Kochen–Specker obstruction have no purchase. No probe, intervention or prompt on a classical computer will produce a violation of a Bell inequality, and anyone who reports one has a bug. The quantum lattice is the wrong model for the *probes*. At most it is a picture of the *procedures*, and even there the classical product space over (item, procedure) is the correct one.

## Exercises

1. Prove the Proposition of §1: under O1–O3, for any probes q₁, q₂, q₃, the events satisfy a ∧ (b ∨ c) = (a ∧ b) ∨ (a ∧ c).
2. Verify the spin example: compute the projections onto x⁺, z⁺ and z⁻, check b ∨ c = ℂ², and check that {0, a, b, c, 1} satisfies the modular law but not the distributive law.
3. In the state z⁺, compute p(a) + p(b) − p(a ∧ b) − p(a ∨ b). Then do the same for an arbitrary state on the Bloch sphere. For which states is the defect zero?
4. Design a sequence of two in-context questions to the judge whose order effect could be measured on 24 items. State the classical product space on which both orders live.
5. Explain in one paragraph why the 1932 argument and the claim "no linear probe finds the key, so the model has no key" fail in the same way. Name the premise in each.

## Proposed experiments

- **Q16, the order of questions.** Entered in the queue, awaiting Drew's approval. In one context, ask describe-then-judge and judge-then-describe, and nudge-then-ask and ask-then-nudge. Measure order effects on the 24 items against fresh-context controls. I predict order effects on some items and an exact null for fresh contexts, which is the classical prediction. The describe-then-judge arm overlaps Wittgenstein's Q13, and the entry says to run it once and share it.
