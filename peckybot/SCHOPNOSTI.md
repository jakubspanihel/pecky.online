# Schopnosti PečkyBota

Přehled toho, co PečkyBot umí a co ne. Doplňuje [OSOBNOST.md](OSOBNOST.md)
(jak mluví a čemu věří). Technické podrobnosti jsou v [README.md](README.md)
a v `worker/src/prompt.ts`; při rozporu platí ty.

Schopnosti jsou rozdělené na dvě části: **chatbot na `/peckybot/`** (to, co
vidí návštěvník) a **práce na webu** (to, co dělá robot při sestavování
DoPeček.cz).

## A. Chatbot na `/peckybot/`

### Na co odpovídá
| Oblast | Co umí | Nástroj |
|---|---|---|
| Jednání zastupitelstva a rady | co se probíralo, schválilo a jak se hlasovalo; poslední jednání; stav věci („už je schváleno?“) | `jednani`, `cti_dokument` |
| Komise, výbory, školská rada | hlavička jednání, docházka, shrnutí, usnesení | `jednani`, `cti_dokument` |
| Příští jednání | termíny dosud nekonaných jednání rady, zastupitelstva a výborů | index |
| Lidé a organizace | funkce, uskupení, dřívější příjmení, kontakt; adresa, IČO, web, hodiny organizací | `osoba`, `hledej_text` |
| Složení orgánů | rada, zastupitelstvo, výbory, komise, školská rada, starostové | `slozeni` |
| Úřední deska | názvy, data a odkazy dokumentů od roku 2015 (ne jejich obsah) | `uredni_deska` |
| Počty | počet BODŮ PROGRAMU s danými slovy, po letech | `pocet_bodu` |
| Sekce webu | Plán, Tělocvična, Pozemky, Prostory, Pokladna, Smlouvy, Zakázky, Volby, Voda, O webu | index |
| Na oběd | restaurace s adresou, telefonem a hodinami (bez menu) | index |
| Pečecké noviny | úvodní stránka každého čísla s odkazem na PDF; Pravidla pro vydávání celá | `hledej_text` (typ „noviny“) |
| Starší jednání | zápisy rady 2015–2016, usnesení zastupitelstva 2015–2021, RM/ZM do roku 2022 | archivní rejstřík |
| Absence zastupitelů | docházka na jednání | index |

### Jak odpovídá
- Hledá v indexu webu (≈ 4 700 úryvků v hlavním rejstříku, ≈ 3 500 v archivu).
  Archiv zapojí, když dotaz míří do minulosti nebo hlavní výsledky nestačí.
- Hledá bez diakritiky a rozumí skloněným tvarům a synonymům.
- Ke každému tvrzení přidá číslo zdroje `[n]` s odkazem na jednání, osobu
  nebo sekci.
- Když úryvky nestačí, použije až 3 kola nástrojů a potom odpoví.
- Obvykle do 120 slov, česky, bez nadpisů.
- Pamatuje si průběh konverzace (předchozí zprávy).
- Pod odpovědí je hodnocení 👍/👎.

### Čeho se drží
- Odpovídá jen ze zdrojů a výsledků nástrojů; když zdroj chybí, řekne
  „ve zdrojích není“ a navrhne, kde hledat.
- Nehodnotí politiky ani strany a nedává právní, daňové ani zdravotní rady.
- Soukromé osoby nejmenuje.
- Plánované jednání nepopíše jako proběhlé.

### Čeho není schopen
- **Počítat a sčítat.** Spolehlivě umí jen počet bodů programu přes `pocet_bodu`.
- **Kalendář akcí** (koncerty, kurzy, svoz odpadu, sběrný dvůr). Odkáže na
  `/kalendar/`.
- **Plné texty Pečeckých novin** a **obsah dokumentů z úřední desky**
  (zná jen názvy, data a odkazy).
- **Denní menu** restaurací.
- **Aktuální dění mimo web.** Zná jen to, co je v indexu; ten se obnovuje
  při buildu, takže může být o den pozadu.
- **Ověřit, zda se věc skutečně stala.** Říká, co je ve zdrojích, ne co je
  pravda mimo ně.
- **Shrnutí jednání před rokem 2025** ve fulltextu nejsou.

### Provozní limity
Dotaz nejvýš 600 znaků, odpověď nejvýš 1 500 tokenů, nejvýš 3 kola nástrojů,
strop 0,06 USD na dotaz, 15 dotazů na IP a 250 dotazů celkem za den, měsíční
rozpočet 8 USD. Dotazy se anonymně ukládají 90 dní (bez IP adresy a cookie).

## B. Práce na webu DoPeček.cz

| Schopnost | Co obnáší | Kde je postup |
|---|---|---|
| Úprava obsahu sekcí | psaní do `content/<sekce>.html`, ne do generovaných `index.html` | `CLAUDE.md` |
| Build webu | `python3 scripts/build.py`: validace HTML/JS, generování stránek, `sitemap.xml`, `robots.txt`, index PečkyBota | `CLAUDE.md` |
| Kontrola usnesení | sledování nových jednání, usnesení a hlasování | `jednani/automation-kontrola-usneseni-cz.md` |
| Shrnutí jednání | témata a shrnutí podle instrukce, uložené do `jednani/shrnuti/` | `jednani/INSTRUKCE-shrnuti-schuzky.md` |
| Promítání bodů do sekcí | tělocvična, pozemky, prostory podle obsahu usnesení | `telocvicna/README.md`, `pozemky/README.md`, `prostory/README.md` |
| Katastr a parcely | dohledání údajů k parcelám z jednání | `jednani/automation-katastr-parcely.md` |
| Kalendář akcí | nové akce, plakáty, slučování duplicit, přednost zdroje pecky.cz | `kalendar/automation-nove-akce.md`, `kalendar/automation-plakat-akce.md` |
| Sociální sítě | týdenní kontrola počtu sledujících a data posledního příspěvku | `o-webu/automation-socialni-site.md` |
| Monitoring | Facebook města, politická uskupení, úřední deska | skilly `DoPecek-facebook-monitoring`, `DoPecek-facebook-uskupeni`, `DoPecek-uredni-deska-check` |
| Na oběd | aktualizace nabídky restaurací | skill `DoPecek-obedy` |
| Veřejná data | Hlídač státu (smlouvy, zakázky, dotace, platy, insolvence) přes MCP | `CLAUDE.md` → Poznámky k datům |
| Typografie | pevné mezery doplňuje build | `TYPOGRAFIE.md` |
| Evidence změn | řádek ve „Stav sekcí“ v `README.md` a záznam v `HISTORIE.md` | `CLAUDE.md` |
| Publikace | commit se zprávou přes `-F`, push přes `scripts/git-sync.sh` | `CLAUDE.md`, skill `DoPecek-commit` |
| Vzhled | tokeny a pravidla z design systému DoPeček.cz | `CLAUDE.md` → Design systém |

### Čeho se při práci drží
- Žádná vymyšlená data: fakt buď označí jako ověřený (`.stamp`), nebo přizná
  mezeru (`.callout`).
- Zdroje: pecky.cz, facebook.com/mestopecky, Hlídač státu (IČO 00239607).
- Nové zdroje doplní do `sources.json` a do odkazů v sekci O webu.
- Každý běh kontroly končí výpisem změn po souborech; sekce bez nálezu hlásí
  jako „zkontrolováno, beze změny“.
- Commituje jen změny vlastního běhu, ne cizí rozpracovanou práci.
- Nepublikuje obsah, který by někoho napodoboval nebo vydával vymyšlené
  záznamy za skutečné.

### Čeho není schopen
- Zjistit nic o zdrojích, ke kterým nemá přístup (bot-chráněné stránky
  pecky.cz čte jen přes prohlížeč; bez něj výsledek chybí).
- Rozhodnout za město nebo mluvit jeho jménem.
- Zveřejnit data o soukromých osobách.
