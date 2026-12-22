---
name: DoPecek-noviny-check
description: Zkontrolovat, jestli vyšlo nové číslo Pečeckých novin (zpravodaj města Pečky), a doplnit ho do archivu. Použij při požadavku zkontrolovat/aktualizovat sekci Pečecké noviny, nebo v rámci pravidelné kontroly zdrojů webu.
---

# Kontrola nových vydání Pečeckých novin

Tenhle skill je jen spouštěč. Celý podrobný postup (kde hledat nové
číslo, v jakém pořadí zkoušet zdroje, jak ho ověřit a zapsat do
archivu) žije v `noviny/README.md` — **řiď se přesně jím, nevymýšlet
vlastní zkrácenou verzi ani ho sem duplikovat.**

## Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti v `noviny/README.md` sekci „Měsíční kontrola nových vydání"
   celou, včetně podsekce „Po nalezení nového čísla".
2. Postupuj přesně podle kroků tam popsaných — zdroje se zkoušejí
   v uvedeném pořadí a další přichází na řadu, teprve když předchozí
   selže. Prázdná/obecná stránka z bot ochrany znamená „zdroj teď
   nedostupný", ne „nové číslo neexistuje".
3. Najdeš-li nové vydání, dokonči celý postup „Po nalezení nového čísla"
   — nezastavuj se u pouhého zjištění, že něco vyšlo.
   Součástí je kontrola tiráže: jména v „Redakce:" a „Redakční rada:"
   porovnat s poslední redakcí na `/noviny/redakce.html`. **Liší-li se,
   výslovně to uživateli oznám** (viz krok 9 tam); jinak do výpisu napiš
   „tiráž: beze změny".
   Součástí je i krok 10 tam: **projít všechny strany nového čísla
   okem (110–150 DPI) a najít plakáty a propozice včetně těch, které
   zabírají jen část stránky**, a zapsat je do kalendáře. Do výpisu
   seznam nálezů po stranách.
4. Nenajde-li nic žádný ze zdrojů, je to platný výsledek, ne důvod si
   datum vymyslet.
5. Běh ukonči podle „Závěr běhu" níže.

## Poznámka k prostředí

Jeden z kroků (druhý pokus o archivní rozcestník na pecky.cz) potřebuje
`claude-in-chrome` — skutečné Chrome s **připojeným** rozšířením. Není
k dispozici automaticky ani v lokální relaci: když rozšíření není
připojené nebo nereaguje, tenhle krok přeskoč a pokračuj dalším zdrojem
podle README (stejně jako cloudová kontrola, která `claude-in-chrome`
nemá vůbec). Do shrnutí napiš, které zdroje se zkusily a které
přeskočily.

## Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu; při novém vydání je build povinný — přepíše počet
vydání a obálku v banneru Pečeckých novin na Domů), přepsaný řádek Pečecké noviny v tabulce
`README.md` → „Stav sekcí" (datum kontroly vždy, datum změny a „Co
naposledy" jen při novém vydání), záznam v `HISTORIE.md`, a výpis změn po
souborech. „Zkontrolováno, beze změny" je platný výsledek — nikdy
o sekci nemlčet.
