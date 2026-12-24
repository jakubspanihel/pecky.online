# Instrukce k sekci: Pečecké noviny (panel „Zpravodaj")

Referenční dokument pro práci na panelu `panel-zpravodaj` v
`content/zpravodaj.html` (generuje se do veřejné stránky `/noviny/`,
viz `scripts/build.py`). Doplňuje obecné instrukce projektu (Project instructions
/ CLAUDE.md) — tohle je detail jen pro tuhle jednu sekci.

## Umístění souborů
Všechny soubory týkající se Pečeckých novin (tento dokument, extrahovaný
fulltext JSON, obálky, stažená PDF, skripty) patří do `noviny/`, ne
do kořene repa ani do `data/`/`img/` — i nově vznikající. Jediná výjimka:
zobrazení sekce žije v `content/zpravodaj.html` (od migrace na
vícestránkový web 30. 8. 2026) — needit vygenerovanou veřejnou stránku (`noviny/index.html`)
přímo, jen `content/zpravodaj.html` a pak spustit `scripts/build.py`.
Dřívější samostatná stránka `noviny/index.html` (kopie bez
hlavičky hlavního webu) migrací zanikla — nahradila ji plnohodnotná
veřejná stránka `/noviny/`.

## Účel sekce
Přehled informačního měsíčníku, který vydává město Pečky: archiv obálek
vydání 2020–2026 s odkazy na PDF a fulltextové vyhledávání napříč jejich
obsahem.

## Ověřená fakta o zpravodaji
- Název: **Pečecké noviny**
- Periodicita: měsíčně, mimo prázdninové dvojčíslo (červenec–srpen)
- Náklad: cca 1 000 kusů
- Vydavatel: Město Pečky
- Redakce: Alena Brantová, kontakt `noviny@pecky.cz`

## Stav archivu
**Rozsah: 2001, 2005–2026** (2002–2004 chybí) — tři různé zdroje. Celkový počet
vydání se tady záměrně nepíše: počítá se při buildu z `pecky-noviny.json`
(banner Pečeckých novin na Domů, `_dash_noviny()` v `scripts/build.py`),
takže se po přidání čísla aktualizuje sám — stačí pustit build.
Počty u jednotlivých zdrojů níže:
- **2020–2026: 68/68 vydání**, nejnovější je Červenec–srpen 2026. Zrcadlené
  z pecky.cz — dřívější blokáda botů na archivní rozcestníkové stránce (viz
  níže) byla obejita jednorázově, výsledek je uložený lokálně a dál se z něj
  jen doplňuje. `url`/`file` v JSON u těchto vydání odkazují na pecky.cz.
- **2008–2019: 132 vydání** (43 + 45 + 44) z lokálního archivu, který
  poskytl uživatel postupně v několika dávkách — adresář `TEMP/*.pdf` (buď
  přímo, nebo v podsložkách `TEMP/{rok}/`), po zpracování vždy smazán,
  obsah beze zbytku v `Data/`; dávka 2012–2015 (viz níže) šla přímo do
  `Data/`, bez mezikroku přes `TEMP/`. Každá dávka měla jinou strukturu/
  pojmenování (viz historie níže) — název měsíce/roku se vždy parsuje
  z názvu souboru, ne z cesty ani z předpokladu o formátu. **Tato vydání
  nejsou dostupná v aktuálním online archivu pecky.cz** (rozcestník i staré
  `filemanager` odkazy vrací 404) — mají proto `"url": null, "file": null`
  v JSON a karty na webu odkazují jen na lokální `Data/PN {rok}/{slug}.pdf`.
- **2001, 2005–2006: 5 vydání** (2. 9. 2026) — dávka lokálního archivu
  nahraná uživatelem přímo do `Data/PN {rok}/{slug}.pdf` (bez mezikroku přes
  `TEMP/`), soubory už pojmenované přímo cílovým slugem. Viz „Dávka
  2001/2005/2006" níže pro detaily a známé mezery.

  Historie dávek: 2008–2011 (43 vydání, `TEMP/{rok}/PN {rok}/{mm}{rr}.pdf`,
  18. 8. 2026) → 2016–2019 (36 vydání, `TEMP/{rok}/Pečecké noviny
  {měsíc}-{rok}[ - web/náhled].pdf`, 19. 8. 2026) → doplnění 2019 (9 vydání,
  `TEMP/Pececke noviny {měsíc}-2019 - web/nahled.pdf`, bez diakritiky a bez
  podsložky roku, 19. 8. 2026 — leden a únor byly v dávce znovu, ale už
  existovaly v archivu, takže byly přeskočeny jako duplicity) → 2001/2005/2006
  (5 vydání, přímo do `Data/`, 2. 9. 2026) → 2012–2015 (44 vydání, přímo do
  `Data/`, 14. 9. 2026).

### Známé mezery v archivu 2008–2011
- **2/2011 a 3/2011 chybí.** Soubor archivovaný jako „0211" je ve
  skutečnosti duplicitní kopie ledna 2011 (15/16 stran textově identických s
  „0111", 16. strana se liší jen o jednu větu) — ne skutečné únorové číslo.
  Vyřazeno, aby se pod únorem nepublikoval fakticky lednový obsah.
- **10/2009, 11/2010 a 12/2010 chybí** — v poskytnutém archivu nebyly.
- **9/2010 je dochované jen jako neúplný 4stránkový výřez** (chybí titulní
  strana a většina čísla) — ponecháno v archivu i tak, karta na webu je
  označená „neúplné".
- **8/2009 (`0809.pdf`)** měl při extrakci `pdftotext` text na všech
  stránkách zrcadlově obrácený znak po znaku (zjevná vada zdrojového PDF/jeho
  fontu, ne chyba nástroje) — opraveno zpětným obrácením každého řádku po
  extrakci, obsah čísla je jinak kompletní a čitelný.
- **7/2011** má v tiráži překlep zdroje „červnec" místo „červenec" —
  ponecháno verbatim (text se nepřepisuje, i když je zjevný překlep
  originálu).

### Známé mezery v archivu 2016–2019
- **Leden 2016 chybí** — v poskytnuté dávce nebyl, ostatních 11 čísel roku
  2016 (únor–prosinec) je kompletních.
- **Srpen 2019 chybí** — jediný chybějící měsíc v roce 2019, zbytek roku
  (leden–červenec, září–prosinec) je po třetí dávce kompletní.
- 2016 a 2017 mají červenec a srpen jako **dvě samostatná čísla** (ne
  dvojčíslo); 2018 naopak jako **jedno dvojčíslo** „7-8" — zachováno podle
  skutečné struktury zdrojových souborů, ne sjednoceno uměle.

### Dávka 2012–2015 (14. 9. 2026)
44 vydání nahraných přímo do `Data/PN {rok}/` uživatelem, soubory ještě
nepojmenované cílovým slugem — přejmenováno na `{RRRR}-{MM}.pdf` (resp.
`{RRRR}-{MM}-{MM}` pro dvojčísla) podle vzoru ostatních ročníků, měsíc
zjištěn z názvu souboru.

- **Listopad 2012 a srpen 2015 chybí** — v dodané dávce nebyly, zbytek obou
  ročníků (2012: leden–říjen, prosinec; 2015: leden–červenec, září–prosinec)
  je kompletní.
- 2013 a 2014 mají červenec a srpen jako **jedno dvojčíslo** „7-8"; 2012 a
  2015 je nemají vůbec (chybí přímo v dodané dávce, viz výše) — zachováno
  podle skutečné struktury zdrojových souborů.
- **Fyzická velikost stránky 618×888 pt** — třetí odlišná velikost v
  archivu vedle A4 (zbytek archivu) a A3 (`2001-06`, `2006-01`, viz „Dávka
  2001/2005/2006" výše). Obálky proto opět vygenerovány přes
  `pdftoppm -scale-to-x 380 -scale-to-y -1` místo pevného DPI.
- **Všech 44 PDF jsou čisté naskenované obrázky bez jakékoli textové
  vrstvy** — `pdffonts` u nich nehlásí žádný font, `pdftotext` vrací
  prázdný výstup (jen zalomení řádků). Na rozdíl od `2001-06`/`2006-01`
  výše (kde text existoval, ale byl nepoužitelný kvůli poškozenému
  kódování) tady žádný text k extrakci vůbec není — fulltext pro celou
  dávku (720 stran) proto pochází z OCR (`pdftoppm -r 300 -png` +
  `tesseract -l ces --psm 3`), ne jen pro pár vydání jako dřív. Výsledek je
  čitelný, ojedinělé chyby rozpoznání se dají čekat hlavně v hustě sázených
  tabulkách stejně jako u předchozí OCR dávky.

### Dávka 2001/2005/2006 (2. 9. 2026)
5 vydání nahraných přímo do `Data/`, soubory už pojmenované cílovým slugem
(`{RRRR}-{MM}.pdf`), žádné přejmenovávání podle obsahu nebylo potřeba —
jen sejmutí popisných přípisků v původním názvu souboru (`(1st page)`,
`(1st page missing)`) do samostatné poznámky/badge na kartě, viz níže.

- **2001: dochoval se jen červen, a to jako 1stránkové torzo** (jen titulní
  strana) — karta označená „neúplné". Zbytek roku 2001 ani roky 2002–2004
  nedohledány.
- **2005: dochovalo se jen dvojčíslo červenec–srpen** (28 stran, kompletní).
  Zbytek roku nedohledán.
- **2006: dochovaly se jen leden (bez titulní strany, 7 stran), únor
  (18 stran) a březen (20 stran)**, únor a březen kompletní. Leden karta
  označená „neúplné" (stejný vzor jako 9/2010 výše). Duben–prosinec 2006
  nedohledány.
- **Fyzická velikost stránky A3, ne A4** (842×1191 pt) u `2001-06` a
  `2006-01` — na rozdíl od zbytku archivu (A4, 595×842 pt). Pevné DPI podle
  vzorce v „Kde co je" (46 DPI pro obálky, 40 DPI pro `pages/`) by u těchto
  dvou vydání dalo ~1,4× větší obrázky než zbytek archivu. Obálky proto
  vygenerovány přes `pdftoppm -scale-to-x 380 -scale-to-y -1` (cílová šířka
  přímo, bez ohledu na zdrojovou velikost stránky) — `pages/` náhledy jsou
  o něco větší (468×662 px místo 331×468 px), ale to nevadí: `.hit-preview`
  v CSS je má stejně omezené na pevných 72 px šířky (`aspect-ratio` +
  `object-fit:cover`), takže se to na webu nijak neprojeví.
- **`2001-06` a `2006-01` (dohromady 8 stran) měly text z `pdftotext`
  nepoužitelný** — vlastní/poškozené kódování fontů z dobového DTP softwaru
  (tituly `06str1.pm6`/`06str2.pm6` v metadatech PDF potvrzují PageMaker).
  Na rozdíl od 8/2009 výše (kde šlo o čistě zrcadlené znaky, opravitelné
  jednoduchým obrácením řádku) je tahle vada nevratná — chybí i jednotlivé
  diakritické znaky, ne jen přehozené pořadí. Řešení: nainstalován
  `tesseract` (+ `tesseract-lang` pro češtinu) přes Homebrew, stránky
  vyrenderovány přes `pdftoppm -r 300 -png` a rozpoznány `tesseract … -l ces
  --psm 3`. Výsledek je čitelný, ojedinělé chyby rozpoznání se dají čekat
  hlavně v hustě sázených tabulkách (viz str. 7 vydání `2006-01`). Zbytek
  archivu dál extrahuje `pdftotext -layout` beze změny — OCR je jen záložní
  cesta pro tato dvě konkrétní vydání, ne nová výchozí metoda.
  **Vedlejší efekt instalace:** `brew install tesseract` vyvolal upgrade
  `icu4c`, což rozbilo systémový `node` (starý binář odkazoval na
  neexistující `libicui18n.69.dylib`, potřebné pro JS-syntax validaci
  v `scripts/build.py`) — opraveno `brew reinstall node` (16.2.0 → 26.8.1).

### Kde co je
| Co | Kde | Formát |
|---|---|---|
| Obálky vydání (náhledy v gridu) | `noviny/img/{slug}.jpg` | JPG, 1. strana, `pdftoppm -r 46 -jpegopt quality=75` (~380 px šířka, odpovídá `aspect-ratio:380/538` v CSS); u stránek jiné fyzické velikosti než A4 (viz „Dávka 2001/2005/2006") místo pevného DPI `-scale-to-x 380 -scale-to-y -1` |
| Fulltext obsahu pro vyhledávání | `noviny/pecky-noviny.json` | JSON: `{meta, editions:[{label, year, url, file, slug, pages:[string], page_count}]}`, extrakce `pdftotext -layout`; u 46 vydání (`2001-06`, `2006-01` a celá dávka 2012–2015, 44 vydání) OCR přes `tesseract -l ces` místo toho, viz „Dávka 2001/2005/2006" a „Dávka 2012–2015" |
| Přímé PDF odkazy na pecky.cz | `url` pole v `noviny/pecky-noviny.json` — `null` u vydání 2001, 2005–2006 a 2008–2019 (nejsou na pecky.cz, viz mezery výše) | — |
| **Lokální kopie všech PDF** (mimo git, na webu z R2) | `noviny/Data/PN {rok}/{slug}.pdf` (**pozor:** v HTML/JS hrefech se mezera v `PN {rok}` píše jako `PN%20{rok}`, na disku je to reálná mezera ve jménu složky) | PDF, ~1,8 GB (68 staženo `noviny/download.py`, 137 z lokálního archivu — 2001, 2005–2006, 2008–2019; skenované PDF dávky 2012–2015 jsou výrazně větší na vydání než textové PDF zbytku archivu) |
| **Náhledy jednotlivých stránek** (pro preview ve výsledcích hledání) | `noviny/pages/{slug}/{page}.jpg` | JPG, **všechny** strany, 40 DPI/kvalita 60 (~32 KB/strana, ~100 MB/3140 stran), vygenerováno `noviny/render_pages.py` |

`slug` = `{RRRR}-{MM}` (`{RRRR}-{MM}-{MM}` pro červenec–srpen dvojčíslo,
např. `2026-07-08`) — je to pole přímo v `pecky-noviny.json` u každého
vydání, používají ho shodně `img/`, `Data/`, `pages/` i
`content/zpravodaj.html`, aby nevznikaly nezávislé implementace stejné
konvence pojmenování. `{page}` v `pages/{slug}/{page}.jpg` je 1-based
číslo strany bez zarovnávání nulami (`1.jpg`…`16.jpg`, ne `01.jpg`).

`noviny/` je kanonické místo pro **všechno** související s touto
sekcí — tenhle dokument, extrahovaný fulltext, obálky, zdrojová PDF
i nástroje kolem nich. Jediná výjimka je zobrazení v hlavním panelu,
které žije v `content/zpravodaj.html` (needituje se vygenerovaná
veřejná stránka přímo, viz sekce Umístění souborů výše). Jakékoli nové
soubory týkající se Pečeckých novin (data, poznámky, skripty, obrázky)
patří do `noviny/`, ne do kořene repa ani do `data/`/`img/`.

`noviny/download.py` čte `noviny/pecky-noviny.json` a
stahuje/doplňuje chybějící PDF do `Data/` (idempotentní — existující
soubory přeskakuje).

`noviny/render_pages.py` čte `noviny/pecky-noviny.json`,
pro každé vydání spustí `pdftoppm` (poppler — stejná rodina nástrojů
jako `pdftotext`) na `Data/PN {rok}/{slug}.pdf` a uloží každou stranu jako
`pages/{slug}/{page}.jpg`. Idempotentní (přeskočí vydání, které má
všechny strany už vyrenderované) — na už vygenerovaný archiv (3140 stran)
běží v řádu vteřin, protože nemá co doplňovat; nová dávka 720 stran
(2012–2015) trvala ~2 min.

### Zobrazení v panelu
V `content/zpravodaj.html` je to grid karet (`.noviny-card`) seskupený po
letech (nejnovější rok nahoře, v roce nejnovější měsíc jako první), každá
karta = obálka + odkaz na PDF (`target="_blank"`). Nad gridem je fulltextové
vyhledávací pole (`#noviny-search`), které při vstupu do panelu asynchronně
načte `noviny/pecky-noviny.json` (`loadNoviny()` v `content/zpravodaj.html`)
a hledá bez ohledu na diakritiku/velikost písmen, i skloňované tvary (`assets/hledani.js`), napříč stránkami všech vydání.

**Nejnovější vydání je vyčleněné z gridu roku** do bloku `.noviny-top`: vlevo
`.noviny-latest` s nadpisem „Poslední číslo“ a velkou kartou (dvojnásobná
šířka; na mobilu 100 %), vpravo `.noviny-year` s nadpisem aktuálního roku
a gridem zbylých čísel. Nejnovější číslo se v gridu roku **neopakuje**.
Karta má v `.cap` název („Září 2026“); chip je v nadpisu za textem „Naposledy
publikováno“: `<span class="tag rel-chip vyslo-chip" data-date="2026-09-16">vyšlo
16. 9. 2026</span>` (text „před 4 týdny“ dopočítá JS, `.rel-chip`); datum vydání = datum nahrání PDF na pecky.cz, které je
zakódované v prvních 8 hex znacích názvu souboru v URL (unixový čas, např.
`6aaa5f2d…` → 16. 9. 2026).
```html
<div class="noviny-latest-card"><a class="noviny-card" ...>
  <img ...><div class="cap">Září 2026</div></a></div>
```
**Při doplnění nového čísla (viz „Po nalezení nového čísla" a „Doplnění
dávky z lokálního archivu" níže) je nutné kartu přesunout:** dosavadní
„poslední“ kartu (bez chipu) vložit jako první do `.noviny-grid` roku
a do `.noviny-latest-card` dát kartu nového vydání. Vyšlo-li první číslo
nového roku, vložit nový `.noviny-year` (nadpis + grid) s rokem místo
předchozího a předchozí rok přesunout pod `.noviny-top` jako běžný
`<h3>` + `.noviny-grid`.

### Náhledy stránek ve výsledcích hledání
Každý výsledek hledání (`.hit-card.hit-card--noviny`) zobrazuje vlevo
malý náhled konkrétní nalezené strany (`pages/{slug}/{page}.jpg`, karta
odkazuje na PDF na dané straně) vedle úryvku textu s zvýrazněním. Náhled
je při 40 DPI čitelný jen jako vizuální orientace (rozložení, fotky,
nadpisy) — pro text slouží zvýrazněný úryvek, ne obrázek. Implementace
(CSS `.hit-preview`/`.hit-body`, JS šablona v `nRunSearch`) žije v
`content/zpravodaj.html` — od migrace na vícestránkový web (30. 8. 2026)
existuje jen jednou, žádná ruční synchronizace duplicitní kopie (viz
„Samostatná stránka" níže). `.hit-card`
sdílí základní styl s výsledky hledání v sekci Jednání — modifikátor
`.hit-card--noviny` (flex layout s náhledem) je proto samostatná třída,
ne úprava `.hit-card` samotné, aby se nerozbilo rozvržení jednání.

## Známá mezera — archivní rozcestník na pecky.cz
Stránka `pecky.cz/default/default/21389_pdf-zpravodaje` (JS rozcestník na
jednotlivá PDF) je **primární zdroj pro měsíční kontrolu** (oficiální
městský archiv), ale je nespolehlivá — chráněná proti botům, `web_fetch`
na ni často selhává kvůli JS renderování. To už neblokuje nic zásadního
pro existující archiv (ten je kompletní), ale znamená to, že kontrola
nových čísel musí počítat s fallbackem, viz níže.

## Vzor URL jednotlivých PDF
Odkazy na jednotlivá vydání mají tvar:
```
https://pecky.cz/files/pecky/gallery/{gallery_id}/{hash}_{nazev-souboru}.pdf
```
Např. `.../18743/69cced40a0d6d_Pececke-noviny-4-2026.pdf`. `gallery_id` a
`hash` nejsou předvídatelné (nejde je odhadem dopočítat pro další čísla).
Přímé PDF odkazy samotné bot ochranou chráněné **nejsou** (na rozdíl od
rozcestníkové stránky) — `curl`/`web_fetch` na ně funguje běžně.

## Měsíční kontrola nových vydání
Zpravodaj vychází cca k začátku měsíce (mimo červenec–srpen, kdy je jedno
dvojčíslo). Postup pro doplnění nového čísla:

1. **Primární zdroj: archivní rozcestník** —
   `pecky.cz/default/default/21389_pdf-zpravodaje`. Je to oficiální
   městský archiv všech vydání, takže nejspolehlivější zdroj, *když
   funguje*. Zkusit nejdřív `web_fetch`/`WebFetch`. Stránka je ale známá
   tím, že vykresluje seznam přes JS a bot ochranu — pokud fetch vrátí
   prázdnou/obecnou stránku bez skutečného seznamu vydání, brát to jako
   „zdroj teď nedostupný", ne jako „nové číslo neexistuje", a pokračovat
   na fallback.
2. **claude-in-chrome jako druhý pokus na rozcestník** — reálná
   prohlížečová session někdy projde bot ochranu, kterou `web_fetch`
   neobejde. Navigovat přímo na URL výše a přečíst odkaz na nejnovější
   PDF ze stránky.
3. **`web_search`** — dotaz typu `Pečecké noviny [měsíc] [rok] pdf
   pecky.cz`. Funguje nezávisle na blokádě rozcestníku.
4. **Facebook města** (`facebook.com/mestopecky`) často avizuje nové číslo
   se sdíleným odkazem — stojí za prohledání příspěvků, když ostatní
   zdroje nic nenajdou (typicky těsně po vydání, než se to indexuje).
5. Jakmile je URL nalezená, **ověřit vzorem výše**, že jde skutečně o PDF
   z galerie zpravodajů (ne jiný dokument).

Poznámka k automatizované měsíční kontrole (cloud routine, viz níže): ta
má k dispozici jen `WebFetch`/`WebSearch`, ne `claude-in-chrome` (to je
nástroj jen v lokální desktop session) — zkouší tedy krok 1, pak rovnou
kroky 3–4. Krok 2 (claude-in-chrome) je dostupný jen když kontrolu dělá
Claude Code lokálně.

### Po nalezení nového čísla
1. Vytvořit `slug` pro vydání (`{RRRR}-{MM}`, resp. `{RRRR}-{MM}-{MM}` pro
   červenec–srpen dvojčíslo, např. `2026-09`).
2. Stáhnout PDF do `noviny/Data/PN {rok}/{slug}.pdf` (přímý `curl`, bez bot
   ochrany — viz výše), případně přes `noviny/download.py` po
   doplnění záznamu do `noviny/pecky-noviny.json`. Pak **nahrát do R2**:
   `python3 noviny/upload-r2.py` (PDF nejsou v gitu, bez nahrání odkaz
   na webu nefunguje).
3. Extrahovat text (`pdftotext -layout`) a přidat `edition` objekt do
   `noviny/pecky-noviny.json` (`label`, `year`, `url`, `file`, `slug`,
   `pages`, `page_count`) a zvýšit `meta.editions_count`/`meta.pages_total`.
4. Vygenerovat/uložit náhled obálky do `noviny/img/{slug}.jpg`.
5. Spustit `noviny/render_pages.py` — vygeneruje náhledy všech stran
   nového vydání do `pages/{slug}/` (idempotentní, existující vydání
   přeskočí, takže stačí spustit bez parametrů).
6. Přidat kartu do příslušné roční sekce v `content/zpravodaj.html`
   (`.noviny-card`) — **do `.noviny-latest-card` (viz krok 7), ne do gridu.** Karty v rámci roku jdou
   sestupně, nejnovější měsíc nahoře (prosinec → leden); přidání na konec
   by pořadí rozbilo. Roční sekce samy jsou taky sestupně (nejnovější rok
   navrchu) — nový rok se tedy vkládá jako úplně první `<h3>`/`.noviny-grid`
   pod `<div id="noviny-results"></div>`. Perex (`p.lede`) je jen jeden: vydavatel + odkaz na archiv v PDF a redakci; součet vydání stránka nemá;
   počet v placeholderu hledání („Prohledat N vydaných čísel“) se bere
   z `meta.editions_count` za běhu — stačí spustit `python3 scripts/build.py`.
7. **Přesunout „Poslední číslo"** (viz „Zobrazení v panelu" výše): starou
   kartu z `.noviny-latest-card` vložit jako první do `.noviny-grid` roku
   a do `.noviny-latest-card` dát kartu nového vydání a v nadpisu přepsat chip (`data-date` + text „vyšlo d. m. RRRR“;
   datum z hex prefixu názvu PDF).
8. Ověřit datum poslední aktualizace v odkazu na zdroj archivu v
   `content/zpravodaj.html` (hledat text „Zdroj: … archiv PDF
   zpravodaje").
9. **Zkontrolovat tiráž: redakci a redakční radu.** U každého nového čísla
   přečíst z textu poslední strany (`pages[-1]` v `pecky-noviny.json`, řádky
   „Redakční rada:" a „Redakce:") jména a porovnat je s aktuální poslední
   redakcí na stránce `/noviny/redakce.html` (karta „Redakce Aleny Brantové":
   redakce Alena Brantová, rada Petr Zavřel, Jana Kusá, Miroslav Hartman).
   **Při jakékoli změně** (jiná redaktorka, přidané/odebrané jméno v radě,
   změna e-mailu nebo kontaktu) to uživateli výslovně oznámit na začátku
   výpisu změn: co tiráž uvádí, v čem se liší od stránky a ve kterém čísle.
   Stránku `redakce.html` ani adresář Lidé v tomhle kroku bez pokynu
   nepřepisovat. Beze změny: do výpisu napsat „tiráž: redakce a rada beze
   změny".
10. **Projít všechny strany a vyhledat plakáty a propozice** (i ty, které
    zabírají jen část stránky: rámeček v článku, inzertní blok, pozvánka
    pod textem). Plakát je obrázek, takže `pdftotext` z něj nic nevrátí
    a podle textu stránky se žádná strana nevyřazuje.
    - Každou stranu vyrenderovat z PDF ve 110–150 DPI (`pdftoppm -r 110
      -jpeg`) do scratchpadu (do repa ne; náhledy v `pages/` mají 40 DPI
      a drobný text se z nich nepřečte) a prohlédnout celou, ne jen
      stránky s málo textem.
    - Kandidát je rámeček nebo blok s datem, časem nebo místem, logem
      pořadatele, slovy „zve“, „pozvánka“, „propozice“, „přihlášky“, nebo
      s pravidelným rytmem („každý pátek od 18:30“). Inzerát bez data
      (např. „Bazar knih stále pokračuje“) se jen zmíní v `note` existující
      akce.
    - Fulltext slouží jen jako kontrola: stránky s velmi málo textem
      (strana s plakáty v čísle 10/2026 měla 599 znaků) a data po dnešku
      v textu. Nikdy nesměřuje k vyřazení strany.
    - Nalezené plakáty zpracovat podle sekce „Detailní postup: akce z plakátu“ v `kalendar/README.md`
      (text po výřezech přes `zoom`, porovnání s `akce.json`, jedna akce =
      jeden záznam). Doklad: `source: pecky-noviny`, `kind: zpravodaj`,
      `url` PDF s `#page=N`, `label` „Pečecké noviny RRRR/MM, str. N — …“,
      `published` podle hex prefixu názvu PDF. Je-li akce i na pecky.cz,
      zůstává ten doklad na prvním místě. Existující doklady s „číslo
      novin neuvedeno“ upřesnit na konkrétní číslo a stranu.
    - Do výpisu seznam nálezů po stranách: strana, název, stav (už
      v kalendáři / doplněno / nová / bez data / proběhlo). Strana bez
      plakátu se uvede jako „prohlédnuto, bez plakátu“.
    - Po zápisu `python3 kalendar/scripts/update-kalendar.py` (sám
      synchronizuje Google Kalendář), řádek Kalendář ve „Stav sekcí“.
11. **Doplnit článek o zasedání zastupitelstva** do `noviny/zastupitelstvo.json`
    (viz „Pečecké noviny vs. DoPeček.cz“), vyrenderovat výřez
    `python3 noviny/zastupitelstvo.py` a zkontrolovat ho okem.
12. **Spustit `python3 scripts/build.py`** (na konci kontroly). Promítne se
   tím i banner Pečeckých novin na Domů: počet vydání v nadpisu („N vydání
   novin v archivu“) a obálka nejnovějšího čísla se berou z
   `pecky-noviny.json` při buildu, ručně se nepíšou. Bez buildu zůstane
   na Domů starý počet i stará obálka.

Vyhledávání (včetně náhledů stránek z kroku 5) se generuje za běhu z
`pecky-noviny.json` — žádný další ruční krok navíc, stačí krok 3.

### Doplnění dávky z lokálního archivu (TEMP/)
Když uživatel dodá další skupinu PDF mimo pecky.cz, postup:

1. Soubory čekají v `noviny/TEMP/{rok}/*.pdf` — **struktura ani
   pojmenování souborů nejsou garantované** (dvě dosavadní dávky měly
   každá jiný formát názvu, viz „Stav archivu" výše). Nejdřív se podívat,
   jak jsou pojmenované, a podle toho napsat/upravit parsovací regex
   (měsíc/rok z názvu souboru, ne z cesty ani obsahu).
2. Pro každý soubor: `slug` = `{RRRR}-{MM}` (`{RRRR}-{MM}-{MM}` pro
   dvojčíslo — **ověřit z názvu, jestli jde skutečně o dvojčíslo, ne
   předpokládat** — červenec/srpen bývají v různých letech samostatně
   i spojeně, viz mezery výše).
3. Zkopírovat PDF do `Data/PN {rok}/{slug}.pdf` (a nahrát do R2 přes
   `noviny/upload-r2.py`), extrahovat text `pdftotext -layout`
   (normalizace: ořezat okraje řádků, sloučit vícenásobné mezery, zahodit
   prázdné řádky — viz co dělal skript použitý pro dávku 2016–2019).
4. Vygenerovat obálku (`pdftoppm -r 46 -jpegopt quality=75 -f 1 -l 1`) do
   `img/{slug}.jpg`.
5. Přidat `edition` objekt (`label`, `year`, `url: null`, `file: null`,
   `slug`, `pages`, `page_count`) do `pecky-noviny.json`, přepočítat
   `meta.editions_count`/`meta.pages_total`.
6. Spustit `render_pages.py` (doplní náhledy stránek pro nová vydání,
   idempotentní).
7. Doplnit kartu do `content/zpravodaj.html` (`href` rovnou na
   `noviny/Data/PN {rok}/{slug}.pdf`, ne na pecky.cz — url je `null`).
   **Pořadí: karty v rámci roku sestupně (nejnovější měsíc nahoře,
   prosinec → leden), roční sekce (`<h3>`/`.noviny-grid`) taky sestupně
   (nejnovější rok navrchu)** — u nové kompletní dávky (např. 2012–2015)
   to znamená vložit celé roky na správné chronologické místo mezi
   stávající `<h3>` roky, ne za poslední existující sekci. Do společné
   „Zdroj: lokální archiv…" poznámky pod gridem aktualizovat celkový
   počet a rozsah let a upravit `<meta name="description">`, pak spustit
   `python3 scripts/build.py` (aktualizuje i počet vydání a obálku v
   banneru na Domů). Počet v placeholderu hledání se
   dopočítává automaticky z `pecky-noviny.json`.
   (Přesně tímhle postupem byla 14. 9. 2026 doplněna dávka 2012–2015 — viz
   „Dávka 2012–2015" výše.)
8. Ověřit, že `.hit-card` fallback na lokální PDF funguje i pro nová
   vydání (`h.ed.url || 'noviny/Data/PN%20' + h.ed.year + '/' + h.ed.slug + '.pdf'`
   v `content/zpravodaj.html`) — u dosavadních dávek už to
   funguje, nová vydání jen musí mít `url: null`. **Mezera v `PN {rok}`
   musí být v URL/href jako `%20`**, ne doslovná mezera (prohlížeč ji
   sice u kliknutí obvykle dokáže domyslet, ale `fetch()` a některé
   nástroje ne — viz „Kde co je" výše).
9. Smazat `TEMP/` (obsah je beze zbytku v `Data/`) a jednorázový
   zpracovávací skript, pokud byl napsaný jako samostatný soubor.

## Obrázek pro sociální sítě (`/noviny/insta.html`)

Nástrojová stránka jako `/jednani/insta.html` a `/kalendar/insta.html`: bez hlavičky
a patičky, noindex, mimo sitemapu, tlačítka Uložit/Sdílet (PNG 3:4, 9:16; výchozí 3:4).
Obsah je zelený banner Pečeckých novin z Domů (`_dash_noviny()` ve `scripts/build.py`,
vkládá se přes `{{NOVINY_INSTA}}`), takže se po novém vydání aktualizuje sám při buildu.
Zdroj: `content/noviny-insta.html`. Odkaz je sdílecí ikona vedle nadpisu „Poslední číslo“
v `content/zpravodaj.html`. Automatické publikování příspěvku při novém čísle
(denní ranní kontrola, bez jednotlivého schválení) řídí
`jednani/instrukce-prispevek-na-socialni-site.md`, tady se neduplikuje.

## Pečecké noviny vs. DoPeček.cz (`/noviny/zastupitelstvo.html`)
Podstránka Pečeckých novin (odkaz ze „Související“ na `/noviny/`, bez položky v menu).
Ke každému zasedání zastupitelstva ukazuje článek z rubriky Z radnice („N. zasedání
Zastupitelstva města Pečky v roce RRRR“, podepsaný tajemnicí): nadpis s číslem novin
a stranou (odkaz na PDF), vlevo výřez ze stránky, vpravo bílá karta s náhledem článku jako v detailu jednání
(titulek a perex z bloku „Článek“ v `jednani/shrnuti/…-zastupitelstvo.md` + tlačítko „Celý článek“ → `/jednani/<RRRR-MM-DD>-zastupitelstvo/`;
bez titulku článku zůstává záložní widget „Ze zastupitelstva“ z Domů: témata, avatary, odkaz na jednání; bez počtu usnesení a bez odkazu na YouTube).

- **Odkaz v detailu jednání:** ke každému záznamu v `zastupitelstvo.json`, jehož výřez
  `noviny/zastupitelstvo/ZM-<datum>.jpg` existuje, build přidá do `jednani/<datum>-zastupitelstvo/data.json`
  pole `noviny_clanek` a v detailu jednání se ve „Zdrojích“ objeví odkaz „Článek v Pečeckých novinách“.
  Otevře celoobrazovkové okno s výřezem a tlačítkem „Zavřít“ (`jNovinyClanekOkno()` v `assets/jednani-detail.js`).
  Nový výřez tedy stačí přidat do `zastupitelstvo.json`, vyrenderovat a spustit build; nic dalšího se needituje.
- **Zdroj dat:** `noviny/zastupitelstvo.json` (pole `clanky`: `zm` = datum zasedání,
  `issue` = slug čísla, `page`, `crop` = výřez v bodech PDF, volitelně `mask` =
  obdélníky přebarvené bíle — vždy, když do výřezu zasahuje blok, který evidentně nepatří k článku o zasedání: plakát, inzerát, omluva apod.). Widget a stránku
  skládá `render_noviny_zastupitelstvo()` v `scripts/build.py` z tohoto souboru
  a z `jednani/pecky-jednani.json`; šablona je `content/zastupitelstvo.html`.
- **Výřezy:** `python3 noviny/zastupitelstvo.py [RRRR-MM-DD …]` je vyrenderuje z PDF
  v `Data/` (200 DPI) do `noviny/zastupitelstvo/ZM-RRRR-MM-DD.jpg`. Souřadnice
  výřezu se zjistí z `pdftotext -bbox` (nadpis a podpis „Pavlína Nepovímová“),
  výsledek vždy zkontrolovat okem.
- **Při novém čísle novin** (krok v „Po nalezení nového čísla“): vyhledat článek o zasedání
  (`pdftotext` na „zasedání Zastupitelstva“, jinak projít strany Z radnice),
  doplnit záznam do JSON, pustit skript, `python3 scripts/build.py`.
- **Rozsah a mezery:** články z let 2025 a 2026 (2026: 1., 2., 4., 5., 6., 7. zasedání; 2025:
  1., 3., 4., 5., 6. zasedání). Články o 3. zasedání 2026 (25. 5. 2026; čísla 5/2026
  a 6/2026) a o 2. zasedání 2025 (2. 4. 2025; čísla 4/2025 a 5/2025) se v textu nenašly;
  roky před 2025 nejsou projité.

## Samostatná stránka (zaniklo migrací 30. 8. 2026)
Dřív (do 30. 8. 2026) existovala vedle panelu v hlavním webu i samostatná,
nezávisle otevíratelná stránka `noviny/index.html` se stejným
obsahem, ale bez hlavičky/navigace hlavního webu — duplicitní kód, který
šlo snadno rozjet (JS hledání muselo zůstávat ručně synchronizované mezi
oběma soubory). Migrace na vícestránkový web
tenhle problém odstranila: `noviny/index.html` byl smazán, veřejná
stránka `/noviny/` se teď generuje ze stejného `content/zpravodaj.html`,
který vidí i tenhle dokument výše — žádná ruční synchronizace dvou kopií
JS logiky (`jStripDiacritics`, `jNorm`, `jHighlight`, `nRunSearch` apod.)
už není potřeba, `jStripDiacritics`/`jNorm`/`jHighlight`/`jEscapeHtml`
navíc teď žijí sdíleně v `assets/helpers.js`.

## Co NEPSAT do této sekce
- Odhadovaná nebo rekonstruovaná témata čísel, která nebyla fyzicky
  nalezena (žádné vyplňování mezer domněnkou)
- Interpretace/komentář k obsahu novin nad rámec věcného shrnutí témat

## PDF v Cloudflare R2

PDF mají 1,9 GB a publikovaný web na GitHub Pages smí mít nejvýš 1 GB.
Proto je vydává Worker `noviny/worker/`
(`https://pecky-noviny.dopecek.workers.dev`) z bucketu R2 `pecky-noviny`
na stejných cestách (`/noviny/Data/…`). Limity free tarifu (stav
k 23. 12. 2026): 10 GB úložiště, 1 mil. zápisů a 10 mil. čtení měsíčně,
přenos dat zdarma; Worker 100 000 požadavků denně.

- Adresu drží `PDF_BASE_URL` v `assets/common.js`: build přepíše odkazy
  na PDF v HTML, odkazy skládané JavaScriptem přepíše `assets/common.js`
  a odkazy vedoucí odjinud přesměruje `404.html` (až PDF na webu nebudou).
  Prázdná hodnota = zpět na PDF z webu.
- **Každé nové číslo** po uložení do `Data/` nahrát:
  `python3 noviny/upload-r2.py` (eviduje `noviny/r2-manifest.json`),
  kontrola `python3 noviny/upload-r2.py --overit <adresa Workeru>`.
- Nasazení Workeru po úpravě: v `noviny/worker/`
  `../../peckybot/worker/node_modules/.bin/wrangler deploy`.
- **PDF nejsou v gitu** (`.gitignore`): originály leží v R2 a v pracovním
  klonu v `noviny/Data/`. Čerstvý klon je nemá; stáhnout je lze z adresy
  Workeru (seznam v `noviny/r2-manifest.json`). `r2-manifest.json` se
  commituje s každým novým číslem.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy Muse drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-noviny-check`

### Kontrola nových vydání Pečeckých novin

#### Postup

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

#### Poznámka k prostředí

Jeden z kroků (druhý pokus o archivní rozcestník na pecky.cz) potřebuje
`claude-in-chrome` — skutečné Chrome s **připojeným** rozšířením. Není
k dispozici automaticky ani v lokální relaci: když rozšíření není
připojené nebo nereaguje, tenhle krok přeskoč a pokračuj dalším zdrojem
podle README (stejně jako cloudová kontrola, která `claude-in-chrome`
nemá vůbec). Do shrnutí napiš, které zdroje se zkusily a které
přeskočily.

#### Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu; při novém vydání je build povinný — přepíše počet
vydání a obálku v banneru Pečeckých novin na Domů), přepsaný řádek Pečecké noviny v tabulce
`README.md` → „Stav sekcí" (datum kontroly vždy, datum změny a „Co
naposledy" jen při novém vydání), a výpis změn po
souborech. „Zkontrolováno, beze změny" je platný výsledek — nikdy
o sekci nemlčet.
