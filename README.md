# DoPeček.cz

Neoficiální, nezávislý občanský projekt zpřehledňující veřejně dostupné informace
o samosprávě města Pečky (okres Kolín, Středočeský kraj).

## Technické řešení
Vícestránkový statický web — žádný
runtime framework, žádné externí závislosti (ani webová písma — jen systémová,
viz proměnné `--font-*` v `assets/styles.css`). Jediný
"build krok" je lokální generovací skript `scripts/build.py`, jeho
výstup jsou čisté statické soubory pro GitHub Pages.

## Metodika ověřování (POVINNÉ)

Než o čemkoli prohlásíš, že to „v datech není“ nebo že se to „nestalo“, prověř to
**vždy ve všech zdrojích a v jejich plné podobě**. Zkratky vedly už k prokazatelně
chybným závěrům.

1. **Vždy `jednani/archive/`, ne `jednani/pecky-jednani.json`.**
   Druhý jmenovaný je odlehčený index (jen názvy a texty usnesení). Plný archiv
   obsahuje kompletní zápisy včetně diskuzí, důvodových zpráv a bodů programu —
   řádově víc textu. Plný archiv čti nástroji Grep/Read, ne shellem
   (viz `TROUBLESHOOTING.md`).
2. **U dotací a smluv nikdy nespoléhej na prvních N záznamů.** Hlídač státu
   defaultně vrací malý vzorek; při řazení `DateAddedDesc` vypadnou starší roky.
   Projdi všechny stránky, nebo cíleně hledej klíčovým slovem k danému projektu.
3. **Zkoušej víc názvových variant.** Projekty se v dokumentech jmenují jinak než
   v plánu („kabiny AFK“ vs. „fotbalové kabiny“, „revitalizace rybníka“ vs.
   „odbahnění“). Jeden neúspěšný dotaz neznamená, že věc neexistuje.
4. **Kontroluj časový rozsah zdroje.** Archiv usnesení začíná až 04/2021 — cokoli
   staršího v něm být nemůže. Dotace a Registr smluv sahají hlouběji, Pečecké
   noviny až do 2020.
5. **Křížově ověřuj mezi zdroji** (usnesení × dotace × smlouvy × zakázky ×
   noviny). Teprve shoda dvou nezávislých zdrojů je doklad.
6. **Aktuální obsah oficiálního webu města čti z `pecky.cz`** (přes
   claude-in-chrome; `web_fetch` kvůli bot-ochraně a JS často vrací prázdno).
   Starý web `pecky.as4u.cz` je od cca 3/2026 zamrzlý — hodí se jen pro
   starší a archivní obsah (úřední deska tam končí únorem/březnem 2026).
   Dlouhé stránky ulož a prohledávej Grepem, ne čtením celého výstupu.

Konkrétní případ, kvůli kterému toto pravidlo vzniklo: rekonstrukce kabin AFK
(dotace NSA 4 753 860 Kč, 2023) a revitalizace rybníka Benešák (OPŽP 3 146 174 Kč,
2019) byly nejprve chybně označeny za nerealizované — kvůli hledání v odlehčeném
indexu, špatnému názvu projektu a vzorku pouhých 20 nejnovějších dotací.

## Stav sekcí

Rozcestník: kdy se u které sekce naposledy kontroloval zdroj a kdy se
naposledy změnil obsah. Řazeno od nejnověji změněné. Data jsou absolutní
datumy — stáří („před 6 dny") se dopočítává až při čtení, aby tabulka
nezastarala bez týdenního běhu. Restrukturalizace a refactory se sem
nezapisují, jen změny obsahu.

Tabulku build od 3. 10. 2026 vykresluje i na samostatné stránce
[Historie změn na webu](o-webu/changelog.html) (`/o-webu/changelog.html`,
zdroj `content/changelog.html`, odkaz na konci stránky O webu) — zapisuje
se sem, na stránku samotnou se nic ručně nepíše.

| Sekce | Režim | Kontrola | Změna | Co naposledy |
|---|---|---|---|---|
| [Okolo Peček](okolo/README.md) | na vyžádání | 23. 12. 2026 | 23. 12. 2026 | sekce přejmenována z „Pro přespolní“; na mapě je nově 15 sousedních obcí (světlejší, bez znaku) kolem devíti obcí správního obvodu |
| [Na oběd](naobed/README.md) | denně | 23. 12. 2026 | 23. 12. 2026 | Nové menu U Marka na 23. 12.; Siňorita a U Stříkačky zatím bez dnešního menu i oznámení (nejnovější lístky z 22. 12. a 24. 11.); školní jídelna bez jídelníčku na 23. 12. (další den 4. 1. 2027) |
| [O webu](o-webu/README.md) | týdně | 23. 12. 2026 | 23. 12. 2026 | Sociální sítě: kontrola všech 53 účtů, nové počty u 6 a nová aktivita u 11; prosincové počty reakcí v Monitoringu Facebooku města k 23. 12. |
| [Kalendář](kalendar/README.md) | týdně | 23. 12. 2026 | 23. 12. 2026 | Kontrola příspěvků 14 účtů a Aktualit města bez nové akce; k Silvestru v hospůdce 31. 12. doplněn doklad z plakátu 19. 12. |
| [Jednání](jednani/README.md) | týdně | 21. 12. 2026 | 22. 12. 2026 | Detail jednání: články PečkyBota u 305 Rad a zastupitelstev od 12. 4. 2021 do 30. 11. 2026, přehrávač záznamu, záhlaví webu a odkazy na předchozí a další jednání |
| [Domů](domu/README.md) | odvozená | — | 20. 12. 2026 | karty jednání mají tlačítko „Článek“; detail jednání ukazuje článek vedle „Stručně“ |
| [Tělocvična](telocvicna/README.md) | týdně | 19. 12. 2026 | 19. 12. 2026 | Dodatek č. 3 schválen podle zápisu ZM 10/2026; Pečecké noviny 12/2026: práce na hlavní části město předpokládá obnovit v květnu 2027 |
| [Usnesení](usneseni/README.md) | odvozená | 19. 12. 2026 | 19. 12. 2026 | 12 nových usnesení ZM 10/2026 s termíny a odpovědnými osobami; doplněna data ukončení |
| [Pečecké noviny](noviny/README.md) | týdně | 19. 12. 2026 | 19. 12. 2026 | číslo 12/2026 v archivu a článek o 9. zasedání zastupitelstva v přehledu Pečecké noviny vs. DoPeček.cz |
| [Voda](voda/README.md) | na vyžádání | 16. 12. 2026 | 16. 12. 2026 | Havárie a odstávky: přibyla výzva kvůli úniku vody (16. 12.) a odstávka v části Peček – sever (17. 12. 8:00–12:00) |
| [Prostory](prostory/README.md) | odvozená | 17. 12. 2026 | 14. 12. 2026 | Dům služeb čp. 184: k záměru pronájmu po vinotéce doplněno usnesení UR-384-44/26 a začátek smlouvy od 5. 1. 2027 |
| [Zakázky](zakazky/README.md) | týdně | 19. 12. 2026 | 14. 12. 2026 | nová zakázka: oprava místní komunikace Přátelství, 1 499 807 Kč; Hlídač uvádí 195 výsledků |
| [Obchvat](obchvat/README.md) | na vyžádání | 3. 12. 2026 | 3. 12. 2026 | do časové osy přibyl řádek ze zastupitelstva 25. 11. 2026 (projekce se posouvá k žádosti o stavební povolení, pracovní výbor s krajem; podle strojového přepisu) |
| [Volby 2026](volby/2026/README.md) | na vyžádání | 3. 12. 2026 | 3. 12. 2026 | banner nad záložkami přepsán po ustavujícím zasedání (ZM 8/2026, 4. 11. 2026): starosta Paluska, místostarostové Fejfar a Trčková |
| [Lidé](lide/README.md) | na vyžádání | 30. 11. 2026 | 30. 11. 2026 | nový profil Niny Vlčkové (referentka odboru investic a rozvoje) s poznámkou, že možná jde o Ninu Husovou, což není ověřené |
| [Volby 2018](volby/2018/README.md) | uzavřené | — | 30. 11. 2026 | karta kandidátky Ivety Minaříkové (dnes Dvořáková) má fotku a odkaz na profil |
| [Smlouvy](smlouvy/README.md) | týdně | 28. 11. 2026 | 24. 11. 2026 | souhrn skupiny přepsán na 189 smluv / 105,7 mil. Kč (Hlídač státu už počítá smlouvu z 12. 11. 2026 — dotace Středočeského kraje na bezplatné stravování, MŠ Mašinka, 72 420 Kč); úřad beze změny (51 smluv / 34,8 mil. Kč) |
| [Dotace od města](dotace/README.md) | na vyžádání | 25. 10. 2026 | 20. 11. 2026 | nová stránka `/dotace/`: sloupcový graf dotací po letech 2016–2026 a příjemcích (77 smluv, 17,94 mil. Kč), investiční akce Sokola 2019 a tabulka dodatků ke smlouvám |
| [Plán](plan/README.md) | na vyžádání | 25. 10. 2026 | 25. 10. 2026 | projity všechny dokumenty strategického plánu na pecky.cz: nový výklad plnění plánu (Excel 2020: 197 z 339 úkolů 2016–2020 splněno), čísla 697 úkolů / 558,5 mil. Kč po aktualizaci 2020, tabulka dalších položek Akčního plánu 2024–2026 a srovnání částek |
| [Pozemky](pozemky/README.md) | odvozená | 17. 12. 2026 | 18. 10. 2026 | fulltextové vyhledávání v tabulkách Nákup/Prodej (`?q=` v URL, Kopírovat odkaz); doplněno 133 bodů ze starších jednání 2013–3/2021 (nákup 95, prodej 44 unikátních obchodů) |
| [Volby](volby/README.md) | odvozená | — | 10. 10. 2026 | graf „Volební účast stoupá“ doplněn o sloupec 2026 (53,68 %, 1 964 lidí), upraven text pod grafem a zdroje |
| [Volby 2014](volby/2014/README.md) | uzavřené | — | 10. 10. 2026 | nová stránka `/volby/2014/`: výsledky pěti uskupení, tabulka 21 zvolených podle osobních hlasů s funkcemi, tlačítko ročníku v rozcestníku |
| [Volby 2022](volby/2022/README.md) | uzavřené | — | 10. 10. 2026 | nový blok „Kolik kdo dostal hlasů od voličů?“: tabulka 21 zvolených zastupitelů podle osobních hlasů s pořadím na kandidátce, funkcemi a legendou uskupení; odstraněn blok „Kdo byl zvolen“ |
| [PečkyBot](peckybot/README.md) | odvozená | 8. 10. 2026 | 8. 10. 2026 | index doplněn o 72 starších jednání z úřední desky (≈ 900 úryvků) a podstránky Noviny, Zhlédnutí, Odpracované hodiny; rejstřík 6 020 úryvků |
| [Pokladna](pokladna/README.md) | na vyžádání | 6. 8. 2026 | 6. 8. 2026 | blok Bankovní účty |

Režimy: **týdně** = má zdroj, který kontroluje týdenní rutina (neděle
večer) · **hlídat** =
čeká se na událost · **na vyžádání** = kontroluje se, jen když
o to někdo požádá · **odvozená** = nemá vlastní externí zdroj, mění se
s jinou sekcí · **uzavřené** = historický ročník, nový obsah se nečeká.
Pomlčka ve sloupci Kontrola znamená „nebylo co kontrolovat", ne opomenutí.

Tabulku aktualizuje každá instrukce, která sáhne na obsah některé sekce —
automatická týdenní rutina i ručně vyvolaná: přepíše řádek dotčené sekce
(datum kontroly, u reálné změny i datum změny a sloupec „Co naposledy")
a přesune ho na správné místo v řazení. Ostatní řádky nechá být.

`?` u data znamená nedoložený odhad — nahradit, až se zjistí přesné datum.

## Historie změn

Podrobný deník běhů a úprav (nejnovější nahoře) je v
[`HISTORIE.md`](HISTORIE.md). Do tohoto souboru se zapisuje jen aktuální
stav; datovaný zápis běhu patří do `HISTORIE.md`.

## Publikování na GitHub Pages

Web běží na **https://dopecek.cz** z GitHub Pages tohoto repa
(`jakubspanihel/pecky.online`). Nasazení je automatické, žádné vlastní
workflow v repu není (`.github/workflows/` neexistuje).

**Jak se web dostane ven:**
1. Úprava zdroje: `content/<sekce>.html`, `assets/*`, data sekce atd.
2. Lokálně `python3 scripts/build.py`. Na GitHubu build **neběží** —
   vygenerované stránky (`index.html`, `<sekce>/index.html`,
   `sitemap.xml`, `robots.txt`) se commitují hotové. Bez buildu zůstane
   na webu stará verze, i když je upravený zdroj v repu.
3. Commit a push do `main` (přímo, nebo merge PR).
4. GitHub po každém pushi do `main` sám spustí vestavěnou akci
   **„pages build and deployment"** a obsah `main` zkopíruje na web.
   Trvá to zhruba 3 minuty. Běhy a jejich výsledek jsou v záložce
   [Actions](https://github.com/jakubspanihel/pecky.online/actions).

**Nastavení, na kterém to stojí:**
- Settings → Pages → Build and deployment: *Deploy from a branch*,
  větev `main`, složka `/ (root)`.
- `CNAME` v kořeni repa (`dopecek.cz`) určuje vlastní doménu. Nemazat
  — bez něj Pages spadnou zpět na `jakubspanihel.github.io/pecky.online/`,
  kde by kořenově-absolutní odkazy (`SITE_BASE_PATH = ''` ve
  `scripts/build.py`) nefungovaly.
- `.nojekyll` v kořeni vypíná Jekyll: soubory se servírují tak, jak
  jsou, včetně složek a souborů začínajících podtržítkem.

Lokální náhled před pushem: `python3 scripts/serve.py` a
`http://localhost:8000/`. Prostý `python3 -m http.server` ani otevření
stránek ze souboru (`file://`) nestačí: odkazy jsou kořenově-absolutní
a sekce Jednání, Pečecké noviny a Lidé si data načítají přes `fetch()`.
Struktura složek a seznam sekcí jsou v `CLAUDE.md` → „Struktura“.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy PečkyBota drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-commit`

### Commit jen vlastních změn (pecky.online)

Na tomhle repu běží často víc relací najednou (naplánované kontroly,
ruční úpravy). Pracovní strom proto skoro vždy obsahuje cizí
rozpracované změny a `git add` celého souboru by je přibalilo — hlavně
u sdíleného `README.md` (tabulka „Stav sekcí"; deník běhů je v `HISTORIE.md` — také sdílený, nejnovější záznam se přidává nahoře), kde vlastní
a cizí řádky sousedí. Tenhle skill popisuje, jak commitnout jen své.

Pomocný skript: `_claude_skills/DoPecek-commit/snapshot.py`
(dál jen `snapshot.py`, spouštět z kořene repa). Soubor se snímkem
ukládej do **scratchpadu relace**, ne do repa ani do `/tmp` sdíleného
s jinými relacemi — každá relace má svůj.

#### 1. Na začátku běhu: ulož výchozí stav

Hned na začátku každé kontroly nebo úpravy webu, ještě před první
změnou souboru:

```bash
python3 _claude_skills/DoPecek-commit/snapshot.py save --file <scratchpad>/git-baseline.json
```

Zapíše HEAD a obsah všech právě rozpracovaných souborů (obsah uloží do
objektové databáze gitu, pracovní strom ani index nemění). Vypíše, co
bylo rozpracované už předem — to je **cizí** práce.

#### 2. Při commitu: zjisti, co je tvoje

1. `git status -sb` a `git log --oneline -5`. **Nejdřív ověř, jestli
   tvoje změny mezitím necommitnula jiná relace** (stalo se 28. 9. 2026)
   — `git diff HEAD -- <tvoje soubory>` prázdný = není co commitovat,
   řekni to uživateli.
2. Máš-li snímek z kroku 1: `snapshot.py report --file …`. Roztřídí
   soubory na:
   - **NOVÉ** — při save čisté, teď změněné → typicky tvoje,
   - **SMÍŠENÉ** — cizí změny už při save + od té doby další → tvoje
     změny se z nich dají vytáhnout (krok 3),
   - **CIZÍ** — rozpracované při save a od té doby beze změny →
     necommitovat,
   - **VYČIŠTĚNÉ** — mezitím commitnuté/vrácené jinou relací.
   Report hlásí i posun HEAD od save.
3. **Report nerozliší, kdo soubor po save změnil** — jiná relace mohla
   souběžně měnit tytéž nebo další soubory. Výsledek vždy porovnej se
   seznamem souborů, které tenhle běh prokazatelně upravil (tvoje
   Edit/Write a skripty, které jsi spustil). Co v tom seznamu není,
   necommituj a nahlas.
4. Bez snímku (skill se na začátku nespustil): seznam vlastních souborů
   sestav z průběhu relace a u každého si přečti `git diff -- <soubor>`,
   jestli obsahuje jen tvoje změny. Soubory s cizími změnami řeš
   „Ruční náhradou nad HEAD" (krok 3b).

#### 3. Připrav do indexu jen svoje

a) **S snímkem:**
```bash
python3 _claude_skills/DoPecek-commit/snapshot.py stage --file <scratchpad>/git-baseline.json <soubor> [<soubor> …]
```
NOVÉ soubory dá do indexu celé, u SMÍŠENÝCH udělá trojcestné sloučení
(`git merge-file`: verze z HEAD + jen změny provedené od save) a výsledek
uloží do indexu přes `update-index` — **pracovní strom nezmění**, cizí
změny v něm zůstanou. Hlásí-li `KONFLIKT`, tvoje změna přímo sousedí
s cizí (typicky sousední řádky tabulky „Stav sekcí") → 3b.

b) **Ruční náhrada nad HEAD** (konflikt, nebo běh bez snímku): pro každou
svou úpravu souboru ulož přesný původní a nový text do dvojice souborů
`01.old`/`01.new`, `02.old`/`02.new`… (obvykle přesně `old_string`/
`new_string` tvých Edit volání) a:
```bash
python3 _claude_skills/DoPecek-commit/snapshot.py replace --path README.md --pairs <scratchpad>/pairs-readme
```
Vezme verzi z HEAD, provede náhrady (každý starý text tam musí být
právě jednou, jinak skončí chybou), výsledek dá do indexu a vypíše
čísla řádků, kde se liší od HEAD — musí to být jen tvoje místa.
Selže-li kotva (0× nebo víc než 1×), zvol užší nebo jinou; nikdy
nepřepisuj soubor v pracovním stromu.

#### 4. Generované soubory

Tyhle soubory jsou výstupem skriptů nad **celým** pracovním stromem,
takže v sobě nesou i cizí rozpracované změny:

| Výstup | Generuje |
|---|---|
| `index.html`, `<sekce>/index.html`, `jednani/*.html`, `sitemap.xml`, `robots.txt`, `assets/org-colors.css` | `scripts/build.py` |
| `kalendar/udalosti.json`, `kalendar/kalendar.ics` | `kalendar/scripts/update-kalendar.py` |
| `jednani/absence.json` | `jednani/scripts/absence.py` |

- **Změnil-li vstupy generátoru jen tenhle běh**, commitni výstup
  normálně (krok 3). Pozor, build promítá `README.md` („Stav sekcí",
  datum „Aktualizováno", stránka `/o-webu/changelog.html`) a sdílenou navigaci
  a patičku (odkaz na Historii změn) do **všech** stránek — cizí
  změna v nich rozhodí všechny `index.html`.
- **Mají-li vstupy cizí rozpracované změny**, jsou dvě cesty:
  1. *Přegenerovat z čistých vstupů* (použito 24. 9. 2026 u Kalendáře):
     zálohuj cizí vstupní soubory i výstupy do scratchpadu, vrať cizí
     vstupy na verzi z HEAD (`git show HEAD:<soubor> > <soubor>`), spusť
     generátor (Kalendář **s `--no-sync`** — jinak by do veřejného Google
     Kalendáře propsal dočasný stav bez cizích změn), výstupy dej do indexu (`git hash-object -w` +
     `git update-index --cacheinfo`), pak **bajtově obnov** vstupy
     i výstupy ze zálohy a porovnej (`cmp`). Jen když jiná relace zrovna
     ty vstupy nepřepisuje (mtime, `git status` před a po) — jinak
     hrozí, že jí práci přepíšeš.
  2. *Výstup vynechat* a uživateli napsat, že se dorovná při příštím
     buildu + commitu.
- `kalendar.ics` mění při každém běhu `DTSTAMP` u všech událostí —
  diff přes celý soubor je normální, ne chyba.

##### Bezobslužný běh

Naplánovaný běh nesmí psát vlastní stagovací skripty (typu
`stage_generated.py` ve scratchpadu) ani spouštět `python3 -c` — zastaví se
na dotazu na povolení. Používá jen `snapshot.py report`, `stage` a `replace`
(soubory s dvojicemi `NN.old`/`NN.new` se zapisují nástrojem Write), každý
příkaz samostatně z kořene repa a s relativní cestou ke skriptu. Mají-li
vstupy generátoru cizí rozpracované změny, platí cesta 2 (generovaný výstup
vynechat a nahlásit); cesta 1 jen v ručním běhu. Nejde-li soubor připravit
ani přes `replace`, necommitovat ho a nahlásit.

#### 5. Kontrola před commitem

- `git diff --cached --stat` — jen očekávané soubory.
- `git diff --cached -- <soubor>` u sdílených souborů — jen tvoje místa.
- **Tajné soubory nikdy do indexu:** `.github-pat`,
  `.google-calendar-api-key.json`, `.katastr-api-key` (všechny jsou
  v `.gitignore`; objeví-li se v indexu, zastav a nahlas).
- Změněné JSON ověř (`python3 -c "import json; json.load(open(…))"`),
  po změně obsahu musí projít `python3 scripts/build.py`.

#### 6. Commit

Podle `CLAUDE.md` → „Git / GitHub": zpráva česky, popisná, přes
`-F soubor` (víceřádkové zprávy v `-m` se lámou), autor
`Jakub Španihel <jakubspanihel@gmail.com>` (`--author=…`), na konci
řádek `Co-Authored-By` podle aktuálního nastavení relace.

Pak ověř: `git show --stat HEAD` (jen tvoje soubory) a `git status`
— cizí soubory mají zůstat změněné v pracovním stromu (`MM` se po
commitu mění na ` M`).

#### 7. „Commitni všechno"

Když uživatel výslovně chce commitnout vše včetně cizích změn: vypiš
mu nejdřív, co všechno to je (soubory + od koho/jaké práce, pokud to
jde poznat z diffu), spusť `python3 scripts/build.py` jako kontrolu, že
cizí rozpracovaná práce nerozbíjí web, a teprve pak commitni. Rozbitý
build nebo nevalidní JSON → necommitovat, nahlásit.

#### 8. Push — jen na výslovnou žádost

Přes `scripts/git-sync.sh` (viz `CLAUDE.md` → „Git / GitHub"; token si
načte sám a nevypíše ho). Před pushem stáhni stav:

```bash
scripts/git-sync.sh fetch
```

Vypíše, co je na GitHubu a lokálně ne (`HEAD..origin/main`) a co se
bude pushovat (`origin/main..HEAD`).

- Nic k pushnutí (tvůj commit už je na `origin/main`, typicky ho
  pushla jiná relace) → řekni to, nic nedělej.
- GitHub má commity, které lokálně nejsou → **nepushuj s force a
  nestashuj cizí práci** (jiná relace může zrovna psát). Zastav se
  a zeptej uživatele.
- Jinak `scripts/git-sync.sh push` (sám znovu stáhne stav, při rozešlé
  historii skončí chybou a nepushuje; po pushi dorovná tracking ref).

#### 9. Shrnutí pro uživatele

Hash commitu, soubory v něm, co zůstalo necommitnuté (cizí práce,
vynechané generované výstupy) a proč, a jestli se pushovalo.

### Rutina `DoPecek-dev-server`

### Lokální dev server pecky.online

`preview_start` s `name` (dřív spouštěl server podle `.claude/launch.json`) na
tomhle stroji spolehlivě padal na `[Errno 1] Operation not permitted` při
otevírání `scripts/serve.py` — jde o macOS sandbox/TCC omezení launcher
procesu, který `preview_start` interně používá, ne o chybu v `serve.py`
nebo v repu (viz `TROUBLESHOOTING.md` v kořeni repa, odrážka
o `preview_start`). Neřešit
úpravou skriptu/configu ani opakováním `preview_start` s `name` — rovnou
použít tenhle obchvat.

#### Postup

1. **Spustit server na pozadí přes Bash** (ne přes `preview_start`):
   ```bash
   python3 scripts/serve.py > /tmp/pecky-serve.log 2>&1 &
   disown
   ```
   `serve.py` je idempotentní (od 14. 9. 2026) — je-li port 8000 už
   obsazený (typicky server z předchozí relace), jen to vypíše a skončí
   čistě (`exit 0`) místo pádu. Takže tenhle krok je vždy bezpečné
   spustit znovu bez předchozí kontroly, jestli server už neběží.

2. **Ověřit, že poslouchá** (volitelné, ale doporučené hned po startu):
   ```bash
   curl -sS -o /dev/null -w "%{http_code}\n" http://localhost:8000/
   ```
   Očekávaný výstup `200`.

3. **Napojit Browser pane na běžící server:**
   ```
   preview_start({ name: "DoPecek-main" })
   ```
   `.claude/launch.json` je od 15. 10. 2026 jen „attach“ konfigurace (`url`
   + `port`, bez spouštěcího příkazu) — jen se napojí na server z kroku 1,
   nic sám nespouští, takže už nepadá. Nefunguje-li, `preview_start({ url:
   "http://localhost:8000/" })` dělá totéž.
   Web běží na vlastní doméně dopecek.cz na kořeni (`SITE_BASE_PATH = ''`
   ve `scripts/build.py`, od 23. 9. 2026) — žádná subcesta se lokálně
   nesimuluje, kořenově-absolutní odkazy (`/assets/...`) fungují na
   `http://localhost:8000/` beze změny.

4. Server nechat běžet na pozadí po zbytek session — není potřeba ho
   po každém `preview_stop` znovu zabíjet ani spouštět; díky
   idempotenci z kroku 1 stačí při příští potřebě zopakovat krok 1+3.

### Rutina `DoPecek-update`

### Týdenní kontrola zdrojů pecky.online

Tenhle postup jen orchestruje dílčí kontroly, sám žádný dílčí postup
neobsahuje. Zdroj pravdy pro to, **které** sekce kontrolovat, je vždy
aktuální tabulka `README.md` → „Stav sekcí“, ne seznam natvrdo zapsaný
tady — kdyby si repozitář a tenhle postup odporovaly, platí repozitář
a nesoulad napiš do shrnutí.

#### Postup

##### 0. Ulož výchozí stav repa
Před první změnou jakéhokoli souboru spusť jednou za celý běh
`python3 _claude_skills/DoPecek-commit/snapshot.py save --file <scratchpad>/git-baseline.json`
(viz skill `DoPecek-commit`). Dílčí skilly spuštěné odsud ho už
nespouští znovu — přepsaly by výchozí stav uprostřed běhu.

**Průběžný záznam stavu.** Hned po dokončení (nebo přeskočení) každého
kroku v bodě 2 připiš jeden řádek do `<scratchpad>/beh-stav.md` ve
tvaru `<krok> | ok / beze změny / přeskočeno: <důvod> | <dotčené soubory>`.
Soubor založ prázdný hned po kroku 0. Při pádu nebo přerušení běhu z něj
poznáš, co už proběhlo; závěrečné shrnutí (krok 4) se skládá z tohoto
souboru, ne z paměti. Krok, který v souboru chybí, se v shrnutí nesmí
tvářit jako zkontrolovaný.

**Příkazy bez potvrzování.** Naplánovaný běh nikdo neodklikává. Nespouštěj
`python3 -c` ani heredoc; přehledy Kalendáře dává
`python3 scripts/kalendar-prehled.py` a tvar volání určuje
sekce „Detailní postup: nové akce“ v `kalendar/README.md` → „Bezobslužný běh bez potvrzování“.
Soubory čti a měň nástroji Read, Grep, Edit a Write.

##### 1. Načti pravidla
1. `CLAUDE.md` — struktura repa, konvence, poznámky k datům (mj. které
   zdroje jsou bot-chráněné/JS-vykreslované a jak se čtou);
   `TROUBLESHOOTING.md` — provozní pasti prostředí (velké soubory,
   git, dev server) a jejich obejití.
2. `README.md` → tabulka „Stav sekcí"; podrobná historie běhů je v `HISTORIE.md`.
   Tabulku build vykresluje i na stránce Historie změn na webu
   (`/o-webu/changelog.html`, odkaz v patičce) — zapisuje se jen do README. Podrobný zápis běhu patří do `HISTORIE.md`.
3. `sources.json` — poznámky u jednotlivých zdrojů z minulých běhů.

##### 2. Projdi sekce v režimu „týdně"
Vezmi **všechny** řádky tabulky „Stav sekcí" s režimem `týdně` (ne
pevný seznam — když se u sekce režim změní, tabulka je zdroj pravdy).
Pro každou takovou sekci:

- **Jednání** → skill `DoPecek-jednani-check` **a navíc**
  `DoPecek-vybory-check` (zápisy finančního a kontrolního výboru —
  jiný zdroj, pecky.cz místo usneseni.cz, běží i když je usneseni.cz
  nedostupné) **a `DoPecek-komise-check`** (zápisy komisí rady
  města a pracovní skupiny — pecky.cz, období 2022–2026). Do shrnutí vlastní
  řádky „Jednání — výbory“ a „Jednání — komise“.
- **Tělocvična** → **nespouštět zvlášť.** Pokrývá ji krok 9 kontroly
  Jednání ve stejném běhu (nad právě staženými zápisy); samostatný
  `DoPecek-telocvicna-check` by práci jen zdvojil. Do shrnutí ale
  Tělocvična vždy patří vlastním řádkem (i „zkontrolováno, beze změny").
  Výjimka: když se kontrola Jednání v tomto běhu nepovedla (zdroj
  nedostupný), Tělocvičnu nahlas jako přeskočenou, nepouštěj ji nad
  starými daty.
- **Pečecké noviny** → skill `DoPecek-noviny-check`
- **Zakázky** → skill `DoPecek-zakazky-check`
- **Smlouvy** → skill `DoPecek-smlouvy-check`
- **O webu** (sociální sítě) → **nespouštět**, rutinu vlastní PečkyBot
  (`CLAUDE.md` → „Rozdělení rutin mezi Claudem a PečkyBotem“); jen na
  výslovnou žádost uživatele skill `DoPecek-socialni-site-check`. Do
  shrnutí „přeskočeno: vlastní PečkyBot“
- **Úřední deska** (Monitoring úřední desky, podstránka O webu) → skill
  `DoPecek-uredni-deska-check`. Spouštět **před** krokem Prostory v
  kontrole Jednání, protože záměry pronájmu se berou z `<rok>.txt`. Nemá
  vlastní řádek ve „Stav sekcí“ — zapisuje se do řádku O webu. Do shrnutí
  vlastní řádek „Úřední deska“ (i „zkontrolováno, beze změny“).
- **Monitoring Facebooku** (podstránka O webu) → skill
  `DoPecek-facebook-monitoring`. Stahuje se **při každé kontrole**: chybějící
  měsíce i aktuální (rozběhnutý) měsíc, takže data sahají k dnešnímu datu
  (postup a slučování podle skillu, bod 1). Nepřibyl-li žádný příspěvek
  a počty jsou beze změny, je výsledek „zkontrolováno, beze změny“. Nemá
  vlastní řádek ve „Stav sekcí“ — zapisuje se do řádku O webu, jen když
  přibyly příspěvky nebo se změnily počty. Výchozí stav repa už uložil krok 0 (skill ho
  nespouští znovu) a commit/push dělá uživatel podle kroku 3, ne skill.
  Kandidáty pro jiné sekce jen vypsat do shrnutí. Do shrnutí vlastní řádek
  „Monitoring Facebooku“ (i „beze změny“).
- **jakákoli jiná sekce s režimem `týdně`, pro kterou dílčí skill
  zatím neexistuje** → otevři její `<sekce>/README.md` (dokumentace
  sekce je ve sloupci „Dokumentace" tabulky v `CLAUDE.md` → „Struktura")
  a řiď se postupem, který je přímo tam.

- **Aktuality města** (`https://pecky.cz/default/default/21395_aktuality`)
  → postup (stránkování, promítnutí akcí a Novin) je v sekce „Detailní postup: nové akce“ v `kalendar/README.md` →
  krok 5b, spouští ho skill `DoPecek-nove-akce-check`. Spusť ho odsud
  (výchozí stav repa už uložil krok 0) a do shrnutí vlastní řádek
  „Aktuality města“ (i „beze změny“).

- **Aktuality Pečeckých služeb** (`https://pececkesluzby.cz/default/default/20654_aktuality`,
  sekce Voda a Kalendář) — zdroj nemá vlastní
  skill, postup je tady. Čte se přes prohlížeč (JS stránka); cookie lištu
  neodsouhlasovat. Zapnout **„Zobrazit archiv"** (jinak jsou vidět jen
  neukončené položky), vybrat typ a „Vyhledat", projít **všechny strany**
  („Další »" je klik bez změny URL, pokračuj, dokud tlačítko existuje;
  hodnoty typů v rozbalovacím seznamu: Havárie `14328`, Odpady `14172`,
  Oznámení `14174`, Zapisování stavů vodoměrů `14329`). Kontrolují se
  **jen čtyři typy — Havárie, Oznámení, Odpady a Zapisování stavů
  vodoměrů**; ostatní (Voda, Nabídka práce, Ostatní) se nečtou. **Oznámení** je smíšený typ: bere se z něj jen to,
  co je odstávka/omezení vody (→ Voda) nebo změna svozu odpadu (→ Kalendář);
  výzvy, upozornění bez termínu a ostatní se nezapisují. Do shrnutí vlastní
  řádek „Aktuality Pečeckých služeb“ (i „beze změny“).
  - **Odstávky a havárie → Voda** (typy Havárie a Oznámení). Každá
    aktualita je jedna událost v `voda/havarie-odstavky-vody.json` (schéma
    v `meta.pole`; `typ` `havarie` u havárie, `planovana`/`odstavka`/`omezeni`
    podle textu; lokalitu a ulice přepsat tak, jak je v textu — nic
    nedoplňovat, co v textu není; neurčená lokalita = prázdné `lokality`).
    **Nejdřív hledat duplicitu** podle data události a lokality/ulice: tatáž
    odstávka bývá už zapsaná z Facebooku města (`zdroje[]` s odkazem na
    příspěvek) — pak jen přidat do `zdroje[]` další položku (`url` = seznam
    aktualit, `publikovano` = den vytvoření aktuality, `popis`), událost
    nezakládat znovu. Nová událost: `id` `RRRR-MM-DD-N`, zařadit
    chronologicky, `zdroje[].url` = `https://pececkesluzby.cz/default/default/20654_aktuality`
    (jednotlivé aktuality nemají vlastní adresu). Pak aktualizovat počty v
    `voda/README.md` (události/zdroje, „do“ datum), spustit
    `python3 scripts/build.py` (graf na `/voda/` se kreslí z tohoto JSON
    a štítek „do d. m.“ si bere z nejnovější události) a přepsat řádek Voda
    ve „Stav sekcí“. Zkontrolovat v prohlížeči, že graf sedí.
  - **Svoz odpadu → Kalendář** (typy Odpady a Oznámení). Typické texty:
    „Mobilní svoz odpadu ve Velkých Chvalovicích proběhne … dne 10. ledna
    2026“; „v úterý 6. 1. 2026 nebude z důvodu mrazu proveden svoz
    bioodpadu, náhradní svoz proběhne 13. 1. 2026“. Podle toho:
    1. **Zrušený nebo přesunutý svoz z harmonogramu** (datum je v
       `kalendar/svoz-odpadu.json` → `types[].dates[]`; typ podle textu:
       komunální sever/jih/sídliště, `bio`, `plast`, `papir`) → **původní
       událost zůstává**, datum se z `dates[]` neodebírá. Do téhož typu se
       přidá `zruseno` (slovník podle data):
       `"zruseno": {"2026-01-06": {"zprava": "<celý text zprávy>", "publikovano": "2026-01-05"}}`.
       Generátor (`build_svoz_events()`) pak názvu přidá předponu
       **„[zrušeno!] “** (zpráva se týká jen části lokalit svozu, např. jen
       Velkých Chvalovic u svozu „sever“ → do záznamu `"upozorneni": true`
       a předpona bude **„⚠️ “**, svoz se tedy nevydává za zrušený celý) a do poznámky události vloží text zprávy (zpráva
       doslovně, bez zkracování; úvodní oslovení a podpis lze vynechat).
       Duplicitu pozná kontrola, jestli datum už v `zruseno` je. Pak
       `python3 kalendar/scripts/update-kalendar.py` (synchronizuje i Google
       Kalendář). Tištěné harmonogramy (`generate-svoz-obrazky.py`) se
       neregenerují — dál odpovídají PDF města.
    2. **Mimořádný / náhradní / mobilní svoz, který v harmonogramu není**
       (náhradní svoz za zrušený, mobilní svoz ve Velkých Chvalovicích,
       svoz nebezpečného nebo velkoobjemového odpadu) → **nová událost** v
       `kalendar/akce.json` podle `DoPecek-kalendar-plakat` (kategorie
       `akce`, pořadatel `pececke-sluzby`, místo tak, jak je v textu;
       `evidence[0]` = odkaz na seznam aktualit; text zprávy do `note`).
       Před založením prohledat `akce.json` a `udalosti.json` na stejné
       datum a téma, ať se nezaloží duplicita. Náhradní svoz v případě 1
       patří sem, ne do `dates[]`. **Náhradní svoz za zrušený
       pravidelný svoz** dostane výchozí čas svozu (`time` 04:00, `time_end`
       06:00 jako v `svoz-odpadu.json` → `meta`) a v `description` poznámku, že
       jde o obvyklý čas; mobilní a jiné mimořádné svozy bez uvedeného času
       zůstávají celodenní.
    3. **Cokoli, co se do těchto dvou případů nevejde** (změna pravidel,
       jiný sběrný dvůr, změna doby svozu) nezapisovat — nahlásit v
       shrnutí k rozhodnutí. Čas svozu (04:00–06:00) harmonogram neuvádí,
       zadal ho uživatel; změnu času v aktualitě neodhadovat, jen nahlásit.

  - **Zapisování stavů vodoměrů → Kalendář** (typ Zapisování stavů
    vodoměrů). Aktualita oznamuje období, kdy zaměstnanci obcházejí
    odběratele. Zapsat **jednu událost s rozsahem dat** do
    `kalendar/akce.json` podle `DoPecek-kalendar-plakat`: `date` = první
    den, `date_end` = poslední den celkového období (u více lokalit s
    různými termíny se bere od nejdřívějšího začátku do nejpozdějšího
    konce; dílčí termíny lokalit zůstanou jen v textu poznámky), `category`
    `akce`, pořadatel `pececke-sluzby`, název „Zapisování stavů vodoměrů“,
    místo podle textu, `evidence[0]` = odkaz na seznam aktualit.
    **Do `note` vložit původní text zprávy doslovně** (celý, i s pokyny pro
    odběratele a jmény zapisovatelů). Příklad: „Voda se zapisuje v Pečkách
    od 19. září do 30. září 2026 a ve Velkých Chvalovicích 26.–27. září
    2026 …“ → událost 19. 9. až 30. 9. 2026, v poznámce celý text. Před
    založením prohledat `akce.json` na stejné období (duplicita) — existuje-li,
    jen doplnit doklad. Po zápisu `python3 kalendar/scripts/update-kalendar.py`
    (synchronizuje i Google Kalendář). Zpráva bez konkrétních dat se
    nezapisuje, jen nahlásí.

Nevymýšlej vlastní postup a neodhaduj chybějící údaje. Sekci, u níž je
zdroj nedostupný nebo postup selže, přeskoč a napiš to do shrnutí.

**Cloudflare/captcha:** narazíš-li u kteréhokoli zdroje na captchu nebo
jinou výzvu k ověření, ten krok okamžitě ukonči — nezkoušej to
opakovaně — a do shrnutí napiš, že je potřeba ho spustit ručně z chatu.

**Úbytek záznamů ve zdroji (platí pro všechny sekce).** Před přepsáním
čísel nebo záznamů na webu porovnej počet ve zdroji s tím, co web nebo
tabulka „Stav sekcí" uvádí z minulého běhu (Smlouvy, Zakázky, počet
jednání a usnesení, dokumenty úřední desky, příspěvky Monitoringu).
Je-li ve zdroji **méně** záznamů než dřív, tak:
1. nepřepisuj čísla, nemaž ani neupravuj existující záznamy na webu;
2. nové záznamy ze stejného dotazu klidně přidej, ale souhrnná čísla
   nech beze změny;
3. do `beh-stav.md` zapiš `přeskočeno: úbytek ve zdroji (bylo N, je M)`
   a v shrnutí to vypiš jako samostatnou položku k rozhodnutí
   („Úbytek: <sekce>, bylo N → je M, nepřepsáno“).
Čísla se přepíšou až po rozhodnutí uživatele. Postup u jednotlivých
sekcí (např. `smlouvy/README.md` → „Pozor na úbytek") tím není dotčen,
tohle pravidlo je jen společná pojistka pro případ, že dílčí postup
úbytek nezmiňuje.

##### 3. Ulož
Závěrečné kroky (přegenerování webu přes `python3 scripts/build.py`,
přepsání tabulky „Stav sekcí", záznam v `HISTORIE.md`, `sources.json`) se řídí
`CLAUDE.md` → „Konvence". Nic z toho tady neopisuju — přečti si to tam
a proveď to u každé dotčené sekce zvlášť.

**Kontrola před uložením.** Po posledním kroku spusť
`python3 scripts/build.py` (validuje HTML/JS a přegeneruje stránky) a
`node lide/validate.mjs`. Když kterýkoli příkaz skončí chybou, běh
**není úspěšný**: do shrnutí vlož poslední řádky chybového výpisu a
označ, které dotčené soubory jsou kvůli tomu nedokončené. Chybu neobcházej
ani nepřepisuj data jen proto, aby prošla validace. Závěrečné shrnutí
začni řádkem „Build: OK“ nebo „Build: CHYBA“.

**Nepublikuj.** Repozitář má remote, ale commit a push dělá uživatel
ručně (viz `CLAUDE.md` → „Git / GitHub") — tenhle skill jen ukládá
soubory na disk. Požádá-li o commit/push, použij skill
`DoPecek-commit` (commitne jen změny tohoto běhu, bez cizí
rozpracované práce).

##### 4. Napiš shrnutí
Česky a stručně, sekci po sekci: co se změnilo, co bylo beze změny, co
se přeskočilo a proč — „zkontrolováno, beze změny" je platný výsledek,
nikdy se nemlčí (viz `CLAUDE.md` → Konvence, „Každý běh kontroly končí
výpisem…"). Zvlášť vypíchni cokoli, co si žádá lidské rozhodnutí:
nevysvětlený úbytek záznamů ve zdroji, rozpor mezi zdrojem a webem,
nebo postup v repozitáři, který už neodpovídá skutečnosti — takovou věc
raději nahlas, než abys ji tiše obešel nebo přepsal.
