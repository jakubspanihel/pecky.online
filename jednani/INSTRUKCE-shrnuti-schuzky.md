# Instrukce: shrnutí jednání (Nejdůležitější témata + Shrnutí)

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
**Nejdůležitější témata** a **Shrnutí**. Výstup se **vždy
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
`resolutions` prázdné), shrnout jen program a výslovně uvést, že zápis
ještě není zveřejněn.

Karty jednání rady a zastupitelstva v pásu na Domů zobrazí i jednání, které má jen Pozvánku
(budoucí jednání v pásu nejsou): rada má v den konání nad body nadpis „Bude se jednat o:“, po něm nad avatary
„Zápis zatím není k dispozici“ (generuje build podle chybějícího
`links.minutes`). Po doplnění zápisu se shrnutí **celé přepíše** podle zápisu
(stejný soubor, bez ponechání bodů z pozvánky) a karta se při dalším buildu
změní na běžnou.

**Celý blok „Shrnutí“ je veřejný**, i když se na stránkách webu nezobrazuje
(karty na Domů ukazují jen body z „Nejdůležitějších témat“): build ho předá
PečkyBotovi, který z něj odpovídá. Pravidla textu z §6 (hlavně soukromí) proto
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

## Shrnutí
Hlavička: jedna až několik vět, nejvýš 250 znaků (§5).

- **Štítek (UR-323-36/26):** text.
- **…**

*Shrnutí vychází z … ; zápis z diskuse nebyl čten.*
```

**Zvýraznění v tématech: číslo i slova, která k němu patří.**
- **Jen jedno na bod**, v titulku **nebo** v popisu. Když je důležitý
  údaj v titulku i v popisu, zvýrazní se ten úplnější.
- **Alespoň dvě zvýraznění na celé jednání** (ne na bod), každé v jiném
  bodě. Jednání s jediným bodem má jedno.
- **Částky mají přednost před textem.** Když popis důležitého bodu částku
  nemá, ale záznam ji uvádí (`resolutions[]`, blok Shrnutí), **doplní se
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
6. Napsat **Shrnutí** (§5).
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
Shrnutí (§5).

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
  stačí „část pozemku“, případně obec nebo ulice. Zůstávají v bloku Shrnutí.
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
  kolik z celku zabral (v bloku Shrnutí; do krátkého popisu stačí
  minuty);
- věci, které se promítají do jiných sekcí webu (Tělocvična, Pozemky,
  Prostory) — u nich to **vždy uvést ve výpisu běhu** (do textu bodu se
  označení „sekce …“ nepíše), viz `CLAUDE.md`
  (kapitola Konvence, „Body jednání se promítají do sekcí…“).

Bod bez usnesení může být důležitý (např. informace starosty) — pak ho
označit jako „bez usnesení“.

## 5. Výstup 2: Shrnutí

**Hlavička:** jedna až několik vět, **nejvýš 250 znaků včetně mezer**.
Uvádí typ a číslo jednání, datum, místo, délku
(u neobvykle dlouhého/krátkého jednání s porovnáním),
kolik členů bylo přítomno a kolik usnesení se přijalo (a jestli
jednomyslně). Co se do limitu nevejde, patří do odrážek.

**Bulletky:** 5 až 15 odrážek, jedna na věcný bod nebo téma.
Pořadí podle programu. Každá odrážka:

- začíná tučným štítkem tématu (např. **Logopedie (UR-323-36/26):**),
- obsahuje konkrétní údaje (částka, plocha, termín, jméno nájemce,
  výsledek hlasování), které jsou doložitelné z dat,
- u usnesení uvádí číslo (`UR-…` / `UZ-…`).

**Závěrečná poznámka** (1 věta): z čeho shrnutí vychází (program,
důvodové zprávy, usnesení, případně přepis záznamu) a že zápis z diskuse
nebyl čten, pokud tomu tak je.

**Doplnění z přepisu záznamu (zastupitelstvo).** Má-li jednání textový
přepis (`jednani/prepisy/opravene/{datum}-zastupitelstvo.txt`, viz
`README.md` → „Přepisy záznamů zastupitelstva“), lze jím shrnutí doplnit.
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
  Nic se nepřebírá doslova v uvozovkách.
- Vystoupení se popisují neutrálně (kdo co navrhl nebo namítl, jak
  odpovědělo vedení), bez hodnocení a bez spekulací o motivech.
- Soukromé a osobní věci řečníků do shrnutí nepatří.
- Poznámka na konci to uvede: „… a ze strojového přepisu záznamu, který
  obsahuje chyby; údaje z něj je třeba ověřit ve videu“.
- V „Nejdůležitějších tématech“ může být i téma bez usnesení, popisuje-li
  konkrétní zjištění nebo stav, který v přepisu jednoznačně zazněl (§4 →
  „Bez usnesení“). Nepíše se jako rozhodnutí („Schváleno…“) a nejisté
  údaje do tématu nepatří. V bloku Shrnutí je takový bod označený „bez
  usnesení, z přepisu“.
- **Soubor „k ověření“.** Údaje převzaté z přepisu, které jsou nejisté
  (čísla řečená „tuším“, nejasný řečník, částky, data), se zapíší do
  `jednani/k-overeni.md` pod nadpis jednání, který odkazuje na detail jednání
  (`/jednani/RRRR-MM-DD-<typ>/`); u každého údaje se uvede důvod, proč ho ověřit. Po každém stažení nového
  jednání se v závěru běhu do chatu vypíše odkaz na tento soubor
  ([k-overeni.md](jednani/k-overeni.md)).
- **Volby a odměny.** Kdykoli shrnutí zmiňuje volby (účast, mandáty, hlasy), údaje se ověří proti sekci Volby (`/volby/<rok>/`) nebo zdroji volby.gov.cz; výše odměn a jiné částky se ověří proti zápisu a usnesením. Rozpory se uvedou v `jednani/k-overeni.md`.
- **Promítnutí do tématických sekcí.** Při psaní shrnutí vždy hledat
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
  `/jednani/2026-10-12-rada/`, usnesení „UR-323-36/26“ → odkaz na
  jednání, na kterém bylo přijato. V chatové odpovědi stačí prostý text.
- **Soukromí:** údaje zakryté ve zdroji (`███…`, jména soukromých osob
  v nájmech) nerekonstruovat ani nehádat; psát „nájemkyně“, „nájemce“.
  Nepravomocně rozhodnuté věci konkrétních zaměstnanců a podobné citlivé
  detaily do shrnutí nedávat (stejně jako v datech, viz README sekce
  Komise).
- **Nehodnotit.** Shrnutí popisuje, co se projednalo a jak se
  hlasovalo, bez vlastního názoru a bez politických soudů.
- **Datum a budoucí termíny:** budoucí datum na webu má vždy chip
  s relativním údajem (`.fut-chip`), viz `CLAUDE.md`.

## 7. Kontrola před odevzdáním

- Hlavička má nejvýš 250 znaků, odrážek je 5 až 15.
- Témat je 5 až 6, pokud je jednání má (§4), název má nejvýš 40 znaků, popis nejvýš
  70 znaků a v tématech nejsou čísla pozemků.
- Všechny částky, plochy, data a čísla usnesení opsané ze záznamu a
  ověřené zpětným porovnáním.
- Počet usnesení a hlasování odpovídá `resolutions[]` (`pro`/`proti`/
  `zdrzel`); u rady počítat `present` v době hlasování (viz
  `attendance.changes` — odchod člena mění počet hlasů).
- Žádný bod z programu s usnesením nechybí, procedurální body nejsou
  vypisovány.
- U bodů, které patří do sekcí Tělocvična / Pozemky / Prostory, je to
  uvedeno ve výpisu běhu.
- `grep -iE "\b(máme|jsme|naše|našich|nám|nás)\b"` na výstupu nic
  nenajde (kromě citací).

## 8. Vzorový výstup

Rada města 36/2026 (12. 10. 2026) — viz záznam
`/jednani/2026-10-12-rada/`.

> **Nejdůležitější témata**
> 1. **K tělocvičně přizván znalec z ČVUT** — Proběhl i kontrolní den; bez usnesení.
> 2. **Schválen nový nájem logopedie** — 38,3 m² ve zdravotním středisku.
> 3. **Vinotéka v Domě služeb skončí s rokem** — Nájem končí dohodou.
> 4. **Schválen živý plot kolem dětského hřiště** — Zakázka do 750 000 Kč bez DPH.
> 5. **Schváleno vánoční zavření MŠ Mašinka** — Od 23. 12. 2026 do 3. 1. 2027.
>
> **Shrnutí**
> Rada se sešla 12. 10. 2026 v obřadní síni radnice, jednání trvalo
> 1 h 54 min, přítomno bylo 6 ze 7 členů. Přijala 5 usnesení,
> všechna jednomyslně.
> - **Aktuální informace starosty (bez usnesení):** výsledky voleb do
>   zastupitelstva a do třetiny Senátu, stav stavby tělocvičny,
>   dotace Středočeského kraje 150 000 Kč na dýchací přístroje pro
>   JPO II.
> - **Logopedie (UR-323-36/26):** nájem 38,3 m² ve zdravotním středisku
>   čp. 292 od 30. 10. 2026 na dobu neurčitou, 5 100 Kč měsíčně
>   (při využití 2 dny v týdnu 1 020 Kč) + 2 000 Kč zálohy na služby.
> - **Dětské hřiště (UR-324-36/26):** živý plot z tavolníků s dřevěnými
>   vrátky a tříletou péčí, realizace březen–květen 2027, přímé
>   zadání s průzkumem trhu (do 750 000 Kč bez DPH).
> - **Vinotéka, Dům služeb čp. 184 (UR-325-36/26):** nájem skončí
>   dohodou k 31. 12. 2026 (výpověď podána 2. 10. 2026).
> - **MŠ Mašinka (UR-326-36/26):** provoz přerušen od 23. 12. 2026
>   do 3. 1. 2027, úplata se nesnižuje.
>
> *Shrnutí vychází z programu, důvodových zpráv a usnesení; zápis
> z diskuse nebyl čten.*

## 9. Zobrazení na webu: banner „Z poslední Rady města“

Shrnutí se využívá takto.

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
  z pozvánky). Blok *Shrnutí* sekce Jednání nezobrazuje. Data: `jednani/detail-shrnuti.json`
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
  jednání — …“) i dokumentu jednání, který vrací nástroj `cti_dokument`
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
