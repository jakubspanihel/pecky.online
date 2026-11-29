# Odkazy na parcely (katastr) a tabulky Pozemky

Jak web propojuje zmínky o pozemcích/parcelách v usneseních s katastrem
nemovitostí (RUIAN) a jak se z nich generují tabulky Nákup/Prodej na
stránce Pozemky. Oboje řeší jeden skript,
`jednani/scripts/update-pozemky.py`, nezávisle na scraperu jednání
— spouští se poté, co se aktualizuje `pecky-jednani.json` (viz
[automation-kontrola-usneseni-cz.md](automation-kontrola-usneseni-cz.md)).

## Historie (přečíst, než se sáhne na cokoli s „katastr" v názvu)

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

## Současný stav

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

## Starší jednání (úřední deska, archiv města, noviny) — od 18. 10. 2026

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

## Tabulky Nákup/Prodej na stránce Pozemky — aktualizovat spolu s Jednáním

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

## Odkaz „řešilo se na: Jednání rady/zastupitelstva č. N"

Každý řádek tabulky Pozemky odkazuje na konkrétní jednání, na kterém
se usnesení o daném pozemku projednávalo. Formát (od opravy
5. 9. 2026, funkce `meeting_slug()` a `row_html()` ve skriptu):

```
<a href="/jednani/#rada-2026-08-24">Jednání rady č. 30</a>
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

## Parcely podle LV (PečkyBot)

`jednani/scripts/parcely-lv.py` ke každé parcele z `parcely-pozemky.json` dohledá číslo jejího listu
vlastnictví přes REST API KN ČÚZK (klíč v `.katastr-api-key`, limit 500 volání za den) a zapíše
`jednani/parcely-lv.json` (`katastr|číslo` → LV). Je inkrementální — znovu se volají jen nové parcely,
takže po každém `update-pozemky.py`, který přidá parcely, stačí spustit
`python3 jednani/scripts/parcely-lv.py`. API samo parcely podle LV nevrací, proto stránka PečkyBot
(`content/peckybot.html`) u zmínky „LV 228“ ukáže jen parcely, které web zná z usnesení: odkaz vede na
detail parcely (stejné RUIAN ID jako v Pozemky), jen když je katastr jednoznačný (uvedené k.ú. nebo číslo
LV existuje v jediném katastru) a LV má nejvýš 6 známých parcel (městský LV 10001 jich má přes 80).
Číslo LV je jednoznačné jen spolu s katastrálním územím.
