---
name: DoPecek-commit
description: Commitnout (a na výslovnou žádost pushnout) jen změny z aktuálního běhu, i když v repu pecky.online souběžně pracují jiné relace a pracovní strom obsahuje jejich rozpracované změny — i ve stejných souborech (typicky README.md). Použij při požadavku „commitni", „commit", „pushni", „commitni jen moje změny", a na začátku každé kontroly/úpravy webu k uložení výchozího stavu repa.
---

# Commit jen vlastních změn (pecky.online)

Na tomhle repu běží často víc relací najednou (naplánované kontroly,
ruční úpravy). Pracovní strom proto skoro vždy obsahuje cizí
rozpracované změny a `git add` celého souboru by je přibalilo — hlavně
u sdíleného `README.md` (tabulka „Stav sekcí"; deník běhů je v `HISTORIE.md` — také sdílený, nejnovější záznam se přidává nahoře), kde vlastní
a cizí řádky sousedí. Tenhle skill popisuje, jak commitnout jen své.

Pomocný skript: `_claude_skills/DoPecek-commit/snapshot.py`
(dál jen `snapshot.py`, spouštět z kořene repa). Soubor se snímkem
ukládej do **scratchpadu relace**, ne do repa ani do `/tmp` sdíleného
s jinými relacemi — každá relace má svůj.

## 1. Na začátku běhu: ulož výchozí stav

Hned na začátku každé kontroly nebo úpravy webu, ještě před první
změnou souboru:

```bash
python3 _claude_skills/DoPecek-commit/snapshot.py save --file <scratchpad>/git-baseline.json
```

Zapíše HEAD a obsah všech právě rozpracovaných souborů (obsah uloží do
objektové databáze gitu, pracovní strom ani index nemění). Vypíše, co
bylo rozpracované už předem — to je **cizí** práce.

## 2. Při commitu: zjisti, co je tvoje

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

## 3. Připrav do indexu jen svoje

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

## 4. Generované soubory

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

### Bezobslužný běh

Naplánovaný běh nesmí psát vlastní stagovací skripty (typu
`stage_generated.py` ve scratchpadu) ani spouštět `python3 -c` — zastaví se
na dotazu na povolení. Používá jen `snapshot.py report`, `stage` a `replace`
(soubory s dvojicemi `NN.old`/`NN.new` se zapisují nástrojem Write), každý
příkaz samostatně z kořene repa a s relativní cestou ke skriptu. Mají-li
vstupy generátoru cizí rozpracované změny, platí cesta 2 (generovaný výstup
vynechat a nahlásit); cesta 1 jen v ručním běhu. Nejde-li soubor připravit
ani přes `replace`, necommitovat ho a nahlásit.

## 5. Kontrola před commitem

- `git diff --cached --stat` — jen očekávané soubory.
- `git diff --cached -- <soubor>` u sdílených souborů — jen tvoje místa.
- **Tajné soubory nikdy do indexu:** `.github-pat`,
  `.google-calendar-api-key.json`, `.katastr-api-key` (všechny jsou
  v `.gitignore`; objeví-li se v indexu, zastav a nahlas).
- Změněné JSON ověř (`python3 -c "import json; json.load(open(…))"`),
  po změně obsahu musí projít `python3 scripts/build.py`.

## 6. Commit

Podle `CLAUDE.md` → „Git / GitHub": zpráva česky, popisná, přes
`-F soubor` (víceřádkové zprávy v `-m` se lámou), autor
`Jakub Španihel <jakubspanihel@gmail.com>` (`--author=…`), na konci
řádek `Co-Authored-By` podle aktuálního nastavení relace.

Pak ověř: `git show --stat HEAD` (jen tvoje soubory) a `git status`
— cizí soubory mají zůstat změněné v pracovním stromu (`MM` se po
commitu mění na ` M`).

## 7. „Commitni všechno"

Když uživatel výslovně chce commitnout vše včetně cizích změn: vypiš
mu nejdřív, co všechno to je (soubory + od koho/jaké práce, pokud to
jde poznat z diffu), spusť `python3 scripts/build.py` jako kontrolu, že
cizí rozpracovaná práce nerozbíjí web, a teprve pak commitni. Rozbitý
build nebo nevalidní JSON → necommitovat, nahlásit.

## 8. Push — jen na výslovnou žádost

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

## 9. Shrnutí pro uživatele

Hash commitu, soubory v něm, co zůstalo necommitnuté (cizí práce,
vynechané generované výstupy) a proč, a jestli se pushovalo.
