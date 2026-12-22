# Instrukce k sekci: Domů (panel `domu`)

Referenční dokument pro práci na panelu `panel-domu` v `content/domu.html`
(generuje se do kořenového `index.html`, viz `scripts/build.py`). Doplňuje obecné instrukce projektu (Project instructions /
CLAUDE.md) — tohle je detail jen pro tuhle jednu sekci.

## Účel sekce
Úvodní stránka webu funguje jako dashboard „Co je nového“: ukazuje
nejnovější obsah z ostatních sekcí a odkazuje do nich. Vlastní datový
zdroj nemá — jen přebírá, co už ověřily jednotlivé sekce, takže tu
neplatí `.stamp`/`.callout` na úrovni jednotlivých položek (ověření visí
na cílové sekci). PečkyBot (maskot webu) a kontakt na zpětnou vazbu jsou
ve sdílené patičce `assets/footer.html`, ne v tomhle panelu.

## Dashboard — jak funguje
`content/domu.html` obsahuje jen nadpis, perex a značku `{{DASHBOARD}}`.
Build ji nahradí výstupem `render_dashboard()` ve `scripts/build.py`
(blok „Dashboard na homepage“). **Dashboard se needituje ručně** — mění se
sám s daty sekcí při každém `python3 scripts/build.py`.

| Karta | Zdroj | Co ukazuje |
|---|---|---|
| Dnes (`_dash_dnes()`) | `kalendar/udalosti.json` → `events` bez kurzů (`kurz` bez `tag`) | dnešní události jako odkazy; build vypíše dnešek + 7 dní (`DASH_DNES_DNI`), `assets/common.js` ukáže jen platné dnes. **Když dnes nic nezbývá**, widget ukáže nejbližší další den ze zásoby (nadpis „Pondělí 2. 11.“ + chip zítra / pozítří / za N dní, výpis jeho událostí); bez akcí v celé zásobě zůstane hláška „Dnes nejsou…“. **Proběhlé akce se schovají** (`data-konec`): po `time_end`, bez konce po začátku + 2 h (`DASH_DNES_TRVANI`); celodenní a vícedenní zůstávají celý den |
| Aktuality (dřív „Nadcházející akce“) | `kalendar/udalosti.json` → `events`, kategorie `akce`, `volby`, `svoz`, `zastupitelstvo` (kurzy by výpis zahltily) | až 20 karet po skupinách, pravidla viz „Aktuality — co se zobrazuje“ níže; odkaz „Celý kalendář“ v záhlaví a tlačítko „Další ...“ pod výpisem |
| Jednání rady, zastupitelstva a výborů | `jednani/pecky-jednani.json` + `jednani/vybory.json` → `meetings` | jen proběhlá jednání (ohlášená tu od 30. 9. 2026 nejsou): „Naposledy“: 3 poslední proběhlá jednání Rady/ZM s počtem usnesení, odkaz `/jednani/#rada-RRRR-MM-DD`; „Výbory — poslední zveřejněný zápis“ (od 29. 9. 2026): poslední proběhlé jednání finančního a kontrolního výboru zvlášť, odkaz `/jednani/#financni-vybor-RRRR-MM-DD` — výbory zveřejňují zápisy se zpožděním, mezi „Naposledy“ by se skoro nedostaly |
| Příští zastupitelstvo (samostatný pás nad mřížkou, od 30. 9. 2026) | `jednani/pecky-jednani.json` → nejbližší `Zastupitelstvo` s `date` ≥ dnes (Rada ne); bez ohlášeného ZM se nevygeneruje | titulek-odkaz „Příští zastupitelstvo za N dní“ (7 a víc dní) / „je v pátek“ (2–6 dní, název dne) / „je zítra“ / „je dnes“ (odkaz na jednání) + datum, čas, místo (odpočet počítá `assets/common.js` v prohlížeči; po proběhnutí ZM se pás schová) |
| └ Odkazy pod zasedáním | `agenda` (program z pozvánky), `links.livestream` + `time` | „Program jednání“ → detail jednání v `/jednani/` (jen je-li `agenda` neprázdná); „Živé vysílání od HH:MM ↗“ → livestream (jen je-li znám odkaz i čas) |
| └ Volby v pásu „Příští zastupitelstvo“ | `kalendar/udalosti.json` → nejbližší událost kategorie `volby` (konec ≥ dnes) | druhý řádek pásu „Volby už za N dní“ / „jsou už zítra“ / „právě probíhají“ (počítá se k prvnímu dni hlasování), odkaz `/volby/`; pás se schová, až nezbude žádná položka |
| Pečecké noviny | `noviny/pecky-noviny.json` → `editions` (nejvyšší `slug`) | titulní strana (`noviny/pages/<slug>/1.jpg`, je-li) + odkaz na PDF |
| Poslední jednání (pás karet rady a zastupitelstva nad kartami témat) | `jednani/pecky-jednani.json` + `jednani/shrnuti/` | `_dash_zaznamy()` + `_dash_shrnuti()`: 10 nejnovějších karet rady (bordó) a zastupitelstva (modrá) podle data konání, nejnovější vlevo; budoucí jednání v pásu nejsou (rada se objeví v den konání, zastupitelstvo den po něm; objeví se až při buildu v ten den nebo později); na konci čtyři menší šedé karty pod sebou (`.zaznam-vse`, `_zaznam_vse()`), každá klikací celá, s názvem a popisem: „Všechna jednání“ (`/jednani/`; počet zápisů a nejstarší rok se počítají z `pecky-jednani.json`, `vybory.json`, `komise.json` a `skolska-rada.json`, za nimi věta „Kompletní dokumenty tak, jak je zveřejňuje město.“), „Přijatá usnesení“ (`/usneseni/`, „Pouze přijatá rozhodnutí radních a zastupitelů“), „Docházka zastupitelů“ (`/jednani/absence.html`) a „Jednání zastupitelstva na YouTube“ (vede přímo na video z posledního proběhlého zastupitelstva, které video má — `links.youtube`, jinak `links.livestream`; otevře se v novém panelu; v popisu je číslo a datum jednání). **Pás:** přes celé okno, první karta zarovnaná s textem stránky (`--zaznamy-bleed` počítá `content/domu.html`); karty mají šířku 420 px a výšku podle obsahu (zarovnané nahoře, platí i pro šedé karty na konci). Záhlaví (`.zaznamy-hlava`: nadpis s odkazem na `/jednani/` a šipky) je sticky pod lištou menu. **Karta:** nahoře řádek se stářím a datem, pod ním název „Rada města N/RRRR“ / „Zastupitelstvo N/RRRR“. Řádek skládá `_zaznam_chipy()` (stáří začíná velkým písmenem; v den konání k němu patří čas: „Dnes, 15:00“, text přepočítá `common.js` podle `data-cas`): nejdřív stáří slovně (tučný obyčejný text, bez podbarvení i u dnešního a budoucího jednání) a za ním datum s dnem v týdnu, obojí jako drobný text (`--fs-7`) oddělený tečkou „·“; u jednání starších než 14 dní (`ZAZNAM_STARI_MAX`) chybí, po buildu ho skryje i `common.js` podle `data-max-stari` —, pak datum s měsícem slovem „pondělí 30. listopadu 2026“, název dne jen do 7 dní zpětně (`ZAZNAM_DEN_MAX`, po buildu ho skryje i `common.js`), jako poslední chip „Ustavující zasedání“ s nápovědou z `helpers.js`), avatary, každý bod jako odstavec s odrážkou: tučný název s dvojtečkou a hned za ním na stejném řádku popis (`_zaznam_bod()`, obal `.zaznam-temata`), sdílení. Hlavní tlačítko je u všech karet obrysové „Detail jednání“ (`.banner-cta--outline`, `/jednani/#rada-RRRR-MM-DD`, resp. `#zastupitelstvo-…`); stejně vede klik na plochu karty (`a.zaznam-prekryv`). Bez zápisu: proběhlé i dnešní jednání má nad avatary žlutě „Zápis zatím není k dispozici“; rada v den konání (k datu buildu) má navíc za body pod čarou bez zvýraznění „Jednání se koná v obřadní síni a je neveřejné“ (`.zaznam-misto`) (6. pád v `MISTO_V` v `scripts/build.py`, neznámé místo shodí build) a nad body h4 „Bude se jednat o:“. **Posun pásu:** šipky v záhlaví i klávesy ← → posouvají pás o kartu (klávesy jen s pásem v záběru a bez otevřeného okna; mimo textová pole); žádná karta se neoznačuje jako aktivní. **Video:** u zastupitelstva s videem je nad avatary malý chip „Video“ — za upozorněním na chybějící zápis, jinak samotný (`_zaznam_video()`, stejné pravidlo jako `uVideoChip()` v Usnesení). **Avatary** v kartách se překrývají o `--space-6` (jen v pásu; pod ukazatelem avatar vystoupí nad sousedy). **Článek:** u jednání, které má v souboru shrnutí blok „## Článek“ (nebo starší „## Shrnutí“), je za „Detail jednání“ obrysové tlačítko „Článek“. Otevře okno s tímto blokem (bez nadpisu, jen ikona PečkyBota) (nový tvar: titulek, perex, odstavce) (`_zaznam_shrnuti()`, `.zaznam-clanek*` ve stylech a v `content/domu.html`). Okno má vlastní adresu `/#shrnuti-rada-RRRR-MM-DD` (resp. `-zastupitelstvo-`), jde poslat odkazem a zavře ho i „zpět“ v prohlížeči. Styl `.zaznam*` |
| Nově na webu (`#flashnews`) | `domu/flashnews.json` — ručně vedený seznam | banner v pravém sloupci pod Pečeckými novinami: jedna položka na řádku, po 5 s fade na další, klik rozbalí všechny pod sebe (zastaví střídání a pulzování) |

Rozložení na širokém displeji: nahoře vlevo Dnes, vpravo Pečecké noviny a pod
nimi Nově na webu (bloky mají výšku podle obsahu, sloupce se nevyrovnávají; do 720 px jde pod sebe Dnes,
Poslední jednání, noviny, Nově na webu — obal `.dash-vrch` a `order`); pod nimi pás jednání rady a zastupitelstva, karty témat a až
na konci stránky dva bloky vedle sebe (`.dash-konec`): Výbory a komise (podnadpis „Kdy naposledy jednali“)
a Spolky z města.

Počty a vybrané kategorie jsou konstanty `DASH_*` na začátku bloku v
`scripts/build.py`. Styl: `.dash-*` v `assets/styles.css`.

### Banner „Nově na webu“ (`#flashnews`, plně ruční správa od 7. 10. 2026)
Položky jsou v `domu/flashnews.json`: pole objektů
`{"emoji": "🗓️", "text": "Kalendář akcí", "url": "/kalendar/"}`; pořadí v souboru
= pořadí střídání. **Nic se neodvozuje automaticky** (ani z tabulky Stav sekcí,
sloupec Widget už neexistuje) — na co se odkazuje, vybírá vždy vlastník webu.
Na pokyn se jen zapíše text a odkaz.

Pravidla textu: **3–4 slova**, před textem jedno emoji, věcně a neosobně
(copywriting pravidla z CLAUDE.md), `url` klidně hlouběji než kořen sekce
(např. `/jednani/absence.html`, `/volby/2026/#sliby2026` pro záložku).
Počet položek není omezen; rendering `_dash_zmeny()` ve `scripts/build.py`,
střídání a rozbalení `assets/common.js`, styl `.dash-nove*` v `assets/styles.css`.

### Budoucí položky a zastarávání mezi buildy
Ohlášená jednání a akce nesou `data-until` (ISO datum konce). Build jich
vypíše víc, než je vidět (rezerva zhruba na týden, nadbytečné mají
`hidden`); `assets/common.js` v prohlížeči skryje ty, které už proběhly,
a odkryje další v pořadí až do `data-max` seznamu. Když nezbude žádná
akce, ukáže se hláška `.dash-empty`; prázdné „Příště“ u jednání zmizí
i s nadpisem.

Vícedenní akce, která v době buildu už běží, má text „probíhá do …“ —
ten se počítá při buildu, ne v prohlížeči.

### Pruh „Zastupitelstvo proběhlo“ (od 7. 10. 2026)
Po konání zastupitelstva se na Domů (pod bannerem zasedání, nad bannerem voleb)
ukáže slabý bordó pruh: „Zastupitelstvo N/RRRR proběhlo včera · zápis zatím
nezveřejněn / přijato N usnesení / zápis je zveřejněný“ + tlačítko „Detail
jednání →“ (`/jednani/#zastupitelstvo-RRRR-MM-DD`). Visí `DASH_ZM_PO_DNI` (5) dní
po konání (od dne po zasedání), pak zmizí. Build vypíše okno pro každé ZM a
`assets/common.js` (blok „pruh Zastupitelstvo proběhlo“) ukáže jen to, jehož okno
zahrnuje dnešek — ať zůstane správně i dny po buildu.

### Aktuality — co se zobrazuje
Pravidla jsou na dvou místech, která musí zůstat shodná: build
(`_dash_kalendar()` v `scripts/build.py` — výchozí HTML) a prohlížeč
(`assets/common.js`, blok „Dashboard: karty událostí“ — přepočet podle
dnešního dne, ať stránka nezastará mezi buildy).

1. **Pořadí a skupiny:** nejdřív akce dnešního dne (v rámci dne ty s přesným
   časem napřed), pak skupina **Probíhající**, pak **Další akce**.
2. **Probíhající** = vícedenní akce, které začaly před dneškem. Nemají chip,
   místo data je „trvá do …“ (bez pomlčky). Vícedenní akce, která začíná dnes,
   patří mezi dnešní akce.
3. **Další akce** = události z **jediného dne**: nejbližšího dne po dnešku, na
   který nějaká akce zbývá (často zítřek, o víkendu i pondělí apod.). Další
   dny se nevypisují — jsou za tlačítkem „Další ...“ v Kalendáři.
   **Výjimka:** je-li dohromady (dnešní + probíhající + Další akce) méně než
   5 karet (`DASH_AKCE_MIN`), přidávají se další dny (celé), dokud jich není
   aspoň 5; kvůli tomu může jít o víc dní.
4. **Limit:** celkem 20 karet (`DASH_AKCE_VIDET`); z nich má „Probíhající“
   vyhrazeno až 5 míst (`DASH_AKCE_BEZI`), aby je akce s časem nevytlačily.
5. **Chip** (dnes / zítra / pozítří / za N dní) je u dnešních a dalších akcí;
   čas není v chipu, ale v řádku pod ním („13:00–16:00“, u jiných dnů
   „čt 8. 10. 18:00“); u dnešní jednodenní akce se datum nevypisuje.
6. **Barva karty** = barva pořadatele (`lide/organizations.json`); pořadatel
   bez barvy má neutrální kartu.
7. **Prázdné skupiny zmizí i s nadpisem.** Nic dnes ani zítra → výpis začíná
   „Probíhající“ nebo „Další akce“; nic v žádné skupině → hláška „Žádná
   nadcházející akce zatím není v kalendáři zapsaná.“ (tlačítko „Další ...“
   zůstává).
8. **Zásoba:** build vypíše zásobu událostí (cca týden dopředu); po delší
   době bez buildu se výpis ztenčí a nakonec zůstane jen hláška z bodu 7.

### Štítek DNES/ZÍTRA/POZÍTŘÍ (doplněno 29. 9. 2026 na žádost uživatele)
Každá `<li data-until="…">` v obou kartách („Nadcházející akce“ i
„Příště“ u Jednání — stejná značka, stejný mechanismus) dostane za
odkazem štítek `<span class="tag kal-dnes/kal-blizko">`, počítaný v
`assets/common.js` (ne při buildu — ze stejného důvodu jako mizení
proběhlých položek výš, ať zůstane platný i dny po buildu). Datum
začátku bere z `data-from`, je-li (jen vícedenní akce v kalendáři),
jinak z `data-until` — u jednání je vždy stejné jako konec (jednodenní).
Sdílí CSS třídy `.tag.kal-dnes`/`.tag.kal-blizko` se stejným štítkem
v Kalendáři → Seznam (`assets/styles.css`, `kalRelTag()` v
`content/kalendar.html`) — logika je záměrně duplikovaná (dashboard
běží nezávisle na `content/kalendar.html`), ne sdílená funkce.

### Přidání další karty
1. Ve `scripts/build.py` napsat funkci `_dash_<nazev>()` vracející
   `_dash_card(titulek, odkaz_sekce, text_odkazu, tělo)` a přidat ji do
   seznamu `karty` v `render_dashboard()`.
2. Brát data jen ze souborů sekce (JSON, Stav sekcí) — nic nepsat ručně
   do HTML. Chybějící nebo prázdná data mají shodit build s jasnou
   chybou (`SystemExit('CHYBA: dashboard - …')`), ne tiše vynechat kartu.
3. Budoucí položky označit `data-until`, u seznamů s limitem dát `data-max`.
4. Doplnit tabulku výš a spustit `python3 scripts/build.py`.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy PečkyBota drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-flashnews`

### Doporučení pro blok „Nově na webu“ (flashnews)

**Výstup je vždy jen doporučení.** Skill nesahá do `domu/flashnews.json`
ani do `scripts/build.py`, nespouští build, nic necommituje. Změnu provede
až uživatel po schválení (zápis do JSON + `python3 scripts/build.py`).

#### Podklady
1. **Changelog** = tabulka `README.md` → „Stav sekcí“ (stejná data jako
   `/o-webu/changelog.html`). Číst sloupce „Změna“ a „Co naposledy“.
2. Aktuální stav bloku: `domu/flashnews.json`
   (`[{"emoji", "text" (3–4 slova), "url"}]`, pořadí = pořadí střídání;
   banner vykresluje `_dash_zmeny()` ve `scripts/build.py`).
3. Dnešní datum (relativní stáří počítat až při čtení, do výstupu psát
   absolutní data).

#### Co se NIKDY nedoporučuje
- chatbot (PečkyBot, `/peckybot/`),
- konkrétní zápisy z jednání (nové RM/ZM/komise/výbory, usnesení, jejich
  body; ani odkazy na `/jednani/#id`),
- denní menu restaurací (`/naobed/`) — ani stávající položku nenechávat,
- vydání Pečeckých novin (nové číslo, archiv).

Existuje-li taková položka ve stávajícím bloku, doporučit její **odebrání**.
Obecnou stránku sekce (např. `/jednani/youtube.html`, `/kalendar/`,
`/telocvicna/`) doporučit lze, jen ne jako odkaz na konkrétní zápis či číslo.

#### Postup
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

#### Formát výstupu
- Tabulka navrhovaného bloku: pořadí | emoji | text | url | důvod
  (sekce a datum změny z changelogu).
- Odrážky „Přidat / Odebrat / Změnit“ vůči stávajícímu stavu, u odebraných
  jednou větou proč.
- Na konci jedna věta: „Chceš, abych to zapsal do `domu/flashnews.json`
  a spustil build?“
