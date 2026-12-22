# Příspěvky PečkyBota na sociální sítě — pravidla popisků

Návrh z 22. 12. 2026 ke schválení uživatelem. Vychází z dosavadní
praxe (prosinec 2026); dosud žádná psaná pravidla popisků neexistovala
a texty vznikaly ad hoc. Co a kdy se publikuje a co vyžaduje schválení,
řídí `PECKYBOT.md` a README příslušných sekcí — tento soubor řeší jen
**jak má vypadat textový popisek** (caption) a přehled typů příspěvků,
které PečkyBot tvoří. Účty: Facebook **Pečky Bot**, Instagram
**@peckybot**; zdrojem obsahu je vždy dopecek.cz, fakta se před
odesláním ověřují na živém webu, ne z paměti.

## Obecná pravidla popisku

- **Popisek má jen příspěvek do feedu.** Story (9:16) textový popisek
  nemá ani na Instagramu, ani na Facebooku — veškerý text nese obrázek
  včetně patičky s odkazem na příslušnou sekci webu. Do Story se
  nepřidává žádný další text, nálepka ani odkaz, pokud to uživatel
  výslovně nezadá.
- **Jeden text pro obě platformy.** Facebook a Instagram dostanou
  stejný popisek; jediný rozdíl jsou hashtagy, které patří jen na
  Instagram. Na Facebooku se hashtagy nepíšou.
- **Délka 1–2 věty**, zpravidla do 200 znaků. Popisek obrázek
  nedubluje — body jednání ani menu jsou na kartě; popisek říká, co to
  je, a odkazuje na web, kde je celý záznam.
- **Odkaz vždy co nejkonkrétnější**, ne jen na homepage. U jednání
  přímo na detail konkrétního jednání:
  `dopecek.cz/jednani/RRRR-MM-DD-rada/` resp.
  `dopecek.cz/jednani/RRRR-MM-DD-zastupitelstvo/` (bod programu lze
  cílit kotvou `#bod-N`). U ostatních typů na konkrétní sekci
  `dopecek.cz/<sekce>`. Na Facebooku jako klikací `https://…`,
  na Instagramu jako prostý text, protože v popisku klikací není.
- **Hashtagy jen na Instagramu, nejvýš tři**, na konci popisku:
  vždy `#Pečky` a `#DoPecek`, třetí podle typu příspěvku
  (`#Zastupitelstvo`, `#Rada`, `#PečeckéNoviny`…). Žádné další
  hashtagy, žádné hashtagy uprostřed věty.
- **Tón:** řídí se jednotnými pravidly webu, tady se neduplikují —
  copywriting pro všechny texty na webu v `CLAUDE.md` (sekce
  „Copywriting pravidla pro všechny texty na webu“: žádné „my“, žádný
  interní slang, konkrétní rozsahy a mezery) a hlas PečkyBota
  v `peckybot/OSOBNOST.md` (česky, krátké věty, vlídný a klidný tón,
  bez vtipkování a bez emoji, nestrannost, doložitelnost). Pro popisek
  z toho plyne navíc jen: čtenáři se tyká („najdeš“), PečkyBot nemluví
  za město ani za restaurace, emoji jen na výslovné přání uživatele.
- **Datum a číslo vždy přesně** podle zdroje na webu (číslo jednání,
  měsíc vydání, počet čísel v archivu). Když údaj na webu není,
  nevymýšlí se a v popisku se vynechá.
- **Poloha „Velkovesnice Pečky“** se přidává vždy, kde to platforma
  a konektor dovolí (změna 22. 12. 2026; nahrazuje dřívější zákaz
  polohy z 15. 12. 2026). Ověřeno 22. 12. 2026: poloha existuje
  (Instagram `location_id` 931578793546833). Možnosti konektorů:
  Instagram Story — ano, jako location sticker přes editor
  (`location-search` + sticker v `post-story`); pozor, upravená Story
  vyžaduje schválení vykresleného návrhu, takže u automatických Story
  (kalendář, Na oběd) se sticker přidává jen tehdy, když to nenaruší
  automatický režim, jinak se poloha vynechá a hlásí se to. Instagram
  příspěvek do feedu — konektor parametr polohy nenabízí, automaticky
  přidat nejde. Facebook příspěvek i Story — konektor parametr polohy
  nenabízí, automaticky přidat nejde. Kde automaticky nejde, poloha se
  nepřidává ručně zpětně, pokud uživatel neřekne jinak. Bez označování
  osob či účtů, pokud to uživatel nezadá.
- **Alternativní text** obrázku vyplnit tam, kde to platforma při
  publikování umožňuje: jedna věta, co karta obsahuje (např. „Karta
  jednání zastupitelstva č. 10/2026 ze 16. 12. 2026 s projednanými
  body“).
- Popisek se uživateli ukazuje **společně s obrázkem** ke schválení
  všude tam, kde schválení vyžaduje samotný příspěvek (viz typy níže);
  schválený text se pak nemění.

## Typy příspěvků

- **Kalendář — denní Story**
  - Platformy: Instagram + Facebook. Formát: Story 9:16 z
    `kalendar/insta.html#RRRR-MM-DD`, denně ve 20:00 na další den.
  - Popisek: **ne** (Story). Odkaz nese patička karty
    „Celý kalendář na dopecek.cz/kalendar“.
  - Schvalování: automaticky podle schváleného režimu, bez jednotlivého
    schválení; prázdný den = žádná Story.

- **Jednání rady města (RM) — příspěvek + Story**
  - Platformy: Instagram + Facebook. Formát: příspěvek 3:4 a Story 9:16
    z `jednani/insta.html#rada-RRRR-MM-DD`, jakmile existuje zápis.
  - Popisek: **ano**, jen u příspěvku 3:4; Story bez popisku, zařadí se
    do instagramového výběru „Rada“.
  - Šablona: „Rada č. {číslo}/{rok} — co se projednalo {datum}.
    Zápis a usnesení najdeš na dopecek.cz/jednani/{datum}-rada/“
  - Hashtagy (jen Instagram): `#Pečky #DoPecek #Rada`
  - Schvalování: vždy jednotlivě, oba obrázky i popisek společně;
    po publikování připomenout připnutí nejnovější rady na Instagramu.

- **Jednání zastupitelstva (ZM) — příspěvek + Story**
  - Platformy: Instagram + Facebook. Formát: příspěvek 3:4 a Story 9:16
    z `jednani/insta.html#zastupitelstvo-RRRR-MM-DD`, jakmile existuje
    zápis.
  - Popisek: **ano**, jen u příspěvku 3:4; Story bez popisku, zařadí se
    do instagramového výběru „Zastupitelstvo“.
  - Šablona: „Zastupitelstvo č. {číslo}/{rok} — co se projednalo
    {datum}. Zápis a usnesení najdeš na
    dopecek.cz/jednani/{datum}-zastupitelstvo/“
    (ZM 10/2026 vyšel s odkazem jen na sekci; na Instagramu s hashtagy,
    na Facebooku bez).
  - Hashtagy (jen Instagram): `#Pečky #DoPecek #Zastupitelstvo`
  - Schvalování: vždy jednotlivě, oba obrázky i popisek společně;
    po publikování připomenout připnutí nejnovějšího zastupitelstva.

- **Pozvánka na zastupitelstvo — Story**
  - Platformy: Instagram + Facebook. Formát: Story 9:16 z téže karty
    jednání, dva dny předem, den předem a v den konání.
  - Popisek: **ne** (Story); termín, čas a místo nese karta.
  - Schvalování: každá pozvánka jednotlivě; Story do výběru
    „Zastupitelstvo“ (táž karta se do výběru nepřidává opakovaně).
  - Pozvánka na radu se neposílá — jen na zastupitelstvo.

- **Na oběd — Story s menu**
  - Platformy: **jen Instagram** (Facebook zatím ne, pravidlo uživatele
    z 16. 12. 2026). Formát: Story 9:16, jedna za každou kuchyni
    (U Marka, Siňorita, U Stříkačky, školní jídelna), hned jak je
    dnešní menu dostupné.
  - Popisek: **ne** (Story); patička karty „Celé menu na
    dopecek.cz/naobed“. Kuchyně bez menu se přeskočí; oznámení
    (zavřeno apod.) vychází jako Story místo menu, rovněž bez popisku.
  - Schvalování: automaticky bez jednotlivého schválení; Story do
    výběru „Na oběd“, který drží úvod + jen aktuální den.

- **Pečecké noviny — příspěvek**
  - Platformy: Instagram + Facebook. Formát: příspěvek 3:4 z
    `noviny/insta.html` při novém čísle.
  - Popisek: **ano**.
  - Šablona: „Pečecké noviny — {měsíc rok}. V archivu na
    dopecek.cz/noviny najdeš všech {počet} čísel.“
    (takto vyšlo prosincové číslo 2026 s 209 čísly v archivu).
  - Hashtagy (jen Instagram): `#Pečky #DoPecek #PečeckéNoviny`
  - Schvalování: jednotlivě. Zdroj Noviny v plánovači je vypnutý,
    takže příspěvek vzniká jen na pokyn uživatele, ne automaticky
    s každým číslem.

- **Ruční nápady — Story**
  - Platformy: podle zadání uživatele (Instagram, Facebook, nebo oba).
    Formát: Story 9:16.
  - Popisek: **ne** (Story); text je součástí obrázku a schvaluje se
    s ním. Kdyby ruční nápad výjimečně byl příspěvek do feedu, platí
    obecná pravidla výše a popisek se navrhne podle vzoru nejbližšího
    typu.
  - Schvalování: vždy jednotlivě.

- **Jednorázová výstraha / oznámení — Story**
  - Např. odstávka vody, uzavírka, změna provozu. Platformy: podle
    volby uživatele při schválení (odstávka vody 17. 12. 2026 vyšla
    jen na Instagram). Formát: Story 9:16.
  - Popisek: **ne** (Story); co, kde a od kdy do kdy musí být celé
    v obrázku, včetně zdroje údaje. Bez ověřeného zdroje se
    nepublikuje.
  - Schvalování: vždy jednotlivě a předem — připravit, ukázat,
    nechat uživatele vybrat platformu, nic neposílat před jeho volbou.

## Celý text článku u jednání RM/ZM

Článek k jednání žije v `jednani/shrnuti/{datum}-{typ}.md` (blok
„## Článek“, pravidla psaní `INSTRUKCE-shrnuti-schuzky.md` §5)
a na webu v detailu jednání jako „PečkyBot shrnutí (článek od AI)“.
Prosincové články mají zhruba 5 000–9 000 znaků.

- **Instagram: celý článek do popisku nejde** — limit popisku je
  2 200 znaků. Možnosti: krátký popisek podle šablony + odkaz na detail
  (výchozí), nebo zkrácená verze článku do 2 200 znaků (nadpis +
  nejdůležitější témata), schvalovaná jako celek.
- **Facebook: celý článek technicky jde** — limit příspěvku je řádově
  desítky tisíc znaků. Návrh: popisek začíná šablonou s odkazem na
  detail, pod ní celý článek zbavený markdown značek (`==`, `**`,
  `###`, řádky „+ Související:“, citace jako prostý text s uvedením
  mluvčího) a na konci poznámka o zdroji z článku. Feed text zalomí
  za „Zobrazit více“, takže první věta musí nést podstatu.
- Rozhodnutí, zda článek takto vkládat (jen Facebook / zkráceně
  i Instagram / vůbec), je na uživateli; do rozhodnutí platí krátký
  popisek podle šablon výše.

## Mimo rozsah (dokud uživatel nezapne)

- Pravidelné příspěvky a Reels mimo Jednání, příspěvky o tématech
  (obchvat, voda, tělocvična), spolcích a volbách — zdroje v plánovači
  jsou vypnuté. Karta z `usneseni/insta.html` existuje, ale jako typ
  příspěvku není zavedená; kdyby se zapnula, popisek by se řídil
  vzorem jednání a odkazoval na dopecek.cz/usneseni.
- Komentáře, odpovědi a zprávy (Messenger) nejsou příspěvky a tento
  soubor je neřeší.
