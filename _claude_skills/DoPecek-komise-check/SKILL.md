---
name: DoPecek-komise-check
description: Zkontrolovat, jestli na pecky.cz přibyl nový zápis z jednání komise rady města (sportovní, kulturní, stavebně-dopravní) nebo Sboru pro občanské záležitosti nebo školské rady ZŠ nebo pracovní skupiny pro oslavy 100 let povýšení Peček, a promítnout ho do sekce Jednání, případně Lidí a Tělocvičny. Použij při požadavku zkontrolovat/aktualizovat komise nebo jejich zápisy, nebo v rámci pravidelné (týdenní) kontroly zdrojů webu.
---

# Kontrola zápisů komisí rady města

Tenhle skill je jen spouštěč. Celý postup žije v `jednani/README.md` →
„Zápisy komisí RM“, „Jednání komisí RM (`komise.json`)“ a „Kontrola
nových zápisů komisí“ — **řiď se přesně jím, nevymýšlet vlastní zkrácenou
verzi ani ho sem duplikovat.**

## Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti v `jednani/README.md` tři výše jmenované sekce celé.
2. Spusť `python3 jednani/scripts/komise-check.py` **a** `python3
   jednani/scripts/skolska-rada-check.py` (školská rada ZŠ Pečky — web školy, ne
   pecky.cz; sekce „Školská rada“ v README) a postupuj podle kroků v README. Datum
   zápisu vždy ověř proti textu, nevěř názvu souboru.
3. Nový zápis vytěž celý (účast, program, usnesení a doporučení doslova,
   věcné shrnutí) — nevymýšlet, co v zápisu není; mezery a rozpory patří
   do `extraction.note`.
4. Rozsah: obě volební období (2018–2022 i 2022–2026). Sociální komise
   zápisy nezveřejňuje a Sbor pro občanské záležitosti má jediný (2018) —
   skript hlídá, kdyby přibyl další.
5. Nenajde-li skript nic nového a složení sedí s Lidmi, je to platný
   výsledek.

## Kalendář

Každé nově vytěžené jednání komise, pracovní skupiny, Sboru nebo školské rady musí skončit v Kalendáři jako
událost: po zápisu do `komise.json` / `skolska-rada.json` spusť
`python3 kalendar/scripts/update-kalendar.py` (generátor sám synchronizuje veřejný Google Kalendář — viz paměť
„Google Kalendář sync vždy“; velký sync trvá, pouštěj na pozadí). Do shrnutí patří řádek „Kalendář“ s počtem
nově přidaných událostí a případné hlášky „SYNCHRONIZACE PŘESKOČENA/SELHALA“.

## Shrnutí nových jednání

Pro každé nově přidané jednání vypracuj shrnutí podle
`jednani/INSTRUKCE-shrnuti-schuzky.md` (Nejdůležitější témata +
Shrnutí), ulož ho do nového souboru `jednani/shrnuti/{datum}-{typ}.md`
a připoj ho k výpisu běhu.

## Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu), řádek Jednání v `README.md` → „Stav sekcí"
(při změně), a výpis změn po souborech s vlastním řádkem „Jednání —
komise". „Zkontrolováno, beze změny" je platný výsledek — nikdy o tom
nemlčet.
