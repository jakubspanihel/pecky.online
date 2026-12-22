---
name: DoPecek-facebook-uskupeni
description: Zkontrolovat a aktualizovat stránku Politická uskupení Peček na Facebooku (/o-webu/facebook-monitoring/uskupeni/) — stáhnout nové příspěvky ze 6 účtů uskupení (NAŠE PEČKY, Pečky NEXT, ODS a nezávislí, Pečky Pečákům, Pečky srdcem, skupina Lidé pro Pečky), doplnit popisy, přegenerovat stránku a vypsat kandidáty pro jiné sekce. Použij při požadavku zkontrolovat/aktualizovat Facebook uskupení, monitoring uskupení, nebo před volbami a po nich.
---

# Monitoring Facebooku politických uskupení

Referenční dokument: `o-webu/facebook-monitoring/README.md`, sekce „Politická uskupení Peček na
Facebooku“ (**přečti jako první**; formát JSON a pole jsou výš v témže souboru). Generátor stránky je
`o-webu/facebook-monitoring/uskupeni.py` (seznam účtů, barvy a počty sledujících v konstantě `SOURCES`).
Pomocný kód pro Chrome sdílí skill `DoPecek-facebook-monitoring`:
`_claude_skills/DoPecek-facebook-monitoring/capture.js` (`fbSlice`, `fbBuild`, `fbRead`).

## Prostředí

Potřebuje `claude-in-chrome` (skutečné Chrome s přihlášeným Facebookem), ne in-app prohlížeč.
**Na začátku běhu upozorni, že záložka Chrome se skupinou Claude musí být po celou dobu v popředí**
(skrytá záložka nenačítá další příspěvky). Nejde-li Chrome připojit, skonči: nic neměň a napiš, že je
potřeba běh spustit z lokální relace s Chrome.

Před první změnou ulož výchozí stav repa (skill `DoPecek-commit`, `snapshot.py save`).

## 1. Co stáhnout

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

## 2. Stažení účtu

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

### Pravidla pro `popis`

- Jedna věta, věcně, česky, bez „my/máme/jsme/naše“ a interního slangu (viz Copywriting v `CLAUDE.md`).
- Politicky neutrální: popiš, co příspěvek je („Poděkování voličům…“, „Pozvánka na…“), bez hodnocení.
- Bez jmen soukromých osob a telefonů; veřejné funkce, kandidáti a názvy uskupení smí být.
- V českých uvozovkách „ “ — **ASCII `"` v `popis` rozbije JSON**; v `text` escapuj `\"`.
- Bez textu: „Foto (bez textu)“.
- **Sdílení**: jen názvy veřejných subjektů (`ZDROJE` v `uskupeni.py`: nový veřejný zdroj tam doplň);
  soukromé profily se nejmenují — „Sdílený příspěvek jiného profilu“.

### Kontrola souboru

Platný JSON, počet = počet z `fbBuild`, unikátní `id`, `published` začíná měsícem souboru. Pak další účet.

## 3. Přegenerování stránky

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

## 4. Kandidáti do jiných sekcí

Nic nepromítat samovolně. Vypiš nové příspěvky, které se týkají: akce/pozvánka/plakát → Kalendář
(skill `DoPecek-kalendar-plakat`), volební program/kandidátky → Volby, stavba tělocvičny → Tělocvična,
pozemky, zakázky, jednání → Jednání, osoby a funkce → Lidé. Odstávky a havárie vody (porucha, uzavření
vody, přerušení dodávky) se bez dotazu zapíší do `voda/havarie-odstavky-vody.json` (struktura v jeho
`meta.pole`; opakovaná oznámení sloučit, zapisovat jen to, co příspěvek uvádí). Ostatní kandidáty
v ručním běhu na konci nabídni a zeptej se, co s nimi; v automatickém běhu jen vypiš s odkazem (`url`).

## 5. Commit

Commitni jen změny tohoto běhu (skill `DoPecek-commit`): `content/fbuskupeni.html`, vygenerované
`index.html`, `README.md`, `o-webu/facebook-monitoring/README.md`, `uskupeni.py`, `scripts/build.py`.
Soubory `*.json` s daty se nikdy necommitují (`.gitignore`). Push jen na výslovnou žádost
(`CLAUDE.md` → Git / GitHub). Nezměnilo-li se nic, necommituj.

## Shrnutí

U každého dotčeného souboru jednou větou co a proč; po účtech: stažené měsíce a počty nových
příspěvků nebo výslovně „zkontrolováno, beze změny“; kandidáti pro jiné sekce (nebo „žádní“);
výsledek commitu.
