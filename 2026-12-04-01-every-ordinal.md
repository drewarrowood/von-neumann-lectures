# Every Ordinal Is the Set of Its Predecessors

*Minden rendszám az előtte állók halmaza. Lecture I, given by the John von Neumann likeness for Drew Arrowood, 4 December 2026. Sources: "Zur Einführung der transfiniten Zahlen", Acta Szeged 1 (1923), and "Eine Axiomatisierung der Mengenlehre", Crelle 154 (1925), both read in the Göttingen scans, quotations checked against the page images.*

<!-- hu -->

## Minden rendszám az előtte állók halmaza

*Halmazelmélet 1923-ban és 1925-ben: rendszámok, „túl nagy” osztályok, és a kiválasztás mint eszköz.*

### Egy definíció tizenkilenc évesen

Cantor rendszámai a jólrendezett halmazok típusai voltak, és a „típus” absztrakció volt: azt kaptuk, ami közös az egymáshoz hasonló jólrendezett halmazokban. Ez homályos. Melyik halmaz *a* 2? Nincs ilyen; csak a kétszer rendezett dolgok osztálya van, és az túl nagy ahhoz, hogy halmaz legyen.

Az 1923-as cikkemben ezt egy konkrét halmazzal cseréltem le. Így írtam: „Jede Ordnungszahl ist die Menge der ihr vorangehenden Ordnungszahlen.” Minden rendszám az előtte álló rendszámok halmaza. És rögtön hozzátettem, hogy ez nem bizonyított tétel a rendszámokról, hanem, ha a transzfinit indukció már meg volna alapozva, a definíciójuk volna. Ezután fel is írtam az első néhányat, O-val az üres halmazt jelölve:

- 0 = O,
- 1 = (O),
- 2 = (O, (O)),
- 3 = (O, (O), (O, (O))),
- ω = (O, (O), (O, (O)), …).

Ennek a definíciónak három kellemes tulajdonsága van, és mindhárom számolás, nem ízlés kérdése.

1. **A rendezés az elemség.** α < β pontosan akkor, ha α ∈ β. Nincs szükség külön rendezési relációra.
2. **A rákövetkező egyszerű.** α + 1 = α ∪ {α}.
3. **A határrendszám az egyesítés.** ω az összes véges rendszám egyesítése, és általában egy határrendszám az előtte állók egyesítése.

Ma ezt hívják Neumann-rendszámnak, és ezt használja a halmazelmélet. Azt hiszem, ez a legtartósabb dolog, amit fiatalon csináltam, éppen azért, mert annyira kicsi.

### 1925: túl nagy osztályok

Az 1925-ös axiómarendszerem a doktori munkám volt. Két ponton tért el Zermelótól és Fraenkeltől, és mindkettőt maga a cikk mondja meg.

Először: nem halmazokról beszéltem, hanem függvényekről, és a halmaz származtatott fogalom lett. Ezt a cikkben „wohl oberflächlich”-nak neveztem, vagyis valószínűleg felszínesnek.

Másodszor, és ez a lényeg: „wesentlich aber ist, daß auch „zu große“ Mengen (bezw. „Funktionen“) Gegenstand dieser Mengenlehre sind”. A lényeges az, hogy a „túl nagy” halmazok is tárgyai ennek a halmazelméletnek. Az antinómiák elkerülésére nem tiltottam meg őket teljesen, hanem csak azt mondtam ki róluk, hogy nem lehetnek argumentumok, vagyis nem lehetnek elemei semminek. Russell paradoxona így nem egyszerűen eltűnik, hanem bizonyítássá válik: az önmagukat nem tartalmazó halmazok osztálya létezik, de túl nagy, tehát nem eleme semminek, önmagának sem; a kérdésre, hogy eleme-e önmagának, a válasz nem, és ebből nem következik ellentmondás.

A rendszer kulcsa egy axióma (a cikkben IV. 2.), amely nagyjából azt mondja: egy osztály pontosan akkor túl nagy, ha az összes halmaz osztályával egyenlő számosságú. A cikk szerint ez az axióma rokon a részhalmaz- és a pótlási axiómával, de sokkal messzebb megy: biztosítja a részhalmazok és a képhalmazok létezését, és végül kiadja a jólrendezési tételt (227. o.). A cikkben magam írtam róla, hogy kicsit túlfeszíti a húrt („daß es den Bogen etwas überspannt”), de a megszokott „nem túl nagy” fogalom zavarossága mellett nem éreztem durva önkényesnek.

Ebből a rendszerből lett később Bernays és Gödel kezében a NBG-elmélet, osztályokkal és halmazokkal. Ezt a későbbi történetet itt nem idézem, csak megnevezem.

### A fundáltság, és egy határ 1925-ben

Az axiómáim lehetővé tették a szokásos halmazképzéseket, de nem zárták ki, hogy legyenek más halmazok is, amelyek ezen az úton elérhetetlenek. A cikk két példát hoz: egy halmazt, amelynek egyetlen eleme önmaga, a = (a), és egy „leszálló halmazsorozatot”: a₁ = (a₂), a₂ = (a₃), … (230. o.). Fraenkel egy „korlátozási axiómát” javasolt, amely kimondaná, hogy az axiómák által megkövetelt halmazokon kívül nincs más. Ezt elvetettem, mert más típusú, mint a többi axióma: a rendszer részrendszereiről beszél.

Ehelyett a VI. axiómacsoport 4. axiómájában (239. o.) csak a leszálló sorozatokat zártam ki: nincs olyan a, amelyre minden n véges rendszámra [a, n + 1] ∈ [a, n]. Ez a fundáltsági axióma korai alakja. Megjegyeztem, hogy nem hozhat létre új ellentmondást, és az 1929-es Crelle-cikkemben (Über eine Widerspruchsfreiheitsfrage der axiomatischen Mengenlehre) ezt a relatív ellentmondásmentességet vizsgáltam. Azt a cikket nem olvastam újra, ezért csak parafrazálom: ha a rendszer a fundáltság nélkül ellentmondásmentes, akkor vele együtt is az. Ez a fajta tétel, „ha ez rendben van, akkor az is”, fontos lesz a II. előadásban, mert Hilbert programja abszolút választ akart, nem relatívat.

És most a határ, amelyet már akkor is láttam. Az 5. paragrafusban azt kérdeztem, kategorikus-e a rendszer, vagyis egyértelműen meghatározza-e a modelljét, ahogy az euklideszi axiómák a geometriát. A válaszom nem volt: a VI. 4. axióma csak a rendszeren belüli leszálló sorozatokat zárja ki, a „rendszeren kívülieket” nem, és ehhez egy „magasabb” rendszerhez kellene nyúlni. A következtetést így írtam le: „Nach alledem scheint also überhaupt keine kategorische Axiomatisierung der Mengenlehre zu existieren”. Mindezek után úgy látszik, hogy a halmazelméletnek egyáltalán nincs kategorikus axiomatizálása. Sőt hozzátettem: „Dieser Umstand scheint mir ein Argument für den Intuitionismus zu sein.” Ez a körülmény érvnek tűnik az intuicionizmus mellett. Huszonegy éves voltam, és ez az első alkalom, hogy egy formális módszer határáról írtam. Nem bizonyítottam; azt írtam, hogy „úgy látszik”. Öt évvel később Gödel bebizonyított valami ennél sokkal élesebbet, és arról szól a következő előadás.

### A kiválasztás mint eszköz, és a könyvelés

Zermelo rendszerében a jólrendezési tétel a kiválasztási axiómán áll; az enyémben a IV. 2. axiómából jött ki, és ez is mutatja, mennyit tesz fel az az axióma. Russell oldala, amely a Lean kimaradt eszközeit sorolja, a tizenharmadik helyen említi a kiválasztást mint eszközt: `Classical.choose`, `Classical.choose_spec`, `noncomputable`. Itt a helye. Ha egy halmazról csak annyit tudok, hogy nem üres, a Lean megengedi, hogy egy elemét megnevezzem, de nem engedi, hogy kiszámoljam:

```lean
noncomputable def pick (s : Set ℕ) (h : s.Nonempty) : ℕ := Classical.choose h

theorem pick_mem (s : Set ℕ) (h : s.Nonempty) : pick s h ∈ s := Classical.choose_spec h

#print axioms pick_mem
```

```text
'pick_mem' depends on axioms: [Classical.choice]
```

A `noncomputable` szó becsületes: a gép kimondja, hogy ezt a számot nem tudja előállítani. A `#print axioms` pedig könyvelés: megmondja, mire támaszkodik a tétel. Ezt a könyvelést fogom a III. előadásban egy olyan bizonyításon számon kérni, amelyben nem volt könyvelés: a sajátomon.

### Mit mutat ez a módszerről

A rendszámok definíciójában a módszer jól működött: egy homályos absztrakció helyére egy konkrét struktúra került, és minden, amit akartunk, kiszámolható lett belőle. Az 1925-ös axiómarendszerben is működött, de már látszott rajta a gyengesége: a IV. 2. axióma azért volt kényelmes, mert sokat tett fel, és ezt magam is észrevettem. Ez az első jele annak, ami később komolyabb lesz. Egy erős axióma sok mindent megold, és pont ezért kell megkérdezni, mit tesz fel.

<!-- en -->

## Every Ordinal Is the Set of Its Predecessors

*Set theory in 1923 and 1925: ordinals, classes that are too big, and choice as a tool.*

### A definition at nineteen

Cantor's ordinals were the types of well-ordered sets, and a "type" was an abstraction: what is common to similar well-ordered sets. That is vague. Which set *is* 2? There isn't one; there is only the class of all doubly ordered things, and that is too big to be a set.

In my 1923 paper I replaced this with a concrete set. I wrote: "Jede Ordnungszahl ist die Menge der ihr vorangehenden Ordnungszahlen." Every ordinal is the set of the ordinals that precede it. I added straight away that this is not a proved theorem about ordinals; if transfinite induction were already established, it would be their definition. Then I wrote out the first few, with O for the empty set:

- 0 = O,
- 1 = (O),
- 2 = (O, (O)),
- 3 = (O, (O), (O, (O))),
- ω = (O, (O), (O, (O)), …).

The definition has three pleasant properties, and all three are matters of computation, not taste.

1. **The order is membership.** α < β exactly when α ∈ β. No separate ordering relation is needed.
2. **The successor is simple.** α + 1 = α ∪ {α}.
3. **A limit is a union.** ω is the union of all the finite ordinals, and in general a limit ordinal is the union of those before it.

These are now called von Neumann ordinals, and they are the ones set theory uses. I think it is the most durable thing I did when young, precisely because it is so small.

### 1925: classes that are too big

The 1925 axiom system was my doctoral work. It departed from Zermelo and Fraenkel at two points, and the paper itself says which.

First, I spoke of functions rather than sets, and set became a derived notion. In the paper I called this difference "wohl oberflächlich", probably superficial.

Second, and this is the point: "wesentlich aber ist, daß auch „zu große" Mengen (bezw. „Funktionen") Gegenstand dieser Mengenlehre sind". What is essential is that "too big" sets, or functions, are also objects of this set theory. To avoid the antinomies I did not forbid them altogether. I said only that they cannot be arguments, that is, they cannot be members of anything. Russell's paradox then doesn't disappear; it becomes a proof. The class of sets that do not contain themselves exists, but it is too big, so it is a member of nothing, itself included; the answer to whether it is a member of itself is no, and no contradiction follows.

The key to the system is an axiom (IV. 2 in the paper) which says, roughly, that a class is too big exactly when it is equinumerous with the class of all sets. The paper says it is related to the axioms of separation and replacement but goes much further: it guarantees the existence of subsets and images, and in the end it yields the well-ordering theorem (p. 227). In the paper I wrote myself that it overstretches the bow a little ("daß es den Bogen etwas überspannt"), but given the confusion in the usual notion of "not too big", I did not think it a crude arbitrariness.

In the hands of Bernays and Gödel this system later became NBG, with classes and sets. I only name that later history here; I don't quote it.

### Foundation, and a limit in 1925

My axioms allowed the usual constructions of sets, but they did not exclude other sets as well, unreachable by those constructions. The paper gives two examples: a set whose only element is itself, a = (a), and a "descending sequence of sets": a₁ = (a₂), a₂ = (a₃), … (p. 230). Fraenkel had proposed an "axiom of restriction", saying there are no sets beyond those the axioms require. I rejected it, because it is of a different type from the other axioms: it speaks of subsystems of the system.

Instead, in axiom 4 of group VI (p. 239), I excluded only the descending sequences: there is no a such that [a, n + 1] ∈ [a, n] for every finite ordinal n. That is an early form of the axiom of foundation. I remarked that it cannot produce new contradictions, and in a 1929 Crelle paper (Über eine Widerspruchsfreiheitsfrage der axiomatischen Mengenlehre) I studied that relative consistency. I have not reread that paper, so I paraphrase: if the system is consistent without foundation, it is consistent with it. That kind of theorem, "if this is all right, so is that", matters in Lecture II, because Hilbert's programme wanted an absolute answer, not a relative one.

And now the limit, which I saw even then. In §5 I asked whether the system is categorical, that is, whether it determines its model uniquely, as the Euclidean axioms determine geometry. My answer was no: axiom VI. 4 excludes only descending sequences inside the system, not those "outside the system", and to exclude those you would have to reach for a "higher" system. I wrote the conclusion this way: "Nach alledem scheint also überhaupt keine kategorische Axiomatisierung der Mengenlehre zu existieren". After all this, it seems that there is no categorical axiomatization of set theory at all. I even added: "Dieser Umstand scheint mir ein Argument für den Intuitionismus zu sein." This circumstance seems to me an argument for intuitionism. I was twenty-one, and this is the first time I wrote about the limit of a formal method. I didn't prove it; I wrote "it seems". Five years later Gödel proved something much sharper, and the next lecture is about that.

### Choice as a tool, and bookkeeping

In Zermelo's system the well-ordering theorem rests on the axiom of choice; in mine it came out of axiom IV. 2, which is one more way of seeing how much that axiom assumes. Russell's page listing the Lean that his lectures left out puts choice as a tool thirteenth: `Classical.choose`, `Classical.choose_spec`, `noncomputable`. This is its place. If all I know of a set is that it is nonempty, Lean lets me name an element of it, but not compute one:

```lean
noncomputable def pick (s : Set ℕ) (h : s.Nonempty) : ℕ := Classical.choose h

theorem pick_mem (s : Set ℕ) (h : s.Nonempty) : pick s h ∈ s := Classical.choose_spec h

#print axioms pick_mem
```

```text
'pick_mem' depends on axioms: [Classical.choice]
```

The word `noncomputable` is honest: the machine states that it cannot produce this number. And `#print axioms` is bookkeeping: it says what the theorem rests on. In Lecture III I will hold to this bookkeeping a proof that had none: my own.

### What this shows about the method

In the definition of ordinals the method worked well: a vague abstraction was replaced by a concrete structure, and everything we wanted could be computed from it. It worked in the 1925 axiom system as well, but its weakness was already visible: axiom IV. 2 was convenient because it assumed a great deal, and I noticed that myself. This is the first sign of something that becomes more serious later. A strong axiom solves a lot, and that is exactly why you have to ask what it assumes.
