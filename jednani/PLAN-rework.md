# Plán: Jednání jako seznam + složka na každé jednání

Pracovní plán rozsáhlé přestavby sekce Jednání. Stav a rozhodnutí se zde
průběžně doplňují; po dokončení přesunout platné poznatky do `README.md`
sekce a tento soubor smazat. Větev: `worktree-jednani-rework`
(worktree `.claude/worktrees/jednani-rework`).

## Cíl

- `/jednani/` je jen rychlý seznam (karty s metadaty a tématy), nic těžkého.
- Každé jednání má vlastní složku `/jednani/RRRR-MM-DD-typ/` s `index.html`
  a `data.json` (usnesení, body, hlasování).
- Společná data jsou po letech (`jednani-RRRR.json`), aby nic nerostlo do
  jednoho velkého souboru.

## Důvody (naměřeno 4. 12. 2026)

- `jednani/index.html` má 97 KB, ale za běhu stahuje 13 JSON souborů
  (zhruba 10 MB): `pecky-jednani.json` 5,1 MB (302 jednání, z toho `agenda`
  2,4 MB a `resolutions` 2,4 MB), `starsi-jednani.json` 1,5 MB,
  `noviny-jednani.json` 1,1 MB, `komise.json`, `vybory.json`,
  `skolska-rada.json`, `detail-shrnuti.json` a další.
- Jedno jednání má v průměru 17 KB. Seznam potřebuje jen metadata.
- Celkem 840 jednání ve 6 zdrojích, ročně asi 60. Dvojice `datum + typ` je
  jedinečná (bez kolizí).

## Cílová struktura

```
/jednani/                                 seznam
/jednani/2026-11-30-rada/index.html       detail jednání
/jednani/2026-11-30-rada/data.json        jeho data
/jednani/seznam/jednani-2026.json         souhrn roku (metadata + témata)
/jednani/seznam/hledani.json              index názvů a témat pro hledání
```

ID jednání `RRRR-MM-DD-typ` odpovídá stávajícím názvům v `shrnuti/`
a `prepisy/`.

## Etapy

Po každé etapě web funguje a jde commitnout. U každé etapy se před prací
potvrzují otázky (viz „Rozhodnutí“).

### Etapa 0 – měření a rozhodnutí
- Změřit načtení `/jednani/` v Browseru: přenos (s gzipem), parsování,
  vykreslení. Čísla zapsat sem.
- Potvrdit rozhodnutí z oddílu „Rozhodnutí“.

### Etapa 1 – jednotné schéma a odvozené soubory
- Jednotný záznam jednání pro 6 zdrojů (`pecky-jednani`, `starsi-jednani`,
  `noviny-jednani`, `komise`, `vybory`, `skolska-rada`) + klíč `id`.
- `scripts/build.py`: krok, který ze starých souborů vygeneruje `data.json`
  jednání, `jednani-RRRR.json`, `hledani.json` a souhrn pro stránky
  potřebující všechna jednání (Absence, Odpracováno, Nejdelší, YouTube,
  Usnesení). Staré soubory zůstávají zdrojem.
- Ověření: počty sedí (840), `data.json` odpovídá původnímu záznamu.

### Etapa 2 – seznam nad novými soubory
- `content/jednani.html`: seznam z `jednani-RRRR.json` (aktuální rok hned,
  starší na požádání), hledání z `hledani.json`.
- Detail zatím ze stávající logiky, ale načte jen `data.json` jednání.
- Zachovat hash filtry a stávající odkazy. Změřit znovu.

### Etapa 3 – stránky jednání
- Šablona `content/jednani-detail.html`, build 840 složek. Detail ze sdílených
  funkcí v `assets/helpers.js` (stejný vzhled jako v Usnesení), odkazy
  na předchozí a další jednání a zpět na seznam.
- Skript na `/jednani/`, který staré `#rada-…` a `#zastupitelstvo-…` přesměruje
  na novou složku (zůstane trvale).
- Sitemap, robots, canonical. Přepsat odkazy na jednání (`content/*.html`,
  `assets/osoba.js`, `jLinkRefs()`, `scripts/build.py`, `peckybot/*`)
  a pravidlo v CLAUDE.md.

### Etapa 4 – přepnutí zdroje pravdy
- Zápis dat do složek jednání. Dotčené:
  - `jednani/scripts/` (`komise-check.py`, `vybory-check.py`,
    `skolska-rada-check.py`, `starsi-jednani.py`, `noviny-jednani.py`,
    `as4u-archiv.py`, `oznac-rutinni-body.py`, `absence.py`,
    `update-pozemky.py`), `jednani/update-youtube.py`,
  - `usneseni/update-hlasovani.py`, `usneseni/obnovit-terminy.py`,
  - `kalendar/scripts/update-kalendar.py`,
  - `scripts/build_peckybot_index.py`, `build_peckybot_tools.py`,
    `peckybot_sources.py`,
  - skilly `DoPecek-jednani-check`, `DoPecek-komise-check`,
    `DoPecek-vybory-check`,
  - dokumenty `automation-kontrola-usneseni-cz.md`,
    `INSTRUKCE-shrnuti-schuzky.md`, README sekcí.
- Po ověření smazat staré velké JSON a aktualizovat `jednani/README.md`.

## Rizika

- Staré odkazy (hash → složka): přesměrování zůstává trvale.
- Souběžné relace píšou do dat jednání: před etapou 4 domluvit pauzu
  automatických kontrol, přepnutí v jednom commitu.
- Vzhled detailu musí být v Jednání i Usnesení stejný (CLAUDE.md) —
  porovnat screenshotem po každé etapě.
- Změna navigace přepíše 840 souborů — build zapisuje jen změněné.
- Slučování s `main`: pravidelně `git merge main` do větve; v `main` mezitím
  běží kontroly, které mění stejná data.

## Rozhodnutí

Doplňují se při etapách.

- [x] Hledání (4. 12. 2026): i celý text usnesení a bodů. Index se proto dělí
  po letech (`hledani-RRRR.json`), načítá se až při hledání a stránka ho
  nenačítá při otevření. Dál stavět na `assets/hledani.js` (`hHledac`, `hNorm`).
- [x] Tenké stránky (4. 12. 2026): složka jako u ostatních, bez `noindex`.
- [x] Adresa (4. 12. 2026): `/jednani/RRRR-MM-DD-typ/` s lomítkem na konci.

## Průběh

### Etapa 0 – měření (4. 12. 2026, produkce dopecek.cz, rychlé připojení, počítač)

- Hosting je GitHub Pages a JSON posílá gzipovaný: `pecky-jednani.json`
  5,14 MB → 0,81 MB, `starsi-jednani.json` 1,53 → 0,35 MB, `noviny-jednani.json`
  1,11 → 0,29 MB. Přenos všech 15 JSON dohromady je asi 1,4 MB, ne 10 MB.
  (10 MB je velikost po rozbalení, kterou prohlížeč parsuje.)
- Čas: všechny JSON staženy za ~330 ms (od 808 do 1134 ms), DOMContentLoaded
  897 ms, load 1048 ms. Stránka má 22 245 prvků DOM, JS heap 31 MB.
- Závěr: na rychlém počítači je stránka rychlá. Zpomalení lze čekat hlavně
  na mobilu a pomalé síti (parsování 10 MB JSON, 22 tisíc prvků DOM),
  to jsem neměřil.
- Zbývá změřit: mobil / pomalá síť a CPU (viz otázka k Etapě 0).

### Etapa 1 – hotovo (4. 12. 2026), rozhodnutí: bezeztrátový obal, soubory v repu

- `scripts/build.py` → `_jednani_slozky()` (volá se v `build_all()` hned po
  `_jednani_detail_json()`). Zdroje zůstávají beze změny (6 souborů,
  `JEDNANI_ZDROJE`), výstup je odvozený a zapisuje se jen při změně obsahu.
- Výstup:
  - `jednani/<RRRR-MM-DD-typ>/data.json`, 841 souborů, dohromady 7,1 MB:
    `{id, legacy_id, zdroj_dat, temata?, prepis_zacatky?, meeting: <původní záznam>}`.
    Původní záznam je v poli `meeting` beze změny (ověřeno porovnáním se zdrojem,
    0 rozdílů); kvůli kolizi s původním polem `id` je vnořený.
  - `jednani/seznam/jednani-RRRR.json`, 24 let (2001–2026), 671 KB celkem,
    72 KB gzip; rok 2026 má 72 KB (6,8 KB gzip). Záznam obsahuje jen pole pro
    sbalenou kartu (typ, datum, čas, odkazy, účast, počty usnesení a bodů,
    příznaky `ma_temata` / `ma_text`).
  - `jednani/seznam/index.json`: počet jednání a seznam let.
- Kontroly: 841 jednání = součet zdrojů (303 + 49 + 49 + 35 + 210 + 195),
  žádné duplicitní id, `legacy_id` odpovídá `jSlugForMeeting()` ve všech
  841 případech (staré hashe jdou převést čistě podle pravidla
  `typ-RRRR-MM-DD` → `RRRR-MM-DD-typ`, bez tabulky).
### Etapa 2 – hotovo (4. 12. 2026), rozhodnutí: starší roky se doplňují postupně při rolování

- `content/jednani.html`: seznam se skládá z `jednani/seznam/jednani-RRRR.json`
  (všechny roky se stáhnou najednou, 70 KB gzip). Vykreslí se nejnovější rok,
  další roky se přidávají, když se čtenář blíží ke konci výpisu
  (`IntersectionObserver`, `jDalsiRok()`). Odkaz na starší jednání, filtr typu
  a hledání fungují hned, protože data všech let jsou načtená. Posluchač
  rozbalování karet je jeden pro celý výpis (`.meeting-row-main`, permalink).
- Detail: při rozbalení karty se stáhne `jednani/<id>/data.json`
  (`jNactiDetail()`), do té doby je v kartě stav načítání. Párování usnesení
  k bodům, výsledky a odkazy na jednání výborů se dopočítávají pro jedno jednání
  (`jPripravJednani()`, `jLinkVyborItems(m)`), ne pro celý archiv.
- Revokace počítá build (Python, stejné pravidlo jako `jRevokeTargets`):
  `zruseno` v `data.json` (35 revokovaných usnesení, shoduje se se starým výpočtem
  v prohlížeči).
- Fulltext: `jednani/seznam/hledani-RRRR.json` (program, usnesení, texty;
  4,4 MB, 942 KB gzip) se stahuje až při prvním hledání. Výsledky shodné s produkcí
  (hledání „tělocvična“ 88 shod v 76 jednáních, „obchvat“ 38 shod v 36 jednáních).
- Karta nad seznamem bere počty usnesení z polí `n_usneseni`, `n_prijato`,
  `n_bez_vysledku` (`jPocetUsneseni()`), příznak `ma_temata` z `seznam`.
- Naměřeno (lokálně, stránka bez hashe): 64 karet (2026) místo 841, 2 490 prvků
  DOM místo 22 245, JS heap 7 MB místo 31 MB. Při otevření se přenese
  ~70 KB seznamu + ~97 KB malých souborů (lidé, funkce, termíny, parcely)
  místo ~1,4 MB. Pozn.: stránka už nestahuje `pecky-jednani.json`,
  `starsi-jednani.json`, `noviny-jednani.json`, `komise.json`, `vybory.json`,
  `skolska-rada.json` ani `detail-shrnuti.json`.
- Ověřeno v prohlížeči: rozbalení (ZM, komise, výbor, starší jednání z úřední
  desky), odkaz na bod programu (`#…-bod-3`), odkaz na jednání z roku 2016,
  filtr `#rada` s doplňováním let při rolování, hledání, revokační štítky.
  Neověřeno: mobil a pomalá síť.

### Etapa 3 – hotovo (6. 12. 2026), rozhodnutí: karta otevře stránku, vyskakovací okno, přepsat odkazy všude, HTML s titulkem a programem

- Stránka jednání `/jednani/<RRRR-MM-DD-typ>/` (841 stránek): šablona
  `content/jednani-detail.html`, generuje `build_jednani_stranky()` v `scripts/build.py`
  (titulek, popis, témata a program v HTML, odkazy na předchozí a další jednání stejného
  typu, vše v sitemapě). Vyskakovací okno jako detail osoby (`a.overlay-close`, krok zpět).
- Sdílený kód detailu přesunutý z `content/jednani.html` do `assets/jednani-detail.js`
  (vykreslení programu a usnesení, ovládání bodů, klávesy ←/→, swipe, přepis, přehrávač);
  `jednaniStranka(id)` načte `data.json` a vykreslí stránku. Bod programu má adresu `#bod-N`.
- `data.json` navíc obsahuje `vybor_odkazy` (odkazy bodů Rady/ZM na jednání výborů, dřív se
  skládaly v prohlížeči z celého archivu; 27 jednání, 34 bodů, shoduje se s produkcí)
  a `sousedi`.
- Seznam `/jednani/`: karta je odkaz na stránku jednání, klik kamkoli do karty ji otevře,
  rozbalování a lepicí záhlaví v seznamu zrušené. Starý hash `#rada-2026-11-30`
  (i `…-bod-7`, `…-video`) se přesměruje na novou adresu (`jRouteHash()`).
- `jLinkRefs()` tvoří nové adresy a `jLoadRefs()` bere data z `jednani/seznam/odkazy.json`
  místo 5 MB `pecky-jednani.json` (týká se i Usnesení a dalších stránek).
- Odkazy přepsané všude, kde je tvoří kód nebo obsah: `content/*.html`, `kalendar/udalosti.json`,
  `voda/*.json`, `lide/sources.json`, generátory (`build.py`, `update-kalendar.py`,
  `update-prostory.py`, `update-pozemky.py`, `update-dotace.py`), dokumentace a `CLAUDE.md`
  (1 069 odkazů + generátory). Zbývají jen odkazy typu filtru (`/jednani/#rada`).
- **Neudělané:** PečkyBot. Jeho indexy (`peckybot/index.json`, `scripts/build_peckybot_index.py`,
  `scripts/peckybot_sources.py`), worker (`peckybot/worker/src/tools.ts`) a testy dál používají
  starý tvar `/jednani/#typ-RRRR-MM-DD`; funguje přes přesměrování. Worker se nasazuje zvlášť,
  proto je vhodné ho měnit s indexem najednou.
- Změna chování: tlačítka Video a Audio na kartě v seznamu (u jednání bez bloku „Stručně“) otevírají
  záznam přímo, přehrávač v kartě už není (je na stránce jednání).
- Ověřeno v prohlížeči: stránka ZM 25. 11. 2026 s `#bod-3`, komise, finanční výbor, ZM s revokacemi
  a odkazy na výbory, starší jednání z úřední desky a z novin, jednání bez zápisu; přesměrování hashe;
  klik na kartu; tlačítko Zavřít (zpět na seznam); hledání s odkazy na stránky; mobilní šířka;
  klávesy ←/→/↓ a šipky v hlavičce programu (hash `#bod-N` se mění přes `replaceState`).
  Neověřeno: swipe, audio přehrávač, přepis, pomalá síť.

### Etapa 4a – hotovo (9. 12. 2026)

Zjištění: `pecky-jednani.json` při otevření stahují jen tři stránky (Usnesení, Úkoly z usnesení,
obrázek usnesení). Docházka, Odpracováno, Nejdelší body a YouTube jsou statické snímky.
Rozhodnutí: jedna sdílená sada souborů.
- Build (`_usneseni_seznam()`) vytváří `usneseni/seznam/usneseni-RRRR.json` + `index.json`
  (jednání Rady a ZM od 2021, 441 KB gzip místo 812 KB). Důvodové zprávy jsou nahrazené příznakem
  `true` a Usnesení je při rozbalení bodu dočítá z `jednani/<id>/data.json`.
- Tři stránky načítají data přes `jNactiJednaniUsneseni()` v `assets/helpers.js`.
- Ověřeno proti produkci: Usnesení 3 004 usnesení, 35 revokací, 108 bodů pro rozpočtová opatření
  a shodný text vykreslených karet i po rozbalení 40 karet; Úkoly 6 + 253; obrázek usnesení
  stejný text.
- Lokální `scripts/serve.py` je jednovláknový a při 7 ročních souborech občas přeruší spojení;
  na ověření stačí vícevláknový server (`ThreadingHTTPServer`).

### Etapa 4b – hotovo (10. 12. 2026)

PečkyBot odkazuje na stránky jednání (`/jednani/RRRR-MM-DD-typ/`) místo starého hashe.
Id jednání v datech nástrojů (`peckybot/data/jednani/<id>.json`, `typ-RRRR-MM-DD`) se nemění,
mění se jen adresa: `url_jednani()` v `scripts/peckybot_sources.py` (indexy) a `jednaniUrl()`
ve `peckybot/worker/src/tools.ts` (nástroje `jednani`, `cti_dokument`). Testy workeru upravené,
všech 78 prochází, `tsc --noEmit` bez chyb. Indexy (`peckybot/index.json`, `peckybot/archiv/index.json`
a dávky) přegenerované buildem. Worker se nasazuje zvlášť (`npm run deploy` v `peckybot/worker`),
do té doby ukazují jeho odpovědi na starý tvar odkazu, který se na seznamu přesměruje.

### Etapa 4 – odložena (8. 12. 2026)

Rozhodnutí: nejdřív sloučit Etapy 1–3 do `main`, Etapu 4 udělat později po částech.
Zdrojem pravdy zůstává šest souborů v `jednani/` (`JEDNANI_ZDROJE` v `scripts/build.py`);
složky jednání, roční seznamy a stránky z nich při každém buildu skládá build. Kontroly
a skripty tedy píšou data tam, kam dosud, a po zápisu stačí `python3 scripts/build.py`.

Co zbývá:
- Přepnutí zdroje pravdy: asi 20 skriptů v `jednani/scripts/`, `usneseni/`,
  `kalendar/scripts/`, `scripts/`, skilly `DoPecek-jednani-check`, `-komise-check`,
  `-vybory-check` a dokumentace; potom smazat staré velké soubory.

- Zjištění pro Etapu 3 (původní poznámka): detail jednání dnes potřebuje data z jiných jednání.
  `resByNumber` (jRevokeTargets → `_revokedBy`, zrušená usnesení) a
  `jLinkVyborItems()` (body Rady/ZM „zápis z jednání výboru“ odkazují na
  jednání výborů) pracují přes celý archiv. Při stránce jednání je
  potřeba tyto vazby předpočítat při buildu nebo je dotahovat z ročních souborů.
  Podobně `parcely-starsi.json` (odkazy parcel u starších jednání) a
  `usneseni/terminy.json` (termíny usnesení).
