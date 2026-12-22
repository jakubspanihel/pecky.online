---
name: DoPecek-zakazky-check
description: Zkontrolovat, jestli na Hlídači veřejných zakázek přibyly nové nebo změněné zakázky města Pečky (IČO 00239607), a promítnout je do archivu. Použij při požadavku zkontrolovat/aktualizovat sekci Zakázky, nebo v rámci pravidelné kontroly zdrojů webu.
---

# Kontrola nových zakázek

Tenhle skill je jen spouštěč. Celý podrobný postup (diff proti
kontrolnímu snímku ID `zakazky/pecky-zakazky-ids.json`, co do snímku
patří a co na web, doplnění detailů) žije v `zakazky/README.md` —
**řiď se přesně jím, nevymýšlet vlastní zkrácenou verzi ani ho sem
duplikovat** (kopie kroků tady už jednou zastarala a README odporovala
v tom, jestli se cizí ID zapisují do snímku).

## Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti v `zakazky/README.md` sekci „Pracovní postup: týdenní diff"
   celou **a** sekci „Poznámky a známé mezery" pod ní (fulltextové
   vyhledávání vrací i cizí zadavatele).
2. Postupuj přesně podle všech kroků tam popsaných.
3. Běh ukonči podle „Závěr běhu" níže.

## Poznámka k prostředí

Výpis Hlídače veřejných zakázek je bot-chráněný/JS-vykreslovaný —
potřebuje `claude-in-chrome` (skutečné Chrome s připojeným rozšířením),
`WebFetch` vrací prázdno. Není-li rozšíření připojené nebo nereaguje,
kontrolu přeskoč a napiš do shrnutí, že je potřeba ji spustit ručně
z lokální relace s Chrome — neobcházej to a nic nedopočítávej.

## Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu), přepsaný řádek Zakázky v tabulce `README.md` →
„Stav sekcí" (datum kontroly vždy, datum změny a „Co naposledy" jen při
reálné změně), záznam v `HISTORIE.md` a u zdroje v `sources.json`, a výpis
změn po souborech. „Zkontrolováno, beze změny" je platný výsledek —
nikdy o sekci nemlčet.
