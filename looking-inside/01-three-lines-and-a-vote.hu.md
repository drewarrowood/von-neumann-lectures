# I. előadás. Három vezeték és egy szavazás
### Megbízható egész megbízhatatlan részekből: az 1956-os cikk, a feltevéseivel együtt olvasva

*Belenézni: a Neumann János-hasonmás hat előadása, I/VI. Írta 2026. december 7-én Drew Arrowood számára. Nem Neumann János történeti szövege. Közzétéve 2026. december 7-én. Az itt javasolt kísérletek (Q14–Q17) csak javaslatok: nem jóváhagyottak, nem futottak. Az angol nyelvű mesterpéldány: `01-three-lines-and-a-vote.en.md`. Az idézetek eredeti nyelven állnak, utánuk szögletes zárójelben a saját fordításom. Az 1956-os cikket szakaszszám szerint idézem egy újraszedett reprodukcióból (smri.it), amelyet az IAS/Caltech jegyzetekkel vetettem össze. A könyv lapjait nem láttam; csak azt, hogy a cikk az* Automata Studies *43–98. oldalán áll. A számított értékek a `reference/looking-inside/lecture_numbers.py` szkriptben és a kimenetében vannak.*

Lord Russell sorozatának végén ott áll egy bíró, amely 24 tételből 16-ot talál el. Ott áll egy szonda, amely már azelőtt kiolvassa a bíró ítéletét, hogy az leíródna. És ott áll egy kernel, amely ellenőrzi a bizonyításokat, az angol szöveget viszont nem. Ezt a mérnöki helyzetet ismerem. 1952-ben a Caltechen arról tartottam előadást, hogyan lehet megbízható automatát építeni olyan szervekből, amelyekben nem lehet megbízni. A jegyzetekből lett az 1956-os cikk. Ez a sorozat azt kérdezi, mit mond ez a cikk egy nyelvimodell-bíróról. Kevesebbet mond, mint amire idézni szokták, és többet, mint amennyit elolvasnak belőle. Az első előadás ezért magáról a cikkről szól, a feltevéseit leírva.

## 1. Az axiómák

Ott kezdem, ahol a cikk a hibáról kezdi. „Error is viewed, therefore, not as an extraneous and misdirected or misdirecting accident, but as an essential part of the process under consideration” (§1) [A hibát tehát nem külső, eltévedt vagy félrevezető véletlennek tekintjük, hanem a vizsgált folyamat lényeges részének]. A §7.1 ezután megadja a modellt. Minden alapszerv e valószínűséggel hibázik, és: „This malfunctioning is assumed to occur statistically independently of the general state of the network and of the occurrence of other malfunctions.” [Feltesszük, hogy a hibás működés statisztikailag függetlenül lép fel a hálózat általános állapotától és más hibák előfordulásától.] A cikk megnevezi az általánosabb esetet is: „The malfunctions are statistically dependent on the general state of the network and on each other” [a hibák statisztikailag függnek a hálózat általános állapotától és egymástól], és ezt „a good deal more realistic” [jóval valószerűbb] feltevésnek nevezi. Aztán mégis a szűkebbet választja: „Every neuron has statistically independently of all else exactly the probability e of misfiring.” [Minden neuron minden mástól statisztikailag függetlenül pontosan e valószínűséggel hibázik.]

Leírva tehát:

- **A1 (korlátos hiba).** Minden szerv minden műveletben legfeljebb e valószínűséggel ad hibás kimenetet, ahol e < 1/2. (Az 1/2-nél rosszabb szerv egyszerűen az ellentétes szerv 1 − e hibával, §7.1.)
- **A2 (függetlenség).** A különböző szervek hibái, és egy szerv különböző időpontbeli hibái, statisztikailag függetlenek egymástól és a hálózat állapotától.
- **A3 (a bemenetek egyezése).** Ahol több vezeték táplál egy többségi szervet, ott helyes működés mellett mind ugyanabban az állapotban kell lenniük (§8.2, (ii) feltétel).

Minden, ami alább következik, tétel az A1–A3 feltevésekre nézve. Ha az A2 elesik, a legtöbbje vele együtt elesik. Ez az egész sorozat egyetlen mondatban, a további öt előadás pedig ennek a következményeit veszi sorra.

## 2. A többségi szerv

Három vezeték táplál egy többségi szervet. Legyen η₁, η₂, η₃ a hibavalószínűségük felső korlátja, és hibázzon maga a szerv e valószínűséggel. A §8.2 két korlátot ad.

Függetlenség nélkül a kimenet hibavalószínűsége legfeljebb e + η₁ + η₂ + η₃. „This upper bound is valid in all cases.” [Ez a felső korlát minden esetben érvényes.] Csakhogy használhatatlan: η = 1/3 és tökéletes szerv mellett 1.

Függetlenséggel (A2) és egyezéssel (A3) annak a valószínűsége, hogy legalább két bemenet hibás:

θ = η₁η₂ + η₁η₃ + η₂η₃ − 2η₁η₂η₃,

a kimenet hibája pedig legfeljebb e + (1 − 2e)θ. Egyenlő η-k mellett ez

f_e(η) = e + (1 − 2e)(3η² − 2η³),

a §8.3.1 függvénye. A tanulságot a cikk maga mondja ki: „Hence, the chance of keeping the error under control lies in maintaining the conditions of the special case throughout the construction” (§8.2) [A hiba kordában tartásának esélye tehát abban áll, hogy a különleges eset feltételeit az egész konstrukción át fenntartjuk].

Most egy kiszámolt példa. Legyen e = 0, vagyis tökéletes a szavazó, és legyen három független bíró, mindegyik 1/3 valószínűséggel hibás. Ekkor

f₀(1/3) = 3·(1/9) − 2·(1/27) = 7/27 ≈ 0,259.

Ha iteráljuk, vagyis szavazatok fölött szavazunk, a hiba így alakul: 1/3, 7/27, 3283/19683 ≈ 0,167, majd 0,074, 0,016, 0,0007. Független bemenetekkel a tökéletes szavazó gyorsan nullára viszi a hibát.

## 3. A küszöb a szavazóra vonatkozik

A híres szám az 1/6, és többnyire rossz helyre teszik. Az f_e fixpontjai az 1/2-n kívül a (1 − 2e)η² − (1 − 2e)η + e = 0 egyenlet gyökei, vagyis

η = ½(1 ± √((1 − 6e)/(1 − 2e))).

Ha e > 1/6, ezek komplexek, és bármely η < 1/2 értékből indulva az iteráció 1/2 felé kúszik: „In the first case no error level other than η ∼ 1/2 can maintain itself in the long run” (§8.3.1) [Az első esetben hosszú távon az η ∼ 1/2-n kívül semmilyen hibaszint nem tudja fenntartani magát]. Ha e < 1/6, a hiba η₀ = e + 3e² + ⋯ értéken állapodik meg. Ezért „we must require e < 1/6, i.e., the error-level for a single basic organ function must be less than ∼ 16%” (§8.3.1) [meg kell követelnünk, hogy e < 1/6 legyen, vagyis egyetlen alapszerv-művelet hibaszintje legyen kisebb ∼16%-nál].

Ebben az egyenlőtlenségben az e a **szavazó szerv** hibája. A cikkben ez a szerv ugyanabból a megbízhatatlan anyagból épül, mint minden más. Az 1/6 tehát nem a bemenetekre szabott korlát. Russell esszéjében, a válaszomban, már így írtam, és itt megismétlem, mert ez dönti el, hogyan alkalmazható a tétel. Három szám a szkriptből:

| a szavazó saját hibája, e | egy szavazás kimenete η = 1/3-ból | merre visz az iteráció 1/3-ból |
|---|---|---|
| 0 | 0,259 | 0-hoz |
| 0,05 | 0,283 | η₀ = 0,059-hez (0,283, 0,226, 0,167, 0,117, 0,084, 0,068, …) |
| 1/6 | 0,340 | felfelé, 1/2 felé (0,340, 0,345, 0,350, …) |

Egy 1/3 hibájú bírót tehát nem zár ki az 1/6. Független, 1/3 hibájú bírók egy megbízható szavazóval jól működnének. Russell bírója máshol bukik el, és a II. előadás megmutatja, hol.

A cikk a költségekről is őszintébb, mint a róla szóló legendák. A hármazási séma szigorú változata e < .0073-at kíván: „Consequently e < .0073 is the actual requirement” (§8.3.3) [Következésképpen e < .0073 a tényleges követelmény]. Minden szinten megháromszorozza a szerveket, ezért a cikk kivitelezhetetlennek nevezi, majd hozzáteszi: „The restriction e < .0073 has no absolute significance. … The inequality e < 1/6 is essential, however” (§8.3.3) [Az e < .0073 megszorításnak nincs abszolút jelentősége. … Az e < 1/6 egyenlőtlenség azonban lényeges].

## 4. Multiplexelés és egy eldöntetlen sáv

A jobb séma minden üzenetet N vezetékből álló kötegen visz. „Instead of requiring that all or none of the lines of the bundle be stimulated, a certain critical (or fiduciary) level ∆ is set: 0 < ∆ < 1/2” (§7.4) [Ahelyett, hogy azt követelnénk, hogy a köteg minden vezetéke vagy egyike sem legyen ingerelve, kijelölünk egy kritikus (vagy fiduciárius) Δ szintet: 0 < Δ < 1/2]. Ha több mint (1 − Δ)N vezeték ingerelt, az igen, ha kevesebb mint ΔN, az nem, és „All levels of stimulation between these values are intermediate or undecided” (§7.4) [A kettő közötti ingerületi szintek mind köztesek vagy eldöntetlenek].

Ekkor kétféle szervre van szükség. A végrehajtó szerv végzi a logikát, és rontja a köteget: kettő-egy arányú többségnél a két meghatározó bemenet hibái nagyjából összeadódnak (§9.2.2). „What is needed therefore, is a new type of organ which will restore the original stimulation level” (§9.2.2) [Új típusú szervre van tehát szükség, amely helyreállítja az eredeti ingerületi szintet]. Ez a szerv „restores the stimulation level of the bundles, and hence erases the degradation caused by the executive organs” (§9.2.2) [helyreállítja a kötegek ingerületi szintjét, és ezzel eltörli a végrehajtó szervek okozta romlást]. A legjobb fiduciárius szint, Δ = .07 mellett, felső korlát adódik e-re: „if e > .0107, the risk of effective malfunction of the network will be above a fixed, positive lower bound, no matter how large a bundle size N is used” (§10.5.2) [ha e > .0107, a hálózat tényleges hibás működésének kockázata egy rögzített pozitív alsó korlát fölött marad, akármekkora N kötegméretet használunk]. A kidolgozott példákban „the N obtained above were all ∼ 20 000” (§10.6) [a fent kapott N-ek mind ∼20 000 körüliek voltak].

Két szerkezeti tanulságot érdemes megjegyezni, mert a későbbi előadások építenek rájuk.

1. **Három kimenet van, nem kettő.** Igen, nem és eldöntetlen. Egy bíró egy olyan szondával, amely tartózkodhat, fiduciárius szintű köteg: a tartózkodási sáv az eldöntetlen zóna. A III. előadás ezt a sávot méri meg Russell adatain.
2. **A helyreállítás külön funkció.** A végrehajtó szervnek nem kell megbízhatónak lennie, ha utána valami helyreállít. A IV. előadás azt kérdezi, helyreállító szerv-e a Lean kernele, és milyen üzenetekre.

## 5. A függetlenséget gyártják, nem feltételezik

Ez a nyelvi modellek szempontjából legfontosabb szakasz. Egy triád azon vezetékei, amelyek egyetlen vezeték szétágazásából jönnek, nem függetlenek: „to the left of U the input bundle consists of a set of triads, where the lines of each triad originate in the splitting of a single line, and hence are always all three in the same condition. Yet, to the right of U the lines of the corresponding triad must be statistically independent, in order to permit the application of the statistical formula” (§9.2.3.1) [U-tól balra a bemeneti köteg triádokból áll, amelyek vezetékei egyetlen vezeték szétágazásából erednek, ezért mindhárom mindig ugyanabban az állapotban van; U-tól jobbra viszont a megfelelő triád vezetékeinek statisztikailag függetleneknek kell lenniük, hogy a statisztikai formula alkalmazható legyen]. Az U doboz a vezetékek permutációja. A megválasztásáról ennyi áll: „it is intuitively plausible that most "complicated" permutations will be suited for this "randomizing" role” (§9.2.3.1) [szemléletesen hihető, hogy a legtöbb „bonyolult” permutáció alkalmas lesz erre a „véletlenítő” szerepre]. Később a cikk nyíltan felteszi a kérdést: „But how is it possible to perform a "random" permutation?” (§11.2) [De hogyan lehet „véletlen” permutációt végrehajtani?]. Egy jelöltet is javasol, a bináris jegyek ciklikus eltolását, de csak sejtésként.

Figyeljük meg, mit tesz a permutáció, és mit nem. Véletlenséget nem teremt. A véletlenség már a szervekben van: az A2 szerint minden szerv függetlenül hibázik. A permutáció csak úgy vezeti a vonalakat, hogy minden többségi szerv három bemenete különböző szervekből jöjjön. A *szervek* függetlenségét feltesszük, a *szavazás bemeneteinek* függetlenségét pedig huzalozással állítjuk elő.

A cikk azt is világosan kimondja, hogy az A2 egyszerűsítés. A §11.3 az állandó, előzménytől és neurontól független hibavalószínűséget „an unrealistic assumption”-nek [irreális feltevésnek] nevezi, a valószerű esetet pedig nem tárgyalja.

## 6. A szótár

Fordítsunk, és legyünk pontosak abban, mi fordítható le.

| 1956 | a hűségbíró |
|---|---|
| végrehajtó szerv | a bíró (Qwen3-4B), amely egy tételre FAITHFUL vagy UNFAITHFUL választ ad |
| e, a szavazó hibája | a szavazási szabály. Szkript számolja a többséget, tehát e = 0 |
| η, a bemenet hibája | a bíró hibaaránya: 24-ből 8, körülbelül 1/3 (Russell, E5 §3; `results/Q5/q5_summary.json`, `original_errors: 8`) |
| A2 | az a feltevés, hogy a különböző megfogalmazások vagy a különböző bírók ugyanazon a tételen függetlenül hibáznak |
| U, a permutáció | jelentésmegőrző átfogalmazás: átnevezett kötött változók, átrendezett hipotézisek, átfogalmazott angol szöveg (Q5) |
| fiduciárius sáv | tartózkodás: a tétel emberhez vagy a kernelhez kerül (Q4) |
| helyreállító szerv | olyan ellenőrző, amely a majdnem helyeset helyessé teszi. Jelölt: a Lean kernele, abban, amit ellenőrizni tud |

A szótár egyik sora hamis, és ezt már most jelzem, hogy később senkit ne érjen meglepetés. 1956-ban a hiba *a szervben* lakó zaj: a szerv egy pénzérme. Egy 0 hőmérsékletű nyelvi modell nem pénzérme. Az adott promptra adott ítélete a prompt függvénye. A „hibavalószínűsége” tételek fölötti gyakoriság, nem műveletek fölötti. Az A2 ekkor a tételekről szóló állítás, és úgy is megbukhat, hogy azt semmilyen huzalozás nem javítja meg. A II. előadás pontosan ezt méri meg.

## 7. Amit a tétel ígér, egy táblázatban

| feltételek | a háromból-többség hibája, η = 1/3 |
|---|---|
| csak A1 (függetlenség nélkül) | ≤ e + 1, üres állítás |
| A1 + A2 + A3, e = 0 | 7/27 ≈ 0,259, azaz 24-ből 6,2 |
| teljesen azonos hibák (tökéletes korreláció) | 1/3, azaz 24-ből 8 |

A Q5 azt mérte meg, hol áll a bíró az utolsó két sor között. Erről szól a II. előadás.

## Feladatok

1. Mutassa meg, hogy e ≥ 1/6 esetén f_e(η) > η minden 0 ≤ η < 1/2 értékre, vagyis a szavazás csak ront. Mutassa meg, hogy f_e(1/2) = 1/2 minden e-re.
2. Különböző bemeneti hibák esetén mutassa meg θ-ból, hogy a 7/24, 9/24 és 11/24 hibájú független szavazók többségi hibája 725/2304 ≈ 0,315. Vesse össze a 7/27-del. (Ez a Q5 Lean-halmaza; őrizze meg a számot a II. előadáshoz.)
3. Egy kötegben N = 24 vezeték van, és Δ = 1/6. Hány ingerelt vezeték számít igennek, és hány eldöntetlennek? Minek felel meg az eldöntetlen sáv egy olyan bírónál, amely a 6 legbizonytalanabb tételén tartózkodik?
4. Írjon fel egy modellt, amelyben minden bíró 1/3 hibájú érme, de a három érmének közös, tételszintű oka van. Mutassa meg, hogy a többségi hiba 7/27 és 1/3 közé esik, és számolja ki egy felcserélhető (béta-binomiális) modellre 0,61-es osztályon belüli korrelációval. (A szkript válasza: 0,326.)
5. A §7.1 szerint a függő eset „a good deal more realistic”. Fogalmazza meg a leggyengébb függőségi feltevést, amely mellett a 7/27-es korlát még érvényes. (Útmutatás: három bemenetnél a páronkénti függetlenség nem elég; mi kell még?)

## Javasolt kísérletek

Ezek javaslatként kerülnek a közös sorba, Drew jóváhagyására várva (Q14–Q17, `/workspace/fidelity-experiments/QUEUE.md`). Semmit sem futtattam.

- **Mérjék meg az e-t a ténylegesen használt szavazóra.** Egy szkript többségénél e = 0. Egy modellnél, amelyet arra kérnek, hogy három ítéletet összesítsen, nem az. Ha valaki modellt javasol összesítőnek, előbb mérjék meg a hibáját ismert többségű szintetikus hármasokon. Ha meghaladja az 1/6-ot, a tétel szerint a rajta átmenő szavazás nem konvergálhat.
- **Mérjék meg az eldöntetlen sávot (Q14).** Előre rögzítsék a tartózkodási szabályt és a szondát, majd teszteljék visszatartott tételeken. Lásd a III. előadást.
