---
name: DoPecek-prostory-check
description: Zkontrolovat a aktualizovat sekci Prostory (/prostory/) — nová usnesení rady k pronájmu a výpůjčce nebytových prostor, záměry z úřední desky, stav prostorů. Použij při požadavku zkontrolovat/aktualizovat sekci Prostory, nebo v rámci pravidelné kontroly zdrojů webu (po kontrole Jednání).
---

# Kontrola sekce Prostory

Tenhle skill je jen spouštěč. Celý podrobný postup (datový tok, pravidla,
hledané výrazy, práce s úřední deskou) žije v `prostory/README.md` —
**řiď se přesně jím, nevymýšlet vlastní zkrácenou verzi ani ho sem
duplikovat.**

## Kdy ho spouštět

- V týdenní kontrole **až po** kontrole Jednání (`DoPecek-jednani-check`),
  protože vychází z nově stažených usnesení v `jednani/pecky-jednani.json`.
  Banner s uzávěrkou záměru se navíc vykresluje jen při běhu generátoru,
  proto ho pouštět i bez nových usnesení.
- Samostatně na požadavek uživatele.

## Postup

0. Ulož před první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti celé `prostory/README.md` — hlavně „Pravidla“ (bez jmen
   fyzických osob, určování `stav`) a „Postup při nové kontrole“.
2. Rozsah: usnesení rady od data v řádku Prostory v tabulce
   `README.md` → „Stav sekcí“; úřední deska podle sekce „Úřední deska“
   v `prostory/README.md`.
2b. Projdi i program nadcházejících jednání (i jen s Pozvánkou) a body
   k prostorům zapiš do `na_programu` — viz `prostory/README.md` → „Datový tok“.
3. Postupuj přesně podle kroků v `prostory/README.md`, tj. úprava
   `prostory/prostory.json`, pak `python3 prostory/update-prostory.py`
   a `python3 scripts/build.py`.
4. Běh ukonči podle „Závěr běhu“ níže.

## Závěr běhu

Podle `CLAUDE.md` → „Konvence“: přepiš řádek Prostory v tabulce
`README.md` → „Stav sekcí“ (datum kontroly vždy, změna a „Co naposledy“
jen při reálné změně) a vypiš změny po souborech. Nenajde-li se nic,
napiš přímo „Prostory: zkontrolováno, beze změny“ (generátor i build se
přesto pustí kvůli bannerům). Commit viz `DoPecek-commit`.
