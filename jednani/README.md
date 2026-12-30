# Archiv jednání města Pečky (usneseni.cz)

Lokální strojově čitelný archiv všech veřejných jednání orgánů města Pečky
z https://mesto-pecky.usneseni.cz/verejne/ — pozvánky, zápisy, jednotlivá
usnesení a hlasování, se zachovanými relacemi. Viz [SPEC.md](SPEC.md) (zadání
a rozhodnutí původního jednorázového exportu),
sekce „Detailní postup: kontroly usneseni.cz“ níže v tomto README
(aktuální postup pro průběžné doplňování nových jednání přes Claude in Chrome)
a sekce „Detailní postup: katastr a parcely“ níže v tomto README (katastr,
tabulky Pozemky).
Pravidla textových popisků příspěvků o jednání na sociální sítě:
[instrukce-prispevek-na-socialni-site.md](instrukce-prispevek-na-socialni-site.md).

## Umístění souborů
Všechny soubory týkající se sekce Jednání (index pro fulltextové hledání,
kompletní datový snímek, referenční dokumenty, skripty) patří do
`jednani/`, ne do kořene repa ani do `data/` — i nově vznikající.
Jediná výjimka: zobrazení sekce žije v `content/jednani.html` (od migrace
na vícestránkový web 30. 8. 2026) — needit vygenerovanou veřejnou stránku přímo, jen `content/jednani.html`
a pak spustit `scripts/build.py`. Dřívější samostatná stránka
`jednani/index.html` (kopie bez hlavičky hlavního webu) migrací
zanikla — nahradila ji plnohodnotná veřejná stránka `/jednani/`.

**První kompletní export: 2026-08-04** — 281 jednání (243 Rada, 38
Zastupitelstvo, 2021–2026), 2 731 usnesení vč. detail-stránek, 2 846 hlasování;
číselné řady bez děr, verbatim audit bez odchylek. Souhrnná zpráva `data/report-2026-08-04.md` se nedochovala.

## Výstup

Pozor na cesty: `data/`, `work/` a `logs/` níže jsou složky **scraperu**
na stroji, kde běží (`/Users/sigy/Projects/Pečky`, viz `SPEC.md`), ne
složky tohoto repa — kořenová `data/` v repu neexistuje. Do repa se
z toho přenáší jen snímek archivu, a to rovnou do `jednani/`
(dnes `jednani/archive/` — snímek z 4. 8. 2026 rozdělený na jeden soubor na jednání
+ `index.json`, viz `scripts/archive_split.py`).

- `data/archive-YYYY-MM-DD.json` — kompletní datovaný snímek (jeden soubor)
- `data/report-YYYY-MM-DD.md` — report křížových kontrol a anomálií
- `work/` — surové HTML/PDF každé stažené stránky (auditní ground truth,
  checkpointy pro resume), `work/fetch-log.jsonl` — log každého requestu
- `logs/run-*.jsonl` — strukturované logy běhů

## Struktura archivu (zkráceně)

```jsonc
{
  "export": { "exported_at", "source", "tool_version", "listing_pages", "counts" },
  "meetings": [{
    "uuid",                        // primární klíč jednání (z webu)
    "status": "ok",
    "body_type_raw": "Rada" | "Zastupitelstvo" | …,
    "label_raw": "27/2026 (20. 7. 2026)",   // verbatim z výpisu (vč. NBSP)
    "number": 27, "year": 2026, "date_iso": "2026-07-20",  // normalizace VEDLE originálu
    "links": { "invitation", "minutes", "signed_minutes_pdf", "resolutions", "audio" },   // ruční doplněk `souvisejici: [{label, url}]` (příspěvek města na Facebooku k jednání) se zobrazí mezi „Zdroje“ v detailu jednání
    "link_texts": { … },           // texty odkazů z výpisu

    // Každý dokument nese status + url + fetched_at.
    // status: "ok" | "site_error" (web dokument neumí vydat; error = flash
    // zpráva serveru) | "missing_on_site" (odkaz na webu není)
    "invitation":  { "status", "url", "fetched_at", "pages", "full_text" }, // text z PDF
    "minutes": {                   // zápis
      "status", "url", "fetched_at",
      "title_raw", "date_raw", "date_iso", "time_raw",
      "presence": { "pritomni": {"count","names","raw"}, "omluveni", "nepritomni",
                     "predsedajici", "quorum_raw", "raw_text" },
      "agenda_items": [{           // body programu
        "number", "title_raw", "heading_raw", "predkladatel",
        "votes": [{ "pro": {"count","names","raw"}, "proti", "zdrzel_se", "nehlasoval",
                    "result_raw", "adopted_resolution_number", "raw_text" }],
        "resolution_numbers_mentioned": [],   // vč. odkazů na starší usnesení
        "raw_text"                 // celý bod verbatim
      }],
      "header_raw", "full_text"    // celý zápis verbatim
    },
    "resolutions": { "status", "url", "fetched_at", "items": [{  // jednotlivá usnesení
      "number_raw": "UR-254-27/26",
      "detail_id": 146294,        // stabilní numerické ID z webu
      "detail_url",
      "agenda_item_raw", "text_verbatim", "cell_text_raw",
      "date_raw", "date_iso", "responsible_raw", "deadline_raw",
      "vote": { "pro": {"count","names","raw"}, "proti", "zdrzel_se", "raw_text" },
      "detail": {                  // z detail-stránky usnesení (fáze B)
        "number_raw", "text_verbatim", "typ_raw", "zodpovida_raw",
        "prijato_raw", "prijato_date_iso", "prijato_meeting_label",  // "27/2026"
        "termin_raw", "ukonceno_raw", "ukonceno_date_iso", "fields_raw"
      }
    }]}
  }],
  "validation": { "counts", "series_gaps" },
  "anomalies": []                  // vše, co neodpovídalo očekávané struktuře
}
```

**Relace:** usnesení jsou vnořena pod jednání (uuid). Hlasování v zápisu nese
`adopted_resolution_number` → číslo usnesení. `resolution_numbers_mentioned`
zachycuje odkazy i na usnesení jiných jednání (revokace apod.).
`names` u hlasování: jmenovitě u zastupitelstva, `null` u rady (web uvádí jen počty).

## Načítání: seznam, stránka jednání a hledání (odvozená data)

Zdrojem pravdy zůstává šest souborů (`pecky-jednani.json`, `vybory.json`, `komise.json`,
`skolska-rada.json`, `starsi-jednani.json`, `noviny-jednani.json`). Z nich `_jednani_slozky()`
v `scripts/build.py` při každém buildu odvozuje (soubory se zapisují jen při změně obsahu,
**needitovat**):

- `jednani/<RRRR-MM-DD-typ>/data.json` — jedno jednání: `id`, `legacy_id` (staré id
  `typ-RRRR-MM-DD`), `zdroj_dat`, původní záznam beze změny v `meeting`, témata (`temata`),
  začátky bodů v přepisu (`prepis_zacatky`), `zruseno` (čísla usnesení tohoto jednání, která
  později někdo revokoval), `vybor_odkazy` (u bodů Rady/ZM o zápise z jednání výboru jednání
  výboru od minulého zasedání) a `sousedi` (předchozí a další jednání stejného typu).
- `jednani/seznam/jednani-RRRR.json` — záznamy pro karty v seznamu (bez programu a usnesení)
  po letech, `jednani/seznam/index.json` (přehled let), `jednani/seznam/hledani-RRRR.json`
  (program, usnesení a texty pro fulltext) a `jednani/seznam/odkazy.json` (typ, číslo a datum
  Rady a ZM pro zmínky „ZM 6/2026“ v `jLoadRefs()`).
- `jednani/<RRRR-MM-DD-typ>/index.html` — **stránka jednání** (viz níže).

Typ v názvu složky: `rada`, `zastupitelstvo`, `financni-vybor`, `kontrolni-vybor`,
`sportovni-komise`, `kulturni-komise`, `stavebni-komise`, `pracovni-skupina`, `sbor`,
`skolska-rada`. Dvojice datum + typ je jedinečná (build při kolizi skončí chybou).

**Seznam `/jednani/`** (`content/jednani.html`) stáhne `index.json` a všechny roční soubory
(asi 70 KB gzip), vykreslí nejnovější rok a starší roky přidává při rolování (`jDalsiRok()`,
`IntersectionObserver`). Karta je odkaz na stránku jednání; klik kamkoli do karty ji otevře.
Texty pro hledání (`hledani-RRRR.json`, asi 1 MB gzip) se stahují až při prvním hledání
(`jNactiHledani()`). Hash `#rada`, `#zastupitelstvo`, `#hledat=…` dál nastavuje filtr a hledání.

**Hledání v přepisech:** s prvním hledáním se souběžně stahují i `prepisy/body/<id>.json`
všech jednání uvedených v `prepisy/body/zacatky.json` (asi 1,5 MB po stažení, `jNactiPrepisy()`
v `content/jednani.html`); shody z programu a usnesení jsou vidět hned, přepisy se doplní.
Za každý bod vznikne nejvýš jedna karta (první odstavec se všemi hledanými slovy) s odkazem
`/jednani/<id>/#bod-N&p=<odstavec>&q=<dotaz>`, který otevře přepis, doroluje na odstavec
a zvýrazní slova (`jOdstavecPrepisu()`). Nové přepisy se do hledání zahrnou samy.

**Stránka jednání** `/jednani/<id>/` je vyskakovací okno jako detail osoby (šablona
`content/jednani-detail.html`, bez hlavičky a patičky, `a.overlay-close` vrací o krok zpět).
V HTML je titulek, popis, témata a program pro vyhledávače; obsah vykreslí `jednaniStranka()`
z `data.json` ve stejné složce. Bod programu má adresu `#bod-N`. Zápis do adresy při otevírání
bodů dělá `history.replaceState` (`jHashBodu()`).
Odkazy ve tvaru `/jednani/#rada-2026-11-30` (i `…-bod-7`, `…-video`) z cizích stránek
přesměruje seznam na novou adresu (`jRouteHash()`); nový odkaz se tvoří jako
`/jednani/2026-11-30-rada/`, v JS přes `jUrlJednani(id)`, ve skriptech z id
`typ-RRRR-MM-DD` jako `/jednani/{id[-10:]}-{id[:-11]}/`.

**Sdílený kód** vykreslení detailu a ovládání bodů (klávesy ←/→, swipe, přepis, přehrávač)
je v `assets/jednani-detail.js`; používá ho stránka jednání a seznam (formátování karet).
Usnesení se k bodům programu párují nejdřív přesnou shodou textu (`jTextClean`), podobnost
`jTextSim` se počítá jen u zbytku; děje se to jen pro jednání, jehož stránka je otevřená
(`jPripravJednani()`).

## Časové značky videa (`agenda[].video_ts`, `video_url`)

Od jednání ZM 2/2025 (2. 4. 2025) přikládá Město Pečky k YouTube záznamu
zasedání **kapitoly** — timestampy jednotlivých bodů programu v popisku
videa. Doplněno 20. 8. 2026 do lehkého souboru `pecky-jednani.json`
(ne do `archive/`), jen pro Zastupitelstvo — Rada video
nemá.

**Není to jednorázová akce.** Zápis a YouTube odkaz se u jednání typicky
doplní v různých bězích kontroly (zápis dřív, video až s odstupem) —
kontrola „má jednání zápis i video, ale chybí mu `video_ts`?" se proto
opakuje při každém běhu, viz
sekce „Detailní postup: kontroly usneseni.cz“ níže v tomto README
→ krok 7.

**Extrakce (přes Claude in Chrome):**
1. Pro jednání s `links.youtube` otevřít video, z `window.ytInitialPlayerResponse
   .videoDetails.shortDescription` vytáhnout řádky ve tvaru `H:MM:SS Text`
   (regex `^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*)$`).
2. Z textu kapitoly vyparsovat číslo bodu programu — obvykle na začátku
   (`N. Text`), někdy s prefixem `Úvod, N. …`, někdy dva body na jednu
   kapitolu (`N., M. Text` nebo `N. Text + M. Text`) — pak stejný čas patří
   oběma bodům. Číslo kapitoly v popisku **neodpovídá vždy chronologickému
   pořadí** ani číslu předchozí kapitoly (rada/zastupitelstvo body občas
   probírá v jiném pořadí, než jsou v programu) — parsovat vždy podle
   extrahovaného čísla, ne podle pořadí řádků.
3. Spárovat podle čísla bodu (`agenda[].n`) s jednáním v `pecky-jednani.json`,
   doplnit `video_ts` (sekundy) a `video_url` (`https://youtu.be/<id>?t=<sekundy>`).
   Ne všechny body mají vlastní kapitolu (výjimečně YouTube kapitolu
   nedostanou — necháno bez `video_ts`).
4. Jednání před 2/2025 (celé 2022–2024 a ZM 1/2025) kapitoly v popisku
   nemají vůbec — `shortDescription` obsahuje jen jednořádkový název.

**Pozor — účel tohoto pole:** `video_ts`/`video_url` slouží jen k odkazu
„▶ video" na konkrétní místo v záznamu (kde existuje). Zobrazený ČAS
u bodu programu ve výpisu jednání z tohoto pole **nevychází** — původně tak
bylo (chybně) zadáno a implementováno 20.–21. 8. 2026, protože YouTube
kapitoly nejsou totéž co skutečná délka projednávání bodu. Opraveno
21. 8. 2026 — viz `duration_seconds` níže.

**Pro budoucí automatizaci:** při každém novém jednání ZM s YouTube odkazem
zopakovat tento postup (stačí otevřít video a přečíst
`ytInitialPlayerResponse.videoDetails.shortDescription`, žádné klikání není
potřeba). Pokud by šlo získat YouTube Data API klíč, `videos.list` s
`part=snippet` vrátí totéž programově bez prohlížeče — vhodné pro plnou
automatizaci bez GUI Chrome.

## Délka jednání a délka projednávání bodu (`duration_seconds`)

Opraveno 21. 8. 2026 — nahrazuje původní `video_duration_seconds`/`video_ts`
jako zdroj zobrazeného času (to pole popisovalo jen dostupnost/pozici videa,
tedy jen ~30 zasedání Zastupitelstva). Správný zdroj je **skutečná
zaznamenaná délka ze zápisu**, dostupná pro VŠECHNA jednání — radu
i zastupitelstvo, s videem i bez něj.

Zdroj: text zápisu obsahuje u každého jednání přesné časové značky
(`minutes.full_text` a `minutes.agenda_items[].raw_text` ve velkém
`archive/`, případně přímo stránka `/verejne/<uuid>/zapis/`):
- `Jednání zahájeno DD.MM.RRRR v HH:MM:SS` / `Jednání ukončeno DD.MM.RRRR
  v HH:MM:SS` → rozdíl = `meetings[].duration_seconds`. Pozor na tvar „ve"
  místo „v" před některými hodinami (české skloňování, např. „ve 21:04:14").
- U každého bodu programu: `Projednávání bodu bylo zahájeno v HH:MM:SS` /
  `...ukončeno v HH:MM:SS` → rozdíl = `agenda[].duration_seconds`. Párovat
  podle čísla v `(bod číslo N)` z nadpisu bodu, NE podle pořadí v zápisu —
  pořadí projednávání se od pořadí v programu občas liší (stejně jako
  u `video_ts` výše).
- Body, které byly odloženy („Projednání bodu bylo odloženo.") nebo mají
  prázdný `raw_text`, žádnou časovou značku nemají — bez `duration_seconds`,
  nic se nedopočítává ani nevymýšlí.

Pokrytí k 21. 8. 2026: 283/285 jednání (2 nejnovější — Zastupitelstvo 5/2026,
Rada 30/2026 — mají zatím jen pozvánku, zápis ještě neexistuje), 3998/4046
bodů programu (zbytek odloženo nebo bez zaznamenaného textu). 281/281 jednání
zdrojováno z `archive/`; 2 nejnovější tou dobou v archivu
chybějící jednání (Rada 28/2026, 29/2026) doplněna ručně stejným rozborem
přímo ze stránky `/verejne/<uuid>/zapis/`.

**Zobrazení na webu:** formát `NhMMmin` (např. „2h:14min"), pod hodinu jen
`Mmin` (např. „45min") — opraveno 21. 8. 2026 z původního `h:mm`. Čas u bodu
programu je na konci řádku bodu, PŘED odkazem na video (pokud pro daný bod
existuje — `video_url`/`video_ts` beze změny, pořád jen pro odkaz, viz výše).
Délka celého jednání je na konci sbaleného řádku jednání s prefixem „schůze
trvala: …", oddělená znakem „ · " od počtu přítomných členů (`sešlo se N
z/ze M …`) a od případného odkazu na video. Zdrojová funkce:
`jFormatDuration`/`jFormatItemTime` v `content/jednani.html`. Sbalený
řádek se od 21. 8. 2026 už u prvního jednání v seznamu automaticky
nerozbaluje — všechna jednání startují sbalená.

**Pro budoucí automatizaci:** u každého nového jednání dohledat totéž z jeho
`zapis/` stránky stejným rozborem a doplnit `duration_seconds` na úrovni
jednání i jednotlivých bodů do `pecky-jednani.json`.

**Nejdéle projednávaný bod (🔥, od 23. 9. 2026):** bod programu s nejvyšším
`duration_seconds` v rámci jednání dostane u svého času ve výpisu předponu
„🔥 " (`🔥 2h:14min`). Počítá se za běhu z dat, která už
v `pecky-jednani.json` jsou — žádné nové pole, žádný ruční krok při
doplňování jednání. Podmínka: jednání musí mít aspoň dva body s vyplněným
`duration_seconds`, jinak by "nejdelší" u jediného časovaného bodu nic
neříkalo (viz konvence webu o nepřehánění). Při shodě více bodů na stejné
maximální délce dostanou 🔥 všechny. Zdrojová funkce: `jRenderAgendaList`
v `content/jednani.html` (`maxDuration`/`isLongest`).

**Žebříček odpracovaných hodin (`/jednani/odpracovano.html`, od 30. 9. 2026):**
statická podstránka se 23 zastupiteli z volebního období 2022–2026
seřazenými podle počtu jednání (rada, ZM, výbory, komise, školská rada),
s odpracovanými hodinami (součet `duration_seconds`, u komisí a výborů
`time`–`time_end`; jednání bez času se do hodin nepočítají, jen se
vykážou) a štítkem „Člen rady"/„Zastupitel". Ruční snímek k 30. 9. 2026,
ne živý `fetch()`. Sekce „Ti další" je
rozbalovací. Odkázaná z `/jednani/` („Související:").

## Účast na jednání (`attendance.present`, `attendance.total`)

Doplněno 21. 8. 2026 pro zobrazení "sešlo se N z/ze M radních/zastupitelů"
ve sbaleném řádku výpisu. Zdroj: `minutes.presence.pritomni.count` a
`minutes.presence.quorum_raw` (věta „Přítomno je N (z M) členů…") ve velkém
`archive/` — pro 281/283 tehdy existujících jednání. Pozor:
`quorum_raw` uvádí `z M` jen když je M jiné než celý sbor; jinak jen počet
přítomných — celkový počet (`total`) proto dopočítat z pevné velikosti
orgánu (Rada = 7, Zastupitelstvo = 21; ověřeno konstantní napříč celým
obdobím 2021–2026 ve všech 281 záznamech, kde byl výslovně uveden). Dvě
nejnovější jednání (Rada 28/2026, 29/2026), která v datovaném archivu ještě
nebyla, doplněna ručně z jejich `zapis/` stránky.

**Pro budoucí automatizaci:** u každého nového jednání dohledat totéž z jeho
zápisu (`minutes.presence` v přírůstkovém přeparsování, nebo věta „Přítomno
je…" na stránce `/verejne/<uuid>/zapis/`) a doplnit `attendance` do
`pecky-jednani.json`.

## Jmenovité obsazení (`attendance.present_names`, `attendance.absent_names`)

Doplněno 21. 8. 2026 pro řádek s avatary účastníků nad seznamem bodů
programu v rozbalené položce jednání. Zdroj: `minutes.presence.pritomni.names`
(→ `present_names`) a `minutes.presence.omluveni.names` +
`minutes.presence.nepritomni.names` sloučené dohromady, každé se štítkem
`note` („omluven"/„nepřítomen") (→ `absent_names`, tvar
`[{"name","note"}]`) — web request žádal jen binární Přítomni/Nepřítomni,
proto omluvení a nepřítomní bez omluvy nejsou v UI rozlišeni jinak než
`note` v tooltipu. Pokrytí stejné jako u `duration_seconds` (283/285 —
2 nejnovější jednání ručně, 2 budoucí naplánovaná jednání zápis ještě
nemají). Zobrazení: `.people-avatars`/`.av-init` — stejný vizuální styl
jako sloupec „lidé" u tabulek volebních uskupení (barevný kroužek
s iniciálami, celé jméno v `title`), tady jednotnou barvou (bez vazby na
politické uskupení). Nepřítomní jsou na konci řádku za oddělovací
svislou linkou (`.attendance-sep`) a mají poloviční krytí (`.av-absent`).
Iniciály generuje `jInitials()` — odfiltruje běžné tituly (Ing., Mgr.,
Bc. …) a vezme první písmeno křestního jména a příjmení.

**Pro budoucí automatizaci:** u každého nového jednání doplnit
`present_names`/`absent_names` stejným rozborem prezence jako u
`attendance.present`/`total` výše.

## Průběžná prezence (`attendance.changes`)

Doplněno 9. 9. 2026. Zápis vedle úvodní prezence zaznamenává i každý
příchod, odchod a distanční připojení během jednání („V 15:45:53 přišel
Ing. Petr Dürr, přítomno 7 z 7 radních." + blok „Aktualizovaný stav
prezence"). Do té doby scraper tyhle věty vědomě zahazoval; ukázalo se, že
bez nich vypadá pozdní příchod jako celodenní absence — u Ing. Petra Dürra
100 chybějících úvodních prezencí ze 170 jednání rady, ale u 47 z nich
zápis eviduje pozdější příchod.

Tvar: `[{"time":"15:45:53","event":"přišel","name":"Ing. Petr Dürr",
"present_after":7}]`, seřazeno podle času. `event` je `"přišel"`,
`"odešel"` nebo `"distančně"`. U jednání bez jediné změny se pole
vynechává. Pokrytí: 124 jednání z 286 (218 událostí — 140 příchodů,
77 odchodů, 1 distanční připojení), doplněno zpětně z
`archive/` skriptem `scripts/doplnit-prubeznou-prezenci.py`;
pět jednání novějších než snímek archivu ověřeno ručně na `/zapis/`.

Každá změna má `po_usneseni` (číslo posledního usnesení před větou o změně v zápise;
chybí, když změna předchází prvnímu usnesení). Sekce Usnesení podle něj skládá účast
při konkrétním hlasování (`jJednaniPriUsneseni()` v `assets/helpers.js`): avatary účasti,
skupiny hlasujících i kontrola „Údaje se neshodují“ počítají s příchody a odchody. Jednání
zobrazuje pořád stav ze zahájení. Nepřijaté návrhy bez čísla usnesení mají úvodní prezenci.

**Pro budoucí automatizaci:** vytáhnout `changes` z každého nového zápisu
podle `detailní postup kontroly usneseni.cz v tomto README`, krok 4.

## Absence na jednáních (`absence.json`, `/jednani/absence.html`)

Doplněno 9. 9. 2026. Kolikrát který zastupitel a radní chyběl — spočítáno
z `attendance` a `attendance.changes` skriptem `scripts/absence.py` do
`jednani/absence.json`, odkud si to stránka natáhne za běhu. Postup,
zdůvodnění a pasti popisuje `INSTRUKCE-absence.md`; skript ho implementuje,
ne naopak — při změně pravidel se mění oba soubory.

`absence.json` drží čtyři bloky (Rada a Zastupitelstvo × dvě volební
období), v každém řádek na osobu s počtem jednání v mandátu, absencí
při zahájení, pozdních příchodů, skutečné nepřítomnosti, dřívějších odchodů
a případnou poznámkou. Blok nese i `kontrola` — součet absencí přes osoby
proti součtu přes jednání; rozdíl smí být nenulový jen tam, kde ho
vysvětluje vadný záznam u zdroje (dnes Rada 24/2024, rozdíl +1).

Od 19. 9. 2026 je odkázaná — odstavec „Kontrola docházky: Jak vás
zastupitelé zastupují" nad nadpisem „Zápisy z jednání" v
`content/jednani.html`. V navigaci vlastní odkaz pořád nemá (žije jen
jako podstránka `/jednani/absence.html`, ne jako plnohodnotná sekce
s vlastním řádkem v „Stav sekcí"). Generuje ji `scripts/build.py`
z `content/absence.html` přes `EXTRA_PAGES`
— šesté pole u záznamu `absence` je ISO datum, které zároveň sundá
`noindex` a stránku zařadí do `sitemap.xml` s tímhle datem jako
`<lastmod>` (bez vlastního řádku v „Stav sekcí" ho nemá odkud dopočítat
samo — při další obsahové změně stránky datum v `build.py` ručně
posunout).

**Při každém novém jednání** znovu spustit `python3 jednani/scripts/absence.py`
— `absence.json` se nepřepočítává sám. Doplněno 19. 9. 2026 jako vlastní
krok 8c v `detailní postup kontroly usneseni.cz v tomto README` (dřív to v týdenním
postupu nebylo, takže se přepočet snadno zapomněl — viz historie
v kořenovém `README.md` → „Stav sekcí"), teď se dělá při každém běhu
automaticky spolu s ostatním.

**Avatar a vizitka osoby u jména (od 19. 9. 2026).** Jméno v prvním sloupci
tabulky je teď u koho jde spárovat s `lide/people.json` (fuzzy přes
`jNameKey`, stejný princip jako u avatarů účastníků v `content/jednani.html`
výše) klikací odkaz s malým kulatým avatarem vedle sebe; klik rozbalí pod
řádek stejnou vizitku (bio, povolání, kontakt, timeline funkcí), jakou
zobrazuje detail osoby v sekci Lidé. U jmen bez záznamu v `people.json`
(v aktuálních datech žádné nejsou, ale mohou přibýt) zůstává jen prostý
text bez avataru a bez odkazu — žádná vymyšlená data. Jen jeden řádek smí
být rozbalený zároveň, ale rozlišuje se podle konkrétního řádku tabulky, ne
podle osoby — `absence.json` drží tutéž osobu klidně ve dvou volebních
obdobích zvlášť (dnes se ale zobrazuje jen jedno, viz níže), a klik na
jeden řádek nesmí otevřít vizitku i v jiném se stejnou osobou.

Vykreslení vizitky (`pcAvatarHtml`/`pcDetailHtml`/`pcBuildTimeline`) je
sdílená komponenta v `assets/helpers.js`, vytažená z detailu osoby
v `content/lide.html` (ten teď na stejné funkce jen deleguje) — viz
`lide/README.md`. Stránka kvůli tomu nově načítá i `lide/people.json`,
`organizations.json` a `affiliations.json` (`EXTRA_PAGES` v
`scripts/build.py` má u `absence` nastavené `helpers.js` na `True`); pokud
se tahle data nenačtou, zůstane tabulka fungovat jako dřív, jen bez avatarů
a bez klikacích jmen.

**Přepracováno na „Docházku" (od 19. 9. 2026), zadal uživatel.** Stránka
dřív ukazovala obě volební období vedle sebe a hlavní číslo bylo „nebyl
vůbec"; teď:

- Titulek je „Jak vás zastupitelé zastupují" (dřív „Kdo chybí na
  jednáních"), perex i `<title>`/meta popisek v `scripts/build.py` přepsané
  na docházkové vyznění.
- Tabulka ukazuje **jen aktuální volební období 2022–2026** — starší
  2018–2022 se v datech dál počítá (`absence.py`/`absence.json` beze
  změny), na webu se ale nevykresluje, protože ho zápisy na usneseni.cz
  pokrývají jen zčásti a srovnání s kompletním obdobím by zkreslilo. Ve
  `vykresli()` (`content/absence.html`) se z bloků daného orgánu bere vždy
  jen nejnovější (`.sort(...).localeCompare...)[0]`), ne všechny — až
  přibude další volební období, přepne se samo.
- Sloupce jsou teď **Jméno, Docházka, Mandát, Poznámka** (dřív Jméno,
  Jednání, Chyběl při zahájení, Dorazil později, Nebyl vůbec, Odešel dřív,
  Poznámka). Docházka (`100 − r.podil`, vždy zobrazená, ne jen při
  mandátu ≥ 10) je teď headline číslo místo „nebyl vůbec". Mandát ukazuje
  tvar „X / Y" (jednání v mandátu / jednání v celém období) místo dřívějšího
  jednoho čísla s podmíněným rozpadem. Chyběl při zahájení, dorazil později
  a odešel dřív se nezobrazují jako vlastní sloupce, ale jako bodový seznam
  v Poznámce (spolu s případným textovým vysvětlením typu „náhradník, slib
  …") — vynechá se, kde je hodnota 0.
- Vysvětlující `.callout` (co čísla znamenají, odchody, tabulka nehodnotí)
  se přesunul z hlavního těla stránky do záložky „Jak se to počítá", kde
  teď žije hned pod „Odkud data jsou"; text přepsaný na Docházku
  („sloupec Docházka…", „docházka 41 % místo 69 %" — stejný podkladový
  příklad jako dřív, jen z druhé strany).
- Datový model (`jednani/absence.json`, `jednani/scripts/absence.py`,
  `INSTRUKCE-absence.md`) se **neměnil** — jde čistě o přepočet/přeuspořádání
  existujících polí (`podil`, `mandat`, `chybel`, `omluven`, `nepritomen`,
  `dorazil`, `odesel`, `poznamka`) na frontendu v `content/absence.html`.

**Pořadí záložek a řazení tabulky (týž den, dodatečná úprava zadaná
uživatelem).** Záložka Rada je teď první a výchozí (dřív Zastupitelstvo);
pořadí se prohodilo jak u tlačítek `.subtablink`, tak u odpovídajících
`.subpanel` divů a v poli `for (const organ of [...])` ve `vykresli()`.
Tabulka se řadí **od nejmenší docházky** (`blok.radky.slice().sort((a,b)
=> b.podil - a.podil)`, sestupně podle `podil` = vzestupně podle
docházky) místo dřívějšího řazení od nejkratšího mandátu ze zdrojových
dat — `absence.json` samo dál drží pořadí podle mandátu (viz
`INSTRUKCE-absence.md` → „Řazení a poznámky"), přeřazuje se až na
frontendu. Meta-poznámka pod nadpisem bloku i vysvětlení v „Jak se to
počítá" přepsané na novou logiku řazení.

**Zjednodušení perexu a nadpisu bloku (týž den, další úprava zadaná
uživatelem).** Perex zkrácen na jednu větu s odkazem: „Docházka
zastupitelů a radních na jednání. Zdrojem dat jsou zápisy z
[jednání](/jednani/)." — druhý odstavec (dřívější vysvětlení opravy
o pozdní příchody) zahozen, přesun informace o volebním období do
nadpisu bloku (viz níže) ho udělal nadbytečným. Popisný řádek nad
tabulkou („31. 10. 2022 – 7. 9. 2026. Řazeno od nejmenší docházky…")
zrušen u obou orgánů. `<h3>{období} — N jednání</h3>` nahrazen odstavcem
ve tvaru „Rada města se ve volebním období 2022–2026 sešla 175 krát."
(`sešla`/`sešlo` podle rodu orgánu — `Rada` žensky, `Zastupitelstvo`
středně, viz `tabulka()` v `content/absence.html`).

**Položka „Přítomen" v poznámce (týž den, zadal uživatel).** Bodový seznam
v Poznámce má teď vždy první položku „Přítomen: N" — reálný počet jednání,
na kterých osoba byla (`r.mandat - r.nebyl`), protějšek sloupce Docházka
v absolutním čísle místo procenta. Na rozdíl od „chyběl při zahájení"/
„dorazil později"/„odešel dřív" se zobrazuje vždy, i při nulové absenci
(`poznamkaHtml()` v `content/absence.html`).

**Skloňování „přítomen/přítomna" vyřešeno (19. 9. 2026, týž den).**
`people.json` má nově u každé osoby pole `gender`; `poznamkaHtml(r, p)`
volá sdílenou `pcGendered(p, 'Přítomen', 'Přítomna')` z
`assets/helpers.js`, takže „Ivana Trčková … Přítomna: 166" je teď
gramaticky správně. Podrobnosti (odvození `gender` ze jmen, validace,
obecný mechanismus pro celý web) viz `lide/README.md` → „České skloňování
osob (gender)".

**Sloupec Mandát ukazuje tři čísla (29. 9. 2026, zadal uživatel.)**
Tvar „X / Y / Z" — X je `mandat − nebyl` (přítomen), Y je `mandat`
(jednání v době, kdy osoba v orgánu zasedala), Z je `blok.jednani`
(jednání v celém období) — dřív jen „Y / Z". X duplikuje číslo, které
poznámka pod řádkem uvádí jako „Přítomen: N", ale v Mandátu je vidět bez
rozbalení řádku. `tabulka()`/`poznamkaHtml()` v `content/absence.html`
teď počítají `pritomen` jednou a sdílí ho.

**Finanční a Kontrolní výbor přidány (29. 9. 2026, zadal uživatel.)**
Stejná Docházka/Mandát/Poznámka tabulka jako u Rady a Zastupitelstva, teď
i pro oba výbory ZM — dvě nové podzáložky za Zastupitelstvem (pořadí
podle `content/jednani.html`). Zdroj je
`jednani/vybory.json` (viz „Jednání výborů ZM" výše), ne
`pecky-jednani.json` — `jednani/scripts/absence.py` teď čte oba soubory
a slučuje je do jednoho seznamu jednání ještě před výpočtem
(`nacti_vybory()`). Tři úpravy skriptu byly potřeba, ne jen přičtení dat:

- `vybory.json` skloňuje `absent_names[].note` podle rodu
  (`"omluven"`/`"omluvena"`, `"neomluven"`/`"neomluvena"`,
  `"nepřítomen/nepřítomna, zápis důvod neuvádí"`, `"zápis účast
  neuvádí"`) — `pecky-jednani.json` má jen `"omluven"`/`"nepřítomen"`.
  Test na přesnou shodu `x['note'] == 'omluven'` by `"omluvena"` (8×
  v datech) špatně započítal jako neomluvenou absenci; opraveno na
  `.startswith('omluven')` (stejné řešení jako `lAttachVyborAttendance`
  v `content/lide.html` už používá pro totéž).
- `vybory.json` nemá jedno pole `attendance.changes`, ale zvlášť
  `arrived_late[{name,time}]`/`left_early[{name,time}]` — `nacti_vybory()`
  je při načtení sloučí do stejného tvaru `{event, name}`
  (`'přišel'`/`'odešel'`) jako Rada/ZM čekávají.
- `OBDOBI` má nové položky `'Finanční výbor'`/`'Kontrolní výbor'`, stejná
  hranice volebních období jako Zastupitelstvo (výbory volí ZM).

Obě volební období se počítají (`absence.json` teď má 8 bloků místo 4),
na webu se stejně jako u Rady/ZM zobrazuje jen 2022–2026 — období
2018–2022 má u výborů vlastní mezery (zápis `financni-vybor-2018-11-22`
bez zaznamenané účasti, dva zápisy kontrolního výboru z roku 2021 vůbec
nezmiňují Lenku Krúpovou → `kontrola().rozdil = -2`, zdokumentováno jako
vadný záznam stejně jako starší Rada 27/2021 a Rada 24/2024). Čtyři
řádky aktuálního období mají poznámku o nástupu/konci členství ve výboru
(`POZNAMKY` v `absence.py`, zdroj `lide/README.md` → „Finanční a
kontrolní výbor ZM") — pozor, jde o jinou vazbu než stejná osoba má
u typu Zastupitelstvo, takže i jiné datum (např. Lenka Třísková: mandát
zastupitelky skončil 19. 6. 2024, mandát ve výboru až 11. 9. 2024).

Vzorek je malý (12 jednání FV, 11 KV za 2022–2026 — necelá desetina
Rady), doplněna vlastní věta v „Co do čísel nespadá" upozorňující, že tu
procento kolísá výrazně víc. Perex a meta popisek (`scripts/build.py`)
přepsané z „zastupitelů a radních" na „zastupitelů, radních a členů
výborů zastupitelstva".

**Tabulka zúžena na dva sloupce (týž den, zadal uživatel.)** Mandát
(dřív vlastní sloupec „X / Y / Z") a Poznámka zmizely jako samostatné
sloupce — zůstávají Jméno a Docházka:

- Docházka teď pod procentem nese menším písmem „přítomen X z Y"
  (`X = mandat − nebyl`, `Y = mandat`) — `Z` (celkový počet jednání
  v období) zůstává jen ve větě nad tabulkou, teď navíc tučně
  (`<strong>${blok.jednani}</strong>`).
  Dřívější řádek se z Mandátu nikam nekopíroval, jen se přesunul.
- Poznámka (chyběl při zahájení/dorazil později/odešel dřív + volný
  text) se přesunula do buňky se jménem, pod avatar a odkaz — `tabulka()`
  ji teď připojuje rovnou za `personCellHtml()` do stejné `<td>`.
- Položka „Přítomen: N" v poznámce zmizela — duplikovala nové „X z Y"
  u Docházky. `poznamkaHtml(r)` ztratila parametr `pritomen`, číslo se
  teď počítá jen jednou v `tabulka()` a jde přímo do řádku Docházky.
- `colspan` rozbaleného řádku vizitky změněn ze 4 na 2.
- CSS (`assets/styles.css`): `td:last-child` pravidlo (mělo cílit na
  Poznámku, po přesunu by sedělo na Docházku) nahrazeno stylem přímo na
  `.absence-poznamka-text`/`.absence-poznamka-list`; nové
  `.absence-mandat` pro řádek „X z Y" pod procentem; zrušen
  `white-space:nowrap` na prvním sloupci (teď nese víceřádkovou
  poznámku, ne jen krátké jméno).
- Metodika („Jak se to počítá") a poznámka o malém vzorku u výborů
  přepsané na novou podobu sloupců.

**Aktuální podoba stránky (29. 9. 2026, konec dne)** — starší odstavce
výše jsou chronologický záznam úprav, tohle je stav, který platí:

- Podzáložky: Rada, Zastupitelstvo, Finanční výbor, Kontrolní výbor.
  Záložka „Jak se to počítá" zrušena; metodika (Odkud data jsou, Co čísla
  znamenají, Jmenovatel je mandát, Co do čísel nespadá) je jeden
  sdílený blok pod tabulkami (`#absence-metodika`), sbalený za tlačítkem
  `.toggle-details` („Více informací (rozbalit)" — popisek nastavuje
  `assets/common.js`).
- Tabulka má dva sloupce v pořadí **Docházka, Jméno**: Docházka =
  procento + „Přítomen X z Y" (`X = mandat − nebyl`, `Y = mandat`, rod
  přes `pcGendered`), Jméno = avatar + odkaz na vizitku + poznámka
  (chyběl při zahájení/dorazil později/odešel dřív + volný text z
  `POZNAMKY`). Řazeno od nejmenší docházky. Celkový počet jednání v
  období je jen ve větě nad tabulkou, tučně.

## Jmenovité hlasování zastupitelstva (`resolutions[].vote_names`, od 4. 11. 2026)

U všech usnesení Zastupitelstva (2021–2026) je v `pecky-jednani.json` pole
`vote_names` — `{"pro": […], "proti": […], "zdrzel": […], "nehlasoval": […]}` se jmény tak, jak je uvádí
zápis. Web je zobrazí v rozbaleném bodu programu pod textem usnesení jako blok hlasování
(`jVotesBlockHtml()` v `assets/helpers.js`, sdílí ho Usnesení: řádky Pro / Proti /
Zdrželi se, na konci odkaz na zdroj; prázdná skupina je „nikdo“). Rada pole nemá: usneseni.cz u ní uvádí jen počty hlasů, takže blok má
stejný vzhled, ale řádky jen s počty.

Zdroj: velký archiv (`archive/*zastupitelstvo*.json`, `vote.pro/proti/zdrzel_se.names`) a `nehlasoval` z hlasování
v zápisu (`minutes.agenda_items[].votes[]`, párování přes `adopted_resolution_number`) — skript
`scripts/doplnit-jmenovite-hlasovani.py`. ZM 5/2026, 6/2026 a 7/2026 nejsou v archivu, jejich jména jsou
ručně ze stránky zápisu. Postup pro nová jednání: `detailní postup kontroly usneseni.cz v tomto README`, krok 8g.
Součet jmen musí vždy sedět s `pro`/`proti`/`zdrzel` u usnesení. Hlasování o zamítnutých návrzích
(bez čísla usnesení) se zatím nezapisuje.

## Pořadí v poli `meetings` (opraveno 28. 9. 2026)

`pecky-jednani.json` → `meetings` musí být seřazené sestupně podle `date`
(nejnovější/nejbližší budoucí první) — `content/jednani.html` pole za
běhu nijak nepřetřiďuje, zobrazuje ho přesně v pořadí ze souboru (žádné
`.sort()` na `data.meetings` nikde v kódu). Nový záznam patří na místo
odpovídající jeho datu, ne na konec pole.

**Zjištěno 28. 9. 2026:** Zastupitelstvo 7/2026 (7. 10. 2026) — rada mu
usnesením RM 34/2026 (bod 16) určila termín, program a místo konání, ještě
předtím, než web usneseni.cz cokoli o tomto jednání zveřejnil (žádná
Pozvánka, žádné UUID — proto `"uuid": null` a prázdné `links`). Záznam byl
i tak správně přidán do `pecky-jednani.json`, ale `.append()`-em na konec
pole, tedy za nejstarší jednání z roku 2021 — na webu se tak fakticky
ztratil (musel by se scrollovat úplně dolů pod celý archiv, aby ho někdo
našel), přestože podle `jIsFutureMeeting()` měl být nahoře se štítkem
„plánováno". Souběžně nesouhlasil i `meta.meetings_count` (290 místo
skutečných 291 záznamů v poli) — uživatel si všiml až toho, že jednání
v tabulce vůbec nevidí, a dotázal se. Oprava: záznam přesunut na index 0,
`meta.meetings_count` opraveno na 291. Do
sekce „Detailní postup: kontroly usneseni.cz“ níže v tomto README
→ krok 5 doplněno pravidlo pro vkládání nových záznamů i pro
synchronizaci `meta` počtů, ať se stejná chyba neopakuje.

## Zvýraznění budoucích jednání (`jIsFutureMeeting()`)

Doplněno 21. 8. 2026 — jednání s datem po dnešním dni (naplánovaná, zatím
bez zápisu) dostanou ve výpisu štítek „plánováno" a jemně zvýrazněné
pozadí sbaleného řádku (`.meeting-row--future`). Porovnání je čistě podle
`m.date` vs. aktuální datum v prohlížeči (`jIsFutureMeeting()`), žádné
zvláštní pole v datech není potřeba.

**Technická poznámka k archivu:** `jednani/archive/` je od 15. 10. 2026 rozdělený na jednotlivá jednání
(největší soubor 0,27 MB), takže dřívější chyba `OSError: [Errno 35] Resource deadlock avoided` u jediného
24MB souboru už nehrozí; kopírování do `/tmp` není potřeba. Načítání a skládání zpět umí
`jednani/scripts/archive_split.py` (`load_archive()`, příkazy `split`/`join`/`verify`).

**Archiv se průběžně doplňuje (od 4. 11. 2026).** Původní export z 4. 8. 2026 má 281 jednání; dalších
16 (Rada 28–39/2026, Zastupitelstvo 5–8/2026 do 4. 11. 2026) přibylo přes Chrome: skript
`scripts/archive-capture.js` stáhne zápis, usnesení s detaily a Pozvánku jako soubor, `scripts/archive_capture_import.py`
z něj sestaví záznam ve stejném tvaru jako u původního exportu a zapíše ho do `archive/` a `archive/index.json`
(`supplements` uvádí, co a kdy přibylo). Zápis parsuje `scripts/archive_parse.py`; jeho test
(`python3 jednani/scripts/archive_parse.py --test`) porovnává parser s uloženými zápisy od července 2025.
Rozdíly proti původnímu scraperu: tabulátory v textu zápisu jsou nahrazené novými řádky, text Pozvánky pochází z pdf.js
(ne z pdftotext) a u usnesení je navíc `detail.typ_raw` („Standardní usnesení“). `archive_split.py verify`
proti starému jednosouborovému snímku už kvůli novým jednáním neprojde. Postup při každé kontrole:
sekce „Detailní postup: kontroly usneseni.cz“ níže v tomto README → krok 5b.

**Verbatim zásada:** texty se nikdy nečistí (vč. nezlomitelných mezer a
anonymizačních bloků █). Normalizovaná pole (`date_iso`, `number`) jsou vždy
vedle `*_raw` originálu. Assemble fáze programově ověřuje, že každý text
usnesení je (modulo whitespace) obsažen v surovém HTML.

## Adresy jednání a odkazy na ně (`jSlugForMeeting()`, `jUrlJednani()`)

Každé jednání má stránku `/jednani/<RRRR-MM-DD-typ>/` (viz „Načítání“ výše). Starý tvar
`#typ-RRRR-MM-DD` (`jSlugForMeeting()`) zůstává jako `legacy_id` v datech, klíč pro témata
(`J_SHRNUTI`) a začátky bodů v přepisu (`J_PREPISY`) a v odkazu na obrázek pro sociální sítě
(`/jednani/insta.html#typ-RRRR-MM-DD`). Odkaz na konkrétní jednání nikdy nezapíná filtr typu;
filtr zapínají jen odkazy `#rada`, `#zastupitelstvo` apod. na seznamu.

Seznam dělí **nadpisy po měsících** („Listopad 2025“, u letošního roku jen „Listopad“, bez počtu
jednání, `jNadpisMesice()`, CSS třída `j-year`). Lišta hledání se **nelepí** (odjede s obsahem).

## Fotky u avatarů účastníků (od 31. 8. 2026)

Řádek s avatary účastníků (viz „Jmenovité obsazení" výše) teď u lidí, kde
existuje fotka, zobrazuje ji místo barevného kroužku s iniciálami — stejný
princip jako u tabulek volebních uskupení a v sekci Lidé. Zdroj fotek je
`lide/people.json` (`photos[0].url`, nejnovější fotka dané osoby, viz
`lide/SPEC.md` §3.7) — `content/jednani.html` si ho při načtení natáhne
navíc k `pecky-jednani.json`. Spárování jména z prezence jednání
(`attendance.present_names`/`absent_names`, prostý text z usneseni.cz) se
záznamem v `people.json` je fuzzy: `jNameKey()` (assets/helpers.js) odstraní
tituly a diakritiku a porovná jen normalizované „jméno příjmení" — jména
napříč zdroji totiž titul za jménem zapisují nekonzistentně (s/bez čárky).
U koho se fotka nedohledá (typicky zastupitelé z volebního období
2018–2022, které `people.json` nepokrývá — viz jeho `meta.note`), zůstává
beze změny barevný iniciálový avatar.

## Rozbalovací body programu (od 31. 8. 2026)

Každý bod programu, který má co ukázat navíc (důvodovou zprávu nebo text
usnesení), je teď rozbalovací stejným způsobem jako celý řádek jednání —
klik kdekoli v hlavičce bodu (ne jen na text jako dřív), `+`/`−` indikátor
vpravo (`.agenda-toggle`, stejný vizuální jazyk jako `.meeting-toggle` u
řádku jednání). Rozbaluje se jen obsah samotné důvodové zprávy a plný text
usnesení — čísla usnesení s výsledkem (přijato/zamítnuto apod.) zůstávají
vidět vždy, bez rozbalení, stejně jako dřív. **Rozbalený smí být jen jeden bod** a po
dobu rozbalení se **ostatní body úplně skryjí** (`.agenda-list--jeden`, `jSetAgendaItem()`), bez animace.
Text nadpisu bílé karty **„Program“ se nemění**. S rozbaleným bodem je z něj **odkaz zpět na celý
program** (samostatné tlačítko na zavření není), za ním stojí šipka „›“ a **„bod č. X“** a na konci řádku jsou šipky
předchozí / další bod (`jHlavaProgramuHtml()`, `jHlavaProgramu()`, `.jd-nadpis-odkaz`, `.jd-bod-ovladani`).
Pod řádkem hlavičky je čára. Šipky procházejí všechny body, na prvním a posledním jsou neaktivní;
adresa se mění na `…-bod-N`. Samotný rozbalený bod své číslo (`.agenda-num`) neukazuje a jeho obsah
začíná u levého okraje. **Po rozbalení, sbalení i přechodu na jiný bod** (i z trvalého odkazu na bod)
stránka plynule doroluje na začátek karty s programem (`jUkazBod()`).

**Jednání výborů u bodu „Zpráva z jednání … výboru“** (`jLinkVyborItems()`, doplňuje web podle data:
zveřejněná jednání od minulého zasedání, jinak poslední starší) se ukazují **jen v rozbaleném bodu**
(`.agenda-vybor`) a takový bod se nepovažuje za bod bez popisu.

**Body jdou rozbalit u jednání se zápisem** (`links.minutes`) **nebo s přepisem po bodech**; jinak (budoucí
jednání, jen pozvánka) je program prostý seznam bez zvýraznění po najetí a název není odkaz. Se zápisem nebo
přepisem jde rozbalit každý bod. Údaje ze zápisu (`vyjadrili`, `predsedajici`, `zapisovatele`, `podepisuji`; `jUcastBoduHtml()`, `.agenda-ucast`) se ukazují pod názvem bodu. Nemá-li bod důvodovou zprávu ani tyto údaje, ukáže se text „⚠️ Zápis k tomuto bodu neuvádí důvodovou zprávu ani diskusi“
(`.agenda-bez-popisu`), **i když má usnesení nebo textový přepis** (u výborů ho nahrazují odkazy na jednání,
`_vyborLinks`); předkladatel, video a délka se zobrazí, pokud jsou v datech.

**Rozbalený bod** nemá délku, video ani počet za názvem: stojí v řádcích nad výpisem usnesení (`.agenda-info`,
`jBodInfoHtml()`), zarovnaných **vlevo**. Nad prvním řádkem je vodorovná čára. První řádek: délka projednávání ve tvaru „Jednalo se 5 min“
(`jJednaloSeText()`), po „·“ odkaz „Video 0:16:50“ s ikonou YouTube (čas začátku bodu ve videu, vede na to místo na YouTube,
`jBodVideoOdkazHtml()`; **přednost má vždy údaj k videu ze zápisu** (`video_ts` / `video_url`), teprve když
chybí, bere se začátek bodu podle přepisu z `prepisy/body/zacatky.json`) a odkaz „Textový přepis“; přepis se rozbaluje pod tímto řádkem v černém bloku. Druhý, samostatný řádek
(`.agenda-info--usneseni`): tečky usnesení a jejich počet („3 usnesení“, zamítnutý návrh se nepočítá). Má-li bod **víc usnesení** (včetně zamítnutého návrhu),
jejich karty stojí vedle sebe ve vodorovně posuvném pásu (`.agenda-res-list--vice`, karta nejvýš 420 px,
další zčásti vyčnívá); vzhled samotného detailu usnesení se nemění.

**Řádek sbaleného bodu:** číslo, název a **na konci řádku délka projednávání** (u nejdelšího s 🔥, bez
závorek). **Na konci řádku** za délkou je odkaz na video, jen ikona YouTube bez textu (na úzké obrazovce pod délkou). Kuličky mají mezi sebou 2 px. Před délkou stojí barevné tečky usnesení
(`jAgendaDotsHtml()`, `.agenda-konec`; význam v nápovědě po najetí, slovní počet se neuvádí). Body mají svislé odsazení a oddělují je tečkované vodorovné
čáry. Název rozbaleného bodu je patkovým písmem nadpisů, `--fs-12` 18 px, polotučný (společné pravidlo
v `assets/styles.css` s názvem bodu na kartě v Usnesení); písmo bodů ve výpisu je netučné.
**Bod otevírá klik kamkoli do jeho bloku:** po najetí myší se zvýrazní celý blok (pozadí, malé vodorovné
odsazení), nic se nepodtrhává. Název je zároveň odkaz (`.agenda-nazev`, `jNazevBoduHtml()`), takže ho
Ctrl/Cmd klik otevře v nové kartě a jde na něj klávesnicí; obsahuje-li sám odkaz (parcela, jednání), je to
prvek s rolí odkazu. Ostatní odkazy v bloku fungují zvlášť. Rozbalený bod se nezvýrazňuje a zavírá ho
odkaz „Program“. Zdrojová funkce: `jRenderAgendaList`
a click handler v `content/jednani.html`.

## Vzhled textu usnesení v rozbaleném bodu (od 5. 11. 2026)

Blok s textem usnesení (`.agenda-res .info-toggle-text`) nemá levý okraj. Stejně tak důvodová zpráva bodu (`.agenda-item > .info-toggle-text`): bez okraje a pozadí, písmo `--fs-10` (15 px) a text začíná ve stejném místě jako název bodu (levý odstup 33 px, na mobilu 35 px). Blok s usnesením (`.agenda-res-list`, levý odstup 24 px + padding 9 px, do šířky 560 px bez odstupu) začíná textem ve stejném místě. Rozhodnutí na začátku
(„Rada města schvaluje“, „Zastupitelstvo města ukládá“, „bere na vědomí“ …) je tučně (bez podbarvení) jako začátek
odstavce, peněžní částky (`150 000 Kč`, `2.000,-`) jsou tučně. Tučné se přidává až při vykreslení (`jResTextHtml()`
v `assets/helpers.js`, regulární výrazy `J_RES_VERB` a `J_RES_AMOUNT`) — text v datech zůstává
doslovný. Nové sloveso, které se netučí, patří do `J_RES_VERB`. Platí i pro zamítnuté návrhy.
Pravidlo počítá i s překlepy v podkladech („R ada“, „Rada měst“, „pověřuju“) a se spojením „po projednání“.
Bez zvýraznění zůstávají jen texty, které orgánem a slovesem nezačínají („Na základě…“, „Zastupitelstvo
města v souladu s…“, číslované body); po rozšíření pravidla ověřit, že se dřívější úvody nezměnily.

**Detail usnesení je společný se stránkou Usnesení** (`assets/helpers.js` + `assets/styles.css` → „Detail
usnesení“; pravidlo v `CLAUDE.md`): odstavec (`jResOdstavecHtml()`) v šedém bloku, pod ním malý štítek výsledku (chip;
u zamítnutého návrhu „Nepřijato“), hlasy (bez jmen na jednom řádku), bloky „Zodpovídá“ (s avatarem) a „Termín“
s řádkem „Ukončeno“ z `usneseni/terminy.json` (`jTerminHtml()`; bez záznamu chybí, stejně u zamítnutých návrhů;
u termínu „ihned“ chybí celý blok „Termín“)
a zdroj. Šedý blok s textem sahá po okraje bílé karty a nahoře i dole má šedou linku (stejně v Usnesení).

**Předkládá:** v rozbaleném bodu je **nad názvem bodu** blok s avatarem (`jOsobaHtml()`, `.agenda-pred`) z
`agenda[].predkladatel`. Rozbalit proto jde i bod, který má jen předkladatele. Jednání bez programu a nepřiřazená
usnesení blok nemají.

## Barva hlavičky jednání (od 5. 11. 2026)

Hlavička řádku jednání (`.meeting-row-main`) je v barvě bannerů z Domů, text je bílý: Rada města
bordó (přechod `--burgundy` → `--burgundy-deep`, třída `meeting-row--rada`), Zastupitelstvo modrá
(`--cyan`, `meeting-row--zm`). Třídu přidává `jRowTypeClass()` v `content/jednani.html` podle `m.type`,
včetně starších jednání z úřední desky, novin a archivu města. Výbory, komise a školská rada
(`meeting-row--other`) mají hlavičku v šedé rámečku (`--line`) s tmavým textem. Rozbalené jednání nemá
rámeček: hlavička i detail sdílejí jedno pozadí karty (stejné jako karty na Domů).
Záhlaví je stejné ve sbaleném i rozbaleném stavu (viz „Shrnutí jednání“ níže). Rozbalené jednání ukazuje
„schůze trvala: …“ a počet usnesení (`jSouhrnHtml()`, `jPocetUsneseni()`) **pod body bloku „Stručně“** (`.jd-souhrn`,
zarovnané vlevo). Nemá-li jednání blok „Stručně“, stojí tento řádek v záhlaví pod avatary (`.meeting-duration--own`;
na úzké obrazovce vlevo, od 768 px vpravo). Počet: u rady a zastupitelstva
„přijato N usnesení“; u výborů, komisí a školské rady se počítají jen schválená, a neuvádí-li zápis u některého
hlasování, stojí tam „N usnesení v zápisu“. Bez usnesení se počet neukazuje. Detail rozbaleného jednání (`.meeting-row-detail`) má padding 14 px ze všech stran.
Avatary účastníků v záhlaví (`.meeting-row-avatars`) mají 32 px a jsou u všech typů jednání stejně (přítomní, svislá
linka, omluvení/nepřítomní zeslabení); text „sešlo se N z M“ se zobrazí jen u jednání bez jmenné prezence. Od 768 px
jsou vpravo na řádku s názvem a datem (u zastupitelstva se víc překrývají), na mobilu pod textem, zarovnané zleva. +/− je v pravém
horním rohu. Celá hlavička rozbaleného jednání se při scrollu nelepí, **lepí se jen jeho název**: pruh v barvě jednání pod
nadpisem měsíce (`.meeting-lepka`, `jPrepocitejLepky()`), klik na něj vrátí na začátek karty. U rozbaleného bodu
se pod ním lepí i **hlavička karty programu** („Program › bod č. X“ a šipky). Rozbalená karta proto má
`overflow:clip` (s `hidden` by sticky nefungovalo). Styl je v `assets/styles.css`
(`--mr-from/-to/-accent`); štítky v hlavičce jsou bílé s barvou jednání. Program jednání (včetně hostů, shrnutí ze zápisu
a usnesení výborů a komisí; nadpis „Program“) stojí v bílé kartě `.jd-karta`
a má uvnitř původní barvy. V detailu rady a zastupitelstva je vše mimo ně (témata, linky) bílé; texty starších
dokumentů stojí na bílém panelu. Nový prvek mimo kartu musí mít barvu čitelnou na bordó i modré.

## Zamítnuté návrhy usnesení (`agenda[].rejected_vote`, od 25. 9. 2026)

`m.resolutions` (a z něj `content/jednani.html` odvozený `a._res`) obsahuje
jen **přijatá** usnesení, tak jak je vede stránka `/usnesení/` na
usneseni.cz — návrh, který hlasování neprošlo, tam vůbec nevznikne (nemá
`UR-`/`UZ-` číslo, žádnou vlastní URL). Zápis (`/zapis/`) ale hlasování
o takovém návrhu pořád zaznamenává, vč. počtu hlasů — bez zvláštního pole
by proto bod, o kterém se **reálně hlasovalo a byl zamítnut**, vypadal
na webu stejně jako čistě informativní bod bez hlasování (např. „Aktuální
informace vedení města").

Pole `agenda[].rejected_vote` (`{"text", "pro", "proti", "zdrzel"}`) tohle
rozlišuje: `text` je verbatim navržené znění usnesení z zápisu (ne
vymyšlené - proto ne "usnesení", ale "návrh usnesení", protože k přijetí
nedošlo), `pro`/`proti`/`zdrzel` je výsledek hlasování. Zobrazí se jako
badge „Zamítnuto" (stejná vizuální třída `res-outcome zamitnuto` jako
u zamítnutých/neschválených přijatých usnesení) + hlasování + navržený text,
vše v rozbalovacím bloku bodu (od 5. 11. 2026 stejně jako u přijatých usnesení,
`jRenderResItem`, jen bez čísla a odkazu — žádné neexistuje). Ve sbaleném
řádku bodu je vidět jen červený kroužek za názvem. Zdrojová funkce: `jRenderRejectedVote`
v `content/jednani.html`.

**Zatím jen u jednoho bodu** — bod 14 „Souhlas s krátkodobým užitím části
pozemku parc. č. 1018 (Park pod vodojemem)" u Rady 34/2026 (21. 9. 2026,
zamítnuto 1 pro : 4 proti : 2 zdržel se). Historický přepočet zbytku
archivu (v `archive/` je zamítnutých hlasování
napříč 2021–2026 evidováno 81, žádné z nich zatím v `pecky-jednani.json`
není) je vědomě odložený na později — viz úkol níže.

**Pro budoucí automatizaci:** u nového jednání sledovat v zápisu i výsledek
„Návrh nebyl přijat" (ne jen přijatá usnesení ze stránky `/usnesení/`) a
takový bod doplnit stejně jako výše — `text` (navržené znění), `pro`,
`proti`, `zdrzel`. Bod bez hlasování vůbec (čistě informativní, „bere na
vědomí" bez explicitního usnesení) `rejected_vote` nedostává — jen bod,
o kterém se reálně hlasovalo a neprošel.

**Otevřený úkol:** promítnout `rejected_vote` zpětně i do starších jednání
z `archive/` (81 nalezených případů) — vědomě
odložené, viz zadání uživatele 25. 9. 2026.

## Štítky výsledku usnesení

Štítek (Schváleno, Zrušeno, Doporučeno…) musí vždy odpovídat textu usnesení.
Nesprávný štítek je horší než žádný.

- Štítek počítá `jClassifyOutcome()` v `assets/helpers.js`: rozhoduje sloveso,
  které je v textu první. Jinde se výsledek z textu neodvozuje.
- `scripts/build.py` spouští `scripts/kontrola-stitku.js`. Bez dalšího projde
  jen jednoznačný případ: sloveso stojí hned za názvem orgánu a v textu není
  jiné rozhodující sloveso (schvaluje, neschvaluje, ruší, zamítá, odvolává,
  nedoporučuje, nesouhlasí, vydává). Zároveň hlídá, že přijaté usnesení má
  většinu (zastupitelstvo 11 pro, rada 3) a nepřijatý návrh ji nemá.
- **Když build ohlásí nejednoznačný štítek:** přečíst celý text usnesení
  (i na mesto-pecky.usneseni.cz nebo v zápise). Sedí-li štítek, zapsat ho do
  `jednani/stitky-overene.json` (`node scripts/kontrola-stitku.js --navrh`
  vypíše otisk, štítek a začátek textu). Nesedí-li, opravit pravidlo
  v `assets/helpers.js`; do seznamu nikdy nezapisovat štítek, který
  s textem nesouhlasí.
- Po každé změně pravidel projít všechna usnesení, kterým se štítek změnil.
  Hlášku „štítek X, ověřeno Y“ neobcházet přepsáním seznamu bez přečtení textu.

## Porovnání usnesení s usneseni.cz

**Porovnává se jen to, co v běhu přibylo:** nově přidané jednání rady nebo
zastupitelstva s usneseními, případně jednání, u kterého běh doplnil zápis
a usnesení. Celý archiv se znovu neporovnává (jednorázové porovnání proběhlo);
nepřibylo-li nic, krok se přeskočí. U porovnávaných jednání se kontroluje číslo,
bod programu, text, počty hlasů a jména. **Přednost má vždy usneseni.cz:**
liší-li se naše data, opraví se podle zdroje.

1. Po zapsání dat a `python3 scripts/build.py`:
   `python3 jednani/scripts/porovnat-usneseni.py priprav --vystup <scratchpad>/expected.json --jednani <datum>-<typ> [další]`
   (např. `2026-12-21-rada`).
2. V Claude in Chrome otevřít stránku usnesení kteréhokoli jednání
   (`links.resolutions`) a obsah `jednani/scripts/porovnat-usneseni.js` spustit
   přes `javascript_tool`.
3. `expected.json` nahrát přes `file_upload` do políčka „porovnani-vstup“,
   pak spustit `UZ.spust()`.
4. Průběh ukazuje `UZ.stav()` (jedna stránka na jednání, 6 s pauza). Karta musí
   zůstat vidět, na pozadí ji Chrome zpomalí.
5. **Pomalu.** Pauzu nezkracovat. Po odpovědi 429 skript sám čeká
   3 minuty. Přímé stahování (curl, Python) server odmítá; ochranu neobcházet.
6. Rozdíly jsou v `UZ.rozdily`. Každý před opravou ověřit na stránce (chyba může
   být i v porovnávání), opravit data jednání, přegenerovat odvozené soubory
   a projít štítky (`scripts/kontrola-stitku.js`).
7. Do výpisu běhu uvést počet porovnaných usnesení, počet rozdílů a jednání,
   která se porovnat nepodařilo (`UZ.stav().chyby`). Neúplné porovnání označit
   jako „NEÚPLNÉ“.

## Upozornění na chybějící zápis (od 4. 9. 2026)

Sbalený řádek jednání, které už proběhlo (datum v minulosti, ne dnes),
ale zatím k němu není zápis (`links.minutes` chybí — typicky pár
nejnovějších jednání, viz „Jednání jen s Pozvánkou" výše), zobrazí na
pravé straně řádku „Proběhlo před N dny, zápis zatím není k dispozici"
místo prázdného místa (+ odkaz na video, pokud existuje). Původně to
platilo jen pro Zastupitelstvo (`pastNoMinutes` v `jRenderMeetingList`,
`content/jednani.html`) — od 4. 9. 2026 obecně pro libovolný typ
jednání, protože avatary/počet přítomných u Rady jsou odvozené ze
stejného zápisu a bez něj jsou taky prázdné.

Od 18. 9. 2026 je text „zápis zatím není k dispozici" barevně zvýrazněný
(`.no-minutes-warning`, `var(--burgundy)`) — zbytek řádku („Proběhlo před
N dny…", odkaz na video) zůstává neutrální.

## Pozvánka PDF jen u nadcházejících jednání (od 18. 9. 2026)

Odkaz „Pozvánka PDF ↗" v rozbaleném řádku jednání (`m.links.invitation`)
se od 18. 9. 2026 zobrazuje jen u jednání, které ještě neproběhlo
(naplánované nebo dnešní — `future || isToday` v `jRenderMeetingList`,
`content/jednani.html`). U proběhlého jednání ztrácí Pozvánka smysl (zápis
a usnesení ji nahradí) a odkaz mizí, i když v datech `links.invitation`
zůstává (nemaže se, jen se nevykresluje).

## Živé vysílání budoucího jednání zastupitelstva (`links.livestream`, od 18. 9. 2026)

Rada nemá video vůbec (viz „Nesoulad číslování videí" níže), ale
Zastupitelstvo bývá na kanálu @mestopecky přenášeno živě. Pro **naplánované**
jednání zastupitelstva (`jIsFutureMeeting()` = true) je potřeba při každém
běhu kontroly zjistit, jestli už na playlistu „Zasedání ZM"
(`https://www.youtube.com/playlist?list=PL1KVT2dbyIKSTFRv7tfDqrfk5gkTSnoyu`)
existuje záznam pro nadcházející/plánovaný přenos (YouTube ho typicky
zobrazí jako „Premiéra"/naplánované video ještě před začátkem).

- **Zdroj č. 1: pozvánka na úřední desce** (pecky.cz/office/board). Od
  27. 10. 2026 (ustavující ZM 4. 11. 2026) město k pozvánce vyvěšuje přílohu
  „odkaz na YouTube“ (PDF/DOCX) s adresou přenosu `youtube.com/live/…`,
  takže odkaz je znám dřív než na playlistu. **U budoucího zasedání
  zastupitelstva je odkaz na živý přenos vždy k dispozici.** Při kontrole úřední desky
  u pozvánky na ZM otevřít tuto přílohu a odkaz opsat.
- **Pokud odkaz existuje**, doplnit ho do `pecky-jednani.json` jako
  `links.livestream` (stejný tvar URL jako `links.youtube`). Frontend pak
  na sbaleném řádku zobrazí „📺 Živé vysílání od HH:MM" (čas je z pole
  `time`, doplněného už dřív z Pozvánky — viz detailní postup kontroly usneseni.cz v tomto README
  krok 4) jako odkaz, a v rozbaleném řádku funguje tlačítko „Video ↗"
  stejně jako u proběhlého jednání s `links.youtube`.
- **Pokud odkaz zatím neexistuje**, nic nevymýšlet a nic nezobrazovat —
  žádný generický text typu „přenos bude na Youtube" (vymyšlené tvrzení
  bez ověření, viz konvence webu o zákazu vymyšlených dat). Zkusit znovu
  při příštím běhu.
- Po jednání se `links.livestream` stává zbytečným — stejné video pak
  najde a do `links.youtube` doplní běžný krok 6 kontroly (spárování podle
  data v popisku). `links.livestream` u proběhlého jednání se dá smazat,
  ale není to nutné. Od 8. 10. 2026 frontend `links.livestream` po jednání
  používá jako záložní odkaz na video (když chybí `links.youtube`), takže
  video je vidět i před doplněním záznamu a před zveřejněním zápisu.
- Zdrojová logika: `livestreamHtml`/`videoUrl` v `jRenderMeetingList`,
  `content/jednani.html`.

## Známá omezení zdroje (ověřeno 2026-08-04)

1. **Pozvánky**: web je generuje jen pro jednání od ~června 2026 (8 z 281);
   u starších vrací serverovou chybu („Neočekávaná chyba. Náš tým byl
   informován.") — v archivu `status: "site_error"` s flash zprávou.
2. **Zápisy rady z 2021** (4×) nemají skupinu „Nepřítomni" — starší šablona;
   `presence.nepritomni = null` + anomálie.
3. **Detail endpoint `/verejne/usneseni/<id>` je globální** napříč všemi městy
   na platformě usneseni.cz (nekontroluje tenant). Parser proto ověřuje shodu
   čísla usnesení; nesouhlas = anomálie `detail_number_mismatch`, detail se
   zahodí.
4. Formát ročníku v číslech usnesení kolísá (`…/26` vs `…/2026`) — čísla jsou
   vždy verbatim; pro spolehlivé párování používej `detail_id`.

## Shrnutí jednání (`shrnuti/`)

`shrnuti/{datum}-{typ}.md` — jeden Markdown soubor na jednání, název začíná
datem (např. `2026-10-12-rada.md`, `2026-08-28-kontrolni-vybor.md`), bloky
„Nejdůležitější témata“ a „Shrnutí“. Commituje se (na rozdíl od `Data/`).
Vzniká při přidání každého nového jednání podle
[`INSTRUKCE-shrnuti-schuzky.md`](INSTRUKCE-shrnuti-schuzky.md) (Rada/ZM: krok
8f v `detailní postup kontroly usneseni.cz v tomto README`; komise a výbory: postupy níže).
Z nejnovějšího `*-rada.md` build
(`_dash_shrnuti()`) sestaví kartu rady v pásu jednání na Domů
(nejdůležitější témata, tlačítko „Detail jednání“ a tlačítko „Článek“, které otevře okno s blokem „Článek“ ze souboru shrnutí; starší soubory mají blok „Shrnutí“) a všechna shrnutí se při buildu předají PečkyBotovi
(`chunks_shrnuti()` v `scripts/peckybot_sources.py`, pole `shrnuti_jednani` v `peckybot/data/jednani/<id>.json`).
Existuje od
15. 10. 2026 (první: `2026-10-12-rada.md`).

V sekci Jednání se v detailu jednání ukazují jen témata (viz „Rozložení detailu jednání“ níže); blok „Shrnutí“ se nezobrazuje. Záhlaví sbalené karty jednání
skládají `jKartaNazev()` a `jKartaChipy()` v `content/jednani.html`: nahoře
stáří · datum (stáří začíná velkým písmenem; v den konání k němu patří čas z `time`, pokud ho jednání má: „Dnes, 15:00“), pod ním název s číslem (stejně jako karty na Domů a bloky na Usnesení), pak upozornění na chybějící
zápis a video (stav „Zápis zatím není k dispozici“ mají proběhlá i dnešní jednání bez zápisu, budoucí ne). Stáří i datum jsou obyčejný text, a to i u dnešního a budoucího
jednání (výjimka z pravidla o chipu u budoucího data, na žádost uživatele); avatary jsou od tabletu vpravo na stejném řádku (na mobilu pod
textem). Místo konání se v záhlaví neuvádí. U rady a zastupitelstva bez zápisu jsou avatary podle
funkcí platných k datu jednání (`jRoleAvatarsHtml()`), nejde o docházku.

### Rozložení detailu jednání

Skládá `jDetailPanelyHtml()` v `content/jednani.html`, styly `.jd…` v `assets/styles.css`.

- **Témata** s nadpisem **„Stručně“** (skryje je jen otevřené video). Na široké obrazovce (od 900 px) se levý
  sloupec při posouvání přilepí pod název jednání; je-li vyšší než okno, posouvá se sám. Nadpis má
  stejný styl jako „Program“ (`.jd-nadpis`); blok `.jd-temata-blok` má stejné odsazení shora a zleva
  jako karta programu, aby nadpisy stály na stejné lince (na mobilu na stejné svislici) — při změně odsazení
  `.jd-karta` upravit i `.jd-temata-blok`. Obsah: stejné odrážky jako karta jednání na Domů (`_zaznam_bod()`). Rada
  a zastupitelstvo bez zápisu a bez souboru shrnutí mají první 3 věcné body z pozvánky. Od šířky 900 px
  stojí v levém sloupci o šířce 380 px, stejně jako výpis bodů v kartě na Domů (karta 420 px minus
  odsazení; při změně šířky té karty upravit i `.jd--sloupce`). Na užší obrazovce jsou nad ostatním obsahem.
- **Článek** (jen u jednání se souborem shrnutí s blokem „## Článek“ nebo starším „## Shrnutí“ a zveřejněným zápisem) je v bílé kartě jako Program, v pravém sloupci vedle „Stručně“ nad kartou Program, s nadpisem „PečkyBot shrnutí“ a menším dovětkem „(článek od AI)“ (stejný nadpis má okno na Domů). HTML skládá `_zaznam_shrnuti(…, jen_telo=True)` při buildu do `jednani/detail-shrnuti.json` → `data.json` jednání, pole `clanek`; `jDetailPanelyHtml()` v `assets/jednani-detail.js`. Zvýraznění `==…==` je tučně, citace „…“ kurzívou (`assets/styles.css`, `.zaznam-clanek-text`). Tělo je rozdělené na oddíly s mezititulkem (řádek `### Text` → `<h4 class="zaznam-clanek-nadpis">`). Vybraná citace je samostatný odstavec s avatarem mluvčího (řádek `> Jméno (id), funkce: „text“` → `blockquote.zaznam-clanek-citat`, avatar z Lidí); barva mezititulků podle typu jednání. Pod oddílem může být blok „Související“ (řádek `+ Související: id, usneseni:UZ-…, jednani:…`) s pilulkami odkazů na sekce webu; popisky a adresy skládá `_souvisejici_html()` v `scripts/build.py`, neznámý cíl shodí build. Formát a pravidla psaní: `INSTRUKCE-shrnuti-schuzky.md` §5.
- **Program jednání** je v pravém sloupci (na úzké obrazovce pod tématy): seznam bodů s usneseními,
  u výborů a komisí i hosté, shrnutí ze zápisu a usnesení. Délka bodu je bez popisku (význam v nápovědě po
  najetí myší), stojí na prvním řádku bodu u rozbalovací ikony na všech šířkách; odkaz na video je pod názvem.
  Bez témat zabírá celou šířku (včetně starších jednání z úřední desky, archivu a novin, která mají
  jen text dokumentu).
- **Tlačítka Video a Audio** (`jZaznamyHtml()`, `.meeting-cta`, řádek `.jd-cta`) jsou kulatá bílá CTA tlačítka jako
  v bannerech, text v barvě jednání (`--mr-accent`). Stojí **pod body „Stručně“** (za řádkem „schůze trvala …“; „Video na YouTube“, „Audio (mp3)“) a vidět
  jsou jen v rozbalené kartě. Jednání bez bloku „Stručně“ je má v záhlaví karty vedle upozornění na chybějící zápis.
  „Audio (mp3)“ je odkaz na zvukový záznam (`links.audio`, jen přímý odkaz na mp3).
- **Video se na webu nepřehrává** (od 2. 12. 2026 bez vloženého přehrávače, `<iframe>` ani přepínání karty):
  tlačítko „Video na YouTube“ (u budoucího zastupitelstva „Živé vysílání od …“) otevře YouTube
  (`links.youtube`, jinak `links.livestream`) v novém okně. Karty na Domů, stránka Usnesení i odkazy
  „Video h:mm:ss“ u bodů vedou taky rovnou na YouTube. Starý trvalý odkaz `#zastupitelstvo-RRRR-MM-DD-video`
  jednání jen otevře. Soubor `video-vlozeni.json` a skript `scripts/video-vlozeni.py` (zjišťovaly, která videa
  nejdou vložit) stránka už nepoužívá.

Poznámka k videu a odkazy pod detailem jsou společné; před odkazy stojí „Zdroj:“. Odkaz na zápis rady a zastupitelstva se jmenuje podle jednání („Rada 42/2026“, `jZdrojZapis()`). Odkazy mají stejnou ikonu odkazu ven jako na Usnesení (`J_OUTLINK_ICON`, `jZdrojPopis()`; šipka „↗“ z dat se vypouští). Řádek je od kraje karty odsazený stejně jako datum v levém horním rohu. Trvalý odkaz na bod (`#…-bod-N`) ukáže program.

Data skládá build (`_jednani_detail_json()` v `scripts/build.py`) do `jednani/detail-shrnuti.json`
(hotové HTML, klíč = id jednání; soubor needitovat). Po změně souboru shrnutí nebo doplnění zápisu
stačí spustit build.

## Lokální PDF archiv (`Data/`)

Vedle `archive-YYYY-MM-DD.json` (extrahovaný text) udržujeme i syrové PDF
soubory, jeden pár na jednání:

- `Data/{datum}/podepsany-zapis.pdf` — podepsaný zápis (283/283 jednání,
  2021–2026, kompletní)
- `Data/{datum}/pozvanka.pdf` — pozvánka (jen 10/283 — dostupná pouze pro
  jednání od 1. 6. 2026, viz „Známá omezení zdroje" výše; starší trvale
  vrací serverovou chybu, ověřeno opakovaně napříč lety 2021–2025)

Kolize data (víc jednání týž den — zatím jediný případ 25. 5. 2026: Rada
20/2026 + Zastupitelstvo 3/2026) se řeší příponou složky
`-rada`/`-zastupitelstvo`.

### Zápisy výborů ZM (`Data/{datum}-financni-vybor/`, `…-kontrolni-vybor/`)

Finanční a kontrolní výbor nejsou na `usneseni.cz` — zápisy z jejich
jednání zveřejňuje jen pecky.cz (Zastupitelstvo → [Výbory ZM](https://pecky.cz/default/default/21133_vybory-zm)
→ Finanční / Kontrolní výbor → Zápisy {rok}). Staženo jednorázově
29. 9. 2026: `Data/{datum}-financni-vybor/zapis.pdf` (31 zápisů,
11/2018–6/2026) a `Data/{datum}-kontrolni-vybor/zapis.pdf` (14 zápisů,
3/2020–6/2026; stránka „Zápisy 2022" KV je na webu prázdná). Přípona
složky je vždy, i bez kolize data — jde o jiný orgán než Rada/ZM.

- Soubor se jmenuje `zapis.pdf`, ne `podepsany-zapis.pdf` — web ho tak
  neoznačuje a podpis nebyl ověřován.
- Datum složky je datum jednání. Většinou odpovídá názvu souboru na webu
  (formáty se liší: `FV_10.5.2022`, `KV-18.2.2026`, `17_6_2026`), ale dva
  soubory jsou na pecky.cz pojmenované chybně a složky jsou přejmenované
  podle data v zápisu: `KV_23.09.2023` → `2023-09-20-kontrolni-vybor`,
  `KV_16.11.2024` → `2024-11-06-kontrolni-vybor` (obojí ověřeno proti skenu).
- 31 PDF má textovou vrstvu (`pdftotext`), 14 jsou skeny bez textu — čtou
  se přes OCR: `pdftoppm -r 300 -png` + `tesseract -l ces`. OCR plete
  hlavně diakritiku ve jménech (Důrr, Kůúty) a odrážky — jména se vždy
  normalizují podle Lidí, sporná místa (hlasování) ověřit proti obrázku.
- Na rozdíl od `usneseni.cz` pecky.cz Cloudflare neblokuje — stačí přímý
  `curl` na `/files/pecky/gallery/…`. Všech 45 souborů má různý MD5.
- Tři zápisy, které na pecky.cz chybí, stažené 29. 9. 2026 ze starého webu
  (pecky.as4u.cz → Výbory a komise → Zápisy finančního/kontrolního výboru):
  `2023-11-23-financni-vybor`, `2025-05-21-kontrolni-vybor`,
  `2025-11-19-kontrolni-vybor`. Starý web má zbylé zápisy taky (se správným
  datem v popisku odkazu), ale od jara 2026 se neaktualizuje.
- Obsah je vytěžený do `vybory.json` (všech 48 zápisů), viz
  „Jednání výborů ZM (`vybory.json`)“ níže.

### Jednání výborů ZM (`vybory.json`)

Samostatný soubor vedle `pecky-jednani.json` — ten se přírůstkově plní
z usneseni.cz a výbory by se v něm míchaly se scraperem. `content/jednani.html`
načte oba a spojí je do jednoho chronologického seznamu; filtr
„Finanční výbor“ / „Kontrolní výbor“, trvalé odkazy `#financni-vybor-{datum}`
a `#kontrolni-vybor-{datum}`. Stav 29. 9. 2026: 48 jednání (32 FV, 16 KV)
a 75 usnesení — všechny zápisy zveřejněné na pecky.cz (FV od 11/2018,
KV od 3/2020) a tři, které má jen starý web pecky.as4u.cz (FV 23. 11. 2023,
KV 21. 5. 2025, KV 19. 11. 2025; `links.minutes` u nich míří na as4u). Složení výborů 2018–2022 je v Lidech (viz `lide/README.md`
→ „Finanční a kontrolní výbor ZM“), aby šly vykreslit avatary přítomných.

Záznam má stejná pole jako jednání Rady/ZM, s těmito rozdíly:

- `id` (`financni-vybor-2025-11-11`) místo `uuid` (to je `null`),
  `number: null` — výbory jednání nečíslují.
- `time`/`time_end` a z nich `duration_seconds`, jen když zápis uvádí obojí.
  `venue` jen když ho uvádí zápis (nedopočítávat z pozvánek v jiných zápisech).
- `links.minutes` = PDF na pecky.cz (lokální `Data/` je v `.gitignore`),
  `links.source_page` = stránka „Zápisy {rok}“.
- `attendance.present_names` / `absent_names[{name, note}]` s plnými jmény
  a tituly podle Lidí, i když zápis píše jen příjmení nebo iniciálu.
  `note`: `omluven(a)`, `neomluven(a)`, nebo `nepřítomen/nepřítomna, zápis
  důvod neuvádí`, když zápis chybějícího člena vůbec nezmiňuje.
  `total` = počet členů výboru v tu chvíli (KV 6. 11. 2024 měl 6).
  Navíc `arrived_late[{name, time}]`, `left_early[{name, time}]` (na
  stránce viditelně v detailu, bez důvodu — ten je v PDF) a
  `guests[{name, note}]` (funkce hosta).
- `agenda[{n, t}]` doslovně z programu zápisu, bez délek. Zápis bez
  programu → `[]` („Zápis neuvádí program jednání“).
- `resolutions[{n, text, pro, proti, zdrzel, adopted, vote_names?, note?}]`
  — text doslovně, `n` jen když ho zápis dává (`1`, `KV-1/2026`).
  **Patří sem i neschválené návrhy** (`adopted: false`, štítek
  „Neschváleno“), protože výbor o nich formálně hlasoval. `vote_names`
  jen když zápis jména uvádí; rozpory v zápisu jdou do `note`, neopravují se.
- `chair`, `recorded_by`, `attachments[]` (přílohy podle zápisu),
  `extraction{method: pdftotext|ocr, checked, note}` — poznámka ke
  čtení zápisu (překlepy, nejasnosti, odkazy na nezveřejněná jednání).

Zápisy odkazují na jednání, jejichž zápis není zveřejněný ani na pecky.cz,
ani na starém webu: FV 12. jednání (12/2019–2/2020), ohlášené FV 18. 3. 2020,
KV před 5. 3. 2020 a ohlášené KV 23. 3. 2020, ohlášené KV 6. 10. 2021
a KV 5. 9. 2023 — přiznáno v calloutu na stránce (příklady). FV 23. 11. 2023
a KV 19. 11. 2025 se našly na starém webu (doplněno 29. 9. 2026).

**Zvláštnosti zápisů 2018–2022** (FV za předsedy Vodičky, KV za předsedy
Palusky): FV v zápisech číslovalo jednání („3. jednání“ … „20. jednání“,
číslo je jen v `extraction.note`, `number` zůstává `null`), chodilo
kontrolovat jednotlivé příspěvkové organizace a o dílčích doporučeních
hlasovalo průběžně — každé hlasované doporučení je samostatný záznam
v `resolutions`. Většina usnesení ale výsledek hlasování neuvádí →
`pro/proti/zdrzel: null`, `adopted: null` (štítek jen podle slovesa,
u hlasování „hlasování zápis neuvádí“). Čas a místo často chybí a jsou
doplněné z ohlášení v předchozím zápisu („Příští zasedání: …“) — vždy
s poznámkou v `extraction.note`. Zápis 22. 11. 2018 neuvádí účast
(`present: null`), 28. 11. 2018 jen hlasující. Zápisy KV 2021 Lenku
Krúpovou vůbec nezmiňují — není jisté, jestli byla ještě členkou, proto
v nich není ani mezi nepřítomnými (přítomní + nepřítomní tu dávají 6 ze 7).

**Pravidlo pro účast:** jinak zápis v datech vždy vede všechny členy
výboru — přítomné i chybějící (s poznámkou „zápis důvod neuvádí“, když
chybějícího nezmiňuje). Na tom stojí počty účasti u osob v Lidech
(`assets/osoba.js` → `lAttachVyborAttendance`): kdo u jednání není
uveden vůbec, tehdy ve výboru nebyl a jednání se mu nezapočítá.

### Kontrola nových zápisů výborů (týdně, skill `DoPecek-vybory-check`)

Výbory nejsou na usneseni.cz, takže je kontrola Jednání (scraper, Chrome)
nepokrývá — běží zvlášť, ve stejném týdenním běhu. Zdroj je pecky.cz,
funguje i přímý `curl`, žádný prohlížeč netřeba.

1. `python3 jednani/scripts/vybory-check.py` — vypíše složení obou výborů
   podle webu a každý zápis, jehož URL ještě není v `vybory.json`
   (`links.minutes`; u starého webu pecky.as4u.cz podle výboru + data
   z popisku odkazu), stáhne do `Data/{datum}-{financni|kontrolni}-vybor/zapis.pdf`.
   Datum je jen z názvu souboru — **vždy ověřit proti textu zápisu**
   (dvakrát už byl chybný), případně složku přejmenovat.
2. **Složení:** liší-li se výpis od Lidí (aktuální vazby „člen/předseda
   finančního|kontrolního výboru“), dohledat usnesení ZM o volbě/odvolání
   a upravit `lide/affiliations.json` podle `lide/README.md` → „Finanční
   a kontrolní výbor ZM“. Samotný výpis na webu stačí jen jako potvrzení,
   datum změny se bere z usnesení. Web píše „Metalák“ — to je známý
   překlep, ne změna.
3. **Vytěžení** nového zápisu do `vybory.json` podle struktury v „Jednání
   výborů ZM (`vybory.json`)“ výše: text přes `pdftotext -layout`, sken
   přes `pdftoppm -r 300 -png` + `tesseract -l ces`, sporná místa (jména,
   hlasování) proti obrázku stránky. Všichni členové výboru musí být
   v `present_names` nebo `absent_names` (kontrola: `present +
   len(absent_names) == total`) — na tom stojí počty účasti v Lidech.
   Přepočítat `meta.meetings_count` / `resolutions_count`.
4. **Promítnutí:** týká-li se zápis tělocvičny (financování, úvěr —
   `UZ-24-4/26` ukládá FV podávat zprávu o úvěru aspoň jednou ročně),
   nový řádek v Tělocvičně → „Financování a finanční výbor“; týká-li se
   konkrétní parcely z tabulek Pozemků, callout „Kontrolní výbor
   k pozemkům“ v `content/pozemky.html` (mimo generované tabulky).
5. `python3 kalendar/scripts/update-kalendar.py` a `python3 scripts/build.py`.
6. Pro každé nově přidané jednání výboru vypracovat shrnutí podle
   [`INSTRUKCE-shrnuti-schuzky.md`](INSTRUKCE-shrnuti-schuzky.md)
   a uložit ho do nového souboru `jednani/shrnuti/{datum}-{typ}.md`
   (např. `2026-08-28-kontrolni-vybor.md`); připojit ho k výpisu běhu.
7. Do shrnutí běhu vlastní řádek „Jednání — výbory“ (i „zkontrolováno,
   beze změny“); při změně přepsat řádek Jednání v `README.md` → „Stav
   sekcí“.

### Zápisy komisí RM (`Data/{datum}-sportovni-komise/`, `…-kulturni-komise/`, `…-stavebni-komise/`, `…-pracovni-skupina/`)

Komise rady města zveřejňuje jen pecky.cz (Rada města → [Komise RM](https://pecky.cz/default/default/21179_komise-rm)
→ komise → „2018-2022“ / „2022-2026“); stejně jako u výborů stačí přímý `curl`.
Rozsah: **obě volební období** (zápisy před 2018 web nemá). Staženo
30. 9. 2026 (49 jednání): 2022–2026 — sportovní komise 7 (4/2023–2/2026), kulturní
komise + pracovní skupina pro oslavy 100 let povýšení Peček 9, stavebně-dopravní
komise 4 (1/2024–9/2025); 2018–2022 — sportovní komise 8 (12/2018–6/2022), kulturní
komise 10 (12/2018–8/2022), stavební komise 10 (12/2018–3/2022), Sbor pro občanské
záležitosti 1 (13. 12. 2018).

- **Sociální komise zápisy nezveřejňuje.** Web výslovně uvádí, že
  anonymizované zápisy kvůli ochraně osobních údajů zveřejňovány nebudou
  a neanonymizované jsou k nahlédnutí na úřadě. **Sbor pro občanské
  záležitosti** má zveřejněný jediný zápis (13. 12. 2018, stránka komise
  ho drží přímo, bez podstránky po letech). Na stránce Jednání je to
  přiznané v calloutu; skript hlídá obojí (kdyby zápis přibyl, ohlásí ho).
- **Volební období 2018–2022:** komise ve zcela jiném složení; společná
  jednání sportovní a stavební komise (23. 5. a 27. 6. 2019) mají na
  pecky.cz zápis u každého orgánu zvlášť (různá čísla jednání, téměř totožný
  obsah) — v datech jsou jednou pod typem „Sportovní komise“ s `bodies`
  obou orgánů a druhý zápis je v `links.minutes_more`. Zápis stavební komise
  z 27. 11. 2019 je na webu vystavený dvakrát (stejný soubor). Původní „školská
  a kulturní komise“ (13. 12. 2018) byla po prvním jednání rozdělena a je
  vedená jako Kulturní komise. Soubor „informace-kulturni-komise-1.pdf“ není
  zápis (vyjádření předsedkyně z doby covidu) a vytěžen není. U 4 kulturních
  zápisů z let 2019–2020 je zveřejněn jen program jednání (přiznáno v
  `extraction.note` a na stránce).
- **Společná jednání kulturní komise a pracovní skupiny jsou na pecky.cz
  dvakrát** — pět zápisů (9. 1., 20. 3., 22. 5., 28. 5. 2024, 2. 9. 2025) je
  vystavených jako dva různé soubory (jiný MD5, stejný obsah) na stránce
  kulturní komise a pracovní skupiny. V datech jsou jednou; složka se jmenuje
  podle `type` (`kulturni-komise`). Zápisy 19. 9. 2024 a 30. 1. 2025 jsou
  jen u pracovní skupiny (19. 9. 2024 je ale ve skutečnosti „schůzka kulturní
  komise a komise pro oslavy“, proto má typ Kulturní komise a `bodies`
  obou orgánů; 30. 1. 2025 je čistě pracovní skupina).
- 2022–2026: zápisy z 18. 1. 2023 a 20. 3. 2024 jsou skeny (OCR: `pdftoppm -r 300 -png`
  + `tesseract -l ces`), zbylých 18 má textovou vrstvu. 2018–2022: 10 zápisů je
  skenů (kulturní 7, sportovní 3, stavební žádný), sportovní zápisy
  z let 2018–2019 mají vadnou textovou vrstvu z OCR (rozházená písmena). OCR plete
  diakritiku ve jménech (Můller) — jména se normalizují podle Lidí.

### Jednání komisí RM (`komise.json`)

Samostatný soubor vedle `vybory.json`, načítaný stejně (`content/jednani.html`
soubory spojí do jednoho chronologického seznamu; filtr **Komise** ukazuje
všech pět typů, konkrétní jednání mají trvalý odkaz
`#sportovni-komise-2024-02-06`, `#kulturni-komise-…`, `#stavebni-komise-…`,
`#pracovni-skupina-…`, `#sbor-…`). Stav 30. 9. 2026: 49 jednání, 102 usnesení.

Záznam má stejná pole jako ve `vybory.json` (viz výše) a navíc:

- `group: "komise"` — podle něj `jIsKomise()` odliší komise od výborů
  (`jIsVybor()` platí pro obojí, protože jednání mají shodné vykreslení).
- `type` — `Sportovní komise`, `Kulturní komise`, `Stavebně-dopravní komise`
  (do 2022 „stavební komise“), `Pracovní skupina pro oslavy 100 let`,
  `Sbor pro občanské záležitosti`.
- `bodies` — orgány, kterých se jednání týká (společné jednání má dva:
  `["Kulturní komise", "Pracovní skupina pro oslavy 100 let"]`); podle toho
  Lidé párují docházku s vazbou člena. `links.minutes_more[]` = další zápis
  téhož jednání (`{label, url}`), když ho druhý orgán vede zvlášť.
- `summary[]` — krátké věcné shrnutí z textu zápisu (komise často nehlasují,
  bez shrnutí by u jednání bez usnesení nebylo vidět nic než program).
  Jen to, co v zápisu stojí, žádné vlastní závěry.
- `number` je vždy `null`: sportovní komise sice zápisy číslují („5. jednání“),
  ale po ročních řadách (2024: 1., 2., …, 5.), takže číslo nejde spojit se
  zápisy dalších let; zůstává jen v `extraction.note`.

**Rozdíly proti výborům:**

- **Účast:** `present_names` + `absent_names` jsou jen lidé, které zápis
  jmenuje. Výjimka: zápis sportovní komise uvádí „Celkem 12 členů komise“
  — člen, kterého zápis nezmiňuje (Šestáková 10. 2. 2026), je mezi
  nepřítomnými s poznámkou „zápis důvod neuvádí“. U stavebně-dopravní a kulturní
  komise se celkový počet členů v zápisech nepíše a `total` = jmenovitě
  uvedení. V Lidech proto u komisí stojí „jen ta, kde je zápis jmenuje“
  (`L_ATTENDANCE_ROLES` v `content/lide.html`).
- **Usnesení:** komise většinou nehlasují o číslovaných usneseních.
  Do `resolutions` patří to, co zápis označuje jako „Usnesení“ nebo
  „Komise doporučuje“, a hlasované doporučení (u sportovní komise každá
  dotace oddílu zvlášť; text sestavený z tabulky a hlasování — poznamenáno
  v `extraction.note`). Závěrečná formule „všechny body navrženého
  programu byly projednány a schváleny“ **není** usnesení a nezapisuje se.
  „Všichni pro“ = počet přítomných (poznámka v `extraction.note`); doporučení
  bez hlasování mají `pro/proti/zdrzel: null`, `adopted: null`.
- U dotací oddílům jde o **doporučení pro RM** — schvaluje je až rada.
- Sportovní komise 24. 10. 2024 uvádí 9 přítomných, ale jmenuje 8
  (Krejčí chybí mezi přítomnými i omluvenými) — počet 9 je ze zápisu,
  jméno se nedopočítává.

**Rozpory se složením v Lidech (zjištěno 30. 9. 2026, neopraveno):**

- Stavebně-dopravní komise: Lubomír Metelák je na pecky.cz mezi členy, ale
  v žádném zápisu 2024–2025 se nevyskytuje; Tomáš Vodička je v Lidech člen,
  na pecky.cz už není a v zápisech taky ne (odchod nedatován). Jiří
  Katrnoška je v Lidech členem od 14. 11. 2022, v zápisech je poprvé
  5. 6. 2024 (17. 1. 2024 ani omluven není).
- Sportovní komise: web uvádí 11 členů, bez Ladislavy Šátkové ml.; zápisy
  2023–2026 ji ale vedou jako členku a Lidé také.

### Kontrola nových zápisů komisí (týdně, skill `DoPecek-komise-check`)

Běží ve stejném týdenním běhu jako kontrola výborů; zdroj pecky.cz, stačí `curl`.

1. `python3 jednani/scripts/komise-check.py` — vypíše složení všech pěti komisí
   podle webu a každý zápis (2018–2026), který ještě není v `komise.json`
   (porovnává komisi + datum z názvu souboru, ne URL — kvůli dvojím
   souborům u společných jednání); stáhne do
   `Data/{datum}-{sportovni-komise|kulturni-komise|stavebni-komise}/zapis.pdf`.
   Datum je jen z názvu souboru — **vždy ověřit proti textu zápisu**.
   Zápis pracovní skupiny přejmenovat složku na `…-pracovni-skupina`.
2. **Složení:** liší-li se výpis od Lidí (vazby `role_type: "komise"`),
   dohledat usnesení RM o jmenování/odvolání (viz `lide/README.md` →
   „Komise RM“) a upravit `lide/affiliations.json`. Rozpory výše jsou známé.
3. **Vytěžení** do `komise.json` podle struktury výše: text přes
   `pdftotext -layout`, sken přes `pdftoppm -r 300 -png` + `tesseract -l ces`.
   Jména normalizovat podle `lide/people.json`, hosty nechat tak, jak je zápis
   uvádí. Přepočítat `meta.meetings_count` / `resolutions_count`.
   Ověřit `present ≤ len(present_names) + len(absent_names)`.
4. **Promítnutí:** týká-li se zápis tělocvičny (starosta či předseda komise
   informuje o dostavbě ZŠ), nový řádek v Tělocvičně → „Tělocvična v komisích
   rady města“ (`content/telocvicna.html`); týká-li se konkrétní parcely,
   sekce Pozemky (viz `detailní postup katastru v jednani/README.md`).
5. **Kalendář:** `python3 kalendar/scripts/update-kalendar.py` — nová jednání komisí (i pracovní skupiny
   a Sboru) přidá jako události kategorie `vybor` a hned je synchronizuje do Google Kalendáře (generátor
   sync spouští sám, viz `kalendar/README.md`). Pak `python3 scripts/build.py`. Domů (`_dash_jednani`)
   komise zatím nezahrnuje.
6. Pro každé nově přidané jednání komise, Sboru, pracovní skupiny nebo
   školské rady vypracovat shrnutí podle
   [`INSTRUKCE-shrnuti-schuzky.md`](INSTRUKCE-shrnuti-schuzky.md)
   (u nich vycházet z `summary[]`), uložit do nového souboru
   `jednani/shrnuti/{datum}-{typ}.md` (např. `2026-02-10-sportovni-komise.md`)
   a připojit k výpisu běhu.
7. Do shrnutí běhu vlastní řádek „Jednání — komise“ (i „zkontrolováno,
   beze změny“); při změně přepsat řádek Jednání v `README.md` → „Stav sekcí“.

### Školská rada ZŠ Pečky (`skolska-rada.json`, `Data/{datum}-skolska-rada/`)

Školská rada je orgán školy (zřizovatel město), ne komise rady města, ale v datech
i na stránce se vede s komisemi (`group: "komise"`, filtr **Komise**, `type:
"Školská rada"`, trvalé odkazy `#skolska-rada-{datum}`). Zdroj je web školy —
[Zápisy a dokumenty ŠR](https://www.zspecky.cz/skola/skolska-rada/zapisy-a-dokumenty-sr/),
ne pecky.cz. Stav 28. 11. 2026: **35 jednání** (7. 9. 2009 – 10. 11. 2026), 62 usnesení.
Soubory jsou stažené do `Data/{datum}-skolska-rada/` (zapis.pdf nebo zapis-N.jpg + `zdroj.txt`
s odkazem na stránku školy; `Data/` je v `.gitignore`).

- **Struktura webu školy:** každé jednání je vlastní podstránka s přílohou (většinou
  PDF, u starších zápisů obrázky JPG); dva záznamy drží víc jednání v jednom souboru —
  „Zápis 2009-10“ (PDF se zápisy 7. 9. a 13. 10. 2009; soubor je kvůli tomu ve dvou složkách)
  a „Zápisy 2011-12“ (6. 10. 2011 a 24. 4. 2012). Stránka „zápis z jednání školské rady“
  (17. 9. 2013) nemá přílohu a „zápis z jednání rady školy“ (10. 10. 2013) je jen titulní
  strana téhož zápisu jako „Zápis z jednání ŠR ze dne 10. 10. 2013“ (jeden záznam,
  druhá stránka v `links.minutes_more`). Nejsou tu volební řád, výroční zprávy ani výsledky
  voleb — jen zápisy z jednání.
- **Kvalita zdroje:** téměř všechny zápisy před 2023 jsou skeny (OCR, u 2009–2016 nízké
  rozlišení ~500×770 px, ověřováno proti obrázku); od 2023 mají textovou vrstvu.
  Zápis z 31. 8. 2023 je na hlavičkovém papíru Města Pečky („VÝBORY – KOMISE“).
- **Jména členů:** zápisy do 2014 a 2019–2022 uvádějí členy jen příjmením („p. Katrnoška, pí. Krúpová“,
  „paní Astrová, pan Korouš“). V datech jsou celými jmény podle Lidí tam, kde jde osobu spolehlivě určit
  z jiného zdroje: výsledky voleb rodičů a doplňovacích voleb na webu školy (Procházka, Hovorka, Literová,
  Chárová, Charousová, Minaříková), jmenování rady města v Pečeckých novinách (Katrnoška, Jedlička, Krúpová,
  Homan, Horynová), výčet členů v zápisu 15. 6. 2015 a zápisy od 2023. **Iveta Minaříková (zápisy 2015–2019) je
  dnešní Bc. Iveta Dvořáková** (`dvorakovai`, dřívější příjmení v `former_last_names`), v datech vedená jejím
  dnešním jménem. Neurčeni (zůstávají příjmením): Astrová, Taxová, Korouš (rodiče 2019–2022), Hájková (2014),
  Charouzová/Charousová jako přepis téhož příjmení a „p. Zajíc“ (ředitel) v zápisech do 2022. Kozáková, Píšová
  a Vinohradníková jsou vedeny celým jménem po celou dobu (pedagožky se shodným příjmením v zápisech 2009–2026).
- **Účast a hlasování:** `total` je počet členů rady (9), zápis ho ale zpravidla nepíše.
  U hlasování per rollam (3. 9. 2020, 20. 11. 2020, 24. 11. 2021, 22. 6. 2022) zápis nejmenuje
  přítomné; datum jednání je datum zápisu. Zápis „ze 3. 9. 2020“ jmenuje 7 hlasujících ze 9.
- **Ochrana osobních údajů:** zápis z 7. 11. 2024 obsahuje diskuzi o personální záležitosti
  konkrétního zaměstnance školy (nepravomocně rozhodnutá věc). V datech ani ve shrnutí
  není jméno ani obsah přepsán (`extraction.note`); zůstává jen v původním zápisu, na který
  jednání odkazuje.
- **Lidé:** členové rady mají u vazeb `školské rady ZŠ Pečky` (organizace `zs-pecky`) počítanou
  docházku (`L_ATTENDANCE_ROLES` v `content/lide.html`), a to jen tam, kde se jméno v zápisu shoduje.
  Členství a začátky mandátů (jmenování RM, volby, ustavení rady) jsou popsané v `lide/README.md` →
  „Školská rada ZŠ Pečky — členové 2009–2026“ (30. 9. 2026).
- **Další dokumenty ze stránky ŠR** jsou v `Data/skolska-rada-dokumenty/{stránka}/` (volební řád 2025, doplňovací
  volby 2009, výsledky voleb 2011 a 2014, výroční zprávy 2016/17 a 2017/18, hlasování o VZ 2015/16, volební lístek 2011;
  u každého `zdroj.txt` a `stranka.txt` s textem stránky). Z nich jsou vytěžené jen údaje o volbách a schvalování
  (klíče `election_rules`, `elections`, `other_decisions` v `skolska-rada.json`; stránka je nezobrazuje). U volebních
  výsledků se jmenují jen zvolení členové — kandidáti, kteří zvoleni nebyli, jsou soukromé osoby a jména se
  nepřepisují. Výroční zprávy školy nevytěženy (jde o dokumenty školy, ne rady).

**Kontrola nových zápisů (týdně):** `python3 jednani/scripts/skolska-rada-check.py` —
porovná záznamy se zápisy na webu školy s `skolska-rada.json` (podle data v názvu záznamu),
stáhne nové do `Data/{datum}-skolska-rada/`; vytěžení do `skolska-rada.json` je ruční krok
(struktura jako `komise.json`, viz „Jednání komisí RM“ výše; počty přepočítat v `meta`).
Promítnutí: týká-li se zápis tělocvičny, řádek v Tělocvičně → „Tělocvična v komisích rady
města a ve školské radě“. **Kalendář:** nové jednání školské rady se zapisuje jako událost stejně jako komise
(`python3 kalendar/scripts/update-kalendar.py`, sync do Google se spouští sám). Skript hlídá jen zápisy jednání; ostatní dokumenty ŠR
(výroční zprávy, volební řád) ne.

### Stahování pozvánek a podepsaných zápisů (pro budoucí doplnění)

Cloudflare blokuje jakýkoli non-browser přístup (curl, přímé HTTP) —
jediná cesta je opravdový prohlížeč (Claude in Chrome). Postup:

1. **Jednorázové nastavení Chrome** (klíčové!): otevři
   `chrome://settings/content/pdfDocuments` a zapni „Download PDFs instead
   of automatically opening them in Chrome". Bez toho se PDF otevře
   v interním PDF.js prohlížeči a pozvánka (na rozdíl od zápisu) vyžaduje
   ruční klik na stahovací tlačítko + potvrzení nativního OS dialogu „Kam
   uložit" — ten automatizace nevidí ani nemůže odkliknout. Se zapnutým
   nastavením se OBA typy dokumentů stahují stejně: přímou navigací na URL,
   automaticky, bez klikání.
2. `python3 _pending_chunk.py <zapis|pozvanka> <N>` — vypíše dalších N
   dosud chybějících jednání jako JSON (`date`/`number`/`year`/`type`/`url`).
3. Přes `browser_batch` navigovat postupně na `url` každého jednání
   (navigate + wait ~2 s), v dávkách ~15–20 (víc zvyšuje riziko serverové
   503 i záměny dokumentů, viz past níže).
4. Než spustíš organize, počkej ~10–15 s a ověř (`ls ~/Downloads/*.pdf | wc -l`
   dvakrát po sobě), že se počet PDF v `~/Downloads` ustálil — stahování
   velkých souborů má zpoždění za navigací. Organize spuštěný předčasně nic
   nerozbije, jen nechá ještě-nedokončené soubory na příště.
5. `python3 _organize_downloads.py <zapis|pozvanka> <chunk.json>` — spáruje
   stažené soubory s jednáními v chunku a přesune do `Data/{datum}/`.
6. Opakovat, dokud `_pending_chunk.py` nehlásí 0 zbývajících. U pozvánek to
   validně skončí na ~10 (starší jednání trvale nedostupná — nemá smysl
   zkoušet dál, ověřeno vzorkem napříč všemi lety).

**Kritická past — záměna dokumentů mezi jednáními.** Rada i Zastupitelstvo
číslují jednání odděleně od 1 každý rok, takže „č. 4/2023" v názvu
staženého souboru může patřit dvěma různým jednáním. Horší: web občas (při
rychlých po sobě jdoucích requestech; přesná příčina neznámá) **vrátí pro
jedno UUID obsah jiného jednání se stejným číslem** — zjištěno opakovaně
u obou typů dokumentů. `_organize_downloads.py` proto po každém běhu
porovná MD5 hash všech souborů daného typu napříč `Data/` a nahlásí
`DATA INTEGRITY WARNING`, pokud jsou dva různé dny bit-identické. Postup
při nálezu: smazat oba soubory a stáhnout znovu každý zvlášť, jednotlivou
navigací (ne v dávce), s ověřením hashe před finálním uložením.

## Jednání jen z bodu programu Rady, ještě bez vlastní Pozvánky (od 28. 9. 2026)

Ještě o krok dřív než „Jednání jen s Pozvánkou" níže: Rada na svém
jednání běžně schvaluje **termín a program příštího zasedání ZM** jako
vlastní bod programu (i s usnesením) — a to o dost dřív, než ZM samo
dostane na `usneseni.cz` vlastní UUID/Pozvánku (ta se zveřejňuje jen
pár dní předem). První případ: **Zastupitelstvo 7/2026 (7. 10. 2026)**,
zapsáno na žádost uživatele 28. 9. 2026 z bodu 16 zápisu **Rady
34/2026 (21. 9. 2026)**, usnesení `UR-309-34/26`: „Rada města schvaluje
termín a program zasedání ZM dne 7.10.2026 od 16.30 hodin v Kulturním
domě, Tř. Jana Švermy čp. 255, Pečky."

Záznam má na rozdíl od „Jednání jen s Pozvánkou" **`uuid: null`**
(žádné zatím neexistuje) a **`links` úplně `null`** včetně
`invitation` (žádná Pozvánka na ZM samotné ještě nevyšla). `venue`
a `time` ale znát jde — jsou přímo v textu usnesení Rady. `agenda: []`
a `resolutions: []` zůstávají prázdné, protože vlastní program/usnesení
ZM se z bodu Rady nedají vyčíst (Rada schvaluje jen termín, ne
jednotlivé body) — nevymýšlet je. Na webu se to zobrazí korektně samo:
`content/jednani.html` u budoucího jednání bez `links.minutes` ukáže
štítek „PLÁNOVÁNO" a text „Program ani usnesení k tomuto jednání
nejsou zveřejněné", stejnou logikou jako u běžného „jen Pozvánka"
záznamu níže — není potřeba žádná zvláštní podmínka v kódu.
`kalendar/scripts/update-kalendar.py` zvládá `uuid: null` bez úprav
(`source_ref` má fallback na stabilní `id`, viz `sync-google.py`).

**Důležité pro příští běh kontroly:** až `usneseni.cz` zveřejní
skutečnou Pozvánku/UUID pro Zastupitelstvo 7/2026, **tenhle záznam
aktualizovat na místě** (doplnit `uuid`, `links`, `agenda` ze skutečné
Pozvánky) — **nezakládat nový, duplicitní záznam**. Poznat ho jde podle
kombinace `type`+`date` (Zastupitelstvo, 2026-10-07) při `uuid: null`.
Stejné pravidlo platí pro jakékoli další jednání zapsané tímhle
postupem v budoucnu.

## Jednání jen s Pozvánkou (od 21. 8. 2026)

Od 21. 8. 2026 platí, že se do `pecky-jednani.json` zaznamenává i jednání,
které má na webu zatím jen Pozvánku — bez zápisu
a usnesení (dřív se takové jednání při kontrole přeskakovalo). Záznam má
prázdné `resolutions: []`, `links.minutes`/`links.pdf`/`links.resolutions`
`null`, `agenda` vyplněnou z textu Pozvánky. Až web zveřejní zápis
a usnesení, jednání se doplní stejně jako běžný přírůstek.

**Zdroj `agenda` u takového záznamu:** Pozvánka je na `usneseni.cz` jen PDF
za Cloudflare — přímý `fetch()`/`curl` dostane 403. Funkční postup v Claude
in Chrome session bez přístupu k reálné složce Stažené soubory (tedy mimo
plný scraper výše): v kontextu stránky `fetch(url, {credentials:'include'})`
načte PDF jako `ArrayBuffer` (cf_clearance cookie prohlížeče projde), pak
`pdf.js` (`cdnjs.cloudflare.com/ajax/libs/pdf.js/…/pdf.min.js`, dynamicky
vložený `<script>`) z něj v prohlížeči vytáhne čistý text (`getTextContent()`
po stránkách) — ten už jde vrátit ven jako běžný string. Syrové PDF bajty
(base64) ven vrátit nejde — nástroj pro spouštění JS v prohlížeči takový
výstup blokuje jako bezpečnostní opatření proti exfiltraci binárek — takže
`Data/{datum}/pozvanka.pdf` u těchto dvou jednání (Zastupitelstvo 5/2026,
Rada 30/2026) zatím **chybí**; doplnit při příštím běhu plného scraperu
(sekce „Stahování pozvánek a podepsaných zápisů" výše, který běží s reálným
přístupem ke stažením).

## Nesoulad číslování videí na YouTube (zjištěno 21. 8. 2026)

Kanál @mestopecky čísluje videa zasedání ZM ve svých vlastních titulcích
odděleně od oficiálního číslování usneseni.cz — od jara 2026 se rozešly.
Jednání **3/2026 (25. 5. 2026)** nemá na kanálu žádný záznam (mezera
v playlistu „Zasedání ZM" mezi videi z 22. 4. a 24. 6. 2026). Video
s titulkem **„ZM Pečky č. 3/2026, 24. 6. 2026"** patří ve skutečnosti
oficiálnímu jednání **4/2026** (ověřeno obsahem: bod „Plnění rozpočtu
k 31.5.2026" nedává smysl pro jednání z 25. 5.) — je proto v archivu
napárované na `d4c6e9ea-649c-11f1-95ba-0242c0a80003` (4/2026), ne na
`88ca441d-4dca-11f1-b28e-0242c0a80003` (3/2026). Obě jednání mají pole
`video_note` s vysvětlením, zobrazuje se i v panelu Jednání na webu.
Při doplňování `links.youtube`/`video_ts` u budoucích jednání vždy ověřit
shodu podle **obsahu** videa (program, zmíněná data), ne jen podle čísla
v titulku na YouTube.

## Přepisy záznamů zastupitelstva (`prepisy/`)

Strojové přepisy z automatických českých titulků YouTube; záznam z 25. 5. 2022,
který titulky nemá, je přepsaný ze zvuku modelem Whisper large-v3 (`mlx-whisper`,
stejný formát souborů; vymyšlené věty typu „Titulky vytvořil JohnyX.“ vypuštěné). Na webu je u jednání
rozdělených po bodech (viz níže) v rozbaleném bodu odkaz „Textový přepis“;
PečkyBot přepisy nečte. Přepis lze použít k doplnění souboru
`shrnuti/{datum}-zastupitelstvo.md` (pravidla v `INSTRUKCE-shrnuti-schuzky.md` →
„Doplnění z přepisu záznamu“); do PečkyBota se tak dostane jen v podobě shrnutí.

- `prepisy/<datum>-zastupitelstvo.txt` – text po odstavcích s časem ve
  videu; `>>` naznačuje změnu řečníka, jména řečníků v přepisu nejsou.
- `prepisy/zdroj/<datum>-zastupitelstvo.json3.gz` – původní data z YouTube
  s časovými značkami.
- Stažení a doplnění nových: `python3 jednani/scripts/youtube-prepisy.py`
  (potřebuje `yt-dlp` v PATH nebo v proměnné `YT_DLP`; už stažené
  přeskočí, `--znovu` stáhne vše znovu). Spouští se při každé kontrole
  Jednání (`detailní postup kontroly usneseni.cz v tomto README` → krok 7b) a nakonec sám
  opraví přepisy, které opravenou verzi ještě nemají.
- Dlouhá mezera v textu nemusí být chyba: 2. 4. 2025 byl při bodu
  o čestném občanství vypnutý zvuk (oznámeno v záznamu).
- **Opravy:** `python3 jednani/scripts/opravit-prepisy.py <datum>` (nebo
  `--vse`; `--nahled` nic nezapíše). Surový přepis se nemění; opravená verze
  je v `prepisy/opravene/<datum>-zastupitelstvo.txt`, seznam změn a návrhy
  k ověření v `….zmeny.md`. Opravuje podle slovníku
  `prepisy-opravy.json` a zkomolená příjmení podle adresáře `lide/`
  (automaticky jen s křestním jménem před příjmením, nebo s oslovením
  u lidí ve funkci v den jednání). Opravuje i názvy sdružení a organizací z `lide/organizations.json`
  (např. „Lidé pro pičky“ → „Lidé pro Pečky“): slovo, které se od názvu liší jedním písmenem uprostřed slova,
  a velikost písmen vlastního jména ve víceslovném názvu; jiné koncovky (skloňování) a obecně znějící názvy
  („naše Pečky“) nemění. Datumy, které titulky zapsaly číslicemi bez teček, převádí na zápis „16. 9. 2026“
  („169 2026“, „313. 2026“, „3112.2022“, „k 3112 24“), po předložce (dne, k, do, od, ze dne) i bez roku („k 3112“ → „k 31. 12.“);
  Zkomoleniny „Velké Chvalovice“ a „Pečecké noviny“ opravuje ve všech pádech (hovorové koncovky nechává);
  nejednoznačné případy („212 2024“ = 2. 12. nebo 21. 2.) se rozhodnou podle jednání z `pecky-jednani.json`, jinak zůstanou
  beze změny a jsou v `….zmeny.md` v části „K ověření“. U titulků YouTube odstraňuje váhací zvuky („eh“, „ehm“, „ee“;
  „hm“ a „mhm“ nechává) a slučuje zdvojené spojky a předložky („a a“, „že že“; „ne ne“, „tak tak“, „jo jo“ a čísla ne);
  v seznamu změn jsou jen počty. Mluvené tvary, výplňová slova a ostatní čísla neupravuje.
  Opakovanou chybu doplnit do `vsude`, jednorázovou do `jednani` s časem
  odstavce.
  Po opravě zkontrolovat automatické opravy jmen v krátkém kontextu.
- **Přepis po bodech na webu:** začátky bodů se zapisují do
  `prepisy-body.json` (klíč = id jednání; u bodu čas odstavce v opraveném
  přepisu a první slova bodu, v `konec` poslední slova jednání – vše za nimi,
  tedy i hovory po skončení, se vypouští). Pak
  `python3 jednani/scripts/prepisy-po-bodech.py` zapíše
  `prepisy/body/<id jednání>.json` a `prepisy/body/zacatky.json` (začátky bodů, z nich stránka pozná, kde je
  přepis) a vypíše začátek a délku každého bodu ke
  kontrole. Po nové opravě přepisu skript spustit znovu. Začátky se hledají
  podle toho, jak body ohlašuje předsedající („máme bod číslo …“); bez zápisu
  jde o jediný zdroj, protože `video_ts` jednání ještě nemá.
- V jednání s přepisem jdou body rozbalit, i když zápis ještě není. Odkaz
  „Textový přepis“ (`jPrepisHtml()`, `jPrepniPrepis()` v `content/jednani.html`)
  stojí v prvním řádku bodu za „Jednalo se“ a odkazem na video, text se stáhne až po kliknutí. Čas u
  odstavce (s ikonou YouTube) vede na stejné místo videa na YouTube, `>>` se ukazuje jako pomlčka
  na novém řádku a nad textem je upozornění na chyby strojového přepisu.
- U jednání se zápisem pomáhá `agenda[].video_ts` (pozice bodu ve videu):
  u ZM 8/2026 seděla na ohlášení v přepisu; začátek se i tak zapisuje podle
  věty, kterou bod začíná.
- Začátky bodů navrhuje `python3 jednani/scripts/prepisy-zacatky-bodu.py <datum> […]` (`--nahled` nic nezapíše): hledá ohlášení „bod číslo N“ podle pořadí programu a očekávané polohy
  (`agenda[].video_ts`, jinak začátek předchozího bodu + `duration_seconds`); bod bez ohlášení padne na nejbližší začátek odstavce (příznak „odhad“,
  zhruba 4 až 6 bodů na jednání, hranice může být o desítky sekund vedle). Bod, který by začal na stejném místě jako předchozí, se vynechá a nemá přepis (ZM 22. 4. 2026 body 8 a 9 byly stažené z programu; ZM 20. 9. 2023 body 13, 17 a 18 vyřazené nebo stažené, bez přepisu). Výsledek je v `prepisy-body.json`, pak `prepisy-po-bodech.py`.
  Stejně jsou přepsaná jednání 15. 6., 10. 8., 21. 9., 20. 10., 23. 11. a 14. 12. 2022, 15. 2., 21. 6. a 9. 8. 2023 skriptem `jednani/scripts/whisper-prepisy.py <datum> <složka pro zvuk>` (má-li jednání MP3 v `jednani/Data/audio-sync/`, bere zvuk z něj).
  Stejně jsou přepsaná jednání 16. 6., 15. 9., 20. 10., 10. 11. a 8. 12. 2021, 9. 2. a 30. 3. 2022. Ta nemají video, zdrojem je MP3 z webu města (`audio_offset: 0`, časy jsou časy v MP3).
- Přepis (i opravený) obsahuje chyby, hlavně ve jménech a názvech. Citaci, jméno ani
  číslo z něj nepřebírat bez ověření ve videu.

## Cloudflare

Web je za agresivní bot-ochranou. Scraper proto:
- spouští **systémové Chrome bez automatizačních příznaků** (jen `--remote-debugging-port`)
  a připojuje se přes CDP → ruční odklik Turnstile funguje,
- naviguje lidským tempem (3–8 s, konfigurovatelné v `config.json`),
- drží persistentní profil (`work/chrome-profile`) kvůli `cf_clearance` cookie,
- při detekci challenge čeká, až ho v okně odklikneš, a pokračuje sám.

Playwright headless/vlastní HTTP klienti (curl, `page.request`) dostávají 403.

**Předchozí období u výborů (30. 9. 2026, zadal uživatel).** Pod tabulkou
Finančního i Kontrolního výboru na `/jednani/absence.html` je rozbalovací
blok „Předchozí volební období 2018–2022" (tatáž `tabulka()` + vlastní
výhrada o mezerách v zápisech; `content/absence.html`, `VYHRADA_PREDCHOZI`).
Rada a Zastupitelstvo dál ukazují jen 2022–2026. Datový model se neměnil.

## Starší jednání z úřední desky (od 6. 10. 2026)

Archiv z usneseni.cz začíná v dubnu 2021 (Rada 12. 4., ZM 16. 6. 2021). Starší jednání, která byla vyvěšena
na úřední desce města, jsou **mimo `pecky-jednani.json`** (ten je přesný export a živí docházku, žebříčky
i PečkyBota) v samostatném souboru `jednani/starsi-jednani.json` — tvar záznamu jako `komise.json`
(`group: "starsi"`), navíc `doc_kind` (`zápis` / `usnesení`), `doc_title`, `posted`, `file`, `ocr`, `text`
(úroveň A: bez parsování hlasování a přítomných).
- **Obsah (74):** zápisy Rady 6/2015–12/2016 (38) + usnesení ZM 7/2015–4/2021 (36; ZM od 6/2021 už je v archivu).
- **Generuje** `python3 jednani/scripts/starsi-jednani.py` z dat Monitoringu úřední desky
  (`o-webu/uredni-deska-monitoring/<rok>.txt`, `Data/`, `Text/`). Ke každému jednání zkopíruje **jediný** soubor do
  `jednani/Data/<datum>-<rada|zastupitelstvo>/zapis.*` resp. `usneseni.*` (`Data/` je v `.gitignore`).
- **Stránka:** záznamy jsou **zamíchané do hlavního výpisu** (`content/jednani.html`, `jRenderStarsiRow`): řádek
  = datum + název dokumentu, vpravo štítek „z úřední desky“ místo seznamu osob, po rozkliknutí text usnesení /
  zápisu (`.starsi-text`) a odkaz na dokument. Načtou se jako `m._starsi` s prázdným `agenda`/`resolutions`;
  filtry Vše / Rada / Zastupitelstvo je zahrnují, fulltext hledá v jejich textu (`m._textNorm`, karta `hit-card`
  s úryvkem), hash `#rada-2015-06-08` / `#zastupitelstvo-2016-03-02` funguje jako u ostatních. Vazba výborů na
  „předchozí jednání“ (`jLinkVyborItems`) je záměrně ignoruje. Pod výpisem je vysvětlující callout s mezerami
  (hardcodovaný text — po změně dat přepsat).
- **Mezery:** ZM č. 1/2015 a 2/2015 (před začátkem desky), 3/2017, 1/2018, 4/2020 na desce nejsou; ZM 6/2018 a 7/2019
  mají na desce jen záznam bez souboru; Rada 2017–3/2021 na desce není vůbec. Duplicitní záznam ZM 2/2019 je uveden jednou.
- **Případné rozšíření (úroveň B):** z textu zápisů RM vytáhnout přítomné a hlasování po jménech, z usnesení ZM seznam
  usnesení (I.–IV.); u OCR skenů (5 dokumentů) jména ručně zkontrolovat.

### Doplnění z archivu zápisů na starém webu (od 17. 10. 2026)

Stránky `pecky.as4u.cz/cs/mesto/rada-mesta/archiv-zapisu-rm.html` a `…/zastupitelstvo-mesta/archiv-zapisu-jednani-zm.html`
(RM 1/2013–4/2021, ZM 2013–4/2021) dopňují jednání, která nemá ani usneseni.cz, ani úřední deska, ani noviny.
- `python3 jednani/scripts/as4u-archiv.py` stáhne PDF do `Data/as4u-cache/` (gitignore), vytěží text a zapíše `jednani/as4u-archiv.json`
  (jen jednání, jejichž datum není v `pecky-jednani.json`, `noviny-jednani.json` ani ve `starsi-jednani.json` z úřední desky).
  Datum ZM se bere z textu PDF (v názvu odkazu chybí).
- `starsi-jednani.py` je pak přidá do `starsi-jednani.json` (`source` = „archiv zápisů na starém webu města…“, stránka je značí
  štítkem „z archivu města“) a zkopíruje PDF do `Data/<datum>-<rada|zastupitelstvo>/`. Pořadí běhu: `as4u-archiv.py`, pak `starsi-jednani.py`.
- 17. 10. 2026: 128 zápisů RM + 8 usnesení ZM (zápis označený 8. 1. 2015 je ve skutečnosti RM z 5. 1. 2015 a už je v novinách; datum v odkazu bývá datem vyvěšení, proto se pro RM bere datum z textu). Přílohu „Zakladatelská listina Služby města Pečky s.r.o.“ skript přeskakuje.

## Jednání z Pečeckých novin (od 10. 10. 2026)

Zápisy Rady a usnesení Zastupitelstva, která vyšla v Pečeckých novinách **před** zápisy na úřední desce (první je RM
8. 6. 2015), jsou v samostatném souboru `jednani/noviny-jednani.json` (tvar jako `starsi-jednani.json`, `group: "noviny"`).
- **Obsah (195):** 165 zápisů Rady a 30 usnesení ZM z 6/2001, 2005–2006 a 11/2007–7/2015 (nejstarší RM 4. 6. 2001,
  nejmladší ZM 3. 6. 2015). Čísla 6/2015 a 7/2015 jsou zahrnuta jen u jednání před 8. 6. 2015 (RM 27. 4., 13. 5., 25. 5.,
  ZM 2/2015 3. 6.). Po 8. 6. 2015 platí úřední deska.
- **Generuje** `python3 jednani/scripts/noviny-jednani.py` z `noviny/Data/PN RRRR/*.pdf` (textová vrstva `pdftotext`, 2001–2011;
  u 2001 a 2008–2011 s opravami níže) a z OCR textu v `noviny/pecky-noviny.json` (skeny 2012–2015). Pro rychlejší ladění
  `NOVINY_CACHE=/cesta/k/cache`; `--review` vypíše začátek/konec každého jednání, `--tail N id…` posledních N řádků.
- **Postup:** nadpis „Rada města Pečky / konaná dne …“ resp. „Usnesení č. … z veřejného zasedání Zastupitelstva“ určí začátek
  a datum, konec určí (1) další nadpis, (2) OCR značka konce článku (■ čtené jako `m`, `=`, `B`, `L`), (3) první odstavec,
  který už není zápis (nadpis, VERZÁLKY, po prázdném řádku), u ZM podpisy ověřovatelů. Zalomené řádky se slepí (`reflow`).
- **Ruční opravy v skriptu** (vždy ověřeno v PDF): `TEXT_FIXES` (poškozená data nadpisů, např. „1%. dubna 201%“ → 14. 4. 2014),
  `DATE_OVERRIDE` (RM v 4/2014 má v nadpisu chybně „3. února“, z textu vyplývá 3. 3. 2014), `CUT` (konec, kde za zápisem
  následuje jiný článek), `DROP`/`TRIM` (vsunuté rámečky a řádky), `PARTIAL` (poznámka u zkráceného přepisu).
  Překlep v novinách: RM 15. 6. 2009 má v nadpisu „2008“ (uživatel potvrdil, že jde o 2009).
- **Stránka:** záznamy se načítají v `content/jednani.html` stejně jako starší jednání z úřední desky (`m._starsi`, navíc
  `m._noviny`): štítek „z novin“, po rozkliknutí text + odkaz na stranu PDF novin (`#page=N`), fulltext, hash
  (`#rada-2010-08-23`), filtry. Pod výpisem je vysvětlující callout (hardcodovaný text a počty — po změně dat přepsat).
- **Mezery a spolehlivost:** archiv novin nemá 2002–2004 a 2007, z 2001/2005–2006 jen několik čísel, z 2008–2015 chybí např. 2/2011,
  3/2011. Text je strojový přepis; u skenů mohou být vsuvky z okolních článků a chyby OCR, u několika jednání je přepis zkrácený
  (`text_note`). Ustavující zasedání 2010, 2006 a 2002 se ve `volebni-obdobi.json` nehledala (výpis nemá dělicí čáru).

**Oddělovač volebního období:** před ustavujícím zasedáním (v časovém sledu: mezi ním a posledním starším
jednáním, ve výpisu od nejnovějšího tedy pod ním) je čára s odkazem „Nové složení rady a zastupitelstva po volbách
roku RRRR“ na `/volby/RRRR/`. Řídí se datem ustavujícího zasedání (`date`) ve `volebni-obdobi.json`; pole `volby`
(`rok`, `termin`) dává popisek, adresu a nápovědu odkazu. Stejně je tomu na Usnesení (`jVolbyMezi()`
v `assets/helpers.js`). Termíny voleb: 10.–11. 10. 2014, 5.–6. 10. 2018, 23.–24. 9. 2022, 9.–10. 10. 2026.

**Hranice volebních období (`volebni-obdobi.json`):** kromě ustavujících zasedání 4. 11. 2026 a 20. 10. 2022
(obě se zlatě vyznačují i v grafu `jednani/update-youtube.py`, konstanta `USTAVUJICI`)
jsou zapsaná i **14. 11. 2018** (PN 11/2018 a 12/2018, s. 3; zasedání se posunulo kvůli návrhu na neplatnost
voleb) a **5. 11. 2014** (PN 12/2014, s. 2–3, usnesení ustavujícího zasedání). Zdroje jsou odkazy na PDF novin
s `#page=N`. Ustavující zasedání 2010 a starší se nehledala (výpis nesahá před červen 2015).

## „Zavřít“ na stránkách pro sociální sítě (`*/insta.html`)
Platí pro všechny čtyři: Jednání, Kalendář (Dnes v Pečkách), Pečecké noviny a Usnesení. Tlačítko „Zavřít“ je
krok zpět v historii prohlížeče, když se na stránku přišlo z některé stránky webu. Po otevření z odkazu odjinud,
v nové kartě nebo přímo z adresy vede na odkaz v `href` (nadřazená sekce, např. `/jednani/`). Přepínání jednání
nebo dne na stránce historii neprodlužuje. Logika je jen v `assets/common.js` (platí pro `a.overlay-close`),
do jednotlivých stránek se nekopíruje.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy Muse drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-jednani-check`

### Kontrola nových jednání (sekce Jednání)

#### Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti celý sekce „Detailní postup: kontrola usneseni.cz“ v tomto README (ne jen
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

#### Přepisy záznamů z YouTube

Při každé kontrole YouTube (kroky 6 a 7 dokumentu) stáhni i nové přepisy
zastupitelstva podle kroku 7b: `python3 jednani/scripts/youtube-prepisy.py`.
Skript nové přepisy rovnou i opraví; u nich podle kroku 7b zkontroluj opravy
jmen a do výpisu uveď počet změn a míst k ověření.
Platí i tehdy, když nové jednání nepřibylo.

#### Poznámka k prostředí

usneseni.cz (Cloudflare) i YouTube potřebují `claude-in-chrome`
(skutečné Chrome s připojeným rozšířením) — `WebFetch` a izolovaný
in-app prohlížeč tam nefungují. Není-li rozšíření připojené nebo
nereaguje, nebo narazíš-li na captchu či jinou výzvu k ověření, krok
okamžitě ukonči (neopakuj ho) a do shrnutí napiš, že je potřeba ho
spustit ručně z lokální relace s Chrome.

#### Závěr běhu

Ukonči podle posledního kroku dokumentu (výpis změn po souborech, vč.
řádku Tělocvična i při nulovém nálezu) a podle `CLAUDE.md` →
„Konvence": přepsané řádky dotčených sekcí v tabulce `README.md` →
„Stav sekcí" (Jednání, a podle nálezu i Tělocvična/Pozemky/Prostory/Kalendář),
`sources.json`, zpráva commitu. „Zkontrolováno, beze změny" je platný
výsledek u každé zkontrolované věci — nikdy nemlčet.

#### Související postupy

- Katastr/pozemky: sekce „Detailní postup: katastr a parcely“ v `jednani/README.md`
- Tělocvična (bod jednání k dostavbě): `telocvicna/README.md` →
  „Pracovní postup: týdenní kontrola"
- Prostory (pronájmy a výpůjčky): `prostory/README.md` → „Postup při nové
  kontrole“, skill `DoPecek-prostory-check`
- Docházka: `jednani/INSTRUKCE-absence.md`
- Shrnutí jednání: `jednani/INSTRUKCE-shrnuti-schuzky.md`

### Rutina `DoPecek-komise-check`

### Kontrola zápisů komisí rady města

#### Postup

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

#### Kalendář

Každé nově vytěžené jednání komise, pracovní skupiny, Sboru nebo školské rady musí skončit v Kalendáři jako
událost: po zápisu do `komise.json` / `skolska-rada.json` spusť
`python3 kalendar/scripts/update-kalendar.py` (generátor sám synchronizuje veřejný Google Kalendář — viz paměť
„Google Kalendář sync vždy“; velký sync trvá, pouštěj na pozadí). Do shrnutí patří řádek „Kalendář“ s počtem
nově přidaných událostí a případné hlášky „SYNCHRONIZACE PŘESKOČENA/SELHALA“.

#### Shrnutí nových jednání

Pro každé nově přidané jednání vypracuj shrnutí podle
`jednani/INSTRUKCE-shrnuti-schuzky.md` (Nejdůležitější témata +
Shrnutí), ulož ho do nového souboru `jednani/shrnuti/{datum}-{typ}.md`
a připoj ho k výpisu běhu.

#### Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu), řádek Jednání v `README.md` → „Stav sekcí"
(při změně), a výpis změn po souborech s vlastním řádkem „Jednání —
komise". „Zkontrolováno, beze změny" je platný výsledek — nikdy o tom
nemlčet.

### Rutina `DoPecek-vybory-check`

### Kontrola zápisů výborů zastupitelstva

#### Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti v `jednani/README.md` sekce „Jednání výborů ZM (`vybory.json`)“
   a „Kontrola nových zápisů výborů“ celé.
2. Spusť `python3 jednani/scripts/vybory-check.py` a postupuj podle kroků
   v README. Datum zápisu vždy ověř proti textu, nevěř názvu souboru.
3. Nový zápis vytěž celý (účast všech členů, program, usnesení doslova
   i s hlasováním) — nevymýšlet, co v zápisu není; mezery a rozpory patří
   do `extraction.note` nebo `note` u usnesení.
4. Nenajde-li skript nic nového a složení sedí s Lidmi, je to platný
   výsledek.

#### Shrnutí nových jednání

Pro každé nově přidané jednání vypracuj shrnutí podle
`jednani/INSTRUKCE-shrnuti-schuzky.md` (Nejdůležitější témata +
Shrnutí), ulož ho do nového souboru `jednani/shrnuti/{datum}-{typ}.md`
a připoj ho k výpisu běhu.

#### Závěr běhu

Ukonči podle `CLAUDE.md` → „Konvence": `python3 scripts/build.py`
(jen při změně obsahu), řádek Jednání v `README.md` → „Stav sekcí"
(při změně), a výpis změn po souborech s vlastním řádkem „Jednání —
výbory". „Zkontrolováno, beze změny" je platný výsledek — nikdy o tom
nemlčet.

### Detailní postup: kontrola usneseni.cz

### Kontrola nových/doplněných jednání na usneseni.cz (Claude in Chrome)

U nově přidaných nebo doplněných jednání patří k běhu i „Porovnání usnesení s usneseni.cz“ (výše).

Lehký, poloautomatický postup pro pravidelnou kontrolu, jestli na
[mesto-pecky.usneseni.cz/verejne/](https://mesto-pecky.usneseni.cz/verejne/)
nepřibylo nové jednání nebo se u existujícího nedoplnil zápis a usnesení
(oproti stavu jen s Pozvánkou). Doplňuje `jednani/pecky-jednani.json`
— lehký soubor, který pohání panel Jednání na webu (`content/jednani.html`,
promítne se do veřejné stránky `/jednani/` přes `scripts/build.py`).
Součástí postupu je i kontrola záznamů
zastupitelstva na YouTube (krok 6), časových značek jednotlivých bodů
u těch videí (krok 7), přegenerování dat sekce
[/kalendar/](../kalendar/README.md) (krok 8b), přepočet docházky pro
sekci [/jednani/absence.html](absence.html) (krok 8c), promítnutí usnesení
o pronájmech a výpůjčkách do sekce [/prostory/](../prostory/README.md)
(krok 8e) a promítnutí bodů
týkajících se stavby tělocvičny do sekce
[/telocvicna/](../telocvicna/README.md) (krok 9) — všechno dělat
při každém běhu, ne jen jednorázově.

**Vztah k ostatním dokumentům:** dřívější plán počítal s plným scraperem
(Playwright/CDP) běžícím na jiném stroji — popsaný v [SPEC.md](SPEC.md) —
který produkoval velký `archive-YYYY-MM-DD.json` vč. detail-stránek
usnesení (`detail_id`, jmenovitá hlasování). K tomu stroji už není
přístup, takže tohle je teď **jediný aktivní způsob**, jak archiv
doplňovat — přes Claude in Chrome, bez Playwright/CDP, jen ruční
prohlížeč. Spouští se buď ručně, nebo z Routine v appce Claude, která na
tento soubor jen odkazuje. Pro katastr/pozemky viz
sekce „Detailní postup: katastr a parcely“ níže v tomto README.

**Stabilní klíče:** jednání = UUID (v URL všech dokumentů); usnesení =
`number_raw` (tvar `UR-XXX-N/RR`, formát ročníku kolísá — `…/26` i
`…/2026`, vždy zapisovat verbatim). Číslo detailu usnesení (numerické
ID z `/verejne/usneseni/<id>`) se čte z `onclick`, viz krok 4.

#### Kdy spustit

Kdykoli; automaticky v rámci týdenní rutiny (neděle večer). Rada zasedá
týdně, zastupitelstvo měsíčně, takže jeden běh za týden odpovídá tempu
zdroje — počítej ale s tím, že od minulého běhu mohlo přibýt víc jednání
najednou, a projdi celé období od data v tabulce „Stav sekcí". Web zápis
obvykle publikuje s odstupem 1–3 dnů po jednání, takže poslední jednání
může být ještě bez zápisu.

#### Postup

##### 1. Zjisti aktuální stav archivu

Přečti `jednani/pecky-jednani.json`, seřaď `meetings` podle `date`
sestupně, podívej se na několik posledních záznamů. Zvlášť si všimni těch,
kde `links.minutes` je `null` (zaznamenané jen z Pozvánky, viz README.md
sekce „Jednání jen s Pozvánkou") — u těch je potřeba web zkontrolovat jako
první. Stejně tak si všimni záznamů s `uuid: null` (zapsané jen z bodu
programu Rady o termínu příštího ZM, ještě před vlastní Pozvánkou —
viz README.md sekce „Jednání jen z bodu programu Rady"): pokud web mezitím
zveřejnil skutečnou Pozvánku/UUID pro totéž `type`+`date`, doplň `uuid`,
`links` a `agenda` do TOHOTO záznamu na místě — nezakládej nový, duplicitní.

##### 2. Otevři výpis na webu (Claude in Chrome)

Naviguj na `https://mesto-pecky.usneseni.cz/verejne/` a přečti `get_page_text`
první stránky (nová jednání přibývají nahoře, stačí první stránka —
stránkování `?page=N` navíc není stabilní adresa, posouvá se s každým
novým jednáním). U každého řádku web ukazuje, co už je k dispozici:
`Pozvánka`, `zápis`, `podepsaný zápis`, `přijatá usnesení`. Jde i filtrovat
podle orgánu (`?type=zastupitelstvo|rada|financni-vybor|kontrolni-vybor`),
ale pro běžnou kontrolu to není potřeba — nefiltrovaný výpis stačí.

Porovnej se stavem z kroku 1:
- **Úplně nové jednání** (číslo/datum, které v archivu vůbec není) →
  přidat nový záznam, minimálně s `agenda` z Pozvánky (pokud je Pozvánka
  dostupná — jinak počkat na příště, web pro starší jednání pozvánky
  negeneruje, viz „Známá omezení zdroje" v README.md).
- **Existující záznam s `links.minutes: null`, ale web teď ukazuje
  `zápis`/`usnesení`** → doplnit plný obsah (hlavní případ, viz níže).
- Nic nového → nahlásit uživateli beze změny, nic nevymýšlet.

##### 2b. Program z Pozvánky (PDF) — doplněno 30. 9. 2026

U jednání, které má zatím jen Pozvánku (typicky nadcházející ZM), je
program jen v PDF. Odkaz `Pozvánka` (`?uuid=<uuid>&do=printPublicInvitation`)
se v Chrome **neotevře jako stránka** — vrátí `application/pdf`, takže
Chrome soubor jen stáhne a karta zůstane beze změny; `get_page_text`
pak selže („chrome:// URL“). `curl` dostane 403 (Cloudflare). Adresa
`/verejne/<uuid>/` bez parametrů vede na přihlášení do app.usneseni.cz
— nepoužívat.

Postup:
1. UUID získej z výpisu: `javascript_tool` →
   `[...document.querySelectorAll('a')].filter(x=>x.textContent.trim()=='Pozvánka')[i].getAttribute('href').match(/[0-9a-f]{8}-[0-9a-f-]{27}/)[0]`
   (vypsat celý `href` nástroj blokuje kvůli query stringu, samotné UUID projde).
2. Naviguj Chrome (`navigate`) na adresu Pozvánky. PDF se uloží do
   `~/Downloads/Pozvanka-na-jednani-anonymizováno-<N>-<RRRR>.pdf`
   (opakované navigace přidávají ` (2)`, ` (3)` …).
3. Přečti lokálně: `pdftotext -layout "<nejnovější soubor>" -`
   (`ls -t ~/Downloads/Pozvanka-na-jednani* | head -1`). Program je
   v sekci „Program jednání“, body číslované `N.`.
4. Do `agenda` zapiš `{"n": N, "t": "<název bodu>"}` (jen tyto dvě
   pole — předkladatel a délka přibudou až ze zápisu).
   Poté spusť `python3 jednani/scripts/oznac-rutinni-body.py` — doplní
   `"routine": true` u procedurálních a rutinních bodů (program, zapisovatelé,
   kontrola usnesení, diskuse…); v programu na webu vypadají stejně jako ostatní,
   příznak slouží k výběru témat z pozvánky.
5. Stažená PDF se v repu nenechávají; soubory v `~/Downloads` jsou
   jen dočasné (smazat na pokyn uživatele).

Záložní cesta, nejde-li stahování: v kartě s usneseni.cz `fetch` adresy
Pozvánky → `arrayBuffer` → `btoa`, pak rozbalit streamy přes
`DecompressionStream('deflate-raw')` (vynechat 2 bajty hlavičky)
a poskládat text z operátorů `Tj` (písmena jsou oddělená mezerami,
háčky v nestandardním kódování: `\r`=č, `Y`=ř, `` ` ``=Š). Je to
pracné — upřednostnit `pdftotext`.

Program z Pozvánky se promítá i do jiných sekcí (krok 9 — Tělocvična:
hledat „Dodatek … k SoD“ apod.).

##### 3. Stáhni zápis a usnesení

Pro každé jednání k doplnění zjisti UUID (z `href` odkazu `zápis` na
výpisu, tvar `/verejne/<uuid>/zapis/`) a naviguj postupně na:
- `https://mesto-pecky.usneseni.cz/verejne/<uuid>/zapis/` — `get_page_text`
- `https://mesto-pecky.usneseni.cz/verejne/<uuid>/usneseni/` — `get_page_text`

Cloudflare tento web chrání, ale běžná navigace v Claude in Chrome
(ne curl/fetch) zatím vždy prošla bez challenge.

##### 4. Vytáhni strukturovaná data ze zápisu

Ze `zápis` textu:
- **Agenda**: pro každý bod nadpis obsahuje `(bod číslo N)` — párovat podle
  tohoto čísla, NE podle pořadí v zápisu (rada/zastupitelstvo body občas
  probírá v jiném pořadí, než jsou v programu; nový bod přidaný až během
  jednání usnesením o schválení programu má číslo za posledním původním
  bodem, viz příklad Rada 30/2026 níže).
  Po zveřejnění zápisu proto `agenda[]` **vždy porovnat se zápisem**:
  program z Pozvánky neobsahuje body doplněné až na jednání. Chybějící
  body doplnit. Každé usnesení Rady a ZM musí mít v `agenda[]` bod se
  stejným (nebo velmi podobným) názvem jako jeho `item`, jinak ho stránka
  vypíše pod programem jako „nešlo jednoznačně přiřadit“. Zkontrolovat
  i v náhledu, že se tahle hláška u jednání nezobrazuje, a že v číslování
  bodů není díra (nadpisy bodů mohou v rozebraném textu zápisu splynout
  s předchozím bodem).
- **Délka bodu** (`duration_seconds`): `Projednávání bodu bylo zahájeno
  v HH:MM:SS` / `...ukončeno v HH:MM:SS`, rozdíl v sekundách. Bod bez
  časové značky (odložen/prázdný text) — bez `duration_seconds`, nic
  nedopočítávat.
- **`predkladatel`**: řádek „Předkladatel: …" u bodu.
- **`vyjadrili`, `predsedajici`, `zapisovatele`, `podepisuji`**: řádek „K tomuto bodu se vyjádřili: …" a blok „Předsedající: / Zapisovatelé: / Zápis podepisující osoba:" (bod 1). Doplní je `python3 jednani/scripts/doplnit-ucast-bodu.py <datum>-<typ>` (např. `2026-11-23-rada`) z `raw_text` v `archive/`; pole, která bod nemá, se vynechají. Spouští se v kroku 5b.4b po doplnění zápisu nového jednání; `--vse` zpracuje všechna jednání.
- **`duvodova_zprava`**: text pod „Důvodová zpráva:" — jen pokud bod nějakou
  má, jinak pole vynechat.
- **Délka celého jednání** (`duration_seconds` na úrovni jednání):
  `Jednání zahájeno DD.MM.RRRR v HH:MM:SS` / `Jednání ukončeno … v HH:MM:SS`.
- **`attendance`**: z „Úvodní prezence" na začátku zápisu.
  `present`/`total` z věty „Přítomno je N (z M) členů"; `present_names` ze
  jmen v „Přítomni"; `absent_names` = „Omluveni" + „Nepřítomni" sloučené,
  každé se `note: "omluven"` / `"nepřítomen"`.
- **`attendance.changes`** (doplněno 9. 9. 2026): příchody, odchody
  a distanční připojení **v průběhu** jednání. Zápis je vede jako věty
  „V 15:45:53 přišel Ing. Petr Dürr, přítomno 7 z 7 radních." následované
  blokem „Aktualizovaný stav prezence". Do dubna 2026 se tyhle věty vědomě
  vynechávaly — ukázalo se ale, že bez nich vypadá pozdní příchod jako
  celodenní absence a statistika docházky je pak u konkrétních lidí skoro
  dvojnásobná (viz `INSTRUKCE-absence.md` §3). **Vytáhnout je vždy.** U každé změny
  uvést i `po_usneseni`: číslo posledního usnesení, které v zápise stojí před větou o změně
  (chybí, když změna předchází prvnímu usnesení). Podle toho Usnesení ukáže účast při
  konkrétním hlasování; skript `scripts/doplnit-prubeznou-prezenci.py` ho doplňuje sám.

  Tvar: pole objektů `{"time": "15:45:53", "event": "přišel",
  "name": "Ing. Petr Dürr", "present_after": 7}`, seřazené podle času.
  `event` nabývá hodnot `"přišel"` (i pro tvar „přišla"), `"odešel"`
  (i „odešla") a `"distančně"` (věta „se zúčastnil/a distančně").
  `present_after` je počet přítomných po té změně. Pole se u jednání bez
  jediné změny **vynechává**, nepíše se prázdné.

  Sběr z textu zápisu obstará regulární výraz
  `V (\d{1,2}:\d{2}:\d{2}) (přišel|přišla|odešel|odešla|se zúčastnil[a]?
  distančně) (.+?), přítomno (\d+)(?: z (\d+))? (zastupitelů|radních)\.` —
  pozor, jméno musí končit až na `, přítomno`, ne na první tečce, jinak se
  utne na titulu („Ing."). Jméno pak projít stejným úklidem jako prezenci
  (nezlomitelné mezery, poznámka za pomlčkou — `INSTRUKCE-absence.md` §5).
  U jednání, která jsou v archivu `archive/`, tohle všechno udělá
  `jednani/scripts/doplnit-prubeznou-prezenci.py`; ručně se doplňují jen
  jednání novější než snímek archivu.
- Po doplnění `links.minutes`/`resolutions`/`agenda`/`duration_seconds`
  smazat pole `time` (scheduled čas z Pozvánky) — ostatní kompletní
  záznamy ho nemají, nahrazuje ho skutečný `duration_seconds`.
- **Zamítnuté návrhy usnesení** (`agenda[].rejected_vote`, doplněno
  25. 9. 2026): u bodu, kde zápis obsahuje hlasování s výsledkem „Návrh
  nebyl přijat" (na rozdíl od bodů bez hlasování vůbec — čistě
  informativní „bere na vědomí"), doplnit `rejected_vote: {"text"
  (navržené znění usnesení verbatim), "pro", "proti", "zdrzel"}`. Takový
  návrh se **nikdy neobjeví** na stránce `usnesení` (žádné číslo, žádná
  URL), takže bez tohodle kroku zůstane neviditelný — vypadal by stejně
  jako bod bez hlasování. Podrobnosti a zdůvodnění:
  [README.md](README.md) → „Zamítnuté návrhy usnesení".

Ze stránky `usnesení`:
- Pro každé usnesení: `n` (číslo, tvar `UR-XXX-N/RR`), `item` (bod
  programu), `text` (plné znění), `date`, `pro`/`proti`/`zdrzel` z
  hlasování.
- **`url` (odkaz na detail usnesení)** — opraveno 19. 10. 2026, dřív to
  bylo chybně popsané jako trvalá mezera. Odkazy na stránce `usnesení` mají
  sice `href="#"`, ale číslo detailu je v atributu `onclick`:
  `window.open('https://mesto-pecky.usneseni.cz/verejne/usneseni/<id>?mod=rada', …)`
  (u ZM `mod=zastupitelstvo`). Vyčti ho v kartě s usneseni.cz, např.
  `fetch('/verejne/<uuid>/usneseni/')` → `DOMParser` → u každého `<a>` s textem
  `UR-…`/`UZ-…` regex `usneseni\/(\d+)\?mod=(\w+)` na `onclick`. Do záznamu
  usnesení zapiš `url` ve tvaru `https://mesto-pecky.usneseni.cz/verejne/usneseni/<id>?mod=<rada|zastupitelstvo>`
  (`mod` podle předpony `UR`/`UZ`). **Dělat při každém doplnění usnesení**
  — frontend podle `url` odkazuje nadpis usnesení v rozbaleném bodu; bez něj
  odkáže jen na seznam usnesení celého jednání.

##### 5. Zapiš do `pecky-jednani.json`

Načíst přes `json.load`, najít záznam podle `uuid`, doplnit pole podle
schématu výše (viz existující kompletní záznam, např. jakékoliv jednání
s `resolutions` neprázdným, jako referenční tvar), zapsat zpět
`json.dumps(data, ensure_ascii=False, indent=2) + "\n"` — stejný formát
jako zbytek souboru, jinak diff zasáhne celý soubor místo jen dotčeného
záznamu.

Ověřit: `python3 -c "import json; json.load(open('jednani/pecky-jednani.json'))"`.

**Nový záznam vždy vlož na správné místo v poli, ne na konec.** `meetings`
je seřazené sestupně podle `date` (nejnovější/nejbližší budoucí první) a
frontend (`content/jednani.html`) tenhle pořádek za běhu nijak
nepřetřiďuje — zobrazuje pole přesně v pořadí, v jakém je v souboru.
Přidání záznamu na konec pole (typicky `meetings.append(...)`) ho tak
zařadí úplně dolů za nejstarší jednání z roku 2021, i když jde o jednání
nejnovější nebo teprve plánované — na webu je pak fakticky neviditelné,
i když v datech je (viz `jednani/README.md` → „Pořadí v poli `meetings`",
najito 28. 9. 2026 u Zastupitelstva 7/2026: rada mu usnesením určila
termín, ale záznam skončil na konci pole místo na začátku).

**Po každé změně počtu záznamů aktualizuj `meta.meetings_count`**
(`data.meta.meetings_count = len(data['meetings'])`) — liší se od skutečné
délky pole, hlásí se to nesprávně v perexu stránky („Archiv obsahuje…").
Totéž platí obdobně pro `meta.resolutions_count`/`agenda_items_count` při
změně počtu usnesení/bodů.

**Permalink vzniká automaticky, nic dalšího tu není potřeba dopisovat.**
Trvalý odkaz tvaru `#rada-YYYY-MM-DD` / `#zastupitelstvo-YYYY-MM-DD` se
u každého jednání v tabulce generuje za běhu z `type` + `date`
(`content/jednani.html`, funkce `jSlugForMeeting()`) — není to pole
uložené v JSON. Jakmile je nový záznam v `pecky-jednani.json` a web se
přegeneruje (`python3 scripts/build.py`), permalink pro něj funguje sám
od sebe.

##### 5b. Archiv `jednani/archive/` — POVINNÉ při každém běhu

Velký archiv (jeden soubor na jednání, viz README.md → „Struktura archivu“) se **nesmí zastavit
u jednání z původního exportu (4. 8. 2026)**. Každé jednání Rady a Zastupitelstva, které se v tomto běhu
přidalo do `pecky-jednani.json` nebo u něj přibyl zápis a usnesení, se uloží i do archivu — úplný zápis,
usnesení s detaily, hlasování po jménech u ZM a text Pozvánky. `pecky-jednani.json` je jen lehký výřez;
zdroj pro zpětné doplnění (např. jména hlasování, krok 8g) je vždy archiv.

Postup (Claude in Chrome, jedna karta na `https://mesto-pecky.usneseni.cz/verejne/`):

1. Zjisti, která jednání v archivu chybí nebo jsou neúplná: porovnej UUID v `pecky-jednani.json`
   s `jednani/archive/index.json`. **Neúplné** je i jednání uložené jen s Pozvánkou (např. ZM, které ještě
   nemá zápis): jeho soubor se po zveřejnění zápisu přepíše (`--force`), nezakládá se druhý.
2. Do `javascript_tool` vlož celý obsah `jednani/scripts/archive-capture.js` (definuje `archListing()`
   a `archCapture(uuid)`). Pak jednou `await archListing()` (výpis s odkazy a typem jednání) a pro každé
   jednání `await archCapture('<uuid>')` — **nejvýš dvě jednání v jednom volání a mezi nimi pauza**
   (skript ji obsahuje; bez ní server po několika rychlých požadavcích vrací prázdné stránky a soubor
   vznikne bez zápisu — takový soubor smazat a jednání stáhnout znovu).
   Výstup nástroje je zkrácený na ~1 kB, proto skript ukládá výsledek jako soubory
   `~/Downloads/archive-capture-<uuid8>.json` a `archive-capture-listing.json` (Chrome je stáhne sám,
   žádné klikání). **Stahování z usneseni.cz do ~/Downloads schválil uživatel (4. 11. 2026) — v běžném
   běhu se na něj už neptat; uložené soubory po importu smazat.**
3. `python3 jednani/scripts/archive_capture_import.py` — z dávky sestaví
   `archive/<datum>-<rada|zastupitelstvo>-<uuid8>.json`, doplní `archive/index.json` (a `supplements`).
   Už existující soubor přeskočí, přepsat jde jen s `--force`.
4. Kontrola: počet usnesení a jejich čísla/hlasy v archivu sedí s `resolutions[]` v `pecky-jednani.json`,
   počet bodů programu a přítomných také. Rozdíl nejdřív vysvětli (nová data na webu?), nepřepisuj naslepo.
   Parser zápisu hlídá `python3 jednani/scripts/archive_parse.py --test` — po úpravě parseru spustit.
4b. **Údaje ze zápisu k bodům** (`vyjadrili`, `predsedajici`, `zapisovatele`, `podepisuji`; vyžaduje hotový archiv z kroků 3–4):
   `python3 jednani/scripts/doplnit-ucast-bodu.py <datum>-<typ>` (např. `2026-12-07-rada`) a pak `python3 scripts/build.py`.
   Dělá se hned při zakládání dat jednání, ne dodatečně: `scripts/build.py` jinak selže (kontrola `check_ucast_bodu()`:
   rada/zastupitelstvo se zápisem, u jehož bodů není žádné `vyjadrili` ani `predsedajici`).
5. Pozvánka se čte z PDF přes pdf.js (kvůli Cloudflare), proto je text v archivu jen přibližný
   (pořadí řádků může být jiné než v pdftotext). U starších jednání web pozvánku nevydává
   (`invitation.status: site_error`) — to je v pořádku.
6. Do výpisu běhu řádek „Jednání — archiv“: která jednání přibyla (nebo „beze změny“).

##### 5c. Termíny a ukončení usnesení — POVINNÉ při každém běhu

Na usneseni.cz přibývá u usnesení údaj „Ukončeno“ (a mění se termín či odpovědná osoba) i zpětně, proto se
**otevřená usnesení** (termín jiný než „IHNED“ a zatím bez data ukončení) stahují při každém běhu znovu.
Ukončená se znovu nestahují. Data: `usneseni/terminy.json` (generuje `update-hlasovani.py`), stažené údaje
`usneseni/terminy-stazene.json` mají přednost před archivem. Dělat **po kroku 5b** (nová jednání se tím také doplní).

1. `python3 usneseni/obnovit-terminy.py seznam` — vypíše otevřená usnesení jako JSON pole „číslo:id:mod“.
2. Karta na `https://mesto-pecky.usneseni.cz/verejne/`; do `javascript_tool` vlož `usneseni/terminy-capture.js`
   a spusť **bez `await`** (volání nástroje vyprší po 45 s): `window.__tc = terminyCapture([…seznam…]); 'spuštěno'`
   (nejlépe po dávkách do ~40 usnesení; pauza 3 s mezi stránkami je ve skriptu). Chrome uloží
   `~/Downloads/terminy-capture-<čas>.json` (stahování z usneseni.cz do `~/Downloads` je schválené jako v 5b);
   počkej na soubor, např. `until ls ~/Downloads | grep -q terminy-capture; do sleep 2; done`.
   Při ověření (Cloudflare) skript sám skončí, uloží stažené a v souboru je `stopped` — ověření neobcházet,
   zbytek se stáhne při dalším běhu.
3. `python3 usneseni/obnovit-terminy.py import` — zapíše do `terminy-stazene.json`, přegeneruje `terminy.json`,
   smaže zpracované soubory a vypíše změny („UZ-45-6/26: termín 2026-10-31 → 2026-12-31“, „ukončeno – → …“).
   Výpis změn patří do výpisu běhu a do zprávy commitu (jen počet a pozoruhodné změny, ne celý seznam).
4. `python3 scripts/build.py`. Nová usnesení z nově přidaného jednání (krok 5b) po tomto kroku už termíny mají;
   pokud je `seznam` vypíše bez záznamu, stáhnou se stejně.

##### 6. Kontrola YouTube u zastupitelstva (dělat při KAŽDÉM běhu)

Rada nikdy nemá záznam na YouTube (ověřeno 27. 8. 2026: 0/246 jednání
rady má `links.youtube`) — tenhle krok se týká jen Zastupitelstva.
Provádět při každém běhu kontroly, ne jen když přibylo nové jednání —
video se objevuje na kanálu s odstupem (u jednání 26. 8. 2026 vyšlo
cca 22 hodin po jednání), takže jednání kontrolované „bez videa" dnes
může mít video zítra.

1. Najdi v archivu všechna jednání `type: "Zastupitelstvo"` s `date`
   v minulosti a chybějícím/`null` `links.youtube`.
2. Pro každé otevři playlist „Zasedání ZM" na kanálu Město Pečky
   (`https://www.youtube.com/playlist?list=PL1KVT2dbyIKSTFRv7tfDqrfk5gkTSnoyu`)
   — přes Claude in Chrome (`navigate` + `find`/`get_page_text`).
   **WebFetch na YouTube nefunguje** — narazí na cookie-consent redirect
   (`consent.youtube.com`), vrátí prázdno.
3. Najdi video, jehož **datum** v titulku (`ZM Pečky č. N/RRRR, D. M.
   RRRR, HH:MM`) sedí s `date` jednání. **Nespoléhat na číslo N v
   titulku** — město ho čísluje nezávisle na usneseni.cz a historicky
   se rozešlo (viz `video_note` u jednání 4/2026: video označené
   „č. 3/2026" patří ve skutečnosti jednání 4/2026 z 24. 6. 2026).
   Datum je jediný spolehlivý klíč pro spárování.
4. Otevři nalezené video a ověř v popisku (obvykle „Záznam zasedání
   zastupitelstva města Pečky č. N/RRRR, …") i v prvním kapitolovém
   bodu, že souhlasí datum, číslo a případně první bod `agenda[0].t`.
5. Doplň `links.youtube` (poslední klíč v objektu `links`), formát
   `https://www.youtube.com/watch?v=<ID>&list=PL1KVT2dbyIKSTFRv7tfDqrfk5gkTSnoyu`
   (bez dalších trackovacích parametrů z URL, jen `list`). Pokud číslo
   v titulku videa nesedí s číslem jednání, doplň i `video_note`
   vysvětlující nesoulad (vzor viz jednání 4/2026 výše v tomto
   dokumentu).
6. Jednání, ke kterým video na kanálu vůbec není (mezera v playlistu —
   potvrzený případ jednání 3/2026, video k němu chybí úplně), nechat
   bez `links.youtube` a nevymýšlet. Může se objevit až při některém
   příštím běhu, nebo nikdy — v obou případech nic nepředstírat.

**Vložení videa na web se od 2. 12. 2026 nedělá:** stránka Jednání video nepřehrává, tlačítka vedou rovnou
na YouTube, takže `jednani/scripts/video-vlozeni.py` se v běhu nespouští.

##### Křížová kontrola s úřední deskou (dělat při KAŽDÉM běhu, doplněno 28. 10. 2026)

Informace z usneseni.cz (nové/změněné jednání, datum, čas, místo, program,
odkaz na živý přenos) vždy křížově ověř na úřední desce města
(`https://pecky.cz/office/board`, případně `o-webu/uredni-deska-monitoring/2026.txt`):
pozvánka na zasedání ZM / jednání rady (příloha s programem, u ZM příloha
„odkaz na YouTube“), zápis ze zasedání. Při rozporu (jiné datum, čas, místo,
chybějící jednání na jedné ze stran) výslovně uveď v hlášení běhu a nepřepisuj
data naslepo. Přílohy jsou PDF/DOCX; odkaz v PDF přečíst ze screenshotu
i z textu a ověřit otevřením.

##### 6b. Živý přenos u naplánovaného zastupitelstva (dělat při KAŽDÉM běhu, doplněno 18. 9. 2026)

Najdeš-li v archivu jednání `type: "Zastupitelstvo"` s `date` **v
budoucnosti** (naplánované, ještě neproběhlo), **odkaz na živý přenos na
YouTube je vždy k dispozici** — město ho vyvěšuje s pozvánkou (od 27. 10.
2026 jako příloha „odkaz na YouTube“ u pozvánky na úřední desce
pecky.cz/office/board, `youtube.com/live/<ID>`). Chybějící `links.livestream`
u budoucího zastupitelstva proto bereš jako nedodělek, ne jako „zatím
neexistuje“: najdi ho na úřední desce (viz „Křížová kontrola“ níže), případně
na playlistu „Zasedání ZM" z kroku 6, a ověř na YouTube, že video existuje
a název odpovídá jednání (např. „ZM Pečky č. 8/2026, 4. 11. 2026, 16:30").

- Pokud odkaz existuje, doplň ho jako `links.livestream` (stejný tvar
  URL jako `links.youtube`). Web pak sám zobrazí na sbaleném řádku „📺
  Živé vysílání od HH:MM" (čas bere z pole `time`, doplněného z Pozvánky)
  a v rozbaleném řádku tlačítko „Video ↗" — viz
  [README.md](README.md) → „Živé vysílání budoucího jednání
  zastupitelstva".
- Pokud se odkaz přesto nepodaří najít (pozvánka na úřední desce ještě není
  vyvěšená), nic nezobrazovat ani nevymýšlet (žádný generický text bez
  ověření) — zkusit znovu při příštím běhu.
- Odkaz z pozvánky se doplňuje a ponechává i tehdy, když YouTube hlásí „Toto
  video je soukromé“. Kvůli tomu ho nemazat; stav jen uvést v hlášení běhu.
- Po jednání nahradí `links.youtube` z běžného kroku 6 tuhle dočasnou
  hodnotu; mazat `links.livestream` ručně není nutné.

Frontend (`content/jednani.html`, `jRenderMeetingList`)
je na `links.youtube` datově řízený — žádná úprava kódu není potřeba,
nový odkaz se automaticky promítne i do textů „K dispozici je video" (u
proběhlého jednání bez zápisu) a tlačítka Video v rozbaleném řádku.

##### 7. Časové značky videa u zastupitelstva (dělat při KAŽDÉM běhu)

**Pravidlo:** má-li jednání zastupitelstva zároveň zápis (`links.minutes`)
i video (`links.youtube`), musí mít i `video_ts`/`video_url` u
jednotlivých bodů agendy — jinak zůstane nedotažené napůl (video
existuje, ale bez přímého odkazu na konkrétní bod). Kontrolovat při
každém běhu, ne jen u nově doplněných jednání — obě podmínky se typicky
splní v různých bězích (zápis se doplní tento týden, video až příští),
takže mezera vzniká i u starších záznamů.

1. Najdi v archivu jednání `type: "Zastupitelstvo"` s vyplněným
   `links.minutes` i `links.youtube`, kde aspoň jeden bod `agenda[]`
   nemá `video_ts`.
2. Pro každé otevři video (`links.youtube`) přes Claude in Chrome a v
   konzoli přečti `window.ytInitialPlayerResponse.videoDetails.shortDescription`
   — od jednání ZM 2/2025 (2. 4. 2025) obsahuje kapitoly ve tvaru
   `H:MM:SS Text bodu`. Starší jednání (2022–2024, ZM 1/2025) kapitoly
   nemají vůbec — nechat bez `video_ts`, nevymýšlet.
3. Spáruj kapitoly s `agenda[].n` podle **čísla bodu v textu kapitoly**
   (obvykle na začátku, `N. Text`), ne podle pořadí řádků — číslování
   v popisku se nemusí krýt s pořadím v zápisu. Plný popis rizik a edge
   cases (dvě čísla v jedné kapitole, prefix „Úvod, N. …") je v
   [README.md](README.md) → „Časové značky videa".
4. Doplň `agenda[].video_ts` (sekundy od začátku) a `agenda[].video_url`
   (`https://youtu.be/<ID>?t=<sekundy>`). Bod bez vlastní kapitoly
   nechat bez těchto polí.

Stejně jako krok 6 je i tohle datově řízené — žádná úprava kódu, nové
`video_ts` se promítnou do tlačítka „▶ video ↗" u bodu agendy
automaticky.

##### 7b. Přepis záznamu zastupitelstva a jeho opravy (dělat při KAŽDÉM běhu)

Po krocích 6 a 7 (nový odkaz na video už je v `pecky-jednani.json`) spustit:

```bash
python3 jednani/scripts/youtube-prepisy.py
```

Skript stáhne přepisy, které v `jednani/prepisy/` chybí, tedy i dřív
nedostupné u novějších záznamů. Pak sám spustí `opravit-prepisy.py` na
přepisy bez opravené verze (`prepisy/opravene/`). Prohlížeč nepotřebuje.
Popis souborů je v `jednani/README.md` → „Přepisy záznamů zastupitelstva“.

- **Po opravách** u nového přepisu projít v `….zmeny.md` opravy jmen
  (rod, pád, správná osoba). Chybnou opravu neupravovat ručně v textu:
  uvést ji ve výpisu; slovo, které se nemá měnit, patří do
  `prepisy-opravy.json` → `neopravovat`. Pak smazat opravenou verzi
  daného data a spustit `opravit-prepisy.py <datum>` znovu.
- Do slovníku doplňovat jen jisté opravy (opakované do `vsude`, jednorázové
  do `jednani` s časem odstavce). Nejisté nechat v „K ověření“; kontrola
  kvůli nim video neprochází. Staré přepisy se po změně slovníku samy
  nepřegenerují (`opravit-prepisy.py --vse`).
- **Opravy selžou:** surový přepis zůstane uložený; uvést ve výpisu,
  příští běh opravy zkusí znovu.

- **Chybí `yt-dlp`** (skript skončí hláškou „yt-dlp nenalezen“): v kontrole
  nic neinstalovat. Do výpisu uvést, že přepis nebyl stažen a proč; ostatní
  kroky pokračují.
- **„bez titulků“** u nového záznamu: YouTube je zatím nemusí mít hotové.
  Nic nedoplňovat, příští běh to zkusí znovu; uvést ve výpisu.
- **Chyba nebo omezení počtu požadavků (429):** neopakovat, uvést ve výpisu.
- Do výpisu běhu vždy napsat, které přepisy přibyly, kolik mají změn
  a míst k ověření, nebo „přepisy: zkontrolováno, beze změny“.
- Samotné stažení přepisu není změna obsahu webu (do „Stav sekcí“ se jako
  změna nezapisuje). Text z přepisu nepřebírat na web bez ověření ve videu.

##### 7c. Textový přepis po bodech (dělat u každého nového zastupitelstva s přepisem)

Přepis z kroku 7b se po stažení ukáže na webu až po rozdělení na body.
Pro každé zastupitelstvo, které má opravený přepis (`prepisy/opravene/`),
a ještě nemá klíč v `jednani/prepisy-body.json`:

```bash
python3 jednani/scripts/prepisy-zacatky-bodu.py --nahled <datum>   # jen výpis
python3 jednani/scripts/prepisy-zacatky-bodu.py <datum>            # zapíše do prepisy-body.json
python3 jednani/scripts/prepisy-po-bodech.py                       # prepisy/body/<id>.json + zacatky.json
```

- Skript hledá ohlášení „bod číslo N“ podle pořadí programu (`agenda[]`)
  a očekávané polohy. Bod bez ohlášení dostane příznak „odhad“ (nejbližší
  začátek odstavce, hranice může být o desítky sekund vedle). Existující
  záznamy v `prepisy-body.json` nepřepisuje.
- Ve výpisu zkontrolovat, že pořadí začátků odpovídá pořadí programu a že
  nějaký bod nezačíná na samém konci záznamu (věta „děkuji, hezký večer“
  není začátek bodu). Takový bod opravit ručně v `prepisy-body.json`.
- **Po každé změně opraveného přepisu** (nový slovník, `opravit-prepisy.py
  --vse`) se věty v `prepisy-body.json` už nemusí shodovat s textem;
  `prepisy-po-bodech.py` pak skončí hláškou „v odstavci … není …“.
  Záznamy dotčených jednání smazat a vytvořit znovu (první příkaz výše).
- Do výpisu běhu uvést počet bodů, počet „odhadů“ a vynechané body.
- **Vynechané body** (skript je vynechá a nemají textový přepis):
  - ZM 22. 4. 2026, body 8 a 9: stažené z programu na začátku jednání (0:18:19,
    „stahuje se bod číslo šest … a bod číslo devět“), přepis k nim neexistuje.
  - ZM 20. 9. 2023, body 13, 17 a 18 (DPP k sídlišti, park pod vodojemem,
    dětské hřiště ve Velkých Chvalovicích): zastupitelé při schvalování
    programu (0:19:14, 14 pro, 0 proti) body 17 a 18 vyřadili a bod 13 stáhli.
    Nebyly projednány, proto nemají textový přepis (v programu na webu je
    bez délky). Skript bod 18 správně vynechal; příznaky „odhad“ u bodů 13 a
    17 (konec záznamu) byly chybné a 2. 12. 2026 se z `prepisy-body.json`
    odstranily. Obecně: bod, který se stahuje nebo vyřazuje z programu,
    do `prepisy-body.json` nepatří, i když mu skript navrhne „odhad“.
- **Bez titulků:** jednání bez titulků na YouTube (10 z let 2022 a 2023) a bez videa (7 z let 2021 a 2022)
  jsou přepsaná ze zvuku modelem Whisper. Bez přepisu je jen ZM 25. 5. 2026, které nemá záznam.
- **K ověření v přepisech** (např. „212 2024“ v ZM 2. 4. 2025, 2:40:27 –
  datum, které může být 2. 12. nebo 21. 2.): neřešit průběžně. Projít
  najednou, až bude přepisů alespoň 20 s nevyřešeným „K ověření“ v `.zmeny.md`
  (hlášku „K ověření“ u jednotlivých přepisů do té doby jen uvádět ve výpisu).

##### 7d. Audio (MP3) a synchronizace se záznamem

Odkaz „Audio (mp3)“ je v `links.audio`. Odkazy do zvuku u bodů a v textovém
přepisu se zapnou až s `audio_offset` u jednání (MP3 čas = čas videa +
`audio_offset`, v sekundách). Bez něj se u bodů ukáže jen odkaz na video.

U nového zastupitelstva s videem a MP3:
1. Stáhnout MP3 z usneseni.cz (Cloudflare, jde jen přes `claude-in-chrome`:
   `fetch` na mp3 → blob → `a[download]` do `~/Downloads`) a přesunout do
   `jednani/Data/audio-sync/<datum>-mp3.mp3`; zvuk z YouTube:
   `yt-dlp -f 140 -o jednani/Data/audio-sync/<datum>-yt.m4a <url videa>`.
   Složka je v `.gitignore`, MP3 se do repa nedávají (41 MP3 = 2,65 GB).
2. `python3 jednani/scripts/synchronizuj-audio.py <datum>` (několik minut,
   zvuk se převádí přes `afconvert` nebo `ffmpeg`). Výstup `<datum>-sync.json`:
   posun je konstantní, `useky` má mít jediný úsek. Kotvy s jistotou pod 8 se
   zahazují.
3. Posun (druhé číslo v `useky`) zapsat jako `audio_offset` do
   `pecky-jednani.json`. Jiný počet úseků než jeden nebo posun mimo rozsah
   ±900 s neprojde bez kontroly: uvést ve výpisu a `audio_offset` nezapisovat.
4. Jednání bez videa (nejstarších 7, 2021 až 3/2022) `audio_offset` mít
   nemůže; odkaz na MP3 zůstává bez časových značek.

- **Známý problém: VBR MP3.** Většina MP3 má proměnnou bitrate a Chrome v nich
  při přeskoku na čas (`#t=`, `currentTime`) chybuje (naměřeno +17,7 s na 2902 s,
  −24,4 s na 8813 s). Synchronizace samotná je správně, přesné jsou jen čtyři
  záznamy s konstantní bitratou (18. 12. 2024, 2. 4. 2025, 17. 12. 2025,
  4. 3. 2026). Zatím se **neřeší**; vrátit se k tomu, až se budou hledat
  problémy se synchronizací zvuku. Možná řešení: upozornění u VBR záznamů,
  tabulka oprav jen pro Chrome, nebo překódování na CBR (asi 2,7 GB).
- **Nepovedlo se stáhnout MP3 / Chrome není připojené:** krok neopakovat,
  uvést ve výpisu, že audio nebylo napárováno (příští běh to zkusí znovu).
- Do výpisu uvést, u kterých jednání přibyl `audio_offset` a s jakou hodnotou.

##### 8. Pozemky a odkazy na parcely — POVINNÉ při každém novém jednání

Po každém novém nebo doplněném jednání (i když nic nepojednává o prodeji
či nákupu — parcela se objevuje i v názvech bodů o stavbách, prostorech
apod.) spustit:

```
python3 jednani/scripts/update-pozemky.py
python3 scripts/build.py
```

Skript přegeneruje tabulky Pozemky i `parcely-odkazy.json`, ze kterého
se prolinkují čísla parcel v názvech bodů a usneseních (viz
sekce „Detailní postup: katastr a parcely“ níže v tomto README).
**Pozor: skript nemá `--help`, každé spuštění provede celý běh.**

Ověření (do výpisu běhu): projít `agenda[].t` a `resolutions[]` nových
jednání, najít zmínky „parc. N“ a u každé zkontrolovat, že číslo je v
`jednani/parcely-odkazy.json`. Parcely, které v mapě chybí (kolize mezi
katastry, neurčený katastr, nenalezeno v RUIAN — skript je vypíše na
stderr), uvést ve výpisu jako „bez odkazu“ s důvodem; případně doplnit
`MANUAL_OVERRIDES`.

##### 8b. Kalendář — POVINNÉ při každém běhu

Sekce [/kalendar/](../kalendar/README.md) čerpá přímo z
`pecky-jednani.json` (termíny jednání rady a zastupitelstva v měsíční
mřížce + `.ics` ke stažení). Po jakékoli úpravě souboru v kroku 5 —
nové jednání, doplněný zápis, zmizelé/objevené pole `time` — spustit:

```
python3 kalendar/scripts/update-kalendar.py
```

Přegeneruje `kalendar/udalosti.json` a `kalendar/kalendar.ics` a sám
je hned promítne do veřejného Google kalendáře „Co se děje v Pečkách"
(od 29. 9. 2026 automaticky, samostatný `sync-google.py` už nespouštět)
(viz [kalendar/README.md](../kalendar/README.md) → „Odebírání
kalendáře").

**Chybí-li klíč, generátor synchronizaci sám vynechá (hláška „SYNCHRONIZACE PŘESKOČENA“) — nahlas to ve shrnutí.** `sync-google.py` čte
`.google-calendar-api-key.json` v kořeni repa; ten soubor je
v `.gitignore`, takže cloudový checkout ho nemá a skript by na něm spadl.
Neexistuje-li, do shrnutí běhu přidej řádek
„Google kalendář čeká na synchronizaci — spustit
`python3 kalendar/scripts/sync-google.py` lokálně". Celý běh kvůli tomu
neukončuj — mřížka na webu i `.ics` jsou v pořádku, pozadu je jen Google.

Na rozdíl od kroku 8 (Pozemky) se spouští vždy, ne jen když se týká
konkrétního usnesení — kalendář zobrazuje všechna jednání, ne jen ta
o pozemcích. Viz [kalendar/README.md](../kalendar/README.md) pro popis
skriptu a schéma dat. `content/kalendar.html` samotný upravovat není
potřeba — stránka si data natahuje přes `fetch()` za běhu v prohlížeči,
staví se (spolu se zbytkem webu) až krokem 10.

##### 8c. Absence — POVINNÉ při každém běhu

Sekce [/jednani/absence.html](absence.html) („Jak vás zastupitelé
zastupují" — docházka) čerpá z `jednani/absence.json`, které se **samo
nepřepočítává** — je to statický soubor, ne živý dotaz nad
`pecky-jednani.json`. Po jakékoli úpravě prezence v kroku 5 (nové
jednání, doplněná úvodní prezence, doplněné `attendance.changes`)
spustit:

```
python3 jednani/scripts/absence.py
```

Přepíše `jednani/absence.json`. Skript sám vypíše kontrolní součet za
každý blok (Rada/Zastupitelstvo × volební období) — rozdíl smí být
nenulový jen tam, kde ho vysvětluje známý vadný záznam zdroje (viz
`INSTRUKCE-absence.md` §1 a §7); jakýkoli jiný nenulový rozdíl znamená
zkontrolovat nově zapsaná data z kroku 5. Stejně jako u kroku 8b
(Kalendář) se spouští vždy, ne jen když se týká konkrétního jednání —
`absence.json` je souhrn přes celé volební období, takže ho rozhodí
i jediné nově doplněné jednání. `content/absence.html` samotný upravovat
není potřeba — stránka si `absence.json` (i `lide/people.json` kvůli
avatarům a vizitkám) natahuje přes `fetch()` za běhu v prohlížeči, staví
se (spolu se zbytkem webu) až krokem 10.

##### 8e. Prostory — POVINNÉ při každém běhu

Sekce [/prostory/](../prostory/README.md) eviduje pronájmy a výpůjčky
nebytových prostor a každá její událost odkazuje na usnesení rady v
Jednání. Po doplnění usnesení v kroku 5 proto **projdi nová usnesení
rady** (hledané výrazy: „prostor sloužící podnikání“, „prostoru sloužícího“,
„nájmu prostoru“, „nebytov“, „výpůjčk“, „ochoz vodárenské věže“, „záměr
na pronájem“, „Dům služeb“, „zdravotní středisko“; názvy bodů se skloňují,
hledat kmen; ne pozemky ani byty) a postupuj podle `prostory/README.md` → „Postup při nové kontrole“
(skill `DoPecek-prostory-check`):

0. **Program nadcházejících jednání:** projdi názvy bodů i jednání, která
   mají zatím jen Pozvánku, stejnými výrazy. Najdeš-li bod k prostoru, zapiš
   ho do `na_programu` daného prostoru (nebo založ prostor s `events: []`) —
   generátor z toho vykreslí banner „Na programu …“, štítek v tabulce a řádek
   v historii. Bod z jednání, které už má zápis, přepiš na událost v `events`
   a `na_programu` smaž (viz `prostory/README.md` → „Datový tok“).
1. Úprava `prostory/prostory.json` — nová událost do `events`
   stávajícího prostoru, nebo nový prostor; přepsat `stav` / `stav_text`
   / `podminky`. Bez jmen fyzických osob.
2. Spustit `python3 prostory/update-prostory.py` (selže, pokud usnesení
   `n` v datech jednání neexistuje — to je záměrná kontrola odkazů).
   Spouští se **vždy**, i bez nového usnesení: banner s uzávěrkou záměru
   se vykresluje jen při běhu generátoru.
3. Záměry z úřední desky se hledají podle sekce „Úřední deska“ v
   `prostory/README.md`.
4. Přepsat řádek Prostory v tabulce `README.md` → „Stav sekcí“.

Netýká-li se žádné nové usnesení prostor, do shrnutí (krok 11) napiš
„Prostory: zkontrolováno, beze změny“. Mlčení není totéž co „nic tam
nebylo“.

##### 8f. Shrnutí jednání — POVINNÉ pro každé nově přidané jednání

Pro každé jednání, které tento běh nově přidal do `pecky-jednani.json`
(nebo u kterého doplnil zápis/usnesení), vypracuj shrnutí podle
[`INSTRUKCE-shrnuti-schuzky.md`](INSTRUKCE-shrnuti-schuzky.md): bloky
**Nejdůležitější témata** a **Shrnutí**. Vstupem je odkaz na to jednání
(`/jednani/RRRR-MM-DD-rada/`, resp. `…-zastupitelstvo/`). Dělej to až
po krocích 4–8e, kdy jsou data kompletní. Jednání jen s Pozvánkou (bez
zápisu) se shrnuje jen podle programu a výslovně se uvede, že zápis
chybí. Výstup ulož **do nového souboru** `jednani/shrnuti/{datum}-{typ}.md`
(např. `2026-10-12-rada.md`; pravidla názvu a formát v §1b instrukce).
U **Rady města** tím vznikne banner „Z poslední Rady města“ na Domů
(nejdůležitější témata + tlačítko na detail jednání) — spusť
`python3 scripts/build.py` a zkontroluj Domů screenshotem. V sekci Jednání
se shrnutí nezobrazuje. Build ho zároveň předá PečkyBotovi (fulltext + `cti_dokument`),
nic dalšího se nedělá. Shrnutí jde i do výpisu v kroku 11.

##### 8g. Jmenovité hlasování zastupitelstva — POVINNÉ pro každé nové ZM s usneseními

U každého usnesení Zastupitelstva (`resolutions[]` v `pecky-jednani.json`) musí být pole
`vote_names` (`{"pro": [], "proti": [], "zdrzel": [], "nehlasoval": []}`), které web zobrazí jako
„Jak hlasovali“ v rozbaleném bodu. Rada jména nemá (zdroj uvádí jen počty) — netýká se jí.

- **ZM je v archivu `jednani/archive/`:** `python3 jednani/scripts/doplnit-jmenovite-hlasovani.py`
  (idempotentní; doplní všechna usnesení ZM a vypíše, kde chybí zdroj nebo nesedí počty).
- **ZM, které ještě není v archivu:** nejdřív ho uložit podle kroku 5b (pak stačí skript výše). Ručně
  jen v nouzi — stránka zápisu
  `https://mesto-pecky.usneseni.cz/verejne/<uuid>/zapis/` v Chrome. Hlasování jsou v textu jako
  `pro: (N) jména … proti: (N) … zdržel se: (N) … nehlasoval: (N) …` a hned za nimi řádek
  „Návrh A. byl přijat jako usnesení číslo: UZ-…“ — podle toho se hlasování páruje
  s usnesením (hlasování bez čísla usnesení je procedurální nebo zamítnutý návrh, nezapisuje se).
  Jména opsat doslova, počty jmen musí sedět s `pro`/`proti`/`zdrzel` u usnesení.
- Kontrola: žádné usnesení ZM bez `vote_names` (skript vypíše „bez jmen zbývá“).

##### 9. Tělocvična (pokud relevantní) — POVINNÉ při každém běhu

Stavbu „Dostavba učeben a tělocvičny v ZŠ Pečky“ sleduje vlastní sekce
[/telocvicna/](../telocvicna/README.md) a její hlavní zdroj jsou právě
zápisy Rady a Zastupitelstva. **Projdi proto při každém běhu program
i usnesení všech nově doplněných jednání a hledej body, které se
tělocvičny týkají** — nejen podle slova „tělocvična“, ale i podle
souvisejících formulací: „Dostavba učeben“, „ZŠ Pečky“, „piloty“,
„založení“, „statické zajištění“, „Dodatek č. … k SoD“, „změnový list“,
„zhotovitel“, „TDI“, „pozastavení stavby“. Hledej i v jednáních, která
mají zatím jen Pozvánku — program bodů je sám o sobě informace (viz
RM 31/2026, kde byl bod „Dodatek č. 1 k SoD“ znám z pozvánky týden
před zveřejněním zápisu).

Najdeš-li takový bod:

1. Otevři [`telocvicna/README.md`](../telocvicna/README.md) a řiď se
   sekcí „Pracovní postup: týdenní kontrola“ — je tam popsané, kam
   který typ zjištění na stránce patří (časová osa, stat-grid, callouty
   „Otevřené otázky“, „Co přesně říká radnice“).
2. Obsah zapisuj do `content/telocvicna.html`, **ne** do vygenerovaného
   `telocvicna/index.html` (ten přepíše příští build), a pak spusť
   `python3 scripts/build.py`.
3. Drž konvenci sekce: co je doložené zápisem, označ jako ověřené
   (`.stamp`); co zápis neříká (dopad na termín, cenu, odpovědnost),
   přiznej jako mezeru — nedopočítávat a nedomýšlet.
4. Zapiš změnu do `telocvicna/HISTORIE.md` (nový blok „## Doplněno <datum>“ na konec),
   a přepiš řádek Tělocvična
   v tabulce „Stav sekcí“.
5. **Nahlaš to ve shrnutí běhu** — viz krok 11.

Netýká-li se tělocvičny žádný nový bod, do shrnutí napiš, že sekce byla
zkontrolována a je beze změny. Mlčení není totéž co „nic tam nebylo“.

##### 10. Ověř na webu

Nejdřív spustit `python3 scripts/build.py` (promítne `content/jednani.html`
do `jednani/index.html`), pak spustit lokální server (`.claude/launch.json`,
config `DoPecek-main` — port se přiděluje automaticky, `autoPort: true`),
otevřít `/jednani/`, rozkliknout dotčené
jednání, zkontrolovat: počet usnesení v perexu nahoře odpovídá (`Archiv
obsahuje … usnesení` — počítá se dynamicky, žádné jinde neupravovat),
agenda seřazená 1..N, časy bodů dávají smysl, badge SCHVÁLENO/DOPORUČENO/
NEDOPORUČENO u usnesení.

Tahle vizuální kontrola není formalita — extrakce v kroku 4 je založená na
konkrétních textových vzorech (`bod číslo N`, „Jednání zahájeno…",
„Přítomno je…"). Bez automatizovaných testů/fixtures se změna šablony webu
pozná jen tak, že očekávaný text v `get_page_text` chybí nebo nedává
smysl — proto se výsledek nesmí slepě důvěřovat, vždy zkontrolovat.

##### 11. Nahlaš uživateli

Stručně: co bylo nové/doplněné, co zůstává čekat na publikaci webem. Nic
nevymýšlet — pokud web nic nového neukazuje, říct to přímo.

**U každého nového jednání připoj shrnutí z kroku 8f** (Nejdůležitější
témata + Shrnutí).

**Vždy jmenovitě vypiš, co jsi změnil** — u každého dotčeného souboru
(`jednani/pecky-jednani.json`, `kalendar/udalosti.json`,
`kalendar/kalendar.ics`, `prostory/prostory.json`, `content/telocvicna.html`, `README.md`,
`sources.json` …) jednou větou, co se v něm změnilo a proč. Sekce
Prostory (krok 8e) a Tělocvična (krok 9) mají v tomto výpisu vlastní řádek vždy, i když se
nezměnila — pak s poznámkou „zkontrolováno, beze změny“.

#### Příklad (Rada 30/2026, 24. 8. 2026 → doplněno 27. 8. 2026)

Bod 11 „Pečky – oprava místní komunikace…" byl přidán až usnesením
o schválení programu (UR-270), takže se v zápisu objevuje mimo pořadí
(hned po bodu 7), ale patří na konec agendy podle `(bod číslo 11)`
v nadpisu. Přítomnost na začátku 5/7 (Ing. Petr Dürr dorazil až v půlce
jednání) — do `attendance` šel počáteční stav 5/7, ne pozdější 6/7.

#### Další rizika

- **Cloudflare** — web je za bot-ochranou, curl/přímý HTTP dostává 403.
  Funguje jen skutečná navigace v prohlížeči — Claude in Chrome zatím
  vždy prošlo bez challenge (krok 3).
- **Zpětné úpravy dokumentů** — zápisy lze teoreticky opravit i po
  zveřejnění. Starý plný scraper držel časově razítkované snímky
  (`archive-YYYY-MM-DD.json`), takže by taková zpětná změna šla dohledat
  diffem. Tenhle lehký postup přepisuje `pecky-jednani.json` na místě,
  bez historie verzí mimo git — zpětnou opravu zápisu odhalí jen git
  historie souboru nebo ruční opětovná kontrola konkrétního jednání.
- **YouTube** (krok 6) — `WebFetch` na YouTube nefunguje (cookie-consent
  redirect přes `consent.youtube.com`), jen Claude in Chrome. Číslo
  jednání v titulku videa se nesmí považovat za spolehlivé — město ho
  historicky očíslovalo jinak než usneseni.cz (viz `video_note` u
  jednání 4/2026) — spárovat vždy podle data, ne podle čísla.
- **Časové značky videa** (krok 7) — jednání před ZM 2/2025 (2. 4. 2025)
  kapitoly v popisku vůbec nemají (`shortDescription` je jednořádkový
  název bez timestampů) — u nich `video_ts` trvale chybí, nezkoušet
  dohledávat jinak.

### Detailní postup: katastr a parcely

### Odkazy na parcely (katastr) a tabulky Pozemky

Jak web propojuje zmínky o pozemcích/parcelách v usneseních s katastrem
nemovitostí (RUIAN) a jak se z nich generují tabulky Nákup/Prodej na
stránce Pozemky. Oboje řeší jeden skript,
`jednani/scripts/update-pozemky.py`, nezávisle na scraperu jednání
— spouští se poté, co se aktualizuje `pecky-jednani.json` (viz
sekce „Detailní postup: kontroly usneseni.cz“ níže v tomto README).

#### Historie (přečíst, než se sáhne na cokoli s „katastr" v názvu)

Do 23. 8. 2026 web prolinkovával zmínky o parcelách přes
`jednani/katastr-odkazy.json` — globální mapu „číslo parcely →
URL" bez rozlišení katastrálního území, dohledanou přes REST API ČÚZK
(api-kn.cuzk.gov.cz, klíč `.katastr-api-key`). **Soubor byl smazán**,
protože obsahoval prokázanou chybu: číslo parcely je unikátní jen
v rámci jednoho katastru, ale mapa měla pro každé číslo jen jednu
hodnotu. Potvrzený případ: parcela „254" existuje jak v k.ú. Pečky
(362 m², ID 1602232204 — to byla ta uložená hodnota), tak jako 254/1
a 254/2 v k.ú. Velké Chvalovice (483 a 36 m²) — usnesení
UZ-46-4/25/UR-274-30/25/UR-195-21/25 (prodej cca 36 m² ve Velkých
Chvalovicích) se tak prolinkovalo na ŠPATNOU (Pečky) parcelu. Postup
i tenhle konkrétní chybný výstup dřív popisovaly `katastr.md`
a `katastr-parcely-v-usneseních.md` — oba smazány (27. 8. 2026), popis
chyby výše je teď jediný záznam o důvodu přechodu na `update-pozemky.py`.

#### Současný stav

Vše (tabulky Pozemky i obecné prolinkování „parc. NNNN" v Jednání)
generuje jediný skript, `jednani/scripts/update-pozemky.py` — viz
sekce „Tabulky Nákup/Prodej na stránce Pozemky" níže pro plný popis.
Skript sám dohledává katastr z kontextu KAŽDÉHO výskytu čísla zvlášť
(ne jen jednou globálně) a čísla, u kterých se katastr napříč výskyty
neshoduje (kolize) nebo se nepodaří určit vůbec, **záměrně vynechá** —
frontend (`jLinkParcely()` v `content/jednani.html`)
pak takové číslo prostě nepodlinkuje, což je bezpečné chování (žádný
ruční krok navíc není potřeba, nová/změněná jednání se promítnou příštím
spuštěním skriptu).

Výstupy skriptu pro tuhle část:
- `jednani/parcely-pozemky.json` — katastr-přesná cache
  „katastr|číslo" → RUIAN ID, zdroj pravdy pro obojí níže.
- `jednani/parcely-odkazy.json` — plochá mapa „číslo" → URL,
  načítá ji frontend pro obecné prolinkování v Jednání (nahrazuje
  smazaný `katastr-odkazy.json`).

Stejnou plochou mapou se prolinkovávají i témata v kartách jednání rady
a zastupitelstva na Domů: `_odkaz_parcely()` v `scripts/build.py` (zmínka
„parc. č. 359/27“ → odkaz na číslo parcely; číslo bez záznamu v mapě zůstane textem).

#### Starší jednání (úřední deska, archiv města, noviny) — od 18. 10. 2026

Texty ve `starsi-jednani.json` a `noviny-jednani.json` jsou souvislý zápis, ve kterém má každý bod jiný katastr, proto
se pro ně **nepoužívá** plochá mapa `parcely-odkazy.json`. `python3 jednani/scripts/update-pozemky.py --starsi`
(spouští se i v běžném běhu skriptu) určí katastr u každé zmínky „parc. N“ z jejího bodu (od zmínky po konec bodu, nejvýš
400 znaků) a zapíše `jednani/parcely-starsi.json` — `{id jednání: {číslo: URL}}`. Zmínka bez katastru v bodu se doplní z kontextu
dokumentu (`infer_katastr()`): kandidáti jsou Pečky a katastry z `KAT_CODES`, které dokument jmenuje; parcela musí podle RUIAN
existovat právě v jednom z nich (a mimo Pečky musí být název katastru do 600 znaků od zmínky). Dokument, který jmenuje jiný
neznámý katastr, se u takových zmínek vynechá; katastr odvozený z kontextu je v `parcely-starsi.json` → `inferred_katastr`,
parcely, které RUIAN v katastru nenašlo, v `parcely-neexistuje.json` (aby se neověřovaly znovu). Nepodlinkuje se zmínka
s katastrem mimo `KAT_CODES`, číslo z výčtu, v jehož okolí (200 znaků před zmínkou až konec bodu) jsou dva katastry
(pokud v dokumentu nestojí i hned za „parc“), číslo se dvěma různými katastry v jednom dokumentu a parcela, kterou RUIAN nenajde
(rozdělená/sloučená; hledá se znovu při dalším běhu). Frontend: `jLinkParcelyStarsi()` v `content/jednani.html`; v rozbaleném
řádku i ve výsledcích hledání se text navíc projde `jLinkRefs()` (zmínky ZM/RM, usnesení, noviny). Po každém přidání
starších jednání (`as4u-archiv.py`, `starsi-jednani.py`, `noviny-jednani.py`) spustit `update-pozemky.py --starsi`.

#### Tabulky Nákup/Prodej na stránce Pozemky — aktualizovat spolu s Jednáním

Panel „Pozemky" (`content/pozemky.html`, subpanely `subpanel-pozemky-nakup`
a `subpanel-pozemky-prodej`) je statický výřez sestavený z usnesení
o prodeji/nákupu pozemku, ne živě dotahovaná data — analogicky k sekci
Smlouvy. **Při každé aktualizaci `pecky-jednani.json` je proto potřeba
spustit i:**

```
python3 jednani/scripts/update-pozemky.py
python3 scripts/build.py
```

(druhý příkaz je od migrace na vícestránkový web nutný vždy — první
skript edituje jen `content/pozemky.html`, do veřejné stránky
`pozemky/index.html` se to promítne až přes `build.py`.)

Skript `update-pozemky.py` (spouštět z kořene repa) v jednom běhu:
1. Najde v `pecky-jednani.json` nová/změněná usnesení o prodeji/nákupu
   pozemku (stejná klíčová slova a metodika jako u ruční tabulky
   z 23. 8. 2026 — párování rada→zastupitelstvo, extrakce ceny).
2. Pro nová čísla parcel dohledá RUIAN ID přes vdp.cuzk.gov.cz **vždy
   s konkrétním katastrálním územím** (řádek v tabulce Pozemky katastr
   už zná), takže nemá riziko křížové kolize jako starý globální
   `katastr-odkazy.json`. Cache žije v `parcely-pozemky.json`
   (klíč `"katastr|číslo"`).
3. Přegeneruje obě HTML tabulky a nahradí jimi obsah zmíněných subpanelů
   přímo v `content/pozemky.html`, ověří balanci HTML tagů.
4. Projde **úplně všechna** usnesení a body programu (ne jen ty
   o pozemcích), pro každou zmínku „parc. NNNN" zjistí katastr z jejího
   vlastního kontextu, sesbírá katastry napříč všemi výskyty daného
   čísla a dohledá/zapíše do `parcely-odkazy.json` jen čísla, kde se
   katastr shoduje; kolidující nebo neurčitelná čísla vynechá (nahlásí
   na stderr, viz sekce výše). Za zmínku se bere číslo hned za „parc“
   a další čísla s lomítkem, která na něj navazují čárkou nebo „a“
   („parc. 355 a 342/37“; ne zlomek před „podíl“). Jmenuje-li text víc
   katastrů, čísla z výčtu se nepodlinkují, pokud nejsou jinde uvedená
   hned za „parc“: `detect_katastr()` by jim přiřadil jen první katastr.
   Pravidlo výčtu je shodné v `PARC_LIST_RE` (skript), `J_PARC_RE`
   (`jLinkParcely()` v `assets/helpers.js`; Jednání i Usnesení, i v textu
   usnesení) a `_odkaz_parcely()` v `scripts/build.py`. Starší jednání
   mají stejné pravidlo ve `STARSI_LIST_RE` a `jLinkParcelyStarsi()`
   (navíc s „parc. č.“), viz sekce „Starší jednání“.

Katastrální území mimo pevný seznam v `KAT_CODES` (aktuálně Pečky,
Velké Chvalovice, Dobřichov, Plaňany, Blinka, Tatce, Radim u Kolína)
je třeba do skriptu doplnit ručně (kód přes vyhledání na
vdp.cuzk.gov.cz/vdp/ruian/parcely — pozor na víceznačné názvy, viz
příklad „Radim" vs „Radim u Kolína" — komentář přímo u `KAT_CODES`
ve skriptu). Číslo, které se nepodaří dohledat automaticky (rozdělená/
sloučená parcela apod.), skript nahlásí a je třeba jej doplnit do
`MANUAL_OVERRIDES` ve skriptu s odůvodněním (výměra/kontext z textu
usnesení).

#### Odkaz „řešilo se na: Jednání rady/zastupitelstva č. N"

Každý řádek tabulky Pozemky odkazuje na konkrétní jednání, na kterém
se usnesení o daném pozemku projednávalo. Formát (od opravy
5. 9. 2026, funkce `meeting_slug()` a `row_html()` ve skriptu):

```
<a href="/jednani/2026-08-24-rada/">Jednání rady č. 30</a>
```

Cíl `#rada-YYYY-MM-DD` / `#zastupitelstvo-YYYY-MM-DD` je trvalý hash
jednání ze stránky Jednání (`jSlugForMeeting()` v `content/jednani.html`)
— `jRouteHash()` na této stránce hash při načtení rozpozná
(`J_MEETING_HASH_RE`) a rovnou rozbalí odpovídající řádek.

**Do 5. 9. 2026 byl tenhle odkaz na celé stránce Pozemky nefunkční** —
mířil na `href="#"` s `data-jednani-uuid="…"` a klik na něj obsluhoval
JS handler (`.pozemek-jednani-link` / `jGotoMeeting()`), který ale žije
jen v `<script>` bloku `content/jednani.html`, takže se na stránce
Pozemky vůbec nenačetl (a i kdyby ano, `jGotoMeeting()` spoléhal na
starou jednostránkovou navigaci `.navlink[data-panel="jednani"]`
z doby před migrací na vícestránkový web).
Řádky tak vypadaly jako klikací odkaz, ale klik nikam nevedl. Oprava:
generovat rovnou skutečný meziseránkový `<a href="/jednani/#…">`
místo JS-only handleru — funguje bez ohledu na to, ze které stránky se
na něj kliká, a `apply_base_path()` v `scripts/build.py` mu při buildu
správně předsadí `SITE_BASE_PATH` stejně jako ostatním kořenově-
absolutním odkazům.

Při dalších úpravách skriptu **needit** vracet zpět na
`data-jednani-uuid`/`pozemek-jednani-link` vzor — je to slepá větev,
která na samostatné stránce Pozemky nikdy nefungovala.

#### Parcely podle LV (PečkyBot)

`jednani/scripts/parcely-lv.py` ke každé parcele z `parcely-pozemky.json` dohledá číslo jejího listu
vlastnictví přes REST API KN ČÚZK (klíč v `.katastr-api-key`, limit 500 volání za den) a zapíše
`jednani/parcely-lv.json` (`katastr|číslo` → LV). Je inkrementální — znovu se volají jen nové parcely,
takže po každém `update-pozemky.py`, který přidá parcely, stačí spustit
`python3 jednani/scripts/parcely-lv.py`. API samo parcely podle LV nevrací, proto stránka PečkyBot
(`content/peckybot.html`) u zmínky „LV 228“ ukáže jen parcely, které web zná z usnesení: odkaz vede na
detail parcely (stejné RUIAN ID jako v Pozemky), jen když je katastr jednoznačný (uvedené k.ú. nebo číslo
LV existuje v jediném katastru) a LV má nejvýš 6 známých parcel (městský LV 10001 jich má přes 80).
Číslo LV je jednoznačné jen spolu s katastrálním územím.
