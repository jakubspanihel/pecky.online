# Instrukce: shrnutí jednání (Nejdůležitější témata + Článek)

Postup, jak z jednoho záznamu v sekci Jednání připravit krátké shrnutí
podle probíraných bodů. Funguje pro zastupitelstvo, radu, komise, výbory
i školskou radu.

**Kdy se volá:** vždy, když se do seznamu jednání přidá nové jednání
(nebo se u existujícího doplní zápis/usnesení) — jako krok kontrol
Jednání, Komisí a Výborů (viz `automation-kontrola-usneseni-cz.md` →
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

**Celý blok „Článek“ je veřejný**: na Domů ho otevírá tlačítko „Článek“ na kartě
jednání (okno „PečkyBot píše článek“) a build ho předá i PečkyBotovi, který z něj
odpovídá. Pravidla textu z §6 (hlavně soukromí) proto
platí bez výjimky.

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
Domů). Co a jak zvýraznit, určuje pravidlo výše; kromě čísel lze označit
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

Zpravodajský článek o jednání pro čtenáře webu (otevírá ho tlačítko „Článek“
na kartě jednání na Domů a v detailu jednání).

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

**Struktura článku:**

1. **Titulek:** úderný a výstižný, bez otazníků a bulvárních frází,
   **nejvýš 70 znaků** včetně mezer.
2. **Perex** (úvodní odstavec): shrnuje to nejdůležitější a odpovídá na
   otázky kdo, co, kdy, kde a proč; **nejvýš 3 věty**.
3. **Tělo článku:** obrácená pyramida, od nejdůležitějších informací po méně
   podstatné detaily. Odstavec má **nejvýš 3–4 věty** a nese jednu hlavní
   myšlenku. Čísla usnesení (`UR-…` / `UZ-…`) se uvádějí v závorce za
   rozhodnutím, které se jich týká.
4. **Citace:** přímá řeč z podkladů (znění usnesení nebo důvodové zprávy,
   vystoupení z přepisu), doslova, s **celým jménem a funkcí mluvčího**.
   Funkce se ověřuje proti panelu Lidé (`lide/`), ne podle zápisu; nelze-li ji
   doložit, uvede se jen jméno. **Není-li v podkladech použitelná citace,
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
- **Rozsah přibližně 3 000 znaků včetně mezer.** Raději víc detailů než míň:
  u každého zařazeného bodu uvést konkrétní údaje (částky, termíny, hlasování,
  hlavní důvod z důvodové zprávy, kdo co navrhl nebo namítl). Nedůležité body
  se vynechají (§4 → „Co téma zvedá nahoru“), zařazené se rozepíšou.
  Úplný přehled bodů a usnesení je v programu jednání.
- Ostatní pravidla textu viz §6 (bez „my“, konkrétní časové údaje, soukromí,
  zmínky jednání jako odkazy).

**Formát v souboru** (bez nové značky, web i PečkyBot čtou běžný text):
první řádek je titulek celý tučně, druhý je perex, pak jeden řádek na odstavec,
na konci **jednořádková kurzívní poznámka o podkladech**. Odrážky a nadpisy
`#` se v článku nepoužívají.

**Závěrečná poznámka** (1 věta, kurzívou): z čeho článek vychází (program,
důvodové zprávy, usnesení, případně přepis záznamu), že zápis z diskuse nebyl
čten, pokud tomu tak je, a že v podkladech nebyla citace, pokud chybí.

**Doplnění z přepisu záznamu (zastupitelstvo).** Má-li jednání textový
přepis (`jednani/prepisy/opravene/{datum}-zastupitelstvo.txt`, viz
`README.md` → „Přepisy záznamů zastupitelstva“), lze jím článek doplnit.
Přepis je strojový (titulky YouTube), proto:

- Doplňuje, nenahrazuje: fakta o usneseních a hlasování se berou ze zápisu
  a `resolutions[]`; z přepisu jen to, co v datech chybí (průběh diskuse,
  vystoupení občanů, odpovědi vedení, ústní informace starosty, oznámení
  dalších termínů, čísla uvedená jen ústně).
- **Bez zápisu** (jen pozvánka) jde o jediný zdroj výsledků: výsledek bodu
  („přijat“, „nebyl přijat“) lze uvést, jen když ho předsedající v přepisu
  výslovně oznámí; počty hlasů a čísla usnesení se neuvádějí a hlavička
  přizná, že zápis ani usnesení nejsou zveřejněny.
- Jména, čísla a citace z přepisu se přebírají jen tam, kde jsou jednoznačné
  (jména se ověří proti `lide/`); sporná místa se vynechají, ne domýšlejí.
  Citace z přepisu jen tehdy, když je znění i řečník jisté; strojový přepis
  obsahuje chyby, proto se jinak dává přednost citaci ze zápisu nebo usnesení.
- Vystoupení se popisují neutrálně (kdo co navrhl nebo namítl, jak
  odpovědělo vedení), bez hodnocení a bez spekulací o motivech.
- Soukromé a osobní věci řečníků do článku nepatří.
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
- **Soukromí:** údaje zakryté ve zdroji (`███…`, jména soukromých osob
  v nájmech) nerekonstruovat ani nehádat; psát „nájemkyně“, „nájemce“.
  Nepravomocně rozhodnuté věci konkrétních zaměstnanců a podobné citlivé
  detaily do článku nedávat (stejně jako v datech, viz README sekce
  Komise).
- **Nehodnotit.** Článek popisuje, co se projednalo a jak se
  hlasovalo, bez vlastního názoru a bez politických soudů.
- **Datum a budoucí termíny:** budoucí datum na webu má vždy chip
  s relativním údajem (`.fut-chip`), viz `CLAUDE.md`.

## 7. Kontrola před odevzdáním

- Článek má titulek (tučný první řádek) do 70 znaků, perex do 3 vět, odstavce do 3–4 vět
  a rozsah kolem 3 000 znaků včetně mezer; žádné odrážky ani hodnotící přídavná jména
  (mimo citace).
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
`jednani/shrnuti/2026-12-16-zastupitelstvo.md`.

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
> Rozpočet je schodkový (UZ-103-10/26). Pro hlasovalo 17 zastupitelů, proti byli Ondřej Schulz a Tadeáš Lebduška. Rozprava trvala 19 min 35 s.
> Schulz uvedl, že podle něj zůstane z rezerv zhruba 2 % a metodika doporučuje 10 až 15 %. Řekl: „Za mě je to špatně a já rozpočet nepodpořím.“ Zastupitel Martin Jedlička oponoval, že úvěr 100 mil. Kč se podle plánu bude čerpat až v roce 2028 a že řada projektů se rozkládá do více let.
> Střednědobý výhled rozpočtu na roky 2027–2031 zastupitelé schválili 18 hlasy, jeden se zdržel (UZ-102-10/26). Podle důvodové zprávy nahrazuje výhled z 17. 12. 2025, hlavně kvůli změně výše a termínů výdajů na dostavbu tělocvičny.
> Vyhláška o poplatku za odpad zvyšuje sazbu na 1 200 Kč za rok a posouvá splatnost z 31. 3. na 30. 4. (UZ-106-10/26; 15 pro, 2 proti, 2 se zdrželi). Důvodová zpráva uvádí růst výdajů odpadového hospodářství. Protinávrh Ivany Trčkové na 1 100 Kč neprošel (10 : 4 : 5).
> Místostarosta Zdeněk Fejfar řekl, že „ty náklady nám jdou opravdu nahoru“. Martin Jedlička navrhl vozit odpad na sídlišti jen jednou za 14 dní. Alena Švejnohová chce, aby rada zvážila pro příští vyhlášku úlevu pro rodiny s dětmi.
> Nová tabulka odměn neuvolněných zastupitelů platí od 1. 1. 2027 (UZ-104-10/26; 15 pro, 4 se zdrželi). Podle důvodové zprávy zvyšuje odměny procentuálně stejně jako u uvolněných zastupitelů, navrhuje odměnu pro zastupitele pověřeného řízením městské policie a novou odměnu neuvolněné místostarostky. Částky jsou jen v příloze bodu. Protinávrh Martina Jedličky neprošel (5 : 5 : 9).
> Dodatek č. 3 ke smlouvě o dostavbě učeben a tělocvičny posouvá dílčí termín opravy střechy nad jídelnou z 31. 12. 2026 na 15. 1. 2027, při čerpání celé rezervy 16 dní na 1. 2. 2027 (UZ-105-10/26; 19 pro). Důvodová zpráva uvádí nepředvídané zjištění po odkrytí střešního pláště a nepříznivé počasí. Cena ani termín dokončení stavby se nemění.
> Zastupitelé dále schválili čerpání Fondu obnovy vodovodů 5 666 522,19 Kč, z toho 4 462 783 Kč na řad na Bačově, a Fondu obnovy kanalizací 3 352 857,48 Kč na kalolis v čistírně (UZ-97-10/26 a UZ-98-10/26). Schválili také rozpočtové opatření č. 12/2026 s novým výdajem 819 tis. Kč na opravy vodovodního majetku (UZ-99-10/26).
> Strategický plán se prodlužuje do 31. 12. 2027 s akčním plánem na rok 2027 (UZ-100-10/26). Tajemnice městského úřadu má zajistit přípravu plánu na roky 2028–2037 a předložit ho zastupitelstvu ke schválení do 31. 12. 2027 (UZ-101-10/26).
> Starosta informoval o havarijním stavu střechy školní družiny, kam opakovaně zatékalo, o měření úniků pitné vody a o termínech zastupitelstva v roce 2027 (10. 3., 9. 6., 8. 9., 10. 11. a 15. 12.). Informaci o vodném a stočném pro rok 2027 zastupitelé vzali na vědomí; konkrétní ceny zápis neuvádí. Akční plán BESIP 2027–2028 prošel 19 hlasy (UZ-107-10/26).
> Jednání trvalo 2 h 30 min, přítomno bylo 18 z 21 zastupitelů, během jednání 19. Přijato bylo 12 usnesení, dva protinávrhy neprošly.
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
  z pozvánky). Blok *Článek* je v detailu pod tlačítkem „Článek“ (okno bez změny adresy). Data: `jednani/detail-shrnuti.json`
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
