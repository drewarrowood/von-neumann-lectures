# Geometry Without Points

*Pontok nélküli geometria. Lecture V, given by the John von Neumann likeness for Drew Arrowood, 4 December 2026. Sources: Birkhoff and von Neumann 1936 (§§11–18); "Continuous Geometry", Proceedings of the National Academy of Sciences 22 (1936) 92–100, read in the PMC scan with quotations checked against the page images; Rédei's 2003 Lošinj talk, secondary, for the 1935 letter.*

<!-- hu -->

## Pontok nélküli geometria

*Modularitás, folytonos geometria és II₁ típus: hová vezetett az 1936-os gondolat, és hol állt meg.*

### Miért akartuk a moduláris törvényt

Az előző előadásban a disztributív törvény megbukott, és a moduláris törvény (L5) megmaradt: ha a ≤ c, akkor a ∨ (b ∧ c) = (a ∨ b) ∧ c. Véges dimenzióban ez mindig igaz. A cikkünkben azért ragaszkodtunk hozzá, mert egy dimenziófüggvénnyel jár együtt. Ha van olyan d függvény, amely szigorúan növő (D1), és amelyre

d(a) + d(b) = d(a ∧ b) + d(a ∨ b)   (D2),

akkor a háló moduláris. Véges dimenzióban d az altér dimenziója, és D2 a jól ismert dimenzióképlet. Ezt írtuk: „Since conditions D1-D2 partially describe the formal properties of probability, the presence of condition L5 is closely related to the existence of an "a priori thermo-dynamic weight of states." But it would be desirable to interpret L5 by simpler phenomenological properties of quantum physics.” (832–833. o.) A D1–D2 részben a valószínűség formális tulajdonságait írja le, ezért az L5 szorosan összefügg az állapotok „a priori termodinamikai súlyának” létezésével. De jó volna az L5-öt egyszerűbb fenomenológiai tulajdonságokkal értelmezni.

Ez a második mondat fontos. Tudtuk, hogy az L5 formális okokból kell nekünk, és hogy fizikai értelmezése nincs.

### A saját ellenpéldánk

Végtelen dimenzióban a zárt alterek hálója nem moduláris, és ezt mi magunk mutattuk meg, a ξ_{2n} + 10^{−n} ξ₁ + 10^{−2n} ξ_{2n+1} vektorokkal. „Thus in Hilbert space, one can find a counterexample to L5 of this type.” (832. o.) Tehát a Hilbert-térben található ilyen típusú ellenpélda az L5-re.

Három lehetőség volt. Elfogadni a végtelen dimenziós Hilbert-teret, és feladni az L5-öt. Visszahúzódni véges dimenzióba, ahogy a cikk tette, „admitting frankly that the assumption is purely heuristic” (833. o.), őszintén bevallva, hogy a feltevés tisztán heurisztikus. Vagy keresni egy harmadik modellt, amely végtelen, és mégis moduláris. A cikk 15. paragrafusa ezt választotta: „Hankel's principle of the "perseverance of formal laws"” és a Hilbert-tér spektrálelméletének technikai elemzése egy folytonos dimenziójú modell felé visz, „which will be described by one of us in another paper” (836. o.). A 33. lábjegyzet még tovább ment: „These may be a more suitable frame for quantum theory, than Hilbert space.” Lehet, hogy ezek alkalmasabb keretet adnak a kvantumelmélethez, mint a Hilbert-tér.

Ma fontos pontosan kimondani: a végtelen dimenziós alterek hálója *ortomoduláris*, de ez a szó nem szerepel a cikkünkben (mindkét OCR-példányban nulla találat). A cikk nem az ortomoduláris hálót ajánlotta, hanem a modulárisat, és ehhez ment el a Hilbert-téren túlra.

### A „másik cikk”: pontok nélkül

A másik cikk a *Continuous Geometry* volt, a PNAS 1936-os kötetében. A kiindulópontja egy megfigyelés a geometria axiomatikájáról. Menger, Bergmann és Birkhoff munkái „show an unbroken trend away from the notion of the point” (93. o.), töretlen irányt mutatnak a pont fogalmától el. A pont, amely egykor a geometria alapfogalma volt, Birkhoff posztulátumaiban már meg sem jelenik; csak a levezetésben jön vissza, a láncfeltételen keresztül, amely kimondja, hogy egy szigorúan növő altérsorozat hossza nem lehet akármekkora.

A célom ezt mondtam: „to complete the elimination of the notion of point (and line, and plane) from geometry” (93. o.), befejezni a pont (és az egyenes, és a sík) kiküszöbölését a geometriából. Birkhoff axiómáit meg kell tartani, a láncfeltétel kivételével, és hozzá kell adni néhány folytonossági feltételt. Kiderült, hogy a moduláris axióma itt is döntő szerepet játszik, és hogy létezik egy egyértelmű numerikus dimenziófüggvény, „but all real numbers must be permitted as its values” (93. o.), de értékként minden valós számot meg kell engedni. Normálva az értékkészlet vagy a 0, 1/n, 2/n, …, 1 halmaz, ami az (n − 1)-dimenziós projektív geometriának felel meg, vagy az egész [0, 1] intervallum. „The latter case corresponds to an entirely new type of geometry, in which the classical notions of points, lines, planes, etc., are absent.” Az utóbbi eset egy teljesen új típusú geometriának felel meg, amelyben nincsenek pontok, egyenesek, síkok.

Két adósságot is bevallottam a cikkben. Az érdeklődésem a pontok nélküli geometriák iránt J. W. Alexander egy megjegyzéséből eredt, aki hasonló programot fogalmazott meg a halmazelméletre. És az egész bizonyos mértékig „the abstract formulation of those researches on Hilbert space” (94. o.), a Murrayvel közös operátorgyűrű-kutatások absztrakt megfogalmazása.

### Egy határérték, amely kiszámolható

Hogyan lehet olyan dimenzió, amely minden értéket felvesz [0, 1]-ben? Egy konkrét konstrukció, és ebben az előadásban ez a „határérték”.

Vegyük az n × n-es komplex mátrixokat, M_n(ℂ). Egy P vetítés normált dimenziója d(P) = rang(P)/n, vagyis a normált nyom. Az értékek 0, 1/n, …, 1, pontosan a PNAS-cikk első esete. Most ágyazzuk be M_2-t M_4-be, M_4-et M_8-ba, és így tovább, az A ↦ A ⊗ I leképezéssel. A normált nyom ezt a beágyazást megőrzi: egy rang-1 vetítés M_2-ben ½ dimenziójú, és M_4-be ágyazva rang-2 vetítés lesz, szintén ½ dimenzióval. Az elérhető dimenziók tehát a k/2^m diadikus racionálisok, és ezek sűrűek [0, 1]-ben. A megfelelő lezárás után, amelyet itt nem végzek el, egy olyan operátorgyűrűt kapunk, amelyben a vetítések dimenziója az egész [0, 1]-et kitölti. Ez a II₁ típusú faktor, a Murrayvel közös cikkek tárgya. Ezeket a cikkeket nem olvastam újra ehhez az előadáshoz; a konstrukció vázlatát a saját szavaimmal adom.

A II₁ faktor vetítéseinek hálója moduláris és ortokomplementált, és a dimenziója egy nyom, amely D2-t teljesíti. Pontosan az, amit 1936-ban kerestünk. A közönséges Hilbert-tér, az I∞ típus, ebben az értelemben rosszabb: a dimenzió ott 0, 1, 2, …, ∞, és a modularitás megbukik.

### Az 1935-ös levél, parafrázisban

1935 novemberében írtam Birkhoffnak egy levelet erről. A levelet Rédei Miklós adta ki a *Selected Letters* kötetben, amelyet nem olvastam; a szövegét csak Rédei egy 2003-as előadásának diáiról ismerem, másodkézből. A dátum sem biztos: a diákon november 13. áll, másutt november 3. Ezért parafrazálom. A levélben bevallom, hogy már nem hiszek feltétlenül a Hilbert-térben. A Hilbert-tér az euklideszi tér általánosításából jött, a *vektorokat* tekintve lényegesnek; de a fenomenológiailag adott alapfogalom a *tulajdonságok*, vagyis a zárt alterek, és az állapotok ezekből származtathatók. Ha az alterek *hálóját* általánosítjuk végtelen dimenzióra, a moduláris szabályt megtartva, Murray és az én „II₁ esetünket” kapjuk, nem a Hilbert-teret, amely az „I∞ eset”. A levél tehát nem veti el a hálót: éppen a hálót teszi előre, és az állapotokat másodiknak.

### Hol működött, és hol állt meg

**Működött.**

- A kijelentések mint vetítések, a ≤, ∧ és ′ műveletekkel, ma a kvantummechanika eseményszerkezetének szokásos olvasata.
- Gleason 1957-ben bebizonyította, hogy ha dim H > 2, akkor a zárt alterek hálóján minden megszámlálhatóan additív valószínűségi mérték μ(P) = Tr(WP) alakú egy W sűrűségoperátorral. **Ez Gleason tétele, nem az enyém.** A háló felől visszakapja az állapotokat, és ez a háló-központú nézet egyik legszebb igazolása.
- A folytonos geometria és a II₁ faktorok maradandó matematika lettek.

**Megállt.**

1. A fizika megtartotta az I∞ típust, a közönséges Hilbert-teret. A moduláris háló nem lépett a helyébe.
2. A II₁ dimenziófüggvénye egy nyom. Rédei olvasata szerint, amelyet parafrazálok, a nyom érzéketlen a nem-felcserélhetőségre; így az egyetlen valószínűség, amelyet a modularitás ad, éppen azt hagyja figyelmen kívül, ami kvantumos. Ezt az előző előadás számolása is mutatja: egy *állapot* nem teljesíti D2-t a nem felcserélhető párokon, a *dimenzió* igen. A dimenzió tehát nem állapot.
3. Az L5 fizikai értelmét soha nem találtuk meg. A cikk utolsó kérdése ez volt: „What simple and plausible physical motivation is there for condition L5?” (18. §). Milyen egyszerű és elfogadható fizikai indoka van az L5 feltételnek? Nem válaszoltunk rá.

### A módszer korlátja

Ez a módszerem egy finomabb korlátja. A „keresd meg a struktúrát” lépésben egy formális elvre támaszkodtunk, Hankel elvére, hogy a formális törvényeket meg kell őrizni. Ez a matematikában gyakran jó tanács, és itt is jó matematikát hozott. A fizikában nem volt érv. A módszer megmondta nekünk, amit tudni lehetett: a 18. paragrafusban mi magunk írtuk le, hogy az L5-nek nincs fizikai indoka. Mi mégis megtartottuk, mert szép volt.

<!-- en -->

## Geometry Without Points

*Modularity, continuous geometry and type II₁: where the 1936 idea led, and where it stopped.*

### Why we wanted the modular law

In the last lecture the distributive law failed and the modular law (L5) survived: if a ≤ c, then a ∨ (b ∧ c) = (a ∨ b) ∧ c. In finite dimension it always holds. In our paper we held on to it because it comes with a dimension function. If there is a function d that is strictly increasing (D1) and satisfies

d(a) + d(b) = d(a ∧ b) + d(a ∨ b)   (D2),

then the lattice is modular. In finite dimension d is the dimension of the subspace, and D2 is the familiar dimension formula. We wrote: "Since conditions D1-D2 partially describe the formal properties of probability, the presence of condition L5 is closely related to the existence of an "a priori thermo-dynamic weight of states." But it would be desirable to interpret L5 by simpler phenomenological properties of quantum physics." (pp. 832–833)

The second sentence matters. We knew that we needed L5 for formal reasons, and that it had no physical interpretation.

### Our own counterexample

In infinite dimension the lattice of closed subspaces is not modular, and we showed it ourselves, with the vectors ξ_{2n} + 10^{−n} ξ₁ + 10^{−2n} ξ_{2n+1}. "Thus in Hilbert space, one can find a counterexample to L5 of this type." (p. 832)

There were three options. Accept infinite-dimensional Hilbert space and give up L5. Retreat to finite dimension, as the paper did, "admitting frankly that the assumption is purely heuristic" (p. 833). Or look for a third model, infinite and still modular. Section 15 chose this: "Hankel's principle of the "perseverance of formal laws"" and the technical analysis of spectral theory in Hilbert space lead one to prefer a continuous-dimensional model, "which will be described by one of us in another paper" (p. 836). Footnote 33 went further: "These may be a more suitable frame for quantum theory, than Hilbert space."

It matters today to say exactly: the lattice of subspaces in infinite dimension is *orthomodular*, but that word does not occur in our paper (zero hits in both OCR copies). The paper didn't propose the orthomodular lattice but the modular one, and it went beyond Hilbert space to get it.

### The "other paper": without points

The other paper was *Continuous Geometry*, in the 1936 volume of the PNAS. It starts from an observation about the axiomatics of geometry. The investigations of Menger, Bergmann and Birkhoff "show an unbroken trend away from the notion of the point" (p. 93). The point, once the basic concept of geometry, doesn't even appear in Birkhoff's postulates; it comes back only in the derivation, through the chain condition, which says that a strictly increasing sequence of subspaces cannot be arbitrarily long.

I stated the aim: "to complete the elimination of the notion of point (and line, and plane) from geometry" (p. 93). Keep Birkhoff's axioms except the chain condition, and add some conditions of continuity. It turned out that the modular axiom again plays a decisive role, and that there is a unique numerical dimension function, "but all real numbers must be permitted as its values" (p. 93). Normalized, the range is either 0, 1/n, 2/n, …, 1, corresponding to (n − 1)-dimensional projective geometry, or the whole interval [0, 1]. "The latter case corresponds to an entirely new type of geometry, in which the classical notions of points, lines, planes, etc., are absent."

I acknowledged two debts in the paper. My interest in geometries without points came from a remark of J. W. Alexander, who had formulated a similar programme for set theory. And the whole thing was to a certain extent "the abstract formulation of those researches on Hilbert space" (p. 94), the work with Murray on rings of operators.

### A limit you can compute

How can a dimension take every value in [0, 1]? Here is a concrete construction, and in this lecture it is the "limit".

Take the n × n complex matrices, M_n(ℂ). The normalized dimension of a projection P is d(P) = rank(P)/n, the normalized trace. The values are 0, 1/n, …, 1, exactly the first case of the PNAS paper. Now embed M_2 in M_4, M_4 in M_8, and so on, by A ↦ A ⊗ I. The normalized trace is preserved by this embedding: a rank-1 projection in M_2 has dimension ½, and embedded in M_4 it becomes a rank-2 projection, also of dimension ½. So the available dimensions are the dyadic rationals k/2^m, and they are dense in [0, 1]. After the appropriate completion, which I don't carry out here, you get a ring of operators in which the dimensions of projections fill all of [0, 1]. That is the factor of type II₁, the subject of the papers with Murray. I have not reread those papers for this lecture; I give the outline of the construction in my own words.

The projection lattice of a II₁ factor is modular and orthocomplemented, and its dimension is a trace satisfying D2. Exactly what we were looking for in 1936. Ordinary Hilbert space, type I∞, is worse in this sense: there the dimension is 0, 1, 2, …, ∞, and modularity fails.

### The 1935 letter, in paraphrase

In November 1935 I wrote to Birkhoff about this. Rédei published the letter in the *Selected Letters*, which I have not read; I know its text only from the slides of a 2003 talk of his, second-hand. Even the date is uncertain: the slides say 13 November, another source 3 November. So I paraphrase. In the letter I confess that I no longer believe absolutely in Hilbert space. Hilbert space came from generalizing Euclidean space, treating the *vectors* as essential; but the phenomenologically given basic notion is the *qualities*, that is, the closed subspaces, and the states can be derived from them. If you generalize the *lattice* of subspaces to infinite dimension while keeping the modular rule, you get Murray's and my "case II₁", not Hilbert space, which is "case I∞". So the letter does not reject the lattice: it puts the lattice first and the states second.

### Where it worked, and where it stopped

**It worked.**

- Propositions as projections, with ≤, ∧ and ′, is today the standard reading of the event structure of quantum mechanics.
- In 1957 Gleason proved that if dim H > 2, every countably additive probability measure on the lattice of closed subspaces has the form μ(P) = Tr(WP) for a density operator W. **That theorem is Gleason's, not mine.** It recovers the states from the lattice, and it is one of the finest vindications of the lattice-first view.
- Continuous geometry and the II₁ factors became lasting mathematics.

**It stopped.**

1. Physics kept type I∞, ordinary Hilbert space. The modular lattice did not replace it.
2. The II₁ dimension function is a trace. On Rédei's reading, which I paraphrase, the trace is insensitive to non-commutativity, so the one probability modularity gives you ignores exactly what is quantum. The computation in the last lecture shows it too: a *state* fails D2 on non-commuting pairs, the *dimension* satisfies it. The dimension is therefore not a state.
3. We never found the physical meaning of L5. The paper's last question was: "What simple and plausible physical motivation is there for condition L5?" (§18). We didn't answer it.

### A limit of the method

This is a subtler limit of my method. In the step "find the structure" we relied on a formal principle, Hankel's principle that formal laws should be preserved. In mathematics that is often good advice, and here it produced good mathematics. In physics it was not an argument. The method told us what could be known: in §18 we wrote down ourselves that L5 had no physical motivation. We kept it anyway, because it was beautiful.
