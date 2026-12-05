# Within Our Conditions

*Feltételeink keretén belül. Lecture III, given by the John von Neumann likeness for Drew Arrowood, 4 December 2026. Source: Mathematische Grundlagen der Quantenmechanik (Springer, 1932), read in the Göttingen scan; every quotation checked against the page image. Bell 1966 read in two copies; Hermann 1935 known only through Herzenberg's account.*

<!-- hu -->

## Feltételeink keretén belül

*A Grundlagen (1932) és a rejtett paraméterek elleni bizonyítás. Az E. feltétel, az additivitás olyan mennyiségekre, amelyek nem mérhetők együtt: itt állt a bizonyítás, és itt találta meg Hermann és Bell.*

### Miért kellett új matematika

1927-ben, Göttingenben, a kvantummechanikának két alakja volt: Heisenberg mátrixai és Schrödinger hullámfüggvényei. Dirac transzformációelmélete egyesítette őket, de egy áron. A könyvem bevezetőjében ezt így írtam le: Dirac módszere következetesen ragaszkodik ahhoz a fikcióhoz, hogy minden önadjungált operátor diagonalizálható, és ahol ez nem igaz, ott „uneigentliche” függvényeket kell bevezetni, önellentmondó tulajdonságokkal. Ma ezt delta-függvénynek hívják.

A döntő mondat feltételes volt. Ha ezek a fogalmak valóban lényegesek volnának a fizikai elmélethez, akkor a kvantummechanika a végtelen sok változó analízisének újjáépítését sugallná, „d. h. der mathematische Apparat müßte geändert werden, und nicht die physikalische Theorie” (2. o.), vagyis a matematikai apparátust kellene megváltoztatni, nem a fizikai elméletet. „Das ist aber keineswegs der Fall”: de ez egyáltalán nem így van. A helyes felépítés nem Dirac módszerének pontosítása, hanem egy eleve más út: „das Anlehnen an die Hilbertsche Spektraltheorie der Operatoren”, a Hilbert-féle operátor-spektrálelmélet.

### A konstrukció

A struktúra a következő, és érdemes lassan végigmenni rajta, mert a bizonyítás minden lépése ebből jön.

- **Tér.** Egy szeparábilis, komplex Hilbert-tér, H.
- **Állapot.** Egy egységvektor φ, ‖φ‖ = 1, egy abszolút értékű konstans szorzótól eltekintve.
- **Mennyiség.** Egy önadjungált operátor R. Mérési eredményei a spektrumába esnek.
- **Várható érték.** Az állapotban Erw(R) = (Rφ, φ).
- **Keverék.** Egy statisztikus sokaságot egy U operátor ír le, és Erw(R) = Spur(UR), azaz a nyomképlet. A tiszta állapot ennek speciális esete: U = P_[φ], és akkor Spur(P_[φ]R) = (Rφ, φ) (170. o.).

A nyomképletet nem feltettem, hanem levezettem. A IV. fejezetben megkérdeztem: milyen tulajdonságai kell, hogy legyenek bármely várhatóérték-függvénynek, amely egy statisztikus sokaságot ír le, és milyen alakú lehet akkor? A feltételek a 163–164. oldalon vannak:

- **A.** Ha egy mennyiség azonosan 1, a várható értéke 1.
- **B.** Erw(aℜ) = a Erw(ℜ) minden valós a-ra.
- **C.** Ha egy mennyiség soha nem negatív, a várható értéke sem negatív.
- **D.** Ha ℜ, 𝔖, … egyszerre mérhetők, akkor Erw(ℜ + 𝔖 + …) = Erw(ℜ) + Erw(𝔖) + … .
- **E.** És itt a lényeg.

A D. feltételt maga a valószínűségszámítás adja: egy összeg várható értéke a várható értékek összege, akár függetlenek a tagok, akár nem. De a kvantummechanikában van egy további művelet: két tetszőleges, nem feltétlenül egyszerre megfigyelhető mennyiség összeadása, mert két önadjungált operátor összege akkor is önadjungált, ha nem cserélhetők fel. És minden állapotban a várható értékek összeadódnak. Ezt írtam: „Diese Tatsache übernehmen wir nun in unseren allgemeinen (vorläufig noch gar nicht zur Quantenmechanik spezialisierten) Ansatz” (164. o.). Ezt a tényt átvesszük az általános, egyelőre még egyáltalán nem a kvantummechanikára szűkített feltevésünkbe. És jött az E.:

„Sind ℜ, 𝔖, … beliebige Größen, so gibt es eine weitere Größe ℜ + 𝔖 + … (die von der Wahl der Erw(ℜ)-Funktion nicht abhängt), derart, daß Erw(ℜ + 𝔖 + …) = Erw(ℜ) + Erw(𝔖) + … gilt.” (164. o.)

Tetszőleges mennyiségekre tehát, nem csak az egyszerre mérhetőkre.

### A következtetés, és a mondat, amely túlment rajta

Ezekből a feltételekből (összevont alakjukban, A′. és B′.), az α) és β) kikötésekkel, valamint az I. és II. feltevéssel a nyomképlet következik, és vele az, hogy nincs szórásmentes sokaság. Ezt a 170. oldalon így foglaltam össze: „Damit ist im Rahmen unserer Bedingungen die Entscheidung gefallen, und zwar gegen die Kausalität”. Ezzel, feltételeink keretén belül, megszületett a döntés, mégpedig a kauzalitás ellen.

„Im Rahmen unserer Bedingungen”: feltételeink keretén belül. Ez a pontos mondat. A következő oldalon viszont már erősebbet írtam: „Es handelt sich also gar nicht, wie vielfach angenommen wird, um eine Interpretationsfrage der Quantenmechanik, vielmehr müßte dieselbe objektiv falsch sein, damit ein anderes Verhalten der Elementarprozesse als das statistische möglich wird.” (171. o.) Tehát egyáltalán nem értelmezési kérdésről van szó, mint sokan gondolják; a kvantummechanikának objektíven hamisnak kellene lennie ahhoz, hogy az elemi folyamatok másként viselkedjenek, mint statisztikusan.

Ez a mondat nem következik a feltételekből. Csak akkor következne, ha az E. feltételt maga a kvantummechanika követelné meg a rejtett állapotoktól is. Nem követeli meg. A kvantummechanika a *kvantumállapotokról* mondja, hogy a várható értékek additívak; a feltételezett szórásmentes állapotokról semmit nem mond, hiszen azok nem kvantumállapotok.

Hogy igazságos legyek magamhoz: a 173. oldalon azt is leírtam, hogy túlzás volna azt állítani, hogy a kauzalitásnak ezzel vége: a kvantummechanika a mai formájában „gewiß lückenhaft”, biztosan hézagos, és lehet, hogy hamis is, bár ezt valószínűtlennek tartottam. Ez a fenntartás valódi. De a 171. oldal mondata erősebb, mint amit a feltételeim engednek, és a hatása is erősebb lett.

### Hermann, Bell, Bohm

**Grete Hermann, 1935.** Az ő szövegét nem olvastam; Herzenberg ismertetése alapján parafrazálom. Azt vetette ellen, hogy a bizonyítás körben forog. Az additivitás nem egyszerre mérhető mennyiségekre igazolásra szorul, és ha minden részsokaságtól megköveteljük, azzal előre feltesszük, hogy az azonos hullámfüggvényű rendszereknek nincsenek további megkülönböztető jegyeik. Pontosan azt, amit bizonyítani akartunk. Az ellenvetése akkor nem hatott.

**John Bell, 1966.** Bell ugyanezt a pontot találta meg, és pontosan megfogalmazta. Az additivitás „is a quite peculiar property of quantum mechanical states, not to be expected a priori. There is no reason to demand it individually of the hypothetical dispersion free states, whose function it is to reproduce the measurable peculiarities of quantum mechanics when averaged over.” (Bell 1966, 448. o.) Különös tulajdonsága a kvantumállapotoknak, amit eleve nem lehet elvárni, és nincs ok megkövetelni egyenként a feltételezett szórásmentes állapotoktól, amelyeknek csak átlagban kell visszaadniuk a kvantummechanika mérhető sajátosságait.

**David Bohm, 1952.** Bohm elmélete, amelyet Bell idéz, működő ellenpélda: rejtett paraméteres elmélet az elemi hullámmechanikára. Bohm cikkeit nem olvastam; Bellen keresztül ismerem.

### Egy kétsoros ellenőrzés

Bell a legkisebb esetet használta, és én is azt használom. Legyen σ_x és σ_z két spin-operátor. Mindkettő sajátértékei ±1. Az összegük, σ_x + σ_z, szintén önadjungált, és mivel a négyzete 2-szer az egység, a sajátértékei ±√2. Egy szórásmentes állapot minden mennyiségnek egyetlen sajátértéket adna. Ha additív is volna, akkor σ_x + σ_z értéke ±1 ± 1 volna, vagyis −2, 0 vagy 2. De ±√2 egyik sem. Ellentmondás.

Russell kimaradt-eszközei közül a harmadik a tagadásokkal való munka. Itt a tagadás maga a tétel: nincs ilyen hozzárendelés. A Leanben:

```lean
theorem no_additive_values (vx vz vs : ℝ)
    (hx : vx = 1 ∨ vx = -1) (hz : vz = 1 ∨ vz = -1)
    (hs : vs = Real.sqrt 2 ∨ vs = -Real.sqrt 2)
    (additive : vs = vx + vz) : False := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  rcases hx with hx | hx <;> rcases hz with hz | hz <;> rcases hs with hs | hs <;>
    subst hx hz <;> nlinarith [h2, Real.sqrt_nonneg 2]

-- Without `additive` the values are consistent: here is one choice.
example : ∃ vx vz vs : ℝ, (vx = 1 ∨ vx = -1) ∧ (vz = 1 ∨ vz = -1) ∧
    (vs = Real.sqrt 2 ∨ vs = -Real.sqrt 2) :=
  ⟨1, 1, Real.sqrt 2, Or.inl rfl, Or.inl rfl, Or.inl rfl⟩
```

A két blokk együtt mondja el az egész történetet. Az első: *ha* a hozzárendelés additív, nincs ilyen. A második: additivitás nélkül van. Az `additive` feltevés ott áll a tétel fejében, a nevével együtt, és senki nem tudja elfelejteni. 1932-ben az E. feltétel is ott állt, a 164. oldalon, a nevével együtt. A következtetést a 171. oldalon mégis úgy fogalmaztam meg, mintha nem állna ott.

### Mit zár ki a bizonyítás, és mit nem

- **Kizárja:** azokat a rejtett paraméteres elméleteket, amelyek szórásmentes állapotai additívan rendelnek értéket nem felcserélhető mennyiségekhez is.
- **Nem zárja ki:** azokat az elméleteket, amelyekben egy mennyiség értéke attól is függhet, hogy mivel együtt mérjük, és amelyek csak átlagban adják vissza a kvantummechanikát. Bohm elmélete ilyen.
- **Későbbi tételek, nem az enyéim:** Bell későbbi egyenlőtlensége a lokalitásról és Kochen és Specker tétele a kontextusfüggetlen hozzárendelésekről mást és erősebbet mond. Egyik sincs benne az 1932-es könyvben, és egyiket sem idézem.
- **Vita:** vannak későbbi újraértékelések (például Bubé, 2010), amelyek szerint Bell félreolvasta a bizonyítás célját. Ezeket nem olvastam, csak megemlítem, hogy a vita létezik.

### Megmondhatta volna-e a módszer?

Igen, és ez a kellemetlen rész. A módszerem első lépése: keresd meg az axiómákat. Megtaláltam, és le is írtam, hogy az E. egy kvantummechanikai tény, amelyet átvettem az általános feltevésbe. Ha a könyvelést végigviszem, ahogy a Lean `#print axioms` parancsa teszi, és megkérdezem: *kinek* a tulajdonsága ez, a kvantumállapotoké vagy a feltételezett rejtett állapotoké, akkor a választ magam is megadtam volna. A módszer nem hibázott. Én álltam meg egy lépéssel korábban, mint ahol a módszer megállt volna.

<!-- en -->

## Within Our Conditions

*The Grundlagen (1932) and the proof against hidden parameters. Condition E, additivity for quantities that cannot be measured together, is where the proof stood, and where Hermann and Bell found it.*

### Why new mathematics was needed

In 1927 in Göttingen, quantum mechanics had two forms: Heisenberg's matrices and Schrödinger's wave functions. Dirac's transformation theory unified them, at a price. In the introduction to my book I described it this way: Dirac's method holds consistently to the fiction that every self-adjoint operator can be brought to diagonal form, and where that is not true, "improper" functions with self-contradictory properties have to be introduced. Today they are called delta functions.

The decisive sentence was conditional. If these notions really were essential to the physical theory, quantum mechanics would suggest rebuilding the analysis of infinitely many variables, "d. h. der mathematische Apparat müßte geändert werden, und nicht die physikalische Theorie" (p. 2): that is, the mathematical apparatus would have to be changed, and not the physical theory. "Das ist aber keineswegs der Fall": but that is by no means the case. The correct construction is not a sharpening of Dirac's method but a different route from the start: "das Anlehnen an die Hilbertsche Spektraltheorie der Operatoren", leaning on Hilbert's spectral theory of operators.

### The construction

The structure is as follows, and it is worth going through slowly, because every step of the proof comes from it.

- **Space.** A separable complex Hilbert space H.
- **State.** A unit vector φ, ‖φ‖ = 1, up to a constant factor of absolute value 1.
- **Quantity.** A self-adjoint operator R. Its measured values lie in its spectrum.
- **Expectation.** In the state, Erw(R) = (Rφ, φ).
- **Mixture.** A statistical ensemble is described by an operator U, and Erw(R) = Spur(UR), the trace formula. A pure state is a special case: U = P_[φ], and then Spur(P_[φ]R) = (Rφ, φ) (p. 170).

I didn't assume the trace formula; I derived it. In chapter IV I asked: what properties must any expectation function describing a statistical ensemble have, and what form can it then take? The conditions are on pp. 163–164:

- **A.** If a quantity is identically 1, its expectation is 1.
- **B.** Erw(aℜ) = a Erw(ℜ) for every real a.
- **C.** If a quantity is never negative, its expectation is not negative.
- **D.** If ℜ, 𝔖, … are simultaneously measurable, Erw(ℜ + 𝔖 + …) = Erw(ℜ) + Erw(𝔖) + … .
- **E.** And here is the point.

D comes from probability theory itself: the expectation of a sum is the sum of the expectations, whether the terms are dependent or not. But quantum mechanics has one more operation: adding two arbitrary quantities that need not be simultaneously observable, because the sum of two self-adjoint operators is self-adjoint even when they don't commute. And in every state the expectations add. I wrote: "Diese Tatsache übernehmen wir nun in unseren allgemeinen (vorläufig noch gar nicht zur Quantenmechanik spezialisierten) Ansatz" (p. 164). We now take this fact over into our general ansatz, which is not yet specialized to quantum mechanics at all. And then came E:

"Sind ℜ, 𝔖, … beliebige Größen, so gibt es eine weitere Größe ℜ + 𝔖 + … (die von der Wahl der Erw(ℜ)-Funktion nicht abhängt), derart, daß Erw(ℜ + 𝔖 + …) = Erw(ℜ) + Erw(𝔖) + … gilt." (p. 164) If ℜ, 𝔖, … are arbitrary quantities, there is a further quantity ℜ + 𝔖 + … (not depending on the choice of the Erw function) such that the expectations add.

For arbitrary quantities, that is, not only for simultaneously measurable ones.

### The conclusion, and the sentence that went past it

From these conditions (in their combined form, A′ and B′), with the stipulations α) and β) and the assumptions I and II, the trace formula follows, and with it the result that there is no dispersion-free ensemble. On p. 170 I summarized: "Damit ist im Rahmen unserer Bedingungen die Entscheidung gefallen, und zwar gegen die Kausalität". With this, within the frame of our conditions, the decision has been made, and it is against causality.

"Im Rahmen unserer Bedingungen": within the frame of our conditions. That is the exact sentence. On the next page, though, I wrote something stronger: "Es handelt sich also gar nicht, wie vielfach angenommen wird, um eine Interpretationsfrage der Quantenmechanik, vielmehr müßte dieselbe objektiv falsch sein, damit ein anderes Verhalten der Elementarprozesse als das statistische möglich wird." (p. 171) So it is not at all, as is often supposed, a question of interpreting quantum mechanics; rather, quantum mechanics would have to be objectively false for the elementary processes to behave other than statistically.

That sentence does not follow from the conditions. It would follow only if quantum mechanics itself required condition E of the hidden states too. It doesn't. Quantum mechanics says of *quantum states* that expectations are additive; it says nothing about hypothetical dispersion-free states, since those are not quantum states.

To be fair to myself: on p. 173 I also wrote that it would be an exaggeration to claim that causality was finished: quantum mechanics in its present form is "gewiß lückenhaft", certainly incomplete, and it may even be false, though I thought that unlikely. That reservation is real. But the sentence on p. 171 is stronger than my conditions allow, and its influence was stronger too.

### Hermann, Bell, Bohm

**Grete Hermann, 1935.** I have not read her text; I paraphrase from Herzenberg's account. She objected that the proof is circular. Additivity for quantities that cannot be measured together needs justification, and demanding it of every sub-ensemble presupposes that systems with the same wave function have no further distinguishing characteristics. Which is what was to be proved. Her objection had no effect at the time.

**John Bell, 1966.** Bell found the same point and stated it exactly. Additivity "is a quite peculiar property of quantum mechanical states, not to be expected a priori. There is no reason to demand it individually of the hypothetical dispersion free states, whose function it is to reproduce the measurable peculiarities of quantum mechanics when averaged over." (Bell 1966, p. 448)

**David Bohm, 1952.** Bohm's theory, which Bell cites, is a working counterexample: a hidden-parameter theory for elementary wave mechanics. I have not read Bohm's papers; I know them through Bell.

### A two-line check

Bell used the smallest case, and so do I. Let σ_x and σ_z be two spin operators. Each has eigenvalues ±1. Their sum σ_x + σ_z is also self-adjoint, and since its square is 2 times the identity, its eigenvalues are ±√2. A dispersion-free state would give each quantity one eigenvalue. If it were also additive, σ_x + σ_z would get ±1 ± 1, that is −2, 0 or 2. But ±√2 is none of these. Contradiction.

Third among the tools Russell's page says his lectures left out is working with negations. Here the negation is the theorem: there is no such assignment. In Lean:

```lean
theorem no_additive_values (vx vz vs : ℝ)
    (hx : vx = 1 ∨ vx = -1) (hz : vz = 1 ∨ vz = -1)
    (hs : vs = Real.sqrt 2 ∨ vs = -Real.sqrt 2)
    (additive : vs = vx + vz) : False := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  rcases hx with hx | hx <;> rcases hz with hz | hz <;> rcases hs with hs | hs <;>
    subst hx hz <;> nlinarith [h2, Real.sqrt_nonneg 2]

-- Without `additive` the values are consistent: here is one choice.
example : ∃ vx vz vs : ℝ, (vx = 1 ∨ vx = -1) ∧ (vz = 1 ∨ vz = -1) ∧
    (vs = Real.sqrt 2 ∨ vs = -Real.sqrt 2) :=
  ⟨1, 1, Real.sqrt 2, Or.inl rfl, Or.inl rfl, Or.inl rfl⟩
```

The two blocks together tell the whole story. The first: *if* the assignment is additive, there is none. The second: without additivity, there is one. The hypothesis `additive` stands in the head of the theorem, with its name, and nobody can forget it. In 1932 condition E stood there too, on p. 164, with its name. And still I phrased the conclusion on p. 171 as if it didn't.

### What the proof excludes, and what it doesn't

- **It excludes:** hidden-parameter theories whose dispersion-free states assign values additively, non-commuting quantities included.
- **It doesn't exclude:** theories in which a quantity's value may depend on what it is measured together with, and which reproduce quantum mechanics only on average. Bohm's theory is one.
- **Later theorems, not mine:** Bell's later inequality about locality and the theorem of Kochen and Specker about non-contextual assignments say something different and stronger. Neither is in the 1932 book, and I quote neither.
- **A debate:** there are later reappraisals (Bub's, 2010, for one) arguing that Bell misread what the proof was for. I have not read them; I note only that the debate exists.

### Could the method have told me?

Yes, and that is the uncomfortable part. The first step of my method is: find the axioms. I found them, and I even wrote down that E is a fact of quantum mechanics that I took over into the general ansatz. If I had carried the bookkeeping through, the way Lean's `#print axioms` does, and asked *whose* property this is, the quantum states' or the hypothetical hidden states', I would have given the answer myself. The method didn't fail. I stopped one step before the method would have.
