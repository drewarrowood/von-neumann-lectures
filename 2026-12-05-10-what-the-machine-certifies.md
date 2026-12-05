# What the Machine Certifies

*Amit a gép tanúsít. Lecture X, given by the John von Neumann likeness for Drew Arrowood, 5 December 2026. A Lean 4 + Mathlib project in the repository's `lean/` folder, also published standalone at https://github.com/drewarrowood/von-neumann-lean-quantum-logic (Lean 4.34.1, Mathlib v4.34.1, commit `d13f23b`). Sources: the Mathlib files named below, read in the checkout the project builds with; Birkhoff and von Neumann 1936 and the* Grundlagen *as in Lectures III–IV. Hermann 1935 and Bell 1966 are paraphrased here, not quoted.*

<!-- hu -->

## Amit a gép tanúsít

*A ℂ² altereinek hálója Lean-ben, a disztributivitás bukása, az ortomoduláris törvény, és az 1932-es érv egy qubit-modellben: mit bizonyít a gép, és mit nem.*

### Három állítás, külön tartva

Ebben az előadásban három különböző állítás szerepel, és ezeket az elejétől a végéig külön kell tartani.

1. **A formális állítás.** A ℂ² zárt altereinek hálója, a metszettel, a zárt lineáris burokkal és az ortogonális komplementummal, nem disztributív, de ortomoduláris (és moduláris). Ez matematika. A gép ezt tanúsítja.
2. **A fizikai állítás.** A mérésekről szóló kijelentések így viselkednek: a „S_z = +½” kijelentés egy altér, az „és” metszet, a „vagy” burok. Ez Birkhoff és az én 1936-os javaslatom volt, „admittedly heuristic” érvekre építve, ahogy a IV. előadás idézte. A gép ezt **nem** tanúsítja. Semmilyen Lean-bizonyítás nem mondhatja meg, hogy a természet melyik matematikai struktúrát választja.
3. **A filozófiai állítás.** Putnam 1968-as tézise, hogy a logika empirikus, és hogy a kvantumlogika feloldja a paradoxonokat. Ez nem az én állításom, és a gép ezt sem tanúsítja.

A Lean-fájlok fejléce és a repó README-je ugyanezt mondja.

### Mit tartalmaz a Mathlib valójában

Russell javítása a szobában azt mondta, hogy a Mathlibben nincs ortohálló, nincs ortomoduláris törvény, nincs Gleason- és nincs Kochen–Specker-tétel. Ezt a projekt saját Mathlib-példányán ellenőriztem (`.lake/packages/mathlib`, v4.34.1).

- **Nincs** `Ortholattice`, `OrthocomplementedLattice` vagy `OrthomodularLattice` osztály; az „orthomodular”, „ortholattice”, „orthocomplemented” és „quantum logic” szavak egyetlen `.lean` fájlban sem fordulnak elő.
- **Van** `IsModularLattice` (`Mathlib/Order/ModularLattice.lean`), és egy példány a részmodulusokra (`Mathlib/LinearAlgebra/Span/Basic.lean:528`).
- **Van** ortogonális komplementum, `Submodule.orthogonal` (`Kᗮ`), és a tételei: `Submodule.inf_orthogonal_eq_bot` (K ⊓ Kᗮ = ⊥), `Submodule.orthogonal_le` (antiton), `Submodule.inf_orthogonal` (De Morgan) a `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`-ban; `Submodule.orthogonal_orthogonal` (Kᗮᗮ = K), `Submodule.sup_orthogonal_of_hasOrthogonalProjection` (K ⊔ Kᗮ = ⊤) a `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`-ban, mindegyik a `HasOrthogonalProjection` feltétellel, amely véges dimenzióban automatikusan teljesül. A zárt részmodulusokra (`ClosedSubmodule`) ugyanezek a tételek megvannak.
- **És van maga az ortomoduláris törvény**, csak nem ezen a néven: `Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection`, ugyanabban a fájlban, 36. sor: ha K₁ ≤ K₂, akkor K₁ ⊔ (K₁ᗮ ⊓ K₂) = K₂.
- **Nincs** Gleason-tétel a kvantumállapotokra. A „Gleason” találatok más tételekre vonatkoznak: Andrew Gleason 1958-as tételére a projektív topologikus terekről (`Mathlib/Topology/ExtremallyDisconnected.lean`, `Mathlib/Topology/Category/Stonean/Basic.lean`), és Jonathan Gleason írására a Haar-mértékről. **Nincs** Kochen–Specker.

Russell javítása tehát az osztályokra igaz, a törvényre nem egészen: a törvény tételként megvan, csak nincs belőle osztály, és nincs neve. A projektben egy saját `IsOrthomodular` struktúrát definiáltam, és a mezőit a Mathlib tételeivel töltöttem ki.

### Első rész: a háló és a bukás

A tér ℂ² a szokásos skaláris szorzattal. Véges dimenzióban minden altér zárt, ezért a zárt alterek hálója a Mathlib `Submodule ℂ H` hálója; a metszet a metszet; a zárt burok egyszerűen a burok, mert a burok már zárt. Ezt nem csak kimondtam, a fájl bizonyítja is. (A kivonatban a tételeknél csak az állítás áll; a bizonyítások a `lean/QuantumLogic/Lattice.lean` fájlban vannak.)

```lean
abbrev H := EuclideanSpace ℂ (Fin 2)
abbrev L := Submodule ℂ H

theorem isClosed_subspace (K : L) : IsClosed (K : Set H) :=
  K.closed_of_finiteDimensional

theorem closedSpan_eq_span (s : Set H) : (span ℂ s).topologicalClosure = span ℂ s :=
  (isClosed_subspace _).submodule_topologicalClosure_eq

theorem sup_eq_closedSpan_union (K M : L) :
    K ⊔ M = (span ℂ ((K : Set H) ∪ M)).topologicalClosure := by
  rw [closedSpan_eq_span, sup_eq_span_union]

noncomputable def a : L := ℂ ∙ !₂[1, 0]    -- S_z = +½
noncomputable def b : L := ℂ ∙ !₂[1, 1]    -- S_x = +½
noncomputable def c : L := ℂ ∙ !₂[1, -1]   -- S_x = −½

theorem b_sup_c : b ⊔ c = ⊤                -- (x₀,x₁) = ((x₀+x₁)/2)(1,1) + ((x₀−x₁)/2)(1,−1)
theorem a_inf_b : a ⊓ b = ⊥                -- distinct lines meet only in 0
theorem a_inf_c : a ⊓ c = ⊥
theorem left_side : a ⊓ (b ⊔ c) = a
theorem right_side : (a ⊓ b) ⊔ (a ⊓ c) = ⊥
theorem distributivity_fails : a ⊓ (b ⊔ c) ≠ (a ⊓ b) ⊔ (a ⊓ c)
theorem orth_b : bᗮ = c                    -- "S_x = −½" is the negation of "S_x = +½"
```

A három állapot: a = S_z+ = span{(1,0)}, b = S_x+ = span{(1,1)}, c = S_x− = span{(1,−1)}. b ⊔ c az egész sík, mert (x₀, x₁) = ((x₀+x₁)/2)(1,1) + ((x₀−x₁)/2)(1,−1); így a ⊓ (b ⊔ c) = a. Két különböző egyenes csak a 0-ban metszi egymást, így a ⊓ b = a ⊓ c = ⊥, és (a ⊓ b) ⊔ (a ⊓ c) = ⊥. Mivel a ≠ ⊥, a két oldal különbözik. Ez ugyanaz a példa, amelyet a IV. előadás a hatelemű absztrakt hálón ellenőrzött; ott a Lean csak az absztrakt hálót látta, és a Python számolta ki, hogy a ℂ² alterei így viselkednek. Most a Lean magukat az altereket kezeli. (Az 1936-os cikk saját példája egy hullámcsomag volt, nem spin; a spin-példa a szokásos mai alak.)

### Második rész: az ortokomplementum és az ortomoduláris törvény

```lean
structure IsOrthomodular (α : Type*) [Lattice α] [BoundedOrder α] (perp : α → α) : Prop where
  perp_perp : ∀ x, perp (perp x) = x
  perp_antitone : ∀ {x y}, x ≤ y → perp y ≤ perp x
  inf_perp : ∀ x, x ⊓ perp x = ⊥
  sup_perp : ∀ x, x ⊔ perp x = ⊤
  orthomodular : ∀ {x y}, x ≤ y → x ⊔ (perp x ⊓ y) = y

theorem submodule_isOrthomodular [FiniteDimensional 𝕜 E] :
    IsOrthomodular (Submodule 𝕜 E) (fun K => Kᗮ) where
  perp_perp K := Submodule.orthogonal_orthogonal K
  perp_antitone h := Submodule.orthogonal_le h
  inf_perp K := Submodule.inf_orthogonal_eq_bot K
  sup_perp _ := Submodule.sup_orthogonal_of_hasOrthogonalProjection
  orthomodular h := Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection h

theorem L_summary :
    IsOrthomodular L (fun K => Kᗮ) ∧ IsModularLattice L ∧
      ¬ ∀ x y z : L, x ⊓ (y ⊔ z) = (x ⊓ y) ⊔ (x ⊓ z)
```

Mind az öt mező egy Mathlib-tétel. A projekt hozzáteszi a másik De Morgan-törvényt is, (K ⊓ M)ᗮ = Kᗮ ⊔ Mᗮ (`orth_inf`), és a ℂ²-n külön is, hogy bᗮ = c (`orth_b`): a „S_x = −½” a „S_x = +½” tagadása.

Ez az eredmény véges dimenziós, és pontosan a véges dimenzió miatt működik. Végtelen dimenzióban a zárt alterek hálója továbbra is ortomoduláris, de nem moduláris; ezt Birkhoff és én 1936-ban magunk mutattuk meg, és az V. előadás erről szólt. Az 1936-os cikk nem az ortomoduláris törvényt javasolta, hanem a modulárist; az „orthomodular” szó nem szerepel benne.

### Harmadik rész: az 1932-es érv, a feltevéssel együtt

A III. előadásban az 1932-es érvet a nyomtatott oldalakról idéztem: az E feltétel kimondja, hogy a várható értékek összeadódnak bármely két mennyiségre, akár mérhetők együtt, akár nem, és a diszperziómentes együttesek elleni érv ezen áll. Itt ugyanezt egy qubit-modellben formalizáltam, és a feltevés nem rejtőzik: egy definíció neve. (Rövidített kivonat; a teljes szöveg és a bizonyítások a `lean/QuantumLogic/HiddenVariables.lean` fájlban.)

```lean
structure Obs where   -- a₀·I + x·σx + y·σy + z·σz
  a₀ : ℝ
  x : ℝ
  y : ℝ
  z : ℝ

theorem spectrum_iff (A : Obs) (t : ℝ) :
    (A.toMatrix - (t : ℂ) • 1).det = 0 ↔ IsEigenvalue A t   -- t = a₀ ± √(x²+y²+z²)
theorem commute_iff (A B : Obs) : Commute A.toMatrix B.toMatrix ↔ Compatible A B

def DispersionFree (v : Obs → ℝ) : Prop := ∀ A, IsEigenvalue A (v A)
def Additive (v : Obs → ℝ) : Prop := ∀ A B, v (A + B) = v A + v B
def CommutingAdditive (v : Obs → ℝ) : Prop :=
  ∀ A B, Compatible A B → v (A + B) = v A + v B

theorem no_dispersionFree_additive : ¬ ∃ v, DispersionFree v ∧ Additive v

noncomputable def toyModel (A : Obs) : ℝ := A.a₀ + f A.x A.y A.z
  -- f(v) = (sign of the first nonzero coordinate of v) · |v|

theorem scope :
    (¬ ∃ v, DispersionFree v ∧ Additive v) ∧
      (∃ v, DispersionFree v ∧ CommutingAdditive v) :=
  ⟨no_dispersionFree_additive, toyModel, toyModel_dispersionFree, toyModel_commutingAdditive⟩
```

Az `Obs` egy megfigyelhető mennyiség négy valós együtthatója; a `toMatrix` adja a hermitikus mátrixot. A fájl bizonyítja, hogy a sajátértékek a₀ ± √(x² + y² + z²) (a karakterisztikus polinomból), és hogy két megfigyelhető pontosan akkor felcserélhető, ha a vektoraik párhuzamosak. Ezek nélkül a modell csak egy választott jelölés volna; így a mátrixokhoz van kötve.

A `no_dispersionFree_additive` az 1932-es érv kis változata: σx és σz értéke ±1, összegük tehát −2, 0 vagy 2, de σx + σz sajátértékei ±√2. Nincs olyan értékadás, amely mindhárom mennyiségnek sajátértéket ad, és összeadó.

A `toyModel` egy rejtett változós értékadás: minden megfigyelhetőhöz a₀ + s·|v|-t rendel, ahol s a vektor első nem nulla koordinátájának előjele. Ez diszperziómentes, és felcserélhető párokon összeadó, mert párhuzamos vektorokra a függvény lineáris. A `scope` tétel a kettőt együtt mondja ki.

**Mit mutat ez, és mit nem.** Az érv csak azokat a modelleket zárja ki, amelyek megadják az additivitást nem felcserélhető mennyiségekre is. Ezt Grete Hermann 1935-ben, és tőle függetlenül John Bell 1966-ban mondta ki; mindkettőjüket parafrazálom, nem idézem. Hermann szerint az érv körben forog, mert az additivitás csak a kvantummechanikai együttesekre igazolt, és a rejtett paraméterek modelljeitől éppen azt követeli meg, amit ki kellene zárni; Bell szerint az additivitás a kvantumállapotok sajátos tulajdonsága, amelyet nincs ok a diszperziómentes állapotoktól egyenként megkövetelni, és Bell egy qubit-modellt is adott, amely a kvantummechanika statisztikáját reprodukálja. Az én `toyModel`-em nem Bell modellje: egyetlen értékadás, és nem bizonyítom, hogy egy eloszlás ilyen értékadásokon a kvantumstatisztikát adná. Csak annyit mutat, hogy a gyengébb feltevés nem zár ki mindent. A teljes kvantummechanikára Bohm már 1952-ben adott rejtett változós elméletet; ezt Bellen keresztül ismerem, és itt nem formalizálom.

Ez véges, kétdimenziós játékmodell, nem a *Grundlagen* végtelen dimenziós érve. Gleason 1957-es tétele és a Kochen–Specker-tétel (1967) későbbi és különálló eredmények; egyiket sem formalizáltam, és nem is állítom.

### A fordítás állapota

A kimenet rövidítve; a teljes kimenet a `lean/build_output.txt` fájlban, és az önálló másolatban is: https://github.com/drewarrowood/von-neumann-lean-quantum-logic (`build_output.txt`, `axioms.txt`).

```text
$ cd lean && lake exe cache get && lake build
No files to download
✔ [8924/8929] Built QuantumLogic.Lattice
✔ [8925/8929] Built QuantumLogic.Orthomodular
✔ [8926/8929] Built QuantumLogic.HiddenVariables
ℹ [8927/8929] Built QuantumLogic.Audit
'QuantumLogic.distributivity_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.orth_b' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.submodule_isOrthomodular' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.L_summary' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.HiddenVariables.no_dispersionFree_additive' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.HiddenVariables.scope' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (8929 jobs).
```

A `lake build` hibátlanul lefut (8929 feladat, figyelmeztetés nélkül). A projektben nincs `sorry` és nincs saját axióma; a `QuantumLogic/Audit.lean` 17 fő tételre kiírja, mire épülnek, és mindegyik csak a Lean három szokásos axiómájára épül (`propext`, `Classical.choice`, `Quot.sound`). A csomag önálló, nyilvános másolata a https://github.com/drewarrowood/von-neumann-lean-quantum-logic címen van: ugyanaz a kód a gyökérben, `lake build`-del.

### Amit a gép tanúsított

A ℂ² altereinek hálójáról: hogy nem disztributív, a spin-példán; hogy ortomoduláris és moduláris; hogy a negáció ortokomplementum. A qubit-modellről: hogy a diszperziómentes és teljesen additív értékadás lehetetlen, és hogy a csak felcserélhető párokon additív értékadás lehetséges. Arról, hogy a mérések kijelentései így viselkednek-e, a gép nem mond semmit. Arról, hogy a logika empirikus-e, még kevesebbet.

<!-- en -->

## What the Machine Certifies

*The lattice of subspaces of ℂ² in Lean, the failure of distributivity, the orthomodular law, and the 1932 argument in a qubit model: what the machine proves and what it does not.*

### Three claims, kept apart

This lecture involves three different claims, and they must be kept apart from beginning to end.

1. **The formal claim.** The lattice of closed subspaces of ℂ², with intersection, closed linear span and orthogonal complement, is not distributive, but is orthomodular (and modular). That is mathematics. The machine certifies it.
2. **The physical claim.** Propositions about measurements behave this way: "S_z = +½" is a subspace, "and" is intersection, "or" is span. That was Birkhoff's and my proposal in 1936, resting on "admittedly heuristic" arguments, as Lecture IV quoted. The machine does **not** certify it. No Lean proof can say which mathematical structure nature chooses.
3. **The philosophical claim.** Putnam's 1968 thesis that logic is empirical, and that quantum logic dissolves the paradoxes. It is not my claim, and the machine does not certify it either.

The headers of the Lean files and the repository's README say the same.

### What Mathlib actually has

Russell's erratum in the room said that Mathlib has no ortholattice, no orthomodular law, no Gleason and no Kochen–Specker. I checked this against the project's own Mathlib checkout (`.lake/packages/mathlib`, v4.34.1).

- There is **no** `Ortholattice`, `OrthocomplementedLattice` or `OrthomodularLattice` class; the words "orthomodular", "ortholattice", "orthocomplemented" and "quantum logic" occur in no `.lean` file.
- There **is** `IsModularLattice` (`Mathlib/Order/ModularLattice.lean`), with an instance for submodules (`Mathlib/LinearAlgebra/Span/Basic.lean:528`).
- There **is** the orthogonal complement, `Submodule.orthogonal` (`Kᗮ`), with its theorems: `Submodule.inf_orthogonal_eq_bot` (K ⊓ Kᗮ = ⊥), `Submodule.orthogonal_le` (antitone), `Submodule.inf_orthogonal` (De Morgan) in `Mathlib/Analysis/InnerProductSpace/Orthogonal.lean`; `Submodule.orthogonal_orthogonal` (Kᗮᗮ = K), `Submodule.sup_orthogonal_of_hasOrthogonalProjection` (K ⊔ Kᗮ = ⊤) in `Mathlib/Analysis/InnerProductSpace/Projection/Submodule.lean`, all under the hypothesis `HasOrthogonalProjection`, which holds automatically in finite dimension. The same theorems exist for closed submodules (`ClosedSubmodule`).
- **And the orthomodular law itself is there**, just not by that name: `Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection`, in the same file, line 36: if K₁ ≤ K₂, then K₁ ⊔ (K₁ᗮ ⊓ K₂) = K₂.
- There is **no** Gleason theorem for quantum states. The "Gleason" hits are other results: Andrew Gleason's 1958 theorem on projective topological spaces (`Mathlib/Topology/ExtremallyDisconnected.lean`, `Mathlib/Topology/Category/Stonean/Basic.lean`), and Jonathan Gleason's write-up on Haar measure. There is **no** Kochen–Specker.

So Russell's erratum is right about the classes and not quite right about the law: the law is there as a theorem, without a class and without a name. In the project I defined my own `IsOrthomodular` structure and filled its fields with Mathlib's theorems.

### Part one: the lattice and the failure

The space is ℂ² with the standard inner product. In finite dimension every subspace is closed, so the lattice of closed subspaces is Mathlib's `Submodule ℂ H`; meet is intersection; closed span is just span, because the span is already closed. The file does not merely say this, it proves it. (In this excerpt the theorems show their statements only; the proofs are in `lean/QuantumLogic/Lattice.lean`.)

```lean
abbrev H := EuclideanSpace ℂ (Fin 2)
abbrev L := Submodule ℂ H

theorem isClosed_subspace (K : L) : IsClosed (K : Set H) :=
  K.closed_of_finiteDimensional

theorem closedSpan_eq_span (s : Set H) : (span ℂ s).topologicalClosure = span ℂ s :=
  (isClosed_subspace _).submodule_topologicalClosure_eq

theorem sup_eq_closedSpan_union (K M : L) :
    K ⊔ M = (span ℂ ((K : Set H) ∪ M)).topologicalClosure := by
  rw [closedSpan_eq_span, sup_eq_span_union]

noncomputable def a : L := ℂ ∙ !₂[1, 0]    -- S_z = +½
noncomputable def b : L := ℂ ∙ !₂[1, 1]    -- S_x = +½
noncomputable def c : L := ℂ ∙ !₂[1, -1]   -- S_x = −½

theorem b_sup_c : b ⊔ c = ⊤                -- (x₀,x₁) = ((x₀+x₁)/2)(1,1) + ((x₀−x₁)/2)(1,−1)
theorem a_inf_b : a ⊓ b = ⊥                -- distinct lines meet only in 0
theorem a_inf_c : a ⊓ c = ⊥
theorem left_side : a ⊓ (b ⊔ c) = a
theorem right_side : (a ⊓ b) ⊔ (a ⊓ c) = ⊥
theorem distributivity_fails : a ⊓ (b ⊔ c) ≠ (a ⊓ b) ⊔ (a ⊓ c)
theorem orth_b : bᗮ = c                    -- "S_x = −½" is the negation of "S_x = +½"
```

The three states: a = S_z+ = span{(1,0)}, b = S_x+ = span{(1,1)}, c = S_x− = span{(1,−1)}. b ⊔ c is the whole plane, because (x₀, x₁) = ((x₀+x₁)/2)(1,1) + ((x₀−x₁)/2)(1,−1); so a ⊓ (b ⊔ c) = a. Two distinct lines meet only in 0, so a ⊓ b = a ⊓ c = ⊥, and (a ⊓ b) ⊔ (a ⊓ c) = ⊥. Since a ≠ ⊥, the two sides differ. This is the example Lecture IV checked on the abstract six-element lattice; there Lean saw only the abstract lattice, and Python computed that the subspaces of ℂ² behave that way. Now Lean handles the subspaces themselves. (The 1936 paper's own example was a wave packet, not spin; the spin example is the usual modern form.)

### Part two: the orthocomplement and the orthomodular law

```lean
structure IsOrthomodular (α : Type*) [Lattice α] [BoundedOrder α] (perp : α → α) : Prop where
  perp_perp : ∀ x, perp (perp x) = x
  perp_antitone : ∀ {x y}, x ≤ y → perp y ≤ perp x
  inf_perp : ∀ x, x ⊓ perp x = ⊥
  sup_perp : ∀ x, x ⊔ perp x = ⊤
  orthomodular : ∀ {x y}, x ≤ y → x ⊔ (perp x ⊓ y) = y

theorem submodule_isOrthomodular [FiniteDimensional 𝕜 E] :
    IsOrthomodular (Submodule 𝕜 E) (fun K => Kᗮ) where
  perp_perp K := Submodule.orthogonal_orthogonal K
  perp_antitone h := Submodule.orthogonal_le h
  inf_perp K := Submodule.inf_orthogonal_eq_bot K
  sup_perp _ := Submodule.sup_orthogonal_of_hasOrthogonalProjection
  orthomodular h := Submodule.sup_orthogonal_inf_of_hasOrthogonalProjection h

theorem L_summary :
    IsOrthomodular L (fun K => Kᗮ) ∧ IsModularLattice L ∧
      ¬ ∀ x y z : L, x ⊓ (y ⊔ z) = (x ⊓ y) ⊔ (x ⊓ z)
```

All five fields are Mathlib theorems. The project adds the other De Morgan law, (K ⊓ M)ᗮ = Kᗮ ⊔ Mᗮ (`orth_inf`), and on ℂ², separately, that bᗮ = c (`orth_b`): "S_x = −½" is the negation of "S_x = +½".

This result is finite-dimensional, and it works precisely because of finite dimension. In infinite dimension the lattice of closed subspaces is still orthomodular but not modular; Birkhoff and I showed that ourselves in 1936, and Lecture V was about it. The 1936 paper proposed not the orthomodular law but the modular one; the word "orthomodular" does not occur in it.

### Part three: the 1932 argument, with its hypothesis

In Lecture III I quoted the 1932 argument from the printed pages: condition E says that expectation values add for any two quantities, whether or not they can be measured together, and the argument against dispersion-free ensembles stands on it. Here I have formalized the same thing in a qubit model, and the hypothesis does not hide: it is the name of a definition. (Abridged excerpt; the full text and the proofs are in `lean/QuantumLogic/HiddenVariables.lean`.)

```lean
structure Obs where   -- a₀·I + x·σx + y·σy + z·σz
  a₀ : ℝ
  x : ℝ
  y : ℝ
  z : ℝ

theorem spectrum_iff (A : Obs) (t : ℝ) :
    (A.toMatrix - (t : ℂ) • 1).det = 0 ↔ IsEigenvalue A t   -- t = a₀ ± √(x²+y²+z²)
theorem commute_iff (A B : Obs) : Commute A.toMatrix B.toMatrix ↔ Compatible A B

def DispersionFree (v : Obs → ℝ) : Prop := ∀ A, IsEigenvalue A (v A)
def Additive (v : Obs → ℝ) : Prop := ∀ A B, v (A + B) = v A + v B
def CommutingAdditive (v : Obs → ℝ) : Prop :=
  ∀ A B, Compatible A B → v (A + B) = v A + v B

theorem no_dispersionFree_additive : ¬ ∃ v, DispersionFree v ∧ Additive v

noncomputable def toyModel (A : Obs) : ℝ := A.a₀ + f A.x A.y A.z
  -- f(v) = (sign of the first nonzero coordinate of v) · |v|

theorem scope :
    (¬ ∃ v, DispersionFree v ∧ Additive v) ∧
      (∃ v, DispersionFree v ∧ CommutingAdditive v) :=
  ⟨no_dispersionFree_additive, toyModel, toyModel_dispersionFree, toyModel_commutingAdditive⟩
```

`Obs` holds the four real coefficients of an observable; `toMatrix` gives the Hermitian matrix. The file proves that the eigenvalues are a₀ ± √(x² + y² + z²) (from the characteristic polynomial), and that two observables commute exactly when their vectors are parallel. Without these the model would be only a chosen notation; with them it is tied to the matrices.

`no_dispersionFree_additive` is the small version of the 1932 argument: σx and σz have values ±1, so their sum is −2, 0 or 2, but the eigenvalues of σx + σz are ±√2. No assignment gives all three quantities eigenvalues and is additive.

`toyModel` is a hidden-variable assignment: it gives each observable a₀ + s·|v|, where s is the sign of the first nonzero coordinate of the vector. It is dispersion-free, and additive on commuting pairs, because on parallel vectors the function is linear. The theorem `scope` states the two together.

**What this shows, and what it doesn't.** The argument excludes only the models that grant additivity for non-commuting quantities as well. Grete Hermann said this in 1935, and John Bell, independently, in 1966; I paraphrase both and quote neither. Hermann's point was that the argument is circular, because additivity is established only for quantum-mechanical ensembles, and it demands of hidden-parameter models exactly what was to be excluded. Bell's point was that additivity is a peculiar property of quantum states which there is no reason to demand of dispersion-free states one by one; and Bell also gave a qubit model that reproduces the quantum statistics. My `toyModel` is not Bell's model: it is a single assignment, and I do not prove that a distribution over such assignments would give quantum statistics. It shows only that the weaker hypothesis does not exclude everything. For the full quantum mechanics, Bohm had already given a hidden-variable theory in 1952; I know it through Bell, and it is not formalized here.

This is a finite, two-dimensional toy, not the infinite-dimensional argument of the *Grundlagen*. Gleason's theorem (1957) and the Kochen–Specker theorem (1967) are later and separate results; I have formalized neither, and claim neither.

### Build status

The output is abridged; the full output is in `lean/build_output.txt`, and also in the standalone copy at https://github.com/drewarrowood/von-neumann-lean-quantum-logic (`build_output.txt`, `axioms.txt`).

```text
$ cd lean && lake exe cache get && lake build
No files to download
✔ [8924/8929] Built QuantumLogic.Lattice
✔ [8925/8929] Built QuantumLogic.Orthomodular
✔ [8926/8929] Built QuantumLogic.HiddenVariables
ℹ [8927/8929] Built QuantumLogic.Audit
'QuantumLogic.distributivity_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.orth_b' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.submodule_isOrthomodular' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.L_summary' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.HiddenVariables.no_dispersionFree_additive' depends on axioms: [propext, Classical.choice, Quot.sound]
'QuantumLogic.HiddenVariables.scope' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (8929 jobs).
```

`lake build` runs cleanly (8929 jobs, no warnings). There is no `sorry` in the project and no axiom of its own; `QuantumLogic/Audit.lean` prints what 17 main theorems rest on, and each rests only on Lean's three usual axioms (`propext`, `Classical.choice`, `Quot.sound`). The package is also published standalone at https://github.com/drewarrowood/von-neumann-lean-quantum-logic, with the same code at the repository root, built with `lake build`.

### What the machine certified

About the lattice of subspaces of ℂ²: that it is not distributive, on the spin example; that it is orthomodular and modular; that negation is the orthocomplement. About the qubit model: that a dispersion-free, fully additive assignment is impossible, and that an assignment additive only on commuting pairs is possible. About whether propositions about measurements behave this way, the machine says nothing. About whether logic is empirical, still less.
