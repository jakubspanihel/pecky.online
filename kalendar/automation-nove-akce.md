# Hledání nových akcí a změn provozu na sociálních sítích (Claude in Chrome)

Samostatná rutina, která projde **všechny** účty ze seznamu Sociální sítě
v [O webu](../o-webu/README.md) (`content/owebu.html`, blok
`#subpanel-owebu-socialni`) a hledá v nich budoucí akce pro Kalendář a
změny běžného provozu. Odděleně od kontroly počtů a dat poslední aktivity
(`o-webu/automation-socialni-site.md`) — ta je rychlá a mechanická, tahle
je pomalá a čtená obsahově, proto každá běží vlastním naplánovaným úkolem
s vlastním časem a kontextem.

Spouští ji skill `DoPecek-nove-akce-check`. Samotný zápis nalezených akcí
řídí `kalendar/automation-plakat-akce.md` (skill `DoPecek-kalendar-plakat`) —
tady je jen sběr kandidátů a evidence průchodu.

## Kdy spustit

Denně, po kontrole počtů sledujících (ta běží v 9:00; Chrome je jen jeden,
oba běhy se nesmí překrývat). Běh není hotový, dokud nejsou projité všechny
účty — viz „Úplnost běhu“ níže. Není-li Chrome (`claude-in-chrome`)
připojené, běh přeskoč, nic neměň a napiš, že je potřeba ho spustit ručně
z lokální relace s Chrome.

## Postup

### 0. Výchozí stav a seznam účtů

1. Nespustil-li tě jiný skill, ulož výchozí stav repa:
   `python3 .claude/skills/DoPecek-commit/snapshot.py save --file <scratchpad>/git-baseline.json`.
2. Přečti `kalendar/automation-plakat-akce.md` (krok „Pořadí zdrojů“ a
   krok 1b) a `kalendar/README.md` → „Kulturní a společenské akce — aktivní“.
3. **Seznam účtů ber vždy z aktuálního `content/owebu.html`** (odkazy
   `a.qlink` v bloku `#subpanel-owebu-socialni`), ne z paměti. Řádek,
   který není sociální sítí (rezervační systém FitPečky), přeskoč a ve
   výpisu uveď. Duplicitní odkazy (stejné URL dvakrát) projdi jednou.
4. **Stavový soubor `kalendar/nove-akce-stav.json`** je zdroj pravdy o tom,
   co kdy bylo přečteno. Pro každý účet a zdroj (události, příspěvky,
   fotky) drží datum poslední kontroly a u fotek značku první dlaždice
   (`photo_marker`). Účty z `content/owebu.html`, které v něm chybí,
   přidej s `tier: "tyden"` a výchozími `null`. Příspěvky a fotky se čtou jen
   od data poslední kontroly daného zdroje (u `null` posledních 6 měsíců).
5. **Pořadí práce:** vyber zdroje po lhůtě (`tiers_dny`: denně = 1 den,
   3dny = 3, tyden = 7; `null` = nejdřív), seřaď je od nejstarší kontroly
   a projdi je v tomto pořadí. Neúplný běh tak další den automaticky
   pokračuje u nejstarších, nic se neztrácí.
6. **Zjištění změn místo čtení všeho:** Události ověřuj u všech účtů s
   událostmi při každém běhu (jedno volání skriptu na účet). Fotky otevři
   vizuálně jen tehdy, když se první dlaždice na `/photos` liší od
   `photo_marker`, jinak jen obnov datum. Datum kontroly a značku zapiš do
   stavového souboru hned po přečtení zdroje (Edit), ne až na konci běhu.
7. **Jeden naplánovaný úkol:** rutina běží jako jediný denní úkol, rozdělení
   do více úkolů se nepoužívá (Chrome je jen jeden).

### 1. Průchod účtu — Facebook stránka

Čtení dělej dávkou `browser_batch` po 6–8 účtech (navigate + wait 4 s +
`javascript_tool`), jeden účet = jeden blok. Pro každý účet tři zdroje:

**a) Události** — `<profil>/events`, sekce „Nadcházející“ (u profilů
s `profile.php?id=` použij `…&sk=events`). **Adresy tvaru `facebook.com/p/<název>-<id>/…`
přesměrují na obecný přehled událostí Facebooku — u nich vždy použij
`facebook.com/profile.php?id=<id>&sk=events`** (výstup začínající „Hlavní
stránka | Vaše události | Kategorie…“ není událostmi stránky). Skript vypíše text od slova
„Události“:

```js
const t=document.body.innerText;const j=t.indexOf('Události');
t.slice(j,j+600).replace(/\n+/g,' | ')
```

Je-li první nadpis „Uplynulé“ (bez „Nadcházející“), žádná budoucí událost
není. Prázdný výstup nebo jen navigace (typicky u Pečeckých služeb, ZŠ
Pečky, AFK) **není „žádná událost“** — zopakuj načtení (delší wait, nebo
`get_page_text`); nepodaří-li se, účet jde do mezer.

**b) Příspěvky od poslední kontroly** — otevři profil a přečti texty
příspěvků novějších než datum poslední kontroly (`get_page_text`, případně
rozkliknout „Zobrazit více“). Hledej konkrétní datum nebo čas v budoucnu,
plakát, pozvánku, výzvu k přihlášení, zmínku „zveme vás“. Čas příspěvku
dává `creation_time` (viz `o-webu/automation-socialni-site.md`, krok 2b).

Zároveň hledej **zrušení a změny** už zapsaných akcí (*zrušeno, ruší se,
odloženo, přesunuto, změna termínu/času/místa, nekoná se, z důvodu nemoci*)
a porovnej je s akcemi v `kalendar/akce.json` — zapisuje se podle kroku 5a.

**c) Fotky** — `<profil>/photos` (u skupin `groups/<id>/media`). Plakáty a
pozvánky bývají jen obrázek bez textu. Čtou se fotky přidané od data
poslední kontroly, nejnovější první; **plakát se čte vizuálně**
(`screenshot` + `zoom`), ne z textu. Na plakátu hledej i **nápis o zrušení či změně**
(„ZRUŠENO“, „odloženo“, přeškrtnutý termín) — oznámení bývá jen obrázek
bez textu, a to i u příspěvků. Dlaždice bez změny od poslední kontroly
nečti znovu. Při prvním průchodu účtu nebo po vynechané kontrole delší než
týden čti archiv fotek od nejnovější do data poslední kontroly (u nového
účtu aspoň 6 měsíců).

### 2. Průchod účtu — Facebook skupina

Skupiny nemají Události ve stejném tvaru: projdi příspěvky od poslední
kontroly (`get_page_text`) a `groups/<id>/media`. Události skupiny najdeš
na `groups/<id>/events`.

### 3. Průchod účtu — Instagram

Příspěvky otevři jako při zjišťování data (krok 2b v
`o-webu/automation-socialni-site.md`) — skriptem, který klikne na první
5–6 dlaždic a přečte `<time datetime>`. **Rozšiř skript o čtení obsahu**:
vedle `datetime` vrať i popisek (`h1`, případně `div[role=dialog] span`
s textem) a u příspěvků novějších než datum poslední kontroly otevři
plakát vizuálně. Mřížka není chronologická (připíchnuté příspěvky), proto
rozhoduje datum, ne pozice dlaždice.

### 4. Co je akce a co ne

Do Kalendáře patří budoucí akce s konkrétním dnem (nebo obdobím) a místem
v Pečkách či okolí, na které se může přijít. Vynech: prodejní nabídky,
jídelní lístky, výsledky zápasů, vzpomínky na proběhlé akce, obecné
„zvu vás“ bez data. Co přesně a jak se zapisuje, určuje
`kalendar/automation-plakat-akce.md`. Před zápisem vždy ověř, že akce už
v `kalendar/akce.json` není (shoda podle dne + času + místa/pořadatele —
viz `CLAUDE.md` → „Konvence“ → „Jedna akce = jeden záznam“); existující
akci jen doplň o doklad (`evidence`).

### 5. Změny provozu

U **každého** účtu hledej i příspěvky, které mění běžný provoz zdrojů
generovaných Kalendářem z pravidel: *zavřeno, uzavřen, mimořádná nebo
změněná otevírací doba, posunutý/náhradní/zrušený svoz, odložená zkouška
sirén, výpadek, uzavírka*. Bývají kolem státních svátků a prázdnin. Zvlášť
pozorně projdi **Pečecké služby** (`facebook.com/pececkesluzby`) a **Město
Pečky**. Zápis:

- sběrný dvůr, zkouška sirén, další provozní doby → `exceptions[]`
  v `kalendar/sberny-dvur.json` / `zkouska-siren.json` (termín zůstane,
  název dostane „[zavřeno]“; schéma viz `kalendar/README.md` → „Provozní
  doba: Sběrný dvůr“), doklad = odkaz na příspěvek v `url`;
- svoz odpadu → `exceptions[]` u typu svozu v `kalendar/svoz-odpadu.json`
  (název „[zrušeno!]“); mimořádný/náhradní svoz jako samostatná akce podle
  `kalendar/README.md`;
- pak `python3 kalendar/scripts/update-kalendar.py` (Google sync dělá sám).

### 5a. Zrušené a změněné akce

U **každého** účtu hledej i příspěvky, které **zrušují nebo mění akci**,
jež už je v `kalendar/akce.json` (*zrušeno, ruší se, odloženo, přesunuto,
změna termínu/místa*). Akci najdi podle dne + pořadatele/místa (stejně jako
při duplicitách). Příspěvek musí akci výslovně zrušit — zrušení se
z nepřítomnosti na plakátu odvodit nedá.

- **Zrušení** → před `title` přidej prefix **`[ZRUŠENO!] `** (přesně takto,
  jednotně u všech akcí), do `note` stručně, co pořadatel oznámil
  a proč (datum příspěvku, důvod, bez „my“) a nový doklad
  (`kind: "prispevek"`, `url` přímo na příspěvek, `published`, `retrieved`)
  přidej na **konec** `evidence` (`evidence[0]` zůstává původní).
  Akce se nemaže. Je-li zrušená akce z řady (kurz, týdenní konání),
  zrušit jen dotčený termín, ne celou řadu.
- **Změna času/místa/termínu** → uprav údaje v záznamu, starý údaj zmiň
  v `note`, doklad přidej do `evidence` (pravidlo „aktuální údaje z novějšího
  zdroje“ viz `CLAUDE.md` → „Konvence“).
- Zápis, `update-kalendar.py` (Google sync dělá sám) a `build.py` jako
  v kroku 6. Změny **provádět rovnou**, neptat se; vyjmenovat je až
  ve výpisu na konci běhu (u každé akce: co, kdy, odkaz na příspěvek).
- **Příspěvek bez data akce** („dnešní představení se ruší“): akci urči
  podle pořadatele a dne příspěvku — kandidát je jediná akce téhož
  pořadatele v nejbližších dnech (u „dnes“/„zítra“ v ten den). Je-li
  kandidátů víc nebo žádný, nezapisuj a nahlas.
- Nejasné případy (příspěvek nejde přiřadit k jedné akci, rozpor mezi
  zdroji) nezapisovat, nahlásit ve výpisu.

### 5b. Aktuality města (pecky.cz)

Zdroj mimo sociální sítě, ale čte se ve stejném běhu a stejným Chrome:
`https://pecky.cz/default/default/21395_aktuality`.

1. **Průchod.** Přes claude-in-chrome projdi **všechny strany
   stránkování** („Další »“ je klik, URL se nemění, po kliknutí chvíli
   počkat a znovu `get_page_text`; pokračuj, dokud tlačítko „Další »“
   existuje; „Zobrazit archiv“ je volitelný filtr, běžně stačí výchozí
   výpis). Každá položka má typ (Kalendář akcí, Odstávky a poruchy,
   Pečecké služby, Zpravodaj, Ztráty a nálezy…).
2. **Promítnutí.** Porovnej s webem a promítni jen to, co věcně patří do
   některé sekce: akce → Kalendář (podle kroku 4 a
   `kalendar/automation-plakat-akce.md`, skill `DoPecek-kalendar-plakat`),
   nové číslo zpravodaje → Pečecké noviny. Odstávky, ztráty a nálezy web nevede — jen je zmiň ve
   výpisu.
3. **Duplicity.** Akce z Aktualit jsou často už zapsané z jiného zdroje —
   jen doplň doklad (`evidence`), nezakládej duplicitu.
4. Do výpisu vlastní řádek „Aktuality města“ (i „zkontrolováno, beze
   změny“).

### 5c. Místní skupina ČKA Pečky

Zdroj mimo sociální sítě, čte se ve stejném běhu:
`https://www.krestanskaakademie.cz/pecky/` (id `cka-pecky` v `sources.json`).
Stránka obsahuje oddíl „Program <rok>“ s přednáškami a koncerty České
křesťanské akademie v Kulturním středisku Pečky (nejnovější nahoře).

1. **Průchod.** Přečti oddíl s aktuálním rokem (`get_page_text`), porovnej
   každý řádek (datum, čas, název, přednášející, místo) s `kalendar/akce.json`.
2. **Zápis.** Chybějící akce přidej jako `akce-RRRR-MM-DD-cka-…`, pořadatel
   `kulturni-stredisko-pecky`, název „ČKA – přednáška: …“ (koncert „ČKA – …“),
   místo „Přednáškový sál Kulturního domu Pečky“ / „Velký sál Kulturního domu
   Pečky“; u existujících jen doplň doklad `cka-pecky`. Konkrétnější doklad
   (plakát KD, Pečecké noviny) má při rozporu v termínu přednost; rozpor
   zapiš do `note`.
3. Do výpisu vlastní řádek „ČKA Pečky“ (i „zkontrolováno, beze změny“).

### 6. Zápis, build a kontrola

1. Nalezené akce zapiš podle `kalendar/automation-plakat-akce.md`
   (`akce.json` upravuj nástrojem Edit, ne skriptem), pak
   `python3 kalendar/scripts/update-kalendar.py` a `python3 scripts/build.py`.
2. Řádek Kalendář ve „Stav sekcí“ (`README.md`) přepiš jen při reálné
   změně obsahu (datum kontroly vždy); záznam „Nové akce ze sociálních
   sítí“ přidej nahoru `HISTORIE.md` **vždy**, i když nic nového nebylo
   (je to zároveň evidence data poslední kontroly pro příští běh).
3. Commit jen vlastních změn (`DoPecek-commit`) a push podle `CLAUDE.md`
   → „Git / GitHub“. Nezměnilo-li se nic v repu, necommituj; záznam do
   `HISTORIE.md` ale změnou je, takže se commituje.

## Bezobslužný běh bez potvrzování

Při naplánovaném běhu nikdo neodklikává povolení. Příkaz, který se nevejde do
povolených tvarů, zastaví běh na dotazu. Platí i pro kroky z
`automation-plakat-akce.md` a z `README.md` → „Rezervace sportovní haly“.

- **Žádný jednorázový kód:** nespouštět `python3 -c`, `python3 -I -c`,
  heredoc ani skript napsaný do scratchpadu. Přehledy dává
  `scripts/kalendar-prehled.py` (jen čte):

  | K čemu | Příkaz |
  |---|---|
  | budoucí akce (bez kurzů) | `python3 scripts/kalendar-prehled.py akce` |
  | akce v určité dny, celé záznamy | `python3 scripts/kalendar-prehled.py akce --den 2026-11-29 2026-12-02 --detail` |
  | hledání duplicity | `python3 scripts/kalendar-prehled.py akce --hledat "betlémy" --kurzy` |
  | účty × stavový soubor, zdroje po lhůtě | `python3 scripts/kalendar-prehled.py ucty` |
  | rezervace haly v souboru | `python3 scripts/kalendar-prehled.py hala --od 2026-11-23` |
  | otisky rezervací | `python3 scripts/kalendar-prehled.py hala --od 2026-11-23 --hash` |

- **Otisk rezervace** v prohlížeči se počítá nad stejným řetězcem
  `MMDD HHMM-HHMM název P|N` (název už bez jmen osob):
  `const h=s=>{let v=5381;for(const c of s)v=(v*33+c.charCodeAt(0))&0xffffff;return v.toString(36)}`
- **Tvar volání:** jeden příkaz na volání Bash z kořene repa, přesně
  `python3 scripts/…`, bez `cd`, předpony `PROMENNA=…`, `;`, `&&` a rour.
- **Čtení a hledání v souborech** nástroji Read a Grep, úpravy Edit a Write.
- **Chybí-li ve skriptu potřebný pohled**, použít Read/Grep. Doplnění skriptu
  jen navrhnout ve výpisu; během bezobslužného běhu ho neupravovat. Do skriptu
  nikdy nepatří zápis, spouštění programů, síť ani cesta zadaná argumentem.
- **Commit:** jen `snapshot.py report`, `stage` a `replace` (skill
  `DoPecek-commit`, část „Bezobslužný běh“), žádný vlastní stagovací skript.

## Úplnost běhu (povinné)

Běh je **úplný**, když ve stavovém souboru nemá žádný zdroj datum kontroly
starší než lhůta jeho `tier` (události, příspěvky, fotky; u Instagramu a
skupin ty, které se na dané síti dají otevřít). Fotky bez změny
`photo_marker` se počítají jako zkontrolované. Jinak:

- **běh se opakuje, dokud není úplný:** po neúplném průchodu se hned spustí
  další průchod od nejstarších zdrojů ve stavovém souboru (v téže relaci,
  nestihne-li se to, dalším spuštěním úkolu) a tak dokola, dokud nemá žádný
  zdroj kontrolu po lhůtě. Teprve úplný běh se označí jako úplný. Zdroj, který
  se opakovaně nepodaří načíst (prázdný výstup po zopakování), se zapíše jako
  mezera a opakování kvůli němu nepokračuje donekonečna;
- ve výpisu i v záznamu `HISTORIE.md` napiš **„NEÚPLNÉ“**, kolik zdrojů
  je po lhůtě a které účty nebo záložky to jsou (příští běh začne od
  nejstarších ze stavového souboru, ne od textu v `HISTORIE.md`);
- nehlas „NEÚPLNÉ“ kvůli zdrojům, které lhůtu ještě nepřekročily;
- nikdy nepiš „nové akce: žádné nalezeny“ bez dodatku „(projito N z M)“;
- účet, jehož záložku se nepodařilo načíst, je mezera, ne „nic nenalezeno“.

## Výpis na konci běhu

Podle `CLAUDE.md` → „Konvence“: u každého dotčeného souboru jednou větou,
co a proč se změnilo; „zkontrolováno, beze změny“ tam, kde se nic nenašlo.
Dále:

1. **Projito N z M účtů** (a které chybí), z toho s projitými Událostmi /
   příspěvky / fotkami.
2. **Nové akce pro Kalendář:** název, datum, pořadatel a co se s nimi stalo
   (nová / doplněný doklad k existující / vynechána a proč) — nebo
   výslovně „žádné nalezeny (projito N z M)“.
3. **Změny provozu:** např. „sběrný dvůr zavřen 28. 10.“ — nebo výslovně
   „žádné nalezeny“.
4. **Aktuality města:** samostatný řádek (počet projitých stran, co se
   promítlo kam) — nebo „zkontrolováno, beze změny“.
5. Mezery: účty a záložky, které se nepodařilo přečíst.
