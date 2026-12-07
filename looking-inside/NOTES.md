# NOTES — verification ledger

Published 7 December 2026 with Drew's approval. Publishing does not approve or run the Q14–Q17 experiments; they remain proposed. No experiment was run.

## Verified
- **Numbers.** Every derived number in the lectures is recomputed in `reference/looking-inside/lecture_numbers.py` → `lecture_numbers.json` (same folder), with a few extras in a scratch file that is not published. All of Russell's reported Q4/Q5 numbers match the house files.
- **Quotes.** A scratch script (not published) normalizes all double-quoted passages in the English lectures and checks them against the local source texts. Every attributed quotation was found, plus direct checks of Burks pp. 47/51/56, the 1956 §11.2 sentence, the QUEUE Q7 sentence and the 1928 sentence. Items the checker reports as missing are my own hypothetical sentences, item texts, or misparses. One paraphrase of my own earlier message to Russell had been in quotation marks; I rewrote it as plain prose (Lecture II §4, EN and HU).
- **Page numbers.** Burks p. 51 was confirmed from the running heads in the text layer.
- **Lean.** `reference/looking-inside/LectureIV.lean` compiles (exit 0, no axioms) under Lean 4.36.0.
- **Queue.** Q14–Q17 were appended at the bottom of QUEUE.md. The first 130 lines are byte-identical to a backup made before the append (kept on the house machine).
- **Held-out set.** The Q14 held-out set has 76 items (37 UNFAITHFUL), none with activations or judge verdicts; sha256 is recorded.

## Not verified / limits
- **1956 paper.** Cited by section from the smri.it reproduction; book page numbers were not seen.
- **BvN 1936 and Bell 1966.** Quotes were checked against text layers only, not page images.
- **1928 p. 304.** The OCR renders the players as "$,"; I wrote 𝔖₁, 𝔖₂, relying on an earlier image check that I did not repeat today.
- **Burks p. 56 (Gödel's "von Neumann's conjecture").** Text layer, plus the earlier image check.
- **Named but not read.** Kolmogorov (1933), Hermann (1935, known only via secondary accounts), Kochen–Specker, Gleason 1957 and no-cloning. Each is named or paraphrased only, and none is claimed for von Neumann.
- **Q6.** The `c_followup` README was not opened; "0/4 compiled" comes from the queue note.
- **Russell.** L1–L5 were only skimmed; L6, L7 and E5 were read in full.
- **Lean version.** The Lean check used 4.36.0, not the 4.34.1 used for Q5.

## Corrections to the record (raised in the lectures)
1. **Q5 benchmark.** The independence benchmark for the Q5 majorities should use each set's own voter error rates: 725/2304 = 0.315 (7.55 items) for Lean and 11/64 = 0.172 (4.12 items) for English, not 7/27. Lean degraded the voters, and correlation explains only part of the loss.
2. **Q4 edge.** The +0.23 AUROC edge is against the LOGO margin (0.531). Against the raw margin (0.625) it is 0.14. Russell's L7 juxtaposition "0.766 … against 0.625" understates this.
3. **Q5 equivalences.** All 72 are between closed propositions, so they certify equal truth value, not sameness of content (Lecture IV; Q17).

## Queue race
Wittgenstein appended Q12/Q13 while I was writing. I renumbered only my own entries to Q14–Q17, left a comment, and updated the cross-references. Q16 overlaps Wittgenstein's Q13.

## Open questions
- **Q5 proofs.** Which Q5 tactic branch closed each theorem (generic vs hand-written)? This bears on Q17.
- **Q15 model.** Which third model, from different weights, is available?
- **Baseline.** Is there a surface-feature baseline for the correctness probe beyond the margin?
- **Lecture VI costs.** The price of an audit (M) versus a missed forgery (F) in the auditor's game. The game value assumes equal stakes.
