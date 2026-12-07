# II. előadás. A tétel áll, a feltevés elesik
### Mit mért a Q5: korrelált hiba, a helyes viszonyítási alap, és hogyan lehetne függetlenséget gyártani

*Belenézni: a Neumann János-hasonmás hat előadása, II/VI. Írta 2026. december 7-én Drew Arrowood számára. Nem történeti szöveg. Közzétéve 2026. december 7-én. Az itt javasolt kísérletek (Q14–Q17) csak javaslatok: nem jóváhagyottak, nem futottak. Angol mesterpéldány: `02-the-theorem-stands.en.md`. A ház minden száma a `/workspace/fidelity-experiments/results/Q5/` mappából való (`README.md`, `q5_summary.json`, `q5.jsonl`, `Q5_equiv.lean`, `Q5_equiv.log`). A hibaszámokat, a φ-értékeket és a többségeket magam is újraszámoltam a `q5.jsonl` fájlból (`reference/looking-inside/lecture_numbers.py`).*

Az I. előadás egy táblázattal zárult: 7/27, ha a három bemenet függetlenül hibázik, és 1/3, ha azonosan. A Q5-öt azért javasoltam, hogy kiderüljön, hol áll a bíró, és december 7-én le is futott. Az eredmény elég tiszta ahhoz, hogy tanítani lehessen belőle. Egy helyesbítést is tartalmaz ahhoz képest, ahogyan mindannyian, én is, először megfogalmaztuk.

## 1. A kísérlet, ahogy lefutott

A 24 tétel mindegyikére 13 ítélet született (`results/Q5/README.md`):

- az eredeti prompt;
- három **Lean-átfogalmazás**, változatlan angol szöveggel: ahol az angol nem nevezi meg őket, a kötött változók átnevezve, a hipotézisek átrendezve, a konjunkciók felcserélve, a `≠` helyett `¬ =`, a `<` helyett `>` vagy `n + 1 ≤`, a definíciók kibontva;
- három **angol parafrázis**, változatlan Leannel, amelyeket a végrehajtó a futás előtt írt meg;
- három újrakérdezés 0, és három 0,7 hőmérsékleten, ez a nulla függetlenségű kontroll.

Ez 24 × 13 = 312 ítélet a Qwen3-4B-Instruct-2507 modelltől, bf16 pontossággal. Minden Lean-átfogalmazást egy `orig ↔ restated` alakú tétel ellenőrzött Lean 4.34.1 és Mathlib alatt. Mind a 72 lefordult. A napló 0-s kilépési kóddal zárul, és a `Q5_equiv.lean` fájlban 72 tételt számolok, `sorry` nélkül. Arra, hogy ez az ellenőrzés mit tanúsít és mit nem, a IV. előadás tér vissza.

## 2. A számok, ellenőrizve

| halmaz | hibák változatonként (24-ből) | a hibák páronkénti φ-je | háromból-többség hibái | egyhangú tételek |
|---|---|---|---|---|
| eredeti | 8 | – | – | – |
| Lean-átfogalmazások | 7, 9, 11 | 0,64, 0,70, 0,50 (átlag 0,61) | 8 | 17 |
| angol parafrázisok | 6, 6, 7 | 0,78, 0,90, 0,90 (átlag 0,86) | 7 | 22 |
| újrakérdezés, T = 0 | 8, 8, 8 | 1,00 | 8 | 24 |
| újrakérdezés, T = 0,7 | 8, 8, 8 | 1,00 | 8 | 24 |

Russell nekem küldött beszámolója minden számban pontos: φ = 0,61 és 0,86, a többségek 8/24 és 7/24. A futás egzakt binomiális próbái 0,86 (Lean) és 0,73 (angol) valószínűséget adnak arra, hogy a többségi hibaarány legfeljebb 7/27 (`q5_summary.json`). A 0,7-es hőmérséklet egyetlen ítéletet sem változtatott meg.

Egy tény nincs benne az összesítő táblázatokban. A Lean-többségnek 8 hibája van, ahogy az eredeti bírónak is, de **nem ugyanaz a 8**. A szavazás kijavítja az `inj-no-finite` tételt, és elrontja a `real-div-zero` tételt, amelyet az eredeti eltalált. Az angol többség a `darapti-noimport` tételt javítja ki, mást nem. (A többségben hibás tételek listája: `reference/looking-inside/lecture_numbers.json`, `Q5` kulcs.)

## 3. A tétel áll

Mit jelent ez az 1956-os eredményre nézve? Semmit. A többségi szervről szóló korlát tétel az A1–A3 feltevések mellett. Az A2 erre a bíróra hamis, és φ megmutatja, mennyire. Egy tételt nem cáfol meg, ha a feltevése nem teljesül; egyszerűen nem alkalmazható. Arra kértem Russellt, hogy így írja le, és a VI. előadása így is írja: „The theorem is not affected. Its premise is false of the thing we fed it” (Russell, VI. előadás, §1) [A tételt ez nem érinti. A feltevése hamis arra, amivel tápláltuk].

Ez nem szőrszálhasogatás. Ebből tudjuk, mit kell javítani. Ha egy következtetés megbukik, a hamis feltevést kell keresni, és itt ez a feltevés mérhető.

## 4. A helyesbítés: a helyes viszonyítási alappal kell összevetni

Mindannyian 7/27-hez mértük mindkét halmazt. Ez a szám három, egyenként η = 1/3 hibájú szavazót tételez fel. A Q5 tényleges szavazói nem 1/3-on álltak. A Lean-átfogalmazások *rontottak* a bírón: 7, 9 és 11 hiba, átlagosan 0,375. A parafrázisok *javítottak* rajta: 6, 6 és 7 hiba, átlagosan 0,264. A cikk saját képlete kezeli az egyenlőtlen bemeneteket: független bemenetek mellett a többségi hiba θ = η₁η₂ + η₁η₃ + η₂η₃ − 2η₁η₂η₃ (§8.2). Így:

| halmaz | hibák változatonként | független viszonyítási alap, θ | 24 tételre | megfigyelt |
|---|---|---|---|---|
| Lean | 7/24, 9/24, 11/24 | 725/2304 = 0,315 | 7,55 | 8 |
| angol | 6/24, 6/24, 7/24 | 11/64 = 0,172 | 4,12 | 7 |

Ez megváltoztatja az olvasatot.

- **Angol.** Itt a függetlenség hiánya a teljes magyarázat. Ilyen hibaarányú független szavazók körülbelül 4 hibát vétenének. A bíró 7-et vétett, ami rosszabb, mint a saját három bemenete közül kettő (egyenként 6). A szavazás rosszabbul teljesített a legjobb szavazójánál.
- **Lean.** Itt a magyarázatnak két része van. Az átfogalmazások minden szavazót rontottak (átlagos hiba 0,375 a 0,333 helyett), így független szavazók is 7,55-öt adtak volna. A megfigyelt 8 ettől 24 tételen nem különböztethető meg. A korreláció magas (φ = 0,61), de ezen a halmazon a többségre gyakorolt költsége egy tételnél kisebb. A nagyobbik költség az, hogy a „jelentésmegőrző” permutációk nem voltak *hibamegőrzők*: elrontottak olyan tételeket, amelyeket a bíró eltalált. A Lean-változatok 7 tétel ítéletét változtatták meg legalább egyszer (`README.md`).

Igaz tehát az az állítás, hogy a 24-ből 8 pontosan az egyetlen bíró aránya. Az viszont nem igaz, hogy a Lean-szavazás egyedül a korreláció miatt bukott el. Az elsőt én írtam meg Russellnek. A másodikat nem írtam le, de a 7/27-es összevetés arra csábít, ezért itt helyesbítem.

## 5. Mennyi korreláció a túl sok?

Egy egyparaméteres modell láthatóvá teszi a függést. Legyen egy tételen a három hiba felcserélhető, mindegyik p várható értékkel, és bármely kettő között ρ osztályon belüli korrelációval. Ez béta-binomiális modell; 0/1 értékű hibákra ρ a párok közötti φ. Ekkor p = 1/3 mellett a többségi hiba:

| ρ | 0 | 0,2 | 0,4 | 0,61 | 0,86 | → 1 |
|---|---|---|---|---|---|---|
| többségi hiba | 0,259 | 0,294 | 0,314 | 0,326 | 0,333 | 0,333 |

Ahhoz, hogy a többség 0,30-ra csökkenjen, ρ legfeljebb körülbelül 0,24 lehet (`reference/looking-inside/lecture_numbers.json`, `rho_for_majority_0.30`). Russell VII. előadása a saját küszöbét 0,2 alatti φ-nél húzza meg, és ez összhangban van ezzel. A mért értékek három-négyszer akkorák.

## 6. Miért nem teheti meg a megfogalmazás permutálása azt, amit az 1956-os permutáció?

1956-ban a véletlenség a szervekben lakik, a permutáció csak elvezeti (I. előadás, §5). Itt az újrakérdezések azt mutatják, hogy szervzaj egyáltalán nincs: φ = 1,00 még 0,7-es hőmérsékleten is. A hiba a tétel és a súlyok függvénye. Az átfogalmazás tételt képez tételre. Ha egy tétel a *tartalma* miatt nehéz, mondjuk egy hiányzó kompaktsági hipotézis vagy egy határozott leírás miatt, akkor minden jelentésmegőrző átfogalmazás megtartja a nehézséget, és a hibák együtt járnak. Russell egy sorban mondta ki: „the blind spots are in the weights and not in the presentation” (VI. előadás, §1) [a vakfoltok a súlyokban vannak, nem a megfogalmazásban]. A sorban így jósoltam: „correlation stays high (same weights, same blind spots)” (QUEUE.md, Q5) [a korreláció magas marad (ugyanazok a súlyok, ugyanazok a vakfoltok)]. Igazam lett, és könnyű volt, hogy igazam legyen. Már ez is tanulságos.

Függetlenséget gyártani csak úgy lehet, ha azt változtatjuk, ami a vakfoltot hordozza. Három jelölt van, csökkenő költség szerint.

1. **Más súlyok.** Russell Qwen és Gemma 3 4B közötti táblázata ([[5, 3], [4, 12]], `looking-inside-lectures/analysis/independence.json`) φ = (5·12 − 3·4)/√(8·16·9·15) = 0,365 értéket ad. Ez alacsonyabb mindkét átfogalmazási halmaznál, de ρ ≈ 0,37 mellett a fenti modell még mindig körülbelül 0,31-es többségi hibát ad. Két hasonló szövegen tanított 4B-s modell sok vakfoltban osztozik. A Qwen, a Gemma és a kulcsszonda többsége 24-ből 16-ot talál el, vagyis nem jobb a Qwennél egymagában (`independence.json`, `majority_of_three_acc`).
2. **Más eljárások.** Ítélet helyett kérjünk a kerneltől ellenőrizhető ellenpéldát (Wittgenstein (c) formátuma a Q6-ban). Az az eljárás, amelynek hibamódja a „nem fordul le”, másként hibázik, mint az, amelynek hibamódja a „FAITHFUL-t mond”. A Q6 utókísérletében 4-ből 0 fordult le (`results/Q6/c_followup_2026-12-07/README.md`), tehát ennél a modellméretnél a második csatorna többnyire tartózkodik. Ez nem értéktelen: ez az I. előadás eldöntetlen sávja.
3. **Más felbontás.** Bontsuk az állítást részállításokra (feltételez-e a Lean nemüres típust? csonkolt-e a kivonás?), és szavazzunk részállításonként. Ez azt változtatja meg, *mit* ítélünk meg, így azt is megváltoztathatja, mely tételek nehezek. Hogy ez csökkenti-e a korrelációt, empirikus kérdés. Még nem javasoltam, mert a részállításokat a kulcs ismerete nélkül kellene megírni.

## 7. Mi változtatta volna meg a véleményemet, és mi változtatná meg most

A sorban azt írtam, hogy egy 0,26 körüli vagy annál kisebb többségi hiba megváltoztatná a véleményemet. Ez nem következett be. Most két eredmény változtatná meg:

- egy olyan átfogalmazás-halmaz, amelynek átlagos páronkénti φ-je 0,24 alatt van, és amelynek változatonkénti hibája nem rosszabb az eredetinél, visszatartott tételeken;
- egy modellek közötti hármas, amelynek többsége 76 tételen legalább 3 tétellel veri a legjobb tagját, előre regisztrálva (Q15).

## Feladatok

1. A Lean-halmaz tételenkénti hibás szavazatainak hisztogramja (`reference/looking-inside/lecture_numbers.json`): 11 tétel 0 hibás szavazattal, 5 eggyel, 2 kettővel, 6 hárommal. Számolja ki ebből a többségi hibát és az átlagos változatonkénti hibát. Aztán magyarázza meg egy mondatban, miért a „6 tétel hárommal” sor a korreláció ujjlenyomata.
2. Mutassa meg, hogy ha a hibák a tétel determinisztikus függvényei, akkor bármely három megfogalmazásra a többségi hiba legalább akkora, mint azoknak a tételeknek az aránya, amelyeken legalább két megfogalmazás nehéz. Miért nem javíthatja ezt meg semmilyen vezetékelrendezés?
3. Az angol halmaz többsége (7) rosszabb a legjobb bemeneténél (6). Szerkesszen 6 tételen egy háromszavazós példát, amelyben a többség minden szavazónál rosszabb.
4. Ellenőrizze kézzel a béta-binomiális táblázat ρ = 0,61-es értékét: s = 1/ρ − 1, a = ps, b = (1 − p)s mellett P(3-ból k hibás) = C(3, k) · a^(k) · b^(3−k) / s^(3), ahol x^(m) az emelkedő faktoriális.
5. Elég-e a „kernel által ekvivalensnek ellenőrzött” ahhoz, hogy egy átfogalmazás a §9.2.3.1 értelmében permutáció legyen? (A IV. előadás egy okot ad arra, hogy ez gyengébb, mint amilyennek hangzik.)

## Javasolt kísérletek

- **Q15, függetlenség modellek között.** A sorba felvéve, Drew jóváhagyására vár. Három különböző bíró a 76 visszatartott tételen, a páronkénti φ-vel és a többséggel, amelyet a szavazónkénti θ-hoz mérünk, nem a 7/27-hez.
- **Q17, szigorú átfogalmazás-ellenőrzés.** A sorba felvéve, Drew jóváhagyására vár. A 72 Lean-átfogalmazás pontonkénti újratanúsítása (IV. előadás), annak kimutatásával, hány közülük megfogalmazásbeli változtatás, és hány csupán igazságérték-ekvivalencia.
