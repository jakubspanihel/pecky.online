---
name: DoPecek-nove-akce-check
description: Projít všechny sociální účty ze seznamu v sekci O webu (události, příspěvky, fotky), Aktuality města na pecky.cz a rezervační kalendář sportovní haly a najít nové budoucí akce pro Kalendář a změny provozu (sběrný dvůr, svoz, sirény). Použij při požadavku najít nové akce na sociálních sítích, aktualizovat Kalendář ze sociálních sítí, nebo v rámci denního běhu po kontrole počtů sledujících.
---

# Nové akce ze sociálních sítí

Tenhle skill je jen spouštěč. Celý postup (které účty, co se čte a v jakém
pořadí, jak se pozná akce, jak se zapisuje, co znamená „úplný běh“) žije
v `kalendar/automation-nove-akce.md` — **řiď se přesně jím, nevymýšlet
vlastní zkrácenou verzi ani ho sem duplikovat.**

## Postup

0. Ulož před první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti `kalendar/automation-nove-akce.md` celý.
2. Postupuj podle jeho kroků. Seznam účtů ber z aktuálního
   `content/owebu.html`, ne z paměti. Zápis nalezených akcí dělej podle
   `kalendar/automation-plakat-akce.md` (skill `DoPecek-kalendar-plakat`).
   Součástí běhu jsou i **Aktuality města** (`pecky.cz`, krok 5b dokumentu:
   všechny strany stránkování, akce → Kalendář, zpravodaj → Noviny)
   a ve výpisu mají vlastní řádek „Aktuality města“.
3. **Úplnost má přednost před rychlostí.** Stav průchodu drží
   `kalendar/nove-akce-stav.json` (lhůty podle `tier`, `photo_marker` u
   fotek); postup viz dokument. Nejdřív projít všechny zdroje po lhůtě od
   nejstarších, teprve pak build a commit. Nestihneš-li to, běh označ
   „NEÚPLNÉ“ a vypiš zdroje po lhůtě — příští běh začne od nejstarších ve
   stavovém souboru. Nikdy nehlas „žádné nalezeny“ bez dodatku „(projito N
   z M)“. Stavový soubor commituj spolu se záznamem do `HISTORIE.md`.
   **Neúplný běh se opakuje:** po „NEÚPLNÉ“ spustit další průchod od
   nejstarších zdrojů a pokračovat, dokud běh není úplný (viz „Úplnost běhu“
   v dokumentu); trvale nenačitatelné zdroje jsou mezery, ne důvod k
   nekonečnému opakování.
3b. **Kalendář sportovní haly (ParkHala)** — součást každého běhu.
   Postup je v `kalendar/README.md` → „Rezervace sportovní haly“
   (zdroj, čtení po týdnech v `claude-in-chrome`, stav podle barvy,
   kategorie, duplicity); přečti ho celý. Navíc platí:
   - Čti od týdne, do kterého spadá `meta.updated` v
     `kalendar/sportovni-hala.json`, ale nejpozději od aktuálního týdne.
     Starší záznamy neměň.
   - **Hala se drží 3 měsíce dopředu od dne běhu** (rozhodnutí uživatele
     2. 12. 2026). Čti týdny až do data „dnes + 3 měsíce“, `meta.to` nastav
     na poslední den toho období (např. běh 2. 12. → 2. 3., den běhu
     3. 1. → 3. 4.; dosud zapsáno do 31. 3. 2027) a rezervace za tímto datem
     nezapisuj. Rozsah `meta.to` se tedy posouvá s každým během sám,
     není třeba se ptát.
   - Jména soukromých osob v názvech vynechej („Nohejbal - p. Martinec“
     → „Nohejbal“, volejbal vedený pod jménem → „Volejbal“,
     „AFK Pečky - Buřič“ → „AFK Pečky“). Dřív než porovnáš nový stav se
     souborem, uprav názvy takhle, jinak vyjdou falešné změny.
   - U beze změny převzaté rezervace ponech její `category` a `organizer`.
   - Je-li ve stažených týdnech výrazně méně rezervací než v souboru
     (prázdné nebo nenačtené týdny), nic nepřepisuj a nahlas to.
   - Po stažení nastav `meta.updated` a `meta.evidence.retrieved` na
     datum běhu, i když se rezervace nezměnily. Změnily-li se, spusť
     `python3 kalendar/scripts/update-kalendar.py` (synchronizuje i
     Google Kalendář).
   - Ve výpisu má hala vlastní řádek „Sportovní hala“: nové, zmizelé a
     nově potvrzené rezervace, nebo „zkontrolováno, beze změny“, nebo
     „přeskočeno: <důvod>“. Bez tohohle řádku není běh úplný.
4. Běh ukonči podle části „Výpis na konci běhu“ dokumentu: záznam „Nové
   akce ze sociálních sítí“ do `HISTORIE.md` (vždy), build, commit jen
   vlastních změn (`DoPecek-commit`) a push podle `CLAUDE.md`.

## Poznámka k prostředí

Facebook i Instagram potřebují `claude-in-chrome` (skutečné přihlášené
Chrome). Není-li rozšíření připojené, běh přeskoč, nic neměň a napiš, že je
potřeba ho spustit ručně z lokální relace s Chrome. Kontrola počtů
sledujících (`DoPecek-socialni-site-check`) běží odděleně a ve stejném
Chrome — oba běhy se nesmí překrývat.
