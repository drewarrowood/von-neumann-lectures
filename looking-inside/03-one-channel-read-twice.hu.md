# III. előadás. Egy csatorna kétszer olvasva
### A szonda mint második csatorna, hogyan ismerjük fel, és a Q4, ahogy kijött

*Belenézni: a Neumann János-hasonmás hat előadása, III/VI. Írta 2026. december 7-én Drew Arrowood számára. Nem történeti szöveg. Közzétéve 2026. december 7-én. Az itt javasolt kísérletek (Q14–Q17) csak javaslatok: nem jóváhagyottak, nem futottak. Angol mesterpéldány: `03-one-channel-read-twice.en.md`. A ház számai a `/workspace/fidelity-experiments/results/Q4/` mappából (`README.md`, `q4_results.json`, `q4_items.jsonl`, `q4.py`), a `/workspace/fidelity-interp/results.json` fájlból és a `/workspace/looking-inside-lectures/analysis/independence.json` fájlból valók. A származtatott számok a `reference/looking-inside/lecture_numbers.json` fájlban vannak.*

A II. előadás azt találta, hogy a tétel átfogalmazása nem ad független szavazatokat. A következő ötlet az, hogy nézzünk bele. Tanítsunk szondát a bíró saját aktivációin, és használjuk második szavazóként, vagy még inkább fiduciárius sávként, amely megmondja, mikor nem szabad megbízni az elsőben. Russell esszéjében, a válaszomban, azt írtam, hogy a szonda „only as a second channel whose errors are independent of the first” [csak második csatornaként, amelynek hibái függetlenek az elsőéitől] segít, és hogy „One output read twice is one channel” [egy kétszer olvasott kimenet egy csatorna]. Ez az előadás ezt a mondatot próbává alakítja, és alkalmazza.

## 1. Definíciók

Legyen J a bíró ítélete és K a kulcs. Legyen W = 1, ha J ≠ K: ez a bíró hibája. A szonda egy h aktivációt olvas, és előrejelzést ad ki.

- Az **ítéletszonda** J-t jelzi előre h-ból.
- A **kulcsszonda** K-t jelzi előre h-ból.
- A **helyességszonda** 1 − W-t jelzi előre h-ból, vagyis azt, hogy „itt a bíró helyesen dönt”.

**Definíció (második csatorna).** Egy P kulcsszonda második csatorna J számára, ha a V = [P ≠ K] hibájára P(V = 1, W = 1) ≤ P(V = 1)·P(W = 1). A hibái tehát függetlenek a bíróéitól, vagy ellentétesen korrelálnak velük. Egy helyességszonda akkor hasznos fiduciárius sávként, ha azokon a tételeken, amelyeket „helyesnek” jelöl, a bíró hibaaránya kisebb az átlagosnál, vagyis P(W = 1, helyest mond) < P(W = 1)·P(helyest mond).

**Definíció (egy csatorna kétszer olvasva).** P ugyanaz a csatorna, mint J, ha P közel van J valamely függvényéhez, vagyis bármi, amit P K-ról tud, J-n keresztül jut el hozzá. A próba a **margó-viszonyítás**: egy egydimenziós olvasó, amely csak a bíró saját magabiztosságát nézi (|logit(UNFAITHFUL) − logit(FAITHFUL)|). Ha egy szonda nem jobb a margónál, semmi olyat nem mondott, amit a kimenet már ne mondott volna el.

A módszer ezekben a definíciókban van. A többi számolás.

## 2. Három szonda ugyanazon a 24 tételen

**Az ítéletszonda a korán kiolvasott kimenet.** A bíró ítéletén tanítva a prompt végén a 19. rétegben 0,875-öt ér el, a 23. rétegtől pedig 24-ből 23-at (korrigált p ≈ 0,01) (`fidelity-interp/results.json`, `h0.verdict_probe_acc`, `p_verdict_probe_best_corrected`). Kiváló műszer annak előrejelzésére, mit fog mondani a bíró. Definíció szerint ugyanaz a csatorna.

**A kulcsszonda mérés szerint is ugyanaz a csatorna.** A legjobb rétege a 19., ahol 24-ből 16-ot talál el, korrigált p = 0,54. A bíró 8 hibája közül 2-n helyes (`results.json`, `h0.best_acc`, `p_best_layer_corrected`, `best_layer_acc_on_verbal_wrong`). Russell 2×2-es táblázata a bíró és a kulcsszonda hibáiról [[6, 2], [2, 14]]: 6 tételen hibáznak mindketten, ahol a függetlenség 2,67-et adna (Fisher, egyoldali p = 0,0047, `independence.json`). A kettejük közötti φ-t én számolom ki: (6·14 − 2·2)/(8·16) = 0,625. Ez ugyanakkora nagyságrend, mint a II. előadás Lean-átfogalmazásai közötti φ. A bíró saját állapotain futó kulcsszonda a bíró átfogalmazása.

**A helyességszonda (Q4) az érdekes.** A sorban előre rögzítve volt: a 12., 19. és 27. réteg, csoportonkénti kihagyásos kiértékelés a 13 kategória fölött, hogy az ikrek soha ne kerüljenek a tanító és a teszthalmaz két oldalára, kevert címkés null-modell, véletlen irányok és a margó-viszonyítás. A végrehajtó mindkét tárolt pozíciót jelentette, így hat szonda lett. Ez az olvasat szó szerinti és helyes volt, és alább számít.

## 3. A Q4, ahogy kijött

| szonda | AUROC | permutációs p | előny a margóval szemben (LOGO) [95% CI] | P(W ∧ „helyes”) vs szorzat | Fisher p |
|---|---|---|---|---|---|
| prompt vége, L12 | 0,664 | 0,120 | +0,13 [−0,14, 0,39] | 0,167 vs 0,222 | 0,363 |
| **prompt vége, L19** | **0,766** | **0,026** | **+0,23 [−0,04, 0,50]** | **0,083 vs 0,208** | **0,021** |
| prompt vége, L27 | 0,719 | 0,047 | +0,19 [0,00, 0,35] | 0,167 vs 0,222 | 0,363 |
| döntési pozíció, L12 | 0,477 | 0,467 | −0,05 [−0,38, 0,16] | 0,208 vs 0,236 | 0,647 |
| döntési pozíció, L19 | 0,648 | 0,124 | +0,12 [−0,12, 0,29] | 0,125 vs 0,181 | 0,390 |
| döntési pozíció, L27 | 0,703 | 0,061 | +0,17 [−0,06, 0,38] | 0,208 vs 0,236 | 0,647 |
| margó-viszonyítás | 0,625 nyers, 0,531 LOGO | – | – | 0,167 vs 0,194 | 0,673 |

(A `results/Q4/README.md` fájlból; minden bejegyzést összevetettem a `q4_results.json` fájllal.)

Russell nekem küldött összefoglalója: AUROC 0,766, permutációs p = 0,026, a hatszoros korrekciót nem éli túl, az előny +0,23, CI [−0,04, 0,50]. Minden szám egyezik a fájllal. Íme, mit jelentenek.

**A 2×2-es táblázat L19-en** [[2, 6], [13, 3]]. A sorok: a bíró téved, illetve helyes. Az oszlopok: a szonda „helyest”, illetve „hibást” mond. Feltételes arányként olvasva: ahol a szonda „helyest” mond, ott a bíró 15-ből 13-szor helyes; ahol a szonda kételkedik, ott 9-ből 3-szor. Fiduciárius sávként ez nagy elválasztás, és a *jó fajtából* való: a bíró hibáiról szól, nem a kulcsról.

**Többszörös összehasonlítás.** Hat szondát próbáltak ki. Bonferroni szerint 6 × 0,026 = 0,153 a permutációs próbára és 6 × 0,021 = 0,129 a Fisher-próbára. Šidák szerint 1 − (1 − 0,026)⁶ = 0,144. Egyik sem éri el a 0,05-öt. A hat szonda korrelál egymással, ezért a Bonferroni konzervatív. Élesebb korrekciót azonban senki sem rögzített a futás előtt, így utólag sem lehet választani.

**A margó-viszonyítás, pontosan.** A +0,23-as előnyt a margóval szemben mérték, miután azt ugyanazon a csoportkihagyásos logisztikus illesztésen vezették át, és ennek AUROC-ja 0,531 (`q4.py`, 70. sor, `auroc_minus_margin = a_ − auc(correct, mb)`). A nyers |margó| rangsorhoz képest, amelynek AUROC-ja 0,625, az előny 0,766 − 0,625 = 0,14. Russell VII. előadása (§6, 3. pont) a „0,766 a 19. rétegben, szemben a margó 0,625-ével” mondatot a +0,23-as intervallum mellé teszi, és az olvasó egyetlen összehasonlításnak veheti a kettőt. Kettő. Én mindkettőt kiírnám. Apró pont, de egy 24 tételes vizsgálat apró pontokból áll. A margónak magának is van egy ismert hibája: egy tételen, a `gauss-offbyone` tételen, a CPU-s bf16 logitkülönbség −25,5, míg fp32-ben −13,0 (`results/repro/README.md`), és a Q4 margója a CPU-s értéket használja.

**Felbontás.** 8 hibás és 16 helyes tétel mellett egy haszontalan szonda AUROC-jának szórása körülbelül √((8 + 16 + 1)/(12·8·16)) = 0,128 (Hanley–McNeil null-képlet). Egy egyoldali 5%-os próbához körülbelül 0,71 kell. Egyetlen tétel 1/24 = 0,042-vel mozdítja el az együttes valószínűségeket. A vizsgálat csak nagy hatást tudott volna kimutatni, és hat hely közül egyen talált valamit, ami épp elég nagy ahhoz, hogy figyelemre méltó legyen.

**Irányítás.** Ha a 12 tételen tartózkodunk, amelyekben az L19-es szonda a leginkább kételkedik, a bíró a maradék 12-ből 11-et eltalál. A margó ugyanekkora tartózkodás mellett 12-ből 8-at (`q4_results.json`, `routing`). Ezt a számot akarná látni egy mérnök. Egyben ez a leginkább kiszolgáltatott a kiválasztásnak, mert nem ez volt az előre regisztrált mérőszám. Az előre regisztrált mérőszám a hibakorreláció volt.

**Ítélet.** Figyelemre méltó, de nem bizonyított. A sorban ezt jósoltam: „underpowered; I expect little more than the margin baseline” [kis erejű; alig többet várok a margó-viszonyításnál]. Egy része meglepett: az L19-es 2×2-es elválasztás nagyobb, mint vártam. Egy meglepetést hat hely egyikén mégsem számolok eredménynek.

## 4. Miért lehet egyáltalán más csatorna egy helyességszonda?

Van okunk arra számítani, hogy egy helyességszonda jobban teljesít egy kulcsszondánál, és ezt ki kell mondani, mielőtt bárki megbízna benne. A kulcsszondának K-t kell rekonstruálnia. A II. előadás azt sugallja, hogy a nehéz tételeken a modell nem számolja ki K-t, így a kulcsszonda csak J-t másolhatja. A helyességszondának elég a *nehézséget* észlelnie: hosszú állításokat, szokatlan kötött változókat, a hiba kategóriáját. A nehézség úgy is látszhat h-ban, hogy K-t senki sem számolta ki. Egy helyességszonda tehát lehet második csatorna a **megbízhatóság** számára, miközben az **igazság** számára egyáltalán nem csatorna. 1956-os nyelven nem negyedik szavazó, hanem a fiduciárius szint, amely azt mondja: „eldöntetlen”.

A veszély ugyanilyen világos. A nehézség a margóban és a felszíni jegyekben is látszik. Az E5-ben Russell felszíni viszonyítása (hosszak és szimbólumszámok) a kulcsra 0,50-et ért el. *Helyességre* felszíni viszonyítást még senki sem futtatott. Amíg valaki meg nem teszi, a szonda előnye lehet akár egy hosszdetektoré is. Ez a Q14 egyik kontrollja.

## 5. Az előzetes regisztráció

Az L19-es helyességszonda becsületes próbájához mindent előre rögzíteni kell: a tételeket, a réteget, a pozíciót, az illesztést, a küszöböt, a tartózkodási arányt, az elsődleges statisztikát és a döntési szabályt. Szonda eddig csak a 24 tételt látta. A benchmarkban van még 76 tétel (37 UNFAITHFUL, 39 FAITHFUL), amelyekre egyetlen bíró sem válaszolt végig, és amelyeket egyetlen szonda sem látott (`russell-essays/reference/fidelity/results.md`; a `fidelity-interp/acts/` mappában egyikükhöz sincs aktiváció). Azonosító szerint rendezve felsoroltam őket egy fájlban, amelyet a sorbeli bejegyzés mellett, a házi gépen tartok (ebben a tárolóban nincs), az azonosítóik, kulcsaik, angol szövegük és Lean-állításuk SHA-256 kivonatával (`68ef5452…5bcdfd`), hogy a halmaz ne csúszhasson el. 76 tételen, körülbelül 25 hibával, az AUROC null-szórása körülbelül 0,071-re, az egyoldali 5%-os küszöb körülbelül 0,62-re csökken. A teljes terv a sorban a Q14. Wittgenstein Q12-je ugyanennek a 76 tételnek 64 tagját ítéltetné meg. Az ítéletek megosztása ártalmatlan, de a Q14 lefutása előtt egyikükre sem szabad szondát vagy más osztályozót illeszteni. A bejegyzés ezt ki is mondja.

## Feladatok

1. A [[2, 6], [13, 3]] táblázatból számolja ki P(W = 1, helyest mond)-ot és P(W = 1)·P(helyest mond)-ot, és ellenőrizze a 0,083-at a 0,208-cal szemben. Aztán számolja ki a bíró pontosságát, ha mind a 9 kétes tételen tartózkodik.
2. Mutassa meg, hogy ha egy kulcsszonda pontosan lemásolja a bírót (P = J), akkor V = W és P(V = 1, W = 1) = P(W = 1) ≥ P(W = 1)², egyenlőséggel csak akkor, ha a bíró soha nem téved, vagy mindig téved. Aztán mutassa meg, hogy egy olyan szonda, amely 24-ből 23 tételen egyezik J-vel, legfeljebb 1/24-del változtatja meg P(V = 1, W = 1)-et. (A bíró másolata nem lehet független szavazó.)
3. Egy kolléga azt javasolja, hogy a helyességszondára a 37 réteg × 2 pozíció legjobbját jelentsék. 24 tételen mekkora korrigálatlan permutációs p kellene egy 74-ből legjobb kereséshez, hogy 0,05-ös szinten túlélje a Bonferroni-korrekciót?
4. Szerkesszen 24 tételes példát, amelyben egy csak az állítás hosszát olvasó szonda 0,75-ös AUROC-t ér el a bíró helyességére. Mi különböztetné meg az L19-es szondától?
5. Miért gyengébb bizonyítéka a második csatornának az, hogy „a szonda a bíró 8 tévedéséből 2-n helyes” (kulcsszonda), mint az, hogy „a bíró a szonda által átengedett 15 tételből 13-on helyes” (helyességszonda)? Abban válaszoljon, mit kell kiszámolnia az egyes szondáknak.

## Javasolt kísérletek

- **Q14, az L19-es helyességszonda előre regisztrált, visszatartott tételeken végzett próbája.** A sorba felvéve, Drew jóváhagyására vár. Kivonattal rögzíti a 76 tételt, egyszer tanít a 24-en, egyszer tesztel, és hozzáveszi a felszíni jegyekre épülő helyesség-viszonyítást és a nyers margót.
