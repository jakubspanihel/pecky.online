# Facebook města Pečky (monitoring Facebooku)

Podrobný archiv příspěvků z facebookových profilů, které web sleduje. Slouží
jako zdroj pro ostatní sekce (Kalendář, Tělocvična, Zakázky, Jednání…) — ne
jako veřejný obsah webu.

## Milníky profilu

Nejstarší událost profilu — **Založení facebooku města, 20. listopadu 2018** (zadal uživatel 3. 10. 2026).
Souhlasí s monitoringem: 20. 11. 2018 jsou nejstarší dostupné příspěvky (9:14–9:19, čtyři „aktualizace stavu“ s nedostupným obsahem),
dřívější se na profilu nenačítají. Milník není příspěvek — v `summary.py` je v konstantě `EVENTS` a na veřejné stránce Monitoring
je jako řádek bez odkazu na konci detailu měsíce 2018-11 (nezapočítává se do počtů příspěvků). Další milníky se přidávají tamtéž.

## Struktura

```
o-webu/facebook-monitoring/
├── README.md                      tento soubor
└── <fb-zdroj-id>/                 jeden adresář na sledovaný profil
    ├── yyyy-mm.json               příspěvky za měsíc (podle data zveřejnění)
    └── media/                     (volitelné) stažené plakáty, jen když je potřeba
```

Zdroje:

| ID zdroje | Profil | Stav |
|---|---|---|
| `facebook-mestopecky` | https://www.facebook.com/mestopecky (Město Pečky), založeno 20. 11. 2018 | týdenní běhy, 2018-11 (nejstarší dostupné) až 2026-12 (neúplný, stav k 21. 12., poslední příspěvek z 18. 12.; 2026-11 je úplný) |

**Soubory `*.json` a `media/` jsou v `.gitignore`** — jsou jen lokální pracovní
data, do gitu ani na GitHub Pages nejdou. V gitu je jen tento README.

## Formát `yyyy-mm.json`

```json
{
  "source": "facebook-mestopecky",
  "source_url": "https://www.facebook.com/mestopecky",
  "month": "2026-03",
  "collected": "2026-10-02",
  "method": "…",
  "counts_as_of": "2026-10-02",
  "summary": { "posts": 22, "by_type": {…}, "shared_from_other_pages": 2,
               "first_published": "…", "last_published": "…" },
  "posts": [ { … } ]
}
```

`summary` je záměrně malý — slouží ke kontrole úplnosti měsíce, ne ke
statistice. Součty reakcí/komentářů se do něj **nedávají** (zkreslují je
2–4 virální videa, jsou to snímky k `counts_as_of` a odvozená čísla v syrovém
souboru se rozcházejí s daty). Přepočítává ho skript
`python3 o-webu/facebook-monitoring/summary.py` — **spustit po každém zápisu
měsíčního souboru**, ručně se nepíše. Přehled přes všechny měsíce
generuje tentýž skript do `content/fbmonitoring.html` — veřejná stránka
**Facebook města Pečky** na `/o-webu/facebook-monitoring/facebook-mestopecky/`
(registrace `EXTRA_PAGES['fbmonitoring']` ve `scripts/build.py`, odkaz z
O webu → Sociální sítě pod položkou „Facebook — Město Pečky (oficiální)“).
Tabulka je statický snímek (zdrojová JSON jsou v `.gitignore`), takže po
každém novém měsíci: `summary.py` → `python3 scripts/build.py` → přepsat
`lastmod` v `EXTRA_PAGES['fbmonitoring']`. Stránka ukazuje měsíc, počet
příspěvků (bez rozsahu dat), sestupně. Od 2. 10. 2026 je řádek měsíce
**klikací**: po rozkliknutí se pod ním ukáže rozpad podle typu (pevné
pořadí text, odkaz, foto, album, video, sdílený příspěvek, událost, změna
úvodní fotky; jen nenulové) a sdílení z cizích profilů, pak tabulka
Datum | Obsah — obsah je **krátký popis příspěvku** (pole `popis`, viz
níže) s odkazem na originál na Facebooku, pod ním
`👍 reakce 💬 komentáře ♺ sdílení`; za datem je chip s typem příspěvku v barvě skupiny z legendy grafu (`TYPE_GROUPS`). Text příspěvku se na web
nepřenáší, takže se tam nedostanou jména ani telefony z původních textů.

Hned za perexem je statický SVG skládaný sloupcový graf počtu příspěvků po měsících (sloupec je rozdělený podle typu příspěvku do pěti skupin `TYPE_GROUPS` v `summary.py`: foto a alba, texty a odkazy, video, sdílené příspěvky, události a změny úvodní fotky; legenda nad grafem, rozpad v tooltipu) (osa x čas, osa y počet; `render_chart` v `summary.py`,
bez externích knihoven, barvy z proměnných webu, maximum zvýrazněno). Nad grafem vpravo (na řádku s nadpisem „Počet příspěvků na Facebooku města“) je segmentový přepínač rozsahu „Od začátku“ (měsíce) / „Volební období“ (sloupec = období od ustavujícího zasedání z `jednani/volebni-obdobi.json`) / „Posledních 30 dní“ (dny do posledního zachyceného příspěvku, ne do dneška); všechny tři SVG jsou předrenderované, přepínač jen ukazuje/skrývá. Sloupec grafu je odkaz (kotva): měsíc → řádek měsíce `#fb-yyyy-mm`, období → první měsíc období `#fb-yyyy-mm`, den → první příspěvek dne `#fb-d-yyyy-mm-dd` (dny bez příspěvku vedou na měsíc). Skript stránky rozbalí příslušný měsíc, zvýrazní cíl a posune ho pod sticky nadpisy; kotvy fungují i z adresy (`…/#fb-2020-03`). Zvolený rozsah grafu se ukládá do adresy parametrem `?graf=obdobi` / `?graf=30dni` (výchozí „Od začátku“ bez parametru), takže jde poslat odkaz rovnou na „Volební období“; parametr jde zkombinovat s kotvou (`?graf=obdobi#fb-2022-10`).

**Řazení.** Pod filtrem typu je přepínač „Řadit podle“: „Data“ (výchozí) a „Počtu reakcí“. Řadí se příspěvky uvnitř
měsíce, strom let a měsíců zůstává; ve výsledcích hledání a filtru typu se řadí celý nalezený seznam. Při shodě je výš novější.

**Analýza obsahu.** Na konci stránky je tlačítko „Analýza: Co město na Facebooku publikuje“, které rozbalí skrytou sekci `#fb-analyza`
(období dělená komunálními volbami 1. 10. 2022 — po nich se změnil správce profilu: četnost v bodech, tabulka témat se shrnutím, srovnání).
Generuje ji `analyza.py` (volá `summary.py`): každý příspěvek jde podle klíčových slov v poli `popis` do jedné skupiny (pravidla `R`,
pořadí = přednost; zařazení orientační, ≈ 85 % správně). Při změně pravidel nebo po novém měsíci stačí pustit `summary.py` a `scripts/build.py`;
bodová shrnutí používají počty spočtené z dat, jen vyprávěcí věty jsou psané ručně a je třeba je po novém měsíci zkontrolovat.

**Rozložení stránky.** Od šířky 768 px jsou pod grafem dva sloupce: vlevo strom roků a měsíců (`nav#fb-tree`, rozbalený je nejnovější rok), vpravo příspěvky vybraného měsíce (`#fb-pane`, výchozí je nejnovější měsíc). Obsah měsíce se z mobilní tabulky do pravého sloupce **přesouvá** (nekopíruje), takže id kotev zůstávají jedinečná; při zúžení pod 768 px se vrací zpět. Do 767 px zůstává původní akordeon roků a měsíců. Kotvy `#fb-yyyy-mm`, `#fb-d-…` i `#fb-y-yyyy` (rok → jeho nejnovější měsíc) vyberou měsíc; ruční výběr měsíce zapíše `#fb-yyyy-mm` do adresy.


Od 3. 10. 2026 je tabulka rozdělená po letech: každý rok má vlastní sticky `h3` „2026 (189 příspěvků)“ a vlastní tabulku měsíců,
navíc pod tabulkami je řádek „Celkem“ (viz `render_page` v `summary.py`).

Příspěvek (řazeno od nejnovějšího):

| Pole | Význam |
|---|---|
| `id` | `post_id` z Facebooku, klíč pro slučování při opakovaném běhu |
| `url` | trvalý odkaz (bez parametrů) |
| `published` | místní čas (Europe/Prague), ISO bez zóny |
| `type` | `text`, `odkaz`, `foto`, `album`, `video`, `sdílený příspěvek`, `změna úvodní fotky` |
| `text` | plné znění, rozbalené, tak jak je (včetně emoji); `null` u čistých sdílení |
| `popis` | krátký **ručně psaný** popis příspěvku pro veřejnou stránku Monitoring (jedna věta, bez jmen soukromých osob a telefonů; u příspěvků bez textu „Foto (bez textu)“, „Sdílený příspěvek profilu …“). Píše se při sběru měsíce; chybí-li, `summary.py` použije neutrální popis podle typu |
| `shared_from` | u sdílení: `url`, `page`, a pokud je původní příspěvek v datech, i `post_id`/`published` (text hledat u něj) |
| `attachments` | u odkazů: `title` + `url` přílohy |
| `media_count` | počet fotek v albu |
| `reactions`, `comments`, `shares` | počty ke dni `counts_as_of` (mění se, při opakovaném běhu se přepíší) |

Záměrně se **neukládají komentáře** (osobní údaje občanů) ani odkazy na
obrázky/videa z CDN Facebooku (do pár dnů vyprší). Případný plakát se stáhne do
`media/`.

Syrová data zůstávají oddělená od našeho zařazení. Až bude potřeba označit
příspěvky tématy sekcí (kalendář, tělocvična…), přidává se samostatné pole
`topics`/`note`, nikdy se nepřepisuje `text`.

## Postup běhu (Chrome, Claude in Chrome)

0. **Na začátku běhu upozornit uživatele, že musí mít záložku Chrome se
   skupinou Claude v popředí.** Skrytá záložka (`document.visibilityState ===
   "hidden"`) nenačítá další příspěvky a feed zůstane na šedých kostrách.
1. Otevřít `https://www.facebook.com/mestopecky`, počkat na načtení.
2. **Hned potom nainstalovat zachytávání odpovědí** (patch `window.fetch` a
   `XMLHttpRequest.prototype.open`, uložit odpovědi na `/api/graphql/` do
   `window.__G`). Musí to být před nastavením filtru — Facebook si dotazy
   cachuje, stejný dotaz podruhé na síť nejde.
3. Tlačítko **Filtry** u Příspěvků → Rok → Měsíc → Hotovo (měsíc březen je
   v nabídce popsán jako „3."). Filtr jen skočí na konec měsíce, feed pokračuje
   do minulosti.
4. Scrollovat, dokud nejstarší `creation_time` nepadne před 1. dne měsíce
   (cca 3,5 s čekání mezi kroky; nepouštět JS smyčku delší než ~40 s, nástroj
   vyprší a smyčka pak běží dál na pozadí).
5. Z odpovědí vybrat objekty `__typename: "Story"` s `post_id` a
   `creation_time` (duplicity sloučit podle `post_id`, ponechat úplnější),
   převést čas do Europe/Prague a vyfiltrovat jen příspěvky daného měsíce.
6. U každého příspěvku doplnit pole `popis` (viz tabulka polí). Zapsat `yyyy-mm.json`. Při opakovaném běhu stejného měsíce slučovat podle
   `id` a přepisovat jen počty a případně změněný `text`. Pak spustit
   `summary.py`.
7. **Kandidáti do jiných sekcí webu** (např. stavba tělocvičny → Tělocvična,
   plakát na akci → Kalendář, pozemky, zakázky): nic nepromítat samovolně.
   Na konci běhu je vypsat a **zeptat se uživatele, co s nimi dál.**
   **Havárie a odstávky vody** (a podobné: porucha, uzavírka/uzavření vody,
   prasklý vodovod, přerušení dodávky pitné vody, omezení užívání vody) se
   zpracovávají vždy bez dotazu: nové události se doplní do
   `voda/havarie-odstavky-vody.json` (struktura v jeho `meta.pole`). Opakovaná
   oznámení téže události sloučit do jednoho záznamu (`zdroje`), vícedenní
   události spojit společnou `skupina`. Zapisovat jen to, co příspěvek uvádí;
   chybějící lokalitu/čas nechat prázdné. Pravidlo platí od 22. 10. 2026
   (dřív se odstávky vody nezpracovávaly — rozhodnutí z 2. 10. 2026 zrušeno).
   Elektřina, plyn a dopravní uzavírky se nezapisují.

### Proč GraphQL a ne DOM

Desktopový Facebook záměrně rozbíjí datum příspěvku (v DOMu zbydou jen prázdné
uzly a desítky „Facebook" návnad) a mimo viewport příspěvky odstraňuje z DOMu.
Odpovědi GraphQL obsahují přesný čas, plný text a počty bez těchto překážek.
Facebook strukturu občas mění — při výpadku zkontrolovat klíče
(`creation_time`, `post_id`, `comet_sections…message.text`,
`feedback.reaction_count`, `comment_rendering_instance.comments.total_count`,
`share_count`).

## Poznámky

- Čtení probíhá pod přihlášením uživatele v jeho Chrome, v nízkém objemu a jen
  u veřejné stránky.
- Postup běhu je níže v „Postupy rutin“ (+ `capture.js` v `_claude_skills/DoPecek-facebook-monitoring/` s pomocným kódem pro Chrome). Pravidelnost: součást týdenní kontroly (`DoPecek-update`, neděle večer); stáhne chybějící měsíce a
  znovu aktuální (neúplný) měsíc k dnešnímu datu a přegeneruje stránku (měsíční rutina zrušena 25. 10. 2026); vyžaduje Chrome s Facebookem a záložku v popředí.

## Politická uskupení Peček na Facebooku (od 20. 10. 2026)

Druhá veřejná stránka `/o-webu/facebook-monitoring/uskupeni/` (`EXTRA_PAGES['fbuskupeni']`,
obsah `content/fbuskupeni.html` generuje `uskupeni.py`). Stejný formát měsíčních JSON, jeden adresář na účet:

| ID zdroje | Účet | Příspěvků (k 23. 10. 2026) |
|---|---|---|
| `facebook-nasepecky` | https://www.facebook.com/nasepecky (od 4/2018) | 468 |
| `facebook-peckynext` | https://www.facebook.com/profile.php?id=61581314026896 (od 3/2026) | 114 |
| `facebook-odspecky` | https://www.facebook.com/odspecky.cz (od 11/2016) | 205 |
| `facebook-peckypecakum` | https://www.facebook.com/peckypecakum (od 7/2022) | 102 |
| `facebook-peckysrdcem` | https://www.facebook.com/profile.php?id=61590557991395 (od 7/2026) | 25 |
| `facebook-lide-pro-pecky` | skupina https://www.facebook.com/groups/1080849193521600 (od 11/2024) | 209 |

Seznam účtů, barvy (`--org-*`) a počty sledujících jsou v konstantě `SOURCES` v `uskupeni.py`.
Stránka začíná skládaným grafem po měsících (po účtech) a za 30 dní, pak následuje karta každého uskupení (`render_cards`/`analyze`:
stáří účtu — u skupiny z data vytvoření `created`, u stránek zdola odhadnuté z nejstaršího příspěvku, protože Facebook datum založení stránky nezobrazuje; aktivita;
aktivita před volbami; podíl původního a sdíleného obsahu v % bez změn úvodní fotky, rozpad původního obsahu, nejčastější zdroje sdílení; názvy zdrojů v `ZDROJE`,
soukromé profily se nejmenují), pak filtr a seznamy po účtech/letech/měsících (rozbalovací). Sběr je stejný jako výše (zachycené GraphQL, `capture.js`),
účet se prochází celý (scroll, dokud přibývají příspěvky); popis `popis` se píše ručně, u sdílení jen názvy veřejných
subjektů (soukromé profily „jiného profilu“). Po novém sběru: `summary.py` → `uskupeni.py` → `scripts/build.py`
→ přepsat `lastmod` v `EXTRA_PAGES['fbuskupeni']`.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy Muse drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-facebook-monitoring`

### Monitoring Facebooku města Pečky

Generátor stránky je `o-webu/facebook-monitoring/summary.py`. Pomocný kód pro Chrome je `_claude_skills/DoPecek-facebook-monitoring/capture.js`.

#### Prostředí

Potřebuje `claude-in-chrome` (skutečné Chrome s přihlášeným Facebookem), ne in-app prohlížeč.
**Na začátku běhu upozorni, že záložka Chrome se skupinou Claude musí být po celou dobu v popředí**
(skrytá záložka nenačítá další příspěvky). Nejde-li Chrome připojit, skonči: nic neměň, do shrnutí
napiš, že je potřeba běh spustit ručně z lokální relace s Chrome.

Před první změnou ulož výchozí stav repa (skill `DoPecek-commit`, `snapshot.py save`).

#### 1. Které měsíce stáhnout

Měsíční soubory jsou v `o-webu/facebook-monitoring/facebook-mestopecky/yyyy-mm.json` (v `.gitignore`).
Zjisti nejnovější existující měsíc (`ls`) a dnešní datum. Stáhni **každý chybějící měsíc** od
nejnovějšího existujícího + 1 po **aktuální měsíc včetně** a **vždy znovu stáhni i aktuální
(rozběhnutý) měsíc**, aby data sahala k dnešnímu datu. Rozběhnutý měsíc je neúplný: v `method`
uveď „měsíc je neúplný (stav k <dnes>, poslední příspěvek z <datum>)“, `collected` i `counts_as_of`
nastav na dnešek. U už existujícího souboru **slučuj podle `id`**: stávající `popis` a `text` zachovej,
přepiš jen počty reakcí/komentářů/sdílení a doplň `popis` k novým příspěvkům. Poslední příspěvek v
souboru se od minula nezměnil a počty jsou beze změny → nic nepřepisuj a nahlas „beze změny“.
Při přechodu měsíce (nový měsíc začal) před stažením nového dokonči předchozí měsíc: stáhni ho znovu
celý a z textu `method` smaž „neúplný“. Počty reakcí u starších uzavřených měsíců se obnovují jen na
výslovnou žádost uživatele.

#### 2. Stažení měsíce (po jednom, od nejstaršího chybějícího)

1. `tabs_context_mcp` (createIfEmpty), `navigate` na `https://www.facebook.com/mestopecky`, počkat na načtení.
2. **Hned potom** vlož `capture.js` (obsah souboru do `javascript_tool`). Musí to být před filtrem —
   Facebook dotazy cachuje a stejný dotaz podruhé na síť nejde.
3. Tlačítko **Filtry** u Příspěvků → **Rok** → **Měsíc** → **Hotovo** (měsíc je v nabídce „3.“ atd.).
   Výběr jen roku skočí na 31. 12. toho roku. Pozice kliknutí se mění podle okna — dělej screenshot,
   nezakódovávej souřadnice. Feed pak pokračuje do minulosti.
4. Scrolluj `await fbSlice(8)` (jedno volání ≈ 30 s; **nikdy delší smyčku** — nástroj vyprší a smyčka
   běží dál na pozadí), opakuj, dokud `oldest` není **před 1. dnem měsíce**.
5. `fbBuild('yyyy-mm')` — vyfiltruje Story objekty daného měsíce a uloží je jako JSON řádky do
   `window.__M[ym]`. Zkontroluj počet proti rozumu (sousední měsíce ~7–35 příspěvků).
6. Přečti data po kouscích `fbRead(ym, 0)`, `fbRead(ym, 900)`, … (výstup nástroje ≈ 6 kB na dávku,
   7 kousků v jedné `browser_batch`). Při zápisu souboru vrať `‹Q›→?`, `‹E›→=`, `‹A›→&`
   (výstup nástroje blokuje URL s query stringem).
7. Zapiš `yyyy-mm.json` (hlavička viz README: `source`, `source_url`, `month`, `collected` = dnešek,
   `method`, `counts_as_of` = dnešek, `posts` od nejnovějšího). **Ke každému příspěvku doplň `popis`.**

##### Pravidla pro `popis`

- Jedna věta, věcně, česky, bez „my/máme/jsme/naše“ a interního slangu (viz Copywriting v `CLAUDE.md`).
- Bez jmen soukromých osob a telefonů z původního textu; veřejné funkce a názvy akcí smí být.
- V českých uvozovkách „ “ — **ASCII `"` v `popis` rozbije JSON**; v `text` escapuj `\"`.
- Bez textu: „Foto (bez textu)“; sdílení: „Sdílený příspěvek profilu <page>“ (u sdílení `text` bez
  vlastního znění zůstává `null`).
- Odstávky vody/elektřiny se nezpracovávají jako kandidáti, popis ale dostanou jako ostatní.

##### Kontrola souboru

Po zápisu ověř: platný JSON, počet příspěvků = počet z `fbBuild`, unikátní `id`, všechna `published`
začínají měsícem souboru. Pak teprve další měsíc.

#### 3. Přegenerování stránky

1. `python3 o-webu/facebook-monitoring/summary.py` — přepočítá `summary` ve všech JSON a vygeneruje
   `content/fbmonitoring.html`.
2. Přepiš `lastmod` v `EXTRA_PAGES['fbmonitoring']` ve `scripts/build.py` na dnešní datum.
3. `python3 scripts/build.py` — musí skončit „Vše OK“.
4. Aktualizuj počty (měsíce, příspěvky) v `README.md` → řádek O webu ve „Stav sekcí“ (datum kontroly
   i změny, jedna věta „Co naposledy“) a v tabulce zdrojů v `o-webu/facebook-monitoring/README.md`
   (rozsah měsíců). Po novém měsíci zkontroluj ručně psané věty v sekci Analýza
   (`o-webu/facebook-monitoring/analyza.py`) — počty se počítají samy, vyprávění ne.
5. Zavři záložku Chrome, kterou běh otevřel.

#### 4. Kandidáti do jiných sekcí

Nic nepromítat samovolně. Projdi nové měsíce a vypiš kandidáty (stavba tělocvičny → Tělocvična,
plakát/pozvánka na akci → Kalendář, pozemky, zakázky/rekonstrukce → Zakázky/Plán, jednání/ZM → Jednání,
úmrtí/složení slibu → Lidé). **Odstávky vody a elektřiny nenabízej.**
V rutinním (automatickém) běhu se neptej — kandidáty jen vypiš do shrnutí s odkazy na příspěvky
(`url`), rozhodne uživatel. V ručním běhu se na konci zeptej, co s nimi dál.

**Výjimka: příspěvek související s jednáním** (shrnutí zasedání, souhrn jednání rady, video nebo reel ze zasedání,
pozvánka) se promítá hned a bez ptaní: jeho odkaz se doplní mezi „Zdroje“ na stránce detailu daného jednání
(`/jednani/<RRRR-MM-DD-typ>/`). Zapisuje se do `jednani/pecky-jednani.json` → `links.souvisejici`
(`[{"label": "Video se shrnutím na Facebooku města (17. 12. 2026)", "url": "<url příspěvku>"}]`; štítek říká, co to je
a kdy vyšlo; odkaz už v poli je, nepřidávat podruhé), pak build. Jednání poznej podle data a typu v textu příspěvku
(„poslední zasedání zastupitelstva“, „rada města“ + data v textu a v `jednani/pecky-jednani.json`); je-li shoda nejistá,
nezapisuj a vypiš ho mezi kandidáty. Do výpisu napiš, ke kterému jednání a s jakým štítkem se odkaz přidal.

#### 5. Commit a push

Commitni jen změny tohoto běhu (skill `DoPecek-commit`): `content/fbmonitoring.html`, vygenerované
`index.html` Monitoringu a O webu, `README.md`, `o-webu/facebook-monitoring/README.md`, `scripts/build.py`
(lastmod), případně `analyza.py`. Soubory `*.json` s daty se nikdy necommitují (jsou v `.gitignore`).
Push jen v automatickém běhu a na výslovnou žádost v ručním — podle `CLAUDE.md` → Git / GitHub.
Nezměnilo-li se nic (žádný nový měsíc), necommituj a nepushuj.

#### Shrnutí

U každého dotčeného souboru jednou větou co a proč; stažené měsíce s počty příspěvků; kandidáti pro
jiné sekce (nebo výslovně „žádní“); výsledek commitu/pushe (hash, nebo důvod, proč neproběhl).

### Rutina `DoPecek-facebook-uskupeni`

### Monitoring Facebooku politických uskupení

Generátor stránky je `o-webu/facebook-monitoring/uskupeni.py` (seznam účtů, barvy a počty sledujících v konstantě `SOURCES`). Pomocný kód pro Chrome sdílí skill `DoPecek-facebook-monitoring`: `_claude_skills/DoPecek-facebook-monitoring/capture.js` (`fbSlice`, `fbBuild`, `fbRead`).

#### Prostředí

Potřebuje `claude-in-chrome` (skutečné Chrome s přihlášeným Facebookem), ne in-app prohlížeč.
**Na začátku běhu upozorni, že záložka Chrome se skupinou Claude musí být po celou dobu v popředí**
(skrytá záložka nenačítá další příspěvky). Nejde-li Chrome připojit, skonči: nic neměň a napiš, že je
potřeba běh spustit z lokální relace s Chrome.

Před první změnou ulož výchozí stav repa (skill `DoPecek-commit`, `snapshot.py save`).

#### 1. Co stáhnout

Účty (adresář = `id`, URL, od kdy): `facebook-nasepecky` (facebook.com/nasepecky),
`facebook-peckynext` (profile.php?id=61581314026896), `facebook-odspecky` (facebook.com/odspecky.cz),
`facebook-peckypecakum` (facebook.com/peckypecakum), `facebook-peckysrdcem` (profile.php?id=61590557991395),
`facebook-lide-pro-pecky` (skupina groups/1080849193521600). Aktuální URL ber ze `SOURCES` v `uskupeni.py`.

Na rozdíl od profilu města se tu **nestahují jen uzavřené měsíce**: stránka je snímek „k datu“ a uskupení
jsou nejaktivnější před volbami a po nich. Pro každý účet:

1. `ls o-webu/facebook-monitoring/<id>/` → nejnovější měsíc a jeho `collected`.
2. Stáhni **poslední existující měsíc znovu** (doplní nové příspěvky, přepíše počty reakcí) a všechny
   novější měsíce až do dneška (rozjetý měsíc také; v souboru je `counts_as_of` = dnešek, stránka datum
   neúplného měsíce uvádí).
3. Je-li poslední příspěvek v JSON a na účtu stejný a nic dalšího nepřibylo, účet jen označ
   „zkontrolováno, beze změny“ (soubor nepřepisuj).

#### 2. Stažení účtu

1. `tabs_context_mcp` (createIfEmpty), `navigate` na URL účtu, počkat na načtení.
2. **Hned potom** vlož `capture.js` (před jakýmkoli scrollováním či filtrem — Facebook dotazy cachuje).
3. Scrolluj `await fbSlice(8)` (≈ 30 s na volání, **nikdy delší smyčka**), opakuj, dokud `oldest` není
   před 1. dnem nejstaršího potřebného měsíce (u účtu bez filtru Rok/Měsíc stačí scrollovat; u stránek
   s filtrem lze použít Filtry → Rok → Měsíc → Hotovo, ale nehledej souřadnice předem, dělej screenshot).
   **Skupina** (`lide-pro-pecky`) filtr nemá — jen scroll.
4. `fbBuild('yyyy-mm')` pro každý potřebný měsíc → `window.__M[ym]`; počet zkontroluj s existujícím
   souborem (nesmí být menší, než už je zapsáno).
5. Čti po kouscích `fbRead(ym, 0)`, `fbRead(ym, 900)`, … (7 kousků v jedné `browser_batch`).
   Při zápisu vrať `‹Q›→?`, `‹E›→=`, `‹A›→&`.
6. Zapiš/sluč `<id>/yyyy-mm.json` (hlavička jako u ostatních souborů téhož účtu: `source`, `source_url`,
   `month`, `collected`, `method`, `counts_as_of`, `posts` od nejnovějšího). Při slučování podle `id`:
   přepiš jen `reactions`/`comments`/`shares` (a změněný `text`), **existující `popis` neměň**.
7. **Ke každému novému příspěvku doplň `popis`.**

##### Pravidla pro `popis`

- Jedna věta, věcně, česky, bez „my/máme/jsme/naše“ a interního slangu (viz Copywriting v `CLAUDE.md`).
- Politicky neutrální: popiš, co příspěvek je („Poděkování voličům…“, „Pozvánka na…“), bez hodnocení.
- Bez jmen soukromých osob a telefonů; veřejné funkce, kandidáti a názvy uskupení smí být.
- V českých uvozovkách „ “ — **ASCII `"` v `popis` rozbije JSON**; v `text` escapuj `\"`.
- Bez textu: „Foto (bez textu)“.
- **Sdílení**: jen názvy veřejných subjektů (`ZDROJE` v `uskupeni.py`: nový veřejný zdroj tam doplň);
  soukromé profily se nejmenují — „Sdílený příspěvek jiného profilu“.

##### Kontrola souboru

Platný JSON, počet = počet z `fbBuild`, unikátní `id`, `published` začíná měsícem souboru. Pak další účet.

#### 3. Přegenerování stránky

1. `python3 o-webu/facebook-monitoring/summary.py` (přepočítá `summary` ve všech JSON).
2. `python3 o-webu/facebook-monitoring/uskupeni.py` (vygeneruje `content/fbuskupeni.html`).
3. Aktualizuj ve `SOURCES` počty sledujících (`followers`), pokud se u účtu změnily — zjisti je na profilu
   (u sekce O webu → Sociální sítě je pravidelně kontroluje skill `DoPecek-socialni-site-check`).
4. Přepiš `lastmod` v `EXTRA_PAGES['fbuskupeni']` ve `scripts/build.py` na dnešek.
5. `python3 scripts/build.py` — musí skončit „Vše OK“.
6. Aktualizuj v `o-webu/facebook-monitoring/README.md` tabulku „Příspěvků (k <datum>)“ a v `README.md` →
   „Stav sekcí“ řádek O webu (datum kontroly vždy, změna + „Co naposledy“ jen při reálné změně).
7. Zkontroluj stránku v prohlížeči (skill `DoPecek-dev-server`): graf, karty uskupení, filtr, rozbalení
   měsíců. Zavři záložku Chrome, kterou běh otevřel.

#### 4. Kandidáti do jiných sekcí

Nic nepromítat samovolně. Vypiš nové příspěvky, které se týkají: akce/pozvánka/plakát → Kalendář
(skill `DoPecek-kalendar-plakat`), volební program/kandidátky → Volby, stavba tělocvičny → Tělocvična,
pozemky, zakázky, jednání → Jednání, osoby a funkce → Lidé. Odstávky a havárie vody (porucha, uzavření
vody, přerušení dodávky) se bez dotazu zapíší do `voda/havarie-odstavky-vody.json` (struktura v jeho
`meta.pole`; opakovaná oznámení sloučit, zapisovat jen to, co příspěvek uvádí). Ostatní kandidáty
v ručním běhu na konci nabídni a zeptej se, co s nimi; v automatickém běhu jen vypiš s odkazem (`url`).

#### 5. Commit

Commitni jen změny tohoto běhu (skill `DoPecek-commit`): `content/fbuskupeni.html`, vygenerované
`index.html`, `README.md`, `o-webu/facebook-monitoring/README.md`, `uskupeni.py`, `scripts/build.py`.
Soubory `*.json` s daty se nikdy necommitují (`.gitignore`). Push jen na výslovnou žádost
(`CLAUDE.md` → Git / GitHub). Nezměnilo-li se nic, necommituj.

#### Shrnutí

U každého dotčeného souboru jednou větou co a proč; po účtech: stažené měsíce a počty nových
příspěvků nebo výslovně „zkontrolováno, beze změny“; kandidáti pro jiné sekce (nebo „žádní“);
výsledek commitu.
