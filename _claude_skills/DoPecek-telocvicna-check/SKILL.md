---
name: DoPecek-telocvicna-check
description: Zkontrolovat, jestli nejnovější jednání Rady/Zastupitelstva obsahují bod týkající se dostavby učeben a tělocvičny v ZŠ Pečky, a promítnout ho do sekce Tělocvična. Použij při požadavku zkontrolovat/aktualizovat sekci Tělocvična samostatně (bez nové kontroly usneseni.cz).
---

# Kontrola stavby tělocvičny (sekce Tělocvična)

Tenhle skill je jen spouštěč. Celý podrobný postup (co hledat, kam
který typ zjištění zapsat, jak označovat ověřenost) žije
v `telocvicna/README.md` → „Pracovní postup: týdenní kontrola" —
**řiď se přesně jím, nevymýšlet vlastní zkrácenou verzi ani ho sem
duplikovat.**

## Kdy ho (ne)spouštět

- **V týdenní kontrole se nespouští zvlášť.** Tutéž práci dělá krok 9
  kontroly Jednání (`DoPecek-jednani-check` →
  `jednani/automation-kontrola-usneseni-cz.md`), nad právě staženými
  zápisy. Druhý průchod by jen zdvojil práci a riskoval dvojí zápis.
- **Samostatně** ho spusť, když chce uživatel přehodnotit už stažená
  jednání v `jednani/pecky-jednani.json` bez nové kontroly webu (např.
  po úpravě pravidel sekce, nebo když se má projít starší období).

## Postup

0. Ulož před první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti v `telocvicna/README.md` sekci „Pracovní postup: týdenní
   kontrola" celou.
2. Ujasni si rozsah: která jednání se mají projít (bez zadání uživatele
   ta od data v řádku Tělocvična v tabulce `README.md` → „Stav sekcí").
3. Postupuj přesně podle kroků tam popsaných.
4. Běh ukonči podle „Závěr běhu" níže.

## Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence" a kroků 5–7 postupu v
`telocvicna/README.md`: build, záznam v `telocvicna/HISTORIE.md`
a v kořenovém `HISTORIE.md`, přepsaný řádek Tělocvična v tabulce „Stav sekcí" a výpis
změn po souborech. Nenajde-li se nic, napiš přímo „Tělocvična:
zkontrolováno, beze změny" — ten řádek nesmí chybět.
