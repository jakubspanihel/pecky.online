---
name: DoPecek-vybory-check
description: Zkontrolovat, jestli na pecky.cz přibyl nový zápis z jednání finančního nebo kontrolního výboru zastupitelstva (nebo se změnilo složení výborů), a promítnout ho do sekce Jednání, Lidí, případně Tělocvičny a Pozemků. Použij při požadavku zkontrolovat/aktualizovat výbory nebo jejich zápisy, nebo v rámci pravidelné (týdenní) kontroly zdrojů webu.
---

# Kontrola zápisů výborů zastupitelstva

Tenhle skill je jen spouštěč. Celý postup žije v `jednani/README.md` —
**řiď se přesně jím, nevymýšlet vlastní zkrácenou verzi ani ho sem
duplikovat.**

## Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti v `jednani/README.md` sekce „Jednání výborů ZM (`vybory.json`)“
   a „Kontrola nových zápisů výborů“ celé.
2. Spusť `python3 jednani/scripts/vybory-check.py` a postupuj podle kroků
   v README. Datum zápisu vždy ověř proti textu, nevěř názvu souboru.
3. Nový zápis vytěž celý (účast všech členů, program, usnesení doslova
   i s hlasováním) — nevymýšlet, co v zápisu není; mezery a rozpory patří
   do `extraction.note` nebo `note` u usnesení.
4. Nenajde-li skript nic nového a složení sedí s Lidmi, je to platný
   výsledek.

## Shrnutí nových jednání

Pro každé nově přidané jednání vypracuj shrnutí podle
`jednani/INSTRUKCE-shrnuti-schuzky.md` (Nejdůležitější témata +
Shrnutí), ulož ho do nového souboru `jednani/shrnuti/{datum}-{typ}.md`
a připoj ho k výpisu běhu.

## Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu), řádek Jednání v `README.md` → „Stav sekcí"
(při změně), a výpis změn po souborech s vlastním řádkem „Jednání —
výbory". „Zkontrolováno, beze změny" je platný výsledek — nikdy o tom
nemlčet.
