---
name: DoPecek-flashnews
description: Navrhnout, jak přestavět blok „Nově na webu“ (flashnews) na homepage, na základě changelogu (README.md → „Stav sekcí“). Výstupem je vždy jen doporučení, nic se nezapisuje. Použij při požadavku „flashnews“, „nově na webu“, „co dát do novinek na Domů“, „aktualizuj flashnews“.
---

# Doporučení pro blok „Nově na webu“ (flashnews)

**Výstup je vždy jen doporučení.** Skill nesahá do `domu/flashnews.json`
ani do `scripts/build.py`, nespouští build, nic necommituje. Změnu provede
až uživatel po schválení (zápis do JSON + `python3 scripts/build.py`).

## Podklady
1. **Changelog** = tabulka `README.md` → „Stav sekcí“ (stejná data jako
   `/o-webu/changelog.html`). Číst sloupce „Změna“ a „Co naposledy“.
2. Aktuální stav bloku: `domu/flashnews.json`
   (`[{"emoji", "text" (3–4 slova), "url"}]`, pořadí = pořadí střídání;
   banner vykresluje `_dash_zmeny()` ve `scripts/build.py`).
3. Dnešní datum (relativní stáří počítat až při čtení, do výstupu psát
   absolutní data).

## Co se NIKDY nedoporučuje
- chatbot (PečkyBot, `/peckybot/`),
- konkrétní zápisy z jednání (nové RM/ZM/komise/výbory, usnesení, jejich
  body; ani odkazy na `/jednani/#id`),
- denní menu restaurací (`/naobed/`) — ani stávající položku nenechávat,
- vydání Pečeckých novin (nové číslo, archiv).

Existuje-li taková položka ve stávajícím bloku, doporučit její **odebrání**.
Obecnou stránku sekce (např. `/jednani/youtube.html`, `/kalendar/`,
`/telocvicna/`) doporučit lze, jen ne jako odkaz na konkrétní zápis či číslo.

## Postup
1. Načíst changelog a vybrat řádky se „Změna“ za posledních ~14 dní
   (u nic nenaznačujících případů do 30 dní).
2. Z „Co naposledy“ vybrat věci, které čtenář **vidí a může otevřít**:
   nová stránka nebo podstránka, nový blok, graf, tabulka, nový zdroj dat.
   Neodvozovat z čistě datových aktualizací (počty sledujících, nová
   kontrola beze změny, refactory).
3. Vyřadit vše ze seznamu výše.
4. Každé položce určit `emoji`, `text` (3–4 slova, bez „my“, konkrétně),
   `url` (nejužší stránka, kde novinku čtenář uvidí; ověřit, že existuje).
5. Porovnat se stávajícím blokem: co **přidat**, co **odebrat**
   (zastaralé, duplicitní, stálé odkazy, zakázané typy), co **přejmenovat**,
   v jakém **pořadí**.
6. Držet 6–7 položek, nejčerstvější první; překrývající se odkazy sloučit.

## Formát výstupu
- Tabulka navrhovaného bloku: pořadí | emoji | text | url | důvod
  (sekce a datum změny z changelogu).
- Odrážky „Přidat / Odebrat / Změnit“ vůči stávajícímu stavu, u odebraných
  jednou větou proč.
- Na konci jedna věta: „Chceš, abych to zapsal do `domu/flashnews.json`
  a spustil build?“
