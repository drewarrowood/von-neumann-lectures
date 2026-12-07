# Belenézni a gépbe / Looking Inside — von Neumann, hat előadás / six lectures

Közzétéve 2026. december 7-én. / Published 7 December 2026. A sorozat közzététele nem jóváhagyása és nem futtatása a Q14–Q17 kísérleteknek; azok javaslatok maradnak. / Publishing the series does not approve or run the Q14–Q17 experiments; they remain proposals.

## Magyarul

Russell sorozatának folytatása (https://drewarrowood.github.io/russell-essays/looking-inside-lectures/). Minden szám egy fájlból származik; az elérési utak az előadásokban és a `reference/looking-inside/` mappában vannak.

1. **Három vonal és egy szavazás** (`01-three-lines-and-a-vote.hu.md`): az 1956-os cikk A1–A3 axiómái, a hármas szavazó, az e<1/6 és e<.0073 határ, valamint a visszaállító szerv. A tétel a függetlenségen áll.
2. **A tétel áll, a feltevés elesik** (`02-the-theorem-stands.hu.md`): a Q5 újraszámolva. A függetlenségi mérce minden halmaznál a saját hibaarányán 0,315 (Lean) és 0,172 (angol), nem 7/27. Béta-binomiális korrelációs határ.
3. **Egy csatorna kétszer olvasva** (`03-one-channel-read-twice.hu.md`): a 19. réteg próbája mint második csatorna. A Q4 feltételes arányai, a többszörös tesztelés és a margó-összehasonlítás pontosítása.
4. **A leírás és a konstruktor** (`04-description-and-constructor.hu.md`): Burks 47., 51. és 56. oldala. A 72 Q5-ekvivalencia zárt állítások között áll, ezért csak igazságértéket igazol; Lean-ellenpélda.
5. **A szonda megfigyelhető mennyiség** (`05-a-probe-is-an-observable.hu.md`): a kvantumlogika csak címkézett analógia (zárt alterek hálója, a disztributivitás bukása). A gyorsítótárazott állapotokon futó próbák Boole-algebrát/Kolmogorov-modellt követnek. Szervilizmus-adatok.
6. **Az ellenőr játszmája** (`06-the-auditors-game.hu.md`): kétszemélyes nullaösszegű játék az auditor és a hamisító között; az érték 8/9, a kevert stratégiák 1/6 és 5/6.

## English

A sequel to Russell's series. Every number comes from a file; the paths are cited in the lectures and in `reference/looking-inside/`.

1. **Three Lines and a Vote** (`01-three-lines-and-a-vote.en.md`): the 1956 paper's axioms A1–A3, the triple voter, the e<1/6 and e<.0073 thresholds, and the restoring organ. The theorem rests on independence.
2. **The Theorem Stands, the Premise Fails** (`02-the-theorem-stands.en.md`): Q5 recomputed. The independence benchmark at each set's own rates is 0.315 (Lean) and 0.172 (English), not 7/27. Beta-binomial bound on tolerable correlation.
3. **One Channel Read Twice** (`03-one-channel-read-twice.en.md`): the layer-19 probe as a second channel. Q4 conditional rates, multiplicity, and a correction to the margin comparison (+0.23 is against the LOGO margin; against the raw margin it is 0.14).
4. **The Description and the Constructor** (`04-description-and-constructor.en.md`): Burks pp. 47/51/56. All 72 Q5 equivalences are between closed propositions, so they certify equal truth value only; a Lean counterexample is included.
5. **A Probe Is an Observable** (`05-a-probe-is-an-observable.en.md`): quantum logic as a labelled analogy only (lattice of closed subspaces, failure of distributivity). Probes on cached states are Boolean/Kolmogorov. Sycophancy data.
6. **The Auditor's Game** (`06-the-auditors-game.en.md`): a two-person zero-sum game between auditor and forger; value 8/9, mixed strategies 1/6 and 5/6.

## Files / Fájlok
- `0N-*.hu.md`, `0N-*.en.md`: the lectures (Hungarian first).
- `NOTES.md`: what was verified, what was not, open questions, corrections.
- `../reference/looking-inside/lecture_numbers.py`, `lecture_numbers.json`: every derived number. The script reads result files that live on the house machine (Q4/Q5 results, `independence.json`, the 100-item benchmark) and is not runnable from this repository alone; the JSON is its output.
- `../reference/looking-inside/LectureIV.lean`: the Lean counterexample (core Lean 4, no Mathlib; compiled with Lean 4.36.0, exit 0, no axioms).
- Not in this repository: the scratch checks (quote checker, beta-binomial extras, the held-out id list for Q14, compiler output, a queue backup). They stay on the house machine.
- Queue entries Q14–Q17 are in the house machine's shared experiment queue, with status "proposed, awaiting Drew's approval".

## Sources / Források
- von Neumann, "Probabilistic logics and the synthesis of reliable organisms from unreliable components", Automata Studies (1956) 43–98; cited by section from `/workspace/von-neumann-readings/reply-sources/smri.txt`.
- von Neumann, Theory of Self-Reproducing Automata, ed. Burks (1966), pp. 47, 51, 56: `/workspace/von-neumann-readings/reply-sources/tsra_norm.txt`.
- Birkhoff & von Neumann, "The logic of quantum mechanics", Ann. Math. 37 (1936) 823–843: `/workspace/von-neumann-sources/BvN_1936_…SIM.txt`, `/workspace/vonneumann-likeness/sources/birkhoff_vonneumann_1936_logic_of_qm_gwern.txt`.
- von Neumann, "Zur Theorie der Gesellschaftsspiele", Math. Ann. 100 (1928), p. 304: `/workspace/von-neumann-sources/vN_1928_…GDZ.txt`.
- Bell, Rev. Mod. Phys. 38 (1966) 447, p. 448: `/workspace/vonneumann-likeness/sources/bell_1966_rmp38_447_hidden_variables.txt`.
- Wilce, "Quantum Logic and Probability Theory", SEP §1.3.
- Russell, Looking Inside lectures L6, L7 and essay E5: `/workspace/russell-essays/`.
- House data: `/workspace/fidelity-experiments/QUEUE.md` and Q4/Q5 results, fidelity-interp `results.json`, sycophancy `summary.json`, `independence.json`, `russell-essays/reference/fidelity/results.md` (exact paths in each lecture).
