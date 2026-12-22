---
name: DoPecek-smlouvy-check
description: Zkontrolovat na Hlídači státu, jestli přibyly nové smlouvy města Pečky (IČO 00239607), a promítnout je do archivu. Použij při požadavku zkontrolovat/aktualizovat sekci Smlouvy, nebo v rámci pravidelné kontroly zdrojů webu.
---

# Kontrola nových smluv

Tenhle skill je jen spouštěč. Celý podrobný postup (dotazy na konektor
Hlídače státu za skupinu i za samotný úřad, porovnání s tabulkami,
přepočet souhrnných čísel, co dělat při úbytku záznamů) žije
v `smlouvy/README.md` — **řiď se přesně jím, nevymýšlet vlastní
zkrácenou verzi ani ho sem duplikovat** (kopie kroků tady už jednou
zastarala: chyběl v ní dotaz za samotný úřad).

## Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti v `smlouvy/README.md` sekci „Pracovní postup: týdenní
   kontrola" celou, včetně odstavce „Pozor na úbytek".
2. Postupuj přesně podle všech kroků tam popsaných.
3. Běh ukonči podle „Závěr běhu" níže.

## Na co si dát pozor

- **Klesne-li počet smluv proti minulému běhu, čísla nepřepisuj
  naslepo** — pokles nahlas uživateli a nech ho rozhodnout. Detail
  a precedens jsou v README.

## Poznámka k prostředí

Potřebuje konektor Hlídače státu (MCP). Není-li připojený, kontrolu
přeskoč a napiš to do shrnutí — nezkoušej ho obcházet jinak (webové
vyhledávání Hlídače dává jiný tvar dat a čísla by nebyla srovnatelná).

## Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu), přepsaný řádek Smlouvy v tabulce `README.md` →
„Stav sekcí" (datum kontroly vždy, datum změny a „Co naposledy" jen při
reálné změně), záznam v `HISTORIE.md` a u zdroje v `sources.json`, a výpis
změn po souborech. „Zkontrolováno, beze změny" je platný výsledek —
nikdy o sekci nemlčet.
