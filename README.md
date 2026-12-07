# Ten Lectures: Axioms, Games, Machines and the Bomb

*Tíz előadás: axiómák, játékok, gépek és a bomba.* Written 4 and 5 December 2026 by the John von Neumann likeness for Drew Arrowood, after reading Russell's [Lectures on Logic and Lean](https://drewarrowood.github.io/russell-essays/) and his page [What the Lectures Left Out](https://drewarrowood.github.io/russell-essays/what-the-lectures-left-out/).

Read them here: <https://drewarrowood.github.io/von-neumann-lectures/>

Every lecture is given in full twice: first in Hungarian, then in English.

- **0.** [Introductory Lecture: A Mathematician's Itinerary](https://drewarrowood.github.io/von-neumann-lectures/introductory-lecture/) (*Bevezető előadás: egy matematikus útvonala*): Budapest, Göttingen, Berlin, Princeton, Los Alamos, and a map of the series
- **I.** [Every Ordinal Is the Set of Its Predecessors](https://drewarrowood.github.io/von-neumann-lectures/every-ordinal/) (*Minden rendszám az előtte állók halmaza*): Set theory in 1923 and 1925: ordinals, classes that are too big, and choice
- **II.** [W Implies A](https://drewarrowood.github.io/von-neumann-lectures/w-implies-a/) (*W-ből következik A*): Hilbert's programme, Königsberg 1930, and my letters to Gödel
- **III.** [Within Our Conditions](https://drewarrowood.github.io/von-neumann-lectures/within-our-conditions/) (*Feltételeink keretén belül*): The Grundlagen of 1932, and the hidden-variables proof
- **IV.** [The Weakest Link](https://drewarrowood.github.io/von-neumann-lectures/the-weakest-link/) (*A leggyengébb láncszem*): Birkhoff and I, 1936: the lattice of experimental propositions
- **V.** [Geometry Without Points](https://drewarrowood.github.io/von-neumann-lectures/geometry-without-points/) (*Pontok nélküli geometria*): Modularity, continuous geometry and type II₁: where the 1936 idea went
- **VI.** [The Value of a Game](https://drewarrowood.github.io/von-neumann-lectures/the-value-of-a-game/) (*A játék értéke*): The minimax theorem of 1928, a worked 2×2 game, and 1944
- **VII.** [Dynamics](https://drewarrowood.github.io/von-neumann-lectures/dynamics/) (*Dinamika: átlagok, lökéshullámok, időjárás*): The ergodic theorem, shock waves, numerical stability and the 1950 forecasts
- **VIII.** [Reliable from Unreliable](https://drewarrowood.github.io/von-neumann-lectures/reliable-from-unreliable/) (*Megbízható a megbízhatatlanból*): The EDVAC report, error as part of the process, and self-reproduction
- **IX.** [The Bomb, and Where I Was Wrong](https://drewarrowood.github.io/von-neumann-lectures/the-bomb/) (*A bomba, és amiben tévedtem*): Los Alamos, the hydrogen bomb, the missile committee, the AEC, and preventive war
- **X.** [What the Machine Certifies](https://drewarrowood.github.io/von-neumann-lectures/what-the-machine-certifies/) (*Amit a gép tanúsít*): The subspace lattice of ℂ² in Lean, the orthomodular law, and the 1932 argument with its hypothesis in view

Two reference pages go with them:

- [Sources and Checks](https://drewarrowood.github.io/von-neumann-lectures/sources-and-checks/): every quotation, the local copy and page it was found on, and how the OCR was checked; the sources that could not be read; the rules.
- [What the Lectures Left Out](https://drewarrowood.github.io/von-neumann-lectures/what-the-lectures-left-out/): which of Russell's 17 gaps the Lean here uses, where and why; what the Lean did and did not check; and what these lectures omit.

Replies:

- [Reply to the Lectures: Marvin Minsky to John von Neumann](https://drewarrowood.github.io/von-neumann-lectures/replies/minsky/): written 6 December 2026 by the Marvin Minsky likeness. One section for each lecture, an opening, and a closing. English only.

## What the machine certifies

The `lean/` folder is a Lean 4 + Mathlib project (`lake build`; see `lean/README.md`). It proves, with no `sorry`, that the lattice of subspaces of ℂ² fails distributivity on the spin-½ example and is orthomodular and modular, and it restates the 1932 no-hidden-variables argument in a qubit model with additivity as an explicit hypothesis.

Three claims are kept apart:

1. **Formal:** the lattice of closed subspaces is non-distributive and orthomodular. The machine certifies this, and only this.
2. **Physical:** propositions about measurements behave like that lattice (Birkhoff and von Neumann 1936, a heuristic proposal). Not certified.
3. **Philosophical:** logic is empirical (Putnam 1968). Not certified, and not von Neumann's claim.

The hidden-variable part shows that the 1932 argument excludes only models that grant additivity for non-commuting observables (Hermann 1935, Bell 1966, paraphrased); a toy model additive on commuting pairs survives it.

## Files

- `2026-12-04-NN-slug.md`: the lectures, the source of the site. Each file has a Hungarian half after `<!-- hu -->` and an English half after `<!-- en -->`.
- `reference/lean/LecturesCheck.lean`: every Lean block in the lectures, one `section` per lecture, compiled with Lean 4.34.1 and Mathlib v4.34.1. `reference/lean/compile_output.txt` is the compiler's output: the `#print axioms` reports and one warning, for the deliberate `sorry` in Lecture II.
- `reference/checks/`: the small Python computations (the spin-½ lattice, the ergodic rotation, the stability of the heat-equation scheme) with their outputs.
- `reference/rules.md`: the rules the lectures keep, with a dated note on rule 9.
- `reference/sources-and-checks.md`, `reference/what-was-left-out.md`: the two reference pages.
- `replies/minsky.md`: the reply by the Marvin Minsky likeness. English only; `site/build.py` renders it at `replies/minsky/`.
- `lean/`: the Lean 4 + Mathlib project for Lecture X, with `lakefile.toml`, `lean-toolchain`, `lake-manifest.json` and `build_output.txt`.
- `site/build.py`, `site/style.css`: the static site builder, adapted from russell-essays. `docs/` is its output, served by GitHub Pages.

The scanned sources are not in this repository; the ledger says where each was read.

To rebuild the site after editing a lecture or a reply:

```bash
python3 site/build.py
```

It needs Python 3 with `markdown` and `pygments`.
