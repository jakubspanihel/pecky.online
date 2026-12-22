---
name: DoPecek-facebook-monitoring
description: Stáhnout z Facebooku profilu Města Pečky (facebook.com/mestopecky) příspěvky za nové měsíce a aktuální měsíc k dnešnímu datu, doplnit k nim krátké popisy, přegenerovat stránku Monitoring (/o-webu/facebook-monitoring/facebook-mestopecky/) a vypsat kandidáty pro jiné sekce. Použij při požadavku stáhnout/aktualizovat monitoring Facebooku, přidat měsíc do Monitoringu, nebo v rámci týdenní kontroly (DoPecek-update).
---

# Monitoring Facebooku města Pečky

Referenční dokument je `o-webu/facebook-monitoring/README.md` (formát JSON, pole,
rozložení stránky, postup, pravidla) — **přečti ho jako první**. Generátor stránky je
`o-webu/facebook-monitoring/summary.py`. Pomocný kód pro Chrome je
`_claude_skills/DoPecek-facebook-monitoring/capture.js`.

## Prostředí

Potřebuje `claude-in-chrome` (skutečné Chrome s přihlášeným Facebookem), ne in-app prohlížeč.
**Na začátku běhu upozorni, že záložka Chrome se skupinou Claude musí být po celou dobu v popředí**
(skrytá záložka nenačítá další příspěvky). Nejde-li Chrome připojit, skonči: nic neměň, do shrnutí
napiš, že je potřeba běh spustit ručně z lokální relace s Chrome.

Před první změnou ulož výchozí stav repa (skill `DoPecek-commit`, `snapshot.py save`).

## 1. Které měsíce stáhnout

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

## 2. Stažení měsíce (po jednom, od nejstaršího chybějícího)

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

### Pravidla pro `popis`

- Jedna věta, věcně, česky, bez „my/máme/jsme/naše“ a interního slangu (viz Copywriting v `CLAUDE.md`).
- Bez jmen soukromých osob a telefonů z původního textu; veřejné funkce a názvy akcí smí být.
- V českých uvozovkách „ “ — **ASCII `"` v `popis` rozbije JSON**; v `text` escapuj `\"`.
- Bez textu: „Foto (bez textu)“; sdílení: „Sdílený příspěvek profilu <page>“ (u sdílení `text` bez
  vlastního znění zůstává `null`).
- Odstávky vody/elektřiny se nezpracovávají jako kandidáti, popis ale dostanou jako ostatní.

### Kontrola souboru

Po zápisu ověř: platný JSON, počet příspěvků = počet z `fbBuild`, unikátní `id`, všechna `published`
začínají měsícem souboru. Pak teprve další měsíc.

## 3. Přegenerování stránky

1. `python3 o-webu/facebook-monitoring/summary.py` — přepočítá `summary` ve všech JSON a vygeneruje
   `content/fbmonitoring.html`.
2. Přepiš `lastmod` v `EXTRA_PAGES['fbmonitoring']` ve `scripts/build.py` na dnešní datum.
3. `python3 scripts/build.py` — musí skončit „Vše OK“.
4. Aktualizuj počty (měsíce, příspěvky) v `README.md` → řádek O webu ve „Stav sekcí“ (datum kontroly
   i změny, jedna věta „Co naposledy“) a v tabulce zdrojů v `o-webu/facebook-monitoring/README.md`
   (rozsah měsíců). Po novém měsíci zkontroluj ručně psané věty v sekci Analýza
   (`o-webu/facebook-monitoring/analyza.py`) — počty se počítají samy, vyprávění ne.
5. Zavři záložku Chrome, kterou běh otevřel.

## 4. Kandidáti do jiných sekcí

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

## 5. Commit a push

Commitni jen změny tohoto běhu (skill `DoPecek-commit`): `content/fbmonitoring.html`, vygenerované
`index.html` Monitoringu a O webu, `README.md`, `o-webu/facebook-monitoring/README.md`, `scripts/build.py`
(lastmod), případně `analyza.py`. Soubory `*.json` s daty se nikdy necommitují (jsou v `.gitignore`).
Push jen v automatickém běhu a na výslovnou žádost v ručním — podle `CLAUDE.md` → Git / GitHub.
Nezměnilo-li se nic (žádný nový měsíc), necommituj a nepushuj.

## Shrnutí

U každého dotčeného souboru jednou větou co a proč; stažené měsíce s počty příspěvků; kandidáti pro
jiné sekce (nebo výslovně „žádní“); výsledek commitu/pushe (hash, nebo důvod, proč neproběhl).
