---
name: DoPecek-kalendar-plakat
description: Rozpoznat akce z plakátu nebo pozvánky (obrázek, soubor, odkaz na příspěvek či web) a zapsat je do kalendáře webu pecky.online i s pořadatelem a zdrojem. Použij, když uživatel předhodí plakát, program KD Pečky, pozvánku spolku nebo knihovny, nebo požádá o aktualizaci akcí v sekci Kalendář.
---

# Zápis akcí z plakátu do kalendáře

Tenhle skill je jen spouštěč. Celý postup (jak plakát přečíst, jak akce
roztřídit, co vynechat, jak je zapsat a co pak spustit) žije
v `kalendar/automation-plakat-akce.md` — **řiď se přesně jím,
nevymýšlet vlastní zkrácenou verzi ani ho sem duplikovat.**

## Postup

0. Ulož před první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti `kalendar/automation-plakat-akce.md` celý, včetně
   `kalendar/README.md` → „Kulturní a společenské akce — aktivní"
   (datový model a pravidla zdroje).
2. Postupuj podle kroků 1–8 tam popsaných. **Krok 1b (srovnání
   `pecky.cz/default/events` s `akce.json`) je povinný při každém běhu**,
   i když plakát nebo sociální síť zmiňuje jen jednu akci.
3. Zapiš rovnou — mezikrok s odsouhlasením seznamu se nedělá. Jistotu
   místo toho zajišťuje krok 2 postupu (přepis po výřezech `zoom`, ne
   z celostránkového screenshotu) a krok 5 (porovnání s tím, co už
   v `akce.json` je).
4. Běh vždy ukonči výpisem provedených změn podle kroku 8 — u každého
   dotčeného souboru jednou větou, co a proč se změnilo. Nenašel-li
   plakát nic nového, hlas to výslovně jako „zkontrolováno, beze změny".
   Při reálné změně přepiš i řádek Kalendář v tabulce `README.md` →
   „Stav sekcí" a přidej záznam do `HISTORIE.md` (viz `CLAUDE.md` →
   „Konvence"), pokud to krok 8 postupu už sám neudělal.

## Na co si dát pozor

- **Text se přepisuje doslova**, včetně překlepů na plakátu. Oprava
  domyšlením je vymyšlené datum — a to na tenhle web nepatří.
- **Pořadatel a zdroj jsou dvě různé věci.** `organizer` je ten, kdo akci
  pořádá (id v `lide/organizations.json`), `evidence[].source` ten, od koho
  o ní víme (id v `sources.json`). Sokolský turnaj ohlášený facebookem
  města má pořadatele Sokol a zdroj město.
- **Tatáž akce ze dvou zdrojů je jeden záznam** s dvěma doklady
  v `evidence`, ne dva záznamy.
- **Jednání rady a zastupitelstva se do `akce.json` nezapisují**, i když
  je program kulturního domu uvádí. Kalendář je má z archivu Jednání.
- **`id` už zapsané akce se nikdy nemění** — drží `UID` v `kalendar.ics`.
- **Program bývá ve dvou plakátech.** Po zpracování prvního zkontroluj,
  jestli na profilu není pokračování.

## Poznámka k prostředí

Odkaz na facebookový příspěvek potřebuje `claude-in-chrome` (plakát je
obrázek, `WebFetch` z něj nic nevytáhne). Automatizovaná cloudová
kontrola ho k dispozici nemá — tam skill zpracuje jen plakát přiložený
jako soubor a chybějící zdroj nahlásí, místo aby si obsah domyslel.
