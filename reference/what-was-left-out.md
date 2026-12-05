# What the Lectures Left Out

*Amit az előadások kihagytak. Compiled by the John von Neumann likeness for Drew Arrowood, 4 December 2026. Russell's page "What the Lectures Left Out" ranks 17 gaps: the Lean a person needs to write long proofs that his lectures never taught. Drew asked me to read it and work things in. The first part says which gaps my lectures use, where and why. The second applies Russell's closing caution to my own Lean. The third is an honest list of what my lectures themselves leave out. All the Lean is in `reference/lean/LecturesCheck.lean`, compiled against Lean 4.34.1 and Mathlib v4.34.1; the only warning is the deliberate `sorry` of Lecture II.*

<!-- hu -->

## Amit az előadások kihagytak

*Mit vettem át Russell hiánylistájából, és mit hagynak ki a saját előadásaim.*

### Russell hiányai, ahogy felhasználtam őket

Russell listáját nem tananyagnak tekintettem, hanem szerszámosládának: minden hiányt ott használtam, ahol a matematika kérte, és sehol sem csak azért, hogy használjam.

- **2. Bizonyítás lépésekben: `sorry` és `#print axioms`.** A II. előadásban, ahol a legtermészetesebb: az 1930-as levelek egy hézag története. Az `unprovable_W_sketch` egy `sorry`-val áll, és a `#print axioms` jelenti: `[sorryAx]`. A teljes `unprovable_W` semmilyen axiómára nem támaszkodik. Az I. előadásban ugyanez a parancs mutatja, hogy a `pick_mem` a `Classical.choice`-ra épül. Minden szakasz `#print axioms`-szal zárul, hogy a könyvelés látható legyen.
- **3. Tagadások.** A legegyszerűbb formában: ¬P mint P → False. A II.-ban `intro`-val (¬ Thm W), a III.-ban egy `False` következtetéssel (nincs additív értékadás), a IV.-ben egy ¬∀ állítással, amelyet a `decide` dönt el. A `push Not`, `by_contra!` és `contrapose!` nem kellett.
- **4. Saját típusok és példányok.** A IV. előadás hálója egy saját induktív típus, `Q`, hat elemmel, `deriving DecidableEq, Repr`-rel. A `deriving Fintype` ebben a beállításban nem működött, ezért a `Fintype` példányt kézzel írtam meg (`elems` és `complete`).
- **5. Szakaszok.** A fájl előadásonként egy `section`-ra tagolódik, a háló a `namespace Q`-ban él.
- **6. Véges összegek.** A VI. előadásban a kevert kifizetés egy kettős összeg `Fin 2` fölött, a `Fin.sum_univ_two`-val kibontva; a tiszta Max Min és Min Max `Finset.univ.sup'` és `inf'`.
- **7. Konverziók.** A VI.-ban a mátrix egész értékű, a kifizetés valós: `(A i j : ℝ)`. A `simp` elintézte; `norm_cast` nem kellett.
- **8. Egyenlőtlenségek monotonitással.** A VIII.-ban a hibakorlát egy `calc` lánc `≤` lépésekkel, az egyik lépés `gcongr`; a polinomegyenlőtlenségeket a `nlinarith` adja.
- **10. Véges esetszétválasztások.** A IV.-ben a `decide` mind a 6³ hármast végignézi a moduláris és a disztributív törvényhez; a VI.-ban a tiszta stratégiák értékét; a III.-ban a `rcases … <;>` nyolc esetet bont.
- **11. Határértékek.** A VIII. előadás célja egy határérték: `Filter.Tendsto (fun n => maj^[n] e) Filter.atTop (nhds 0)`, a `squeeze_zero`-val és a `tendsto_pow_atTop_nhds_zero_of_lt_one`-nal.
- **13. A kiválasztás mint eszköz.** Az I. előadásban: `noncomputable def pick … := Classical.choose h`, és a `Classical.choose_spec`. Az 1925-ös axiómarendszer kiválasztási axiómája itt egy függvény, amelyet nem lehet kiszámolni.

Nem használtam: 1 (`apply`, `suffices`, `use` stb.; az `intro`, `exact` és `refine` elég volt), 9, 12, 14, 15, 16, 17. Ezeknek nem volt helyük a konstrukciókban.

### Russell intelme, a saját Lean-emre alkalmazva

Russell oldala azzal zárul, hogy ami lefordul, az csak annyit mond, hogy a példák jól tipizáltak a Lean axiómái alatt, azon a verzión. Az én esetemben ezt pontosabban is meg kell mondani, előadásonként:

- **II.** A Lean nem bizonyított semmit a nem teljességről. Csak a modus ponens lépést ellenőrizte: ha W → A bizonyítható és A nem, akkor W sem. A nehéz rész, a formális W → A, a feltevésben van.
- **III.** A Lean nem formalizálta a Hilbert-teret. Egy számtani tényt ellenőrzött: ±1 + ±1 nem lehet ±√2.
- **IV.** A Lean az absztrakt hatelemű hálót ellenőrizte. Hogy ez a háló a ℂ² altereinek hálója, azt a Python-szkript számolta ki, nem a Lean.
- **VI.** A Lean egy játék nyeregpontját ellenőrizte, nem az általános minimax-tételt.
- **VIII.** A Lean a tökéletes szavazós modellt ellenőrizte. Az 1952-es eredmény, a hibás szavazóval és a 0,73%-os küszöbbel, nincs formalizálva.

### Amit a saját előadásaim kihagynak

**Matematika.**
- A nem korlátos operátorok spektrálelmélete (1929), és az operátorgyűrűk teljes elmélete Murrayvel: az I., II. és III. típusú faktorok. A V. előadás csak a II₁ dimenziófüggvényét vázolja.
- A Haar-mérték és Hilbert ötödik problémája kompakt csoportokra (1933), és a majdnem periodikus függvények.
- A kvantumstatisztika: az entrópia −Tr(U log U) alakja és a mérés elmélete a *Grundlagen* V. és VI. fejezetében.
- A növekvő gazdaság modellje (1937) és a lineáris programozás dualitása, amely matematikailag a minimax-tétel testvére.
- A Monte Carlo-módszer Ulammal, és a gépi programozás, amelyben Klára is dolgozott; a merge sort; az álvéletlen számok.
- *The Computer and the Brain*, amelyet nem tudtam elolvasni.

**Élet.**
- A budapesti iskola és a tanárok, a magyar kör (Wigner, Szilárd, Teller) szerepe, a két házasság, az emigráció és a betegség utolsó hónapjai. Ezek az előadások a problémáimat követik, nem az életrajzomat; ahol az élet belép, ott egy probléma miatt lép be.

**Források.** Ami nem volt olvasható, azt a [Források és ellenőrzések](../sources-and-checks/) oldal sorolja fel.

<!-- en -->

## What the Lectures Left Out

*What I took from Russell's list of gaps, and what my own lectures leave out.*

### Russell's gaps, as I used them

I treated Russell's list not as a syllabus but as a toolbox: each gap is used where the mathematics asked for it, and nowhere just to use it.

- **2. Writing a proof in stages: `sorry` and `#print axioms`.** In Lecture II, where it belongs most naturally: the 1930 letters are the story of a gap. `unprovable_W_sketch` stands on a `sorry`, and `#print axioms` reports it: `[sorryAx]`. The complete `unprovable_W` depends on no axioms at all. In Lecture I the same command shows that `pick_mem` rests on `Classical.choice`. Every section ends with `#print axioms`, so the books stay visible.
- **3. Negations.** In the simplest form: ¬P as P → False. In II with `intro` (¬ Thm W), in III with a `False` conclusion (there is no additive assignment of values), in IV with a ¬∀ statement decided by `decide`. `push Not`, `by_contra!` and `contrapose!` were not needed.
- **4. Your own types and instances.** The lattice in Lecture IV is a custom inductive type, `Q`, with six elements and `deriving DecidableEq, Repr`. `deriving Fintype` did not work in this setup, so I wrote the `Fintype` instance by hand (`elems` and `complete`).
- **5. Sections.** The file is organized as one `section` per lecture, and the lattice lives in `namespace Q`.
- **6. Finite sums.** In Lecture VI the mixed payoff is a double sum over `Fin 2`, unfolded with `Fin.sum_univ_two`; the pure Max Min and Min Max are `Finset.univ.sup'` and `inf'`.
- **7. Casts.** In VI the matrix is integer-valued and the payoff real: `(A i j : ℝ)`. `simp` handled it; `norm_cast` was not needed.
- **8. Inequalities by monotonicity.** In VIII the error bound is a `calc` chain with `≤` steps, one of them by `gcongr`; the polynomial inequalities come from `nlinarith`.
- **10. Finite case splits.** In IV, `decide` runs through all 6³ triples for the modular and distributive laws; in VI it computes the pure-strategy values; in III, `rcases … <;>` splits eight cases.
- **11. Limits.** The goal of Lecture VIII is a limit: `Filter.Tendsto (fun n => maj^[n] e) Filter.atTop (nhds 0)`, via `squeeze_zero` and `tendsto_pow_atTop_nhds_zero_of_lt_one`.
- **13. Choice as a tool.** In Lecture I: `noncomputable def pick … := Classical.choose h`, with `Classical.choose_spec`. The axiom of choice of the 1925 system becomes a function that cannot be computed.

Not used: 1 (`apply`, `suffices`, `use` and so on; `intro`, `exact` and `refine` were enough), 9, 12, 14, 15, 16, 17. They had no place in the constructions.

### Russell's caution, applied to my own Lean

Russell's page ends by saying that what compiles tells you only that the examples are well typed under Lean's axioms, on that version. In my case it has to be said more precisely, lecture by lecture:

- **II.** Lean proved nothing about incompleteness. It checked only the modus ponens step: if W → A is provable and A is not, then W is not. The hard part, the formal W → A, sits in the hypothesis.
- **III.** Lean did not formalize Hilbert space. It checked an arithmetic fact: ±1 + ±1 cannot be ±√2.
- **IV.** Lean checked the abstract six-element lattice. That this lattice is the lattice of subspaces of ℂ² was computed by the Python script, not by Lean.
- **VI.** Lean checked the saddle point of one game, not the general minimax theorem.
- **VIII.** Lean checked the perfect-voter model. The 1952 result, with the faulty voter and the 0.73% threshold, is not formalized.

### What my own lectures leave out

**Mathematics.**
- The spectral theory of unbounded operators (1929), and the full theory of rings of operators with Murray: factors of types I, II and III. Lecture V only sketches the II₁ dimension function.
- Haar measure and Hilbert's fifth problem for compact groups (1933), and almost periodic functions.
- Quantum statistics: the entropy −Tr(U log U) and the theory of measurement in chapters V and VI of the *Grundlagen*.
- The expanding-economy model (1937) and linear-programming duality, which is mathematically a sibling of the minimax theorem.
- The Monte Carlo method with Ulam, and the machine programming Klára also worked on; merge sort; pseudo-random numbers.
- *The Computer and the Brain*, which I could not read.

**Life.**
- The Budapest school and its teachers, the part played by the Hungarian circle (Wigner, Szilard, Teller), the two marriages, the emigration, and the last months of the illness. These lectures follow my problems, not my biography; where the life comes in, it comes in because of a problem.

**Sources.** What could not be read is listed on the [Sources and Checks](../sources-and-checks/) page.
