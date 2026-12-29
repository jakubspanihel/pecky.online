# Instrukce: shrnutí jednání (Nejdůležitější témata + Článek)

Postup, jak z jednoho záznamu v sekci Jednání připravit krátké shrnutí
podle probíraných bodů. Funguje pro zastupitelstvo, radu, komise, výbory
i školskou radu.

**Kdy se volá:** vždy, když se do seznamu jednání přidá nové jednání
(nebo se u existujícího doplní zápis/usnesení) — jako krok kontrol
Jednání, Komisí a Výborů (viz `jednani/README.md` →
krok 8f, `README.md` → postupy pro výbory a komise, skilly
`DoPecek-jednani-check`, `-komise-check`, `-vybory-check`).
Samostatně ji lze spustit i na přání nad libovolným záznamem.

**Vstup:** odkaz na konkrétní záznam jednání. **Výstup:** dva bloky,
**Nejdůležitější témata** a **Článek**. Výstup se **vždy
uloží do nového souboru** `jednani/shrnuti/{datum}-{typ}.md` (§1b); u Rady města z něj web
sám sestaví banner na Domů (§9). Výstup se zároveň vypíše ve výpisu běhu.

## 1. Vstup: odkaz na jednání

Přijímané tvary odkazu:

| Tvar | Příklad | Význam |
|---|---|---|
| Web | `https://pecky.online/jednani/2026-10-12-rada/` | datum + typ z adresy |
| Web | `…/jednani/2026-10-07-zastupitelstvo/` | zastupitelstvo |
| Web | `…/jednani/2026-08-28-kontrolni-vybor/` | komise/výbory/ŠR |
| usneseni.cz | `https://mesto-pecky.usneseni.cz/verejne/<uuid>/zapis/` | `uuid` z URL (i z `…/usneseni/`) |
| Zkratka | „RM 36/2026“, „ZM 6/2026“ | typ + číslo + rok |

Odkaz se převede na záznam takto:

1. **Rada a Zastupitelstvo:** `jednani/pecky-jednani.json` → `meetings[]`,
   hledat podle `uuid`, nebo `type` + `date` (`/jednani/RRRR-MM-DD-rada/` →
   `type: "Rada"`), nebo `type` + `number` + `year`.
2. **Komise, výbory, školská rada:** `jednani/komise.json`,
   `vybory.json`, `skolska-rada.json` → `meetings[]`, hledat podle `id`
   (`<typ>-RRRR-MM-DD`; v adrese je datum
   před typem: `/jednani/RRRR-MM-DD-<typ>/`).
3. **Starší jednání (do 2021):** `jednani/starsi-jednani.json` — záznam
   nemá agendu, jen `text` usnesení (často z OCR). Shrnout z něj, přiznat
   omezenou přesnost.

Když záznam nenajdu, **nic nehádat** — říct, co se hledalo, a požádat
o jiný odkaz. Když záznam existuje jen s pozvánkou (bez zápisu,
`resolutions` prázdné), napsat jen blok „Nejdůležitější témata“ z programu
a **článek nepsat** (§5 → „Kdy se článek píše“).

Karty jednání rady a zastupitelstva v pásu na Domů zobrazí i jednání, které má jen Pozvánku
(budoucí jednání v pásu nejsou): rada má v den konání nad body nadpis „Bude se jednat o:“, po něm nad avatary
„Zápis zatím není k dispozici“ (generuje build podle chybějícího
`links.minutes`). Po doplnění zápisu se shrnutí **celé přepíše** podle zápisu
(stejný soubor, bez ponechání bodů z pozvánky), přibude článek a karta se při
dalším buildu změní na běžnou.

**Celý blok „Článek“ je veřejný**: v detailu jednání je v bílé kartě nad Programem (za perexem je zbytek sbalený pod tlačítkem „Zobrazit celý článek“; na konci je poznámka o autorovi s avatarem PečkyBota) a build ho předá i PečkyBotovi, který z něj
odpovídá. Pravidla textu z §6 proto platí a soukromé údaje se
před publikací hlásí uživateli (§5).

## 1b. Kam se výstup ukládá

**Pro každé nové jednání vždy vytvoř nový soubor** (nikdy nepřepisuj
shrnutí jiného jednání):

```
jednani/shrnuti/{datum}-{typ}.md
```

Název **začíná datem** (`RRRR-MM-DD`), typ jednání je suffix — soubory se
tak v adresáři řadí chronologicky. `{typ}` je část adresy jednání na webu
bez data: `rada`, `zastupitelstvo`, `financni-vybor`, `kontrolni-vybor`,
`sportovni-komise`, `kulturni-komise`, `stavebni-komise`, `skolska-rada` …
(`/jednani/2026-08-28-kontrolni-vybor/` → `2026-08-28-kontrolni-vybor.md`).
Příklad: `jednani/shrnuti/2026-10-12-rada.md`. Soubor se commituje (na
rozdíl od `jednani/Data/`).

**Formát souboru** (jednoduchý Markdown, web zvládá jen toto):

```markdown
## Nejdůležitější témata
1. **Název tématu** — jedna věta.
2. **…**

## Článek
**Titulek, nejvýš 70 znaků**
Perex, nejvýš 3 věty.
Odstavec těla článku.
Další odstavec.

*Článek vychází z … ; zápis z diskuse nebyl čten.*
```

Dosavadní soubory mají místo „## Článek“ nadpis „## Shrnutí“ (hlavička a odrážky).
Build i PečkyBot čtou oba tvary; starý se přepíše na nový, až se jednání
doplňuje nebo přepisuje (viz níže).

**Zvýraznění v tématech: číslo i slova, která k němu patří.**
- **Jen jedno na bod**, v titulku **nebo** v popisu. Když je důležitý
  údaj v titulku i v popisu, zvýrazní se ten úplnější.
- **Alespoň dvě zvýraznění na celé jednání** (ne na bod), každé v jiném
  bodě. Jednání s jediným bodem má jedno.
- **Částky mají přednost před textem.** Když popis důležitého bodu částku
  nemá, ale záznam ji uvádí (`resolutions[]`, článek), **doplní se
  do popisu** (v limitu 70 znaků) a zvýrazní. Součet lze uvést jen ze
  všech položek téhož usnesení, se slovem „celkem“, po ověření výpočtu.
  Zaokrouhluje se nejvýš na dvě desetinná místa v milionech; u cen se
  zachová „bez DPH“ / „+ DPH“. Chybí-li k doplnění do dvou důležitá
  částka, použije se nejvyšší nebo nejvýznamnější jiná; text bez čísla
  (výsledek, termín, dopad) jen když jednání žádnou částku nemá.
- **Jen důležité údaje:** od 500 000 Kč (úvěry, rozpočet a jeho schodek,
  investice, zdražení staveb, velké dotace a nákupy) a bez ohledu na výši
  změny, které platí obyvatelé (nájemné, poplatky, daně, školné).
  Drobné dary, spolkové dotace, malé smlouvy a nájmy se nezvýrazňují.
  Bod bez důležitého údaje zůstane bez zvýraznění, pokud ho není potřeba
  k doplnění dvou zvýraznění na jednání.
- **Střední délka**, zpravidla 3–5 slov: slovo, které říká, čeho se číslo
  týká nebo co se s ním děje, předložka, číslo, jednotka a nutný dovětek
  („==bytů o 20 %==“, „==schodek 70,7 mil. Kč==“,
  „==úvěr 100 mil. Kč==“). Fráze je souvislá a nepřesahuje větu ani
  středník. Slova se kvůli zvýraznění do textu nedoplňují.

Žádné jiné značky (bez nadpisu `#`, tabulek, odkazů `[]()`); jedinou výjimkou je
zvýraznění `==text==` v „Nejdůležitějších tématech“ (žlutý podklad v banneru na
Domů) a v článku (§5; tam tučně, bez podkladu). Co a jak zvýraznit, určuje pravidlo výše; kromě čísel lze označit
i jiný zásadní údaj (např. výsledek hlasování), vždy ale jen jeden na bod.
Build sám nic nezvýrazňuje, zobrazí jen `==…==`. Zmínky
„RM 36/2026“, „UR-…/26“ web odkáže sám. Při doplnění zápisu k již
shrnutému jednání se soubor **přepíše novou verzí** (stejný název),
ne duplikuje.

## 2. Co se z záznamu čte

Pole u Rady a Zastupitelstva (`pecky-jednani.json`):

- `agenda[]` — `n`, `t` (název bodu), `predkladatel`, `duvodova_zprava`
  (nejlepší zdroj věcného obsahu), `duration_seconds`.
- `resolutions[]` — `n` (číslo usnesení), `item` (název bodu), `text`
  (znění), `pro` / `proti` / `zdrzel`.
- `attendance` — `present`, `total`, `present_names`, `absent_names`,
  `changes` (odchody a příchody během jednání).
- `venue`, `duration_seconds`, `links` (zápis, usnesení, pozvánka, PDF,
  audio).

U komisí, výborů a ŠR navíc `summary[]` (hotové věcné shrnutí z zápisu —
vychází se z něj, protože tato jednání často nehlasují) a `chair`.

Odkaz na zápis (`links.minutes`) se nenačítá automaticky. Přečíst ho
jen tehdy, když data nestačí (např. bod bez `duvodova_zprava` a bez
usnesení) — a pak to ve výstupu uvést.

## 3. Postup

1. Najít záznam (§1) a zapsat si hlavičku: typ, číslo/rok, datum, místo,
   délka, přítomnost.
2. Projít `agenda[]` bod po bodu. Procedurální body (určení zapisovatele,
   schválení programu, kontrola plnění usnesení, „různé“) **do shrnutí
   nepatří**, jen se zmíní délka diskuse, pokud je výrazná.
3. Ke každému věcnému bodu přiřadit usnesení (`resolutions[]` podle
   `item`) a výsledek hlasování.
4. Má-li zastupitelstvo textový přepis záznamu, projít ho a doplnit, co
   v datech chybí (§5 → „Doplnění z přepisu záznamu“).
5. Vybrat **nejdůležitější témata** (§4).
6. Napsat **Článek** (§5).
7. Zmínky o tělocvičně, vodě a obchvatu promítnout do jejich sekcí (§5 →
   „Promítnutí do tématických sekcí“).
8. Nejisté údaje z přepisu a rozpory zapsat do `jednani/k-overeni.md` a
   ve výpisu běhu na soubor odkázat (§5 → „Soubor k ověření“).
9. Zkontrolovat výstup proti §7, uložit (§1b) a spustit
   `python3 scripts/build.py`.

## 4. Výstup 1: Nejdůležitější témata

5 až 6 témat, seřazených podle významu (ne podle pořadí v programu).
Méně než 5 jen tehdy, když jednání víc věcných bodů nemá; body se
nenatahují rozdělováním jedné věci ani procedurálními body. Zformulovat
jako krátký nadpis + jedna krátká věta s tím nejdůležitějším. Body se
čtou v kartách na Domů a na obrázcích, podrobnosti patří do bloku
Článek (§5).

**Délka a zkracování:**

- **Název:** nejvýš 40 znaků. **Musí sám nést informaci a být
  pochopitelný bez popisu**, protože někde se ukazuje jen on (§9). Říká,
  čeho se bod týká a co se s tím děje nebo jak to dopadlo: „Nájem v
  obecních bytech vzroste o 20 %“, ne „Nájem v obecních bytech“. Nestačí
  jen téma („Rozpočet“, „Výbory“, „Úniky vody“) ani jméno firmy či
  číslo dokumentu bez věci, které se týká („Dodatek s Vantage Towers“).
  Když předmět záznam neuvádí, popis to řekne.
- **Titulek je konkrétní a začíná věcí nebo výsledkem.** Nepsat obraty
  „Rada řešila“, „Rada rozhodla“, „Rada schválila“, „Rada probrala“,
  „Zastupitelé řešili“, „Na programu je / bylo“ ani jejich obdoby; kdo
  jednal, plyne z karty.
  - **K bodu je usnesení:** napsat výsledek podle jeho znění:
    „Schváleno…“, „Zamítnuto…“, „Doporučeno…“ (rada jen doporučuje
    zastupitelstvu), „Zvolen…“, „Uloženo prověřit…“.
  - **Bez usnesení:** napsat konkrétní zjištění nebo stav („K diagnostice
    piloty přizván znalec“).
  - **Jen pozvánka nebo chybí zápis:** žádný výsledek; napsat návrh nebo
    věc, o kterou jde („Navrženy odměny vedení města“).
  - Výsledek se ověří v `resolutions[]` (znění a hlasování), nestačí
    název bodu. Když pro konkrétní titulek nic není v datech ani
    v přepisu záznamu (§5), bod se vypustí, i kdyby jich pak bylo méně
    než 5.
  Nesmí tvrdit víc, než je v záznamu: doporučení zastupitelstvu není
  schválení, u jednání jen s pozvánkou se nepíše výsledek.
- **Popis** název neopakuje, jen ho doplňuje.
- **Popis:** jedna věta, nejvýš 70 znaků včetně mezer (značky `==` se
  nepočítají). Jedno sdělení; neopakovat název a nepsat úvody typu
  „na programu je“.
- **Datumy lze vypustit**, pokud bez nich bod dává smysl. Nenahrazují se
  vágním údajem („nedávno“, „brzy“).
- **Čísla pozemků (parc. č., p. č., st.) se vypouštějí** z názvu i popisu;
  stačí „část pozemku“, případně obec nebo ulice. Mohou zůstat v článku, kde jsou potřeba.
- Podrobnosti hlasování, čísla smluv a dodatků a jména firem uvádět jen
  tehdy, když je bez nich bod nesrozumitelný.

**Co téma zvedá nahoru** (kritéria, ne vyčerpávající seznam):

- peníze: částky, dotace, rozpočet, rozpočtová opatření, zakázky nad
  750 000 Kč, odpisy a prodeje majetku;
- majetek a stavby: prodej/koupě pozemku, pronájem nebytových prostor,
  dostavba tělocvičny, větší opravy a investice;
- spory a nesouhlas: usnesení s hlasy proti nebo zdržením, delší
  diskuse, odložené nebo stažené body;
- dopad na veřejnost: poplatky, školství, doprava, bezpečnost, volby;
- délka: bod s mimořádně dlouhou diskusí (v `agenda[].duration_seconds`
  vyčnívá nad ostatní body) nebo celkově neobvykle dlouhé či krátké
  jednání (`duration_seconds`; porovnat s typickou délkou stejného typu
  jednání, ne odhadem). Délku uvést konkrétně v minutách a u bodu napsat,
  kolik z celku zabral (v článku; do krátkého popisu stačí
  minuty);
- věci, které se promítají do jiných sekcí webu (Tělocvična, Pozemky,
  Prostory) — u nich to **vždy uvést ve výpisu běhu** (do textu bodu se
  označení „sekce …“ nepíše), viz `CLAUDE.md`
  (kapitola Konvence, „Body jednání se promítají do sekcí…“).

Bod bez usnesení může být důležitý (např. informace starosty) — pak ho
označit jako „bez usnesení“.

## 5. Výstup 2: Článek

Zpravodajský článek o jednání pro čtenáře webu (v detailu jednání je v bílé kartě nad Programem, bez nadpisu; poznámka o autorovi se vykreslí z poslední kurzívní věty a před ni web doplní „Shrnutí sepsal PečkyBot.“).

**Kdy se článek píše:** až když je k jednání **zveřejněný zápis**
(`links.minutes`). Jednání jen s pozvánkou (budoucí nebo čerstvě proběhlé
bez zápisu) má v souboru jen blok „Nejdůležitější témata“; blok „Článek“
(ani starý „Shrnutí“) se nepíše a tlačítko „Článek“ se nezobrazí. Článek
vznikne při doplnění zápisu, nejpozději při další kontrole jednání.
Build to hlídá: bez `links.minutes` tlačítko nevykreslí, ani kdyby blok
v souboru byl.

**Role:** zkušený zpravodajský novinář českého seriózního média (např. ČTK
nebo iDNES.cz). **Úkol:** na základě podkladů napsat objektivní zpravodajský
článek.

**Podklady:** všechno z §1–2 (záznam jednání: program, důvodové zprávy,
usnesení, hlasování, přítomnost) a textový přepis záznamu z videa, pokud je
dostupný (viz „Doplnění z přepisu záznamu“ níže). Nic jiného.

**Přepis u zastupitelstva:** jednotlivé body zastupitelstva je vhodné
doplnit o detaily z přepisu (kdo co navrhl nebo namítl, odpovědi vedení,
dotazy občanů, ústní informace). U bodů, které mají v zápise **krátký nebo
žádný text** (informace vedení města, diskuse občanů, zprávy výborů, kontrola
plnění usnesení, různé), je **přepis primárním zdrojem**. Usnesení a výsledky
hlasování se vždy berou ze zápisu.

**Struktura článku:**

1. **Titulek:** úderný a výstižný, bez otazníků a bulvárních frází,
   **nejvýš 70 znaků** včetně mezer.
2. **Perex** (úvodní odstavec): shrnuje to nejdůležitější a odpovídá na
   otázky kdo, co, kdy, kde a proč; **nejvýš 3 věty**.
3. **Tělo článku:** obrácená pyramida, od nejdůležitějších informací po méně
   podstatné detaily. Odstavec má **nejvýš 3–4 věty** a nese jednu hlavní
   myšlenku. **Tělo se dělí na oddíly s vlastním mezititulkem**, aby se
   dlouhý text dobře četl: jeden oddíl = jedno téma nebo bod jednání
   (u zastupitelstva zpravidla jeden bod programu, souvisí-li spolu, i víc
   bodů). Mezititulek je krátký (nejvýš ~50 znaků), věcný, bez otazníků,
   zvýraznění a odkazů; barvu mezititulku určuje web podle typu jednání (rada bordó, zastupitelstvo cyan, ostatní barva textu); první oddíl za perexem mezititulek má také. Články
   do ~1 500 znaků bez mezititulků vystačí. Čísla usnesení (`UR-…` / `UZ-…`) se uvádějí v závorce za
   rozhodnutím, které se jich týká.
4. **Citace:** přímá řeč z podkladů (znění usnesení nebo důvodové zprávy,
   vystoupení z přepisu), doslova, s **celým jménem a funkcí mluvčího**.
   Funkce se ověřuje proti panelu Lidé (`lide/`), ne podle zápisu; nelze-li ji
   doložit, uvede se jen jméno. **Vybrané citace (1–4 za článek, u článku nad 6 000 znaků 1–6, ty nejvýstižnější; rozložit je napříč článkem: zpravidla jedna na oddíl, nejvýš dvě, a aspoň jedna ve druhé polovině, pokud přepis nabízí něco použitelného) se v souboru píšou jako
samostatný odstavec** `> Jméno Příjmení (id-osoby), funkce: „citace“` — web ji
vykreslí s avatarem mluvčího (`id-osoby` je id v `lide/people.json`, např.
`paluskam`; funkce je nepovinná). Obrys avataru má barvu uskupení, za které mluvčí k datu jednání zasedal nebo kandidoval (build ho určí z `lide/affiliations.json`, stejně jako `pcPartyIdAt()`); bez uskupení zůstane neutrální. Řádku citace předchází věta, která ji uvede
(kdo, k čemu), a text se v odstavci před ní ani po ní neopakuje. Mluvčí musí
být v panelu Lidé a doložený v přepisu; není-li jistý, citace se nepíše.
Kratší úryvky uvnitř věty zůstávají v odstavci v „…“ (kurzívou). **Není-li v podkladech použitelná citace,
   článek je bez ní** — nic se nevymýšlí ani neparafrázuje do uvozovek.
5. **Kontext / závěr:** stručné doplnění souvislostí nebo dalšího vývoje
   (termíny, navazující kroky, délka a účast na jednání, informace bez
   usnesení).

**Styl a tón:**

- Spisovná, srozumitelná čeština v aktivním rodě.
- **Absolutní objektivita:** žádná hodnotící přídavná jména (skvělý,
  tragický, šokující…), pokud nejsou součástí přímé citace.
- **Přísný zákaz halucinací:** jen fakta z podkladů. Žádné domýšlené
  detaily, čísla ani citace; co v podkladech chybí, se buď přizná
  („důvodová zpráva k bodu není“), nebo vynechá.
- **Rozsah podle potřeby, nejvýš 10 000 znaků včetně mezer.** Délku
  se nenavyšuje uměle: krátké jednání má krátký článek. Raději víc detailů
  než míň: u každého zařazeného bodu uvést konkrétní údaje (částky, termíny,
  hlasování, hlavní důvod z důvodové zprávy, kdo co navrhl nebo namítl, u
  zastupitelstva i podrobnosti z přepisu). Nedůležité body se vynechají
  (§4 → „Co téma zvedá nahoru“), zařazené se rozepíšou.
- **Související (odkazy na jiné části webu).** Pod oddílem lze přidat řádek
  `+ Související: telocvicna, usneseni:UZ-105-10/26, jednani:2026-12-16-zastupitelstvo#bod-7`.
  Položka je id stránky z `MANIFEST`/`EXTRA_PAGES` v `scripts/build.py`
  (`telocvicna`, `voda`, `plan`, `pokladna`, `pozemky`, `prostory`, `smlouvy`,
  `zakazky`, `obchvat`, `kalendar`, `absence`, `odpracovano`,
  `youtube`, `usneseni-ukoly`, `svoz`…), `usneseni:<číslo>` nebo
  `jednani:<datum>-<rada|zastupitelstvo>[#bod-N]`; popisek a adresu doplní
  build, neznámá položka shodí build. Pravidla: nejvýš tři odkazy; jen když cílová
  stránka obsahuje data k tématu oddílu (podle tabulky témat → sekcí v
  `CLAUDE.md`), ne obecné „viz Jednání“; nejdřív konkrétní (usnesení, bod
  programu), pak sekce; z vlastního jednání jen body programu (viz další bod), ani
  na usnesení, která už jsou v textu odstavce; **osoby se v Související
  neuvádějí**. Většina oddílů blok mít nemá. Řádek je pod posledním odstavcem
  oddílu a PečkyBot ho nečte.
- **Odkazy na body programu (jen zastupitelstvo).** Každý oddíl, který
  odpovídá bodu programu, má v Souvisejících odkaz na ten bod. Má-li oddíl
  v textu číslo usnesení, doplní ho build sám. Oddíl bez usnesení (informace,
  diskuse) ho dostane ručně: `jednani:<datum>-zastupitelstvo#bod-N`; stejně
  i bod bez usnesení v oddílu, který shrnuje víc bodů. Nejvýš tři body na
  oddíl (nad rámec limitu tří ostatních odkazů). Oddíl, který žádnému bodu
  neodpovídá (např. „Průběh jednání“), zůstane bez odkazu.
- **Zvýraznění důležitých informací** `==text==` (v článku tučně): částky,
  data a termíny, jména, výsledek hlasování a další údaj, na kterém bod
  stojí. Střídmě, nejvýš dvě až tři zvýraznění na odstavec, každé
  zpravidla 1–5 slov (číslo i slova, která k němu patří, např.
  „==schodek 113,3 mil. Kč==“). Zvýrazněný text nesmí obsahovat odkaz na
  usnesení. Titulek a perex se nezvýrazňují.
  Úplný přehled bodů a usnesení je v programu jednání.
- Ostatní pravidla textu viz §6 (bez „my“, konkrétní časové údaje, soukromí,
  zmínky jednání jako odkazy).
- **Jména občanů a soukromé okolnosti** smějí v článku být, pokud k věci
  patří. **Ve výpisu běhu na ně vždy upozornit:** vypsat jména soukromých
  osob a soukromé okolnosti (zdraví, rodinné poměry apod.), které článek
  obsahuje, aby je uživatel mohl před publikací posoudit. Údaje zakryté
  ve zdroji (`███…`) se i tak nerekonstruují.

**Formát v souboru** (bez nové značky, web i PečkyBot čtou běžný text):
první řádek je titulek celý tučně, druhý je perex, pak jeden řádek na odstavec,
na konci **jednořádková kurzívní poznámka o podkladech**. **Mezititulek je
samostatný řádek `### Text`** (prostý text) před prvním odstavcem oddílu;
jiné nadpisy a odrážky se v článku nepoužívají. Vybraná citace je samostatný řádek `> Jméno (id), funkce: „text“` (viz bod 4). Zvýraznění `==…==` se vykreslí tučně a citace v „…“ kurzívou; PečkyBotovi
se předá jako čistý text.

**Závěrečná poznámka** (1 věta, kurzívou): z čeho článek vychází (program,
důvodové zprávy, usnesení, případně přepis záznamu), že zápis z diskuse nebyl
čten, pokud tomu tak je, a že v podkladech nebyla citace, pokud chybí.

**Doplnění z přepisu záznamu (zastupitelstvo).** Má-li jednání textový
přepis (`jednani/prepisy/opravene/{datum}-zastupitelstvo.txt`, viz
`README.md` → „Přepisy záznamů zastupitelstva“), lze jím článek doplnit.
Přepis je strojový (titulky YouTube), proto:

- Doplňuje: fakta o usneseních a hlasování se berou ze zápisu
  a `resolutions[]`; z přepisu to, co v datech chybí nebo je tam jen stručně
  (průběh diskuse, vystoupení zastupitelů a občanů, odpovědi vedení, ústní
  informace starosty, oznámení dalších termínů, čísla uvedená jen ústně).
  U bodů s krátkým nebo žádným zápisem je přepis primárním zdrojem (§5
  výše); řečníka, který z přepisu není jednoznačný, nejmenovat („vedení
  města“, „zástupce“).
- Článek se bez zápisu nepíše (§5 → „Kdy se článek píše“), takže výsledek
  bodu s usnesením se nikdy neodvozuje z přepisu.
- Jména, čísla a citace z přepisu se přebírají jen tam, kde jsou jednoznačné
  (jména se ověří proti `lide/`); sporná místa se vynechají, ne domýšlejí.
  Citace z přepisu jen tehdy, když je znění i řečník jisté; strojový přepis
  obsahuje chyby, proto se jinak dává přednost citaci ze zápisu nebo usnesení.
- Vystoupení se popisují neutrálně (kdo co navrhl nebo namítl, jak
  odpovědělo vedení), bez hodnocení a bez spekulací o motivech.
- Soukromé a osobní věci řečníků a občanů smějí být v článku, pokud
  k věci patří; platí upozornění ve výpisu běhu (§5).
- Poznámka na konci to uvede: „… a ze strojového přepisu záznamu, který
  obsahuje chyby; údaje z něj je třeba ověřit ve videu“.
- V „Nejdůležitějších tématech“ může být i téma bez usnesení, popisuje-li
  konkrétní zjištění nebo stav, který v přepisu jednoznačně zazněl (§4 →
  „Bez usnesení“). Nepíše se jako rozhodnutí („Schváleno…“) a nejisté
  údaje do tématu nepatří. V článku je takový bod označený „bez
  usnesení, z přepisu“.
- **Soubor „k ověření“.** Údaje převzaté z přepisu, které jsou nejisté
  (čísla řečená „tuším“, nejasný řečník, částky, data), se zapíší do
  `jednani/k-overeni.md` pod nadpis jednání, který odkazuje na detail jednání
  (`/jednani/RRRR-MM-DD-<typ>/`); u každého údaje se uvede důvod, proč ho ověřit. Po každém stažení nového
  jednání se v závěru běhu do chatu vypíše odkaz na tento soubor
  ([k-overeni.md](jednani/k-overeni.md)).
- **Volby a odměny.** Kdykoli článek zmiňuje volby (účast, mandáty, hlasy), údaje se ověří proti sekci Volby (`/volby/<rok>/`) nebo zdroji volby.gov.cz; výše odměn a jiné částky se ověří proti zápisu a usnesením. Rozpory se uvedou v `jednani/k-overeni.md`.
- **Promítnutí do tématických sekcí.** Při psaní článku vždy hledat
  zmínky o tělocvičně (dostavba ZŠ, piloty, statik, dodatky, cena),
  vodě (úniky, nákup vody, vydatnost zdrojů, vodojem, Pečecké služby)
  a obchvatu (územní řízení, projekce, kraj) a doplnit je do sekcí
  Tělocvična (`content/telocvicna.html`), Voda (`content/voda.html`)
  a Obchvat (`content/obchvat.html`) podle jejich README; údaje z
  přepisu se tam označí „podle strojového přepisu záznamu“ a přidají
  do `jednani/k-overeni.md`.

## 6. Pravidla textu

Platí `CLAUDE.md` → Konvence:

- **Česky, srozumitelně pro širokou veřejnost.** Zkratky a odborné
  pojmy při prvním výskytu rozepsat (JPO II. = jednotka požární
  ochrany).
- **Žádné „my“** (máme, jsme, našli jsme) ani interní slang. Psát
  věcně a neosobně.
- **Konkrétní časové údaje** (žádné „dlouho“, „často“) — vždy číslo
  nebo období.
- **Žádná vymyšlená data.** Každý údaj musí být v záznamu. Co chybí,
  se přizná („důvodová zpráva k bodu není“), nedomýšlí se.
- **Zmínky jednání jako odkazy** při použití na webu: „RM 36/2026“ →
  `/jednani/2026-10-12-rada/`. V chatové odpovědi stačí prostý text.
- **Čísla usnesení v článku** se píšou vždy celá („UZ-97-10/26 a UZ-98-10/26“,
  ne „UZ-97 a UZ-98-10/26“ ani „UR-391 až UR-396-45/26“) a každé usnesení
  v textu má své číslo v závorce. Build z nich udělá odkaz na detail
  usnesení v sekci Usnesení (`/usneseni/#UZ-103-10/26`); neúplné číslo
  zůstane prostým textem. Platí jen pro článek, v ostatních textech webu
  vede číslo usnesení na jednání (`CLAUDE.md`).
- **Soukromí:** údaje zakryté ve zdroji (`███…`) nerekonstruovat ani
  nehádat; psát „nájemkyně“, „nájemce“. Jména občanů a soukromé okolnosti
  jsou v článku povolené (§5), ale vždy se hlásí ve výpisu běhu. Nepravomocně
  rozhodnuté věci konkrétních zaměstnanců se do článku nedávají (stejně jako
  v datech, viz README sekce Komise).
- **Nehodnotit.** Článek popisuje, co se projednalo a jak se
  hlasovalo, bez vlastního názoru a bez politických soudů.
- **Datum a budoucí termíny:** budoucí datum na webu má vždy chip
  s relativním údajem (`.fut-chip`), viz `CLAUDE.md`.

## 7. Kontrola před odevzdáním

- Článek má titulek (tučný první řádek) do 70 znaků, perex do 3 vět, odstavce do 3–4 vět
  a rozsah nejvýš 10 000 znaků včetně mezer; žádné odrážky ani hodnotící přídavná jména
  (mimo citace). Důležité údaje jsou zvýrazněné `==…==`, střídmě (§5).
- Jména občanů a soukromé okolnosti v článku jsou vypsané ve výpisu běhu.
- Každá citace je v podkladech doslova, s celým jménem a ověřenou funkcí; bez citace
  v podkladech je článek bez citace.
- Témat je 5 až 6, pokud je jednání má (§4), název má nejvýš 40 znaků, popis nejvýš
  70 znaků a v tématech nejsou čísla pozemků.
- Všechny částky, plochy, data a čísla usnesení opsané ze záznamu a
  ověřené zpětným porovnáním.
- Počet usnesení a hlasování odpovídá `resolutions[]` (`pro`/`proti`/
  `zdrzel`); u rady počítat `present` v době hlasování (viz
  `attendance.changes` — odchod člena mění počet hlasů).
- Článek obsahuje nejdůležitější body (§4 → „Co téma zvedá nahoru“); úplný
  přehled bodů a usnesení je v programu jednání. Procedurální body se nevypisují.
- U bodů, které patří do sekcí Tělocvična / Pozemky / Prostory, je to
  uvedeno ve výpisu běhu.
- `grep -iE "\b(máme|jsme|naše|našich|nám|nás)\b"` na výstupu nic
  nenajde (kromě citací).

## 8. Vzorový výstup

Zastupitelstvo města 10/2026 (16. 12. 2026) — viz záznam
`/jednani/2026-12-16-zastupitelstvo/`; soubor je
`jednani/shrnuti/2026-12-16-zastupitelstvo.md`. Vzor ukazuje i zvýraznění
`==…==`, údaje z přepisu a jména občanů (ve výpisu běhu na ně uživatele
upozornit, §5).

> **Nejdůležitější témata**
> 1. **Schválen rozpočet 2027 se schodkem** — Výdaje ==305,9 mil. Kč== proti příjmům 192,6 mil. Kč.
> 2. **Poplatek za odpad zdraží na 1 200 Kč** — ==O 200 Kč ročně víc== od roku 2027.
> 3. **Tělocvična: schválen dodatek č. 3** — Střecha nad jídelnou má nový termín 15. 1. 2027.
> 4. **Schváleno čerpání fondů obnovy vody** — ==5,67 mil. Kč na vodovody== a 3,35 mil. Kč na kalolis.
> 5. **Nové odměny neuvolněných zastupitelů** — Platí od 1. 1. 2027, jiný návrh neprošel.
> 6. **Plán rozvoje města se prodlužuje** — Do konce roku 2027, nový plán se má připravit.
>
> **Článek**
> **Zastupitelé schválili schodkový rozpočet 2027 a dražší odpad**
> Zastupitelstvo města Pečky schválilo 16. 12. 2026 v Kulturním domě rozpočet na rok 2027 s výdaji 305,9 mil. Kč a příjmy 192,6 mil. Kč. Schodek 113,3 mil. Kč pokryjí úspory z minulých let. Poplatek za odpad stoupne od 1. 1. 2027 z 1 000 na 1 200 Kč ročně.
> ### Rozpočet na rok 2027
> Rozpočet je schodkový: příjmy ==192 628 600 Kč==, výdaje ==305 924 000 Kč==, schodek ==113 295 400 Kč== (UZ-103-10/26). Pro hlasovalo ==17 zastupitelů==, proti byli ==Ondřej Schulz== a ==Tadeáš Lebduška==. Rozprava trvala 19 min 35 s. Předseda finančního výboru ==Petr Zedník== uvedl, že úvěr na dostavbu tělocvičny se podle výhledu čerpá až od roku 2028.
> Schulz v rozpravě uvedl, že podle něj zůstane z rezerv zhruba ==2 %== a metodika doporučuje 10 až 15 %.
> > Ondřej Schulz (schulzo), zastupitel: „Za mě je to špatně a já rozpočet nepodpořím.“
> Starosta ==Milan Paluska== odpověděl, že za posledních 22 let nezažil zastupitelstvo, které by rozpočet proinvestovalo ze 100 %, a že v rozpočtu nejsou započtené příjmy od developerů. Zastupitel ==Martin Jedlička== dodal, že úvěr 100 mil. Kč se podle plánu bude čerpat až v roce 2028.
> ==Alena Švejnohová== se ptala na příjmy od developerů a na příspěvek ==828 920 Kč== z Velkých Chvalovic za rozšíření haly. Ten v rozpočtu není, protože je vázaný na vydání stavebního povolení; do rozpočtu přijde rozpočtovým opatřením. Po schválení rozpočtu se ještě vyjádřila.
> > Alena Švejnohová (svejnohovaa), zastupitelka: „Všichni máme strašně důležitý úkol zachránit tohle město od větších problémů s vodou, než má.“
> Střednědobý výhled rozpočtu na roky 2027–2031 zastupitelé schválili 18 hlasy, jeden se zdržel (UZ-102-10/26). Podle důvodové zprávy nahrazuje výhled z 17. 12. 2025, hlavně kvůli změně výše a termínů výdajů na dostavbu tělocvičny.
> + Související: pokladna
> ### Poplatek za odpad stoupne na 1 200 Kč
> Vyhláška o poplatku za odpad zvyšuje sazbu na ==1 200 Kč== za rok a posouvá splatnost z 31. 3. na ==30. 4.== (UZ-106-10/26; 15 pro, 2 proti, 2 se zdrželi). Důvodová zpráva uvádí růst výdajů odpadového hospodářství. Protinávrh ==Ivany Trčkové== na ==1 100 Kč== neprošel (10 : 4 : 5).
> Starosta ke zvýšení poplatku uvedl následující.
> > Milan Paluska (paluskam), starosta: „Není to jenom ve městě Pečky, ono je to celorepublikový trend.“
> Podle něj v Trutnově poplatek vzrostl ze 700 na 1 200 Kč. V závěrečném slově zazněl výpočet, že město letos doplácí zhruba 500 Kč na občana a bez zvýšení by příští rok doplácelo 600 Kč, tedy asi 3 mil. Kč. Schulz upozornil, že 1 200 Kč je nejvyšší možná sazba a uvažuje se o zvýšení na 1 600 až 1 700 Kč.
> Místostarosta ==Zdeněk Fejfar== zdůraznil růst nákladů.
> > Zdeněk Fejfar (fejfarz), místostarosta: „ty náklady nám jdou opravdu nahoru“
> Podle něj skládkování zdražuje o 100 Kč na tunu. Trčková zdůvodnila protinávrh tlakem na výdaje rodin; 100 Kč rozdílu by podle ní znamenalo zhruba půl milionu korun. Jedlička navrhl vozit odpad na sídlišti jen jednou za 14 dní, Švejnohová slevu pro rodiny s dětmi a ==Jiří Katrnoška== úlevu pro seniory od 75 let.
> + Související: svoz
> ### Odměny zastupitelů od ledna 2027
> Nová tabulka odměn neuvolněných zastupitelů platí od ==1. 1. 2027== (UZ-104-10/26; 15 pro, 4 se zdrželi). Podle důvodové zprávy zvyšuje odměny procentuálně stejně jako u uvolněných zastupitelů, navrhuje odměnu pro zastupitele pověřeného řízením městské policie a novou odměnu neuvolněné místostarostky. Starosta uvedl, že růst činí zhruba 5 %, příplatek za vedení městské policie je ==2 000 Kč== podle zákona a místostarostka Trčková pracuje na radnici víc hodin, než v minulém období druhý místostarosta. Částky jsou jen v příloze bodu.
> Protinávrh Martina Jedličky, podle kterého by odměnu dostali i předsedové komisí a výborů, neprošel (5 : 5 : 9). Rada se na návrhu neshodla a nechala ho na zastupitelstvu. Jedlička uvedl, že tabulku poslal pozdě kvůli problémům s připojením po kybernetickém útoku.
> + Související: odpracovano, absence
> ### Tělocvična: nový termín opravy střechy
> Dodatek č. 3 ke smlouvě o dostavbě učeben a tělocvičny posouvá dílčí termín opravy střechy nad jídelnou z 31. 12. 2026 na ==15. 1. 2027==, při čerpání celé rezervy 16 dní na ==1. 2. 2027== (UZ-105-10/26; 19 pro). Důvodová zpráva uvádí nepředvídané zjištění po odkrytí střešního pláště a nepříznivé počasí. Starosta uvedl, že parotěsnou fólii nešlo za mrazu nalepit hořákem. Cena ani termín dokončení stavby se nemění.
> Starosta dále informoval, že se projektuje odlehčení konstrukce tělocvičny; objednávku má docent a soudní znalec. Návrh řešení má být do ==30. 3.== a pak má následovat položkový výkaz výměr k ocenění. Podle projektanta se nezmění vnější plášť budovy. Družina je kvůli zatékání mimo provoz a děti jsou rozdělené do tříd; opravu přes Vánoce hradí zhotovitel z pojistky.
> + Související: telocvicna
> ### Strategický plán města
> Strategický plán se prodlužuje do ==31. 12. 2027== s akčním plánem na rok 2027 (UZ-100-10/26). Tajemnice městského úřadu má zajistit přípravu plánu na roky 2028–2037 a předložit ho zastupitelstvu do 31. 12. 2027 (UZ-101-10/26). Švejnohová se ptala, jak se zastupitelé zapojí do harmonogramu na leden a únor (pracovní skupiny, veřejný dotazník, externí zpracovatel). ==Michala Dekiská== odpověděla, že do komisí plánují oslovit zastupitele, příspěvkové a další organizace a že dotazník je připravený a půjde zastupitelům k připomínkám.
> + Související: plan
> ### Voda: úniky, fondy obnovy a cena
> Starosta informoval o měření úniků pitné vody, které proběhlo dvakrát. Našlo velký únik v areálu bývalé Tony a poruchu u radnice. Poděkoval jednateli Pečeckých služeb ==Michalu Pavlasovi==, který hladinu sleduje i o víkendech, a uvedl, že úniky chtějí zastavit do Vánoc. Voda se dál nakupuje od obce Radim.
> Zastupitelé schválili čerpání Fondu obnovy vodovodů ==5 666 522,19 Kč==, z toho 4 462 783 Kč na řad na Bačově, a Fondu obnovy kanalizací ==3 352 857,48 Kč== na kalolis v čistírně (UZ-97-10/26 a UZ-98-10/26). Fond se tvoří z pachtovného, které město jako majitel vodovodu stanovuje provozovateli. V částce je 818 883 Kč, o které opravy přesáhly podíl Pečeckých služeb. Rozpočtové opatření č. 12/2026 přidává na opravy vodovodního majetku ==819 tis. Kč== (UZ-99-10/26).
> K vodnému a stočnému pro rok 2027 zastupitelé dostali informaci; cenu neschvalují, stanovila ji valná hromada Pečeckých služeb 7. 12. Konkrétní ceny zápis neuvádí. Na dotaz Švejnohové zaznělo, že zlevnění se příští rok nečeká: vodu od Radimi bude třeba kupovat, dokud se nenajde jiný zdroj, a v ceně je už zhruba milion korun na opravy.
> + Související: voda
> ### Bezpečnost silničního provozu
> Akční plán BESIP 2027–2028 prošel 19 hlasy (UZ-107-10/26). Schulz upozornil na křižovatku Sladkovského, Hálkovy třídy a ulice Jana Švermy, kde se za 22 měsíců stalo 10 nebo 11 nehod, a navrhl doplnit značení. Starosta uvedl, že město požádalo dopravní odbor v Kolíně o povolení dalších opatření, případně na náklady města, a o výsledku chce informovat na dalším zasedání. Katrnoška doporučil firmu Sedos a starosta slíbil, že o schůzku požádá a Katrnošku přizve.
> ### Kontrolní výbor a plnění usnesení
> Kontrolní výbor podle předsedkyně Švejnohové našel u dvou usnesení rady nedodržené termíny a navrhl je včas posouvat.
> > Alena Švejnohová (svejnohovaa), zastupitelka a předsedkyně kontrolního výboru: „aby nám to tam nezůstalo svítit červeně“
> Výbor požádal také o podklady k porovnání dodavatelů plynu z rady 14. 9. 2026. Žádné usnesení nepřijal.
> Tajemnice ==Pavlína Nepovímová== při kontrole plnění usnesení uvedla dva nesplněné úkoly. Hlídání úroků u úvěru na tělocvičnu má převzít finanční výbor, který určí odpovědnou osobu. Transformace DSO Pečecký region čeká na 15 obcí, které se zatím nepodařilo sehnat; splnění se čeká v prvním čtvrtletí 2027.
> + Související: usneseni-ukoly
> ### Diskuse občanů
> V diskusi občanů zazněl dotaz na opravu přivaděče v Tatcích. Vedení města uvedlo, že ji chce zahájit v příštím roce; projekt je hotový a čeká na souhlasy vlastníků pozemků. Zhotovitel má být vybrán v první třetině roku. Dopad na cenu vody neodhadlo.
> Schulz se ptal na technologii opravy. Vedení města popsalo vložení plastového rukávu do stávajícího potrubí s jámami zhruba po 250 m a nabídlo schůzku s projektantem.
> Katrnoška, který je zastupitelem sedmé volební období, vyzval ke zřízení sportovní komise.
> > Jiří Katrnoška (katrnoskaj), zastupitel: „sportovní komise se měla nějakým způsobem jmenovat“
> Pozval také na 47. Pečeckou desítku ==13. 3. 2027==. ==Hana Kuprová== pozvala na Pečecký pohár ==9. 1. 2027==; výtěžek půjde ==Adamovi Syrůčkovi==, bývalému žákovi základní školy, kterého autoimunitní onemocnění upoutalo na invalidní vozík. ==Lukáš Hanzelín== pozval na městský ples ==23. 1. 2027==.
> Další dotaz z veřejnosti se týkal výsadby stromu ==Lenky Třískové==; tazatelkou byla bývalá členka zastupitelstva Vosecká. Strom je vysazený a lavička s cedulkou se podle starosty osadí na jaře.
> + Související: kalendar
> ### Průběh jednání
> Jednání trvalo 2 h 30 min, přítomno bylo 18 z 21 zastupitelů, během jednání 19. Přijato bylo 12 usnesení, dva protinávrhy neprošly. Hlasování v aplikaci se několikrát zdrželo kvůli přetíženému serveru.
> + Související: absence, youtube
> *Článek vychází ze zápisu, usnesení a strojového přepisu záznamu, který obsahuje chyby; citace a údaje z přepisu je třeba ověřit ve videu.*

## 9. Zobrazení na webu: banner „Z poslední Rady města“

Témata a článek se využívají takto.

**Kde se ukazují body z „Nejdůležitějších témat“.** Všechna místa čtou
stejný blok, zvlášť se pro ně nic nepíše. Rozdíly dělá `scripts/build.py`:

| Místo | Co se z bodů ukáže | Bez souboru shrnutí |
|---|---|---|
| Karty jednání na Domů (`_dash_shrnuti()`, `_zaznam_bod()`) | název a za ním na stejném řádku popis, oddělený dvojtečkou, bez čísel usnesení | bez zápisu první 3 věcné body z pozvánky; se zápisem karta nevznikne |
| Obrázek jednání pro sociální sítě (`_jednani_insta_json()`) | název i popis, bez čísel usnesení | bez zápisu 5 bodů z pozvánky; se zápisem jednání chybí |
| Pozvánka na budoucí zastupitelstvo, tentýž obrázek (`_zm_temata_li()`) | jen názvy a „a další...“ | 5 bodů z pozvánky, pokud není zápis |
| Banner příštího zastupitelstva na Domů (`_zm_temata()`) | jen názvy, bez čísel usnesení | 5 bodů z pozvánky, pokud není zápis |

Zkrácení bodu v souboru se proto projeví na všech místech najednou.
Body z pozvánky jsou názvy bodů programu (v kartách a na obrázku
i s předkladatelem); limity délky z §4 se na ně nevztahují. Když jsou
dlouhé, napsat soubor shrnutí. Na obrázku se při nedostatku místa
zmenšuje písmo a ve formátu 1:1 se mohou vynechat avatary.

- **Sekce Jednání** (detail jednání, všechny typy): blok *Nejdůležitější témata* vedle programu
  (název i popis, bez čísel usnesení; rada a zastupitelstvo bez souboru i zápisu mají 3 body
  z pozvánky). Blok *Článek* je v detailu jednání v bílé kartě nad Programem. Data: `jednani/detail-shrnuti.json`
  (generuje build).
- **Rada města a zastupitelstvo:** soubory `{datum}-rada.md` a
  `{datum}-zastupitelstvo.md` se zobrazí v kartách **„Rada města N/RRRR“**
  (bordó) a **„Zastupitelstvo města N/RRRR“** (modrá) na Domů (z bloku *Nejdůležitější témata*: tučné názvy a pod nimi popisy,
  tlačítko „Přijatá usnesení“ → `/usneseni/#rada-RRRR-MM-DD` resp.
  `#zastupitelstvo-RRRR-MM-DD`). Karty stojí ve vodorovně
  posuvném pásu „Poslední jednání“ nad kartami témat: 10 nejnovějších
  dohromady, seřazených podle data konání, nejnovější vlevo. Generují je
  `_dash_shrnuti()` a `_dash_zaznamy()` v `scripts/build.py`. Po vytvoření souboru
  stačí `python3 scripts/build.py`.
  - **Budoucí jednání a jednání jen s pozvánkou:** nemá-li jednání zápis
    (`links.minutes`) ani soubor shrnutí, build samo vezme první věcné body programu
    z pozvánky (`agenda[]`, bez rutinních bodů) a kartu označí chipem „za N dní“
    a poznámkou „Vybrané body z pozvánky“. Soubor shrnutí z pozvánky psát jen
    tehdy, když má být výběr témat kurátorský; po doplnění zápisu se shrnutí
    napíše (nebo přepíše) podle zápisu.
  - Shrnutí pro zastupitelstvo jsou napsaná pro všech 41 jednání od 16. 6. 2021
    (zpětně doplněno 22. 10. 2026 podle programu, důvodových zpráv a usnesení,
    zápis z diskuse nebyl čten); šipky v banneru listují až k nejstaršímu.
- **PečkyBot (všechna jednání):** `python3 scripts/build.py` načte každý
  soubor `jednani/shrnuti/*.md` do znalostí PečkyBota — fulltext
  (`chunks_shrnuti()` v `scripts/peckybot_sources.py`, úryvky „Shrnutí
  jednání — …“; čte se blok „Článek“, případně starší „Shrnutí“) i dokumentu jednání, který vrací nástroj `cti_dokument`
  (pole `shrnuti_jednani` s `temata` a `shrnuti`, viz
  `scripts/build_peckybot_tools.py`). Nic se nedělá ručně; stačí soubor
  uložit se správným názvem (§1b) a pustit build. Závěrečná kurzívní
  poznámka o zdroji se do PečkyBota nepřenáší.
- **Ostatní jednání** (výbory, komise, ŠR): témata se zobrazí v detailu
  jednání, celé shrnutí se předá PečkyBotovi; bannery na Domů pro ně nejsou.

Vizuálně je to sdílený `.banner` (výchozí bordó, v levém sloupci mřížky Domů nad Pečeckými novinami, seznam
`.banner-topics` v `assets/styles.css`). Hotové 15. 10. 2026 (první soubor
`2026-10-12-rada.md`). Zpětné doplnění starších jednání je volitelné.

## 10. Otevřené body

- Pro zápisy bez `duvodova_zprava` (hlavně starší jednání) zvážit
  načtení PDF zápisu; zatím se jen přiznává neúplnost.
