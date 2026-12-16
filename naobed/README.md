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
| `naobed/scripts/zapis-menu.py` | zapíše záznam dne do `data/` a aktualizuje `menu.json` (volá ho skill) |

Přidání restaurace: záznam do `lide/organizations.json` (+ zdroj do
`lide/sources.json`), řádek do `naobed/restaurace.json`, pak skill.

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

Skill `DoPecek-obedy` (`.claude/skills/DoPecek-obedy/SKILL.md`):
otevře Chrome, v archivu fotografií (`/photos`) facebookové stránky každé restaurace stáhne fotografii
nejnovějšího menu do dočasného souboru, přepíše z ní lístek do záznamu
dne a zapíše ho přes `naobed/scripts/zapis-menu.py` do `naobed/data/` a
`menu.json`, pak spustí `python3 scripts/build.py`.

## Pilot PečkyBota 15.–21. 12. 2026 — běhy a hlášení

Týdenní pilot převzetí rutiny Na oběd PečkyBotem, schválený uživatelem
14. 12. 2026, běží všechny dny 15.–21. 12. 2026 včetně víkendu souběžně
s dosavadní rutinou. Tahle sekce je zápis pravidel pilotu v repu;
naplánované úkoly PečkyBota se jí řídí a při změně pravidel se upravuje
sekce i úkoly. Po 21. 12. pilot vyhodnotit a bez dalšího souhlasu
nerozšiřovat.

Rozsah a časování (Europe/Prague):

- Restaurace U Marka, Siňorita a Hostinec U Stříkačky — denní menu jako
  fotografie jídelního lístku na Facebooku; školní jídelna textovým
  jídelníčkem skriptem z repa. Ostatní restaurace na stránce součástí
  pilotních kontrol nejsou.
- Hlavní běh denně v 11:00. Opakované kontroly každých 30 minut od 8:30
  do 14:00, jen pro restaurace, kterým ještě chybí dnešní menu i dnešní
  `notice`. Mimo pilotní dny a časy se kontrola neprovádí.

Postup běhu:

1. Nejdřív v `naobed/menu.json` zjistit, kterým restauracím chybí menu
   s dnešním datem (`date`) i dnešní `notice`. Platí pravidlo hotového
   dne níže.
2. Jen chybějící restaurace zkontrolovat v prohlížeči v archivu
   fotografií (`/photos`) jejich facebookové stránky: nejnovější
   fotografii menu vizuálně přepsat do záznamu dne podle schématu výše
   a zapsat přes `naobed/scripts/zapis-menu.py`. Fotografie se
   neukládají. Když dnešní menu ještě nevyšlo, projít poslední příspěvky
   kvůli oznámení (zavřeno, nevaří se) a případně zapsat `notice`;
   jinak zapsat jen `--checked`. Nenačtená stránka je mezera, ne důkaz,
   že menu neexistuje — menu se nikdy nevymýšlí, nečitelné položky se
   vynechají a uvedou v `poznamka`.
3. Školní jídelnu aktualizovat v hlavním běhu skriptem
   `python3 naobed/scripts/update-jidelna.py`. O víkendu jídelna
   zpravidla nevaří, chybějící víkendové menu není chyba.
4. Přepisy porovnat s tím, co mezitím zapsala dosavadní rutina na
   `main`; rozdíly (položky, ceny) zaznamenat do hlášení, na `main` nic
   nepřepisovat.
5. Spustit `python3 scripts/build.py`; když validace neprojde,
   necommitovat a chybu nahlásit. Aktualizovat řádek Na oběd v tabulce
   Stav sekcí v kořenovém `README.md` a záznam v `HISTORIE.md` podle
   konvencí repa.
6. Commitovat jen vlastní změny běhu na větev `peckybot-pilot`.
   Push ani merge nikdy bez souhlasu uživatele, pokaždé zvlášť. Když
   větev diverguje nebo jsou v klonu cizí neschválené změny mimo piloty,
   běh zastavit a nahlásit; sám nerebasovat ani nemergovat. Opakovaná
   kontrola, která narazí na necommitnuté změny jiného běhu, slot tiše
   přeskočí a další kontrola je za 30 minut.

Hlášení uživateli:

- Opakovaná kontrola hlásí jen nalezené a zapsané nové menu nebo
  `notice` (včetně hashe a souborů commitu) a chyby. Kontrola bez
  nálezu je bez hlášení.
- Hlavní běh v 11:00 hlásí vždy, i beze změny: které restaurace mají
  dnešní menu, které chybí a proč (oznámení, mezera, čeká na další
  kontrolu), stav školní jídelny, rozdíly proti dosavadní rutině
  a obsah připraveného commitu.
- Shrnutí ve 14:00 se posílá jen, když některé menu nebo `notice`
  pořád chybí: které restaurace dnešní menu mají, které chybí a proč.

Hotový den (pravidlo uživatele z 16. 12. 2026): jakmile mají všechny
tři restaurace dnešní menu nebo dnešní `notice`, další běhy ten den už
nejsou potřeba.

- Další opakované kontroly se neprovedou a shrnutí ve 14:00 se
  nepošle. Běh, který najde poslední chybějící menu, v hlášení uvede,
  že den je hotový a další běhy se ten den už neprovedou.
- Hlavní běh v 11:00 se přeskočí bez hlášení, ledaže ještě chybí
  dnešní jídelníček školní jídelny v archivu — pak proběhnou jen kroky
  pro jídelnu, restaurace se znovu nekontrolují a hlásí se jen výsledek
  jídelny. O víkendu se dnešek v jídelně nevyžaduje.
- Jediná výjimka je vyhodnocení pilotu v pondělí 21. 12. 2026 ve
  14:00: proběhne i při kompletních menu (počet běhů, přesnost přepisů
  proti dosavadní rutině, mezery, časová náročnost, jestli menu
  stíhalo poledne), pak se oba naplánované úkoly pilotu vypnou. Další
  režim rutiny je na rozhodnutí uživatele.

## Poznámky

- Školní jídelna (`skolni-jidelna-pecky`, v `restaurace.json` s `jidelnicek: true`) nemá fotografii: karta vypisuje
  dnešní (jinak nejbližší další) den z archivu `naobed/data/skolni-jidelna-pecky/RRRR-MM.json`
  (stránka načte předchozí, aktuální a příští měsíc). Archiv se plní z textu na
  https://www.zspecky.cz/jidelna/jidelnicek/ (polévka, 2 hlavní jídla, alergeny v závorce)
  skriptem `python3 naobed/scripts/update-jidelna.py` (`--check` jen ověří, jestli archiv
  má dnešek). Dny se nemažou. Spouští ho ranní rutina spolu se skillem.
  Starší `jidelna.json` byl zrušen; jeho dny, které už nejsou v gitu, byly dříve
  doplněny do archivu z historie.
- Oznámení restaurace (zavřeno, nevaří, změna): položka `notice` u restaurace v `menu.json`
  (`date` = den platnosti, `chip` = krátká informace, `text` = text příspěvku, případně zkrácený,
  `url` = odkaz na příspěvek). Karta ji ukazuje jen v den `date`: chip v záhlaví a blok s textem
  a odkazem nad fotografií. Skill při neúspěšném hledání menu projde poslední příspěvky a takové
  oznámení zapíše.
- Fotografie se neukládají. Archiv tvoří přepisy v `naobed/data/<id>/`; stránka
  ukazuje přepis dne z `menu.json`.
- Je-li `date` jiné než dnešní, karta má štítek „menu z <datum>“ místo
  „menu na dnes“.
- Facebooková stránka Asia&Wok, Samer Kebab a Western Saloon denní menu
  nezveřejňují (kontrola 4. 10. 2026), proto nejsou na stránce.
