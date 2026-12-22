---
name: DoPecek-socialni-site-check
description: Zkontrolovat počet sledujících a datum posledního příspěvku/videa u všech sociálních sítí zmiňovaných na webu (sekce O webu). Použij při požadavku zkontrolovat/aktualizovat sociální sítě, sekci O webu, nebo v rámci pravidelné kontroly zdrojů webu.
---

# Kontrola sociálních sítí

Tenhle skill je jen spouštěč. Celý podrobný postup (které účty, kde se
který údaj na Facebooku/Instagramu/YouTube čte, jak obejít připíchnuté
a sdílené příspěvky) žije v `o-webu/automation-socialni-site.md` — **řiď se
přesně jím, nevymýšlet vlastní zkrácenou verzi ani ho sem duplikovat**
(kopie postupu pro Instagram tady už jednou zastarala).

## Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti `o-webu/automation-socialni-site.md` celý, včetně „Další
   rizika" na konci — metody čtení dat se u Facebooku i Instagramu
   průběžně mění a dokument drží aktuální.
2. Postupuj přesně podle všech kroků tam popsaných. Počet účtů si nepamatuj odjinud — ber ho z aktuálního
   `content/owebu.html`.
3. Datum poslední aktivity je datum skutečného příspěvku/videa, **nikdy
   datum kontroly**. Vyjde-li u mnoha účtů najednou totéž datum (typicky
   dnešní), je to varovný signál chyby čtení — ověř to (viz běh
   19. 9. 2026 v `HISTORIE.md`).
4. Obnov i stránku `/jednani/youtube.html` (zhlédnutí záznamů zastupitelstva
   na YouTube) — krok 4a dokumentu, `python3 jednani/update-youtube.py`.
5. Spusť skill `DoPecek-facebook-monitoring` (Monitoring Facebooku města
   `/o-webu/facebook-monitoring/facebook-mestopecky/`). Výchozí stav repa
   už uložil krok 0, skill ho nespouští znovu; commit dělá uživatel.
   Kandidáty pro jiné sekce jen vypsat do shrnutí. Spustil-li tě
   `DoPecek-update`, tento krok přeskoč — Monitoring Facebooku pouští
   samostatně, ať se nedělá dvakrát.
6. Běh ukonči podle „Závěr běhu“ níže.

## Poznámka k prostředí

Facebook, Instagram i YouTube potřebují `claude-in-chrome` (skutečné,
přihlášené Chrome s připojeným rozšířením) — `WebFetch` a izolovaný
in-app prohlížeč tam nefungují (přihlašovací stěna, cookie-consent).
Není-li rozšíření připojené nebo nereaguje, kontrolu přeskoč a napiš do
shrnutí, že je potřeba ji spustit ručně z lokální relace s Chrome.
Číslo nebo datum, které se přečíst nepodaří, nech beze změny a nahlas
jako mezeru — nic nedopočítávej.

## Závěr běhu

Ukonči podle kroků 5–6 dokumentu a `CLAUDE.md` → „Konvence":
`python3 scripts/build.py`, ověření na `/o-webu/`,
přepsaný řádek O webu v tabulce `README.md` → „Stav sekcí"
(datum kontroly vždy, datum změny a „Co naposledy" jen při reálné
změně), záznam v `HISTORIE.md`, a výpis po účtech: kde se změnil počet
(o kolik), kde je nová aktivita, které jsou dlouhodobě neaktivní.
„Beze změny“ je platný výsledek — nikdy nemlčet. Do výpisu přidej vlastní
řádek „Monitoring Facebooku“ (i „zkontrolováno, beze změny“).

Hledání akcí a změn provozu pro Kalendář tenhle skill **nedělá** — má vlastní
skill `DoPecek-nove-akce-check` (postup `kalendar/automation-nove-akce.md`)
a vlastní naplánovaný běh. Ve výpisu to jen jednou větou připomeň.
