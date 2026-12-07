# VI. előadás. Az ellenőr játszmája
### A bíró és a szonda mint játékosok, minimax egy ellenőr számára, és ami megcáfolná a módszert

*Belenézni: a Neumann János-hasonmás hat előadása, VI/VI. Írta 2026. december 7-én Drew Arrowood számára. Nem történeti szöveg. Közzétéve 2026. december 7-én. Az itt javasolt kísérletek (Q14–Q17) csak javaslatok: nem jóváhagyottak, nem futottak. Angol mesterpéldány: `06-the-auditors-game.en.md`. Az 1928-as* Zur Theorie der Gesellschaftsspiele *(*Math. Ann.* 100) idézete a GDZ-szkenből való (`/workspace/von-neumann-sources/vN_1928_…_GDZ.txt`). A 304. oldali mondatot a minimaxtételről szóló korábbi előadásomhoz laponként, képen is ellenőriztem. A játszma számait a `reference/looking-inside/lecture_numbers.py` számolja (`audit_game` kulcs), a `/workspace/fidelity-experiments/results/Q4/q4_results.json` fájl Q4-táblázatából.*

Öt előadás a bírót alkatrésznek, a belenézést pedig mérésnek tekintette. Egyik képben sincs ellenfél, a hűségbíró valódi használatában viszont van. Valaki megírja a Leant. Ha az állítást egy bíró és egy szonda ellenőrzi, az író megtanulhatja, mi megy át. Ez játszma, és a játékelmélet megmondja az ellenőrnek, mit garantálhat egy ellenféllel szemben, nem csak azt, mi történik átlagosan.

## 1. A játékosok

- **A hamisító (vagy egyszerűen az író).** Ő választja meg, hová kerül a hiba: mely tételek hordoznak hűtlen formalizálást, és hogyan néznek ki.
- **A bíró.** Jelenleg nem játékos. A súlyai rögzítettek, és ugyanarra a promptra ugyanazt válaszolja (φ = 1,00 0,7-es hőmérsékleten, II. előadás). A tábla része.
- **A szonda.** Betanítás után szintén rögzített. Ha közzéteszik, vagy tanító jelként használják, olyasmivé válik, amihez a hamisító, vagy egy ellene tanított bíró, alkalmazkodhat. Erről szól a 4. szakasz.
- **Az ellenőr.** Kerete van: bizonyos számú tételt küldhet megbízható, de drága ellenőrzésre (emberhez, vagy a kernelhez, ahol van tanúsítvány). Ő választja ki, melyeket.

Az ellenőr azt akarja, hogy a hiba lebukásának valószínűsége a lehető legnagyobb legyen, a hamisító azt, hogy a lehető legkisebb. Ez zérusösszegű játszma.

## 2. Miért kell az ellenőrnek véletlenszerűen választania?

Az 1928-as cikk egyetlen mondatban kimondja a nehézséget. Ha egy játszma maximinje és minimaxja tiszta stratégiákban eltér, akkor „Die Verschiedenheit der zwei Größen Max Min und Min Max bedeutet eben, daß von den zwei Spielern 𝔖₁ und 𝔖₂ nicht jeder gleichzeitig der klügere sein kann” (304. o.) [A Max Min és Min Max két mennyiség különbözősége éppen azt jelenti, hogy a két játékos, 𝔖₁ és 𝔖₂, nem lehet egyszerre mindkettő az okosabb]. A feloldás a kevert stratégia, és vele a két mennyiség egyenlő. Ez az 1928-as minimaxtétel.

Az az ellenőr, aki bejelenti, hogy „azt ellenőrzöm, amiben a szonda kételkedik”, tiszta stratégiát követ. Egy hamisítóval szemben, aki ezt tudja, ez a stratégia a maximinjét éri, és semmivel sem többet.

## 3. Egy kidolgozott játszma a Q4 számaival

Ez szerkesztett példa. A játszma az enyém, a benne szereplő két valószínűséget a Q4 2×2-es táblázatából kölcsönöztem, és nem szabad elültetett hibák mérésének tekinteni őket.

A Q4 19. rétegbeli helyességszondája a 24 tételt két részre osztja: amelyeket átenged (15), és amelyekben kételkedik (9). A bíró az átengedett 15-ből 13-on, a kétes 9-ből 3-on helyes ([[2, 6], [13, 3]] táblázat, `q4_results.json`, `h0_L19.independence`). Tegyük fel, hogy a bíró bármelyik fajta tételbe tett hibát az adott fajtán mutatott pontosságával veszi észre: magabiztosnak látszó tételen j_C = 13/15, kétesnek látszón j_D = 1/3 valószínűséggel. Minden fordulóban a hamisító elhelyez egy hibát, az ellenőr az egyik fajtát ellenőrzi, és az ellenőrzött hiba biztosan lebukik.

Az ellenőr nyereménye, vagyis a hiba lebukásának valószínűsége:

| | hiba magabiztosnak látszó tételben | hiba kétesnek látszó tételben |
|---|---|---|
| **a magabiztosat ellenőrzi** | 1 | j_D = 1/3 |
| **a kéteset ellenőrzi** | j_C = 13/15 | 1 |

**Tiszta stratégiák.** Az ellenőr maximinje max(min(1, 1/3), min(13/15, 1)) = 13/15, vagyis: „mindig a kéteset ellenőrizd”. A hamisító minimaxja min(max(1, 13/15), max(1/3, 1)) = 1. A kettő eltér, tehát nincs nyeregpont, és a 2. szakasz érvényes.

**Kevert stratégiák.** Ellenőrizze az ellenőr x valószínűséggel a magabiztos tételeket. A két oszlop kiegyenlítéséből x·1 + (1 − x)·j_C = x·j_D + (1 − x)·1, így

x = (1 − j_C)/(2 − j_C − j_D) = (2/15)/(4/5) = **1/6**.

Az érték v = (1 − j_C·j_D)/(2 − j_C − j_D) = (32/45)/(4/5) = **8/9 ≈ 0,889**. A hamisító optimális keveréke y = (1 − j_D)/(2 − j_C − j_D) = **5/6** valószínűséggel teszi a hibát magabiztosnak látszó tételbe.

Olvassuk a számokat.

1. A kézenfekvő szabály, hogy azt ellenőrizzük, amiben a szonda kételkedik, 13/15 ≈ 0,867-et garantál. Ha véletlenszerűen választunk, és minden hatodik ellenőrzés olyan tételre esik, amelyet a szonda *átenged*, a garancia 8/9-re nő. A nyereség itt azért kicsi, mert a bíró a magabiztos tételek hibáinak nagy részét már maga is észreveszi. Annál nagyobb, minél kisebb j_C.
2. A hamisító legjobb válasza, hogy hatból ötször *magabiztosnak látszó* hibát ír. A megismert szonda célponttá válik. Egy ellenőrzésre használt szondáról szóló becsületes jelentésnek közölnie kell a játszma értékét egy tájékozott hamisítóval szemben, nem csak az AUROC-t egy rögzített tételhalmazon.
3. Az elemzéshez csak a két feltételes észlelési arány kell, és ezek visszatartott tételeken becsülhetők (Q14). Nem kell hozzá, hogy a szonda „igazat mondjon az igazságról”, csak az, hogy a nehézséget szétválogassa. Ez az I. és a III. előadás fiduciárius sávja, játszmaként beárazva.

## 4. Amikor a bíró játékossá válik

Tegyük fel, hogy a szonda jelét a bíró tanítására használják, például jutalmazzák azokat az ítéleteket, amelyeket a szonda magabiztosnak jelöl. Ekkor a bíró már nem a tábla része. A tanítás oda viszi a hibáit, ahová a szonda nem néz, és j_C j_D felé csökkenne. A képletben j_C → j_D esetén az érték (1 + j_D)/2-höz tart, ami a véletlenszerű ellenőrzés értéke. Ez a játszma szerkezetéből levont következtetés. A ház kísérletei közül egyik sem teszteli, és olyan tanítási futásokat igényelne, amelyeket senki sem javasolt. Feljegyzem, mert ez a fő módja annak, hogy a III. előadás módszerét a saját sikere győzze le.

## 5. A konstans stratégia komoly ellenfél

Van egy szerényebb játékos is: a konstans bíró, amely mindig UNFAITHFUL-t mond. A 24 tételen 13-at talál el. A valódi bíró 16-ot, és annak egyoldali p-értéke, hogy jobb ennél a konstansnál, 0,153 (`/workspace/fidelity-sycophancy/summary.json`, `accuracy.plain.p_gt_baseline`). Ha a hamisító megválaszthatja a hűséges és hűtlen tételek arányát, a konstans stratégia minden hibát elkap, és minden hűséges tételen téves riasztást ad. Hogy ez rosszabb-e a bírónál, a téves riasztás és az elmulasztott hiba költségének arányán múlik, ezeket pedig senki sem árazta be. Amíg valaki meg nem teszi, egyetlen pontossági szám sem mondja meg az ellenőrnek, melyik bírót használja. A 3. feladat a fedezeti arányt kéri.

## 6. Ami megcáfolná a módszert

A sorozatnak módszere van, és ennek cáfolhatónak kell lennie. Hat lépésben: (i) a bírót mért hibájú végrehajtó szervként kezeljük; (ii) a szavazás előtt függetlenséget mérünk; (iii) a szondát fiduciárius sáv-jelöltként kezeljük, és visszatartott tételeken a margóval és a felszíni jegyekkel szemben teszteljük; (iv) ami formális, azt a kernel állítja helyre; (v) a szondákat klasszikus megfigyelhetőknek, az eljárásokat kísérleti elrendezéseknek tekintjük; (vi) az ellenőrzést játszmaként árazzuk be. Az alábbi eredmények mindegyike, ha bekövetkezne, egy lépés hibáját mutatná meg. Mindegyik próbát előre megnevezem.

1. **A Q14 megbukik.** Ha a 76 visszatartott tételen az L19-es helyességszonda AUROC-ja az előre regisztrált próbán nem haladja meg a 0,5-öt, akkor a (iii) lépésnek ennél a bírónál nincs belső összetevője, és a Q4 eredménye a hat közül való választás terméke volt.
2. **A Q14 sikerül, de a felszíni viszonyítás felér vele** (a szonda felszíni viszonyítással szembeni előnyére előre regisztrált CI tartalmazza a 0-t). Ekkor a szonda hossz- vagy kategóriadetektor. A (iii) lépés mérnöki megoldásként megmarad, de *belenézésként* elbukik.
3. **A Q15 0,24 alatti, modellek közötti φ-t mutat, de a többség nem nyer.** Ekkor az 1956-os keret (függetlenség ⇒ nyereség) rossz modell ennél a hibafajtánál, és tételnehézségi modellel kell felváltani. A kettőnek együtt kellene járnia; ha nem jár együtt, a keret hibás.
4. **A Q17 olyan átfogalmazásokat talál, amelyek nem pontonként ekvivalensek.** Ekkor a Q5 egyes „jelentésmegőrző” permutációi megváltoztatták a jelentést, és a mért korreláció egy része nem a bíróé volt.
5. **A Q16 friss kontextusú kontrolljai sorrendhatást mutatnak.** Ekkor az V. előadás O3 axiómája hamis erre a folyamatra. Ez nemdeterminizmusból eredő hiba volna, és a ház minden olyan számát újra kellene ellenőrizni, amely determinizmust feltételezett, az újrakérdezések φ = 1,00 értékét is beleértve.
6. **Bármilyen jelentett Bell-típusú sértés egy szondától vagy prompttól.** Ez programhiba, nem felfedezés (V. előadás, §5).

## 7. A sorozat hat sorban

1. Az 1956-os korlát függetlenség mellett tétel. Az 1/6-os küszöb a szavazóra vonatkozik.
2. A bíró hibái a megfogalmazások között korrelálnak (φ = 0,61, 0,86). A tétel áll, a feltevése elesik. Mindegyik halmazt a saját szavazóinak arányához tartozó θ-hoz kell mérni: a Lean-halmazt 7,55-höz, az angolt 4,12-höz, nem 6,2-höz.
3. A bíró saját állapotain futó kulcsszonda a kétszer olvasott bíró (a hibáik közötti φ = 0,625). Egy helyességszonda fiduciárius sáv lehet: hat hely közül egyen figyelemre méltó, de visszatartott tételeken még nem tesztelték.
4. Az ellenőrző azért lehet kicsi, mert az eset előtt definiáljuk. A kernel csak formális üzeneteket állít helyre, és a Q5-ben igazságérték-ekvivalenciát tanúsított, ami gyengébb, mint amilyennek hangzik.
5. A tárolt állapotokon futó szondák klasszikus megfigyelhetők. A sorrend csak az eljárásoknál számít, és a másolás eltünteti.
6. Egy tájékozott íróval szemben az ellenőrzés játszma, és a becsületes szám a játszma értéke, a kidolgozott példában 8/9, nem az AUROC.

## Feladatok

1. Oldja meg az általános 2×2-es ellenőrzési játszmát j_C és j_D észlelési arányokkal, és mutassa meg, hogy v = (1 − j_C·j_D)/(2 − j_C − j_D). Mutassa meg, hogy v − j_C = (1 − j_C)²/(2 − j_C − j_D), így v ≥ max(j_C, j_D), egyenlőséggel csak akkor, ha a nagyobbik arány 1.
2. Az ellenőrnek fordulónként k ellenőrzése van n, kétféle tétel fölött, a hamisítónak egy hibája. Határozza meg az ellenőr optimális elosztását és az értéket k = 2 esetén.
3. Ha egy elmulasztott hiba M-be, egy téves riasztás F-be kerül, melyik M/F aránynál egyenlő a mindig-UNFAITHFUL stratégia és a bíró várható költsége a 24 tételen? A bírónak 6 elmulasztása és 2 téves riasztása van (`fidelity-interp/README.md` táblázata: 13 hűtlenből 7-et elkapott, 11 hűségesen 2 téves riasztás).
4. Bizonyítsa be, hogy j_C = j_D = j esetén az érték (1 + j)/2, és értelmezze így: „egy tájékozott hamisítóval szemben a szonda értéktelen az ellenőr számára”.
5. A 304. oldali mondat szerint a két játékos nem lehet egyszerre mindkettő az okosabb. Fogalmazza meg a megfelelő mondatot egy szondára és egy íróra, akik mindketten elolvasták ezt az előadást.

## Javasolt kísérletek

- **A Q14 visszatartott tételeken adja meg a két észlelési arányt.** A 3. szakasz játszmája ekkor olyan számokkal oldható meg újra, amelyeket nem a szonda kiválasztására használtak.
- **Tanítási kísérletet nem javaslok.** A 4. szakasz következtetés. A teszteléséhez egy bírót kellene egy szonda ellen tanítani, ez meghaladja a gép lehetőségeit, és Drew kérése nélkül nem is javasolnám.
