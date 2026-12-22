---
name: DoPecek-update
description: Spustit týdenní kontrolu všech zdrojů webu pecky.online — projde sekce v režimu „týdně" podle README.md → „Stav sekcí" a pro každou spustí její postup (dílčí skill, pokud existuje, jinak README dané sekce). Použij při požadavku „zkontroluj/aktualizuj web", „spusť týdenní kontrolu" apod.
---

# Týdenní kontrola zdrojů pecky.online

Tenhle skill je jen spouštěč — orchestruje dílčí kontroly, sám žádný
postup neobsahuje. Zdroj pravdy pro to, **které** sekce kontrolovat, je
vždy aktuální tabulka `README.md` → „Stav sekcí", ne seznam natvrdo
zapsaný tady — kdyby si repozitář a tenhle soubor odporovaly, platí
repozitář a nesoulad napiš do shrnutí.

## Postup

### 0. Ulož výchozí stav repa
Před první změnou jakéhokoli souboru spusť jednou za celý běh
`python3 _claude_skills/DoPecek-commit/snapshot.py save --file <scratchpad>/git-baseline.json`
(viz skill `DoPecek-commit`). Dílčí skilly spuštěné odsud ho už
nespouští znovu — přepsaly by výchozí stav uprostřed běhu.

**Průběžný záznam stavu.** Hned po dokončení (nebo přeskočení) každého
kroku v bodě 2 připiš jeden řádek do `<scratchpad>/beh-stav.md` ve
tvaru `<krok> | ok / beze změny / přeskočeno: <důvod> | <dotčené soubory>`.
Soubor založ prázdný hned po kroku 0. Při pádu nebo přerušení běhu z něj
poznáš, co už proběhlo; závěrečné shrnutí (krok 4) se skládá z tohoto
souboru, ne z paměti. Krok, který v souboru chybí, se v shrnutí nesmí
tvářit jako zkontrolovaný.

**Příkazy bez potvrzování.** Naplánovaný běh nikdo neodklikává. Nespouštěj
`python3 -c` ani heredoc; přehledy Kalendáře dává
`python3 scripts/kalendar-prehled.py` a tvar volání určuje
`kalendar/automation-nove-akce.md` → „Bezobslužný běh bez potvrzování“.
Soubory čti a měň nástroji Read, Grep, Edit a Write.

### 1. Načti pravidla
1. `CLAUDE.md` — struktura repa, konvence, poznámky k datům (mj. které
   zdroje jsou bot-chráněné/JS-vykreslované a jak se čtou);
   `TROUBLESHOOTING.md` — provozní pasti prostředí (velké soubory,
   git, dev server) a jejich obejití.
2. `README.md` → tabulka „Stav sekcí"; podrobná historie běhů je v `HISTORIE.md`.
   Tabulku build vykresluje i na stránce Historie změn na webu
   (`/o-webu/changelog.html`, odkaz v patičce) — zapisuje se jen do README. Podrobný zápis běhu patří do `HISTORIE.md`.
3. `sources.json` — poznámky u jednotlivých zdrojů z minulých běhů.

### 2. Projdi sekce v režimu „týdně"
Vezmi **všechny** řádky tabulky „Stav sekcí" s režimem `týdně` (ne
pevný seznam — když se u sekce režim změní, tabulka je zdroj pravdy).
Pro každou takovou sekci:

- **Jednání** → skill `DoPecek-jednani-check` **a navíc**
  `DoPecek-vybory-check` (zápisy finančního a kontrolního výboru —
  jiný zdroj, pecky.cz místo usneseni.cz, běží i když je usneseni.cz
  nedostupné) **a `DoPecek-komise-check`** (zápisy komisí rady
  města a pracovní skupiny — pecky.cz, období 2022–2026). Do shrnutí vlastní
  řádky „Jednání — výbory“ a „Jednání — komise“.
- **Tělocvična** → **nespouštět zvlášť.** Pokrývá ji krok 9 kontroly
  Jednání ve stejném běhu (nad právě staženými zápisy); samostatný
  `DoPecek-telocvicna-check` by práci jen zdvojil. Do shrnutí ale
  Tělocvična vždy patří vlastním řádkem (i „zkontrolováno, beze změny").
  Výjimka: když se kontrola Jednání v tomto běhu nepovedla (zdroj
  nedostupný), Tělocvičnu nahlas jako přeskočenou, nepouštěj ji nad
  starými daty.
- **Pečecké noviny** → skill `DoPecek-noviny-check`
- **Zakázky** → skill `DoPecek-zakazky-check`
- **Smlouvy** → skill `DoPecek-smlouvy-check`
- **O webu** (sociální sítě) → skill `DoPecek-socialni-site-check`
- **Úřední deska** (Monitoring úřední desky, podstránka O webu) → skill
  `DoPecek-uredni-deska-check`. Spouštět **před** krokem Prostory v
  kontrole Jednání, protože záměry pronájmu se berou z `<rok>.txt`. Nemá
  vlastní řádek ve „Stav sekcí“ — zapisuje se do řádku O webu. Do shrnutí
  vlastní řádek „Úřední deska“ (i „zkontrolováno, beze změny“).
- **Monitoring Facebooku** (podstránka O webu) → skill
  `DoPecek-facebook-monitoring`. Stahuje se **při každé kontrole**: chybějící
  měsíce i aktuální (rozběhnutý) měsíc, takže data sahají k dnešnímu datu
  (postup a slučování podle skillu, bod 1). Nepřibyl-li žádný příspěvek
  a počty jsou beze změny, je výsledek „zkontrolováno, beze změny“. Nemá
  vlastní řádek ve „Stav sekcí“ — zapisuje se do řádku O webu, jen když
  přibyly příspěvky nebo se změnily počty. Výchozí stav repa už uložil krok 0 (skill ho
  nespouští znovu) a commit/push dělá uživatel podle kroku 3, ne skill.
  Kandidáty pro jiné sekce jen vypsat do shrnutí. Do shrnutí vlastní řádek
  „Monitoring Facebooku“ (i „beze změny“).
- **jakákoli jiná sekce s režimem `týdně`, pro kterou dílčí skill
  zatím neexistuje** → otevři její `<sekce>/README.md` (dokumentace
  sekce je ve sloupci „Dokumentace" tabulky v `CLAUDE.md` → „Struktura")
  a řiď se postupem, který je přímo tam.

- **Aktuality města** (`https://pecky.cz/default/default/21395_aktuality`)
  → postup (stránkování, promítnutí akcí a Novin) je v `kalendar/automation-nove-akce.md` →
  krok 5b, spouští ho skill `DoPecek-nove-akce-check`. Spusť ho odsud
  (výchozí stav repa už uložil krok 0) a do shrnutí vlastní řádek
  „Aktuality města“ (i „beze změny“).

- **Aktuality Pečeckých služeb** (`https://pececkesluzby.cz/default/default/20654_aktuality`,
  sekce Voda a Kalendář) — zdroj nemá vlastní
  skill, postup je tady. Čte se přes prohlížeč (JS stránka); cookie lištu
  neodsouhlasovat. Zapnout **„Zobrazit archiv"** (jinak jsou vidět jen
  neukončené položky), vybrat typ a „Vyhledat", projít **všechny strany**
  („Další »" je klik bez změny URL, pokračuj, dokud tlačítko existuje;
  hodnoty typů v rozbalovacím seznamu: Havárie `14328`, Odpady `14172`,
  Oznámení `14174`, Zapisování stavů vodoměrů `14329`). Kontrolují se
  **jen čtyři typy — Havárie, Oznámení, Odpady a Zapisování stavů
  vodoměrů**; ostatní (Voda, Nabídka práce, Ostatní) se nečtou. **Oznámení** je smíšený typ: bere se z něj jen to,
  co je odstávka/omezení vody (→ Voda) nebo změna svozu odpadu (→ Kalendář);
  výzvy, upozornění bez termínu a ostatní se nezapisují. Do shrnutí vlastní
  řádek „Aktuality Pečeckých služeb“ (i „beze změny“).
  - **Odstávky a havárie → Voda** (typy Havárie a Oznámení). Každá
    aktualita je jedna událost v `voda/havarie-odstavky-vody.json` (schéma
    v `meta.pole`; `typ` `havarie` u havárie, `planovana`/`odstavka`/`omezeni`
    podle textu; lokalitu a ulice přepsat tak, jak je v textu — nic
    nedoplňovat, co v textu není; neurčená lokalita = prázdné `lokality`).
    **Nejdřív hledat duplicitu** podle data události a lokality/ulice: tatáž
    odstávka bývá už zapsaná z Facebooku města (`zdroje[]` s odkazem na
    příspěvek) — pak jen přidat do `zdroje[]` další položku (`url` = seznam
    aktualit, `publikovano` = den vytvoření aktuality, `popis`), událost
    nezakládat znovu. Nová událost: `id` `RRRR-MM-DD-N`, zařadit
    chronologicky, `zdroje[].url` = `https://pececkesluzby.cz/default/default/20654_aktuality`
    (jednotlivé aktuality nemají vlastní adresu). Pak aktualizovat počty v
    `voda/README.md` (události/zdroje, „do“ datum), spustit
    `python3 scripts/build.py` (graf na `/voda/` se kreslí z tohoto JSON
    a štítek „do d. m.“ si bere z nejnovější události) a přepsat řádek Voda
    ve „Stav sekcí“. Zkontrolovat v prohlížeči, že graf sedí.
  - **Svoz odpadu → Kalendář** (typy Odpady a Oznámení). Typické texty:
    „Mobilní svoz odpadu ve Velkých Chvalovicích proběhne … dne 10. ledna
    2026“; „v úterý 6. 1. 2026 nebude z důvodu mrazu proveden svoz
    bioodpadu, náhradní svoz proběhne 13. 1. 2026“. Podle toho:
    1. **Zrušený nebo přesunutý svoz z harmonogramu** (datum je v
       `kalendar/svoz-odpadu.json` → `types[].dates[]`; typ podle textu:
       komunální sever/jih/sídliště, `bio`, `plast`, `papir`) → **původní
       událost zůstává**, datum se z `dates[]` neodebírá. Do téhož typu se
       přidá `zruseno` (slovník podle data):
       `"zruseno": {"2026-01-06": {"zprava": "<celý text zprávy>", "publikovano": "2026-01-05"}}`.
       Generátor (`build_svoz_events()`) pak názvu přidá předponu
       **„[zrušeno!] “** (zpráva se týká jen části lokalit svozu, např. jen
       Velkých Chvalovic u svozu „sever“ → do záznamu `"upozorneni": true`
       a předpona bude **„⚠️ “**, svoz se tedy nevydává za zrušený celý) a do poznámky události vloží text zprávy (zpráva
       doslovně, bez zkracování; úvodní oslovení a podpis lze vynechat).
       Duplicitu pozná kontrola, jestli datum už v `zruseno` je. Pak
       `python3 kalendar/scripts/update-kalendar.py` (synchronizuje i Google
       Kalendář). Tištěné harmonogramy (`generate-svoz-obrazky.py`) se
       neregenerují — dál odpovídají PDF města.
    2. **Mimořádný / náhradní / mobilní svoz, který v harmonogramu není**
       (náhradní svoz za zrušený, mobilní svoz ve Velkých Chvalovicích,
       svoz nebezpečného nebo velkoobjemového odpadu) → **nová událost** v
       `kalendar/akce.json` podle `DoPecek-kalendar-plakat` (kategorie
       `akce`, pořadatel `pececke-sluzby`, místo tak, jak je v textu;
       `evidence[0]` = odkaz na seznam aktualit; text zprávy do `note`).
       Před založením prohledat `akce.json` a `udalosti.json` na stejné
       datum a téma, ať se nezaloží duplicita. Náhradní svoz v případě 1
       patří sem, ne do `dates[]`. **Náhradní svoz za zrušený
       pravidelný svoz** dostane výchozí čas svozu (`time` 04:00, `time_end`
       06:00 jako v `svoz-odpadu.json` → `meta`) a v `description` poznámku, že
       jde o obvyklý čas; mobilní a jiné mimořádné svozy bez uvedeného času
       zůstávají celodenní.
    3. **Cokoli, co se do těchto dvou případů nevejde** (změna pravidel,
       jiný sběrný dvůr, změna doby svozu) nezapisovat — nahlásit v
       shrnutí k rozhodnutí. Čas svozu (04:00–06:00) harmonogram neuvádí,
       zadal ho uživatel; změnu času v aktualitě neodhadovat, jen nahlásit.

  - **Zapisování stavů vodoměrů → Kalendář** (typ Zapisování stavů
    vodoměrů). Aktualita oznamuje období, kdy zaměstnanci obcházejí
    odběratele. Zapsat **jednu událost s rozsahem dat** do
    `kalendar/akce.json` podle `DoPecek-kalendar-plakat`: `date` = první
    den, `date_end` = poslední den celkového období (u více lokalit s
    různými termíny se bere od nejdřívějšího začátku do nejpozdějšího
    konce; dílčí termíny lokalit zůstanou jen v textu poznámky), `category`
    `akce`, pořadatel `pececke-sluzby`, název „Zapisování stavů vodoměrů“,
    místo podle textu, `evidence[0]` = odkaz na seznam aktualit.
    **Do `note` vložit původní text zprávy doslovně** (celý, i s pokyny pro
    odběratele a jmény zapisovatelů). Příklad: „Voda se zapisuje v Pečkách
    od 19. září do 30. září 2026 a ve Velkých Chvalovicích 26.–27. září
    2026 …“ → událost 19. 9. až 30. 9. 2026, v poznámce celý text. Před
    založením prohledat `akce.json` na stejné období (duplicita) — existuje-li,
    jen doplnit doklad. Po zápisu `python3 kalendar/scripts/update-kalendar.py`
    (synchronizuje i Google Kalendář). Zpráva bez konkrétních dat se
    nezapisuje, jen nahlásí.

Nevymýšlej vlastní postup a neodhaduj chybějící údaje. Sekci, u níž je
zdroj nedostupný nebo postup selže, přeskoč a napiš to do shrnutí.

**Cloudflare/captcha:** narazíš-li u kteréhokoli zdroje na captchu nebo
jinou výzvu k ověření, ten krok okamžitě ukonči — nezkoušej to
opakovaně — a do shrnutí napiš, že je potřeba ho spustit ručně z chatu.

**Úbytek záznamů ve zdroji (platí pro všechny sekce).** Před přepsáním
čísel nebo záznamů na webu porovnej počet ve zdroji s tím, co web nebo
tabulka „Stav sekcí" uvádí z minulého běhu (Smlouvy, Zakázky, počet
jednání a usnesení, dokumenty úřední desky, příspěvky Monitoringu).
Je-li ve zdroji **méně** záznamů než dřív, tak:
1. nepřepisuj čísla, nemaž ani neupravuj existující záznamy na webu;
2. nové záznamy ze stejného dotazu klidně přidej, ale souhrnná čísla
   nech beze změny;
3. do `beh-stav.md` zapiš `přeskočeno: úbytek ve zdroji (bylo N, je M)`
   a v shrnutí to vypiš jako samostatnou položku k rozhodnutí
   („Úbytek: <sekce>, bylo N → je M, nepřepsáno“).
Čísla se přepíšou až po rozhodnutí uživatele. Postup u jednotlivých
sekcí (např. `smlouvy/README.md` → „Pozor na úbytek") tím není dotčen,
tohle pravidlo je jen společná pojistka pro případ, že dílčí postup
úbytek nezmiňuje.

### 3. Ulož
Závěrečné kroky (přegenerování webu přes `python3 scripts/build.py`,
přepsání tabulky „Stav sekcí", záznam v `HISTORIE.md`, `sources.json`) se řídí
`CLAUDE.md` → „Konvence". Nic z toho tady neopisuju — přečti si to tam
a proveď to u každé dotčené sekce zvlášť.

**Kontrola před uložením.** Po posledním kroku spusť
`python3 scripts/build.py` (validuje HTML/JS a přegeneruje stránky) a
`node lide/validate.mjs`. Když kterýkoli příkaz skončí chybou, běh
**není úspěšný**: do shrnutí vlož poslední řádky chybového výpisu a
označ, které dotčené soubory jsou kvůli tomu nedokončené. Chybu neobcházej
ani nepřepisuj data jen proto, aby prošla validace. Závěrečné shrnutí
začni řádkem „Build: OK“ nebo „Build: CHYBA“.

**Nepublikuj.** Repozitář má remote, ale commit a push dělá uživatel
ručně (viz `CLAUDE.md` → „Git / GitHub") — tenhle skill jen ukládá
soubory na disk. Požádá-li o commit/push, použij skill
`DoPecek-commit` (commitne jen změny tohoto běhu, bez cizí
rozpracované práce).

### 4. Napiš shrnutí
Česky a stručně, sekci po sekci: co se změnilo, co bylo beze změny, co
se přeskočilo a proč — „zkontrolováno, beze změny" je platný výsledek,
nikdy se nemlčí (viz `CLAUDE.md` → Konvence, „Každý běh kontroly končí
výpisem…"). Zvlášť vypíchni cokoli, co si žádá lidské rozhodnutí:
nevysvětlený úbytek záznamů ve zdroji, rozpor mezi zdrojem a webem,
nebo postup v repozitáři, který už neodpovídá skutečnosti — takovou věc
raději nahlas, než abys ji tiše obešel nebo přepsal.
