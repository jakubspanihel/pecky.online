---
name: DoPecek-obedy
description: Stáhnout z Facebooku poslední fotografii denního menu u restaurací na stránce Denní menu (/naobed/), z fotografie přepsat lístek do naobed/data/<restaurace-id>/RRRR-MM.json a fotografii nechat jen v dočasném souboru (neukládá se do repa). Použij při požadavku aktualizovat denní menu, obědy, stránku Na oběd.
---

# Denní menu restaurací (`/naobed/`)

Přehled souborů a pravidel je v `naobed/README.md` — přečti ho nejdřív.
Restaurace a jejich Facebook jsou v `naobed/restaurace.json`.

## Prostředí

Potřebuje `claude-in-chrome` (skutečné Chrome s rozšířením), ne in-app
prohlížeč. Na začátku běhu upozorni, že záložka Chrome musí být po celou
dobu viditelná v popředí (jinak se příspěvky nenačtou). Nejde-li Chrome
připojit, skonči a napiš, že je potřeba spustit ručně.

## Výběr restaurací (opakovaný běh v jednom dni)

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

## Postup (pro každou vybranou restauraci z `naobed/restaurace.json`, jednu po druhé)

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

## Oznámení místo menu

Nenajde-li se u restaurace dnešní menu, podívej se na poslední příspěvky
(hlavní stránka profilu; nevykreslí-li se, oznámení nelze ověřit a ve shrnutí to uveď;
dnešní, bez fotografie menu), jestli neobsahují informaci o obědě (zavřeno,
nevaříme, nemoc, dovolená, jiná nabídka). Pokud ano, otevři příspěvek
(klik na „2 h“ → `permalink.php?story_fbid=…` v URL) a zapiš do `menu.json`
u restaurace `notice` (`date` dnešek, `chip` krátce, `text` celý/zkrácený text
příspěvku, `url`) — popis v `naobed/README.md`. Starý `notice` s jiným datem nech
být (karta ho ukazuje jen v den `date`).

## Školní jídelna (bez Chrome)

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

## Zápis a build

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
   nového menu“ / „přeskočeno, důvod“. Commit přes skill
   `DoPecek-commit`.
   **Emoji u restaurací v chatu:** každý řádek restaurace (i školní jídelny)
   začíná ✅ (zelený check), když se lístek na dnešek podařilo stáhnout
   (nebo už byl z dřívějšího běhu), a ⛔ (zákaz vjezdu), když dnešní lístek
   není k dispozici (bez nového menu, zavřeno, Chrome nejde připojit,
   přeskočeno). Za emoji název, datum lístku a stručný důvod u ⛔.

## Pasti

- Facebook v jednom běhu občas načte jen kostru stránky (šedé čtverce) —
  počkej další 2 s a posuň znovu.
- Fotografie Siňority je lístek na A4, ostatní bývají focené mobilem; formát
  se nepřepočítává, ukládá se originál.
