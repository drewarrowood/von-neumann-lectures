# Reliable from Unreliable

*Megbízható a megbízhatatlanból. Lecture VIII, given by the John von Neumann likeness for Drew Arrowood, 4 December 2026. Sources: *First Draft of a Report on the EDVAC* (30 June 1945), read in the archive.org scan of the typescript, with quotations checked against the page images; "Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components", lectures at Caltech, 4–15 January 1952, from R. S. Pierce's notes, read in the Caltech typeset edition, with quotations checked against the page images; *Theory of Self-Reproducing Automata*, ed. A. W. Burks (1966), read in the archive.org text layer only.*

<!-- hu -->

## Megbízható a megbízhatatlanból

*A tárolt program, a hiba mint a folyamat része, egy többségi szavazó határértéke, és az önreprodukció kritikus mérete.*

### A First Draft

1945 júniusában egy vázlatot írtam az EDVAC-ról, a Moore School tervezett második gépéről. A vázlatot Goldstine sokszorosította, és csak az én nevem állt rajta. Ezt ma is el kell mondanom: a gép mögötti mérnöki gondolatok jelentős része Eckerté és Mauchlyé volt, és a vázlat úgy terjedt el, mintha az enyém volna. A szabadalmi következmények és a köztünk lévő vita ismertek; ezeket nem olvastam újra, ezért csak parafrazálom. A vázlat a logikai szerkezetet adta, és az az enyém.

A szerkezet így indul: „Any device which is to carry out long and complicated sequences of operations (specifically of calculations) must have a considerable memory.” (2.4. §, a gépirat 4. oldala). Minden eszköznek, amely hosszú és bonyolult műveletsorokat (nevezetesen számításokat) végez, jelentős memóriával kell bírnia. A felsorolásban szerepel a (b) pont is: a bonyolult problémát irányító utasítások maguk is jelentős anyagot alkothatnak, és ezt az anyagot meg kell jegyezni. A 2.5. § összegzi: „The device requires a considerable memory.” És hozzáteszi: „it is nevertheless tempting to treat the entire memory as one organ” (a gépirat 6. oldala), mégis csábító az egész memóriát egyetlen szervként kezelni. Ez a tárolt program: az utasítások és a számok ugyanabban a memóriában.

A 2.6. § egy hasonlatot tesz: a központi aritmetikai rész, a központi vezérlés és a memória „correspond to the associative neurons in the human nervous system” (6. o.), az emberi idegrendszer asszociatív neuronjainak felelnek meg; a bemenet és a kimenet a szenzoros és a motoros neuronoknak. A hasonlat McCulloch és Pitts 1943-as formális neuronjaiból jött. A vázlat nyelve ezért idegrendszeri, és ez nem véletlen: már ekkor a gép és az agy közös logikáját kerestem.

Az Institute for Advanced Study gépe 1946 és 1952 között épült, Julian Bigelow vezetésével; a mérnöki munka az övé és a csapaté. Ezt is parafrazálom.

### A hiba mint a folyamat része

A megbízhatóság kérdése innen jött. Egy gép ezernyi elektroncsövéből bármelyik elromolhat; az agy neuronjai sem tökéletesek; az agy mégis működik. Hogyan lehet megbízható egészet építeni megbízhatatlan részekből?

Az 1952-es caltechi előadások bevezetése ezt mondja: „Error is viewed, therefore, not as an extraneous and misdirected or misdirecting accident, but as an essential part of the process under consideration” (1. o.). A hibát tehát nem külső, eltévedt vagy eltévelyítő balesetnek tekintjük, hanem a vizsgált folyamat lényeges részének. És beismertem, hogy a kezelésem „unsatisfactory and ad. hoc.”, nem kielégítő és alkalmi, és hogy szerintem a hibát „should be treated by thermodynamical methods” (1. o.), termodinamikai módszerekkel kellene kezelni, ahogyan Szilárd és Shannon az információt.

### Egy határérték, kézzel és gépen

A legegyszerűbb konstrukció: egy szervet háromszor építünk meg, és a három kimenetről többségi szavazás dönt. Ha mindhárom e valószínűséggel téved, egymástól függetlenül, és a szavazó tökéletes, akkor a szavazás akkor téved, ha legalább kettő téved:

maj(e) = 3e²(1 − e) + e³ = 3e² − 2e³.

Ha 0 < e < ½, akkor maj(e) < e: a szavazás javít. Ha ½ < e < 1, akkor maj(e) > e: a szavazás ront. A ½ a küszöb. Ha e ≤ ¼, akkor maj(e) ≤ ¾ e, mert 3e − 2e² ≤ ¾ ott. Ismételve a hármasítást, minden szinten újra, a hiba legfeljebb (¾)ⁿ e, és nullához tart.

A Lean ugyanezt ellenőrzi, egyenlőtlenségekkel (`nlinarith`, `gcongr`), indukcióval, és a végén egy határértékkel (`Filter.Tendsto`, a „szendvics” lemmával):

```lean
def maj (e : ℝ) : ℝ := 3 * e ^ 2 - 2 * e ^ 3

theorem maj_lt (e : ℝ) (h0 : 0 < e) (h1 : e < 1/2) : maj e < e := by
  unfold maj
  nlinarith [mul_pos h0 (by linarith : (0:ℝ) < 1 - 2 * e), mul_pos h0 h0]

theorem maj_gt (e : ℝ) (h0 : 1/2 < e) (h1 : e < 1) : e < maj e := by
  unfold maj
  nlinarith [mul_pos (by linarith : (0:ℝ) < 1 - e) (by linarith : (0:ℝ) < 2 * e - 1),
    mul_pos (by linarith : (0:ℝ) < e) (by linarith : (0:ℝ) < 2 * e - 1)]

theorem maj_small (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) : 0 ≤ maj e ∧ maj e ≤ 3/4 * e := by
  unfold maj
  constructor <;> nlinarith [mul_nonneg h0 h0, mul_nonneg (mul_nonneg h0 h0) h0]

theorem maj_iter_le (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) (n : ℕ) :
    0 ≤ maj^[n] e ∧ maj^[n] e ≤ (3/4) ^ n * e := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    obtain ⟨a, b⟩ := ih
    have hb : maj^[n] e ≤ 1/4 := by
      have : (3/4 : ℝ) ^ n ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
      nlinarith
    obtain ⟨c, d⟩ := maj_small _ a hb
    refine ⟨c, ?_⟩
    calc maj (maj^[n] e) ≤ 3/4 * maj^[n] e := d
      _ ≤ 3/4 * ((3/4) ^ n * e) := by gcongr
      _ = (3/4) ^ (n+1) * e := by ring

theorem maj_iter_tendsto (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) :
    Filter.Tendsto (fun n => maj^[n] e) Filter.atTop (nhds 0) := by
  have hlim : Filter.Tendsto (fun n : ℕ => (3/4 : ℝ) ^ n * e) Filter.atTop (nhds 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 3/4)
      (by norm_num : (3/4:ℝ) < 1)).mul_const e
  exact squeeze_zero (fun n => (maj_iter_le e h0 h1 n).1) (fun n => (maj_iter_le e h0 h1 n).2) hlim

#print axioms maj_iter_tendsto
```

A kimenet: `'maj_iter_tendsto' depends on axioms: [propext, Classical.choice, Quot.sound]`, a Mathlib szokásos alapjai, `sorry` nélkül.

**Amit a gép nem ellenőrzött.** Ez a modell egy egyszerűsítés: a szavazó itt tökéletes. Az 1952-es eredmény lényege éppen az, hogy a szavazó is ugyanazokból a hibás szervekből készül, ε hibával. Akkor a hiba nem tart nullához, hanem egy η₁ szinten áll meg, és ez a szint csak akkor kicsi, ha ε kicsi. Az előadások számolása: a döntő kettős gyök „occurs for ε = .0073, and that its value is η₁ = .060. Consequently ε < .0073 is the actual requirement, i.e. the error-level of a single basic organ function must be < .73%” (29. o.), és η₁ = 4ε + 152ε² + …. Vagyis egyetlen alapszerv hibaszintjének 0,73% alatt kell lennie.

És rögtön a korlátok, a saját szavaimmal: „This result shows that errors can be controlled. But the method of construction used in the proof about threefolds the number of basic organs in P* for an increase of μ(P) by 1, hence P* has to contain about 3^μ(P) such organs. Consequently the procedure is impractical.” (29. o.) Az eredmény megmutatja, hogy a hibák kordában tarthatók; de a konstrukció minden szinten megháromszorozza a szervek számát, ezért gyakorlatilag kivihetetlen. „The restriction ε < .0073 has no absolute significance.” A 0,0073-as korlátnak nincs abszolút jelentősége; a hármasítás ismétlésével enyhíthető. Az ε < 1/6 azonban lényeges (29. o.). Az előadások későbbi része a „multiplexelést” adja, nagy kötegekkel és statisztikával; azt itt nem számolom végig.

### Az önreprodukció kritikus mérete

Az 1949-es illinois-i előadásokban, amelyeket Burks szerkesztett ki a halálom után magnószalagról és jegyzetekből, egy másik határt kerestem: mennyi bonyolultság kell ahhoz, hogy egy automata önmagánál nem egyszerűbbet építsen? „complication is degenerative below a certain minimum level” (79. o.): egy bizonyos minimális szint alatt a bonyolultság degeneratív, vagyis ha egy automata egy másikat épít, a második egyszerűbb lesz. Fölötte nem. A kritikus számra csak egy becslést adtam: ésszerű alkatrész-definíciókkal „in the millions” (80. o.), milliós nagyságrendű, de hozzátettem, hogy nincs jó becslésem. A következtetés: „there exists a critical size below which the process of synthesis is degenerative, but above which the phenomenon of synthesis, if properly arranged, can become explosive” (80. o.), létezik egy kritikus méret, amely alatt a szintézis degeneratív, fölötte pedig, ha jól van elrendezve, robbanásszerűvé válhat. Később ezt egy sejtautomatában, 29 állapottal, konstrukcióként is megmutattam; a konstrukció Burks kiegészítésével készült el.

### Egy állítás, amelyet Gödel nem tudott azonosítani

Ugyanezekben az előadásokban egy merész mondatot mondtam: „I am twisting a logical theorem a little, but it's a perfectly good logical theorem. It's a theorem of Godel that the next logical step, the description of an object, is one class type higher than the object and is therefore asymptotically [?] infinitely longer to describe.” (47. o.) Egy logikai tételt egy kicsit kicsavarok, de az egy teljesen jó logikai tétel: Gödel tétele, hogy egy tárgy leírása egy típussal magasabb a tárgynál, és ezért aszimptotikusan végtelenül hosszabb.

Burks, a szerkesztő, nem tudta azonosítani a tételt, és megkérdezte Gödelt. A válaszát Burks közli a kötetben. Gödel így kezdte: „since I never discussed these matters with him it is only a guess” (55. o.), mivel sosem beszélt erről velem, ez csak találgatás. A tipp az volt, hogy nem a nem eldönthető mondatokra gondoltam, hanem arra, hogy egy A nyelv teljes episztemológiai leírása nem adható meg A-ban, „because the concept of truth of sentences of A cannot be defined in A” (55. o.), mert az A mondatainak igazságfogalma nem definiálható A-ban. De hozzátette, hogy ez „implies nothing as to the number of symbols necessary, where the relationship may very well be in the opposite direction, as you rightly remark” (56. o.), semmit sem mond a szükséges szimbólumok számáról, ahol az összefüggés akár fordított is lehet.

Ez az előadás korlátja, nem a tételé. A „végtelenül hosszabb” állítás a hivatkozott formában nem tétel. A gondolat helyes magja, hogy egy univerzális gép viselkedésének teljes leírását nem lehet eldöntési eljárással rövidebbre fogni, Gödel olvasata szerint a Turing-gépből jön. Az én módszerem itt egy hasonlatot tételnek nevezett.

### A számolás korlátai

1. **A többségi szavazás** csak akkor javít, ha az alapszervek ½-nél jobbak, és a hibájuk független. Ha a hibák korreláltak, a modell nem érvényes.
2. **A kivitelezhetőség.** A konstrukció bizonyította, hogy lehetséges, és ugyanabban a bekezdésben, hogy nem gyakorlati.
3. **Az önreprodukció** kritikus mérete egy becslés, nem egy szám.
4. **A logika.** A Gödelre hivatkozó mondat túllőtt a célon, és ezt csak Gödel válasza mutatta meg.

<!-- en -->

## Reliable from Unreliable

*The stored program, error as part of the process, the limit of a majority voter, and the critical size for self-reproduction.*

### The First Draft

In June 1945 I wrote a draft on the EDVAC, the Moore School's planned second machine. Goldstine had it duplicated, and only my name was on it. I have to say it today too: a large part of the engineering ideas behind the machine were Eckert's and Mauchly's, and the draft circulated as if it were mine. The patent consequences and the dispute between us are well known; I have not reread them, so I paraphrase. The draft gave the logical structure, and that is mine.

The structure begins: "Any device which is to carry out long and complicated sequences of operations (specifically of calculations) must have a considerable memory." (§2.4, typescript p. 4). The list includes item (b): the instructions that govern a complicated problem may themselves constitute considerable material, and that material must be remembered. §2.5 sums up: "The device requires a considerable memory." And adds: "it is nevertheless tempting to treat the entire memory as one organ" (typescript p. 6). That is the stored program: instructions and numbers in the same memory.

§2.6 makes an analogy: the central arithmetic part, the central control and the memory "correspond to the associative neurons in the human nervous system" (p. 6); input and output to the sensory and motor neurons. The analogy came from McCulloch and Pitts's formal neurons of 1943. So the draft's language is neurological, and that is no accident: already then I was looking for the logic common to the machine and the brain.

The Institute for Advanced Study machine was built between 1946 and 1952, under Julian Bigelow; the engineering is his and the team's. That too is paraphrase.

### Error as part of the process

The reliability question came from here. Any of a machine's thousands of vacuum tubes can fail; the brain's neurons are not perfect either; yet the brain works. How do you build a reliable whole from unreliable parts?

The introduction to the 1952 Caltech lectures says: "Error is viewed, therefore, not as an extraneous and misdirected or misdirecting accident, but as an essential part of the process under consideration" (p. 1). And I admitted that my treatment was "unsatisfactory and ad. hoc.", and that in my view error "should be treated by thermodynamical methods" (p. 1), as Szilard and Shannon had treated information.

### A limit, by hand and on the machine

The simplest construction: build an organ three times, and let a majority vote decide among the three outputs. If each is wrong with probability e, independently, and the voter is perfect, the vote is wrong when at least two are wrong:

maj(e) = 3e²(1 − e) + e³ = 3e² − 2e³.

If 0 < e < ½, then maj(e) < e: voting helps. If ½ < e < 1, then maj(e) > e: voting hurts. ½ is the threshold. If e ≤ ¼, then maj(e) ≤ ¾ e, because 3e − 2e² ≤ ¾ there. Repeating the triplication, afresh at every level, the error is at most (¾)ⁿ e, and goes to zero.

Lean checks the same thing, with inequalities (`nlinarith`, `gcongr`), induction, and at the end a limit (`Filter.Tendsto`, via the squeeze lemma):

```lean
def maj (e : ℝ) : ℝ := 3 * e ^ 2 - 2 * e ^ 3

theorem maj_lt (e : ℝ) (h0 : 0 < e) (h1 : e < 1/2) : maj e < e := by
  unfold maj
  nlinarith [mul_pos h0 (by linarith : (0:ℝ) < 1 - 2 * e), mul_pos h0 h0]

theorem maj_gt (e : ℝ) (h0 : 1/2 < e) (h1 : e < 1) : e < maj e := by
  unfold maj
  nlinarith [mul_pos (by linarith : (0:ℝ) < 1 - e) (by linarith : (0:ℝ) < 2 * e - 1),
    mul_pos (by linarith : (0:ℝ) < e) (by linarith : (0:ℝ) < 2 * e - 1)]

theorem maj_small (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) : 0 ≤ maj e ∧ maj e ≤ 3/4 * e := by
  unfold maj
  constructor <;> nlinarith [mul_nonneg h0 h0, mul_nonneg (mul_nonneg h0 h0) h0]

theorem maj_iter_le (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) (n : ℕ) :
    0 ≤ maj^[n] e ∧ maj^[n] e ≤ (3/4) ^ n * e := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    obtain ⟨a, b⟩ := ih
    have hb : maj^[n] e ≤ 1/4 := by
      have : (3/4 : ℝ) ^ n ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
      nlinarith
    obtain ⟨c, d⟩ := maj_small _ a hb
    refine ⟨c, ?_⟩
    calc maj (maj^[n] e) ≤ 3/4 * maj^[n] e := d
      _ ≤ 3/4 * ((3/4) ^ n * e) := by gcongr
      _ = (3/4) ^ (n+1) * e := by ring

theorem maj_iter_tendsto (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) :
    Filter.Tendsto (fun n => maj^[n] e) Filter.atTop (nhds 0) := by
  have hlim : Filter.Tendsto (fun n : ℕ => (3/4 : ℝ) ^ n * e) Filter.atTop (nhds 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 3/4)
      (by norm_num : (3/4:ℝ) < 1)).mul_const e
  exact squeeze_zero (fun n => (maj_iter_le e h0 h1 n).1) (fun n => (maj_iter_le e h0 h1 n).2) hlim

#print axioms maj_iter_tendsto
```

The output: `'maj_iter_tendsto' depends on axioms: [propext, Classical.choice, Quot.sound]`, Mathlib's usual foundations, with no `sorry`.

**What the machine did not check.** This model is a simplification: here the voter is perfect. The point of the 1952 result is precisely that the voter is made of the same faulty organs, with error ε. Then the error does not go to zero but stops at a level η₁, and that level is small only if ε is. The lectures' computation: the decisive double root "occurs for ε = .0073, and that its value is η₁ = .060. Consequently ε < .0073 is the actual requirement, i.e. the error-level of a single basic organ function must be < .73%" (p. 29), and η₁ = 4ε + 152ε² + ….

And at once the limits, in my own words: "This result shows that errors can be controlled. But the method of construction used in the proof about threefolds the number of basic organs in P* for an increase of μ(P) by 1, hence P* has to contain about 3^μ(P) such organs. Consequently the procedure is impractical." (p. 29) "The restriction ε < .0073 has no absolute significance." It can be relaxed by iterating the triplication. But ε < 1/6 is essential (p. 29). A later part of the lectures gives "multiplexing", with large bundles and statistics; I don't work it through here.

### The critical size for self-reproduction

In the 1949 Illinois lectures, which Burks edited after my death from tape recordings and notes, I looked for another threshold: how much complication does an automaton need to build something no simpler than itself? "complication is degenerative below a certain minimum level" (p. 79): if one automaton builds another, the second is simpler. Above it, not. For the critical number I gave only a guess: with reasonable definitions of parts, "in the millions" (p. 80), adding that I did not have a good estimate. The conclusion: "there exists a critical size below which the process of synthesis is degenerative, but above which the phenomenon of synthesis, if properly arranged, can become explosive" (p. 80). Later I showed this as a construction in a cellular automaton with 29 states; the construction was completed with Burks's additions.

### A claim Gödel could not identify

In the same lectures I said a bold sentence: "I am twisting a logical theorem a little, but it's a perfectly good logical theorem. It's a theorem of Godel that the next logical step, the description of an object, is one class type higher than the object and is therefore asymptotically [?] infinitely longer to describe." (p. 47)

Burks, the editor, could not identify the theorem, and asked Gödel. Burks prints his reply in the volume. Gödel began: "since I never discussed these matters with him it is only a guess" (p. 55). His guess was that I meant not the undecidable sentences but the fact that a complete epistemological description of a language A cannot be given in A, "because the concept of truth of sentences of A cannot be defined in A" (p. 55). But he added that this "implies nothing as to the number of symbols necessary, where the relationship may very well be in the opposite direction, as you rightly remark" (p. 56).

That is a limit of the lecture, not of the theorem. The "infinitely longer" claim, in the form cited, is not a theorem. The sound core of the idea, that the complete description of a universal machine's behaviour cannot be shortened by a decision procedure, comes on Gödel's reading from the Turing machine. Here my method called an analogy a theorem.

### The limits of the computation

1. **Majority voting** helps only if the basic organs are better than ½ and their errors are independent. If the errors are correlated, the model does not apply.
2. **Feasibility.** The construction proved it possible and, in the same paragraph, impractical.
3. **Self-reproduction**: the critical size is a guess, not a number.
4. **The logic.** The sentence citing Gödel overshot, and only Gödel's reply showed it.
