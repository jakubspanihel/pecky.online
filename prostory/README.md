# Instrukce k sekci: Prostory (`/prostory/`)

Referenční dokument pro práci na sekci Prostory (`content/prostory.html`).
Doplňuje obecné instrukce projektu (`CLAUDE.md`) — tohle je detail jen pro
tuhle jednu sekci.

## Účel sekce
Přehled **nebytových prostor**, které město Pečky pronajímá nebo půjčuje
(ordinace ve zdravotním středisku, Dům služeb, prodejny, ochoz vodárenské
věže, kanceláře). U každého prostoru: záměr pronájmu → smlouva → dodatek →
ukončení, vždy s odkazem na usnesení rady v `/jednani/`.

Mimo rozsah: byty, pozemky (sekce Pozemky), místa v garážích, jednorázové
půjčení sálů a Parkhaly.

## Datový tok
- `prostory/prostory.json` — **ručně vedený** seznam prostorů. Každá událost
  je odkaz na usnesení (`n`, např. `UR-304-34/26`) a/nebo na dokument úřední
  desky (`deska`: číslo dokumentu z `o-webu/uredni-deska-monitoring/<rok>.txt`,
  např. `382845`, nebo `as4u:<id>` pro starý web) + ručně přepsaná poznámka
  `pozn` s ověřenými čísly (nájemné, doba, plocha). Datum a odkaz na jednání
  se dopočítají z `jednani/pecky-jednani.json`, datum vyvěšení a sejmutí a
  odkaz na detail z `<rok>.txt`. Záměr schválený radou a vyvěšený na desce je
  jedna událost s `n` i `deska`; starší záměr bez usnesení má jen `deska`.
  Generátor selže, pokud `n` nebo `deska` neexistuje, a vypíše POZOR, když se
  datum vyvěšení liší od usnesení o víc než 21 dní.
- Fulltext příloh desky (`o-webu/uredni-deska-monitoring/Text/`) je jen lokální
  (v `.gitignore`) — z něj se čísla přepisují ručně, generátor ho nečte.
- **Nadcházející jednání (`na_programu`, od 10. 10. 2026).** Ví-li se z
  Pozvánky, že se na budoucím jednání bude projednávat prostor, zapíše se do
  jeho záznamu `"na_programu": [{"jednani": "rada-RRRR-MM-DD", "bod": N,
  "co": "uzavření smlouvy o pronájmu"}]` (`bod` musí existovat v `agenda`
  jednání). Generátor z toho vykreslí banner „Na programu RM N/RRRR“ (datum,
  čas a místo z jednání, chip „za N dní“), štítek „na programu“ v řádku
  prostoru a řádek v jeho historii. Jednání, ke kterému prostor patří, ale
  ještě nemá zápis ani usnesení; jakmile je dostane, `na_programu` se
  přestane zobrazovat (generátor to vypíše jako POZOR) a bod se přepíše na
  skutečnou událost v `events`. Prostor, ke kterému zatím není žádné usnesení
  (např. vinotéka v Domě služeb), může mít `events: []` — pak musí mít
  `na_programu`. Pozvánka není rozhodnutí: v textu se nikdy netvrdí výsledek.
- `prostory/update-prostory.py` — přegeneruje část `content/prostory.html`
  mezi `<!-- PROSTORY:START -->` a `<!-- PROSTORY:END -->` (banner právě
  vyhlášeného záměru, souhrn, přehledová tabulka, historie po prostorech).
  Selže, pokud usnesení `n` v datech jednání neexistuje.
- Poté vždy `python3 scripts/build.py`.

```
python3 prostory/update-prostory.py
python3 scripts/build.py
```

## Pravidla
- **Jména fyzických osob se neuvádějí** (v usneseních jsou začerněná, i když
  se občas objeví v názvu bodu nebo textu). Uvádět jen firmy, spolky,
  organizace; u fyzické osoby jen roli („lékař“, „fyzická osoba“).
- Stav prostoru (`stav`) se určuje z **posledního usnesení** — `zamer`
  (nabídky se ještě přijímají; vyplnit `uzaverka`, případně `uzaverka_cas`
  a `nabidka`), `pronajato`, `vypujceno`, `volne` (záměr bez smlouvy),
  `ukonceno`, `neznamy` (záměr z desky bez navazujícího usnesení či smlouvy). Nejasnosti (např. usnesení neuvádí, o jaký prostor jde)
  patří do `poznamka_stav`, ne do domněnky.
- Banner se po termínu `uzaverka` nevykreslí až při dalším běhu generátoru;
  po týdenní kontrole Jednání proto skript pouštět vždy.

## Postup při nové kontrole
0. Projít i **program nadcházejících jednání** (rady i zastupitelstva, i když
   mají zatím jen Pozvánku) stejnými hledanými výrazy v názvech bodů a
   zapsat je do `na_programu` (viz „Datový tok“). Bod, který už má
   usnesení, patří do `events`, ne do `na_programu`.
1. Po aktualizaci Jednání projít nová usnesení rady hledáním: „prostor
   sloužící podnikání“, „prostoru sloužícího“ (jiný pád), „nájmu prostoru“,
   „nebytov“, „výpůjčk“, „ochoz vodárenské věže“, „záměr na pronájem“,
   případně i „Dům služeb“ a „zdravotní středisko“ (ne pozemky ani byty).
   Názvy bodů se skloňují, proto hledat kmen, ne celou frázi.
2. Nová událost → přidat do `events` stávajícího prostoru, nový prostor →
   nový záznam; přehodit `stav` / `stav_text` / `podminky`.
3. Spustit generátor a build, zapsat řádek do `README.md` → „Stav sekcí“.

## Úřední deska
Od 6. 10. 2026 jsou v přehledu záměry z úřední desky 2015–2026
(`vyhlašované záměry města`, výběr podle názvu). Vynecháno: pronájem budovy
ZUŠ čp. 700 (celá škola, 2015 a 2017), pozemky, byty, prodej majetku.
Hraniční objekty (hasičská zbrojnice ve Velkých Chvalovicích, chata u
Benešáku) jsou zařazeny. Při týdenní kontrole se nový záměr hledá v
`<rok>.txt` podle názvu („záměr“ + pronájem/výpůjčka) a připojí k usnesení
rady.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy PečkyBota drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-prostory-check`

### Kontrola sekce Prostory

#### Kdy ho spouštět

- V týdenní kontrole **až po** kontrole Jednání (`DoPecek-jednani-check`),
  protože vychází z nově stažených usnesení v `jednani/pecky-jednani.json`.
  Banner s uzávěrkou záměru se navíc vykresluje jen při běhu generátoru,
  proto ho pouštět i bez nových usnesení.
- Samostatně na požadavek uživatele.

#### Postup

0. Ulož před první změnou výchozí stav repa: `python3
   _claude_skills/DoPecek-commit/snapshot.py save --file
   <scratchpad>/git-baseline.json` (viz skill `DoPecek-commit`).
1. Přečti celé `prostory/README.md` — hlavně „Pravidla“ (bez jmen
   fyzických osob, určování `stav`) a „Postup při nové kontrole“.
2. Rozsah: usnesení rady od data v řádku Prostory v tabulce
   `README.md` → „Stav sekcí“; úřední deska podle sekce „Úřední deska“
   v `prostory/README.md`.
2b. Projdi i program nadcházejících jednání (i jen s Pozvánkou) a body
   k prostorům zapiš do `na_programu` — viz `prostory/README.md` → „Datový tok“.
3. Postupuj přesně podle kroků v `prostory/README.md`, tj. úprava
   `prostory/prostory.json`, pak `python3 prostory/update-prostory.py`
   a `python3 scripts/build.py`.
4. Běh ukonči podle „Závěr běhu“ níže.

#### Závěr běhu

Podle `CLAUDE.md` → „Konvence“: přepiš řádek Prostory v tabulce
`README.md` → „Stav sekcí“ (datum kontroly vždy, změna a „Co naposledy“
jen při reálné změně) a vypiš změny po souborech. Nenajde-li se nic,
napiš přímo „Prostory: zkontrolováno, beze změny“ (generátor i build se
přesto pustí kvůli bannerům). Commit viz `DoPecek-commit`.
