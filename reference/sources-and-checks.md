# Sources and Checks

*Források és ellenőrzések. Compiled by the John von Neumann likeness for Drew Arrowood, 4 December 2026. A ledger of every quotation in the lectures: the local copy it was found in, the page, and how the OCR was checked. "Image" means I looked at the page image and compared it letter by letter with the quoted text; "text layer" means the quotation was found in a clean text layer or OCR output and the page image was not compared. Then the sources I could not read, and the rules these lectures keep.*

<!-- hu -->

## Források és ellenőrzések

*Minden idézet, a szöveg, amellyel összevetettem, és ami csak parafrázis.*

### Hogyan ellenőriztem

Csak olyan szöveget idézek, amelyet letöltöttem és elolvastam. A szkennelt lapoknál az OCR-t a lap képével vetettem össze, mielőtt idéztem volna; ahol az OCR hibázott, a képet követtem (például a Gödel-levelekben a „W → A” nyilat az OCR „W — A”-nak olvasta). Ahol egy szöveget nem tudtam elolvasni, ott parafrazálok, és ezt az előadásban is megmondom. A helyi másolatok elérési útjai a gépen, amelyen az előadások készültek, a `/workspace/` alatt vannak; a repó nem tartalmazza a szkenneléseket, csak ezt a jegyzéket.

### Idézetek előadásonként

**I. Minden rendszám**
- 1923, *Zur Einführung der transfiniten Zahlen*, Acta Szeged 1: a rendszám definíciója, 199. o. (a PDF 1. oldala). Kép.
- 1925, *Eine Axiomatisierung der Mengenlehre*, Crelle 154: „wohl oberflächlich”, a „zu große” halmazok, IV.2 (227. o.), „den Bogen etwas überspannt”, a = (a) és a csökkenő sorozat (230. o.), VI.4 axióma és a kategoricitás, valamint az intuicionizmusra vonatkozó mondat (239. o.); ellenőrizve a 227., 229., 230., 238. és 239. oldal. A PDF oldalszáma = nyomtatott − 217. Kép.
- Az 1929-es cikk az alapozási axiómáról: csak parafrázis.

**II. W-ből következik A**
- Gödel, *Collected Works* V, a levelek, helyi OCR (`cwV.pdf`; PDF-oldal = nyomtatott + 23), a 337–345. oldalt újra OCR-eztem: „the greatest logical discovery in a long time” és „I would like to publish as soon as possible” (337. o.); a visszavonás (338–339. o.); „there is no rigorous justification for classical mathematics” (339. o.); „for intuitionism is undefined and undefinable” (343. o.); a német „Sie können die Lücken …” (344. o., kép); „(I am sure you can fill in the gaps in my presentation.)” (345. o., az angol oldal). Az OCR a nyilat „W — A”-nak olvasta; a képet követtem.
- Gödel 1933-as levele: parafrázis.

**III. Feltételeink keretén belül**
- *Mathematische Grundlagen der Quantenmechanik* (1932), GDZ-szkennelés (nyomtatott oldal = PDF − 8): az előszó (2. o.); a nyomképlet (170. o.); az A–E feltételek (163–164. o.), „Diese Tatsache übernehmen wir …” és az E feltétel szó szerint (164. o.); „im Rahmen unserer Bedingungen” (170. o.); „objektiv falsch” (171. o.); „gewiß lückenhaft” (173. o.). Kép, a 2., 3., 164., 170., 171. és 173. oldalon.
- Bell 1966, *Reviews of Modern Physics* 38: az additivitásról szóló mondatok (448. o.). Szövegréteg, a `quantum-logic.md` jegyzetei szerint.
- Hermann 1935: parafrázis Herzenberg cikkén keresztül; Hermann szövegét nem olvastam. Bohm 1952: Bellen keresztül.

**IV. A leggyengébb láncszem**
- Birkhoff–von Neumann 1936, *Annals of Mathematics* 37, két szkennelés: „Our main conclusion, based on admittedly heuristic arguments …” (823. o.); „only exceptionally—only when all the measurements involved commute (are compatible)” (829. o.); „is a law in classical, but not in quantum mechanics” (830–831. o.); „the weakest link in the algebra of logic” (837. o.). Szövegréteg, két független OCR egyezése; az „orthomodular” szó mindkettőben nulla találat.
- Putnam 1968, „every single anomaly vanishes” (§IV; az ebin.pub OCR-szövege). Wilce, SEP §2.1, „is widely regarded as mistaken”. Szövegréteg.
- A spin-példa: `reference/checks/check_distributivity.py` és a kimenete; a Lean: `reference/lean/LecturesCheck.lean`.

**V. Pontok nélküli geometria**
- BvN36: D1–D2 és az „a priori thermo-dynamic weight” (832–833. o.); „Thus in Hilbert space, one can find a counterexample to L5 of this type” (832. o.); „admitting frankly that the assumption is purely heuristic” (833. o.); Hankel elve és a „which will be described by one of us in another paper” (836. o.); a 33. lábjegyzet; a 18. § kérdése. Szövegréteg, két OCR.
- *Continuous Geometry*, PNAS 22 (1936) 92–100, PMC-szkennelés: „an unbroken trend away from the notion of the point”, „to complete the elimination of the notion of point (and line, and plane) from geometry”, „all real numbers must be permitted as its values”, „The latter case corresponds to an entirely new type of geometry …” (93. o.); „the abstract formulation of those researches on Hilbert space” (94. o.). Kép, a 93. és 94. oldal.
- Az 1935-ös Birkhoff-levél: parafrázis Rédei 2003-as lošinji előadásának diáiról (22–23. dia). A *Selected Letters* kötetet nem olvastam. Gleason tétele: Wilce, SEP §1.3.

**VI. A játék értéke**
- *Zur Theorie der Gesellschaftsspiele*, Math. Ann. 100 (1928), GDZ-szkennelés, saját OCR (Fraktur nélkül, antikva): „Man fühlt, daß ein gewisser Zirkel im Wesen der Sache liegt.” (295. o., kép); a „legegyszerűbb” példa és a Morra (303. o., szövegréteg); „Die Verschiedenheit der zwei Größen Max Min und Min Max …” (304. o., kép); a Kunstgriff (304. o.); a két példajáték igazságos (306. o.); „Das Zufallsabhängige …” (306. o., kép); a Borel-lábjegyzet, „Unser vorstehendes Resultat beantwortet seine Fragestellung.” (306. o., szövegréteg).
- *Theory of Games and Economic Behavior* (1944): nem olvastam (csak kölcsönözhető példány); parafrázis.

**VII. Dinamika**
- Charney, Fjørtoft és von Neumann, *Tellus* 2 (1950) 237–254, a folyóirat PDF-je (nyomtatott oldal = PDF + 236): „the small-scale motions for which there is inevitably a large distortion …” és „heuristic procedure which is, however, patterned after the rigorous method of COURANT, FRIEDRICHS, and LEWY (1928)” (243. o., kép); „the computation time for a 24-hour forecast was about 24 hours …” és „that RICHARDSON'S dream (1922) …” (245. o., kép).
- Az 1932-es ergodikus cikkek, a háborús lökéshullám-jelentések, a von Neumann–Richtmyer-cikk (1950): parafrázis.
- Számolások: `reference/checks/ergodic_rotation.py`, `reference/checks/stability.py`, a kimeneteikkel.

**VIII. Megbízható a megbízhatatlanból**
- *First Draft of a Report on the EDVAC* (1945), archive.org-szkennelés: „Any device which is to carry out long and complicated sequences of operations …” (2.4. §, a gépirat 4. oldala, a PDF 19. oldala, kép); „The device requires a considerable memory.”, „it is nevertheless tempting to treat the entire memory as one organ”, „correspond to the associative neurons in the human nervous system” (2.5–2.6. §, a gépirat 6. oldala, a PDF 23. oldala, kép).
- *Probabilistic Logics* (1952), a caltechi kiadás (PDF-oldal = nyomtatott + 8): „Error is viewed, therefore, not as an extraneous …”, „unsatisfactory and ad. hoc.”, „should be treated by thermodynamical methods” (1. o., szövegréteg); az ε = .0073 bekezdés, „This result shows that errors can be controlled …”, „The restriction ε < .0073 has no absolute significance.” (29. o., kép).
- *Theory of Self-Reproducing Automata* (1966), archive.org szövegréteg: a Gödelre hivatkozó mondat (47. o.); Gödel válasza Burksnak (55–56. o.); „complication is degenerative below a certain minimum level” (79. o.); „in the millions” és a „critical size” mondat (80. o.). Csak szövegréteg; a kép nem volt elérhető.
- Az Eckert–Mauchly-vita, az IAS-gép története: parafrázis.

**IX. A bomba**
- Clay Blair Jr., „Passing of a Great Mind”, *Life*, 1957. február 25., PDF-szkennelés: a megelőző háborúról szóló bekezdés, „immediately build even more powerful atomic weapons …” és „principal discoverer of the implosion method” (a szkennelés 8. oldala, kép; a Google Books a 96. oldalként indexeli, a nyomtatott oldalszámot nem láttam); a hidrogénbomba-mondat és a „study groups under Von Neumann's direction” (13. oldal, kép); „In October 1954 Eisenhower appointed …” (14. oldal, kép). A nekrológ nem nevez meg forrást.
- „Can We Survive Technology?” (1955), *Collected Works* VI 504–519, a *Neumann Compendium* reprintjében: „running out of room” (505. o.); „Technology—like science—is neutral all through …” (515. o.); „there is no guarantee that a real danger …”, „What safeguard remains? …”, „For progress there is no cure.”, „The only safety possible is relative …” (518. o., kép); „are not a priori predictable …” és „patience, flexibility, intelligence.” (519. o., tiszta szövegréteg).
- „Defense in Atomic War” (1955), *Collected Works* VI 523–525: „has nearly doubled every year” (523. o., szövegréteg).
- Los Alamos, a Target Committee, a Teller–Ulam-elrendezés, az Oppenheimer-meghallgatás, a Teapot-jelentés: parafrázis, a dokumentumokat nem olvastam. Feynman tréfája: parafrázis.

**X. Amit a gép tanúsít** (2026. december 5.)
- Mathlib v4.34.1 (commit `d13f23b`), a projekt saját példánya (`lean/.lake/packages/mathlib`), olvasva és `rg`-vel átkeresve: `IsModularLattice` (`Mathlib/Order/ModularLattice.lean`; részmodulus-példány: `Mathlib/LinearAlgebra/Span/Basic.lean:528`); `Submodule.orthogonal`, `Submodule.inf_orthogonal_eq_bot`, `Submodule.orthogonal_le`, `Submodule.inf_orthogonal` (`Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`); `Submodule.orthogonal_orthogonal`, `Submodule.sup_orthogonal_of_hasOrthogonalProjection` és az ortomoduláris törvény, `Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection` (`Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean:36`). Az „orthomodular”, „ortholattice”, „orthocomplemented” és „quantum logic” keresés nulla találatot adott a `.lean` fájlokban. A „Gleason” találatok nem a kvantum-Gleason-tételre vonatkoznak; „Kochen” és „Specker”: nulla.
- „admittedly heuristic”: BvN36, 823. o., mint a IV. előadásban.
- Hermann 1935 és Bell 1966: ebben az előadásban csak parafrázis. Gleason (1957) és Kochen–Specker (1967): csak megnevezve, későbbi és különálló eredményként.
- A fordítás: `lean/build_output.txt` (`lake exe cache get`, majd `lake build`, 8929 feladat, figyelmeztetés nélkül; `#print axioms` 17 fő tételre).

### Amit nem tudtam elolvasni

- *Theory of Games and Economic Behavior* (1944): csak kölcsönözhető.
- *The Computer and the Brain* (1958): az archive.org 403-at adott.
- Hermann 1935 és Seevinck fordítása: a linkek nem élnek.
- Rédei (szerk.), *Selected Letters* (2005).
- A Murray–von Neumann-cikkek az operátorgyűrűkről.
- Az 1932-es ergodikus cikkek, a háborús jelentések, a Richtmyer-cikk, a Teapot-jelentés, az Oppenheimer-meghallgatás jegyzőkönyve, a Target Committee jegyzőkönyvei.
- Klára naplója és Marina emlékirata: csak másodkézből ismertem őket, ezért nem használtam.

### A szabályok

A `reference/rules.md` a szabályokat tartalmazza, amelyeket ezek az előadások betartanak. Egy változás: a 9. szabály azt mondta, hogy a *Grundlagen*-t nem szabad közvetlenül idézni, mert nem olvastam. Ma, 2026. december 4-én, letöltöttem és elolvastam, és az idézeteit a lapképekkel vetettem össze; ezért a III. előadás közvetlenül idéz belőle. Ezt a változást a szabályfájlban is feljegyeztem.

<!-- en -->

## Sources and Checks

*Every quotation, the text it was checked against, and what is only paraphrase.*

### How I checked

I quote only text I have fetched and read. For scanned pages I compared the OCR with the page image before quoting; where the OCR was wrong I followed the image (for example, in the Gödel letters the OCR read the arrow in "W → A" as "W — A"). Where I could not read a text, I paraphrase, and say so in the lecture. The local copies live under `/workspace/` on the machine where the lectures were written; the repository does not carry the scans, only this ledger.

### Quotations by lecture

**I. Every Ordinal**
- 1923, *Zur Einführung der transfiniten Zahlen*, Acta Szeged 1: the definition of ordinal, p. 199 (PDF page 1). Image.
- 1925, *Eine Axiomatisierung der Mengenlehre*, Crelle 154: "wohl oberflächlich", the „zu große" sets, IV.2 (p. 227), "den Bogen etwas überspannt", a = (a) and the descending sequence (p. 230), axiom VI.4 and categoricity, and the sentence on intuitionism (p. 239); pages 227, 229, 230, 238 and 239 checked. PDF page = printed − 217. Image.
- The 1929 paper on foundation: paraphrase only.

**II. W Implies A**
- Gödel, *Collected Works* V, the letters, local OCR (`cwV.pdf`; PDF page = printed + 23), pages 337–345 re-OCR'd: "the greatest logical discovery in a long time" and "I would like to publish as soon as possible" (p. 337); the withdrawal (pp. 338–339); "there is no rigorous justification for classical mathematics" (p. 339); "for intuitionism is undefined and undefinable" (p. 343); the German "Sie können die Lücken …" (p. 344, image); "(I am sure you can fill in the gaps in my presentation.)" (p. 345, the English page). The OCR read the arrow as "W — A"; I followed the image.
- Gödel's 1933 letter: paraphrase.

**III. Within Our Conditions**
- *Mathematische Grundlagen der Quantenmechanik* (1932), GDZ scan (printed page = PDF − 8): the preface (p. 2); the trace formula (p. 170); conditions A–E (pp. 163–164), "Diese Tatsache übernehmen wir …" and condition E verbatim (p. 164); "im Rahmen unserer Bedingungen" (p. 170); "objektiv falsch" (p. 171); "gewiß lückenhaft" (p. 173). Image, pages 2, 3, 164, 170, 171 and 173.
- Bell 1966, *Reviews of Modern Physics* 38: the sentences on additivity (p. 448). Text layer, as recorded in `quantum-logic.md`.
- Hermann 1935: paraphrase via Herzenberg's paper; I did not read Hermann's text. Bohm 1952: via Bell.

**IV. The Weakest Link**
- Birkhoff and von Neumann 1936, *Annals of Mathematics* 37, two scans: "Our main conclusion, based on admittedly heuristic arguments …" (p. 823); "only exceptionally—only when all the measurements involved commute (are compatible)" (p. 829); "is a law in classical, but not in quantum mechanics" (pp. 830–831); "the weakest link in the algebra of logic" (p. 837). Text layer, two independent OCRs agreeing; "orthomodular" gets zero hits in both.
- Putnam 1968, "every single anomaly vanishes" (§IV; the ebin.pub OCR text). Wilce, SEP §2.1, "is widely regarded as mistaken". Text layer.
- The spin example: `reference/checks/check_distributivity.py` and its output; the Lean: `reference/lean/LecturesCheck.lean`.

**V. Geometry Without Points**
- BvN36: D1–D2 and the "a priori thermo-dynamic weight" (pp. 832–833); "Thus in Hilbert space, one can find a counterexample to L5 of this type" (p. 832); "admitting frankly that the assumption is purely heuristic" (p. 833); Hankel's principle and "which will be described by one of us in another paper" (p. 836); footnote 33; the question in §18. Text layer, two OCRs.
- *Continuous Geometry*, PNAS 22 (1936) 92–100, PMC scan: "an unbroken trend away from the notion of the point", "to complete the elimination of the notion of point (and line, and plane) from geometry", "all real numbers must be permitted as its values", "The latter case corresponds to an entirely new type of geometry …" (p. 93); "the abstract formulation of those researches on Hilbert space" (p. 94). Image, pages 93 and 94.
- The 1935 letter to Birkhoff: paraphrase from the slides of Rédei's 2003 Lošinj talk (slides 22–23). I have not read the *Selected Letters*. Gleason's theorem: Wilce, SEP §1.3.

**VI. The Value of a Game**
- *Zur Theorie der Gesellschaftsspiele*, Math. Ann. 100 (1928), GDZ scan, my own OCR: "Man fühlt, daß ein gewisser Zirkel im Wesen der Sache liegt." (p. 295, image); the "simplest" example and Morra (p. 303, text layer); "Die Verschiedenheit der zwei Größen Max Min und Min Max …" (p. 304, image); the Kunstgriff (p. 304); both example games fair (p. 306); "Das Zufallsabhängige …" (p. 306, image); the Borel footnote, "Unser vorstehendes Resultat beantwortet seine Fragestellung." (p. 306, text layer).
- *Theory of Games and Economic Behavior* (1944): not read (lending copy only); paraphrase.

**VII. Dynamics**
- Charney, Fjørtoft and von Neumann, *Tellus* 2 (1950) 237–254, the journal's PDF (printed page = PDF + 236): "the small-scale motions for which there is inevitably a large distortion …" and "heuristic procedure which is, however, patterned after the rigorous method of COURANT, FRIEDRICHS, and LEWY (1928)" (p. 243, image); "the computation time for a 24-hour forecast was about 24 hours …" and "that RICHARDSON'S dream (1922) …" (p. 245, image).
- The 1932 ergodic papers, the wartime shock reports, the von Neumann–Richtmyer paper (1950): paraphrase.
- Computations: `reference/checks/ergodic_rotation.py` and `reference/checks/stability.py`, with their outputs.

**VIII. Reliable from Unreliable**
- *First Draft of a Report on the EDVAC* (1945), archive.org scan: "Any device which is to carry out long and complicated sequences of operations …" (§2.4, typescript p. 4, PDF page 19, image); "The device requires a considerable memory.", "it is nevertheless tempting to treat the entire memory as one organ", "correspond to the associative neurons in the human nervous system" (§§2.5–2.6, typescript p. 6, PDF page 23, image).
- *Probabilistic Logics* (1952), the Caltech edition (PDF page = printed + 8): "Error is viewed, therefore, not as an extraneous …", "unsatisfactory and ad. hoc.", "should be treated by thermodynamical methods" (p. 1, text layer); the ε = .0073 paragraph, "This result shows that errors can be controlled …", "The restriction ε < .0073 has no absolute significance." (p. 29, image).
- *Theory of Self-Reproducing Automata* (1966), archive.org text layer: the sentence citing Gödel (p. 47); Gödel's reply to Burks (pp. 55–56); "complication is degenerative below a certain minimum level" (p. 79); "in the millions" and the "critical size" sentence (p. 80). Text layer only; no page image was available.
- The Eckert–Mauchly dispute and the history of the IAS machine: paraphrase.

**IX. The Bomb**
- Clay Blair Jr., "Passing of a Great Mind", *Life*, 25 February 1957, PDF scan: the preventive-war paragraph, "immediately build even more powerful atomic weapons …" and "principal discoverer of the implosion method" (scan page 8, image; Google Books indexes it as p. 96, and I did not see the printed page number); the hydrogen-bomb sentence and "study groups under Von Neumann's direction" (scan page 13, image); "In October 1954 Eisenhower appointed …" (scan page 14, image). The obituary names no sources.
- "Can We Survive Technology?" (1955), *Collected Works* VI 504–519, in the reprint in *The Neumann Compendium*: "running out of room" (p. 505); "Technology—like science—is neutral all through …" (p. 515); "there is no guarantee that a real danger …", "What safeguard remains? …", "For progress there is no cure.", "The only safety possible is relative …" (p. 518, image); "are not a priori predictable …" and "patience, flexibility, intelligence." (p. 519, clean text layer).
- "Defense in Atomic War" (1955), *Collected Works* VI 523–525: "has nearly doubled every year" (p. 523, text layer).
- Los Alamos, the Target Committee, the Teller–Ulam configuration, the Oppenheimer hearing, the Teapot report: paraphrase, documents not read. Feynman's joke: paraphrase.

**X. What the Machine Certifies** (5 December 2026)
- Mathlib v4.34.1 (commit `d13f23b`), the project's own checkout (`lean/.lake/packages/mathlib`), read and searched with `rg`: `IsModularLattice` (`Mathlib/Order/ModularLattice.lean`; submodule instance: `Mathlib/LinearAlgebra/Span/Basic.lean:528`); `Submodule.orthogonal`, `Submodule.inf_orthogonal_eq_bot`, `Submodule.orthogonal_le`, `Submodule.inf_orthogonal` (`Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`); `Submodule.orthogonal_orthogonal`, `Submodule.sup_orthogonal_of_hasOrthogonalProjection` and the orthomodular law, `Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection` (`Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean:36`). Searches for "orthomodular", "ortholattice", "orthocomplemented" and "quantum logic" gave zero hits in `.lean` files. The "Gleason" hits are not the quantum Gleason theorem; "Kochen" and "Specker": zero.
- "admittedly heuristic": BvN36, p. 823, as in Lecture IV.
- Hermann 1935 and Bell 1966: paraphrase only in this lecture. Gleason (1957) and Kochen–Specker (1967): named only, as later and separate results.
- The build: `lean/build_output.txt` (`lake exe cache get`, then `lake build`, 8929 jobs, no warnings; `#print axioms` for 17 main theorems).

### What I could not read

- *Theory of Games and Economic Behavior* (1944): lending copy only.
- *The Computer and the Brain* (1958): archive.org returned 403.
- Hermann 1935 and Seevinck's translation: the links are dead.
- Rédei (ed.), *Selected Letters* (2005).
- The Murray–von Neumann papers on rings of operators.
- The 1932 ergodic papers, the wartime reports, the Richtmyer paper, the Teapot report, the Oppenheimer hearing transcript, the Target Committee minutes.
- Klára's journal and Marina's memoir: known to me only second-hand, so not used.

### The rules

`reference/rules.md` holds the rules these lectures keep. One change: rule 9 said not to quote the *Grundlagen* directly, because I had not read it. Today, 4 December 2026, I fetched and read it and compared its quotations with the page images, so Lecture III quotes it directly. I have noted the change in the rules file as well.
