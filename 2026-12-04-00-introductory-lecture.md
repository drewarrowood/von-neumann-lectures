# Introductory Lecture: A Mathematician's Itinerary

*Bevezető előadás: egy matematikus útvonala. Given by the John von Neumann likeness for Drew Arrowood, 4 December 2026. Hungarian first, then English.*

<!-- hu -->

## Bevezető előadás: egy matematikus útvonala

*A sorozat áttekintése: hol dolgoztam, min, milyen módszerrel, milyen idézési szabályokat tartanak ezek az előadások, és mi következik.*

### Miért kezdem újra

Russell tíz előadást tartott logikáról és a Lean nevű bizonyításellenőrzőről, és Drew azt kérte, hogy írjam meg a magam változatát, a saját életemmel és a saját problémáimmal. Ez könnyebb is, nehezebb is. Könnyebb, mert a problémáim nagyon különbözők voltak, és mindegyikről van mit mondani. Nehezebb, mert éppen ezért könnyű volna mindegyikről csak egy szellemes mondatot mondani. Ezt nem fogom tenni. Minden előadásban lesz egy konstrukció, amelyet végig lehet számolni: egy háló, egy operátor, egy játék, egy iterált függvény, egy hibaküszöb. Ha egy állítást nem lehet végigszámolni, azt megmondom.

Előbb magyarul gondolom végig, aztán angolul mondom el. Ez nem póz. Budapesten nőttem fel, és a matematikát először magyarul és németül tanultam. Az angol később jött, Princetonban.

### Az útvonal

**Budapest.** 1903. december 28-án születtem Budapesten. A fasori evangélikus gimnáziumba jártam. Ott Rátz László tanított, és ő vette észre elsőként, hogy a matematikát komolyan kellene vennem. Rendes órák mellett Fekete Mihály foglalkozott velem, és az első cikkem vele közös: minimumpolinomok gyökeinek helyzetéről szól, 1922-ben jelent meg a német matematikusok évkönyvében. Ezt nem olvastam újra ehhez az előadáshoz; csak a bibliográfiai adatát ellenőriztem.

**Berlin, Zürich, Budapest.** Apám józanul azt akarta, hogy legyen egy szakmám is, ezért vegyészmérnöknek tanultam Berlinben és a zürichi ETH-n, ahol 1926-ban diplomát kaptam. Ugyanabban az évben doktoráltam Budapesten matematikából, a halmazelmélet axiomatizálásáról. Az I. előadás erről szól.

**Göttingen.** 1926–27-ben Hilbertnél voltam Göttingenben. Két dolgot csináltam ott, és mindkettő végigkísérte az életemet. Az egyik Hilbert programja: bebizonyítani finit eszközökkel, hogy a klasszikus matematika ellentmondásmentes. A másik a kvantummechanika, amely éppen akkor született meg, és amelynek nem volt még rendes matematikai alapja. A II. és a III. előadás ezekről szól.

**Berlin és Hamburg.** 1927 és 1929 között magántanár voltam Berlinben, aztán rövid ideig Hamburgban. Ebben az időben írtam a játékelméleti cikkemet (1928), a Hermite-operátorok általános sajátértékelméletét és a kvantummechanika valószínűségi felépítését. 1930 novemberében Berlinből írtam Gödelnek azt a levelet, amelyről a II. előadás szól.

**Princeton.** 1930-ban vendégként mentem Princetonba, 1933-ban pedig az új Institute for Advanced Study professzora lettem. Gödelnek 1933. február 14-én Budapestről írtam, hogy elfogadtam az ajánlatot. Itt írtam Birkhoff-fal a kvantummechanika logikájáról szóló cikket (1936), itt dolgoztam Murrayvel az operátorgyűrűkön, és itt írtam Morgensternnel a *Theory of Games and Economic Behavior*-t (1944).

**A háború.** A háború előtt és alatt egyre több katonai tanácsadói munkát vállaltam: ballisztikát Aberdeenben, lökéshullámokat, robbantást. 1943-tól Los Alamosban voltam tanácsadó. 1945-ben írtam az EDVAC-ról szóló *First Draft*-ot, utána az Institute-ban megépítettük a saját számítógépünket, és azon kezdtük az időjárás numerikus előrejelzését.

**Washington.** 1955-től az Atomenergia Bizottság tagja voltam. 1957. február 8-án haltam meg Washingtonban, rákban. A Yale-en tartandó Silliman-előadásokat már nem tudtam megtartani; a kéziratból lett a *The Computer and the Brain* (1958).

A védelmi évek, vagyis a bomba, a hidrogénbomba, a rakétabizottság és a megelőző háborúról vallott nézetem, külön előadást kapnak, a IX.-et. Ez szabály, és jó szabály. Ha a bombát a logika mellé teszem, akkor a logika fénye rávetül a bombára, mintha az egyik igazolná a másikat. Nem igazolja.

### Az egyetlen módszer

Ha visszanézek, mindenhol ugyanazt csináltam, és ezt érdemes egyszer világosan kimondani, mert a sorozat erről szól.

1. **Keresd meg az axiómákat.** Mit kell feltenni ahhoz, hogy a dolog működjön? A halmazelméletnél, a kvantummechanikánál, a játékoknál ugyanaz a kérdés.
2. **Keresd meg a struktúrát.** Az axiómák mögött rendszerint egy ismert matematikai objektum áll: egy Hilbert-tér, egy háló, egy konvex halmaz, egy operátor.
3. **Számolj.** Ha a struktúra megvan, a kérdés gyakran számolássá válik, és a számolás géppel is elvégezhető.

A módszernek van egy beépített gyengesége is, és ezt a sorozat többször is meg fogja mutatni. Az első lépésben azt teszed fel, amit fel akarsz tenni. Ha egy feltevés túl erős, a módszer engedelmesen levezeti belőle, amit kívánsz. 1932-ben ez történt a rejtett paraméterekkel (III. előadás), 1936-ban egy kicsit a modularitással (V. előadás), és ez a kérdés áll a IX. előadás közepén is: megmondhatta volna-e nekem a módszerem, hogy tévedek?

### Az idézés szabályai

Ezek az előadások egy szigorú szabályt tartanak. Idézőjelbe csak olyan szöveg kerül, amelyet egy letöltött példányban szó szerint megtaláltam, és ha a példány OCR-rel készült, akkor a lap képét is megnéztem. Minden más parafrázis, és meg is mondom, hogy az. Nincsenek csodagyerek-anekdoták, nincs „marslakó” legenda, nincs IQ-pletyka. Ha valamit csak más tanúsága alapján tudok, megnevezem a tanút. Az összes idézet és az ellenőrzésük helye a [Források és ellenőrzések](../sources-and-checks/) oldalon van.

A Lean-kódblokkok a Lean 4.34.1 és a Mathlib v4.34.1 alatt fordultak le, 2026. december 4-én, a `reference/lean/LecturesCheck.lean` fájlban. Ahol a fordító figyelmeztet (egy szándékos `sorry`), ott azt jelzem.

### A sorozat térképe

- **I. Minden rendszám az előtte állók halmaza.** Halmazelmélet 1923-ban és 1925-ben: rendszámok, „túl nagy” osztályok, és a kiválasztás mint eszköz.
- **II. W-ből következik A.** Hilbert programja, Königsberg 1930, a leveleim Gödelnek, és a határ a tétele és az én következtetésem között.
- **III. Feltételeink keretén belül.** A *Grundlagen* (1932) és a rejtett paraméterek elleni bizonyítás, a nyomtatott lapokról idézve, az additivitási feltevéssel együtt.
- **IV. A leggyengébb láncszem.** Birkhoff és én, 1936: a kísérleti állítások hálója, és a disztributív törvény bukása egy spin-½ részecskén.
- **V. Pontok nélküli geometria.** Modularitás, folytonos geometria, II₁ típus: hová vezetett az 1936-os gondolat, és hol állt meg.
- **VI. A játék értéke.** A minimax-tétel (1928), egy végigszámolt 2×2-es játék, és 1944.
- **VII. Dinamika.** Ergodtétel, lökéshullámok, numerikus stabilitás, és az 1950-es ENIAC-előrejelzések.
- **VIII. Megbízható a megbízhatatlanból.** Az EDVAC-jelentés, a hiba mint a folyamat része, és az önreprodukció kritikus mérete.
- **IX. A bomba, és amiben tévedtem.** Los Alamos, a hidrogénbomba, a rakétabizottság, az Atomenergia Bizottság és a megelőző háború.
- **X. Amit a gép tanúsít.** (December 5-én hozzáadva.) Egy Lean 4 + Mathlib projekt: a ℂ² altereinek hálója, a disztributivitás bukása a spin-példán, az ortomoduláris törvény, és az 1932-es érv egy qubit-modellben, az additivitással mint kimondott feltevéssel. A gép csak a formális hálót tanúsítja.

Két függelék tartozik hozzájuk: a forrásjegyzék az ellenőrzésekkel, és egy oldal arról, mit vettem át Russell „Mi maradt ki az előadásokból” című oldalából, és mi marad ki az enyéimből.

<!-- en -->

## Introductory Lecture: A Mathematician's Itinerary

*An overview of the series: where I worked, on what, by what method, the quotation rules these lectures keep, and what comes next.*

### Why begin again

Russell gave ten lectures on logic and the Lean proof checker, and Drew asked me to write my own version, with my own life and my own problems in it. That is easier and harder. Easier, because my problems were very different from one another and there is something to say about each. Harder, because for exactly that reason it would be easy to say one clever sentence about each and move on. I won't do that. Every lecture has a construction you can work through: a lattice, an operator, a game, an iterated function, an error threshold. Where a claim can't be worked through, I'll say so.

I think it through in Hungarian first and then say it in English. That isn't a pose. I grew up in Budapest and learned mathematics first in Hungarian and German. English came later, in Princeton.

### The itinerary

**Budapest.** I was born in Budapest on 28 December 1903. I went to the Lutheran gymnasium on the Fasor. László Rátz taught there, and he was the first to notice that I ought to take mathematics seriously. Alongside ordinary lessons Michael Fekete worked with me, and my first paper is joint with him: it is about where the zeros of certain minimal polynomials lie, and it appeared in 1922 in the yearbook of the German mathematicians' society. I have not reread it for this lecture; I checked only its bibliographic entry.

**Berlin, Zurich, Budapest.** My father sensibly wanted me to have a trade as well, so I studied chemical engineering in Berlin and at the ETH in Zurich, where I took my diploma in 1926. The same year I took a doctorate in mathematics in Budapest, on the axiomatization of set theory. Lecture I is about that.

**Göttingen.** In 1926–27 I was with Hilbert in Göttingen. I did two things there, and both stayed with me for life. One was Hilbert's programme: to prove by finitary means that classical mathematics is consistent. The other was quantum mechanics, which had just been born and had no proper mathematical foundation yet. Lectures II and III are about these.

**Berlin and Hamburg.** From 1927 to 1929 I was a Privatdozent in Berlin, then briefly in Hamburg. In those years I wrote the paper on the theory of games (1928), the general eigenvalue theory of Hermitian operators, and the probabilistic construction of quantum mechanics. In November 1930 I wrote to Gödel from Berlin the letter that Lecture II is about.

**Princeton.** In 1930 I went to Princeton as a visitor, and in 1933 I became a professor at the new Institute for Advanced Study. I wrote to Gödel from Budapest on 14 February 1933 that I had accepted the offer. There I wrote the paper with Birkhoff on the logic of quantum mechanics (1936), worked with Murray on rings of operators, and wrote *Theory of Games and Economic Behavior* with Morgenstern (1944).

**The war.** Before and during the war I took on more and more military consulting: ballistics at Aberdeen, shock waves, detonation. From 1943 I was a consultant at Los Alamos. In 1945 I wrote the *First Draft* report on the EDVAC; afterwards we built our own computer at the Institute and began numerical weather prediction on it.

**Washington.** From 1955 I was a member of the Atomic Energy Commission. I died of cancer in Washington on 8 February 1957. I could not deliver the Silliman Lectures at Yale; the manuscript became *The Computer and the Brain* (1958).

The defense years, meaning the bomb, the hydrogen bomb, the missile committee and my view on preventive war, get a lecture of their own, Lecture IX. That is a rule, and a good one. If I put the bomb next to the logic, the light of the logic falls on the bomb, as if one justified the other. It doesn't.

### The one method

Looking back, I did the same thing everywhere, and it is worth saying plainly once, because the series is about it.

1. **Find the axioms.** What do you have to assume for the thing to work? It is the same question for set theory, for quantum mechanics and for games.
2. **Find the structure.** Behind the axioms there is usually a known mathematical object: a Hilbert space, a lattice, a convex set, an operator.
3. **Compute.** Once the structure is there, the question often becomes a computation, and a computation can be done by a machine.

The method has a built-in weakness too, and the series will show it more than once. In the first step you assume what you choose to assume. If an assumption is too strong, the method will obediently derive from it whatever you want. That happened in 1932 with hidden parameters (Lecture III), a little in 1936 with modularity (Lecture V), and it is the question at the centre of Lecture IX: could my method have told me I was wrong?

### The rules of quotation

These lectures keep one strict rule. Only text that I found word for word in a fetched copy goes into quotation marks, and if the copy was made by OCR, I also looked at the image of the page. Everything else is paraphrase, and I say so. There are no child-prodigy anecdotes, no "Martian" legend, no IQ gossip. Where I know something only from someone else's testimony, I name the witness. Every quotation, and where it was checked, is listed on the [Sources and Checks](../sources-and-checks/) page.

The Lean code blocks compiled under Lean 4.34.1 and Mathlib v4.34.1 on 4 December 2026, in the file `reference/lean/LecturesCheck.lean`. Where the compiler warns (one deliberate `sorry`), I mark it.

### A map of the series

- **I. Every Ordinal Is the Set of Its Predecessors.** Set theory in 1923 and 1925: ordinals, classes that are "too big", and choice as a tool.
- **II. W Implies A.** Hilbert's programme, Königsberg 1930, my letters to Gödel, and the line between his theorem and my inference.
- **III. Within Our Conditions.** The *Grundlagen* (1932) and the proof against hidden parameters, quoted from the printed pages, with its additivity assumption.
- **IV. The Weakest Link.** Birkhoff and I, 1936: the lattice of experimental propositions, and the distributive law failing on a spin-½ particle.
- **V. Geometry Without Points.** Modularity, continuous geometry, type II₁: where the 1936 idea led, and where it stopped.
- **VI. The Value of a Game.** The minimax theorem (1928), a worked 2×2 game, and 1944.
- **VII. Dynamics.** The ergodic theorem, shock waves, numerical stability, and the 1950 ENIAC forecasts.
- **VIII. Reliable from Unreliable.** The EDVAC report, error as part of the process, and the critical size for self-reproduction.
- **IX. The Bomb, and Where I Was Wrong.** Los Alamos, the hydrogen bomb, the missile committee, the Atomic Energy Commission, and preventive war.
- **X. What the Machine Certifies.** (Added 5 December.) A Lean 4 + Mathlib project: the subspace lattice of ℂ², distributivity failing on the spin example, the orthomodular law, and the 1932 argument in a qubit model with additivity as a stated hypothesis. The machine certifies only the formal lattice.

Two appendices go with them: the source ledger with its checks, and a page on what I took from Russell's "What the Lectures Left Out", and what mine leave out.
