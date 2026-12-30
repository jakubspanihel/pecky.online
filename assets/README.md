# Sdílené komponenty a jejich pravidla

Závazná pravidla pro úpravy vzhledu a sdílených částí webu; doplňují `CLAUDE.md`.

## Vyhledávání
- každé fulltextové vyhledávání (i v nové sekci) stavět na
  `assets/hledani.js` (načítá se na všech stránkách): `hHledac(dotaz, min)`
  nad textem z `hNorm()`, zvýraznění `hZvyrazni()` — hledá bez diakritiky
  i skloňované tvary. Vlastní porovnávání přes `includes()` nepsat;
  v generovaných stránkách (monitoringy) upravit generátor
- každé vyhledávání zapisuje hledaný text do hashe URL (jde poslat odkazem),
  přes funkce z `assets/hledani.js`: stránka bez jiného použití hashe
  `#dotace` (`hPoleVHashi(input, překreslit)`; Úkoly, Noviny; Usnesení má
  vlastní `uWriteHash()` kvůli `&vse`), jinde segment `hledat=` vedle
  stávajícího hashe (`hHashCti()` / `hHashZapis()`): `#rada&hledat=dotace`
  (Jednání), `#pozemky-prodej&hledat=…` (Pozemky), `#hledat=…` (monitoringy),
  `#2026-11/seznam/hledat=…` (Kalendář, oddělovač `/`); Lidé mají vlastní
  `#lide?q=…`

## Detail usnesení, bannery, popupy, stav načítání
- **Detail usnesení vypadá v Jednání i na Usnesení stejně**, i při dalších
  úpravách: odstavec s tučným úvodem věty (bez podbarvení), „Předkládá:“ a
  „Zodpovídá:“ s avatarem. Shora: šedý blok s textem, malý štítek výsledku
  (chip, ne „razítko“), hlasy (bez jmen na jednom řádku), bloky Zodpovídá |
  Termín (pod datem „Ukončeno“) a řádek „Zdroj“; šedý blok s textem
  sahá po okraje karty. HTML se
  skládá jen v `assets/helpers.js` (`jResOdstavecHtml()`, `jOsobaHtml()`,
  `jTerminHtml()`, `jVotesBlockHtml()`) a styly jsou jen v `assets/styles.css`
  („Detail usnesení“). Vzhled neměnit CSS ani kódem v `content/jednani.html`
  nebo `content/usneseni.html`; úpravu vzhledu žádanou pro jednu z těch
  stránek udělat ve sdílených souborech a zkontrolovat obě.
- **Bannery (výrazný blok s CTA)** stavět na sdíleném `.banner` v `assets/styles.css`
  (vzor: banner Kalendáře `.kal-banner` a banner příštího zasedání na Domů,
  `_dash_zastupitelstvo()` v `scripts/build.py`): bordó přechod, vnitřní padding
  `26px 30px` (mobil `22px 20px`), nadpis `.banner-title`, ikonové řádky
  `.banner-meta-item` (📅 datum, pin místo), odstavce `.banner-text`, hlavní CTA
  bílá pilulka `.banner-cta` (s ikonou) v `.banner-actions`; varianta `.banner--slate`,
  barvy přes `--banner-from/-to/-accent`. Nové CSS pro banner nepsat od nuly.
  Po buildu vždy zkontrolovat screenshotem — hlavně vnitřní odsazení
  (kolize s `.dash-list`, který nuluje padding).
- **Popupy (celoobrazovkové stránky s tlačítkem „Zavřít“ v rohu: `*/insta.html`,
  detail osoby `/lide/<id>.html`) respektují historii prohlížeče.** Tlačítko je
  `<a class="overlay-close" href="<nadřazená sekce>">`; `assets/common.js` ho při
  přechodu z jiné stránky webu (stejný origin v `document.referrer`) obslouží přes
  `history.back()`, jinak (nová karta, odkaz odjinud) platí `href`. Nový popup
  stavět na `a.overlay-close` a vlastní „zpět“ tlačítko ani `location.href`
  nepsat. Změny uvnitř popupu (přepínání jednání apod.) dělat přes
  `history.replaceState`, ne `pushState`, aby jedno „zpět“ zavřelo celý popup.
- **Stav načítání** (`.search-status`) je vždy `<h3 class="search-status">` s `<span class="spinner" aria-hidden="true"></span>` před textem (vzor: Jednání) a po načtení v něm zůstává jen počet záznamů. Platí pro každou novou sekci s načítáním dat.

## Časová osa
- Dlouhou časovou osu (Obchvat, Tělocvična) stavět na sdílené komponentě:
  `.osa-split` = strom let `nav.osa-strom` (na úzké obrazovce skrytý)
  a `.osa-udalosti` s bloky `section.osa-rok#osa-<rok>`. Záznam je
  `li.osa-udalost`, hlavní milník navíc `.osa-udalost--hlavni` s nadpisem
  `h5` a odkazem ve stromu; štítek u data `.osa-stitek`. Styly jsou
  v `assets/styles.css`, zvýraznění roku a skok řeší `assets/common.js`.
  Řadí se od nejnovějších. Vlastní CSS ani skript pro osu na stránce nepsat.
