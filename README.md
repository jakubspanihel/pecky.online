# DoPeček.cz

Neoficiální, nezávislý občanský projekt zpřehledňující veřejně dostupné informace
o samosprávě města Pečky (okres Kolín, Středočeský kraj).

## Technické řešení
Vícestránkový statický web — žádný
runtime framework, žádné externí závislosti (ani webová písma — jen systémová,
viz proměnné `--font-*` v `assets/styles.css`). Jediný
"build krok" je lokální generovací skript `scripts/build.py`, jeho
výstup jsou čisté statické soubory pro GitHub Pages.

## Metodika ověřování (POVINNÉ)

Než o čemkoli prohlásíš, že to „v datech není“ nebo že se to „nestalo“, prověř to
**vždy ve všech zdrojích a v jejich plné podobě**. Zkratky vedly už k prokazatelně
chybným závěrům.

1. **Vždy `jednani/archive/`, ne `jednani/pecky-jednani.json`.**
   Druhý jmenovaný je odlehčený index (jen názvy a texty usnesení). Plný archiv
   obsahuje kompletní zápisy včetně diskuzí, důvodových zpráv a bodů programu —
   řádově víc textu. Plný archiv čti nástroji Grep/Read, ne shellem
   (viz `TROUBLESHOOTING.md`).
2. **U dotací a smluv nikdy nespoléhej na prvních N záznamů.** Hlídač státu
   defaultně vrací malý vzorek; při řazení `DateAddedDesc` vypadnou starší roky.
   Projdi všechny stránky, nebo cíleně hledej klíčovým slovem k danému projektu.
3. **Zkoušej víc názvových variant.** Projekty se v dokumentech jmenují jinak než
   v plánu („kabiny AFK“ vs. „fotbalové kabiny“, „revitalizace rybníka“ vs.
   „odbahnění“). Jeden neúspěšný dotaz neznamená, že věc neexistuje.
4. **Kontroluj časový rozsah zdroje.** Archiv usnesení začíná až 04/2021 — cokoli
   staršího v něm být nemůže. Dotace a Registr smluv sahají hlouběji, Pečecké
   noviny až do 2020.
5. **Křížově ověřuj mezi zdroji** (usnesení × dotace × smlouvy × zakázky ×
   noviny). Teprve shoda dvou nezávislých zdrojů je doklad.
6. **Aktuální obsah oficiálního webu města čti z `pecky.cz`** (přes
   claude-in-chrome; `web_fetch` kvůli bot-ochraně a JS často vrací prázdno).
   Starý web `pecky.as4u.cz` je od cca 3/2026 zamrzlý — hodí se jen pro
   starší a archivní obsah (úřední deska tam končí únorem/březnem 2026).
   Dlouhé stránky ulož a prohledávej Grepem, ne čtením celého výstupu.

Konkrétní případ, kvůli kterému toto pravidlo vzniklo: rekonstrukce kabin AFK
(dotace NSA 4 753 860 Kč, 2023) a revitalizace rybníka Benešák (OPŽP 3 146 174 Kč,
2019) byly nejprve chybně označeny za nerealizované — kvůli hledání v odlehčeném
indexu, špatnému názvu projektu a vzorku pouhých 20 nejnovějších dotací.

## Stav sekcí

Rozcestník: kdy se u které sekce naposledy kontroloval zdroj a kdy se
naposledy změnil obsah. Řazeno od nejnověji změněné. Data jsou absolutní
datumy — stáří („před 6 dny") se dopočítává až při čtení, aby tabulka
nezastarala bez týdenního běhu. Restrukturalizace a refactory se sem
nezapisují, jen změny obsahu.

Tabulku build od 3. 10. 2026 vykresluje i na samostatné stránce
[Historie změn na webu](o-webu/changelog.html) (`/o-webu/changelog.html`,
zdroj `content/changelog.html`, odkaz na konci stránky O webu) — zapisuje
se sem, na stránku samotnou se nic ručně nepíše.

| Sekce | Režim | Kontrola | Změna | Co naposledy |
|---|---|---|---|---|
| [O webu](o-webu/README.md) | týdně | 21. 12. 2026 | 21. 12. 2026 | Sociální sítě: aktualizované počty sledujících a data posledních příspěvků u 55 účtů; nový příspěvek u 22 účtů |
| [Jednání](jednani/README.md) | týdně | 21. 12. 2026 | 21. 12. 2026 | Zhlédnutí záznamů zastupitelstva na YouTube: 11 247 zhlédnutí u 36 záznamů |
| [Na oběd](naobed/README.md) | denně | 21. 12. 2026 | 21. 12. 2026 | Nové menu U Marka na 21. 12.; Siňorita a U Stříkačky zatím bez dnešního menu i oznámení (nejnovější lístky z 18. 12. a 24. 11.); školní jídelna má jídelníček na 21. 12. |
| [Kalendář](kalendar/README.md) | týdně | 20. 12. 2026 | 20. 12. 2026 | Sportovní hala: odebraná rezervace AFK Pečky U8 na 21. 12., která z rezervačního systému zmizela |
| [Tělocvična](telocvicna/README.md) | týdně | 19. 12. 2026 | 19. 12. 2026 | Dodatek č. 3 schválen podle zápisu ZM 10/2026; Pečecké noviny 12/2026: práce na hlavní části město předpokládá obnovit v květnu 2027 |
| [Usnesení](usneseni/README.md) | odvozená | 19. 12. 2026 | 19. 12. 2026 | 12 nových usnesení ZM 10/2026 s termíny a odpovědnými osobami; doplněna data ukončení |
| [Pečecké noviny](noviny/README.md) | týdně | 19. 12. 2026 | 19. 12. 2026 | číslo 12/2026 v archivu a článek o 9. zasedání zastupitelstva v přehledu Pečecké noviny vs. DoPeček.cz |
<<<<<<< HEAD
=======
| [Na oběd](naobed/README.md) | denně | 20. 12. 2026 | 19. 12. 2026 | Hlavní běh 20. 12. v 11:00 (pilot PečkyBota, NEÚPLNÉ): U Marka ověřeno bez dnešního menu i oznámení (nejnovější lístek 19. 12.); archiv fotek Siňority a U Stříkačky Facebook dočasně zablokoval (rate-limit), dnešní menu se u nich nepodařilo ověřit, oznámení na hlavních záložkách vidět nebylo; školní jídelna má jídelníček na 21. 12. |
>>>>>>> origin/main
| [Voda](voda/README.md) | na vyžádání | 16. 12. 2026 | 16. 12. 2026 | Havárie a odstávky: přibyla výzva kvůli úniku vody (16. 12.) a odstávka v části Peček – sever (17. 12. 8:00–12:00) |
| [Prostory](prostory/README.md) | odvozená | 17. 12. 2026 | 14. 12. 2026 | Dům služeb čp. 184: k záměru pronájmu po vinotéce doplněno usnesení UR-384-44/26 a začátek smlouvy od 5. 1. 2027 |
| [Zakázky](zakazky/README.md) | týdně | 19. 12. 2026 | 14. 12. 2026 | nová zakázka: oprava místní komunikace Přátelství, 1 499 807 Kč; Hlídač uvádí 195 výsledků |
| [Obchvat](obchvat/README.md) | na vyžádání | 3. 12. 2026 | 3. 12. 2026 | do časové osy přibyl řádek ze zastupitelstva 25. 11. 2026 (projekce se posouvá k žádosti o stavební povolení, pracovní výbor s krajem; podle strojového přepisu) |
| [Volby 2026](volby/2026/README.md) | na vyžádání | 3. 12. 2026 | 3. 12. 2026 | banner nad záložkami přepsán po ustavujícím zasedání (ZM 8/2026, 4. 11. 2026): starosta Paluska, místostarostové Fejfar a Trčková |
| [Lidé](lide/README.md) | na vyžádání | 30. 11. 2026 | 30. 11. 2026 | nový profil Niny Vlčkové (referentka odboru investic a rozvoje) s poznámkou, že možná jde o Ninu Husovou, což není ověřené |
| [Domů](domu/README.md) | odvozená | — | 30. 11. 2026 | v kartách posledních jednání je datum nad názvem, stáří i datum jsou obyčejný text; u dnešního jednání je i čas, stav zápisu a „minulý týden“ |
| [Volby 2018](volby/2018/README.md) | uzavřené | — | 30. 11. 2026 | karta kandidátky Ivety Minaříkové (dnes Dvořáková) má fotku a odkaz na profil |
| [Smlouvy](smlouvy/README.md) | týdně | 28. 11. 2026 | 24. 11. 2026 | souhrn skupiny přepsán na 189 smluv / 105,7 mil. Kč (Hlídač státu už počítá smlouvu z 12. 11. 2026 — dotace Středočeského kraje na bezplatné stravování, MŠ Mašinka, 72 420 Kč); úřad beze změny (51 smluv / 34,8 mil. Kč) |
| [Dotace od města](dotace/README.md) | na vyžádání | 25. 10. 2026 | 20. 11. 2026 | nová stránka `/dotace/`: sloupcový graf dotací po letech 2016–2026 a příjemcích (77 smluv, 17,94 mil. Kč), investiční akce Sokola 2019 a tabulka dodatků ke smlouvám |
| [Plán](plan/README.md) | na vyžádání | 25. 10. 2026 | 25. 10. 2026 | projity všechny dokumenty strategického plánu na pecky.cz: nový výklad plnění plánu (Excel 2020: 197 z 339 úkolů 2016–2020 splněno), čísla 697 úkolů / 558,5 mil. Kč po aktualizaci 2020, tabulka dalších položek Akčního plánu 2024–2026 a srovnání částek |
| [Pozemky](pozemky/README.md) | odvozená | 17. 12. 2026 | 18. 10. 2026 | fulltextové vyhledávání v tabulkách Nákup/Prodej (`?q=` v URL, Kopírovat odkaz); doplněno 133 bodů ze starších jednání 2013–3/2021 (nákup 95, prodej 44 unikátních obchodů) |
| [Pro přespolní](okolo/README.md) | na vyžádání | 17. 10. 2026 | 17. 10. 2026 | nová stránka `/okolo/` (sekundární menu): SVG mapa devíti obcí správního obvodu Peček s názvy a zvýrazněnou obcí Pečky (hranice z OpenStreetMap, generátor `okolo/update-mapa.py`, data `okolo/mapa.json`) |
| [Volby](volby/README.md) | odvozená | — | 10. 10. 2026 | graf „Volební účast stoupá“ doplněn o sloupec 2026 (53,68 %, 1 964 lidí), upraven text pod grafem a zdroje |
| [Volby 2014](volby/2014/README.md) | uzavřené | — | 10. 10. 2026 | nová stránka `/volby/2014/`: výsledky pěti uskupení, tabulka 21 zvolených podle osobních hlasů s funkcemi, tlačítko ročníku v rozcestníku |
| [Volby 2022](volby/2022/README.md) | uzavřené | — | 10. 10. 2026 | nový blok „Kolik kdo dostal hlasů od voličů?“: tabulka 21 zvolených zastupitelů podle osobních hlasů s pořadím na kandidátce, funkcemi a legendou uskupení; odstraněn blok „Kdo byl zvolen“ |
| [PečkyBot](peckybot/README.md) | odvozená | 8. 10. 2026 | 8. 10. 2026 | index doplněn o 72 starších jednání z úřední desky (≈ 900 úryvků) a podstránky Noviny, Zhlédnutí, Odpracované hodiny, Nejdelší body; rejstřík 6 020 úryvků |
| [Pokladna](pokladna/README.md) | na vyžádání | 6. 8. 2026 | 6. 8. 2026 | blok Bankovní účty |

Režimy: **týdně** = má zdroj, který kontroluje týdenní rutina (neděle
večer) · **hlídat** =
čeká se na událost · **na vyžádání** = kontroluje se, jen když
o to někdo požádá · **odvozená** = nemá vlastní externí zdroj, mění se
s jinou sekcí · **uzavřené** = historický ročník, nový obsah se nečeká.
Pomlčka ve sloupci Kontrola znamená „nebylo co kontrolovat", ne opomenutí.

Tabulku aktualizuje každá instrukce, která sáhne na obsah některé sekce —
automatická týdenní rutina i ručně vyvolaná: přepíše řádek dotčené sekce
(datum kontroly, u reálné změny i datum změny a sloupec „Co naposledy")
a přesune ho na správné místo v řazení. Ostatní řádky nechá být.

`?` u data znamená nedoložený odhad — nahradit, až se zjistí přesné datum.

## Historie změn

Podrobný deník běhů a úprav (nejnovější nahoře) je v
[`HISTORIE.md`](HISTORIE.md). Do tohoto souboru se zapisuje jen aktuální
stav; datovaný zápis běhu patří do `HISTORIE.md`.

## Publikování na GitHub Pages

Web běží na **https://dopecek.cz** z GitHub Pages tohoto repa
(`jakubspanihel/pecky.online`). Nasazení je automatické, žádné vlastní
workflow v repu není (`.github/workflows/` neexistuje).

**Jak se web dostane ven:**
1. Úprava zdroje: `content/<sekce>.html`, `assets/*`, data sekce atd.
2. Lokálně `python3 scripts/build.py`. Na GitHubu build **neběží** —
   vygenerované stránky (`index.html`, `<sekce>/index.html`,
   `sitemap.xml`, `robots.txt`) se commitují hotové. Bez buildu zůstane
   na webu stará verze, i když je upravený zdroj v repu.
3. Commit a push do `main` (přímo, nebo merge PR).
4. GitHub po každém pushi do `main` sám spustí vestavěnou akci
   **„pages build and deployment"** a obsah `main` zkopíruje na web.
   Trvá to zhruba 3 minuty. Běhy a jejich výsledek jsou v záložce
   [Actions](https://github.com/jakubspanihel/pecky.online/actions).

**Nastavení, na kterém to stojí:**
- Settings → Pages → Build and deployment: *Deploy from a branch*,
  větev `main`, složka `/ (root)`.
- `CNAME` v kořeni repa (`dopecek.cz`) určuje vlastní doménu. Nemazat
  — bez něj Pages spadnou zpět na `jakubspanihel.github.io/pecky.online/`,
  kde by kořenově-absolutní odkazy (`SITE_BASE_PATH = ''` ve
  `scripts/build.py`) nefungovaly.
- `.nojekyll` v kořeni vypíná Jekyll: soubory se servírují tak, jak
  jsou, včetně složek a souborů začínajících podtržítkem.

Lokální náhled před pushem: `python3 scripts/serve.py` a
`http://localhost:8000/`. Prostý `python3 -m http.server` ani otevření
stránek ze souboru (`file://`) nestačí: odkazy jsou kořenově-absolutní
a sekce Jednání, Pečecké noviny a Lidé si data načítají přes `fetch()`.
Struktura složek a seznam sekcí jsou v `CLAUDE.md` → „Struktura“.
