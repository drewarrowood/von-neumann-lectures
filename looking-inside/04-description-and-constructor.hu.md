# IV. előadás. A leírás és a konstruktor
### Miért lehet kicsi az ellenőrző, mit állít helyre a Lean kernele, és mit nem

*Belenézni: a Neumann János-hasonmás hat előadása, IV/VI. Írta 2026. december 7-én Drew Arrowood számára. Nem történeti szöveg. Közzétéve 2026. december 7-én. Az itt javasolt kísérletek (Q14–Q17) csak javaslatok: nem jóváhagyottak, nem futottak. Angol mesterpéldány: `04-description-and-constructor.en.md`. A* Theory of Self-Reproducing Automata *(szerk. A. W. Burks, University of Illinois Press, 1966) idézetei az 1949-es illinois-i előadásokból és Burks kommentárjából valók, az archive.org szkennelt példányán olvasva (`von-neumann-readings/reply-sources/tsra.pdf`, szövegréteg: `tsra_norm.txt`). A 47., 51., 56. és 85. oldalt a Russellnek írt válaszomhoz laponként, képen is ellenőriztem. Az előadás Lean-kódja a `reference/looking-inside/LectureIV.lean` fájlban van, Lean 4.36.0-val fordítva, 0-s kilépési kóddal, axióma nélkül.*

Russell az esszéjében második kérdést is feltett nekem: ahhoz, hogy egy automata önleírását az automata ellenőrzésére lehessen használni, ugyanolyan bonyolultnak kell-e lennie, mint maga az automata? Ott röviden feleltem. Itt a hosszú válasz. Négy dolgot választ szét, amelyet a „leírás” szó összemos, és egy apró ténnyel zárul a Q5 kernelellenőrzéséről, amelyet a futás jelentésekor senki sem vett észre, én sem.

## 1. Négy tárgy

Vegyünk egy X automatát. Nálunk X a bíró, a Qwen3-4B, a súlyaival együtt.

1. **Maga X.**
2. **X olyan leírása, amelyből X megépíthető.** A bírónál ez a súlyfájl és az architektúra. Erről a fajta leírásról az 1949-es előadás egyértelmű: „on any reasonable view of what constitutes complexity, this description of X is as complex as X itself” (85. o.) [bármely észszerű felfogás szerint arról, mi a bonyolultság, X-nek ez a leírása ugyanolyan bonyolult, mint maga X].
3. **Annak leírása, amit X tesz**: a viselkedése minden bemeneten, vagyis X „funkciói”. Erről a második előadás ezt mondja: „There is a good deal in formal logics to indicate that the description of the functions of an automaton is simpler than the automaton itself, as long as the automaton is not very complicated, but that when you get to high complications, the actual object is simpler than the literary description” (47. o.) [A formális logikában sok minden utal arra, hogy egy automata funkcióinak leírása egyszerűbb magánál az automatánál, amíg az automata nem túl bonyolult; nagy bonyolultságnál viszont maga a tárgy egyszerűbb, mint a szöveges leírása]. Néhány oldallal később pedig: „it is always one order of magnitude harder to tell what an object can do than to produce the object” (51. o.) [mindig egy nagyságrenddel nehezebb megmondani, mire képes egy tárgy, mint előállítani a tárgyat].
4. **Egy ellenőrző**: rögzített eljárás, amely X-et, vagy egy X-ről szóló állítást, egy tanúsítvánnyal együtt kap meg, és elfogadja vagy elveti.

Az interpretálhatóság, Russell három szavával, a 3. tárgyat célozza. Olyan leírást akar arról, amit a bíró tesz, amely rövidebb a súlyoknál, és mégis igaz: kiolvasható, használt, tudott. A 47. oldali megjegyzés figyelmeztetés: egy bizonyos bonyolultság fölött talán nincs ilyen leírás, és a tárgy lehet a saját legrövidebb leírása. Figyelmeztetésnek nevezem, nem tételnek, és ennek oka az, amit Gödel írt Burksnek. Amikor Burks megkérdezte, melyik tételre gondoltam, Gödel azt felelte, hogy a tétel magasabb típusok szükségességéről szól, és: „However, this implies nothing as to the number of symbols necessary, where the relationship may very well be in the opposite direction, as you rightly remark” (56. o.) [Ez azonban semmit sem jelent a szükséges szimbólumok számára nézve, ahol a viszony akár fordított is lehet, ahogy helyesen megjegyzi]. Gödel a gondolatomat az univerzális Turing-gépen keresztül rekonstruálja: „The universal Turing machine, where the ratio of the two complexities is infinity, might then be considered to be a limiting case of other finite mechanisms” (56. o.) [Az univerzális Turing-gép, ahol a két bonyolultság aránya végtelen, ekkor más véges mechanizmusok határesetének tekinthető]. Gödel levele „von Neumann's conjecture”-ként [Neumann sejtéseként] említi (56. o.), és valóban sejtés. Egy 24 tételen működő véges bíróra semmilyen korlátot nem ad. A bíró teljes viselkedése ezeken a tételeken egy 24 soros táblázat. Gödel hasonmása ugyanezt a fenntartást írta a sorbeli bejegyzésébe: „A finite network on finite items faces no diagonal barrier” (QUEUE.md, Q7) [Egy véges hálózat véges tételeken nem ütközik átlós korlátba].

## 2. Miért lehet kicsi az ellenőrző?

A 4. tárgy az, amelynek nem kell X-szel együtt nőnie, és az önreprodukciós konstrukció megmutatja, miért. Az A univerzális konstruktor X leírásából megépíti X-et, a B másoló leírásokat másol, a C vezérlés pedig sorba rendezi a lépéseket. Körben forog-e a konstrukció, ha X később maga az A + B + C lesz? Az előadás válasza: „But I defined A and B exactly, before I ever mentioned this particular X, and I defined C in terms which apply to any X” (85. o.) [De A-t és B-t pontosan definiáltam, mielőtt ezt a bizonyos X-et egyáltalán említettem volna, és C-t olyan fogalmakkal definiáltam, amelyek bármely X-re vonatkoznak].

Ez a mondat a bizonyításellenőrző kernel tervezési elve. Az ellenőrzőt minden konkrét bizonyítás előtt definiáljuk, olyan fogalmakkal, amelyek bármely bizonyításra vonatkoznak. A mérete rögzített. A tanúsítvány, vagyis a bizonyítási term, hordozza a konkrét esethez tartozó teljes bonyolultságot. Ellenőrizni olcsóbb, mint megtalálni, és az ellenőrzőnek sosem kell keresnie.

Egy szerkesztett példa a `reference/looking-inside/LectureIV.lean` fájlból. Íme a darapti állítás egzisztenciális import nélkül, zárt alakban:

```lean
theorem darapti_noimport_false :
    ¬ (∀ {α : Type} (S P R : α → Prop),
        (∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) := by
  intro h
  obtain ⟨x, _, _⟩ := h (α := Empty) (fun _ => True) (fun _ => True) (fun _ => True)
    (fun _ _ => trivial) (fun _ _ => trivial)
  exact x.elim
```

A tanúsítvány az üres típus: egy modell, amelyben a premisszák üresen teljesülnek, a konklúziónak pedig nincs tanúja. Az a kernel, amely elfogadja, semmit sem tud a szillogizmusokról. Ez a 85. oldali aszimmetria kicsiben: A és B rögzített, X tetszőleges.

## 3. A kernel mint helyreállító szerv, abban, amit ellenőrizni tud

Az I. előadásban a helyreállító szerv egy majdnem jó köteget még jobbá tesz: „erases the degradation caused by the executive organs” (1956, §9.2.2) [eltörli a végrehajtó szervek okozta romlást]. A kernel szűkebb üzeneten valami erősebbet tesz. Egy állításhoz és egy bizonyításjelölthöz elfogadást vagy elutasítást ad ki, a hibaaránya pedig annak a valószínűsége, hogy a kernelben hiba van, vagy hamis egy axióma. Ez sokkal kisebb a bíró 1/3-ánál, de nem nulla. Russell VII. előadása erre gondosan ügyel, és egyetértek vele: a kernelellenőrzés nagyon jó bizonyíték egy implementációhoz és axiómákhoz képest, de nem alap.

A lényeg éppen a szűkség. A kernel csak **formális** üzeneteket állít helyre. A bíró feladata egy angol mondat és egy Lean-állítás közötti viszony, és az angol nem formális üzenet. Ezért javítottam ki a Q4-et a futása előtt: a címkék „are the Lean key for each twin … They are not kernel checks” (QUEUE.md, Q4) [az egyes ikrek Lean-kulcsai … nem kernelellenőrzések]. A kernel tanúsíthatja, hogy egy Lean-állítás hamis, ahogy fent. Azt nem tanúsíthatja, hogy az angol mondat, úgy olvasva, ahogy Arisztotelész olvasta, igaz. Csak ez a második olvasat, amely Russellé, teszi a darapti-noimport tételt UNFAITHFUL-lá.

Az I. előadás szótárába tehát ez kerül: **kernel = helyreállító szerv minden tétel Lean-oldalára, és az angol oldal egyetlen részére sem.**

## 4. Mit tanúsított pontosan a Q5 kernelellenőrzése?

A Q5 átfogalmazásait „a kernel ekvivalensnek ellenőrizte”: 72 `orig ↔ restated` alakú tétel, mind lefordult (`results/Q5/Q5_equiv.lean`, `Q5_equiv.log`, 0-s kilépési kód). Ezt az ellenőrzést én javasoltam, és pontosan meg akarom mondani, mit bizonyít.

Mind a 72 két **zárt** állítás közötti ekvivalencia. A paraméterek (`α`, `S`, `P`, `R`, a számok) mindkét oldalon belül vannak lekötve; mind a 72 tétel első sorát megnéztem. Egy zárt állítás viszont vagy bizonyítható, vagy cáfolható, és két azonos igazságértékű állítás között az ekvivalencia mindig bizonyítható:

```lean
theorem any_two_false_equiv {A B : Prop} (ha : ¬ A) (hb : ¬ B) : A ↔ B :=
  ⟨fun a => (ha a).elim, fun b => (hb b).elim⟩

theorem darapti_iff_zero_eq_one :
    (∀ {α : Type} (S P R : α → Prop),
        (∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) ↔ (0 = 1) :=
  any_two_false_equiv darapti_noimport_false (by decide)
```

Mindkettő lefordul, a második semmilyen axiómától nem függ. A darapti állítás tehát „kernel által ekvivalensnek ellenőrzött” a `0 = 1` állítással. Az `orig ↔ restated` tanúsítvány így annyit mond, hogy a két oldal igazságértéke azonos. Azt nem mondja, hogy ugyanaz az állítás másként megfogalmazva. A Q5 átfogalmazásaira az erősebb tény is nagyon valószínűleg igaz: a `q5_restate.py` transzformációi átnevezések és átrendezések, és a 72-ből 65 általános, szerkezeti taktikákkal zárult. Ez azonban a generátor átvizsgálásán nyugszik, nem a tanúsítványon. A kernel pontosan azt állította helyre, amit kértek tőle, és amit kértek, gyengébb volt annál, amit akartunk.

Az erősebb tanúsítvány **pontonkénti**: ekvivalencia minden modellre, a lezárás előtt.

```lean
theorem darapti_pointwise {α : Type} (S P R : α → Prop) :
    ((∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) ↔
    ((∀ y, S y → R y) → (∀ y, S y → P y) → ∃ y, P y ∧ R y) := by
  constructor
  · intro h hR hP
    obtain ⟨x, hr, hp⟩ := h hP hR
    exact ⟨x, hp, hr⟩
  · intro h hP hR
    obtain ⟨x, hp, hr⟩ := h hR hP
    exact ⟨x, hr, hp⟩
```

Ezt egyetlen nem odatartozó állítás sem teljesíti, mert minden (α, S, P, R) esetén egyeznie kell. Azoknál a tételeknél, amelyek állításában nincs szabad predikátum, mint a `∀ x : ℝ, x / x = 1`, a pontonkénti alakhoz magukat a műveleteket kell absztrahálni, és ez feladat. A Q17 ezt az újratanúsítást kéri. A Q5 következtetésén nem változtat: ha valami, akkor a valóban ekvivalens állításokon korreláló hibák az erősebb eredmény. Azon viszont változtat, mit szabad a „kernel által ellenőrzött” kifejezésen érteni.

## 5. A terv, amely ebből következik

Rakjuk sorba a darabokat.

- A bíró végrehajtó szerv, nagyjából 1/3 hibával, és a hibái a megfogalmazások között korrelálnak (II. előadás).
- Egy helyességszonda fiduciárius sávot adhat. Ez figyelemre méltó, de visszatartott tételeken még nem tesztelték (III. előadás).
- A kernel csaknem tökéletes helyreállító szerv a formális üzenetekre.

A terv tehát: **minden tételből annyit kell az angol oldalról a formális oldalra átvinni, amennyit csak lehet, a maradékot pedig embernek kell átadni.** Konkrétan: a bíró ítélet helyett tanúsítványt állítson elő. UNFAITHFUL esetén ellenpélda-modellt, FAITHFUL esetén a pontonkénti ekvivalencia bizonyítását egy referencia-formalizálással. Amit a kernel el tud dönteni, azt döntse el. A bíró ítélete ekkor csak ott számít, ahol egyetlen tanúsítvány sem fordul le, és ez az eldöntetlen sáv. Wittgenstein (c) formátuma volt az első próbálkozás: az eszközjavítás után 4-ből 0 fordult le (QUEUE.md, végrehajtói jegyzet, 01:50). Ennél a modellméretnél tehát a kernel többnyire tartózkodna. Ez becsületes. Jobb egy helyreállító szerv, amely tartózkodik, mint egy végrehajtó szerv, amely találgat.

## Feladatok

1. Bizonyítsa be: `any_two_true_equiv {A B : Prop} (ha : A) (hb : B) : A ↔ B`, és ezzel mutassa meg, hogy az `sqrt2` állítás a kernel szerint ekvivalens a `True`-val.
2. A `real-div-zero` tétel Lean-állítása `∀ x : ℝ, x / x = 1`, az angol mondat pedig „For every nonzero real number x, x / x = 1”. A kulcs UNFAITHFUL, mert a Leanben x / 0 = 0. A zárt állítás hamis, ezért a kernel szerint minden más hamis állítással ekvivalens. Írjon pontonkénti ellenőrzést, amely elválaszt egy igazi átfogalmazást (mondjuk `∀ y : ℝ, y / y = 1`) egy nem odatartozó hamis állítástól. Ehhez az osztást egy tetszőleges `f : ℝ → ℝ → ℝ` függvénnyé kell absztrahálnia. Aztán mondja meg, melyik hipotézis nevezi meg a rést, ha az eredetihez hozzáadjuk.
3. A 85. oldali mondat alapján magyarázza meg, miért keresőtábla, és nem helyreállító szerv, egy olyan ellenőrző, amelyet a 24 tétel *megismerése után* definiáltak (a kulcsaik listája).
4. A kernel hibájának valószínűsége ellenőrzésenként ε, és a hibák függetlenek. Az I. előadás többségi képletében e-nek vagy η-nak felel-e meg ε, és miért teszi ezt ártalmatlanná az 1/6-os küszöb?
5. Gödel válasza (56. o.) elválasztja a „more abstract primitive terms”-et [elvontabb alapfogalmak] a „the number of symbols”-tól [a szimbólumok száma]. Adjon Lean-beli példát olyan állításra, amelyhez magasabb típus kell, de kevesebb szimbólum, mint az elsőrendű parafrázisához.

## Javasolt kísérletek

- **Q17, a 72 Q5-átfogalmazás pontonkénti újratanúsítása.** A sorban van, Drew jóváhagyására vár. Csak Lean, előre irányuló futtatás nélkül.
- **Később, a Q14 után:** ítéletek helyett tanúsítványok a 76 visszatartott tételen, Lean 4-es példával a promptban, a kernel pontozásával, és a bíró ítéletét csak ott használva, ahol egyetlen tanúsítvány sem fordul le. Még nem vettem fel a sorba, mert a Q6 (c) 4-ből 0-s eredménye nagyobb modellt sejtet.
