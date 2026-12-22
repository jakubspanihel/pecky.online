---
name: DoPecek-jednani-check
description: Zkontrolovat, jestli na mesto-pecky.usneseni.cz přibylo nové jednání (rada/zastupitelstvo), nebo se u existujícího doplnil zápis/usnesení oproti stavu jen s Pozvánkou. Použij při požadavku zkontrolovat/aktualizovat sekci Jednání, nebo v rámci pravidelné (týdenní) kontroly zdrojů webu.
---

# Kontrola nových jednání (sekce Jednání)

Tenhle skill je jen spouštěč. Celý podrobný, ověřený postup žije
v `jednani/automation-kontrola-usneseni-cz.md` — **řiď se přesně jím,
nevymýšlet vlastní zkrácenou verzi ani ho sem duplikovat** (jinak
vzniknou dva rozjeté zdroje pravdy — výčet kroků, který tu dřív byl,
už jednou zastaral).

## Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti celý `jednani/automation-kontrola-usneseni-cz.md` (ne jen
   první krok/nadpis) — postup průběžně přibývá o další kroky.
2. Proveď všechny kroky v pořadí, v jakém tam jsou. Zvlášť hlídej
   **každý krok označený jako povinný „při každém běhu"** (nadpis nebo
   text „dělat při KAŽDÉM běhu", „POVINNÉ") — ty se dělají i tehdy, když
   žádné nové jednání nepřibylo. Nevyber si podmnožinu podle paměti;
   projdi nadpisy dokumentu a odškrtej si je.
3. Kroky, které promítají jednání do jiných sekcí (Tělocvična, Pozemky,
   Prostory, Kalendář, Docházka…), patří do tohoto běhu — samostatný
   `DoPecek-telocvicna-check` se v týdenní kontrole zvlášť
   nespouští.
4. Pro každé nově přidané (nebo o zápis doplněné) jednání vypracuj
   shrnutí podle `jednani/INSTRUKCE-shrnuti-schuzky.md` (krok 8f
   dokumentu), ulož ho do nového souboru `jednani/shrnuti/{datum}-{typ}.md`
   a připoj ho k výpisu změn.
5. Běh ukonči podle „Závěr běhu" níže.

## Přepisy záznamů z YouTube

Při každé kontrole YouTube (kroky 6 a 7 dokumentu) stáhni i nové přepisy
zastupitelstva podle kroku 7b: `python3 jednani/scripts/youtube-prepisy.py`.
Skript nové přepisy rovnou i opraví; u nich podle kroku 7b zkontroluj opravy
jmen a do výpisu uveď počet změn a míst k ověření.
Platí i tehdy, když nové jednání nepřibylo.

## Poznámka k prostředí

usneseni.cz (Cloudflare) i YouTube potřebují `claude-in-chrome`
(skutečné Chrome s připojeným rozšířením) — `WebFetch` a izolovaný
in-app prohlížeč tam nefungují. Není-li rozšíření připojené nebo
nereaguje, nebo narazíš-li na captchu či jinou výzvu k ověření, krok
okamžitě ukonči (neopakuj ho) a do shrnutí napiš, že je potřeba ho
spustit ručně z lokální relace s Chrome.

## Závěr běhu

Ukonči podle posledního kroku dokumentu (výpis změn po souborech, vč.
řádku Tělocvična i při nulovém nálezu) a podle `CLAUDE.md` →
„Konvence": přepsané řádky dotčených sekcí v tabulce `README.md` →
„Stav sekcí" (Jednání, a podle nálezu i Tělocvična/Pozemky/Prostory/Kalendář),
záznam v `HISTORIE.md`, `sources.json`. „Zkontrolováno, beze změny" je platný
výsledek u každé zkontrolované věci — nikdy nemlčet.

## Související postupy

- Katastr/pozemky: `jednani/automation-katastr-parcely.md`
- Tělocvična (bod jednání k dostavbě): `telocvicna/README.md` →
  „Pracovní postup: týdenní kontrola"
- Prostory (pronájmy a výpůjčky): `prostory/README.md` → „Postup při nové
  kontrole“, skill `DoPecek-prostory-check`
- Docházka: `jednani/INSTRUKCE-absence.md`
- Shrnutí jednání: `jednani/INSTRUKCE-shrnuti-schuzky.md`
