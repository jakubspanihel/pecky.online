# Instrukce k sekci: O webu (panel `owebu`)

Referenční dokument pro práci na panelu `panel-owebu` v
`content/owebu.html` (generuje se do veřejné stránky `/o-webu/`, viz
`scripts/build.py`). Doplňuje obecné instrukce projektu (Project instructions /
CLAUDE.md) — tohle je detail jen pro tuhle jednu sekci.

## Účel sekce
Vysvětlení, co pecky.online je (neoficiální, nezávislý občanský projekt),
a rozcestník „Odkazy" — oficiální kanály města a související otevřená
data z `sources.json`.

Platí zde konvence z kořenového `CLAUDE.md`: každý nový zdroj přidaný do
`sources.json`, který nemá vlastní kontextovou citaci jinde na webu
(konkrétní tabulku nebo callout), se musí doplnit i jako odkaz do
quicklinks v této sekci → Odkazy — i když je jeho status zatím
„nevytěženo" (obsah nepoužit, ale odkaz má být dohledatelný).

Obsah panelu žije v `content/owebu.html` (žádná samostatná datová sada).

## Struktura stránky (podzáložky)

Stránka je jeden seznam zdrojů se dvěma skupinami (`.owebu-group`) a filtrem
nahoře: vlevo `h3` s počtem zobrazených zdrojů (počet `a.qlink` ve viditelných
skupinách, dopočítá JS na konci `content/owebu.html`), vpravo přepínač
(segmented-control) **Vše** (výchozí) / **Webové stránky** / **Sociální sítě**.
Odkaz na skupinu: `/o-webu/#owebu-odkazy`, `/o-webu/#owebu-socialni`.
(Do 3. 10. 2026 šlo o podzáložky; „Historie změn na webu“ se přesunula na
samostatnou stránku, viz níže, a tabulka „Zdroje a stav sekcí“ se zrušila:
zdroje jsou uvedeny přímo u dat na stránkách sekcí — nový zdroj proto vždy
citovat tam, ne centrálně.)

1. **Webové stránky** (`#subpanel-owebu-odkazy`, `data-group="odkazy"`) —
   oficiální kanály a otevřená data + další nezávislé zdroje, dva
   bloky `div.quicklinks` bez vlastních nadpisů.
2. **Sociální sítě** (`#subpanel-owebu-socialni`, `data-group="socialni"`)

## Historie změn na webu (`/o-webu/changelog.html`)

Samostatná podstránka (`EXTRA_PAGES['changelog']` v `scripts/build.py`,
zdroj `content/changelog.html`) s tabulkou „Stav sekcí“ (`{{STAV_SEKCI}}`),
kterou build generuje z tabulky v kořenovém `README.md` → „Stav sekcí“.
Odkaz je na konci stránky O webu (`content/owebu.html`), do patičky se
nevkládá. Datum „Aktualizováno“ je nejnovější datum
„Změna“ ze „Stav sekcí“ (`lastmod: 'auto'`) a stránka je v sitemapě.
Ručně se do ní nezapisuje — zápis běhu = přepsání řádku ve „Stav sekcí“
v `README.md` (viz `CLAUDE.md`) a `python3 scripts/build.py`.

Obecný disclaimer (`div.footer-note`, „Tento web nezastupuje Město
Pečky…") je záměrně mimo skupiny (za poslední `.owebu-group`), aby byl
vidět nezávisle na vybrané záložce.

## Sociální sítě

Sekce „Sociální sítě" (skupina `subpanel-owebu-socialni`, blok
`div.quicklinks`) shrnuje všechny
facebookové/instagramové/YouTube účty zmiňované na webu, u každého počet
sledujících/členů/odběratelů a datum posledního příspěvku/videa (ukazatel
aktivity, ne datum naší kontroly). Aktualizuje se týdně, postup viz
sekce „Detailní postup: sociálních sítí“ níže v tomto README. Stránka
[Volby 2026](../volby/2026/README.md) sociální sítě uskupení nezobrazuje.

Zatím žádná další zvláštní pravidla nad rámec konvence výše. Doplnit sem,
až nějaká vzniknou.

## Známé mezery

- Žádosti dle zákona 106/1999 Sb. a výroční zprávy 2011–2024 (jednotlivé
  žádosti a odpovědi v PDF na starém webu `pecky.as4u.cz`) nejsou vytěžené
  ani promítnuté na web.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy Muse drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-socialni-site-check`

### Kontrola sociálních sítí

#### Postup

0. Nespustil-li tě `DoPecek-update` (ten to už udělal), ulož před
   první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti sekce „Detailní postup: sociální sítě“ v tomto README celý, včetně „Další
   rizika" na konci — metody čtení dat se u Facebooku i Instagramu
   průběžně mění a dokument drží aktuální.
2. Postupuj přesně podle všech kroků tam popsaných. Počet účtů si nepamatuj odjinud — ber ho z aktuálního
   `content/owebu.html`.
3. Datum poslední aktivity je datum skutečného příspěvku/videa, **nikdy
   datum kontroly**. Vyjde-li u mnoha účtů najednou totéž datum (typicky
   dnešní), je to varovný signál chyby čtení — ověř to (viz běh
   19. 9. 2026 v archivu `HISTORIE.md`).
4. Obnov i stránku `/jednani/youtube.html` (zhlédnutí záznamů zastupitelstva
   na YouTube) — krok 4a dokumentu, `python3 jednani/update-youtube.py`.
5. Spusť skill `DoPecek-facebook-monitoring` (Monitoring Facebooku města
   `/o-webu/facebook-monitoring/facebook-mestopecky/`). Výchozí stav repa
   už uložil krok 0, skill ho nespouští znovu; commit dělá uživatel.
   Kandidáty pro jiné sekce jen vypsat do shrnutí. Spustil-li tě
   `DoPecek-update`, tento krok přeskoč — Monitoring Facebooku pouští
   samostatně, ať se nedělá dvakrát.
6. Běh ukonči podle „Závěr běhu“ níže.

#### Poznámka k prostředí

Facebook, Instagram i YouTube potřebují `claude-in-chrome` (skutečné,
přihlášené Chrome s připojeným rozšířením) — `WebFetch` a izolovaný
in-app prohlížeč tam nefungují (přihlašovací stěna, cookie-consent).
Není-li rozšíření připojené nebo nereaguje, kontrolu přeskoč a napiš do
shrnutí, že je potřeba ji spustit ručně z lokální relace s Chrome.
Číslo nebo datum, které se přečíst nepodaří, nech beze změny a nahlas
jako mezeru — nic nedopočítávej.

#### Závěr běhu

Ukonči podle kroků 5–6 dokumentu a `CLAUDE.md` → „Konvence":
`python3 scripts/build.py`, ověření na `/o-webu/`,
přepsaný řádek O webu v tabulce `README.md` → „Stav sekcí"
(datum kontroly vždy, datum změny a „Co naposledy" jen při reálné
změně), a výpis po účtech: kde se změnil počet
(o kolik), kde je nová aktivita, které jsou dlouhodobě neaktivní.
„Beze změny“ je platný výsledek — nikdy nemlčet. Do výpisu přidej vlastní
řádek „Monitoring Facebooku“ (i „zkontrolováno, beze změny“).

Hledání akcí a změn provozu pro Kalendář tenhle skill **nedělá** — má vlastní
skill `DoPecek-nove-akce-check` (postup sekce „Detailní postup: nové akce“ v `kalendar/README.md`)
a vlastní naplánovaný běh. Ve výpisu to jen jednou větou připomeň.

### Detailní postup: sociální sítě

### Kontrola sociálních sítí (Claude in Chrome)

Denní, poloautomatický postup. U všech odkazů v sekci [O webu](README.md) →
„Sociální sítě“ (`content/owebu.html`, druhý blok `div.quicklinks`)
aktualizuje dva údaje:

- **počet sledujících / členů / odběratelů**,
- **datum posledního příspěvku / videa** — datum skutečné aktivity účtu,
  **nikdy datum kontroly**.

Navíc obnoví stránku zhlédnutí záznamů zastupitelstva (krok 4).
Nemá vlastní datový soubor, údaje se zapisují přímo do HTML. Sociální sítě
uskupení z [Voleb 2026](../volby/2026/README.md) se tady neaktualizují.

**Co se tady nedělá:** hledání akcí a změn provozu pro Kalendář. Má ho
samostatný skill `DoPecek-nove-akce-check` (sekce „Detailní postup: nové akce“ v `kalendar/README.md`)
a vlastní naplánovaný úkol. Narazí-li kontrola mimochodem na akci, zapíše ji
podle sekce „Detailní postup: akce z plakátu“ v `kalendar/README.md`, ale nehledá ji.

Podrobnosti dřívějších běhů a změn metod jsou v archivu `HISTORIE.md`
(do 23. 12. 2026) a v `git log`.

#### Prostředí

Facebook, Instagram i YouTube vyžadují `mcp__claude-in-chrome__*` (skutečné
přihlášené Chrome). `WebFetch`, curl ani izolovaný `mcp__Claude_Browser__*`
nefungují (přihlašovací stěna, cookie-consent u YouTube). Není-li rozšíření
připojené, kontrolu přeskočit, nic neměnit a napsat, že je potřeba ji spustit
ručně z lokální relace s Chrome.

Číslo nebo datum, které se nepodaří přečíst, nechat beze změny a nahlásit
jako mezeru. Nic nedopočítávat.

#### Postup

##### 1. Seznam účtů

V `content/owebu.html` je `div.quicklinks` s jedním `<a class="qlink">` na
účet. Projít **všechny, které tam právě jsou** (seznam roste, počet si
nepamatovat). Přehled účtů s dosavadním počtem a datem (jen čte):

```bash
python3 o-webu/socialni-site-prehled.py
```

Účtu bez řádku `url-meta` (datum) doplnit datum stejně jako ostatním.
Skript vynechává interní odkazy (`/o-webu/…`). Odkazy na weby jsou v jiném
bloku (mimo „Sociální sítě“) a netýkají se ho.

##### 2. Přečíst údaje (Chrome)

Číst dávkou `browser_batch`: navigate → wait 4 s → `javascript_tool`.
Po navigaci nechat stránku načíst aspoň 4 s, jinak jsou skripty prázdné.
Jedna dávka max. cca 14 Facebooků nebo 2 Instagramy (u Instagramu se v JS
prochází 4–5 dlaždic); delší dávka vyprší na timeoutu.

| Zdroj | Počet | Datum poslední aktivity |
|---|---|---|
| Facebook stránka | text „sledující (N)“ | `creation_time` (viz níže) |
| Facebook skupina | „N členů“ (jiná metrika, jednotka „členů“) | `creation_time` |
| Instagram | „Sledující (N)“ | `<time datetime>` na detailu příspěvku |
| YouTube kanál `@handle` | „N odběratelů“ | playlist „Zasedání ZM“ |

**Zaokrouhlení:** Facebook od cca 1 000 ukazuje „1 tis.“, „4,5 tis.“. Zapsat
ve stejném tvaru, nedopočítávat přesné číslo.

###### Facebook — počet a datum jedním skriptem

Datum posledního příspěvku je ve `<script>` datech stránky. Bere se
**nejvyšší** hodnota, takže připíchnuté i sdílené starší příspěvky vypadnou
samy:

```js
const s=[...document.querySelectorAll('script')].map(x=>x.textContent).join(' ');
const m=[...s.matchAll(/(?:creation_time|publish_time)\\?"?:\s*(\d{9,13})/g)]
  .map(x=>+x[1]).filter(v=>v>1600000000&&v<1900000000);
({f:(document.body.innerText.match(/[^\n]*(sledující|členů|členové)[^\n]*/g)||[]).slice(0,2),
  t:[...new Set(m)].sort((a,b)=>b-a).slice(0,2).map(v=>new Date(v*1000).toISOString().slice(0,16))})
```

Čas je v UTC (v listopadu +1 h do českého; kolem půlnoci dávat pozor na
posun dne). Vrátí-li pole `t` prázdné (zatím Wok Pečky), datum nechat beze
změny a nahlásit jako mezeru. Záloha: absolutní datum v textu prvního
příspěvku („31. srpna v 18:45“) je přesnější než relativní „4 d“; relativní
čas se snadno splete o den. Při sdíleném příspěvku (dvě jména a dvě data)
platí datum **vlastního** sdílení.

###### Instagram — datum

Mřížka profilu **není chronologická**: 1–3 příspěvky jsou připíchnuté
(i vícedílný příspěvek může zabrat tři dlaždice, pin může být třeba jen na
dlaždici 2) a pin ikona na screenshotu není spolehlivá. Proto **otevřít
aspoň první 4–5 dlaždic a zapsat nejnovější nalezené datum**, ne datum první
dlaždice.

Spolehlivě funguje otevření dlaždice skriptem (čtení `href` je blokované
jako „Base64 encoded data“, samotné `.click()` projde) a čtení prvního
`<time>`:

```js
document.querySelectorAll('main a[href*="/p/"], main a[href*="/reel/"]')[0].click();1
```

Po 2 s čekání:

```js
[...document.querySelectorAll('time')].map(t=>t.getAttribute('datetime')).slice(0,1)
```

Mezi dlaždicemi navigovat znovu na URL profilu (ne `back`, ten se pletl).
Počet: `document.body.innerText.match(/Sledující[^\n]*/)` na profilu.
Údaj `<time>` číst jen z **prvního** elementu. Další mohou patřit jinému
příspěvku (u streetpeopleofpecky druhý `<time>` ukazoval nesouvisející datum).
Je-li relace odhlášená a objeví se přihlašovací stěna, ověřit přihlášení
Chrome, než se použije jiná metoda.

###### YouTube — datum

Záložka „Videa“ neodpovídá skutečné aktivitě (zasedání ZM se nahrávají jako
neveřejná). Datum posledního videa brát z playlistu „Zasedání ZM“
(`https://www.youtube.com/playlist?list=PL1KVT2dbyIKSTFRv7tfDqrfk5gkTSnoyu`):
je seřazený od nejstaršího, nejnovější je poslední položka („Vysíláno před N
dny“), tedy po scrollu na konec stránky. Relativní údaj je přibližný, proto
se zapisuje datum zastupitelstva z Jednání, pokud sedí.

##### 3. Zapsat do `content/owebu.html`

Každý `<a class="qlink">` má dva řádky v `span.url`:

```html
<span class="url"><span class="follower-count">N sledujících</span><span class="url-meta">poslední příspěvek <span data-date="RRRR-MM-DD">D. M. RRRR</span></span></span>
```

- `follower-count`: jen číslo s jednotkou (bez handle, URL a šipky ↗).
  U YouTube „odběratelů“ a „poslední video“, u FB skupiny „členů“.
- `data-date` a viditelné datum: absolutní datum poslední aktivity. Text
  „dnes / včera / před X dny“ dopočítá `relDatum()` v `assets/common.js`.
  Ručně ho nepsat.
- Seznam je seřazený sestupně podle počtu sledujících. Změní-li se pořadí,
  přesunout řádek `<a class="qlink">` (ne po každé kontrole, jen při skutečné
  změně).
- Vyjde-li u mnoha účtů najednou totéž (typicky dnešní) datum, je to
  varovný signál chyby čtení. Ověřit.
- Účty propojených stránek (NAŠE PEČKY, Pečky NEXT, Alena Švejnohová) občas
  zveřejní identický příspěvek najednou. Datum přesto ověřit zvlášť u každého
  účtu a nekopírovat mezi nimi.
- Nový nebo zaniklý účet: doplnit nebo odebrat řádek podle aktuálního stavu
  `content/owebu.html`.

##### 4. Zhlédnutí záznamů zastupitelstva (YouTube)

Stránka `/jednani/youtube.html` je statický snímek. Při každé kontrole:

1. `python3 jednani/update-youtube.py` přečte zhlédnutí všech záznamů ZM
   s YouTube odkazem v `jednani/pecky-jednani.json` a přepíše
   `content/youtube.html` (bez Chrome, jen HTTP). Hlásí-li
   `CHYBA: nelze přečíst zhlédnutí`, ten záznam v grafu chybí → nahlásit jako
   mezeru.
2. Přibylo-li nové jednání ZM s videem, skript ho zařadí sám. Není-li video
   v `pecky-jednani.json`, nejdřív doplnit tam (skill `DoPecek-jednani-check`).
3. Změnila-li se čísla, přepsat `lastmod` záznamu `youtube` v `EXTRA_PAGES`
   ve `scripts/build.py` na dnešní datum a řádek Jednání ve „Stav sekcí“
   (`README.md`). Beze změny čísel se nic nezapisuje.
4. Do hlášení: nový součet, o kolik se změnil, nové záznamy, největší nárůst
   u konkrétního videa.

##### 5. Přegenerovat a ověřit

`python3 scripts/build.py`, pak zkontrolovat `/o-webu/`: u každého odkazu
musí být nové číslo a datum (přesné datum v tooltipu).

##### 6. Záznam a hlášení

- `README.md` → „Stav sekcí“: přepsat řádek O webu (datum kontroly vždy,
  datum změny a „Co naposledy“ jen při reálné změně).
- Zpráva commitu: co se změnilo a proč.
- Hlášení: u kterých účtů se změnil počet (o kolik), kde je nová aktivita,
  které účty jsou dlouhodobě neaktivní, které údaje se nepodařilo přečíst.
  „Beze změny“ je platný výsledek, nemlčet.

#### Bezobslužný běh bez potvrzování

Při naplánovaném běhu nikdo neodklikává povolení. Příkaz, který se nevejde do
povolených tvarů, běh zastaví na dotazu, proto:

- Jeden jednoduchý příkaz na volání Bash: bez předpony `PROMENNA=…;`, bez
  řetězení `;`/`&&`, bez rour do `xargs`/`awk`/`sed`. Cestu do scratchpadu
  psát celou přímo do argumentu.
- Soubory měnit nástrojem Edit/Write, ne skriptem ani heredocem.
- Přidání do indexu: `snapshot.py stage --file <baseline> <soubor> …` se
  seznamem souborů výslovně (seznam z `snapshot.py report` jedním samostatným
  voláním, pak ručně opsat do `stage`).
- Zbloudilé soubory typu `… 2.json` (Finder) nepřesouvat: build je ignoruje
  a do commitu nepatří.
