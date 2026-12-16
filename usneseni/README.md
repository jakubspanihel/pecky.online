# Instrukce k sekci: Usnesení (`/usneseni/`)

Referenční dokument pro práci na stránce `/usneseni/` (`content/usneseni.html`,
generuje `scripts/build.py`). Doplňuje kořenový `CLAUDE.md`.

## Účel
Seznam všech přijatých usnesení rady a zastupitelstva — na rozdíl od sekce
[Jednání](../jednani/README.md), která ukazuje jednání včetně bodů programu
bez usnesení. Každé usnesení má číslo (odkaz na detail na usneseni.cz), datum,
název bodu, plný text,
štítek výsledku a hlasování. Fulltext, skrývání nedůležitých a nepřijatých, řazení od nejnovějšího.
Výpis je seskupený podle jednání. Barevný blok jednání nemá záhlaví (název, datum ani štítky); jeho název a datum má
jen jako `aria-label`. Stáří a datum ukazuje nadpis nad výpisem pro vybranou kartu (`uStariChip()`, text z `relDatum()`:
dnes, včera, předevčírem, před N dny, minulý týden, před 2 týdny, před měsícem…; za tečkou datum; stáří začíná velkým
písmenem a v den konání k němu patří čas: „Dnes, 15:00“). Účast na jednání je v kartě
usnesení pod hlasováním („Účast na jednání:“, přítomní, za oddělovačem zeslabení nepřítomní; `jAttendanceAvatarsHtml()` v
`assets/helpers.js`, fotky z `lide/people.json`, řada se zalamuje). Hlasování zastupitelstva (jsou jména) jsou řádky „10 pro [avatary]“, „5 proti [avatary]“ a „5 zdrželi se / nepřítomní
[avatary]“; počet je v popisku řádku a nad výsledkem se neopakuje. Do třetího řádku patří zdrželi se, přítomní, kdo
nehlasovali, a nepřítomní na jednání (docházka; jejich avatary jsou průhledné); popisek vyjmenuje jen skupiny, které tam jsou
(`jUcastSkupiny()` v `assets/helpers.js`). Rada jména nemá: je tam jeden řádek „5 pro, 0 proti, 1 se zdržel“ (nuly se
uvádějí) a za ním avatary účasti na jednání. Neshodují-li se údaje (zastupitelstvo: počty v zápisu jinak než jména, hlasující
uvedený i mezi nepřítomnými; rada: součet hlasů jiný než počet přítomných), je pod hlasováním poznámka „Údaje se neshodují: …“
(`jHlasyPoznamka()`). Účast se bere při daném hlasování: úvodní prezence upravená o příchody a odchody z `attendance.changes`
(`jJednaniPriUsneseni()`, podle `po_usneseni`), takže pozdní příchod ani dřívější odchod hlášku nevyvolá.
uvnitř bloku jsou karty podle čísla bodu programu, bez mezinadpisu. Nedůležité a nepřijaté skrývá a zobrazuje
jen volba „Jen důležité“ nahoře.
Nejdůležitější témata jednání se na Usnesení nevypisují (zůstávají v detailu jednání
v sekci Jednání).

Bloky jednání nemají barevné pozadí. Karty jsou bílé s rámečkem 2 px v barvě orgánu: rada bordó (`--burgundy`),
zastupitelstvo cyan (`--cyan`), stejné barvy jako v Jednání (třídy `u-group--rada`, `u-group--zm`).

## Stav
Stránka je od 8. 11. 2026 zveřejněná: v hlavním menu (za Jednáním, `assets/nav.html`), v sitemapě
(`MANIFEST` a `README_TO_SLUG` v `scripts/build.py`, řádek ve „Stav sekcí“ v kořenovém `README.md`).
Podstránka `/usneseni/insta.html` zůstává nástrojová (noindex, mimo sitemapu).

## Data
Žádný vlastní zdrojový soubor. Stránka za běhu načítá roční soubory `usneseni/seznam/usneseni-RRRR.json`
(celé záznamy jednání z `jednani/pecky-jednani.json`, jen Rada a Zastupitelstvo, od 12. 4. 2021;
zdroj [mesto-pecky.usneseni.cz/verejne](https://mesto-pecky.usneseni.cz/verejne/)), které při každém buildu
vytváří `_usneseni_seznam()` v `scripts/build.py` (**needitovat**). U bodů programu je místo důvodové zprávy
jen příznak `true`; text stránka stáhne z `jednani/<RRRR-MM-DD-typ>/data.json`, až když čtenář bod rozbalí.
Aktualizuje se tedy sama s kontrolou Jednání (`jednani/automation-kontrola-usneseni-cz.md`) a následným buildem.
Stejné soubory čtou Úkoly z usnesení a obrázek usnesení (`jNactiJednaniUsneseni()` v `assets/helpers.js`).
Usnesení výborů a komisí tu nejsou (nejsou na usneseni.cz). Starší usnesení
(před 4/2021, z úřední desky a novin) jsou jen jako text dokumentů v Jednání.

## Sdílený kód
Klasifikace výsledku (`jClassifyOutcome`, `jRevokeTargets`, `jOutcomeBadgeHtml`)
je v `assets/helpers.js` a používá ji i Jednání. Odkazy „ZM 6/2026“ v textech
řeší `jLinkRefs()`.

## Odkazy v textu
- Číslo usnesení v textu jiného usnesení (revokace, změna termínu…, tvar `UR-328-37/26`
  i `…/2026`) míří na kotvu karty na této stránce (`#UR-328-37/26`); odkaz zruší filtry
  a kartu zvýrazní. Zmínky ZM/RM míří do Jednání, čísla parcel do KN (`jLinkParcely()`).

## Výpis
Výpis je svislý, od nejnovějšího jednání: bloky jednání pod sebou a v bloku karty usnesení pod sebou přes celou šířku
sloupce. Každý blok má nadpis se stářím slovy a datem („Minulý týden · pondělí, 23. listopadu“, `.u-datum`; datum skládá
`uDatumNadpis()`, letopočet je jen u jiného než letošního roku). Na konci řádku nadpisu je odkaz „Rozbalit vše“ / „Sbalit vše“ s ikonou (dvě šipky od sebe / k sobě)
(`.u-vse`) pro všechny karty jednání; drží pod lištou
hledání, dokud pokračují karty jeho jednání. Šipky, listování klávesami ani vodorovný posun na stránce nejsou.

### Seznam jednání v bočním panelu
Vlevo od výpisu je seznam jednání (`.u-strom`, `uStrom()`): po rocích (nejnovější otevřený), u každého datum, orgán
a číslo, barva proužku podle orgánu. Obsahuje všechna jednání, která projdou filtrem a hledáním, i zatím nevykreslená.
Zvýrazněné je jednání právě pod lištou hledání (`uStromAktualni()`). Klik na jednání dokreslí výpis po toto jednání,
posune na něj stránku a zapíše `#rada-…` / `#zastupitelstvo-…` do adresy (spolu s hledaným textem). Od šířky 900 px
panel drží pod lištou a posouvá se sám; na užším okně ho z přilepené lišty otvírá tlačítko „Seznam jednání“ na řádku s filtrem (na telefonu pod polem hledání,
zarovnané vpravo); otevře se jako vrstva pod lištou, zavře ho výběr jednání, klik jinam, Escape nebo znovu tlačítko.
Karta je ve výchozím stavu sbalená: nahoře krátký název jednání („Rada 42“, `uNazevJednani()`), číslo usnesení (`#UR-365-42/26`) pod nimi text
usnesení na šedém pozadí. Detaily přepíná i klik kamkoli do karty (mimo odkazy, jiná tlačítka a označování textu). Přepínač ukáže i skryje najednou
předkladatele a pod ním název bodu (stejné písmo jako název rozbaleného bodu
v Jednání, společné pravidlo v `assets/styles.css`), celý text bodu, délku projednávání, řádek „Vyjádřili se:“ (`vyjadrili` z bodu programu, jména odkazují na Lidi; `uKartaPata()`) a pod textem
usnesení termín, hlasování a zdroj (`uDetail()`, části `.u-vic`). Karta bez textu usnesení (většina nepřijatých návrhů)
má předkladatele, název, délku i hlasování vidět vždy; přepínač má jen s celým textem bodu a skrývá jen ten. Karty se neotevírají v okně a výšku mají podle obsahu.

### Multimedia u usnesení ze zastupitelstva
V rozbalené kartě usnesení ze zastupitelstva je pod řádkem s číslem blok multimedia (`.u-mm`) jako v Jednání: Video od začátku
bodu, Audio (mini přehrávač) a Text (přepis bodu, který se rozbalí jako černý pás přes celou šířku karty s lištou tlačítek přilepenou
nahoře). Bod programu bere karta z `uBodProgramu()`; kód bloku (`jMultimediaHtml()`, `jPrepniPrepis()`, `jAudioOtevri()`,
`jAudioKlik()`) je sdílený v `assets/helpers.js` a stránky mu jen dodají `jMmKontext()` (jednání + bod). Usnesení rady blok nemá;
bez záznamu zůstává u předkladatele jen chip s videem. Sbalení karty zavře přepis i přehrávač.

### Aktivní karta
Karta, na kterou čtenář klikl nebo na kterou vede odkaz, je aktivní (`u-card--vybrana`, `uVyber()`; vzhledem se
neliší) a zapisuje se do adresy.

### Odkaz na jiné usnesení
Odkaz na jiné usnesení v textu karty přejde na jeho kartu ve výpisu (`uGoto()`) a přidá krok do historie
prohlížeče; tlačítko Zpět se vrátí na původní místo (`uUlozPozici()` / `uObnovPozici()`).

Vykresluje se po dávkách 20 jednání (`U_DAVKA` v `content/usneseni.html`),
další přidává tlačítko „Zobrazit starší“ na konci výpisu. Při hledání se vykreslují všechny shody; odkaz na konkrétní usnesení
(`#UR-…`, `uGoto()`) vykreslí všechna jednání, pokud cíl není ve výpisu; změna filtrů nebo hledání vrátí první dávku.

Pod kartami v bloku jednání nic není: odkaz na program jednání ani sdílení jednání blok nemá.
Před odchodem odkazem z výpisu se do historie prohlížeče uloží poloha stránky
a po návratu zpět se obnoví (`uObnovPozici()`).

## Oddělovač voleb a ustavující zasedání
Před ustavujícím zasedáním (v časovém sledu, tedy mezi ním a posledním starším jednáním; ve výpisu pod ním)
je vodorovná linka s odkazem „Nové složení rady a zastupitelstva po volbách roku RRRR“ na
`/volby/RRRR/` (`uVolby()`). Stejně je tomu v Jednání. Řídí se datem `obdobi[].date` v `jednani/volebni-obdobi.json`
(`jVolbyMezi()` v `assets/helpers.js`); dokud tam nové ustavující zasedání není, oddělovač se neukáže.

Štítky „Video“ a „Ustavující zasedání“ blok jednání nemá. Video je u jednotlivých bodů: v rozbalené kartě vpravo na
řádku s předkladatelem chip „Video“, který vede na YouTube na začátek bodu (`agenda[].video_url`, `jBodVideoHtml()`
v `assets/helpers.js`, stejný chip jako v Jednání). Bez `video_url` chip není.

## Filtr a hash
Za zaškrtávátkem je ikonka (?) s vysvětlením, co filtr skrývá a proč (`#usneseni-help`): na počítači po najetí
myší nebo zaostření z klávesnice, všude i klepnutím; klik jinam a Escape ho zavřou. Při změně `U_NEDULEZITA_RE`
upravit i tento text.
Filtr orgánu (Vše / Rada / Zastupitelstvo) není. Jedno zaškrtávátko „Jen důležité“ (za vyhledávacím polem na stejném řádku, na telefonu pod ním), ve výchozím
stavu zapnuté. Skrývá:
- body „Schválení programu jednání“, „Schválení ověřovatelů zápisu“ a „Volba volební komise, způsob volby…“
  (seznam je i ve vysvětlení u ikonky (?)), regex `U_NEDULEZITA_RE` v `content/usneseni.html`;
- návrhy, které při hlasování neprošly (viz „Nepřijaté návrhy“).

Hash v URL drží stav výpisu, takže jde poslat odkazem (`uWriteHash()` / `uParseHash()`):
- `#dotace` — hledaný text, (mezery jako `+`, ostatní zakódované);
- `#vse` — vypnuté skrývání (starší `#nedulezite` a `#neprijata` znamenají totéž), s hledáním `#dotace&vse`;
- `#UR-…` / `#UZ-…` / `#NP-…` — aktivní (vybraná) karta. Zapíše se, jakmile ji čtenář vybere: klikem do karty nebo
  přepínačem detailů (`uAktivuj()`); nové hledání a změna filtru číslo z hashe odstraní.
- `#cely-text` — aktivní karta je rozbalená (`#UR-365-42/26&cely-text`). Platí jen pro aktivní
  kartu; otevřený text jiných karet v hashi není.

**Klávesnice:** ↓ / ↑ vybere další / předchozí kartu (i v dalším jednání) a posune na ni stránku, → rozbalí celý
text vybrané karty a ← ho sbalí. Vybraná karta se zapisuje do adresy stejně jako po kliknutí. Není-li vybraná karta
vidět, klávesy začnou první kartou na obrazovce. Mimo pole formulářů a se stisknutým modifikátorem se klávesy chovají
jako obvykle (`keydown` u „Klávesnice“ v `content/usneseni.html`).

Části se spojují `&` (`#dotace&vse&UR-353-41/26&cely-text`) a odkaz obnoví vše. Samotné číslo (i s `cely-text`)
filtry podle potřeby zruší. Po otevření odkazu se výpis i stránka posunou na kartu a ta se vybere (`uGoto()`),
případně se u ní otevře text (`uRozbalZHashe()`). Číslo zapsané do hledání má v hashi lomítko jako `%2F`, čímž
se od karty liší.

Odkaz na jedno jednání `#rada-RRRR-MM-DD` / `#zastupitelstvo-RRRR-MM-DD` (používají ho karty na Domů)
posune stránku na blok toho jednání (`uUkazJednani()`); je-li celý skrytý filtrem, skrývání se vypne.

Hash se přepisuje bez nového záznamu v historii prohlížeče (výjimkou je klik na odkaz na jiné usnesení); prázdné pole a zapnuté skrývání hash odstraní.
Starší parametr `?q=` se dál načte a při první změně ho nahradí hash. Starý tvar `#RRRR-MM` se ignoruje.

Čipy pro rychlé hledání nejsou. Pole má stálý popisek s příklady `např. "odměny", "obchvat", "tělocvična",
"dotace"`. Hledají se všechna slova bez ohledu na diakritiku, i ve skloňovaných tvarech; shody se zvýrazní
a vykreslí se všechny.

**Skloňované tvary** (sdílené všemi vyhledávacími poli webu, `assets/hledani.js`): z hledaného slova se odtrhne jedna běžná koncovka, zbýt musí
aspoň 4 znaky („dotace“ → „dotac“ najde „dotaci“, „dotacím“), řeší se pohyblivé e („pozemek“ / „pozemku“)
a „smlouva“ / „smluv“. Slova s číslicemi a kratší slova se hledají jako přesná část textu. Nejde o plnou českou
gramatiku: kratší kmen může najít i příbuzná slova („město“ → „městský“) a některé tvary chybí („dům“ / „domu“).
Zvýrazní se celé nalezené slovo.
Detail usnesení v kartě má stejný vzhled jako text usnesení v Jednání (`.agenda-res > .info-toggle-text`). Odstavec,
předkládající, bloky Zodpovídá a Termín i hlasování skládají funkce v `assets/helpers.js` a styly jsou
v `assets/styles.css` („Detail usnesení“); obě stránky se mění jen tam (pravidlo v `CLAUDE.md`). Šedé pozadí má jen text
usnesení (`.res-telo`) a doléhá na boky karty; termín, hlasování a zdroj jsou na bílém a od textu je nedělí čára. Blok „Zdroje dat“ pod výpisem je vždy rozbalený a má nadpis uvnitř.

## Jmenovité hlasování (zastupitelstvo)
Text usnesení je jeden odstavec (`jResOdstavecHtml()`, tady přes `uOdstavec()` s odkazy a zvýrazněním): úvod věty („Rada města schvaluje“, rozpoznává ho `jResSplit()` v
`assets/helpers.js`) je tučně, bez podbarvení (`.res-uvod`), a zbytek textu navazuje na stejném řádku, se zachovanou
čárkou nebo dvojtečkou. Zalomení řádku za úvodem zůstává jen po dvojtečce a před výčtem. Hlavička nad textem
(`.res-block-head`) je jen u textu bez rozpoznaného úvodu (číslo usnesení, u nepřijatého návrhu bod programu).
Detail končí blokem hlasování (`jVotesBlockHtml()` v `assets/helpers.js`,
stejný jako v Jednání), shora: šedý blok s textem, malý štítek výsledku (chip), Pro / Proti / Zdrželi se
(případně Nehlasovali; se jmény každé na svém řádku, bez jmen jen počty na jednom řádku),
„Zodpovídá | Termín“ a na konci řádek „Zdroj: Usnesení 48-7/26“ (odkaz na detail na usneseni.cz s ikonou odkazu ven)
s ikonou sdílení vpravo, která otevírá `/usneseni/insta.html#<číslo usnesení>`.
Řádek „Zdroj“ na této stránce: nejdřív zápis celého jednání na usneseni.cz („Rada 42/2026“, `links.minutes`,
`uJednaniSrc()`), pak detail usnesení. Nepřijaté návrhy mají jen odkaz na zápis. Když jednání zápis nemá,
odkaz na něj chybí.

Štítek výsledku je pod šedým blokem vidět i na sbalené kartě; sbalená karta skrývá jen hlasy, termín a zdroj
(`.res-detail`). V hlavičce karty štítek není. Revokované usnesení má vedle něj štítek
**„Revokováno“** (po najetí myší číslo revokujícího usnesení).

## Obrázek pro sociální sítě (`/usneseni/insta.html`)
Nástrojová stránka jako ostatní „insta“ (`content/usneseni-insta.html`, v `EXTRA_PAGES` jako `usneseni-insta`;
bez hlavičky a patičky, noindex, mimo sitemapu). Karta s jedním usnesením (rada = bordó, zastupitelstvo =
modrá): datum, nadpis = úvod věty („Rada města schvaluje“), pod ním zbytek textu, štítek výsledku s hlasy. Listování tlačítky ‹ ›
a swipem; přepínač Rada / Zastupitelstvo, velikost písma, formát 3:4 / 9:16 (výchozí 3:4), Uložit / Sdílet.
Data bere za běhu z `usneseni/seznam/usneseni-RRRR.json`; přeskakuje „Schválení programu“ a „Schválení ověřovatelů“
(mimo odkaz přímo na ně). Text na kartě jde upravit kliknutím. Nad štítkem výsledku je řádek „Zodpovídá · Termín“ z `usneseni/terminy.json` (bez záznamu se nezobrazí). U zastupitelstva s jmény, u rady jen s počty. Data jsou v `usneseni/hlasovani.json`, generuje je
`python3 usneseni/update-hlasovani.py` z archivu `jednani/archive/` (zápisy zastupitelstva,
jména verbatim). Rada jména neuvádí, tam jsou jen počty. Jednání novější než snímek archivu (ZM 5/2026 – 7/2026, 18 usnesení) mají jména
ručně přepsaná ze zápisů na usneseni.cz v `usneseni/hlasovani-rucne.json`; generátor je
doplní, pokud je archiv nemá (archiv má přednost). Počty jmen u každého usnesení se shodují
s počty hlasů v `pecky-jednani.json`. Nové zasedání zastupitelstva: jména přibudou po novém snímku
archivu, do té doby u něj karty ukazují větu „Jména hlasujících zatím nejsou k dispozici“
(nebo jména doplnit do `hlasovani-rucne.json`).

## Zodpovídá, termín, ukončeno
Detail přijatého usnesení (rada i zastupitelstvo) má pod blokem hlasování bloky „Zodpovídá“ a „Termín“
z detailu usnesení na usneseni.cz (`jTerminHtml()`, `.res-termin`): vedle sebe, každý na polovině šířky, nad nimi
je vodorovná tečkovaná linka (pod hlasováním). „Zodpovídá:“ má stejné rozložení jako „Předkládá:“ (`jOsobaHtml()`: avatar 40 px,
bez fotky iniciály, vedle popisek a pod ním jméno). U termínu „ihned“ se blok
„Termín“ nezobrazuje vůbec, ani s datem ukončení. V bloku „Termín:“ je pod popiskem datum, u
budoucího termínu s chipem, a pod datem na jednom řádku „Ukončeno: D. M. RRRR“. Jméno a datumy jsou tučně. Chybí-li
jeden z bloků, druhý stojí v levé polovině. Do šířky okna 560 px jsou mezery menší a řádek „Ukončeno“ drobnější.
Řádek „Zodpovídá · Termín“ je i na kartě v `/usneseni/insta.html` (tam beze změny).
Data jsou v `usneseni/terminy.json` (klíč = číslo usnesení; `z` zodpovídá, `t` termín ISO, `i` = 1 u termínu „IHNED“ —
v detailu se pak blok „Termín“ nezobrazí; `u` datum ukončení). Generuje je `usneseni/update-hlasovani.py` ze dvou zdrojů; přednost mají
údaje stažené z usneseni.cz v `usneseni/terminy-stazene.json` (`s` = datum stažení), pak archiv `jednani/archive/`
(pole `zodpovida_raw`, `termin_raw`, `ukonceno_*`). Budoucí termín má vedle data chip s relativním údajem
(`relBudouci()`). Termín není ve vyhledávání. Nepřijaté návrhy řádek nemají; usnesení bez záznamu také ne.

**Průběžná obnova:** „Ukončeno“ přibývá zpětně, proto se při každé kontrole Jednání znovu stahují jen *otevřená*
usnesení (termín jiný než „IHNED“, bez data ukončení), viz `jednani/automation-kontrola-usneseni-cz.md` → krok 5c.
Pomůcky: `usneseni/obnovit-terminy.py` (`seznam` otevřených pro Chrome; `import` zpracuje stažené soubory a vypíše změny
termínu, osoby a ukončení) a `usneseni/terminy-capture.js` (stahování v Chrome na usneseni.cz, pauza 3 s mezi stránkami,
při ověření Cloudflare se zastaví a neobchází).

## Úkoly z usnesení (`/usneseni/ukoly.html`)
Podstránka (`content/usneseni-ukoly.html`, v `EXTRA_PAGES` jako `usneseni-ukoly`; odkaz v řádku „Související“ na `/usneseni/`,
v sitemapě, bez položky v menu). Tabulka Úkol · Termín · Stav, seskupená podle odpovědné osoby (skupiny od největší,
„Bez určené osoby“ na konci). Úkol = usnesení rady nebo zastupitelstva, v jehož textu je „ukládá“ nebo „pověřuje“ (regex `UKOL_RE` v `content/usneseni-ukoly.html`);
jiná usnesení s termínem tu nejsou. Data za běhu: `usneseni/seznam/usneseni-RRRR.json` + `usneseni/terminy.json`.
Stav: **Ukončeno** (vyplněné `u`, s datem), **Po termínu** (bez `u`, termín už uplynul; neznamená „nesplněno“, jen že zdroj
ukončení neuvádí), jinak **Otevřeno**; u budoucího termínu chip s relativním údajem. V rámci osoby jdou nahoře po termínu,
pak otevřené podle termínu, nakonec ukončené od nejnovějšího. Hledání a pod ním dvě sticky záložky: **TODO** (neukončené, seskupené podle osoby) a **Naposledy ukončené** (jeden seznam od nejnovějšího data ukončení, s řádkem „Zodpovídá“); počty v záložkách respektují hledání. Číslo usnesení pod textem vede na detail na usneseni.cz (nová karta). Stav se mění s obnovou
termínů (krok 5c v `jednani/automation-kontrola-usneseni-cz.md`), build není potřeba.

## Celý text bodu jednání a délka projednávání
Odkaz „Rozbalit“ / „Sbalit“ v kartě už není vidět (tlačítko `uBodTlacitko()` zůstává skryté jako nositel stavu, přepíná klik do karty); u karty s textem usnesení je vždy,
i bez důvodové zprávy. Co skrývá, popisuje „Výpis“. Pod celým textem je řádek (`uKartaPata()`) s délkou projednávání
bodu zarovnanou vlevo („Jednalo se 4 min“,
u nejdéle projednávaného bodu jednání „Jednalo se 🔥 34 min“ jako v Jednání, `jJeNejdelsiBod()`; počítá se ze všech bodů
programu, i těch bez karty) (`agenda[].duration_seconds`; formát `jJednaloSeText()` jako v Jednání; víc usnesení
k jednomu bodu má stejnou délku bodu).
Box se rozbaluje a sbaluje plynule (`uBodAnimuj()`, 280 ms; při omezení pohybu a po načtení z adresy hned) a nemá
levý rámeček ani odsazení.
Přepínač ukáže (`.u-bod` je mimo `.info-toggle-text`) důvodovou zprávu k bodu (`agenda[].duvodova_zprava` v
`jednani/<RRRR-MM-DD-typ>/data.json`, stahuje se při rozbalení, `uBodObsah()`).
**Předkládá:** v kartě stojí nad nadpisem (`jOsobaHtml()` v `.u-title`): avatar 40 px z
`lide/people.json` (bez fotky iniciály, `jAvatarHtml()`), vedle něj „Předkládá:“ a na novém řádku jméno. Jméno
vybírá `uKdoPredklada()`: u nepřijatého návrhu `predkladatel` ze záznamu o něm, jinak `predkladatel` bodu programu
(`uBodProgramu()`, i bez důvodové zprávy). Karta bez dohledatelného předkladatele blok nemá. V celém textu bodu se
předkladatel neopakuje.
Celý text bodu se ukáže jen u karet, kde zpráva je a bod jde určit (u rozpočtových opatření podle
přesného názvu, jinak podle čísla bodu z `uOdkazBod()`: spárování podle názvu, při více stejně dobrých bodech
se neurčí). Text se vykreslí až při otevření přepínače a hledání ho neprohledává.

U rozpočtových opatření je pod textem usnesení řádek „Celkem: zvýšení výdajů o 380 000 Kč…“ ze souboru
`usneseni/rozpocet-shrnuti.json` (klíč = číslo usnesení). Shrnutí je sestavené ručně z důvodové zprávy a jen
tam, kde text uvádí úplné částky (součty položek se počítají; přesuny mezi výdaji se uvádějí jako přesun).
Při přidání nového rozpočtového opatření doplnit shrnutí do JSON, pokud zpráva částky uvádí.

## Nepřijaté návrhy

Vedle přijatých usnesení výpis ukazuje i návrhy, které při hlasování neprošly (štítek „Nepřijato“).
- Zdroj: archiv usneseni.cz, hlasování s výsledkem „Návrh nebyl přijat“ a bez čísla usnesení.
  `update-hlasovani.py` je ukládá do `neprijata.json` (rada i zastupitelstvo, u většiny se jmény).
  Hlasování z jednání novějších než archiv načítá stránka z pole `rejected_vote` u bodu v `usneseni/seznam/usneseni-RRRR.json`.
  Je-li totéž hlasování v obou zdrojích (stejné jednání, bod i počty hlasů), vznikne jedna karta: z archivu, s textem
  z `rejected_vote`.
- Zdroj neuvádí znění návrhu: karta ukazuje název bodu programu, předkladatele a hlasování
  (u návrhů s textem v `rejected_vote` i ten). Návrhy stažené před hlasováním v datech nejsou.
- Ve výchozím stavu jsou skryté (zaškrtávátko „Jen důležité“); skupiny mluví o „rozhodnutích“.
- Číslo karty je `NP-<datum>-<RM|ZM>-<bod>-<pořadí hlasování>`; karty jsou ve výchozím stavu sbalené (datum | nadpis, „+“); štítek „Nepřijato“ je vidět i na sbalené kartě.
