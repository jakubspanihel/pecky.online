---
name: DoPecek-uredni-deska-check
description: Zkontrolovat úřední desku města Pečky (pecky.cz/office/board), doplnit nové dokumenty do Monitoringu úřední desky (/o-webu/uredni-deska-monitoring/) včetně příloh a promítnout věcně související záměry a oznámení do sekcí Prostory, Pozemky, Jednání a Tělocvična. Použij při požadavku zkontrolovat/aktualizovat úřední desku nebo Monitoring úřední desky, nebo v rámci pravidelné (týdenní) kontroly zdrojů webu.
---

# Kontrola úřední desky

Tenhle skill je jen spouštěč. Datový formát, sběr z pecky.cz, generování
stránky a práce s přílohami žijí v
`o-webu/uredni-deska-monitoring/README.md` — **řiď se přesně jím, nevymýšlet
vlastní zkrácenou verzi ani ho sem duplikovat.**

## Kdy ho spouštět

- V týdenní kontrole (`DoPecek-update`) jako samostatný krok **před**
  krokem Prostory (v kontrole Jednání), protože záměry pronájmu se berou
  z `<rok>.txt`.
- Samostatně na požadavek uživatele.

## Postup

0. Ulož před první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
   Běží-li skill z `DoPecek-update`, už je uložený — nepřepisovat.
1. Přečti celé `o-webu/uredni-deska-monitoring/README.md`, hlavně „Data“,
   „Sběr“ a „Lokální archiv příloh“. Zjisti nejnovější datum vyvěšení v
   `<aktuální rok>.txt` — od něj se hledá.
2. **Sběr** přes claude-in-chrome (pecky.cz je bot-chráněná, `web_fetch`
   nepoužívat): `https://pecky.cz/office/board`, filtr jen `dateFrom`
   (bez `dateTo`, jinak se skryjí dlouho vyvěšené dokumenty), 50 záznamů
   na stránku, řádky vyčíst přes `fetch` + `DOMParser`. Ber dokumenty
   vyvěšené od nejnovějšího data v souboru minus pár dní (pro jistotu),
   deduplikuj podle `id_slug`.
3. Nové řádky doplnit nahoru do `<rok>.txt`. U již zapsaných dokumentů
   zkontroluj změnu data sejmutí (prodloužení, předčasné sejmutí) a
   přepiš ji. Na přelomu roku založ nový `<rok>.txt`.
4. **Přílohy:** doplnit `prilohy-<rok>.txt` pro nové dokumenty, pak
   `python3 o-webu/uredni-deska-monitoring/download.py <rok>` a
   `python3 o-webu/uredni-deska-monitoring/extract.py <rok>`
   (`Data/` a `Text/` jsou jen lokální, v `.gitignore`).
5. **Generování:** `python3 o-webu/uredni-deska-monitoring/summary.py`,
   pak `python3 scripts/build.py`. Zkontroluj, zda se nový dokument
   nezařadil do špatné skupiny grafu (`GROUPS` v `summary.py`).
6. **Promítnutí do sekcí** (jen věcně související, nic nevymýšlet; podle
   `CLAUDE.md` → „Konvence“):
   - záměr pronájmu/výpůjčky nebytových prostor → Prostory
     (`DoPecek-prostory-check`, sekce „Úřední deska“ v
     `prostory/README.md`),
   - záměr prodeje/koupě/pachtu pozemku → Pozemky (`pozemky/README.md`),
   - pozvánka na zasedání ZM a veřejná usnesení → Jednání (pokrývá
     `DoPecek-jednani-check`; zde jen ověřit, že pozvánka na desce
     odpovídá tomu, co web ukazuje),
   - stavba tělocvičny / ZŠ (rozhodnutí, oznámení stavebního úřadu) →
     Tělocvična (`telocvicna/README.md`),
   - výběrová řízení, rozpočty, závěrečné účty, vyhlášky → jen zmínit v
     shrnutí; web pro ně zatím samostatnou sekci nevede.
7. Úřední deska nemá vlastní řádek ve „Stav sekcí“ (podstránky z
   `EXTRA_PAGES` ho mít nemohou — build by ho nepřiřadil). Zapisuje se do
   řádku O webu (jako Monitoring Facebooku) s označením „Úřední deska:“.
   Řádek O webu v `README.md` → „Stav sekcí“ (a `lastmod` v
   `EXTRA_PAGES['udmonitoring']` ve `scripts/build.py`) přepsat podle
   `CLAUDE.md` → „Konvence“, běh ukonči podle „Závěr běhu“.

## Pasti

- **Cloudflare/captcha:** při výzvě k ověření krok ukonči, nezkoušej
  opakovaně a do shrnutí napiš, že je potřeba ho spustit ručně z chatu.
- `javascript_tool` odmítne výstup s URL s query stringem — vypisovat jen
  cesty a text.
- Stránkování za poslední stránkou opakuje poslední stránku — hlídat
  duplicitu.
- Úbytek záznamů oproti `<rok>.txt` (dokument zmizel z desky) nepřepisovat
  tiše; nahlásit v shrnutí.
- Starý web `pecky.as4u.cz` je od 3/2026 zamrzlý — pro novou kontrolu ho
  nepoužívat.

## Závěr běhu

Vypiš změny po souborech (kolik nových dokumentů, které přílohy, co se
promítlo do jiných sekcí). Nenajde-li se nic nového, napiš přímo „Úřední
deska: zkontrolováno, beze změny“. Commit viz `DoPecek-commit`.
