# Instrukce k sekci: Usnesení (`/usneseni/`)

Referenční dokument pro práci na stránce `/usneseni/` (`content/usneseni.html`,
generuje `scripts/build.py`). Doplňuje kořenový `CLAUDE.md`.

## Účel
Seznam všech přijatých usnesení rady a zastupitelstva — na rozdíl od sekce
[Jednání](../jednani/README.md), která ukazuje jednání včetně bodů programu
bez usnesení. Každé usnesení má číslo (odkaz na detail na usneseni.cz), datum,
odkaz na jednání (`/jednani/#rada-RRRR-MM-DD`), název bodu, plný text,
štítek výsledku a hlasování. Fulltext, skrývání nedůležitých a nepřijatých, řazení od nejnovějšího.
Výpis je seskupený podle jednání: každý blok má nadpis „Rada města / Zastupitelstvo města N/RRRR“
(odkaz na jednání), nad ním řádek se stářím a datem jako obyčejný text, bez štítků (`uStariChip()`, text z `relDatum()`: dnes, včera, předevčírem, před N dny,
minulý týden, před 2 týdny, před měsícem…; za tečkou datum; stáří začíná velkým písmenem a v den konání k němu patří čas: „Dnes, 15:00“), na stejném řádku případně štítky „Ustavující zasedání“ a „Video“; vedle avatary účasti, na mobilu pod názvem (přítomní, za oddělovačem
zeslabení nepřítomní; společný kód s Jednáním `jAttendanceAvatarsHtml()` v `assets/helpers.js`, fotky
z `lide/people.json`; na mobilu se řada zalomí); uvnitř bloku jsou karty podle čísla bodu programu, bez mezinadpisu. Nedůležité a nepřijaté skrývá a zobrazuje
jen volba „Skrýt nedůležité a nepřijaté“ nahoře.
Nadpis jednání je `h2`. Nejdůležitější témata jednání se na Usnesení nevypisují (zůstávají v detailu jednání
v sekci Jednání).

Každé jednání je v barevném boxu jako řádky v Jednání (třídy `u-group--rada` bordó, `u-group--zm` cyan).
Barvy jsou stejné jako v Jednání (`--cyan`, `--burgundy`). Bílý text má na `--cyan` kontrast 3,23 : 1
(na bordó 6,0 : 1); světlejší cyan je tu záměrně kvůli shodě s Jednáním.
Nadpisy a odkazy pod kartami jsou bílé (odkazy podtržené), štítek data je bílý s barevným textem, karty zůstávají
bílé s tmavým textem. Rámeček vybrané karty je žlutý (`--yellow`), aby byl na boxu vidět.

## Stav
Stránka je od 8. 11. 2026 zveřejněná: v hlavním menu (za Jednáním, `assets/nav.html`), v sitemapě
(`MANIFEST` a `README_TO_SLUG` v `scripts/build.py`, řádek ve „Stav sekcí“ v kořenovém `README.md`).
Podstránka `/usneseni/insta.html` zůstává nástrojová (noindex, mimo sitemapu).

## Data
Žádný vlastní datový soubor. Stránka za běhu načítá `jednani/pecky-jednani.json`
(zdroj [mesto-pecky.usneseni.cz/verejne](https://mesto-pecky.usneseni.cz/verejne/),
`meetings[].resolutions`, jen Rada a Zastupitelstvo, od 12. 4. 2021). Aktualizuje
se tedy sama s kontrolou Jednání (`jednani/automation-kontrola-usneseni-cz.md`).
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
Bez postranního stromu: výpis je jeden vodorovně posuvný pruh přes celou šířku okna, od nejnovějšího (vlevo); první blok
je zarovnaný s textem stránky (`uBleed()`). Bloky jednání stojí vedle sebe,
oddělené svislou linkou, a v bloku jsou vedle sebe karty. Nadpis bloku při posouvání
drží u levého okraje, dokud blok nezmizí.
Každá karta má rovnou vypsaný celý detail usnesení (`uDetail()`): nahoře název bodu, pod ním přepínač „Celý text“ s délkou projednávání,
text usnesení, termín a hlasování. Karty se nerozbalují ani neotevírají v okně. Karta je dvakrát širší než
`--u-card-w` (512 px, na mobilu nejvýš šířka bloku), výšku má podle obsahu.

### Vybraná karta, šipky a klávesy
Právě jedna karta ve výpisu je vybraná a má žlutý rámeček 3 px (`u-card--vybrana`, `uVyber()`); ve výchozím
stavu, po novém hledání a po změně zaškrtávátka je to první karta. Nad výpisem je nadpis „Poslední usnesení“
(`.u-nadpis`; bez výsledků se skryje) a na konci jeho řádku jedna dvojice kulatých tlačítek ‹ › (`.u-sipky`),
v blocích jednání šipky nejsou. Řádek se při posunu stránky lepí pod lištu hledání a drží, dokud
pokračuje výpis (obal `.u-vypis`). Šipky posouvají výběr o jednu
kartu zpět nebo vpřed, i přes hranici jednání, a pruh k vybrané kartě tak, že její levý okraj je pod nadpisem
stránky (`uZarovnej()`; plynule, při omezení pohybu hned). Za poslední vykreslenou kartou se načtou starší
jednání. Totéž dělají klávesy ← a → (`uSipka()`). V textovém poli a se
Shift, Ctrl, Alt nebo Cmd fungují klávesy jako obvykle. Kliknutí
na šipku myší jí nepředá fokus. Klik do karty (mimo odkazy a tlačítka) ji vybere. Zmizí-li vybraná karta po ručním posunu celá ze
záběru, vybere se první karta od levého okraje. Odkaz na jednání vybere jeho první kartu.

### Odkaz na jiné usnesení
Odkaz na jiné usnesení v textu karty přejde na jeho kartu ve výpisu (`uGoto()`) a přidá krok do historie
prohlížeče; tlačítko Zpět se vrátí na původní místo (`uUlozPozici()` / `uObnovPozici()`).

Vykresluje se po dávkách 20 jednání (`U_DAVKA` v `content/usneseni.html`),
další přidává tlačítko „Zobrazit starší“ na konci pruhu (posun pruhu zůstane). Při hledání se vykreslují všechny shody; odkaz na konkrétní usnesení
(`#UR-…`, `uGoto()`) vykreslí všechna jednání, pokud cíl není ve výpisu; změna filtrů nebo hledání vrátí první dávku.

Pod kartami je v každém bloku jednání na jednom řádku (šířka karty, při posunu pruhu zůstává vidět) vlevo odkaz „Všechny body jednání“ (`/jednani/#<typ>-<datum>`) a vpravo ikona sdílení, která otevírá obrázek jednání `/jednani/insta.html#<typ>-<datum>`
(i při hledání). Před odchodem odkazem z pruhu se do historie prohlížeče uloží jeho poloha
a po návratu zpět se obnoví (`uObnovPozici()`).

## Oddělovač voleb a ustavující zasedání
Před ustavujícím zasedáním (v časovém sledu, tedy mezi ním a posledním starším jednáním; v pruhu vpravo od něj)
je svislá linka s vodorovně psaným odkazem „Nové složení rady a zastupitelstva po volbách roku RRRR“ na
`/volby/RRRR/` (`uVolby()`). Stejně je tomu v Jednání. Řídí se datem `obdobi[].date` v `jednani/volebni-obdobi.json`
(`jVolbyMezi()` v `assets/helpers.js`); dokud tam nové ustavující zasedání není, oddělovač se neukáže.

U zasedání zastupitelstva je v záhlaví štítek „Video“ s ikonou YouTube a odkazem na záznam (`uVideoChip()`:
`links.youtube`, jinak `links.livestream`; bez adresy se nezobrazí).

První jednání zastupitelstva po volbách má v záhlaví žlutý štítek „Ustavující zasedání“ (v Jednání také) s ikonkou
(?) a nápovědou: co ustavující zasedání je, po kterých volbách se konalo a odkaz na `/volby/RRRR/`
(`jUstavujiciHtml()` v `assets/helpers.js`; myší po najetí, jinak kliknutím nebo klávesou Enter; klik na štítek
v Jednání nerozbalí řádek). Určuje ho
datum `obdobi[].date` v témže souboru (`jJeUstavujici()`).

## Filtr a hash
Za zaškrtávátkem je ikonka (?) s vysvětlením, co filtr skrývá a proč (`#usneseni-help`): na počítači po najetí
myší nebo zaostření z klávesnice, všude i klepnutím; klik jinam a Escape ho zavřou. Při změně `U_NEDULEZITA_RE`
upravit i tento text.
Filtr orgánu (Vše / Rada / Zastupitelstvo) není. Jedno zaškrtávátko „Skrýt nedůležité a nepřijaté“ (za vyhledávacím polem na stejném řádku, na telefonu pod ním), ve výchozím
stavu zapnuté. Skrývá:
- body „Schválení programu jednání“, „Schválení ověřovatelů zápisu“ a „Volba volební komise, způsob volby…“
  (seznam je i ve vysvětlení u ikonky (?)), regex `U_NEDULEZITA_RE` v `content/usneseni.html`; když jsou zobrazené, mají netučný
  nadpis (třída `u-card--nedul`);
- návrhy, které při hlasování neprošly (viz „Nepřijaté návrhy“).

Hash v URL drží stav výpisu, takže jde poslat odkazem (`uWriteHash()` / `uParseHash()`):
- `#dotace` — hledaný text, (mezery jako `+`, ostatní zakódované);
- `#vse` — vypnuté skrývání (starší `#nedulezite` a `#neprijata` znamenají totéž), s hledáním `#dotace&vse`;
- `#UR-…` / `#UZ-…` / `#NP-…` — aktivní (vybraná) karta. Zapíše se, jakmile ji čtenář vybere: klikem do karty,
  šipkami, přepínačem „Celý text“ nebo posunem pruhu, při kterém se výběr přesune jinam (`uAktivuj()`). Karta
  vybraná sama od sebe po načtení se nezapisuje; nové hledání a změna filtru číslo z hashe odstraní.
- `#cely-text` — aktivní karta má otevřený celý text bodu (`#UR-365-42/26&cely-text`). Platí jen pro aktivní
  kartu; otevřený text jiných karet v hashi není.

Části se spojují `&` (`#dotace&vse&UR-353-41/26&cely-text`) a odkaz obnoví vše. Samotné číslo (i s `cely-text`)
filtry podle potřeby zruší. Po otevření odkazu se výpis i stránka posunou na kartu a ta se vybere (`uGoto()`),
případně se u ní otevře text (`uRozbalZHashe()`). Číslo zapsané do hledání má v hashi lomítko jako `%2F`, čímž
se od karty liší.

Odkaz na jedno jednání `#rada-RRRR-MM-DD` / `#zastupitelstvo-RRRR-MM-DD` (používají ho karty na Domů)
posune pruh na blok toho jednání (`uUkazJednani()`); je-li celý skrytý filtrem, skrývání se vypne.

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
v `assets/styles.css` („Detail usnesení“); obě stránky se mění jen tam (pravidlo v `CLAUDE.md`). Šedý blok nemá kolem
sebe okraje: u karty doléhá na její boky a spodek. Blok „Zdroje dat“ pod výpisem je vždy rozbalený a má nadpis uvnitř.

## Jmenovité hlasování (zastupitelstvo)
Text usnesení je jeden odstavec (`jResOdstavecHtml()`, tady přes `uOdstavec()` s odkazy a zvýrazněním): úvod věty („Rada města schvaluje“, rozpoznává ho `jResSplit()` v
`assets/helpers.js`) je tučně na žlutém pozadí (`.res-uvod`) a zbytek textu navazuje na stejném řádku, se zachovanou
čárkou nebo dvojtečkou. Zalomení řádku za úvodem zůstává jen po dvojtečce a před výčtem. Hlavička nad textem
(`.res-block-head`) je jen u textu bez rozpoznaného úvodu (číslo usnesení, u nepřijatého návrhu bod programu).
Detail končí blokem hlasování (`jVotesBlockHtml()` v `assets/helpers.js`,
stejný jako v Jednání): Pro / Proti / Zdrželi se (případně Nehlasovali), pod nimi štítek výsledku
jako razítko: bílé pozadí, tučný barevný text 16 px a jeden 4px rámeček v barvě textu, větší vnitřní okraje,
náklon o 4° proti směru hodinových ručiček,
a na konci řádek „Zdroj: Usnesení 48-7/26“ (odkaz na detail na usneseni.cz s ikonou odkazu ven)
s ikonou sdílení vpravo, která otevírá `/usneseni/insta.html#<číslo usnesení>`.
Řádek „Zdroj“ na této stránce: nejdřív zápis celého jednání na usneseni.cz („Rada 42/2026“, `links.minutes`,
`uJednaniSrc()`), pak detail usnesení. Nepřijaté návrhy mají jen odkaz na zápis. Když jednání zápis nemá,
odkaz na něj chybí.

## Obrázek pro sociální sítě (`/usneseni/insta.html`)
Nástrojová stránka jako ostatní „insta“ (`content/usneseni-insta.html`, v `EXTRA_PAGES` jako `usneseni-insta`;
bez hlavičky a patičky, noindex, mimo sitemapu). Karta s jedním usnesením (rada = bordó, zastupitelstvo =
modrá): datum, nadpis = úvod věty („Rada města schvaluje“), pod ním zbytek textu, štítek výsledku s hlasy. Listování tlačítky ‹ ›
a swipem; přepínač Rada / Zastupitelstvo, velikost písma, formát 1:1 / 4:5 / 3:4, Uložit / Sdílet.
Data bere za běhu z `jednani/pecky-jednani.json`; přeskakuje „Schválení programu“ a „Schválení ověřovatelů“
(mimo odkaz přímo na ně). Text na kartě jde upravit kliknutím. Nad štítkem výsledku je řádek „Zodpovídá · Termín“ z `usneseni/terminy.json` (bez záznamu se nezobrazí). U zastupitelstva s jmény, u rady jen s počty. Data jsou v `usneseni/hlasovani.json`, generuje je
`python3 usneseni/update-hlasovani.py` z archivu `jednani/archive/` (zápisy zastupitelstva,
jména verbatim). Rada jména neuvádí, tam jsou jen počty. Jednání novější než snímek archivu (ZM 5/2026 – 7/2026, 18 usnesení) mají jména
ručně přepsaná ze zápisů na usneseni.cz v `usneseni/hlasovani-rucne.json`; generátor je
doplní, pokud je archiv nemá (archiv má přednost). Počty jmen u každého usnesení se shodují
s počty hlasů v `pecky-jednani.json`. Nové zasedání zastupitelstva: jména přibudou po novém snímku
archivu, do té doby u něj karty ukazují větu „Jména hlasujících zatím nejsou k dispozici“
(nebo jména doplnit do `hlasovani-rucne.json`).

## Zodpovídá, termín, ukončeno
Detail přijatého usnesení (rada i zastupitelstvo) má před blokem hlasování bloky „Zodpovídá“ a „Termín“
z detailu usnesení na usneseni.cz (`jTerminHtml()`, `.res-termin`): vedle sebe, každý na polovině šířky, nad nimi
i pod nimi vodorovná tečkovaná linka. „Zodpovídá:“ má stejné rozložení jako „Předkládá:“ (`jOsobaHtml()`: avatar 40 px,
bez fotky iniciály, vedle popisek a pod ním jméno). V bloku „Termín:“ je pod popiskem datum (nebo „ihned“), u
budoucího termínu s chipem, a pod datem na jednom řádku „Ukončeno: D. M. RRRR“. Jméno a datumy jsou tučně. Chybí-li
jeden z bloků, druhý stojí v levé polovině. Do šířky okna 560 px jsou mezery menší a řádek „Ukončeno“ drobnější.
Řádek „Zodpovídá · Termín“ je i na kartě v `/usneseni/insta.html` (tam beze změny).
Data jsou v `usneseni/terminy.json` (klíč = číslo usnesení; `z` zodpovídá, `t` termín ISO, `i` = 1 u termínu „IHNED“ —
zobrazí se „ihned“, `u` datum ukončení). Generuje je `usneseni/update-hlasovani.py` ze dvou zdrojů; přednost mají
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
jiná usnesení s termínem tu nejsou. Data za běhu: `jednani/pecky-jednani.json` + `usneseni/terminy.json`.
Stav: **Ukončeno** (vyplněné `u`, s datem), **Po termínu** (bez `u`, termín už uplynul; neznamená „nesplněno“, jen že zdroj
ukončení neuvádí), jinak **Otevřeno**; u budoucího termínu chip s relativním údajem. V rámci osoby jdou nahoře po termínu,
pak otevřené podle termínu, nakonec ukončené od nejnovějšího. Filtr: hledání a „Skrýt ukončené“ (ve výchozím stavu zapnuté). Číslo usnesení pod textem vede na detail na usneseni.cz (nová karta). Stav se mění s obnovou
termínů (krok 5c v `jednani/automation-kontrola-usneseni-cz.md`), build není potřeba.

## Celý text bodu jednání a délka projednávání
Řádek nad textem usnesení (`uKartaPata()`; otevřený celý text bodu stojí nad ním): vlevo přepínač „Celý text“, vpravo délka projednávání bodu („Jednalo se: 4min“,
u nejdéle projednávaného bodu jednání „Jednalo se: 🔥 34min“ jako v Jednání, `jJeNejdelsiBod()`; počítá se ze všech bodů
programu, i těch bez karty) (`agenda[].duration_seconds`; formát `jFormatItemTime()` jako v Jednání; víc usnesení
k jednomu bodu má stejnou délku bodu).
Box se rozbaluje a sbaluje plynule (`uBodAnimuj()`, 280 ms; při omezení pohybu a po načtení z adresy hned) a nemá
levý rámeček ani odsazení.
Přepínač ukáže nad sebou (`.u-bod` je mimo `.info-toggle-text`) důvodovou zprávu k bodu (`agenda[].duvodova_zprava` v
`jednani/pecky-jednani.json`).
**Předkládá:** v kartě je vždy viditelný pod nadpisem (`jOsobaHtml()` v `.u-title`): avatar 40 px z
`lide/people.json` (bez fotky iniciály, `jAvatarHtml()`), vedle něj „Předkládá:“ a na novém řádku jméno. Jméno
vybírá `uKdoPredklada()`: u nepřijatého návrhu `predkladatel` ze záznamu o něm, jinak `predkladatel` bodu programu
(`uBodProgramu()`, i bez důvodové zprávy). Karta bez dohledatelného předkladatele blok nemá. V celém textu bodu se
předkladatel neopakuje.
Přepínač je jen u karet, kde zpráva je a bod jde určit (u rozpočtových opatření podle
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
  Hlasování z jednání novějších než archiv načítá stránka z pole `rejected_vote` u bodu v `jednani/pecky-jednani.json`.
- Zdroj neuvádí znění návrhu: karta ukazuje název bodu programu, předkladatele a hlasování
  (u dvou návrhů z `rejected_vote` i text). Návrhy stažené před hlasováním v datech nejsou.
- Ve výchozím stavu jsou skryté (zaškrtávátko „Skrýt nedůležité a nepřijaté“); skupiny mluví o „rozhodnutích“.
- Číslo karty je `NP-<datum>-<RM|ZM>-<bod>-<pořadí hlasování>`; karty jsou ve výchozím stavu sbalené (datum | nadpis, „+“); chip „Nepřijato“ je vidět už v řádku sbalené karty.
