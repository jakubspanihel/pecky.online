# Na oběd — Denní menu v Pečkách (`/naobed/`)

Stránka s posledním denním menu vybraných pečeckých restaurací. Restaurace
zveřejňují menu na Facebooku jako fotografii jídelního lístku; stránka
zobrazuje poslední stažený snímek u každé z nich.

## Soubory

| Soubor | Účel |
|---|---|
| `content/naobed.html` | tělo stránky (horizontálně posuvné karty stejné výšky, vykreslené JS z JSON níže) |
| `naobed/restaurace.json` | seznam restaurací na stránce: `id` (= `id` v `lide/organizations.json`), název, adresa, telefon, Facebook, web |
| `naobed/menu.json` | index: pro každé `id` datum posledního menu (`date`), `checked` (den kontroly), případně `notice` |
| `naobed/data/<id>/RRRR-MM.json` | archiv přepisů jednoho měsíce: `schema`, `restaurace`, pole `dny` se záznamy dnů (viz níže) |
| `naobed/data/skolni-jidelna-pecky/RRRR-MM.json` | archiv jídelníčku školní jídelny (`schema`, `restaurace`, `zdroj`, pole `dny` s `date`, `polevka`, `jidla`); den se přidá při každém stažení a nemaže se |
| `naobed/scripts/zapis-menu.py` | zapíše záznam dne do `data/` a aktualizuje `menu.json` (volá ho rutina Na oběd) |

Přidání restaurace: záznam do `lide/organizations.json` (+ zdroj do
`lide/sources.json`), řádek do `naobed/restaurace.json`, pak rutina podle postupu níže.

## Záznam dne

Jeden den v `dny` (a soubor pro `zapis-menu.py`):

```json
{
  "date": "2026-10-23",
  "checked": "2026-10-26",
  "polevky": [{"nazev": "Česnečka", "objem": "0,33 l", "cena": 39}],
  "menu": {"nazev": "Plněné bramborové knedlíky uzeným masem, zelí", "cena": 139},
  "jidla": [{"nazev": "Smažený vepřový řízek, bramborový salát", "gramaz": "150 g", "cena": 139}],
  "ostatni": [{"nazev": "Okurkový salát", "gramaz": "150 g", "cena": 45}],
  "poznamka": "Na pondělí: Segedínský guláš, houskové knedlíky."
}
```

- `date` je povinné. `menu` (paušální
  menu s polévkou), `polevky`, `ostatni` (přílohy, saláty, pití, omáčky) jsou
  volitelné. Pole `polevky`, `jidla` a `ostatni` jsou seznamy položek
  `{nazev, gramaz?, objem?, cena}`.
- `cena` je celé číslo v Kč, `gramaz` a `objem` jsou text (`"150 g"`, `"0,33 l"`).
- `checked` se doplní jen u posledního zachyceného dne (den kontroly). Starší záznamy ho nemají.
- Přepis je odečtený z fotografie, ne z oficiálního zdroje. Nečitelné položky se vynechají a uvedou v `poznamka`.

Zápis: `python3 naobed/scripts/zapis-menu.py <id> záznam.json` (nebo
`--checked` pro restauraci bez nového menu). Skript den přepíše, pokud už v
měsíčním souboru je, a `menu.json` nastaví na nejnovější den.

## Otevírací doba

Týdenní otevírací doba je u organizace v `lide/organizations.json`
(`opening_hours`, popis polí v `lide/SPEC.md`); stránka z ní ukazuje řádek
„Dnes otevřeno …“ / „Dnes zavřeno“, celý týden je v tooltipu. Zdroje:
web podniku (Western Saloon, Pizza Maximo) nebo Mapy.com (U Marka, Siňorita,
Samer Kebab; na Facebooku je jen „teď je zavřeno“). Hostinec U Stříkačky: Facebook (dialog „Otevřeno“ v levém sloupci profilu),
údaj starý asi 3 roky. U Asia&Wok je doba jen v poznámce (stránka je
zastaralá, podnik se přestěhoval) a u Hospůdky Velké Chvalovice je z plakátu
„Zimní otevírací doba od 1. 11.“ ve Facebook skupině (půlnoc jako 24:00).

## Postup aktualizace

Rutina Na oběd (celý postup je níže v „Postupy rutin“):
otevře Chrome, v archivu fotografií (`/photos`) facebookové stránky každé restaurace stáhne fotografii
nejnovějšího menu do dočasného souboru, přepíše z ní lístek do záznamu
dne a zapíše ho přes `naobed/scripts/zapis-menu.py` do `naobed/data/` a
`menu.json`, pak spustí `python3 scripts/build.py`.

Kontroly na Facebooku (v Chrome i jakémkoli jiném prohlížeči) se provádějí
jen přihlášeně jako Pečky Bot. Před kontrolou se ověří, že je prohlížeč na
facebook.com přihlášený jako Pečky Bot; nepřihlášený archiv fotografií
může ukazovat zastaralý nejnovější lístek (18. 12. 2026 tak kontroly
přehlédly menu Siňority zveřejněné předchozí den). Když přihlášení chybí
nebo se nezdaří, kontrola se neprovádí nepřihlášeně: běh se označí jako
neúplný, v hlášení se výslovně upozorní, že je potřeba přihlášení do
Facebooku, a z nepřihlášeného či neúplného načtení se nikdy neusuzuje, že
menu neexistuje — správný závěr je „nepodařilo se ověřit“. Přepis lístku se
dělá jen ze stažené zvětšené fotografie, ne z malého náhledu v archivu.

## Poznámky

- Školní jídelna (`skolni-jidelna-pecky`, v `restaurace.json` s `jidelnicek: true`) nemá fotografii: karta vypisuje
  dnešní (jinak nejbližší další) den z archivu `naobed/data/skolni-jidelna-pecky/RRRR-MM.json`
  (stránka načte předchozí, aktuální a příští měsíc). Archiv se plní z textu na
  https://www.zspecky.cz/jidelna/jidelnicek/ (polévka, 2 hlavní jídla, alergeny v závorce)
  skriptem `python3 naobed/scripts/update-jidelna.py` (`--check` jen ověří, jestli archiv
  má dnešek). Dny se nemažou. Spouští ho ranní rutina.
  Starší `jidelna.json` byl zrušen; jeho dny, které už nejsou v gitu, byly dříve
  doplněny do archivu z historie.
- Oznámení restaurace (zavřeno, nevaří, změna): položka `notice` u restaurace v `menu.json`
  (`date` = den platnosti, `chip` = krátká informace, `text` = text příspěvku, případně zkrácený,
  `url` = odkaz na příspěvek). Karta ji ukazuje jen v den `date`: chip v záhlaví a blok s textem
  a odkazem nad fotografií. Rutina při neúspěšném hledání menu projde poslední příspěvky a takové
  oznámení zapíše.
- Fotografie se neukládají. Archiv tvoří přepisy v `naobed/data/<id>/`; stránka
  ukazuje přepis dne z `menu.json`.
- Je-li `date` jiné než dnešní, karta má štítek „menu z <datum>“ místo
  „menu na dnes“.
- Facebooková stránka Asia&Wok, Samer Kebab a Western Saloon denní menu
  nezveřejňují (kontrola 4. 10. 2026), proto nejsou na stránce.

## Postupy rutin (jeden zdroj pravdy)

Postupy rutin této sekce žijí jen tady. Skilly `DoPecek-*` v `_claude_skills/` jsou jen spouštěče s odkazem sem a naplánované běhy PečkyBota drží jen orchestraci (čas, schvalování, evidence, hlášení) s odkazem sem — postup se nikde jinde neduplikuje. Mění-li se postup, mění se jen v této sekci.

### Rutina `DoPecek-obedy`

### Denní menu restaurací (`/naobed/`)

Restaurace a jejich Facebook jsou v `naobed/restaurace.json`.

#### Prostředí

Potřebuje `claude-in-chrome` (skutečné Chrome s rozšířením), ne in-app
prohlížeč. Na začátku běhu upozorni, že záložka Chrome musí být po celou
dobu viditelná v popředí (jinak se příspěvky nenačtou). Nejde-li Chrome
připojit, skonči a napiš, že je potřeba spustit ručně.

#### Výběr restaurací (opakovaný běh v jednom dni)

Před otevřením Chrome přečti `naobed/menu.json` a zjisti dnešní datum
(`date +%F`). Restauraci, která už má `date` = dnešní datum, **přeskoč** — nestahuj, nepřepisuj
a ve shrnutí ji uveď jako „už má dnešní menu (přeskočeno)“. Kontroluj jen
ty, které dnešní menu ještě nemají. **Zavřeno se nepřeskakuje:** restaurace
se kontrolují i v den, kdy mají podle `opening_hours` nebo dnešního `notice`
zavřeno (menu/oznámení se může objevit na Facebooku i tak). Školní jídelna (`jidelnicek: true`)
se přes Chrome nestahuje — má vlastní krok níže. Mají-li dnešní menu
všechny restaurace, Chrome neotvírej; mají-li ho všechny restaurace
i jídelna, nic neměň (ani README, build, commit) a jen to
nahlas ve shrnutí.

#### Postup (pro každou vybranou restauraci z `naobed/restaurace.json`, jednu po druhé)

1. `tabs_context_mcp` (createIfEmpty), `navigate` rovnou na **archiv
   fotografií** restaurace, ne na hlavní stránku profilu (ta se v Chrome
   opakovaně vykreslí prázdná, `innerText` je 0; 5. 11. 2026). URL z `facebook`
   v JSON: u vanity adresy přidat `/photos`
   (`https://www.facebook.com/Umarkapecky/photos`), u `profile.php?id=…` přidat
   `&sk=photos` (`https://www.facebook.com/profile.php?id=61552053562486&sk=photos`).
2. `wait` 6 s, `screenshot` (scale 0.5) a případně `zoom` na mřížku
   miniatur. Nescrollovat. **Mřížka nemusí být řazená podle času** (Siňorita
   5. 11. 2026: výběr „největšího obrázku“ vzal lístek z roku 2022), proto z miniatur přečti datum na lístku (`zoom` na řádek
   dlaždic) a vyber dlaždici s nejnovějším datem; u U Marka a U Stříkačky je
   nejnovější lístek obvykle první. Datum porovnej s dneškem. Není-li v mřížce
   lístek na dnešek, restaurace dnešní menu zatím nemá (příp. viz „Oznámení
   místo menu“).
3. Klikni na vybranou dlaždici (otevře se prohlížeč fotky, v titulku se objeví
   `photo.php?fbid=…`), `wait` 3 s a `javascript_tool` — stáhni fotografii, která
   je **právě zobrazená** (největší plocha ve viditelné části okna; „největší
   obrázek na stránce“ může vzít jinou, předem načtenou fotku), do `~/Downloads`:

   ```js
   const c=[...document.images].map(i=>{const r=i.getBoundingClientRect();return {i,area:Math.max(0,Math.min(r.right,innerWidth)-Math.max(r.left,0))*Math.max(0,Math.min(r.bottom,innerHeight)-Math.max(r.top,0)),nw:i.naturalWidth}}).filter(x=>x.nw>400).sort((a,b)=>b.area-a.area);
   const blob=await fetch(c[0].i.src).then(r=>r.blob());
   const a=document.createElement('a'); a.href=URL.createObjectURL(blob);
   a.download='obedy-<restaurace-id>.jpg'; document.body.appendChild(a); a.click(); a.remove(); blob.size
   ```

   Nástroj nevrací URL s query stringem, proto se stahuje přes `a[download]`,
   ne přes `curl`. Stahuj **jednu fotografii na jedno volání** (Chrome jinak
   může další automatická stažení blokovat). Soubor se stejným jménem Chrome
   přejmenuje na `… (1).jpg`; po přečtení smaž všechny `obedy-<id>*.jpg`.
   Není-li první fotka lístek menu (auto, jídlo, plakát), vezmi další
   dlaždici s lístkem; není-li žádné čerstvé menu, restauraci přeskoč a nahlas to.
4. Otevři stažený soubor (`Read`) a přečti z lístku datum, pro které platí
   (např. „Denní menu 3. 10. 2026“, „PÁTEK 2. 10. 2026“, „NABÍDKA DNE –
   1. 10. 2026“). **Datum bere z lístku, ne z dnešního data.** Neodpovídá-li
   fotka menu (jiný rok, ceník bez data), zahoď ji a zkus další dlaždici.
5. Fotografii **neukládej do repa.** Jakmile je přečtená, smaž stažený soubor
   (`rm ~/Downloads/obedy-<id>.jpg`). Obrázek se do `naobed/img/` nepřesouvá.
6. **Z fotografie přepiš lístek do JSON.** Přepis zapiš do dočasného souboru
   mimo repo (`REC=$(mktemp -t menu).json`). Tvar a pravidla jsou v
   `naobed/README.md`, sekce „Záznam dne“. Pak spusť
   `python3 naobed/scripts/zapis-menu.py <id> "$REC"`. Skript zapíše den do
   `naobed/data/<id>/RRRR-MM.json` a v `menu.json` nastaví `date` a `checked`.
   Skončí-li chybou, oprav záznam a spusť znovu; `menu.json` neupravuj ručně.
   Ceny píš doslova z lístku, datum bere z lístku (ne z dnešního data),
   nečitelné položky vynech a zapiš je do `poznamka`. Dočasný soubor `$REC`
   smaž po úspěšném zápisu (`rm "$REC"`).
7. Zavři záložku Chrome (`tabs_close_mcp`) po poslední restauraci.

#### Oznámení místo menu

Nenajde-li se u restaurace dnešní menu, podívej se na poslední příspěvky
(hlavní stránka profilu; nevykreslí-li se, oznámení nelze ověřit a ve shrnutí to uveď;
dnešní, bez fotografie menu), jestli neobsahují informaci o obědě (zavřeno,
nevaříme, nemoc, dovolená, jiná nabídka). Pokud ano, otevři příspěvek
(klik na „2 h“ → `permalink.php?story_fbid=…` v URL) a zapiš do `menu.json`
u restaurace `notice` (`date` dnešek, `chip` krátce, `text` celý/zkrácený text
příspěvku, `url`) — popis v `naobed/README.md`. Starý `notice` s jiným datem nech
být (karta ho ukazuje jen v den `date`).

#### Školní jídelna (bez Chrome)

Jídelníček je text na webu školy, ne fotka — stahuje se skriptem:

1. `python3 naobed/scripts/update-jidelna.py --check` — kód 0 = v
   archivu `naobed/data/skolni-jidelna-pecky/` už je dnešek (o víkendu nejbližší pondělí),
   jídelnu přeskoč („už má dnešní jídelníček“).
2. Jinak `python3 naobed/scripts/update-jidelna.py` — stáhne
   https://www.zspecky.cz/jidelna/jidelnicek/ a uloží dny do měsíčního
   archivu `naobed/data/skolni-jidelna-pecky/RRRR-MM.json`. Vypíše, které dny
   přibyly. Nepřibyl-li žádný („nové: žádné“), škola nový týden ještě
   nezveřejnila → ve shrnutí „bez nového jídelníčku“.
3. Kód 2 = na webu se nenašel žádný den (změna struktury stránky) →
   nic se nezapsalo, nahlas ve shrnutí.

Tento krok běží nezávisle na Chrome — i když Chrome nejde připojit.

#### Zápis a build

1. U restaurace bez nového menu, která se v běhu kontrolovala, spusť
   `python3 naobed/scripts/zapis-menu.py <id> --checked` (nastaví `checked`
   na dnešek a nic jiného nemění). U restaurací s novým menu proběhl zápis
   už v kroku 6. Oznámení (`notice`) se zapisuje ručně do `menu.json`, jak je
   popsáno výše.
2. `python3 scripts/build.py` (validace + přegenerování `/naobed/`).
3. V `README.md` → „Stav sekcí“ přepiš řádek „Na oběd“: datum kontroly vždy,
   datum změny a „Co naposledy“ jen při nové fotografii (viz CLAUDE.md).
4. **Fotografie se nikam neukládají ani nezobrazují** (ani v chatu, ani v repu).
   Screenshoty (Facebook, kontrolní snímky stránek) slouží jen k vlastnímu
   ověření během běhu a do chatu se nepřikládají (`save_to_disk` nepoužívat).
5. Shrnutí na konci běhu: u každé restaurace datum nového menu / „bez
   nového menu“ / „přeskočeno, důvod“. Commit podle rutiny `DoPecek-commit` v kořenovém README
   `DoPecek-commit`.
   **Emoji u restaurací v chatu:** každý řádek restaurace (i školní jídelny)
   začíná ✅ (zelený check), když se lístek na dnešek podařilo stáhnout
   (nebo už byl z dřívějšího běhu), a ⛔ (zákaz vjezdu), když dnešní lístek
   není k dispozici (bez nového menu, zavřeno, Chrome nejde připojit,
   přeskočeno). Za emoji název, datum lístku a stručný důvod u ⛔.

#### Pasti

- Facebook v jednom běhu občas načte jen kostru stránky (šedé čtverce) —
  počkej další 2 s a posuň znovu.
- Fotografie Siňority je lístek na A4, ostatní bývají focené mobilem; formát
  se nepřepočítává, ukládá se originál.
