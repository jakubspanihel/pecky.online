# Kontrola nových/doplněných jednání na usneseni.cz (Claude in Chrome)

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
[automation-katastr-parcely.md](automation-katastr-parcely.md).

**Stabilní klíče:** jednání = UUID (v URL všech dokumentů); usnesení =
`number_raw` (tvar `UR-XXX-N/RR`, formát ročníku kolísá — `…/26` i
`…/2026`, vždy zapisovat verbatim). Číslo detailu usnesení (numerické
ID z `/verejne/usneseni/<id>`) se čte z `onclick`, viz krok 4.

## Kdy spustit

Kdykoli; automaticky v rámci týdenní rutiny (neděle večer). Rada zasedá
týdně, zastupitelstvo měsíčně, takže jeden běh za týden odpovídá tempu
zdroje — počítej ale s tím, že od minulého běhu mohlo přibýt víc jednání
najednou, a projdi celé období od data v tabulce „Stav sekcí". Web zápis
obvykle publikuje s odstupem 1–3 dnů po jednání, takže poslední jednání
může být ještě bez zápisu.

## Postup

### 1. Zjisti aktuální stav archivu

Přečti `jednani/pecky-jednani.json`, seřaď `meetings` podle `date`
sestupně, podívej se na několik posledních záznamů. Zvlášť si všimni těch,
kde `links.minutes` je `null` (zaznamenané jen z Pozvánky, viz README.md
sekce „Jednání jen s Pozvánkou") — u těch je potřeba web zkontrolovat jako
první. Stejně tak si všimni záznamů s `uuid: null` (zapsané jen z bodu
programu Rady o termínu příštího ZM, ještě před vlastní Pozvánkou —
viz README.md sekce „Jednání jen z bodu programu Rady"): pokud web mezitím
zveřejnil skutečnou Pozvánku/UUID pro totéž `type`+`date`, doplň `uuid`,
`links` a `agenda` do TOHOTO záznamu na místě — nezakládej nový, duplicitní.

### 2. Otevři výpis na webu (Claude in Chrome)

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

### 2b. Program z Pozvánky (PDF) — doplněno 30. 9. 2026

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

### 3. Stáhni zápis a usnesení

Pro každé jednání k doplnění zjisti UUID (z `href` odkazu `zápis` na
výpisu, tvar `/verejne/<uuid>/zapis/`) a naviguj postupně na:
- `https://mesto-pecky.usneseni.cz/verejne/<uuid>/zapis/` — `get_page_text`
- `https://mesto-pecky.usneseni.cz/verejne/<uuid>/usneseni/` — `get_page_text`

Cloudflare tento web chrání, ale běžná navigace v Claude in Chrome
(ne curl/fetch) zatím vždy prošla bez challenge.

### 4. Vytáhni strukturovaná data ze zápisu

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

### 5. Zapiš do `pecky-jednani.json`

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

### 5b. Archiv `jednani/archive/` — POVINNÉ při každém běhu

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

### 5c. Termíny a ukončení usnesení — POVINNÉ při každém běhu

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
   Výpis změn patří do výpisu běhu a do `HISTORIE.md` (jen počet a pozoruhodné změny, ne celý seznam).
4. `python3 scripts/build.py`. Nová usnesení z nově přidaného jednání (krok 5b) po tomto kroku už termíny mají;
   pokud je `seznam` vypíše bez záznamu, stáhnou se stejně.

### 6. Kontrola YouTube u zastupitelstva (dělat při KAŽDÉM běhu)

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

### Křížová kontrola s úřední deskou (dělat při KAŽDÉM běhu, doplněno 28. 10. 2026)

Informace z usneseni.cz (nové/změněné jednání, datum, čas, místo, program,
odkaz na živý přenos) vždy křížově ověř na úřední desce města
(`https://pecky.cz/office/board`, případně `o-webu/uredni-deska-monitoring/2026.txt`):
pozvánka na zasedání ZM / jednání rady (příloha s programem, u ZM příloha
„odkaz na YouTube“), zápis ze zasedání. Při rozporu (jiné datum, čas, místo,
chybějící jednání na jedné ze stran) výslovně uveď v hlášení běhu a nepřepisuj
data naslepo. Přílohy jsou PDF/DOCX; odkaz v PDF přečíst ze screenshotu
i z textu a ověřit otevřením.

### 6b. Živý přenos u naplánovaného zastupitelstva (dělat při KAŽDÉM běhu, doplněno 18. 9. 2026)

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

### 7. Časové značky videa u zastupitelstva (dělat při KAŽDÉM běhu)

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

### 7b. Přepis záznamu zastupitelstva a jeho opravy (dělat při KAŽDÉM běhu)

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

### 7c. Textový přepis po bodech (dělat u každého nového zastupitelstva s přepisem)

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
- **Přiznaná mezera:** bez titulků na YouTube jsou zastupitelstva z 25. 5.,
  15. 6., 10. 8., 21. 9., 20. 10., 23. 11., 14. 12. 2022 a z 15. 2., 21. 6.,
  9. 8. 2023. Přepis ani textový přepis po bodech nemají. `youtube-prepisy.py`
  to zkusí znovu při každém běhu; nic doplňovat ručně.
- **K ověření v přepisech** (např. „212 2024“ v ZM 2. 4. 2025, 2:40:27 –
  datum, které může být 2. 12. nebo 21. 2.): neřešit průběžně. Projít
  najednou, až bude přepisů alespoň 20 s nevyřešeným „K ověření“ v `.zmeny.md`
  (hlášku „K ověření“ u jednotlivých přepisů do té doby jen uvádět ve výpisu).

### 7d. Audio (MP3) a synchronizace se záznamem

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

### 8. Pozemky a odkazy na parcely — POVINNÉ při každém novém jednání

Po každém novém nebo doplněném jednání (i když nic nepojednává o prodeji
či nákupu — parcela se objevuje i v názvech bodů o stavbách, prostorech
apod.) spustit:

```
python3 jednani/scripts/update-pozemky.py
python3 scripts/build.py
```

Skript přegeneruje tabulky Pozemky i `parcely-odkazy.json`, ze kterého
se prolinkují čísla parcel v názvech bodů a usneseních (viz
[automation-katastr-parcely.md](automation-katastr-parcely.md)).
**Pozor: skript nemá `--help`, každé spuštění provede celý běh.**

Ověření (do výpisu běhu): projít `agenda[].t` a `resolutions[]` nových
jednání, najít zmínky „parc. N“ a u každé zkontrolovat, že číslo je v
`jednani/parcely-odkazy.json`. Parcely, které v mapě chybí (kolize mezi
katastry, neurčený katastr, nenalezeno v RUIAN — skript je vypíše na
stderr), uvést ve výpisu jako „bez odkazu“ s důvodem; případně doplnit
`MANUAL_OVERRIDES`.

### 8b. Kalendář — POVINNÉ při každém běhu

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

### 8c. Absence — POVINNÉ při každém běhu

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

### 8d. Nejdelší jednání zastupitelstva (pokud relevantní)

Stránka [/jednani/nejdelsi.html](nejdelsi.html) je statická tabulka TOP 10
bodů programu **zastupitelstva** s nejvyšším `duration_seconds` v aktuálním
volebním období — **negeneruje se skriptem, je to ruční snímek** (na
rozdíl od `absence.json` v kroku 8c), takže se sama nepřepočítává a hrozí,
že zestárne beze změny. Po doplnění `duration_seconds` u nového jednání
**Zastupitelstva** (krok 4/5) zkontrolovat, jestli některý z jeho bodů
překonává současné desáté místo (k 23. 9. 2026: 45min / 2 700 s) —
pokud ano, přepočítat žebříček nad aktuálním `pecky-jednani.json` (filtr
`type === 'Zastupitelstvo'`, `date >= '2022-10-20'`, seřadit
`agenda[].duration_seconds` sestupně, prvních 10) a ručně přepsat řádky
tabulky v `content/nejdelsi.html`. U Rady se nekontroluje — stránka
sleduje jen zastupitelstvo.

### 8e. Prostory — POVINNÉ při každém běhu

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

### 8f. Shrnutí jednání — POVINNÉ pro každé nově přidané jednání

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

### 8g. Jmenovité hlasování zastupitelstva — POVINNÉ pro každé nové ZM s usneseními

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

### 9. Tělocvična (pokud relevantní) — POVINNÉ při každém běhu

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
   do kořenového `HISTORIE.md` a přepiš řádek Tělocvična
   v tabulce „Stav sekcí“.
5. **Nahlaš to ve shrnutí běhu** — viz krok 11.

Netýká-li se tělocvičny žádný nový bod, do shrnutí napiš, že sekce byla
zkontrolována a je beze změny. Mlčení není totéž co „nic tam nebylo“.

### 10. Ověř na webu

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

### 11. Nahlaš uživateli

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

## Příklad (Rada 30/2026, 24. 8. 2026 → doplněno 27. 8. 2026)

Bod 11 „Pečky – oprava místní komunikace…" byl přidán až usnesením
o schválení programu (UR-270), takže se v zápisu objevuje mimo pořadí
(hned po bodu 7), ale patří na konec agendy podle `(bod číslo 11)`
v nadpisu. Přítomnost na začátku 5/7 (Ing. Petr Dürr dorazil až v půlce
jednání) — do `attendance` šel počáteční stav 5/7, ne pozdější 6/7.

## Další rizika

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
