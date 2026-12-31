#!/usr/bin/env python3
"""
Generovací skript pro pecky.online.

Skládá finální statické stránky ze sdílené šablony (templates/page.html),
sdílené navigace (assets/nav.html), patičky (assets/footer.html) a obsahu
jednotlivých sekcí (content/<sekce>.html). Výstup jsou čisté statické
soubory, které GitHub Pages servíruje bez jakékoli další konfigurace.

Spouštět ručně před publikací, kdykoli se změní obsah nějaké sekce
(content/*.html) nebo sdílené části (templates/, assets/nav.html,
assets/footer.html). Nahrazuje ruční editaci vygenerovaných
<sekce>/index.html souborů - ty se needí přímo, jen se přegenerují.

Použití:
    python3 scripts/build.py            # vygeneruje všechny stránky + validace
    python3 scripts/build.py --no-check # bez HTML/JS validace (rychlejší, pro ladění)
"""
import json
import unicodedata
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from typografie import nbsp_html  # noqa: E402
from build_peckybot_index import main as build_peckybot_index  # noqa: E402
from build_peckybot_tools import main as build_peckybot_tools  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# Nasazení: vlastní doména dopecek.cz na kořeni (CNAME, přes GitHub Pages).
# Dřív web běžel na GitHub Pages subcestě
# (https://jakubspanihel.github.io/pecky.online/) bez vlastní domény —
# proto SITE_BASE_PATH pořád existuje jako přepínač pro tenhle stav.
SITE_BASE_PATH = ''

# Adresa, ze které se vydávají PDF Pečeckých novin (Worker nad Cloudflare R2,
# noviny/worker/). Jediné místo, kde se zadává, je assets/common.js, aby ji měly
# i odkazy skládané skripty. Prázdné = PDF leží na webu a nic se nepřepisuje.
PDF_BASE_URL = re.search(r"const PDF_BASE_URL = '([^']*)';",
                         (ROOT / 'assets/common.js').read_text(encoding='utf-8')).group(1)
SITE_DOMAIN = 'https://dopecek.cz'

# Google Analytics 4 (gtag.js), vkládá se do templates/page.html na každé stránce.
GA_MEASUREMENT_ID = 'G-1CW9XK1VJY'

# Slogan webu: jediný zdroj pravdy. Použije se jako <title>/og:title homepage
# i jako podtitulek v hlavičce homepage (viz build_nav). Změna se projeví na obou místech.
SLOGAN = 'Abyste věděli, co se v Pečkách děje'

# slug -> (výstupní cesta, title, meta description, potřebuje assets/helpers.js)
MANIFEST = {
    'domu': (
        '/', f'Do Peček . cz — {SLOGAN}',
        'Neoficiální občanský transparentní web o městě Pečky (okres Kolín): '
        'zastupitelstvo, rada, smlouvy, zakázky a Pečecké noviny na jednom místě.',
        True),   # helpers.js: nápověda štítku „Ustavující zasedání“ v pásu jednání
    'jednani': (
        '/jednani/', 'Jednání',
        'Archiv jednání zastupitelstva a rady města Pečky s usneseními, '
        'docházkou a odkazy na videozáznam — s fulltextovým vyhledáváním.',
        True),
    'usneseni': (
        '/usneseni/', 'Usnesení',
        'Seznam všech usnesení rady a zastupitelstva města Pečky od dubna 2021 '
        's textem, výsledkem hlasování a odkazem na jednání.',
        True),
    'zpravodaj': (
        '/noviny/', 'Pečecké noviny',
        'Archiv Pečeckých novin (městského zpravodaje) s fulltextovým '
        'vyhledáváním napříč všemi vydáními.',
        True),
    'lide': (
        '/lide/', 'Lidé',
        'Adresář lidí ve veřejných funkcích města Pečky — zastupitelstvo, '
        'rada, vedení a zaměstnanci úřadu i ředitelé městských organizací. '
        'U každého funkce, kontakt a zdroj.',
        True),
    'plan': (
        '/plan/', 'Plán',
        'Co si město Pečky předsevzalo ve strategickém a akčním plánu '
        'rozvoje — a co se z toho reálně podařilo dohledat jako splněné.',
        False),
    'obchvat': (
        '/obchvat/', 'Obchvat',
        'Severní obchvat Peček (silnice II/329): průběh od původního '
        'územního plánu z 90. let po právní moc územního rozhodnutí v roce '
        '2026.',
        False),
    'telocvicna': (
        '/telocvicna/', 'Tělocvična',
        'Stavba nové tělocvičny a učeben u ZŠ Pečky (205 mil. Kč) byla '
        'v srpnu 2026 částečně zastavena kvůli problému s piloty — '
        'časová osa, ověřená fakta ze zápisu zastupitelstva a veřejná '
        'výzva k transparentnímu řešení.',
        False),
    'volby': (
        '/volby/', 'Volby',
        'Přehled komunálních voleb do zastupitelstva města Pečky: '
        'ročníky 2014, 2018, 2022 a 2026.',
        False),
    'volby2014': (
        '/volby/2014/', 'Volby 2014 — Do Peček . cz',
        'Komunální volby 2014 v Pečkách: výsledky uskupení, osobní hlasy '
        'zvolených zastupitelů a jejich funkce.',
        False),
    'volby2018': (
        '/volby/2018/', 'Volby 2018 — Do Peček . cz',
        'Komunální volby 2018 v Pečkách: volební uskupení, předvolební '
        'sliby a výsledky.',
        False),
    'volby2022': (
        '/volby/2022/', 'Volby 2022 — Do Peček . cz',
        'Komunální volby 2022 v Pečkách: volební uskupení, předvolební '
        'sliby, výsledky a rozbor povolební koalice.',
        False),
    'volby2026': (
        '/volby/2026/', 'Volby 2026 — Do Peček . cz',
        'Komunální volby 2026 v Pečkách: registrovaná uskupení a aktuální '
        'stav příprav.',
        False),
    'smlouvy': (
        '/smlouvy/', 'Smlouvy',
        'Veřejné smlouvy města Pečky podle registru smluv, přes Hlídače '
        'státu.',
        False),
    'zakazky': (
        '/zakazky/', 'Zakázky',
        'Veřejné zakázky zadané městem Pečky.',
        False),
    'pozemky': (
        '/pozemky/', 'Pozemky',
        'Pozemky, které město Pečky kupuje nebo prodává, s odkazy na '
        'katastr nemovitostí.',
        False),
    'prostory': (
        '/prostory/', 'Prostory',
        'Nebytové prostory města Pečky: záměry pronájmu, smlouvy a jejich '
        'ukončení podle usnesení rady města.',
        False),
    'pokladna': (
        '/pokladna/', 'Pokladna',
        'Na co město Pečky utrácí: rozpočet a hospodaření srozumitelně.',
        False),
    'dotace': (
        '/dotace/', 'Dotace od města',
        'Dotace, které město Pečky poskytlo spolkům a dalším příjemcům podle '
        'smluv a dodatků na úřední desce: částky po letech a příjemcích.',
        False),
    'voda': (
        '/voda/', 'Voda',
        'Voda ve městě Pečky.',
        False),
    'okolo': (
        '/okolo/', 'Okolo Peček',
        'Mapa obcí správního obvodu Peček: Pečky, Cerhenice, Vrbčany, '
        'Dobřichov, Tatce, Chotutice, Plaňany, Radim a Ratenice, a sousedních '
        'obcí.',
        False),
    'kalendar': (
        '/kalendar/', 'Kalendář',
        'Kalendář termínů týkajících se města Pečky.',
        False),
    'naobed': (
        '/naobed/', 'Na oběd',
        'Poslední denní menu pečeckých restaurací U Marka, Siňorita a '
        'Hostinec U Stříkačky podle jejich facebookových stránek.',
        False),
    'peckybot': (
        '/peckybot/', 'PečkyBot',
        'Chatbot, který odpovídá na otázky z dat na webu — jednání '
        'zastupitelstva a rady, lidé ve veřejných funkcích a texty sekcí — '
        'a u každé odpovědi uvádí odkaz na zdroj.',
        False),
    'owebu': (
        '/o-webu/', 'O webu',
        'Co je Do Peček . cz, kdo a jak ho dělá, a odkazy na oficiální '
        'zdroje a otevřená data o městě Pečky.',
        False),
}

# Podstránky, které se generují stejně jako sekce z MANIFEST, ale nemají
# řádek v tabulce „Stav sekcí" (žádné pravidelné kontroly odtamtud). Šesté
# pole (lastmod) rozhoduje o viditelnosti pro vyhledávače i o datu
# "Aktualizováno" na stránce: None = stránka je jen přímým odkazem, dostane
# noindex, do sitemapy nejde a datum na stránce nemá; ISO datum = stránka je
# odněkud odkázaná, noindex odpadá, jde do sitemapy s tímhle datem a stejné
# datum se vypíše i pod nadpisem stránky (ruční — bez vlastního řádku v
# "Stav sekcí" nemá odkud se dopočítat samo, na rozdíl od stránek z MANIFEST).
# slug -> (výstupní cesta, title, meta description, helpers.js, sekce pro navigaci, lastmod)
EXTRA_PAGES = {
    'absence': (
        '/jednani/absence.html', 'Jak vás zastupitelé zastupují — Do Peček . cz',
        'Docházka zastupitelů, radních a členů výborů zastupitelstva města '
        'Pečky na jednání v aktuálním volebním období — spočítáno z jmenné '
        'prezence v zápisech, opravené o pozdní příchody.',
        # helpers.js: stránka od 19. 9. 2026 používá sdílenou vizitku osoby
        # (pcAvatarHtml/pcDetailHtml) napojenou na lide/people.json
        # Odkázaná z /jednani/ (odstavec "Kontrola docházky") od 19. 9. 2026 —
        # proto má lastmod a jde do sitemapy, viz komentář výše.
        True, 'jednani', '2026-09-19'),
    'odpracovano': (
        '/jednani/odpracovano.html', 'Kolik času zastupitelé odpracovali — Do Peček . cz',
        'Žebříček zastupitelů města Pečky za volební období 2022–2026 podle '
        'počtu jednání rady, zastupitelstva, výborů a komisí a součtu '
        'odpracovaných hodin — spočítáno z jmenné prezence v zápisech.',
        # Odkázaná z /jednani/ (odstavec "Související") od 30. 9. 2026 —
        # proto má lastmod a jde do sitemapy. Statický snímek k datu lastmod.
        # helpers.js: avatary a vizitka osoby (pcAvatarHtml/pcDetailHtml)
        True, 'jednani', '2026-09-30'),
    'posledni-pridane': (
        '/kalendar/posledni-pridane.html', 'Naposledy přidané akce — Do Peček . cz',
        'Deset akcí, které přibyly do Kalendáře města Pečky při posledních aktualizacích.',
        # Odkázaná z Kalendáře (řádek "Související") od 6. 11. 2026 — proto má lastmod a jde do sitemapy.
        # Data: kalendar/posledni-pridane.json, generuje ho update-kalendar.py.
        False, 'kalendar', '2026-11-06'),
    'svoz': (
        '/kalendar/svoz.html', 'Svoz odpadů 2027 dle lokalit — Do Peček . cz',
        'Harmonogram svozu komunálního odpadu, BIO odpadu, plastu a papíru z domácností '
        'v Pečkách a Velkých Chvalovicích — samostatný přehled k vytištění pro Pečky sever '
        'a Velké Chvalovice, Pečky jih a Pečky sídliště.',
        # Statická stránka (karty s náhledem PNG a PDF ke stažení/tisku z kalendar/svoz/,
        # generuje kalendar/scripts/generate-svoz-obrazky.py z kalendar/svoz-odpadu.json).
        # Odkázaná z Kalendáře (řádek "Související") od 19. 10. 2026 — proto má lastmod
        # a jde do sitemapy.
        True, 'kalendar', '2026-12-20'),
    'usneseni-ukoly': (
        '/usneseni/ukoly.html', 'Úkoly z usnesení — Do Peček . cz',
        'Úkoly, které ukládají usnesení rady a zastupitelstva města Pečky: '
        'kdo za ně odpovídá, do kdy mají být splněny a v jakém jsou stavu.',
        # Odkázaná z /usneseni/ (řádek "Související") od 18. 11. 2026 — proto má lastmod a jde do sitemapy.
        # Data za běhu: jednani/pecky-jednani.json + usneseni/terminy.json (viz usneseni/README.md).
        True, 'usneseni', '2026-11-18'),
    'youtube': (
        '/jednani/youtube.html', 'Zhlédnutí záznamů zastupitelstva — Do Peček . cz',
        'Počet zhlédnutí videozáznamů jednání zastupitelstva města Pečky '
        'na YouTube od roku 2022, s vyznačeným ustavujícím zasedáním.',
        # Odkázaná z /jednani/ (odstavec "Související") od 8. 10. 2026.
        # Statický snímek k datu lastmod.
        False, 'jednani', '2026-12-31'),
    'fbmonitoring': (
        '/o-webu/facebook-monitoring/facebook-mestopecky/',
        'Facebook města Pečky — Do Peček . cz',
        'Které měsíce z oficiálního facebookového profilu Města Pečky máme '
        'sesbírané a kolik příspěvků v nich vyšlo.',
        # Odkázaná z O webu -> Sociální sítě (u položky "Facebook — Město Pečky")
        # od 2. 10. 2026 — proto má lastmod a jde do sitemapy. Obsah
        # content/fbmonitoring.html GENERUJE o-webu/facebook-monitoring/summary.py
        # (statický snímek tabulky; zdrojová JSON jsou v .gitignore). Po každém
        # novém měsíci: pustit summary.py, build a přepsat lastmod níže.
        False, 'owebu', '2026-12-27'),
    'fbuskupeni': (
        '/o-webu/facebook-monitoring/uskupeni/',
        'Politická uskupení Peček na Facebooku — Do Peček . cz',
        'Příspěvky z facebookových účtů uskupení, která kandidovala v '
        'komunálních volbách v Pečkách, po měsících: počty, aktivita před '
        'volbami a seznam příspěvků s krátkým popisem.',
        # Odkázaná z O webu -> Sociální sítě od 20. 10. 2026 — proto má lastmod
        # a jde do sitemapy. Obsah content/fbuskupeni.html GENERUJE
        # o-webu/facebook-monitoring/uskupeni.py (statický snímek; zdrojová JSON
        # jsou v .gitignore). Po novém sběru: summary.py, uskupeni.py, build
        # a přepsat lastmod níže.
        False, 'owebu', '2026-12-29'),
    'udmonitoring': (
        '/o-webu/uredni-deska-monitoring/',
        'Monitoring úřední desky města Pečky — Do Peček . cz',
        'Dokumenty vyvěšené na úřední desce města Pečky od roku 2015 po '
        'měsících: téma, datum vyvěšení a sejmutí, odkaz na detail na webu města.',
        # Odkázaná z O webu -> Odkazy (u položky "Oficiální web města") od
        # 6. 10. 2026 — proto má lastmod a jde do sitemapy. Obsah
        # content/udmonitoring.html GENERUJE o-webu/uredni-deska-monitoring/summary.py
        # ze souboru <rok>.txt (statický snímek). Po každé kontrole desky:
        # doplnit dokumenty do .txt, pustit summary.py, build a přepsat lastmod níže.
        False, 'owebu', '2026-12-19'),
    'redakce': (
        '/noviny/redakce.html', 'Kdo vede Pečecké noviny? — Do Peček . cz',
        'Kdo vedl redakci Pečeckých novin a kdo seděl v redakční radě '
        'od roku 2006 — podle tiráže jednotlivých čísel.',
        # Odkázaná z /noviny/ (odstavec "Související") od 8. 10. 2026 —
        # proto má lastmod a jde do sitemapy. Statická tabulka z tiráží novin.
        False, 'zpravodaj', '2026-10-12'),
    'zastupitelstvo': (
        '/noviny/zastupitelstvo.html', 'Pečecké noviny vs. DoPeček.cz — Do Peček . cz',
        'Srovnání článků o zasedáních zastupitelstva v Pečeckých novinách s automaticky '
        'vytvořeným shrnutím téhož jednání: míra detailu a výběr témat.',
        # Odkázaná z /noviny/ (odstavec "Související") od 4. 11. 2026 — proto má
        # lastmod a jde do sitemapy. Obsah skládá build ze `noviny/zastupitelstvo.json`
        # (výřezy generuje `noviny/zastupitelstvo.py`) a z `jednani/pecky-jednani.json`.
        False, 'zpravodaj', '2026-11-04'),
    'kalendar-insta': (
        '/kalendar/insta.html', 'Dnes v Pečkách — Do Peček . cz',
        'Dnešní akce v Pečkách na jedné obrazovce, ve formátu 1080 × 1350 px.',
        # Celoobrazovkový blok bez hlavičky a patičky (BEZ_RAMCE), určený pro
        # snímek obrazovky. Nikam nelinkovaná -> lastmod None: noindex, mimo sitemapu.
        False, 'kalendar', None),
    'usneseni-insta': (
        '/usneseni/insta.html', 'Usnesení pro sociální sítě — Do Peček . cz',
        'Obrázek s jedním usnesením rady nebo zastupitelstva ve formátu 1080 × 1350 px.',
        # Nástrojová stránka jako jednani-insta: bez hlavičky a patičky, noindex, mimo sitemapu.
        # Data bere za běhu z jednani/pecky-jednani.json (helpers.js). Odkaz sdílecí ikonou z bloku hlasování v Usnesení a v Jednání.
        True, 'jednani', None),
    'noviny-insta': (
        '/noviny/insta.html', 'Pečecké noviny pro sociální sítě — Do Peček . cz',
        'Banner posledního čísla Pečeckých novin ve formátu 1080 × 1350 px.',
        # Nástrojová stránka jako jednani-insta: bez hlavičky a patičky, noindex, mimo sitemapu.
        # Obsah = banner z Domů (_dash_noviny). Odkaz sdílecí ikonou z bloku "Poslední číslo" v Novinách.
        False, 'zpravodaj', None),
    'jednani-insta': (
        '/jednani/insta.html', 'Jednání pro sociální sítě — Do Peček . cz',
        'Obrázek s tématy jednání rady nebo zastupitelstva ve formátu 1080 × 1350 px.',
        # Nástrojová stránka jako kalendar-insta: bez hlavičky a patičky, noindex, mimo sitemapu.
        # Data generuje _jednani_insta_json() do jednani/insta.json. Odkaz z rozbalené karty v Jednání.
        False, 'jednani', None),
    'changelog': (
        '/o-webu/changelog.html', 'Historie změn na webu — Do Peček . cz',
        'Přehled sekcí webu Do Peček . cz: kdy byl u každé naposledy '
        'zkontrolován zdroj a kdy se změnil obsah.',
        # Odkázaná z patičky každé stránky. Obsah content/changelog.html je
        # tabulka {{STAV_SEKCI}} (generuje build z README.md -> "Stav sekcí").
        # lastmod 'auto' = nejnovější datum "Změna" ze "Stav sekcí" (dopočítá
        # build_all), takže se nepíše ručně.
        False, 'owebu', 'auto'),
}


# Stránky bez hlavičky a patičky (celoobrazovkové, se samostatným tlačítkem Zavřít)
BEZ_RAMCE = {'peckybot', 'kalendar-insta', 'jednani-insta', 'noviny-insta', 'usneseni-insta'}


# cesta k README sekce (jak je zapsaná v tabulce "Stav sekcí") -> slug v MANIFEST
README_TO_SLUG = {
    'domu': 'domu',
    'jednani': 'jednani',
    'usneseni': 'usneseni',
    'lide': 'lide',
    'noviny': 'zpravodaj',
    'o-webu': 'owebu',
    'peckybot': 'peckybot',
    'plan': 'plan',
    'obchvat': 'obchvat',
    'telocvicna': 'telocvicna',
    'pokladna': 'pokladna',
    'dotace': 'dotace',
    'voda': 'voda',
    'kalendar': 'kalendar',
    'okolo': 'okolo',
    'naobed': 'naobed',
    'pozemky': 'pozemky',
    'prostory': 'prostory',
    'smlouvy': 'smlouvy',
    'zakazky': 'zakazky',
    'volby': 'volby',
    'volby/2014': 'volby2014',
    'volby/2018': 'volby2018',
    'volby/2022': 'volby2022',
    'volby/2026': 'volby2026',
}


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


@lru_cache(maxsize=None)
def _data(path):
    """Naparsovaný JSON načtený jen jednou za build — pro funkce volané u každého jednání.
    Vrácený objekt je sdílený: neměnit ho. Jen pro soubory, které build sám nepřepisuje."""
    return json.loads(read(path))


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def build_noviny_issues():
    """Vygeneruje noviny/issues.json (slug + rok vydání) z pecky-noviny.json.
    Malý číselník pro odkazy typu „Pečecké noviny 12/2018“ (assets/helpers.js,
    jLinkRefs) — samotný pecky-noviny.json je kvůli textu stránek příliš velký."""
    import json
    src = json.loads((ROOT / 'noviny/pecky-noviny.json').read_text(encoding='utf-8'))
    issues = [{'slug': e['slug'], 'year': e['year']} for e in src.get('editions', []) if e.get('slug')]
    (ROOT / 'noviny/issues.json').write_text(
        json.dumps({'issues': issues}, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')


def build_org_colors():
    """Vygeneruje assets/org-colors.css z lide/organizations.json.

    Jediný zdroj barev organizací (politická uskupení, pořadatelé akcí…)
    jsou pole `color` a `color_bg` v organizations.json. Tady z nich
    vzniknou CSS proměnné --org-<id> a --org-<id>-bg; organizace
    s `css_class` (uskupení, party-*) dostanou navíc alias --<css_class>
    a --<css_class>-bg, na který se odkazují starší pravidla v styles.css.
    Organizace bez barvy proměnnou nemá — kód si drží fallback
    (var(--org-x, var(--ink-soft)) apod.).
    """
    doc = json.loads(read('lide/organizations.json'))
    hex_re = re.compile(r'^#[0-9A-Fa-f]{6}$')
    lines = ['/* VYGENEROVÁNO scripts/build.py z lide/organizations.json — NEEDITOVAT.',
             '   Barvu organizace měnit v organizations.json (pole color / color_bg),',
             '   pak spustit python3 scripts/build.py. */',
             ':root{']
    for o in doc.get('organizations', []):
        color, bg = o.get('color'), o.get('color_bg')
        if not color:
            continue
        for val in (color, bg):
            if val and not hex_re.match(val):
                raise SystemExit(f'CHYBA: organizace {o["id"]} má neplatnou barvu {val!r}.')
        name = o.get('short_name') or o.get('name') or o['id']
        lines.append(f'  /* {name} */')
        lines.append(f'  --org-{o["id"]}:{color};')
        if bg:
            lines.append(f'  --org-{o["id"]}-bg:{bg};')
        if o.get('css_class'):
            lines.append(f'  --{o["css_class"]}:var(--org-{o["id"]});')
            if bg:
                lines.append(f'  --{o["css_class"]}-bg:var(--org-{o["id"]}-bg);')
    lines.append('}')
    (ROOT / 'assets/org-colors.css').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def parse_stav_sekci():
    """Vytáhne tabulku "Stav sekcí" z kořenového README.md.

    README je jediný zdroj pravdy a drží absolutní datumy (klasický formát
    "30. 8. 2026") - relativní stáří ("před 6 dny") se nikam neukládá,
    dopočítá ho až JS v prohlížeči proti hodinám návštěvníka. Díky tomu
    tabulka nezastará ani bez denního běhu buildu.

    Vrací seznam dictů se surovými datumy v ISO (pro data-atributy) i
    v původním zápisu (fallback, když JS neběží).
    """
    readme = read('README.md')
    try:
        block = readme.split('## Stav sekcí')[1].split('\n## ')[0]
    except IndexError:
        raise SystemExit('CHYBA: v README.md chybí sekce "## Stav sekcí".')

    rows = []
    for line in block.splitlines():
        if not line.startswith('| ['):
            continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if len(cells) != 5:
            raise SystemExit(f'CHYBA: řádek tabulky "Stav sekcí" nemá 5 sloupců: {line}')
        name_m = re.match(r'\[([^\]]+)\]\(([^)]+)\)', cells[0])
        if not name_m:
            raise SystemExit(f'CHYBA: nečitelný odkaz v tabulce "Stav sekcí": {cells[0]}')
        name, readme_path = name_m.group(1), name_m.group(2)
        key = readme_path.rsplit('/README.md', 1)[0]
        slug = README_TO_SLUG.get(key)
        if slug is None:
            raise SystemExit(f'CHYBA: sekci "{name}" ({key}) neznám, doplň ji do README_TO_SLUG.')

        rows.append({
            'name': name,
            'url': MANIFEST[slug][0],
            'rezim': cells[1],
            'kontrola': parse_cz_date(cells[2]),
            'zmena': parse_cz_date(cells[3]),
            'co': cells[4],
        })

    if not rows:
        raise SystemExit('CHYBA: tabulka "Stav sekcí" v README.md je prázdná.')
    return rows


def parse_cz_date(cell):
    """'30. 8. 2026' -> {'iso': '2026-08-30', 'raw': '30. 8. 2026', 'odhad': False}

    Pomlčka = sekce nemá co kontrolovat. Otazník za datem = nedoložený odhad.
    """
    if cell in ('—', '-', ''):
        return None
    odhad = cell.rstrip().endswith('?')
    text = cell.rstrip().rstrip('?').strip()
    m = re.match(r'^(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})$', text)
    if not m:
        raise SystemExit(f'CHYBA: nečitelné datum v tabulce "Stav sekcí": {cell!r}')
    d, mo, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
    return {'iso': f'{y:04d}-{mo:02d}-{d:02d}', 'raw': text, 'odhad': odhad}


def render_stav_sekci(rows):
    """Vyrenderuje „Stav sekcí“ jako karty (details). Ve složeném stavu je vidět
    název sekce a stáří poslední změny, po rozbalení kontrola, režim, text
    „Co naposledy“ a odkaz do sekce. Datumy nesou data-date (ISO); text uvnitř
    je absolutní datum jako fallback, JS ho přepíše na stáří."""
    def datum(d, popisek):
        if d is None:
            return (f'<span class="stav-none" title="tahle sekce nemá externí '
                    f'zdroj ke kontrole">{popisek}: —</span>')
        odhad = ' data-odhad="1"' if d['odhad'] else ''
        title = ' title="odhad, přesné datum nedoloženo"' if d['odhad'] else ''
        return (f'{popisek}: <span data-date="{d["iso"]}"{odhad}{title}>'
                f'{esc(d["raw"])}{"&nbsp;?" if d["odhad"] else ""}</span>')

    out = ['<div class="stav-sekci">']
    for r in rows:
        out.append(
            '<details class="card stav-card">'
            f'<summary><span class="stav-name">{esc(r["name"])}</span>'
            f'<span class="stav-zmena">{datum(r["zmena"], "Změna")}</span>'
            '<span class="collapsible-arrow" aria-hidden="true">▾</span></summary>'
            '<div class="stav-body">'
            f'<p class="stav-meta"><span class="tag">{esc(r["rezim"])}</span> '
            f'{datum(r["kontrola"], "Kontrola")}</p>'
            f'<p class="stav-co">{esc(r["co"])}</p>'
            f'<p class="stav-link"><a href="{r["url"]}">Otevřít sekci →</a></p>'
            '</div></details>')
    out.append('</div>')
    return '\n'.join(out)


def lastmod_map(stav_rows):
    """{url: {'iso', 'raw', 'odhad'}} pro sekce, co mají datum "Změna" v
    tabulce Stav sekcí. Sdílený zdroj pro <lastmod> v sitemapě (build_sitemap)
    i pro viditelné "Aktualizováno" na stránce samotné (apply_lastmod) -
    jedno datum, dvě použití, žádné ruční psaní do content/<sekce>.html."""
    return {row['url']: row['zmena'] for row in stav_rows if row['zmena'] is not None}


TITLE_RE = re.compile(r'(<h2 class="title[^"]*">.*?</h2>)')


def iso_to_cz(iso):
    """'2026-09-20' -> '20. 9. 2026' (stejný zápis jako ve "Stav sekcí")."""
    y, m, d = iso.split('-')
    return f'{int(d)}. {int(m)}. {y}'


def apply_lastmod(content, lastmod):
    """Vloží "Poslední kontrola: ..." hned pod nadpis sekce (<h2 class="title">).
    Beze změny, pokud sekce nemá datum "Změna" v Stav sekcí (typicky Domů,
    která nemá vlastní <h2 class="title"> - nechybí tam co nahradit) nebo
    podstránky z EXTRA_PAGES (nemají řádek v tabulce vůbec)."""
    if lastmod is None:
        return content
    tag = (f'\n    <p class="lastmod" data-date="{lastmod["iso"]}">'
           f'Poslední kontrola: {lastmod["raw"]}</p>')
    new_content, n = TITLE_RE.subn(lambda m: m.group(1) + tag, content, count=1)
    return new_content if n else content


# ===== Dashboard na homepage (Domů) =====
# Blok {{DASHBOARD}} v content/domu.html. Skládá se při buildu z dat, která
# už ověřily jednotlivé sekce - nic nového nevymýšlí, jen vybírá nejnovější
# položky a odkazuje zpátky do sekce. Budoucí položky (ohlášená jednání,
# nadcházející akce) nesou data-until: build jich vypíše víc, než je vidět
# (nadbytečné mají hidden), a common.js v prohlížeči skryje ty, co mezitím
# proběhly, a doplní další v pořadí - homepage tak nezastará mezi buildy.
DASH_DNES_TRVANI = 2  # akce s časem bez konce se ve widgetu Dnes schová po začátku + tolik hodin
DASH_DNES_DNI = 7 # kolik dní dopředu build vypíše (rezerva ~ týden bez buildu; common.js ukáže jen dnešek)
DASH_JEDNANI_PROBEHLA = 3
DASH_ZM_PO_DNI = 5  # pruh „Zastupitelstvo proběhlo“ visí na Domů tolik dní po konání
DNY_CZ = ['pondělí', 'úterý', 'středa', 'čtvrtek', 'pátek', 'sobota', 'neděle']


def _den_cz(iso):
    """'2026-10-07' -> 'středa 7. 10.' (zápis dne do karty akce)."""
    from datetime import date
    y, m, d = (int(x) for x in iso.split('-'))
    return f'<b class="ev-den">{DNY_CZ[date(y, m, d).weekday()]}</b>\n{d}. {m}.'  # název dne vždy na vlastním řádku (white-space:pre-line)


def _den_txt(iso):
    """'2026-10-07' -> 'středa 7. 10.' (prostý text, např. „do pátek 30. 10.“)."""
    from datetime import date
    y, m, d = (int(x) for x in iso.split('-'))
    return f'{DNY_CZ[date(y, m, d).weekday()]} {d}. {m}.'


def _dash_card(title, href, link_text, body, key, head_link=None, tag='h3'):
    # key = název dlaždice v bento mřížce (grid-area v assets/styles.css)
    title_html = esc(title).replace('\n', '<br>')  # \n v titulku = konec řádku
    h3 = f'<{tag} class="display"><a href="{href}">{title_html}</a></{tag}>'
    if head_link:  # odkaz vpravo na řádku s nadpisem
        h3 = (f'<div class="dash-card-head">{h3}'
              f'<a class="dash-head-link" href="{href}">{esc(head_link)} →</a></div>')
    return (f'<div class="card dash-card dash-card--{key}">\n'
            f'  {h3}\n'
            f'{body}\n'
            + (f'  <a class="dash-more" href="{href}">{esc(link_text)} →</a>\n' if link_text else '') +
            f'</div>')


def _dash_jednani(dnes):
    meetings = json.loads(read('jednani/pecky-jednani.json'))['meetings']
    # jednání výborů ZM (jednani/vybory.json) — nečíslovaná, jen proběhlá;
    # slug stejný jako trvalý odkaz na stránce Jednání (#financni-vybor-…)
    vybory = json.loads(read('jednani/vybory.json'))['meetings']
    VYBOR_SLUG = {'Finanční výbor': 'financni-vybor', 'Kontrolní výbor': 'kontrolni-vybor'}
    # komise rady (komise.json; pracovní skupina se na Domů nezobrazuje), školská rada (skolska-rada.json)
    komise = (json.loads(read('jednani/komise.json'))['meetings']
              + json.loads(read('jednani/skolska-rada.json'))['meetings'])
    KOMISE_SLUG = {'Sportovní komise': 'sportovni-komise', 'Kulturní komise': 'kulturni-komise',
                   'Stavebně-dopravní komise': 'stavebni-komise',
                   'Sbor pro občanské záležitosti': 'sbor', 'Školská rada': 'skolska-rada'}
    VYBOR_SLUG.update(KOMISE_SLUG)
    vybory = vybory + komise
    def slug(m):
        return f'{m["date"]}-{VYBOR_SLUG.get(m["type"]) or m["type"].lower()}'
    def nazev(m):
        return m['type'] if m.get('number') is None else f'{m["type"]} {m["number"]}/{m["year"]}'

    out = []
    # výbory zveřejňují zápisy se zpožděním, mezi nejnovějšími jednáními
    # Rady/ZM by se téměř neobjevily — proto poslední jednání každého zvlášť
    posledni_vybory = [max((m for m in vybory if m['type'] == t and m['date'] < dnes),
                           key=lambda m: m['date'], default=None) for t in VYBOR_SLUG]
    posledni_vybory = [m for m in posledni_vybory if m]
    if posledni_vybory:
        posledni_vybory.sort(key=lambda m: m['date'], reverse=True)
        out.append('  <h4>Kdy naposledy jednali</h4>\n  <ul class="dash-list">')
        for m in posledni_vybory:
            out.append(f'    <li><span><a href="/jednani/{slug(m)}/">{esc(nazev(m))}</a></span>'
                       f'<span class="rel-date" data-date="{m["date"]}">{esc(iso_to_cz(m["date"]))}</span></li>')
        out.append('  </ul>')
    return _dash_card('Výbory a komise', '/jednani/', 'Všechna jednání', '\n'.join(out), 'jednani', tag='h2')


def _spolek_odkazy(o, zdroje):
    """Veřejné odkazy spolku: pole `web` + zdroje z `sources` (sociální sítě
    a oficiální weby; rejstříky a podstránky se přeskočí). [(popisek, url)]"""
    from urllib.parse import urlparse
    SITE = {'facebook.com': 'Facebook', 'instagram.com': 'Instagram',
            'youtube.com': 'YouTube', 'tiktok.com': 'TikTok', 'x.com': 'X'}
    urls = [o['web']] if o.get('web') else []
    for sid in o.get('sources', []):
        z = zdroje.get(sid)
        if z and (sid.endswith(('-oficialni-web', '-facebook', '-instagram', '-youtube'))
                  or sid.startswith(('facebook-', 'instagram-', 'youtube-'))):
            urls.append(z['url'])
    out, videno = [], set()
    for u in urls:
        host = urlparse(u).netloc.lower().removeprefix('www.')
        if u.rstrip('/') in videno:
            continue
        videno.add(u.rstrip('/'))
        out.append((SITE.get(host, 'Web'), u))
    out.sort(key=lambda x: x[0] != 'Web')
    return out


def _dash_spolky():
    """Blok „Spolky z města“ na konci Domů: organizace typu `spolek` z
    lide/organizations.json; název vede na Lidi vyfiltrované podle spolku
    (jen má-li spolek v affiliations.json nějaké vazby), vpravo odkaz na web
    nebo Facebook spolku."""
    from urllib.parse import urlparse
    orgs = json.loads(read('lide/organizations.json'))['organizations']
    zdroje = json.loads(read('lide/sources.json'))['sources']
    s_vazbami = {a['organization_id'] for a in json.loads(read('lide/affiliations.json'))['affiliations']}
    spolky = sorted((o for o in orgs if o.get('type') == 'spolek'),
                    key=lambda o: o['short_name'].casefold())
    if not spolky:
        return ''
    out = ['  <ul class="dash-list dash-spolky">']
    for o in spolky:
        nazev = esc(o['short_name'])
        if o['id'] in s_vazbami:
            nazev = f'<a href="/lide/#lide?org={o["id"]}&amp;scope=all">{nazev}</a>'
        odkaz = ''.join(f'<a class="dash-spolky-web" href="{esc(u)}" target="_blank" rel="noopener">{j} ↗</a>'
                        for j, u in _spolek_odkazy(o, zdroje))
        out.append(f'    <li><span>{nazev}</span>{odkaz}</li>')
    out.append('  </ul>')
    return _dash_card('Spolky z města', '/lide/', 'Všichni lidé', '\n'.join(out), 'spolky', tag='h2')


ZM_DEN_CZ = ['v pondělí', 'v úterý', 've středu', 've čtvrtek', 'v pátek', 'v sobotu', 'v neděli']  # weekday() 0 = po


def _kdy_za(dny):
    """Doba do události: už dnes / už zítra / pozítří / za N dní / za N týdny.
    Stejná logika je v assets/common.js (přepočet v prohlížeči)."""
    if dny <= 0:
        return 'už dnes'
    if dny == 1:
        return 'už zítra'
    if dny == 2:
        return 'pozítří'
    if dny < 14:
        return f'za {dny} {"dny" if dny < 5 else "dní"}'
    return f'za {dny // 7} {"týdny" if dny < 35 else "týdnů"}'


def _zm_kdy(dny, weekday):
    """Titulek banneru zasedání: "Zasedání zastupitelstva už zítra" (doba zvýrazněná)."""
    return f'Zasedání zastupitelstva <mark class="banner-hl">{_kdy_za(dny)}</mark>'


def _volby_kdy(dny, probiha):
    """Titulek banneru voleb: "Volby do zastupitelstva města budou už zítra"
    (doba zvýrazněná), během hlasování "… právě probíhají"."""
    if probiha:
        return 'Volby do zastupitelstva města <mark class="banner-hl">právě probíhají</mark>'
    return f'Volby do zastupitelstva města budou <mark class="banner-hl">{_kdy_za(dny)}</mark>'


ICO_KAL = ('<svg class="kal-ico" viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" '
           'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<rect x="2" y="3" width="12" height="11" rx="1.5"/><path d="M2 6.5h12M5 1.5v3M11 1.5v3"/></svg>')
ICO_PIN = ('<svg class="kal-ico" viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" '
           'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<path d="M8 14.5s4.5-4.2 4.5-7.8a4.5 4.5 0 0 0-9 0C3.5 10.3 8 14.5 8 14.5z"/><circle cx="8" cy="6.7" r="1.6"/></svg>')
ICO_LUPA = ('<svg class="kal-ico" viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="6.8" cy="6.8" r="4.6"/><path d="M10.3 10.3L14 14"/></svg>')
ICO_YT = ('<svg class="kal-ico" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
          '<path fill="#FF0000" d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2C0 8.1 0 12 0 12s0 3.9.5 5.8a3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1c.5-1.9.5-5.8.5-5.8s0-3.9-.5-5.8z"/>'
          '<path fill="#fff" d="M9.6 15.6V8.4l6.2 3.6z"/></svg>')


def _volby_hlasy_karty(rok='2026', zdroj=None, vsichni=False):
    """Karty zvolených zastupitelů (hlasy, avatar s okrajem v barvě uskupení, jméno,
    šipka změny pořadí) místo tabulky osobních hlasů, seřazené podle hlasů, tak jak jsou
    v tabulce. Zdroj řádků: tabulka v content/volby<rok>.html (u 2026 s „vsichni“ celá
    tabulka 104 kandidátů); osoba se páruje s lide/people.json.
    Šipka = o kolik míst je kandidát ve výsledném pořadí uvnitř uskupení výš/níž než na
    kandidátní listině (pořadí zvolených a pak náhradníků). Zdroj pořadí: 2018 a 2022
    volby/<rok>/poradi.json (zápis o výsledku voleb); 2026 výpočet z hranice pro změnu
    pořadí (volby.gov.cz); 2014 není k dispozici (data ČSÚ mají jen zvolené) → bez šipek."""
    h = zdroj if zdroj is not None else read(f'content/volby{rok}.html')
    people = json.loads(read('lide/people.json'))['people']
    out = []
    radky = re.findall(r'<tr(?: class="([^"]*)")?><td>(\d+)</td><td><span class="swatch" style="background:var\(--party-([a-z0-9-]+)\);?"></span>(.*?)</td></tr>', h, flags=re.S)
    misto = {}  # (strana, číslo na kandidátce) -> [původní, konečné pořadí v uskupení]
    if rok == '2026':
        # kdo má aspoň „hranici pro změnu pořadí“ (údaj z volby.gov.cz u každé kandidátní
        # listiny, 11. 10. 2026), předbíhá ostatní a řadí se mezi sebou podle hlasů;
        # ostatní zůstávají v pořadí z kandidátky. Shoda ověřena s oficiálními sloupci
        # „Mandát“ a „Pořadí“ (náhradníci) u všech pěti listin.
        HRANICE = {'peckysrdcem': 172.7, 'nasepecky': 544.5, 'ods': 884.4, 'snk': 168.3, 'spd': 172.7}
        kandidati = {}
        for _, hl, s, n in radky:
            m = re.search(r'\((\d+)\.\)', n)
            if m:
                kandidati.setdefault(s, []).append((int(m.group(1)), int(hl)))
        for s, lst in kandidati.items():
            lst.sort()
            pred = sorted((x for x in lst if x[1] >= HRANICE[s]), key=lambda x: -x[1])
            zbytek = [x for x in lst if x[1] < HRANICE[s]]
            for k, (cislo, _) in enumerate(lst, 1):
                misto[(s, cislo)] = [k, None]
            for k, (cislo, _) in enumerate(pred + zbytek, 1):
                misto[(s, cislo)][1] = k
    elif (ROOT / f'volby/{rok}/poradi.json').exists():
        for s, lst in json.loads(read(f'volby/{rok}/poradi.json'))['strany'].items():
            for k, c in enumerate(sorted(x['n'] for x in lst), 1):
                misto[(s, c)] = [k, None]
            for k, x in enumerate(lst, 1):
                misto[(s, x['n'])][1] = k
    for trida, hlasu, strana, n in radky:
        if rok == '2026' and 'zvolen' not in n and not vsichni:
            continue
        m = re.search(r'\((\d+)\.\)', n)
        poradi = m.group(1) if m else None
        pred_txt, za = (n[:m.start()], n[m.end():]) if m else (n, '')
        jmeno_txt = re.sub(r'\s+', ' ', re.sub(r'<.*?>', '', pred_txt).replace('\xa0', ' ')).strip()
        if rok == '2026' and not vsichni:
            za = re.sub(r'<span class="tag">zvolen</span>', '', za)
        w = [x for x in jmeno_txt.split(',')[0].split() if not x.endswith('.')]
        shoda = _lide_podle_jmena(w[0], ' '.join(w[1:]))
        p = next((x for x in shoda if strana in x.get('tags', [])), shoda[0] if len(shoda) == 1 else None)
        fotky = (p or {}).get('photos') or []
        foto = next((f['url'] for f in fotky if str(f.get('year')) == rok), (fotky[0]['url'] if fotky else None))
        ini = esc(w[0][0] + w[-1][0])
        vnitrek = (f'<img src="{esc(foto)}" alt="" loading="lazy" width="56" height="56">' if foto
                   else f'<span class="vote-av-init" aria-hidden="true">{ini}</span>')
        av = f'<span class="vote-av" style="--org-c:var(--party-{strana});">{vnitrek}</span>'
        jm = n[:0] + (pred_txt if '<' in pred_txt else esc(jmeno_txt))
        jm = jm.strip()
        if p:
            jm = f'<a href="/lide/{esc(p["id"])}.html">{jm}</a>'
        if poradi:
            jm += f' <span class="vote-poradi">{poradi}. na kandidátce</span>'
        if za.strip():
            jm += ' ' + za.strip()
        sip = ''
        if poradi and (strana, int(poradi)) in misto:
            puvodni, konecne = misto[(strana, int(poradi))]
            rozdil = puvodni - konecne  # >0 = po započtení preferenčních hlasů je dál vpředu než na kandidátce
            if rozdil:
                smer, znak, slovo = ('up', '▲', 'výš') if rozdil > 0 else ('down', '▼', 'níž')
                sip = (f'<span class="vote-trend vote-trend--{smer}" title="Na kandidátce {puvodni}. v uskupení, po započtení preferenčních hlasů {konecne}. — '
                       f'o {abs(rozdil)} {"místo" if abs(rozdil) == 1 else "místa" if abs(rozdil) < 5 else "míst"} {slovo}">{znak} {abs(rozdil)}</span>')
        cls = 'vote-card' + (' vote-card--funkce' if trida and 'vol-funkce' in trida else '')
        out.append(f'<li class="{cls}"><span class="vote-num">{hlasu}</span>{av}<span class="vote-name">{jm}</span>{sip}</li>')
    return '<ol class="vote-cards">' + ''.join(out) + '</ol>'


def _zm_avatary():
    """Blok avatarů 21 nově zvolených zastupitelů (volby 2026) do banneru, v pořadí
    podle tabulky v content/volby2026.html (osobní hlasy). Bez fotky iniciálový
    kroužek; každý avatar odkazuje na kartu osoby v Lidech. Pořadí: starosta, místostarostové
    (nejdřív uvolněný), členové rady, ostatní zastupitelé podle osobních hlasů."""
    out = _zm_zvoleni_avatary(podle_funkci=True)
    if not out:
        return ''
    return ('<div class="banner-side"><p class="banner-side-title">Zastupitelé města</p>'
            f'<div class="banner-avatars">{"".join(out)}</div></div>')


def _avatar_html(cele, pid, foto, absent=False, title=None):
    """Jeden avatar zastupitele/radního (společný pro widgety Domů, Noviny a insta):
    fotka, jinak iniciály; odkaz na osobu v Lidech, když je pid známé."""
    title = title or cele
    if foto:
        vn = f'<img src="{esc(foto)}" alt="{esc(cele)}" loading="lazy" width="56" height="56">'
    else:
        w = cele.split(',')[0].split()
        vn = f'<span class="banner-av-init" aria-hidden="true">{esc(w[0][0] + w[-1][0])}</span>'
    cls = ' banner-av--absent' if absent else ''
    tag, attr = (('a', f' href="/lide/{esc(pid)}.html"') if pid else ('span', ''))
    return f'<{tag} class="banner-av{cls}"{attr} title="{esc(title)}" aria-label="{esc(title)}">{vn}</{tag}>'


def _zm_zvoleni_avatary(podle_funkci=False):
    """Seznam avatarů (HTML) 21 zvolených zastupitelů z voleb 2026, v pořadí podle
    osobních hlasů v content/volby2026.html. S podle_funkci=True napřed starosta,
    místostarostové (uvolněný první), členové rady a pak ostatní (hlasy se drží
    jako druhé kritérium)."""
    people = json.loads(read('lide/people.json'))['people']
    funkce = {}
    if podle_funkci:
        for a in json.loads(read('lide/affiliations.json'))['affiliations']:
            if a['organization_id'] != 'mesto-pecky' or not a.get('current'):
                continue
            poradi = {'starosta': 0, 'mistostarosta': 1, 'rada': 2}.get(a['role_type'])
            if poradi is None:
                continue
            if poradi == 1 and 'neuvolněn' in a['role']:
                poradi = 1.5
            funkce[a['person_id']] = min(funkce.get(a['person_id'], 9), poradi)
    radky = re.findall(r'<tr(?: class="([^"]*)")?><td>(\d+)</td><td><span class="swatch" style="background:var\(--party-([a-z0-9-]+)\);?"></span>(.*?)</td></tr>',
                       read('content/volby2026.html'), flags=re.S)
    out = []
    for _t, _hlasu, strana, n in radky:
        if 'zvolen' not in n:
            continue
        m = re.search(r'\((\d+)\.\)', n)
        jmeno = re.sub(r'\s+', ' ', re.sub(r'<.*?>', '', n[:m.start()] if m else n).replace('\xa0', ' ')).strip()
        w = [x for x in jmeno.split(',')[0].split() if not x.endswith('.')]
        shoda = _lide_podle_jmena(w[0], ' '.join(w[1:]))
        p = next((x for x in shoda if strana in x.get('tags', [])), shoda[0] if len(shoda) == 1 else None)
        fotky = (p or {}).get('photos') or []
        foto = next((f['url'] for f in fotky if str(f.get('year')) == '2026'), (fotky[0]['url'] if fotky else None))
        out.append((funkce.get(p['id'], 9) if p else 9, len(out), _avatar_html(jmeno, p['id'] if p else None, foto)))
    return [h for _f, _i, h in sorted(out)]


# Témata, o kterých se na zastupitelstvu historicky jedná nejdéle (medián/průměr
# délky bodu z jednani/pecky-jednani.json, zasedání s videozáznamem). Slouží
# k výběru bodů do řádku "Bude se jednat o …" v banneru: (regex nad názvem bodu,
# fráze ve 6. pádu, váha ~ průměrná délka v minutách). Procedurální body
# (volba komisí, program, kontrola usnesení, diskuse, úkoly) se vynechávají.
ZM_TEMATA = [
    (r'tělocvičn', 'tělocvičně', 27),
    (r'úvěr', 'úvěru', 25),
    (r'^rozpočet \d{4}', None, 25),          # fráze se doplní z roku
    (r'\b(dodatek|dodatku|sod|smlouv)', 'dodatku ke smlouvě', 9),
    (r'rozpočtov\w+ opatření', 'rozpočtových opatřeních', 8),
    (r'pozemk', 'pozemcích', 6),
    (r'dotac', 'dotacích', 4),
]


def _zm_hot(m):
    """Řádek "🔥 Bude se jednat o …" z nejdelších témat na programu (max. 3,
    od nejdelšího) nebo '' když pozvánka žádné takové téma neobsahuje."""
    nalezeno = {}
    for a in m.get('agenda') or []:
        t = a['t'].lower()
        for rx, fraze, vaha in ZM_TEMATA:
            hit = re.search(rx, t)
            if not hit:
                continue
            if fraze is None:
                fraze = f'rozpočtu na rok {hit.group(0)[-4:]}'
            nalezeno[fraze] = max(nalezeno.get(fraze, 0), vaha)
    temata = sorted(nalezeno, key=lambda f: -nalezeno[f])[:3]
    if not temata:
        return ''
    text = ', '.join(temata[:-1]) + (' a ' if len(temata) > 1 else '') + temata[-1]
    return f'<p class="banner-hot">🔥 Bude se jednat o {esc(text)}</p>'


def _bez_cisel_usneseni(t):
    """Pro sociální sítě: odstraní čísla usnesení (UR-377-40/22, UZ-35-6/26) z textu."""
    c = r'U[ZR]-\d+-\d+/\d+'
    t = re.sub(r'\s*\((?:(?:úkol|usnesení)\s+)?' + c + r'(?:\s*(?:,|;|a)\s*' + c + r')*\)', '', t)           # "(UR-1-2/24)" / "(úkol UR-…)"
    t = re.sub(c + r'(?:\s+a\s+' + c + r')+', 'UZ-X', t)          # "UR-1 a UR-2" → jeden zástupný znak
    t = re.sub(r'\s*,?\s*(?:úkol(?:u)?\s+)?(?:' + c + r'|UZ-X)', '', t)   # holé číslo v textu
    t = re.sub(r'\s*\(\s*\)', '', t)                              # zbylé prázdné závorky
    return re.sub(r'\s{2,}', ' ', t).strip()


def _jednani_temata(m, zapis=False):
    """Výběr témat jednání Rady/ZM (markdown s `**tučným**`): blok „Nejdůležitější témata“
    ze souboru shrnutí, jinak (bez zápisu) program z pozvánky. Společné pro insta.json
    a banner příštího zastupitelstva na Domů."""
    kdo = 'zastupitelstvo' if m['type'] == 'Zastupitelstvo' else 'rada'
    cesta = f'jednani/shrnuti/{m["date"]}-{kdo}.md'
    if (ROOT / cesta).exists():
        blok = re.search(r'^##\s+Nejdůležitější témata\s*\n(.*?)(?=^##\s|\Z)', read(cesta), re.S | re.M)
        return re.findall(r'^\d+\.\s+(.+)$', blok.group(1), re.M) if blok else []
    return [] if zapis else _temata_z_programu(m, 5)


def _zm_temata_li(m):
    """Položky <li> bodů jednání v banneru příštího zastupitelstva: jen tučný název bodu,
    bez vysvětlivky za pomlčkou. Společné pro Domů a insta.json (budoucí zastupitelstvo)."""
    pol = _jednani_temata(m)
    nazvy = [re.match(r'\*\*(.+?)\*\*', t).group(1) if t.startswith('**') else t for t in map(_bez_cisel_usneseni, pol)]
    return ''.join(f'<li><strong>{_zvyrazni(esc(n))}</strong></li>' for n in nazvy)


def _zm_temata(m):
    """Výběr bodů jednání v banneru příštího zastupitelstva (stejný jako v insta.json)."""
    li = _zm_temata_li(m)
    return f'<ul class="banner-topics">{li}</ul>' if li else ''


def _zm_akce(m, odkaz):
    """Tlačítka banneru: hlavní CTA "Živé vysílání…" (jen je-li známý odkaz na
    livestream), vedle něj odkaz na program jednání (jen je-li znám z pozvánky)
    ."""
    out = []
    live = (m.get('links') or {}).get('livestream')
    if live:
        out.append(f'<a class="banner-cta" href="{esc(live)}" target="_blank" rel="noopener">'
                   f'{ICO_YT}Živé vysílání{" od " + esc(m["time"]) if m.get("time") else ""}</a>')
    if m.get('agenda'):
        out.append(f'<a class="banner-link" href="{odkaz}">Program jednání</a>')
    return f'<div class="banner-actions">{"".join(out)}</div>' if out else ''


def _zm_sdileni(m):
    """Ikona sdílení (obrázek jednání pro sociální sítě) v pravém dolním rohu banneru."""
    return (f'<a class="banner-share banner-share--roh" href="/jednani/insta.html#zastupitelstvo-{m["date"]}" title="Obrázek jednání pro sociální sítě" aria-label="Sdílet jednání jako obrázek">'
            '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/></svg></a>')


def _zm_poznamky():
    """Odrážky pod bannerem příštího zasedání: veřejnost, živý přenos, dotazy.
    Telefon je mobil tajemnice z `lide/people.json` (uvádí ho pozvánky ZM
    jako kontakt v době zasedání)."""
    osoby = json.loads(read('lide/people.json'))['people']
    tel = next((c.strip() for o in osoby if o['id'] == 'nepovimovap'
                for c in o.get('phone', '').split('·')[1:]), '')
    cislo = tel.replace('+420', '').strip()
    tel_html = (f' telefonicky na <a href="tel:{tel.replace(" ", "")}">{esc(cislo)}</a>' if tel else '')
    return ('<ul class="banner-points">'
            '<li>Jednání je veřejné, můžete jej osobně navštívit.</li>'
            '<li>Jednání se přenáší živě online (a bude dostupný záznam).</li>'
            f'<li>Dotazy můžete pokládat pomocí chatu na YouTube, případně{tel_html}.</li>'
            '</ul>')


def _dash_zastupitelstvo(dnes):
    """Samostatný widget na úplném začátku Domů: ohlášené zastupitelstvo
    (jen ZM, ne Rada) a nejbližší volby z kalendáře. Vrací dvojici
    (banner zasedání, banner voleb); banner voleb se vkládá do bento mřížky.
    Chybějící část je ''.
    Budoucí ZM se vypíše víc (rezerva), common.js ukáže první, které ještě
    neproběhlo, a nezbyde-li žádná položka, schová celý widget - neshnije
    mezi buildy."""
    from datetime import date as _date, timedelta
    meetings = json.loads(read('jednani/pecky-jednani.json'))['meetings']
    zm = sorted((m for m in meetings if m['type'] == 'Zastupitelstvo' and m['date'] >= dnes),
                key=lambda m: m['date'])[:3]
    events = json.loads(read('kalendar/udalosti.json'))['events']
    def _volby_do(e):
        # banner voleb se drží do ustavujícího zasedání = první zastupitelstvo po konci voleb
        # (poslední den zobrazení je den zasedání); dokud není v datech jednání, zůstává bez konce
        konec = e.get('date_end') or e['date']
        po_volbach = sorted(m['date'] for m in meetings if m['type'] == 'Zastupitelstvo' and m['date'] > konec)
        return po_volbach[0] if po_volbach else '2099-12-31'
    volby = sorted((e for e in events if e['category'] == 'volby' and _volby_do(e) >= dnes),
                   key=lambda e: e['date'])[:1]
    po = ''   # pruh „Zastupitelstvo proběhlo“ se na Domů nezobrazuje (duplicita s widgetem „Ze zastupitelstva“)
    if not zm and not volby and not po:
        return '', ''
    avatary = _zm_avatary()
    out = ['<div class="dash-zm">'] if zm else []
    out_v = []
    if zm:
        out.append('  <ul class="dash-list banner banner--slate" data-max="1">')
    for i, m in enumerate(zm):
        den = ['Pondělí', 'Úterý', 'Středa', 'Čtvrtek', 'Pátek', 'Sobota', 'Neděle'][_date.fromisoformat(m['date']).weekday()]
        kdy = f'{den}, {iso_to_cz(m["date"])}' + (f' v {m["time"]}' if m.get('time') else '')
        odkaz = f'/jednani/{m["date"]}-zastupitelstvo/'
        dny = (_date.fromisoformat(m['date']) - _date.fromisoformat(dnes)).days
        # výchozí text z doby buildu; common.js ho v prohlížeči přepočítá
        za = _zm_kdy(dny, _date.fromisoformat(m['date']).weekday())
        misto = (f'<span class="banner-meta-item">{ICO_PIN}<span>{esc(m["venue"].split(",")[0].strip())}</span></span>'
                 if m.get('venue') else '')
        out.append(f'    <li data-until="{m["date"]}"{" hidden" if i else ""}>'
                   f'<div class="banner-body">'
                   f'<h3 class="banner-title"><span class="dash-zm-kdy">{za}</span></h3>'
                   f'<p class="banner-meta"><span class="banner-meta-item">{ICO_KAL}<span>{esc(kdy)}</span></span>{misto}</p>'
                   f'{_zm_hot(m)}{_zm_temata(m)}{_zm_akce(m, odkaz)}</div>'
                   f'{avatary}'
                   f'{_zm_poznamky()}{_zm_sdileni(m)}</li>')
    if zm:
        out.append('  </ul>')
        out.append('</div>')
    for e in volby:
        konec = e.get('date_end') or e['date']
        konec2 = _volby_do(e)
        dny = (_date.fromisoformat(e['date']) - _date.fromisoformat(dnes)).days
        rozsah = (f'{int(e["date"][8:])}.–{iso_to_cz(konec)}' if konec != e['date'] else iso_to_cz(e['date']))
        dnu = ['Pondělí', 'Úterý', 'Středa', 'Čtvrtek', 'Pátek', 'Sobota', 'Neděle']
        d1, d2 = _date.fromisoformat(e['date']), _date.fromisoformat(konec)
        dny_txt = (dnu[d1.weekday()] if d1 == d2 else
                   f'{dnu[d1.weekday()]} a {dnu[d2.weekday()].lower()}' if (d2 - d1).days == 1 else
                   f'{dnu[d1.weekday()]} až {dnu[d2.weekday()].lower()}')
        out_v.append(f'<div class="dash-zm dash-zm--volby">\n  <ul class="dash-zmpo-list">\n    <li data-until="{konec2}">'
                   f'<a class="dash-zmpo-link dash-zmpo-link--slate" href="/volby/2026/">'
                   f'<span class="zmpo-text"><strong>Zastupitelé pro období 2026–2030</strong></span>'
                   f'<span class="zmpo-sipka">→</span></a></li>\n  </ul>\n</div>')
    return '\n'.join(out + ([po] if po else [])), '\n'.join(out_v)


def _rel_minule(dny):
    """Záloha textu chipu minulého data bez JS; stejná logika jako relDatum()
    v assets/datum.js (common.js ji v prohlížeči přepočítá)."""
    if dny <= 0:
        return 'dnes'
    if dny == 1:
        return 'včera'
    if dny == 2:
        return 'předevčírem'
    if dny <= 7:
        return f'před {dny} dny'
    if dny < 14:
        return 'minulý týden'
    if dny < 28:
        return f'před {dny // 7} týdny'
    if dny < 60:
        return 'před měsícem'
    if dny < 365:
        return f'před {max(2, int(dny / 30.4))} měsíci'
    return 'před rokem' if dny < 730 else f'před {max(2, int(dny / 365.25))} lety'


def _beze_zmeny(s):
    return s


def _bez_diakritiky(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


@lru_cache(maxsize=None)
def _index_jmen(norm):
    """Osoby z lide/people.json podle (křestní, příjmení): zvlášť dnešní a dřívější příjmení."""
    dnesni, drivejsi = {}, {}
    for x in _data('lide/people.json')['people']:
        jmeno = norm(x['first_name'])
        for index, prijmeni in ((dnesni, [x['last_name']]), (drivejsi, x.get('former_last_names') or [])):
            for klic in {(jmeno, norm(re.sub(r'\s+(?:ml|st)\.$', '', ln))) for ln in prijmeni}:
                index.setdefault(klic, []).append(x)
    return dnesni, drivejsi


def _lide_podle_jmena(krestni, prijmeni, norm=_beze_zmeny):
    """Osoby se jménem „křestní příjmení“ (bez ml./st.). Nenajde-li se nikdo pod dnešním
    příjmením, hledá se i dřívější (`former_last_names`), které stojí ve starších zdrojích."""
    dnesni, drivejsi = _index_jmen(norm)
    return dnesni.get((krestni, prijmeni)) or drivejsi.get((krestni, prijmeni)) or []


def _rada_avatary(m, people, aff, zm=False, odkazy=True):
    """Avatary radních u jednání rady: z docházky (přítomní, za oddělovačem
    omluvení/nepřítomní), u jednání bez docházky podle funkcí platných k datu."""
    norm = _bez_diakritiky
    poradi = {'starosta': 0, 'mistostarosta': 1, 'rada': 2}
    if zm:
        poradi['zastupitel'] = 2  # bez docházky (budoucí jednání) všichni zastupitelé platní k datu
    datum = m['date']
    role = {}
    for a in aff:
        # vazba bez začátku i konce (např. dříve doložený místostarosta, jehož
        # funkce nejde datovat) neplatí „k datu“, jen když je označená jako současná
        if not a.get('from') and not a.get('to') and not a.get('current'):
            continue
        if (a['organization_id'] == 'mesto-pecky' and a['role_type'] in poradi and (not a.get('from') or a['from'] <= datum)
                and (not a.get('to') or datum <= a['to'])):
            role[a['person_id']] = min(role.get(a['person_id'], 9), poradi[a['role_type']])

    def najdi(jmeno):
        jmeno = re.split(r'\s+-\s+', jmeno)[0].split(',')[0]   # bez titulů za čárkou (LL.M.)
        t = [x for x in re.split(r'\s+', jmeno.replace('\xa0', ' ')) if x and '.' not in x]
        if len(t) < 2:
            return None
        klic = (norm(t[-2]), norm(t[-1]))
        # shoda křestní jméno + příjmení (bez ml./st.); při více osobách stejného jména
        # (ml./st., jmenovci) vyhrává ta s funkcí platnou k datu jednání, pak ta s fotkou
        shoda = [x['id'] for x in _lide_podle_jmena(*klic, norm)]
        if not shoda:
            return None
        return min(shoda, key=lambda pid: (pid not in role, not (people[pid].get('photos')), pid))

    def avatar(jmeno, pid, absent=False, nota=''):
        p = people.get(pid)
        cele = f'{p["first_name"]} {p["last_name"]}' if p else re.sub(r'^(?:(?:Ing|Mgr|Bc|MUDr|JUDr|PhDr)\.\s*)+', '', jmeno.replace('\xa0', ' ')).strip()
        title = cele + (f' ({nota})' if nota else '')
        foto = ((p or {}).get('photos') or [{}])[0].get('url')
        return _avatar_html(cele, pid if odkazy else None, foto, absent, title)

    att = m.get('attendance') or {}
    if att.get('present_names') or att.get('absent_names'):
        pritomni = [(n, najdi(n)) for n in att.get('present_names') or []]
        nepritomni = [(x['name'], najdi(x['name']), x.get('note') or '') for x in att.get('absent_names') or []]
        pritomni.sort(key=lambda it: role.get(it[1], 3))
        out = ''.join(avatar(n, pid) for n, pid in pritomni)
        if pritomni and nepritomni:
            out += '<span class="banner-av-sep" aria-hidden="true"></span>'
        out += ''.join(avatar(n, pid, True, nota) for n, pid, nota in nepritomni)
    else:
        lide = sorted((pid for pid in role if pid in people),
                      key=lambda pid: (role[pid], people[pid]['last_name'], people[pid]['first_name']))
        out = ''.join(avatar('', pid) for pid in lide)
    return f'<div class="banner-avatars rada-avatars">{out}</div>' if out else ''


def _temata_z_programu(m, kolik=3):
    """Témata jednání z programu (pro jednání bez souboru shrnutí, typicky jen s pozvánkou):
    první věcné body v pořadí programu, bez rutinních (schválení programu, kontrola usnesení,
    diskuse, úkoly, různé) a bez volby pracovních komisí. Tvar `**Název** — předkládá X.`."""
    rutina = ('Volba pracovních komisí', 'Schválení programu', 'Kontrola plnění usnesení',
              'Diskuse', 'Úkoly vyplývající', 'Různé', 'Informace vedení města')
    body = [b for b in m.get('agenda') or []
            if not b.get('routine') and not b['t'].startswith(rutina)]
    return [f'**{b["t"].rstrip(".")}**' + (f' — předkládá {b["predkladatel"]}.' if b.get('predkladatel') else '')
            for b in body[:kolik]]


MESICE_2P = ('ledna', 'února', 'března', 'dubna', 'května', 'června', 'července',
             'srpna', 'září', 'října', 'listopadu', 'prosince')


def _datum_cz(iso):
    """'2026-11-04' -> '4. listopadu 2026'."""
    y, m, d = (int(x) for x in iso.split('-'))
    return f'{d}. {MESICE_2P[m - 1]} {y}'


DNY_V_TYDNU = ('pondělí', 'úterý', 'středa', 'čtvrtek', 'pátek', 'sobota', 'neděle')


def _den_v_tydnu(iso):
    """'2026-11-30' -> 'pondělí'."""
    from datetime import date
    return DNY_V_TYDNU[date.fromisoformat(iso).weekday()]


# v záhlaví karty jednání na Domů: do kolika dní zpětně se ukazuje stáří slovně a název dne v týdnu
ZAZNAM_STARI_MAX = 14
ZAZNAM_DEN_MAX = 7


def _rel_budouci(n):
    """Počet dní do jednání -> text chipu (shodně s relBudouci() v assets/datum.js)."""
    if n <= 0:
        return 'dnes'
    if n == 1:
        return 'zítra'
    if n == 2:
        return 'pozítří'
    if n < 14:
        return f'za {n} {"dny" if n < 5 else "dní"}'
    if n < 60:
        return f'za {n // 7} {"týdny" if n < 35 else "týdnů"}'
    k = int(n / 30.4)
    return f'za {k} {"měsíce" if n < 152 else "měsíců"}'


def _insta_avatary(m, people, aff, zm):
    """Avatary jednání pro insta.json. Zastupitelstvo od ustavujícího zasedání 2026
    bez docházky (budoucí) = nově zvolení z voleb 2026, jinak jako ve widgetu na Domů."""
    att = m.get('attendance') or {}
    if zm and m['date'] >= '2026-11-04' and not (att.get('present_names') or att.get('absent_names')):
        av = ''.join(_zm_zvoleni_avatary(podle_funkci=True))
        return f'<div class="banner-avatars rada-avatars">{av}</div>' if av else ''
    return _rada_avatary(m, people, aff, zm)


def _jednani_insta_json():
    """Data pro /jednani/insta.html (obrázek jednání na sociální sítě): pro každou radu
    a zastupitelstvo s tématy (soubor shrnutí, jinak program z pozvánky) hotový HTML
    seznam témat jako ve widgetech „Z rady města“ / „Ze zastupitelstva“ na Domů.
    Klíč = id jednání (`rada-RRRR-MM-DD`, `zastupitelstvo-RRRR-MM-DD`)."""
    from datetime import date, timedelta
    meetings = json.loads(read('jednani/pecky-jednani.json'))['meetings']
    people = {p['id']: p for p in json.loads(read('lide/people.json'))['people']}
    aff = json.loads(read('lide/affiliations.json'))['affiliations']
    out = {}
    for m in meetings:
        if m['type'] not in ('Rada', 'Zastupitelstvo'):
            continue
        zm = m['type'] == 'Zastupitelstvo'
        kdo = 'zastupitelstvo' if zm else 'rada'
        zapis = (m.get('links') or {}).get('minutes')
        pol = _jednani_temata(m, bool(zapis))
        if not pol:
            continue
        li = ''.join('<li>' + _odkaz_parcely(_zvyrazni(re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', esc(_bez_cisel_usneseni(t))))) + '</li>' for t in pol)
        out[f'{kdo}-{m["date"]}'] = {
            'druh': kdo, 'number': m.get('number'), 'year': m.get('year'), 'date': m['date'],
            'time': m.get('time') or '', 'venue': (m.get('venue') or '').split(',')[0].strip(),
            'zapis': bool(zapis), 'temata': li,
            'video': bool((m.get('links') or {}).get('youtube')),
            'avatary': _insta_avatary(m, people, aff, zm),
        }
        # budoucí jednání: texty jako v banneru příštího zasedání na Domů (stránka je použije, dokud jednání neproběhlo)
        if m['date'] >= (date.today() - timedelta(days=7)).isoformat():
            out[f'{kdo}-{m["date"]}']['dom'] = {
                'temata': _zm_temata_li(m) if zm else '',
                'live': bool((m.get('links') or {}).get('livestream')) and zm,
            }
    (ROOT / 'jednani' / 'insta.json').write_text(
        json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')


def _zvyrazni(html):
    """Zvýraznění v tématech jednání: jen ručně označené `==text==` ve shrnutí se obalí do
    `<mark>` (žluté pozadí, viz `.banner mark`). Co a jak značit (nejvýš jedno na bod, jen
    důležité údaje): jednani/INSTRUKCE-shrnuti-schuzky.md, §1b."""
    return re.sub(r'==(.+?)==', r'<mark>\1</mark>', html)


def _odkaz_parcely(html):
    """Zmínky „parc. č. 359/27“ v tématech banneru odkážou na detail parcely v Nahlížení
    do KN. Stejné pravidlo jako `jLinkParcely()` v `content/jednani.html`: plochá mapa
    `jednani/parcely-odkazy.json` (číslo bez jednoznačného katastru v ní není, takové
    zůstane textem), odkaz nese jen číslo parcely."""
    mapa = json.loads(read('jednani/parcely-odkazy.json')).get('parcely') or {}

    def _odkaz(num):
        url = mapa.get(num)
        if not url:
            return num
        return (f'<a href="{url}" target="_blank" rel="noopener" '
                f'title="Detail parcely {num} na Nahlížení do KN (VDP) ↗">{num}</a>')

    def _nahrad(m):
        dalsi = re.sub(r'\d{1,5}/\d{1,3}', lambda x: _odkaz(x.group(0)), m.group(3))
        return m.group(1) + _odkaz(m.group(2)) + dalsi
    return re.sub(r'(parc\.\s*(?:č\.\s*)?)(\d{1,5}(?:/\d{1,3})?)((?:\s*(?:,|a(?![^\W\d_]))\s*(?:č\.\s*)?\d{1,5}/\d{1,3}(?![\d/])'
                  r'(?!\s*(?:ideál|id\.|podíl|spoluvlast|z\s+celku)))*)', _nahrad, html, flags=re.I)


def _zaznam_chipy(m, obdobi):
    """Řádek nad názvem v záhlaví karty jednání: stáří (u budoucího „za N dní“; u jednání
    starších než ZAZNAM_STARI_MAX dní chybí), datum,
    a nakonec „Ustavující zasedání“ s nápovědou (stejná značka jako jUstavujiciHtml() v assets/helpers.js)."""
    from datetime import date
    rozdil = (date.fromisoformat(m['date']) - date.today()).days
    out = []
    if rozdil >= 0:
        # v den konání je za „Dnes“ čas; text přepočítá common.js (data-cas)
        cas = esc(m.get('time') or '')
        text = _rel_budouci(rozdil) + (f', {cas}' if rozdil == 0 and cas else '')
        data_cas = f' data-cas="{cas}"' if cas else ''
        out.append(f'<span class="tag probiha fut-chip" data-date="{m["date"]}"{data_cas}>{text}</span>')
    elif -rozdil <= ZAZNAM_STARI_MAX:
        # data-max-stari: stránka bez nového buildu chip po uplynutí lhůty skryje sama
        out.append(f'<span class="tag rel-chip" data-date="{m["date"]}" '
                   f'data-max-stari="{ZAZNAM_STARI_MAX}">{_rel_minule(-rozdil)}</span>')
    den = ''
    if -rozdil <= ZAZNAM_DEN_MAX:
        den = (f'<span class="zaznam-den" data-date="{m["date"]}" data-max-stari="{ZAZNAM_DEN_MAX}">'
               f'{_den_v_tydnu(m["date"])} </span>')
    out.append(f'<span class="tag zaznam-datum">{den}{_datum_cz(m["date"])}</span>')
    o = next((o for o in obdobi if o['date'] == m['date']), None)
    if m['type'] == 'Zastupitelstvo' and o:
        v = o.get('volby') or {}
        out.append('<span class="tag tag-ustavujici ustav-btn" role="button" tabindex="0" aria-expanded="false" '
                   f'aria-label="Ustavující zasedání: co to je" data-rok="{esc(str(v.get("rok", "")))}" '
                   f'data-termin="{esc(v.get("termin", ""))}">Ustavující zasedání<span class="ustav-q" aria-hidden="true">?</span></span>')
    return f'<p class="zaznam-chipy">{"".join(out)}</p>'


# místo konání rady ve tvaru „kde“ (6. pád) pro kartu budoucího jednání na Domů
MISTO_V = {'obřadní síň': 'v obřadní síni'}


def _zaznam_video(m):
    """Malý chip „Video“ nad avatary karty jednání; pravidlo jako uVideoChip() v content/usneseni.html:
    jen zastupitelstvo, links.youtube, jinak links.livestream."""
    links = m.get('links') or {}
    video = m['type'] == 'Zastupitelstvo' and (links.get('youtube') or links.get('livestream'))
    if not video:
        return ''
    return (f'<a class="tag zaznam-video" href="{esc(video)}" target="_blank" rel="noopener">'
            '<img src="/img/favicons/youtube-com.png" alt="" width="13" height="13" loading="lazy">Video</a>')


def _zaznam_video_cta(m):
    """Obrysové kulaté tlačítko „Video na YouTube“ za tlačítkem „Detail jednání“ na kartě jednání
    (stejné pravidlo jako _zaznam_video: jen zastupitelstvo, links.youtube, jinak links.livestream)."""
    links = m.get('links') or {}
    video = m['type'] == 'Zastupitelstvo' and (links.get('youtube') or links.get('livestream'))
    if not video:
        return ''
    return (f'<a class="banner-cta banner-cta--outline zaznam-video-cta" href="{esc(video)}" target="_blank" rel="noopener">'
            '<img src="/img/favicons/youtube-com.png" alt="" width="18" height="18" loading="lazy">Video na YouTube'
            '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M9 2.5h4.5V7M13.5 2.5 7 9M12 9.5v3a1 1 0 0 1-1 1H3.5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h3"/></svg></a>')


def _zaznam_bod(t):
    """Bod karty jednání na Domů: tučný název; popis (část za pomlčkou nebo dvojtečkou, s velkým
    počátečním písmenem) stejně velkým netučným písmem hned za názvem na stejném řádku, oddělený dvojtečkou."""
    t = _bez_cisel_usneseni(t)
    m = re.match(r'^\*\*(.+?)\*\*\s*(?:[—–:]\s*)?(.*)$', t, re.S)
    nazev, popis = (m.group(1).rstrip(':'), m.group(2).strip()) if m else (t.replace('**', ''), '')
    if popis:
        i = 2 if popis.startswith('==') else 0
        popis = popis[:i] + popis[i:i + 1].upper() + popis[i + 1:]
    if popis:   # dvojtečka patří k názvu; tečka na konci názvu by před ní překážela
        html = f'<strong>{esc(nazev.rstrip(" ."))}:</strong> <span class="zaznam-popis">{esc(popis)}</span>'
    else:
        html = f'<strong>{esc(nazev)}</strong>'
    return '<p>' + _odkaz_parcely(_zvyrazni(re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html))) + '</p>'


def _odkazy_na_jednani(html, jednani):
    """Zmínky „RM 36/2026“ a „ZM 25. 11. 2026“ -> odkaz na jednání; obdoba jLinkRefs() v helpers.js.
    Zmínky usnesení „UR-345-41/26“ / „UZ-35-6/26“ (jen celé číslo; jednání, na kterém bylo usnesení
    přijato, se hledá kvůli ověření) -> odkaz na detail usnesení v sekci Usnesení
    (/usneseni/#UZ-35-6/26); tak je to v článku jednání.
    Co se v datech nenajde, zůstane textem."""
    typ = {'ZM': 'Zastupitelstvo', 'RM': 'Rada', 'UZ': 'Zastupitelstvo', 'UR': 'Rada'}

    def nahrad(x):
        if x.group('ur'):
            t, kde = typ[x.group('ur')], lambda m: m.get('number') == int(x.group('uc')) and m['date'][2:4] == x.group('ur_rok')
        elif x.group('cislo'):
            t, kde = typ[x.group('druh')], lambda m: m.get('number') == int(x.group('cislo')) and m['date'][:4] == x.group('rok')
        else:
            iso = f'{x.group("r")}-{int(x.group("mes")):02d}-{int(x.group("den")):02d}'
            t, kde = typ[x.group('druh')], lambda m: m['date'] == iso
        m = next((m for m in jednani if m['type'] == t and kde(m)), None)
        if not m:
            return x.group(0)
        if x.group('ur'):
            return f'<a href="/usneseni/#{x.group(0)}">{x.group(0)}</a>'
        return f'<a href="/jednani/{m["date"]}-{"rada" if t == "Rada" else "zastupitelstvo"}/">{x.group(0)}</a>'

    return re.sub(r'\b(?:(?P<ur>U[RZ])-\d+-(?P<uc>\d{1,2})/(?P<ur_rok>\d{2})|(?P<druh>ZM|RM) (?:(?P<cislo>\d{1,2})/(?P<rok>20\d\d)|(?P<den>\d{1,2})\. (?P<mes>\d{1,2})\. (?P<r>20\d\d)))\b',
                  nahrad, html)


def _jednani_detail_json():
    """Data pro témata v detailu jednání (/jednani/), do
    jednani/detail-shrnuti.json: {id jednání (hash): {'temata': html}}.
    Témata: blok „Nejdůležitější témata“ ze souboru shrnutí (stejné odrážky jako karta na
    Domů), rada a zastupitelstvo bez souboru i zápisu mají program z pozvánky."""
    jednani = json.loads(read('jednani/pecky-jednani.json'))['meetings']
    vsechna = {}
    for m in jednani:
        kdo = 'zastupitelstvo' if m['type'] == 'Zastupitelstvo' else 'rada'
        vsechna[f'{kdo}-{m["date"]}'] = m
    for fn in ('komise', 'vybory', 'skolska-rada'):
        for m in json.loads(read(f'jednani/{fn}.json'))['meetings']:
            vsechna[m['id']] = m
    out = {}
    for jid, m in sorted(vsechna.items()):
        datum, typ = jid[-10:], jid[:-11]
        cesta = f'jednani/shrnuti/{datum}-{typ}.md'
        zapis = (m.get('links') or {}).get('minutes')
        md = read(cesta) if (ROOT / cesta).exists() else ''
        blok = re.search(r'^##\s+Nejdůležitější témata\s*\n(.*?)(?=^##\s|\Z)', md, re.S | re.M)
        pol = re.findall(r'^\d+\.\s+(.+)$', blok.group(1), re.M) if blok else []
        if not md and not zapis and typ in ('rada', 'zastupitelstvo'):
            pol = _temata_z_programu(m)
        if pol:
            out[jid] = {'temata': ''.join(_zaznam_bod(t) for t in pol)}
        clanek = _zaznam_shrnuti(m, typ, jen_telo=True) if md else ''
        if clanek:   # článek v bílé kartě pod názvem v detailu jednání
            out.setdefault(jid, {})['clanek'] = clanek
    (ROOT / 'jednani' / 'detail-shrnuti.json').write_text(
        json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')


JEDNANI_TYP_SLUG = {
    'Rada': 'rada', 'Zastupitelstvo': 'zastupitelstvo',
    'Finanční výbor': 'financni-vybor', 'Kontrolní výbor': 'kontrolni-vybor',
    'Sportovní komise': 'sportovni-komise', 'Kulturní komise': 'kulturni-komise',
    'Stavebně-dopravní komise': 'stavebni-komise',
    'Pracovní skupina pro oslavy 100 let': 'pracovni-skupina',
    'Sbor pro občanské záležitosti': 'sbor', 'Školská rada': 'skolska-rada'}
# zdrojové soubory jednání (pořadí = přednost při shodě id, shody ale nejsou)
JEDNANI_ZDROJE = ('pecky-jednani', 'vybory', 'komise', 'skolska-rada', 'starsi-jednani', 'noviny-jednani')
# pole, která zůstávají v záznamu pro seznam (sbalená karta); ostatní je jen v data.json jednání
JEDNANI_SEZNAM_POLE = (
    'uuid', 'type', 'group', 'bodies', 'number', 'year', 'date', 'label', 'time', 'time_end', 'venue',
    'duration_seconds', 'links', 'doc_kind', 'doc_title', 'source', 'ocr', 'file', 'posted')
JEDNANI_ATTENDANCE_POLE = ('present', 'total', 'present_names', 'absent_names', 'arrived_late', 'left_early')
JEDNANI_SLOZKA_RE = re.compile(r'^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$')


def _zapis_json_pokud_zmeneno(cesta, data):
    """Zapíše JSON (kompaktně), jen když se obsah liší — kvůli gitu a času buildu. Vrací True při zápisu."""
    text = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    if cesta.exists() and cesta.read_text(encoding='utf-8') == text:
        return False
    cesta.parent.mkdir(parents=True, exist_ok=True)
    cesta.write_text(text, encoding='utf-8')
    return True


def _jednani_id(zdroj, m):
    """Nové id jednání „RRRR-MM-DD-typ“ a staré id (hash odkazů /jednani/#typ-RRRR-MM-DD)."""
    if m.get('id'):
        legacy = m['id']
    else:
        legacy = f'{JEDNANI_TYP_SLUG[m["type"]]}-{m["date"]}'
    typ = legacy[:-11]
    if not legacy.endswith(m['date']) or not typ:
        raise SystemExit(f'Jednání {zdroj}: id „{legacy}“ nekončí datem {m["date"]}')
    return f'{m["date"]}-{typ}', legacy


def _jednani_zaznam_seznamu(jid, legacy, zdroj, m, ma_temata):
    z = {'id': jid, 'legacy_id': legacy, 'zdroj_dat': zdroj}
    for k in JEDNANI_SEZNAM_POLE:
        if k in m:
            z[k] = m[k]
    a = m.get('attendance')
    if a:
        z['attendance'] = {k: a[k] for k in JEDNANI_ATTENDANCE_POLE if k in a}
    res = m.get('resolutions') or []
    if res:
        z['n_usneseni'] = len(res)
        z['n_prijato'] = sum(1 for r in res if r.get('adopted'))
        # zápis hlasování neuvádí (adopted chybí nebo null) — štítek „N usnesení v zápisu“ u výborů a komisí
        z['n_bez_vysledku'] = sum(1 for r in res if r.get('adopted') is None)
    if m.get('agenda'):
        z['n_bodu'] = len(m['agenda'])
    if m.get('text'):
        z['ma_text'] = True
    if ma_temata:
        z['ma_temata'] = True
    return z


# „Rada města revokuje usnesení UR-228-24/26“ → cílové číslo (stejné pravidlo jako jRevokeTargets v assets/helpers.js)
JEDNANI_REVOKE_RE = re.compile(
    r'revokuje\s+(?:své\s+)?(?:usnesení\s+)?(?:č(?:íslo|\.)?\s*)?((?:UZ|UR)-\d+-\d+/\d{2,4})', re.I)
# pole usnesení, která potřebuje zobrazení nálezu ve fulltextu (bez jmenovitých hlasování a důvodových zpráv)
JEDNANI_HLEDANI_USNESENI = ('n', 'item', 'text', 'pro', 'proti', 'zdrzel', 'adopted', 'url')


def _jednani_zruseni(vsechna):
    """Které usnesení bylo revokováno jakým: {id(usnesení): číslo revokujícího}. Totéž co dříve
    počítal prohlížeč (content/jednani.html, „druhý průchod“): jednání od nejnovějšího, číslo
    cílového usnesení se hledá i bez století v letopočtu."""
    seznam = sorted(vsechna, key=lambda x: x[1]['date'], reverse=True)   # stabilní, jako sort() v JS
    podle_cisla = {}
    for _, m in seznam:
        for r in m.get('resolutions') or []:
            if r.get('n'):
                podle_cisla[r['n'].upper()] = r
    zruseno = {}
    for _, m in seznam:
        for r in m.get('resolutions') or []:
            for cil in JEDNANI_REVOKE_RE.findall(r.get('text') or ''):
                cil = cil.upper()
                hit = podle_cisla.get(cil) or podle_cisla.get(re.sub(r'/(\d\d)(\d\d)$', r'/\2', cil))
                if hit is not None and hit is not r:
                    zruseno[id(hit)] = r.get('n')
    return zruseno


def _jednani_hledani(m, zruseno):
    """Záznam pro fulltext jednoho jednání (jednani/seznam/hledani-RRRR.json); None, není-li v čem hledat."""
    out = {}
    if m.get('agenda'):
        out['agenda'] = [{'n': a.get('n'), 't': a.get('t')} for a in m['agenda']]
    if m.get('resolutions'):
        res = []
        for r in m['resolutions']:
            z = {k: r[k] for k in JEDNANI_HLEDANI_USNESENI if k in r}
            if id(r) in zruseno:
                z['revoked_by'] = zruseno[id(r)]
            res.append(z)
        out['resolutions'] = res
    if m.get('text'):
        out['text'] = m['text']
    return out or None


# (id, legacy_id, zdroj, záznam, HTML témat) všech jednání po posledním _jednani_slozky(); čte je build stránek jednání
JEDNANI_ZAZNAMY = []
# vazby na jiná jednání (sousedi, vybor_odkazy) podle id jednání po posledním _jednani_slozky()
JEDNANI_SOUVISEJICI = {}
# bod programu Rady/ZM o zápisu z jednání výboru (stejné pravidlo jako J_VYBOR_ITEM_RE dřív v content/jednani.html)
JEDNANI_VYBOR_BOD_RE = re.compile(r'(zápis|zpráv|informac)[\s\S]*?(finančního|kontrolního) výboru', re.I)
JEDNANI_SOUSED_POLE = ('date', 'type', 'number', 'year', 'bodies', 'doc_title')


def _jednani_souvisejici(vsechna, ids):
    """Vazby na jiná jednání, které prohlížeč dřív skládal z celého archivu (do data.json jednání):
    - `sousedi`: předchozí a další jednání v celém archivu bez ohledu na typ (id + údaje pro název),
    - `vybor_odkazy`: u bodů Rady a ZM o zápise z jednání výboru {číslo bodu: {label, meetings: [{id, date}]}}
      — jednání výboru od minulého zasedání téhož orgánu, jinak poslední předchozí."""
    zaznamy = [{'id': jid, 'zdroj': zdroj, 'm': m} for (zdroj, m), (jid, _) in zip(vsechna, ids)]
    podle_typu = {}
    for z in zaznamy:
        podle_typu.setdefault(z['m']['type'], []).append(z)
    for seznam in podle_typu.values():
        seznam.sort(key=lambda z: z['m']['date'])   # stabilní
    out = {}

    def soused(z):
        m = z['m']
        s = {'id': z['id']}
        s.update({k: m[k] for k in JEDNANI_SOUSED_POLE if m.get(k) is not None})
        return s

    def nova(z):
        return z['zdroj'] not in ('starsi-jednani', 'noviny-jednani')

    vse = sorted(zaznamy, key=lambda z: (z['m']['date'], z['id']))
    for i, z in enumerate(vse):
        r = {}
        if i:
            r['sousedi'] = {'predchozi': soused(vse[i - 1])}
        if i + 1 < len(vse):
            r.setdefault('sousedi', {})['dalsi'] = soused(vse[i + 1])
        out[z['id']] = r
    vybory = {'finančního': [z for z in podle_typu.get('Finanční výbor', []) if nova(z)],
              'kontrolního': [z for z in podle_typu.get('Kontrolní výbor', []) if nova(z)]}
    for typ in ('Rada', 'Zastupitelstvo'):
        seznam = [z for z in podle_typu.get(typ, []) if nova(z)]
        for i, z in enumerate(seznam):
            prev = seznam[i - 1]['m'] if i else None
            odkazy = {}
            for a in z['m'].get('agenda') or []:
                hit = JEDNANI_VYBOR_BOD_RE.search(a.get('t') or '')
                if not hit:
                    continue
                kdo = hit.group(2).lower()
                vs = vybory[kdo]
                datum = z['m']['date']
                od = [v for v in vs if v['m']['date'] < datum and prev and v['m']['date'] > prev['date']]
                label = f'Zveřejněná jednání {kdo} výboru od minulého zasedání {"rady" if typ == "Rada" else "zastupitelstva"}:'
                if not od:
                    predchozi = [v for v in vs if v['m']['date'] < datum]
                    if not predchozi:
                        continue
                    od = [predchozi[-1]]
                    label = f'Poslední předchozí zveřejněné jednání {kdo} výboru:'
                odkazy[str(a.get('n'))] = {'label': label, 'meetings': [{'id': v['id'], 'date': v['m']['date']} for v in od]}
            if odkazy:
                out.setdefault(z['id'], {})['vybor_odkazy'] = odkazy
    return out


def _usneseni_seznam(meetings):
    """Jednání Rady a ZM z usneseni.cz po letech pro stránky Usnesení, Úkoly z usnesení a obrázek usnesení
    (usneseni/seznam/usneseni-RRRR.json + index.json). Záznam jednání je celý, jen u bodů programu je místo
    textu důvodové zprávy (`duvodova_zprava`, asi polovina objemu) příznak `true`; text si Usnesení stáhne
    z jednani/<id>/data.json, až když čtenář bod rozbalí.
    Pořadí jednání zůstává jako ve zdroji (nejnovější první), roky jdou od nejnovějšího."""
    po_letech = {}
    for m in meetings:
        z = dict(m)
        if z.get('agenda'):
            z['agenda'] = [{**{k: v for k, v in a.items() if k != 'duvodova_zprava'}, **({'duvodova_zprava': True} if a.get('duvodova_zprava') else {})}
                           for a in z['agenda']]
        po_letech.setdefault(m['date'][:4], []).append(z)
    zapsano, roky = 0, []
    for rok in sorted(po_letech, reverse=True):
        soubor = f'usneseni-{rok}.json'
        zapsano += _zapis_json_pokud_zmeneno(ROOT / 'usneseni' / 'seznam' / soubor, {'rok': int(rok), 'meetings': po_letech[rok]})
        roky.append({'rok': int(rok), 'pocet': len(po_letech[rok]), 'soubor': soubor})
    zapsano += _zapis_json_pokud_zmeneno(ROOT / 'usneseni' / 'seznam' / 'index.json', {'roky': roky})
    for stary in (ROOT / 'usneseni' / 'seznam').glob('usneseni-*.json'):
        if stary.stem[len('usneseni-'):] not in po_letech:
            stary.unlink()
    return zapsano


def _jednani_slozky():
    """Odvozená data sekce Jednání (generuje build, needitovat):
    - jednani/<RRRR-MM-DD-typ>/data.json — celý záznam jednání beze změny v poli `meeting`
      (+ `id`, `legacy_id`, `zdroj_dat`, `temata` a `clanek` z detail-shrnuti.json, `prepis_zacatky`,
      `zruseno` = čísla usnesení tohoto jednání, která později někdo revokoval),
    - jednani/seznam/jednani-<RRRR>.json — záznamy pro sbalené karty po letech (bez agendy,
      usnesení a textů),
    - jednani/seznam/hledani-<RRRR>.json — program, usnesení a texty pro fulltext (načítá se
      až při hledání),
    - jednani/seznam/index.json — přehled let.
    Zdrojem pravdy zůstává dnešních 6 souborů (viz JEDNANI_ZDROJE); sjednocení až později."""
    temata = json.loads(read('jednani/detail-shrnuti.json'))
    # výřezy článků o zasedání zastupitelstva z Pečeckých novin (noviny/zastupitelstvo.json) -> odkaz „Článek v Pečeckých novinách“ ve Zdrojích
    noviny_zm = {f'{c["zm"]}-zastupitelstvo': c for c in json.loads(read('noviny/zastupitelstvo.json'))['clanky']
                 if (ROOT / 'noviny' / 'zastupitelstvo' / f'ZM-{c["zm"]}.jpg').exists()}
    zacatky = json.loads(read('jednani/prepisy/body/zacatky.json')) if (ROOT / 'jednani/prepisy/body/zacatky.json').exists() else {}
    vsechna = [(zdroj, m) for zdroj in JEDNANI_ZDROJE for m in json.loads(read(f'jednani/{zdroj}.json'))['meetings']]
    zruseno = _jednani_zruseni(vsechna)
    ids = [_jednani_id(zdroj, m) for zdroj, m in vsechna]
    souvisejici = _jednani_souvisejici(vsechna, ids)
    JEDNANI_SOUVISEJICI.clear()
    JEDNANI_SOUVISEJICI.update(souvisejici)
    po_letech, hledani, videna, zapsano = {}, {}, {}, 0
    JEDNANI_ZAZNAMY.clear()
    for (zdroj, m), (jid, legacy) in zip(vsechna, ids):
        if jid in videna:
            raise SystemExit(f'Duplicitní id jednání {jid} ({videna[jid]} a {zdroj})')
        videna[jid] = zdroj
        t = (temata.get(legacy) or {}).get('temata')
        obal = {'id': jid, 'legacy_id': legacy, 'zdroj_dat': zdroj}
        if t:
            obal['temata'] = t
        clanek = (temata.get(legacy) or {}).get('clanek')
        if clanek:
            obal['clanek'] = clanek
        if legacy in zacatky:
            obal['prepis_zacatky'] = zacatky[legacy]
        if jid in noviny_zm:
            nc = noviny_zm[jid]
            obal['noviny_clanek'] = {'obraz': f'/noviny/zastupitelstvo/ZM-{nc["zm"]}.jpg', 'cislo': _noviny_cislo(nc['issue']),
                                     'strana': nc['page']}
        zr = {r['n'].upper(): zruseno[id(r)] for r in m.get('resolutions') or [] if r.get('n') and id(r) in zruseno}
        if zr:
            obal['zruseno'] = zr
        obal.update(souvisejici.get(jid, {}))
        obal['meeting'] = m
        JEDNANI_ZAZNAMY.append((jid, legacy, zdroj, m, t or ''))
        zapsano += _zapis_json_pokud_zmeneno(ROOT / 'jednani' / jid / 'data.json', obal)
        po_letech.setdefault(m['date'][:4], []).append(_jednani_zaznam_seznamu(jid, legacy, zdroj, m, bool(t)))
        h = _jednani_hledani(m, zruseno)
        if h:
            hledani.setdefault(m['date'][:4], []).append({'id': jid, **h})
    roky = []
    for rok in sorted(po_letech, reverse=True):
        zaznamy = sorted(po_letech[rok], key=lambda z: (z['date'], z['id']), reverse=True)
        zapsano += _zapis_json_pokud_zmeneno(ROOT / 'jednani' / 'seznam' / f'jednani-{rok}.json', {'rok': int(rok), 'meetings': zaznamy})
        zapsano += _zapis_json_pokud_zmeneno(
            ROOT / 'jednani' / 'seznam' / f'hledani-{rok}.json',
            {'rok': int(rok), 'meetings': sorted(hledani.get(rok, []), key=lambda z: z['id'], reverse=True)})
        roky.append({'rok': int(rok), 'pocet': len(zaznamy), 'soubor': f'jednani-{rok}.json'})
    zapsano += _zapis_json_pokud_zmeneno(ROOT / 'jednani' / 'seznam' / 'index.json', {'celkem': len(videna), 'roky': roky})
    zapsano += _usneseni_seznam([m for zdroj, m in vsechna if zdroj == 'pecky-jednani'])
    # čísla a data Rady a ZM pro zmínky „ZM 6/2026“, „RM 14. 11. 2022“ v textech webu (jLoadRefs v assets/helpers.js)
    zapsano += _zapis_json_pokud_zmeneno(
        ROOT / 'jednani' / 'seznam' / 'odkazy.json',
        {'meetings': [{'type': m['type'], 'number': m.get('number'), 'date': m['date']}
                      for zdroj, m in vsechna if zdroj == 'pecky-jednani' and m['type'] in ('Rada', 'Zastupitelstvo')]})
    # složky jednání, která už ve zdrojích nejsou
    for slozka in (ROOT / 'jednani').iterdir():
        if slozka.is_dir() and JEDNANI_SLOZKA_RE.match(slozka.name) and slozka.name not in videna:
            (slozka / 'data.json').unlink(missing_ok=True)
            try:
                slozka.rmdir()
            except OSError:
                pass
    for predpona in ('jednani-', 'hledani-'):
        for stary in (ROOT / 'jednani' / 'seznam').glob(f'{predpona}*.json'):
            if stary.stem[len(predpona):] not in po_letech:
                stary.unlink()
    return len(videna), zapsano


# Blok „Související“ pod oddílem článku: `+ Související: telocvicna, usneseni:UZ-105-10/26, jednani:2026-12-16-zastupitelstvo#bod-7`.
# Položka = id stránky z MANIFEST/EXTRA_PAGES, `usneseni:<číslo>` nebo `jednani:<RRRR-MM-DD-rada|zastupitelstvo>[#bod-N]`;
# neznámý cíl shodí build. Popisek i adresu skládá build, v souboru se nepíšou.
_SOUVISEJICI_STITKY = {
    'absence': 'Docházka zastupitelů',
    'odpracovano': 'Odpracované hodiny zastupitelů', 'youtube': 'Zhlédnutí záznamů',
    'usneseni-ukoly': 'Úkoly z usnesení', 'svoz': 'Svoz odpadů',
    'posledni-pridane': 'Naposledy přidané akce', 'zpravodaj': 'Pečecké noviny',
}


def _souvisejici_html(radek, jednani):
    ikony = {'usneseni': '§', 'jednani': '🏛'}
    out = []
    for tok in [t.strip() for t in radek.split(',') if t.strip()]:
        typ, _, hod = tok.partition(':')
        if typ == 'usneseni' and re.fullmatch(r'U[RZ]-\d+-\d+/\d+', hod):
            href, nazev = f'/usneseni/#{hod}', hod
        elif typ == 'jednani':
            k = re.fullmatch(r'(\d{4}-\d{2}-\d{2})-(rada|zastupitelstvo)(#bod-\d+)?', hod)
            m = next((x for x in jednani if k and x['date'] == k.group(1)
                      and x['type'] == ('Rada' if k.group(2) == 'rada' else 'Zastupitelstvo')), None)
            if not m:
                raise SystemExit(f'Související: neznámé jednání „{tok}“')
            href = f'/jednani/{k.group(1)}-{k.group(2)}/{k.group(3) or ""}'
            nazev = f'{"RM" if k.group(2) == "rada" else "ZM"} {m["number"]}/{m["year"]}' + (f', bod {k.group(3)[5:]}' if k.group(3) else '')
        elif tok in MANIFEST or tok in EXTRA_PAGES:
            href = (MANIFEST.get(tok) or EXTRA_PAGES[tok])[0]
            nazev = _SOUVISEJICI_STITKY.get(tok) or (MANIFEST[tok][1] if tok in MANIFEST else '')
            if not nazev:
                raise SystemExit(f'Související: chybí popisek pro „{tok}“ (_SOUVISEJICI_STITKY)')
            typ = 'sekce'
        else:
            raise SystemExit(f'Související: neznámá položka „{tok}“')
        ik = f'<span aria-hidden="true">{ikony[typ]}</span> ' if typ in ikony else ''
        out.append(f'<a href="{esc(href)}">{ik}{esc(nazev)}</a>')
    return ('<div class="zaznam-clanek-souvisejici"><span>Související</span>' + ''.join(out) + '</div>') if out else ''


def _odkazy_na_body(m, radky):
    """Do oddílů článku zastupitelstva doplní do „Související“ odkazy na body programu téhož jednání.
    Bod se určí z čísel usnesení v textu oddílu (resolutions[].item = agenda[].t). Oddíl bez usnesení má odkaz
    zapsaný ručně v souboru. Nejvýš tři body na oddíl; ručně zapsané mají přednost."""
    jid = f'{m["date"]}-zastupitelstvo'
    klic = lambda t: re.sub(r'\W+', '', (t or '').lower())   # názvy se liší v mezerách a uvozovkách
    cisla = {klic(a['t']): a['n'] for a in m.get('agenda') or []}
    bod_usn = {r['n']: cisla[klic(r.get('item'))] for r in m.get('resolutions') or [] if klic(r.get('item')) in cisla}
    vlastni = f'jednani:{jid}#bod-'
    oddily = [[]]
    for l in radky:
        if l.startswith(('### ', '*')) and not l.startswith('**'):   # mezititulek nebo závěrečná poznámka
            oddily.append([])
        oddily[-1].append(l)
    out = []
    for oddil in oddily:
        if not oddil or not oddil[0].startswith('### '):
            out += oddil
            continue
        souv = [t.strip() for l in oddil if l.startswith('+ Související:')
                for t in l.partition(':')[2].split(',') if t.strip()]
        rucne = [int(t[len(vlastni):]) for t in souv if t.startswith(vlastni)]
        for n in rucne:
            if n not in cisla.values():
                raise SystemExit(f'Související: {jid} nemá bod {n}')
        text = ' '.join(l for l in oddil if not l.startswith('+ Související:'))
        # průběh a účast žádnému bodu neodpovídají (číslo usnesení tam patří jen ke schválení programu)
        auto = [] if oddil[0] in ('### Průběh jednání', '### Účast') else [bod_usn[u] for u in re.findall(r'UZ-\d+-\d+/\d+', text) if u in bod_usn]
        body = sorted(list(dict.fromkeys(rucne + auto))[:3])
        souv = [vlastni + str(n) for n in body] + [t for t in souv if not t.startswith(vlastni)]
        out += [l for l in oddil if not l.startswith('+ Související:')]
        if souv:
            out.append('+ Související: ' + ', '.join(souv))
    return out


def _zaznam_shrnuti(m, kdo, jen_telo=False):
    """Celý blok „## Článek“ (starší soubory „## Shrnutí“) ze souboru jednani/shrnuti/{datum}-{typ}.md: odstavce, odrážky
    a závěrečná poznámka kurzívou. Výchozí podoba je okno s článkem ke kartě proběhlého jednání se zápisem (Domů);
    jen_telo=True vrátí jen `<div class="zaznam-clanek-text">` pro bílou kartu v detailu jednání.
    Zmínky usnesení a jednání se prolinkují už při buildu (_odkazy_na_jednani)."""
    cesta = f'jednani/shrnuti/{m["date"]}-{kdo}.md'
    if not (ROOT / cesta).exists() or not (m.get('links') or {}).get('minutes'):
        return ''   # článek se píše až k zveřejněnému zápisu (jednani/INSTRUKCE-shrnuti-schuzky.md §5)
    blok = re.search(r'^##\s+(?:Článek|Shrnutí)\s*\n(.*?)(?=^##\s|\Z)', read(cesta), re.S | re.M)
    if not blok:
        return ''

    def radek(t):
        # `==text==` = zvýraznění důležitého údaje (tučně, viz .zaznam-clanek-text mark), „citace“ kurzívou
        t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', _zvyrazni(esc(t)))
        t = re.sub(r'„([^“]+)“', r'<em class="zaznam-clanek-citace">„\1“</em>', t)
        return _odkaz_parcely(_odkazy_na_jednani(t, jednani))

    jednani = _data('jednani/pecky-jednani.json')['meetings']
    lide = {x['id']: x for x in _data('lide/people.json')['people']}
    afil = _data('lide/affiliations.json')['affiliations']

    def uskupeni(pid):
        # uskupení, za které osoba k datu jednání zasedala/kandidovala (stejně jako pcPartyIdAt() v assets/helpers.js)
        mine = [a for a in afil if a['person_id'] == pid]
        mand = next((a for a in mine if a['role_type'] == 'zastupitel' and a.get('list_org') is not None
                     and a['from'] <= m['date'] and (not a.get('to') or a['to'] > m['date'])), None)
        if mand:
            return mand['list_org']
        kand = sorted((a for a in mine if a['role_type'] == 'kandidatka' and a['from'] <= m['date']),
                      key=lambda a: a['from'], reverse=True)
        return kand[0]['organization_id'] if kand else None

    def citat(t):
        # vybraná citace jako samostatný odstavec s avatarem: `> Jméno (id-osoby)[, funkce]: „text“`
        k = re.match(r'^>\s*(.+?)\s*\(([a-z0-9]+)\)(?:,\s*([^:]+?))?\s*:\s*(„.+“)\s*$', t)
        if not k:
            return None
        jmeno, pid, funkce, text = k.groups()
        o = lide.get(pid)
        foto = ((o or {}).get('photos') or [{}])[0].get('url')
        av = _avatar_html(jmeno, pid if o else None, foto if o else None)
        kdo_html = f'<a href="/lide/{esc(pid)}.html">{esc(jmeno)}</a>' if o else esc(jmeno)
        if funkce:
            kdo_html += f', {esc(funkce)}'
        org = uskupeni(pid) if o else None
        ring = f' style="--ring:var(--org-{esc(org)});"' if org else ''   # obrys avataru v barvě uskupení
        return (f'<blockquote class="zaznam-clanek-citat"{ring}>{av}<div><p>{esc(text)}</p>'
                f'<footer>{kdo_html}</footer></div></blockquote>')

    out, body = [], []
    radky = [l.strip() for l in blok.group(1).split('\n') if l.strip()]
    # nový tvar článku: 1. řádek celý tučně = titulek, 2. řádek = perex (starší „Shrnutí“ ho nemá)
    titulek = re.match(r'^\*\*([^*]+)\*\*$', radky[0]) if radky else None
    if titulek:
        out.append(f'<h3 class="zaznam-clanek-titulek">{radek(titulek.group(1))}</h3>')
        radky = radky[1:]
        if radky and not radky[0].startswith(('- ', '*')):
            out.append(f'<p class="zaznam-clanek-perex">{radek(radky[0])}</p>')
            radky = radky[1:]
    if m['type'] == 'Zastupitelstvo':
        radky = _odkazy_na_body(m, radky)
    for odstavec in radky + ['']:
        if odstavec.startswith('+ Související:'):   # odkazy na jiné části webu pod oddílem
            if body:
                out.append(f'<ul>{"".join(body)}</ul>')
                body = []
            out.append(_souvisejici_html(odstavec[len('+ Související:'):], jednani))
            continue
        if odstavec.startswith('>'):   # vybraná citace s avatarem mluvčího
            if body:
                out.append(f'<ul>{"".join(body)}</ul>')
                body = []
            c = citat(odstavec)
            if c:
                out.append(c)
            continue
        if odstavec.startswith('### '):   # mezititulek (oddíl článku), jen prostý text
            if body:
                out.append(f'<ul>{"".join(body)}</ul>')
                body = []
            out.append(f'<h4 class="zaznam-clanek-nadpis">{esc(odstavec[4:].strip())}</h4>')
            continue
        if odstavec.startswith('- '):
            body.append(f'<li>{radek(odstavec[2:])}</li>')
            continue
        if body:
            out.append(f'<ul>{"".join(body)}</ul>')
            body = []
        if not odstavec:
            continue
        pozn = re.match(r'^\*([^*].*?)\*$', odstavec)
        if pozn:   # poznámka na konci článku: avatar PečkyBota + kdo článek sepsal a z čeho vychází
            out.append('<div class="zaznam-zdroj"><img src="/img/peckybot/ikona-64.png" alt="PečkyBot" width="40" height="40" loading="lazy">'
                       f'<p>Shrnutí sepsal PečkyBot. {radek(pozn.group(1))}</p></div>')
        else:
            out.append(f'<p>{radek(odstavec)}</p>')
    if not out:
        return ''
    telo = f'<div class="zaznam-clanek-text">{"".join(out)}</div>'
    if jen_telo:
        return telo
    id_ = f'shrnuti-{kdo}-{m["date"]}'
    typ_barvy = {'zastupitelstvo': 'zm', 'rada': 'rada'}.get(kdo, 'jine')   # barva mezititulků jako karta jednání
    # okno přes celou obrazovku; content/domu.html ho po načtení přesune na konec <body>
    return (f'<dialog class="zaznam-clanek" id="{id_}" data-typ="{typ_barvy}" aria-labelledby="{id_}-nadpis">'
            '<button type="button" class="zaznam-clanek-zavrit" autofocus>✕ Zavřít</button>'
            '<div class="zaznam-clanek-obsah"><div class="zaznam-clanek-hlava">'
            '<img src="/img/peckybot/ikona-192.png" alt="" width="96" height="96" loading="lazy">'
            f'<h2 id="{id_}-nadpis">PečkyBot shrnutí <small>(článek od AI)</small></h2></div>'
            f'{telo}</div></dialog>')


def _dash_shrnuti(druh):
    """Karty jednání rady / zastupitelstva do pásu jednání na Domů: seznam dvojic
    (datum jednání, HTML karty), nejnovější první. Rada: nejdůležitější témata z jednání,
    která mají soubor jednani/shrnuti/{datum}-rada.md (blok „## Nejdůležitější témata“,
    číslované položky `**Název** — věta.`), bez zápisu program z pozvánky. Budoucí jednání
    v pásu nejsou; rada v den konání už ano, zastupitelstvo až od dalšího dne. Postup: jednani/INSTRUKCE-shrnuti-schuzky.md."""
    from datetime import date, date as _date
    zm = druh == 'zm'
    meetings = json.loads(read('jednani/pecky-jednani.json'))['meetings']
    # každé jednání s tématy; bez zápisu (jen Pozvánka) karta uvádí, že zápis chybí
    karty = []
    obdobi = json.loads(read('jednani/volebni-obdobi.json'))['obdobi']
    people = {p['id']: p for p in json.loads(read('lide/people.json'))['people']}
    aff = json.loads(read('lide/affiliations.json'))['affiliations']
    dnes = date.today().isoformat()
    kdo = 'zastupitelstvo' if zm else 'rada'
    for m in sorted((m for m in meetings if m['type'] == ('Zastupitelstvo' if zm else 'Rada')),
                    key=lambda m: m['date'], reverse=True):
        cesta = f'jednani/shrnuti/{m["date"]}-{kdo}.md'
        zapis = (m.get('links') or {}).get('minutes')
        budouci = m['date'] >= dnes
        if m['date'] > dnes or (zm and budouci):
            continue  # budoucí jednání v pásu nejsou; zastupitelstvo až po dni konání (do té doby je v banneru nahoře)
        if (ROOT / cesta).exists():
            md = read(cesta)
            blok = re.search(r'^##\s+Nejdůležitější témata\s*\n(.*?)(?=^##\s|\Z)', md, re.S | re.M)
            pol = re.findall(r'^\d+\.\s+(.+)$', blok.group(1), re.M) if blok else []
        elif not zapis:
            # jednání bez zápisu (budoucí nebo jen s pozvánkou): témata z programu pozvánky
            pol = _temata_z_programu(m)
        else:
            continue
        if not pol:
            continue
        li = ''.join(_zaznam_bod(t) for t in pol)
        # jednání bez zápisu (budoucí rada i proběhlé jednání): nadpis nad body, žádné
        # hlavní tlačítko, kliknutelná je celá karta; budoucí rada má dole informaci o neveřejnosti
        upozorneni = ''
        nota = ''
        pod_carou = ''
        if not zapis and budouci:
            if m['date'] == dnes:   # jednání v den konání: stejný stav jako u proběhlého
                upozorneni = '<mark>Zápis zatím není <span class="zapis-odhad">(bývá do týdne)</span></mark>'
            nota = '<h4 class="zaznam-nadpis">Bude se jednat o:</h4>'
            misto = (m.get('venue') or '').split(',')[0].strip()
            kde = ''
            if misto:
                if misto not in MISTO_V:
                    raise SystemExit(f'CHYBA: dashboard - doplnit 6. pád místa „{misto}“ do MISTO_V')
                kde = f' {MISTO_V[misto]}'
            pod_carou = f'<p class="zaznam-misto">Jednání se koná{kde} a je neveřejné</p>'
        elif not zapis:
            upozorneni = '<mark>Zápis zatím není <span class="zapis-odhad">(bývá do týdne)</span></mark>'
        if upozorneni:
            upozorneni = f'<p class="zaznam-upozorneni">{upozorneni}</p>'
        nazev = f'{"Zastupitelstvo" if zm else "Rada města"} {m["number"]}/{m["year"]}'
        # hlavní tlačítko i klik na plochu karty vedou na detail jednání
        detail = f'/jednani/{m["date"]}-{kdo}/'
        cta = f'<a class="banner-cta" href="{detail}">Detail jednání</a>'
        avatary = _rada_avatary(m, people, aff, zm, odkazy=False)   # na kartě na Domů nejsou avatary odkazy
        # odkaz přes celou plochu karty; pro klávesnici a čtečky stačí tlačítko „Detail jednání“
        prekryv = f'<a class="zaznam-prekryv" href="{detail}" tabindex="-1" aria-hidden="true"></a>'
        karty.append((m['date'],
            f'<aside class="banner{" banner--slate" if zm else ""} zaznam-karta zaznam-karta--klik">{prekryv}<div class="banner-body">'
            + _zaznam_chipy(m, obdobi)
            + f'<h3 class="banner-title">{nazev}</h3>'
            + upozorneni
            + avatary +
            nota + f'<div class="zaznam-temata">{li}</div>' + pod_carou +
            f'<div class="banner-actions">{cta}</div></div></aside>'))
    return karty


def _noviny_cislo(slug):
    """'2026-04' -> '4/2026', '2026-07-08' -> '7–8/2026'."""
    p = slug.split('-')
    return f'{int(p[1])}–{int(p[2])}/{p[0]}' if len(p) == 3 else f'{int(p[1])}/{p[0]}'


def render_noviny_zastupitelstvo():
    """Stránka /noviny/zastupitelstvo.html: pro každý článek o zasedání zastupitelstva
    v Pečeckých novinách (`noviny/zastupitelstvo.json`) nadpis s číslem novin, vlevo
    výřez z PDF (`noviny/zastupitelstvo/ZM-RRRR-MM-DD.jpg`), vpravo widget „Ze zastupitelstva“
    ve stejném provedení jako na Domů (témata, avatary přítomných, odkaz na jednání)."""
    cfg = json.loads(read('noviny/zastupitelstvo.json'))['clanky']
    meetings = {m['date']: m for m in json.loads(read('jednani/pecky-jednani.json'))['meetings']
                if m['type'] == 'Zastupitelstvo'}
    people = {p['id']: p for p in json.loads(read('lide/people.json'))['people']}
    aff = json.loads(read('lide/affiliations.json'))['affiliations']
    from datetime import date
    dnes = date.today()
    den = ['pondělí', 'úterý', 'středa', 'čtvrtek', 'pátek', 'sobota', 'neděle']
    out = []
    for c in sorted(cfg, key=lambda c: c['zm'], reverse=True):
        m = meetings.get(c['zm'])
        if not m:
            continue
        cislo = _noviny_cislo(c['issue'])
        pdf = f'/noviny/Data/PN%20{c["issue"][:4]}/{c["issue"]}.pdf#page={c["page"]}'
        x0, y0, x1, y1 = c['crop']
        sirka, vyska = round((x1 - x0) * 200 / 72), round((y1 - y0) * 200 / 72)
        obr = f'/noviny/zastupitelstvo/ZM-{c["zm"]}.jpg'
        alt = (f'Výřez z Pečeckých novin {cislo}, strana {c["page"]}: článek „{m["number"]}. zasedání '
               f'Zastupitelstva města Pečky v roce {m["year"]}“')
        # témata: shrnutí jednání, jinak body programu z pozvánky
        pol = _jednani_temata(m) or _temata_z_programu(m, 4)
        li = ''.join('<li>' + _odkaz_parcely(_zvyrazni(re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', esc(t)))) + '</li>'
                     for t in pol)
        d = date.fromisoformat(c['zm'])
        rozdil = (dnes - d).days
        kdy = f'{den[d.weekday()].capitalize()}, {iso_to_cz(c["zm"])}' + (f' v {m["time"]}' if m.get('time') else '')
        akce = [f'<a class="banner-cta" href="/jednani/{c["zm"]}-zastupitelstvo/">Zastupitelstvo č. {m["number"]}/{m["year"]}</a>']
        # vpravo náhled článku z detailu jednání (titulek + perex + „Celý článek“); bez článku (starší
        # „Shrnutí“ bez titulku) zůstává widget „Ze zastupitelstva“
        telo = _zaznam_shrnuti(m, 'zastupitelstvo', jen_telo=True)
        tit = re.search(r'<h3 class="zaznam-clanek-titulek">.*?</h3>', telo)
        per = re.search(r'<p class="zaznam-clanek-perex">.*?</p>', telo)
        if tit and per:
            pravy = (f'<div class="jd-karta jd-clanek-karta nzm-clanek" data-typ="zm"><div class="zaznam-clanek-text">{tit.group(0)}{per.group(0)}'
                     f'<a class="jd-clanek-toggle" href="/jednani/{c["zm"]}-zastupitelstvo/#clanek">'
                     f'<img src="/img/peckybot/ikona-64.png" alt="" width="20" height="20">Celý článek</a></div></div>')
        else:
            pravy = None
        out.append(
            f'<section class="nzm-item" id="zm-{c["zm"]}" aria-labelledby="nzm-h-{c["zm"]}">\n'
            f'  <h3 class="nzm-title" id="nzm-h-{c["zm"]}">Pečecké noviny <a href="{pdf}">{cislo}</a>, strana {c["page"]}</h3>\n'
            f'  <div class="nzm-grid">\n'
            f'    <a class="nzm-shot" href="{pdf}"><img src="{obr}" alt="{esc(alt)}" width="{sirka}" height="{vyska}" loading="lazy"></a>\n'
            + (f'    {pravy}\n' if pravy else (f'    <aside class="banner banner--slate nzm-widget"><div class="banner-body">'
            f'<div class="banner-head"><div class="banner-headtext"><h3 class="banner-title">Ze zastupitelstva</h3>'
            f'<span class="rada-chip"><span class="tag rel-chip" data-date="{c["zm"]}">{_rel_minule(rozdil)}</span></span></div></div>'
            f'<p class="banner-meta"><span class="banner-meta-item">{ICO_KAL}<span>{esc(kdy)}</span></span></p>'
            + _rada_avatary(m, people, aff, True)
            + (f'<ul class="banner-topics">{li}</ul>' if li else '')
            + f'<div class="banner-actions">{"".join(akce)}</div></div></aside>\n'))
            + f'  </div>\n</section>')
    return '\n'.join(out)


def _zm_po_kdy(dny):
    """„proběhlo včera / předevčírem / před N dny / minulý týden“ (dny = kolik dní je po zasedání)."""
    return f'proběhlo {_rel_minule(dny)}'


def _dash_zm_po(meetings, dnes):
    """Pruh pod bannerem zasedání: po konání zastupitelstva visí DASH_ZM_PO_DNI dní
    a odkazuje na detail jednání (zápis a usnesení). Vypíše se každé ZM, které
    bylo nebo teprve bude v tomto okně; common.js ukáže jen to, jehož okno
    (data-od až data-do) zahrnuje dnešek, takže pruh nezastará mezi buildy."""
    from datetime import date as _date, timedelta
    d0 = _date.fromisoformat(dnes)
    kand = sorted((m for m in meetings if m['type'] == 'Zastupitelstvo'
                   and _date.fromisoformat(m['date']) >= d0 - timedelta(days=DASH_ZM_PO_DNI)),
                  key=lambda m: m['date'])[:4]
    if not kand:
        return ''
    out = ['<div class="dash-zmpo" hidden>', '  <ul class="dash-zmpo-list">']
    for m in kand:
        dm = _date.fromisoformat(m['date'])
        od, do = dm + timedelta(days=1), dm + timedelta(days=DASH_ZM_PO_DNI)
        links = m.get('links') or {}
        if links.get('minutes'):
            stav = 'zápis je zveřejněný'
        elif m.get('resolutions'):
            _n = len(m["resolutions"])
            stav = f'{"přijata" if 2 <= _n <= 4 else "přijato"} {_n} usnesení'
        else:
            stav = 'zápis zatím nezveřejněn'
        # po konání je záznam na YouTube (odkaz 'youtube', případně původní livestream)
        if m['date'] < dnes and (links.get('youtube') or links.get('livestream')):
            stav += ' · video ze zasedání je k dispozici'
        nazev = f'Zastupitelstvo {m["number"]}/{m["year"]}'
        out.append(
            f'    <li data-date="{m["date"]}" data-od="{od.isoformat()}" data-do="{do.isoformat()}" hidden>'
            f'<a class="dash-zmpo-link dash-zmpo-link--slate" href="/jednani/{m["date"]}-zastupitelstvo/">'
            f'<span class="zmpo-text"><strong>{esc(nazev)}</strong> <span class="zmpo-kdy">{_zm_po_kdy((d0 - dm).days)}</span>'
            f' · <span class="zmpo-stav">{stav}</span></span>'
            f'<span class="zmpo-sipka" aria-hidden="true">→</span></a></li>')
    out += ['  </ul>', '</div>']
    return '\n'.join(out)


def _cas_gi(t):
    """'08:30' -> '8:30', '08:00–09:00' -> '8:00–9:00' (formát G:i, bez úvodní nuly hodin)."""
    return re.sub(r'\b0(\d:\d{2})', r'\1', t)


def _misto_bez_adresy(place):
    """Místo konání bez ulice a čísla popisného — shodné s kalMistoBezAdresy() v content/kalendar.html."""
    obce = re.compile(r'^(Pečky|Velké Chvalovice|Dobřichov)$')
    p = re.sub(r'\s*\([^)(,]*\d+[a-z]?\)', '', place)
    p = re.sub(r',\s*[^,()]*\d+[a-z]?\)', ')', p)
    casti = [x.strip() for x in re.split(r',\s*(?![^(]*\))', p) if x.strip()]
    def jadro_ok(c):
        if '(' in c:
            return True
        if re.search(r'patro', c, re.I) or re.match(r'učebna', c, re.I):
            return True
        return not (re.search(r'\d', c) or re.search(r'\b(ul\.|tř\.)', c, re.I) or re.match(r'okres ', c, re.I))
    jadro = [c for c in casti if jadro_ok(c)]
    bez_obce = [c for c in jadro if not obce.match(c)]
    return ', '.join(bez_obce or jadro or [place])


def _akce_stitek(e):
    """Štítek karty akce (pod časem): vlastní tag události, jinak podle kategorie."""
    if e.get('tag') is not None:
        txt = e['tag']
    else:
        txt = {'kurz': 'Pravidelně'}.get(e.get('category'), '')
    return f'<span class="tag ev-stitek">{esc(txt)}</span>' if txt else ''


def _dash_dnes(dnes):
    """Widget „Dnes“ na Domů: prosté odkazy na dnešní události z kalendáře, bez pravidelných
    (kurzy a tréninky, kategorie `kurz` bez vlastního tagu). Build vypíše dnešek i týden dopředu
    s data-from/data-until, common.js ukáže ty, které platí v prohlížeči dnes (takže widget
    nezastará mezi buildy). Jednodenní akce s časem nesou data-konec (minuty od půlnoci; bez
    time_end začátek + DASH_DNES_TRVANI h), po něm je common.js schová. Hlavní CTA vede do Kalendáře."""
    from datetime import date, timedelta
    events = json.loads(read('kalendar/udalosti.json'))['events']
    do = (date.fromisoformat(dnes) + timedelta(days=DASH_DNES_DNI)).isoformat()
    def cas(e):
        return e['time'] if e.get('time') and not e.get('all_day') else ''
    vyber = sorted((e for e in events
                    if not (e['category'] == 'kurz' and e.get('tag') is None)
                    and e['date'] <= do and (e.get('date_end') or e['date']) >= dnes),
                   key=lambda e: (bool(e.get('date_end')) and e['date_end'] != e['date'], e['date'], not cas(e), cas(e), e['title']))   # dlouhodobé (vícedenní) na konec
    out = ['  <ul class="dash-dnes-list">']
    for e in vyber:
        c = _cas_gi(f'{cas(e)}–{e["time_end"]}' if cas(e) and e.get('time_end') else cas(e))
        zdroj = e.get('link') or f'/kalendar/#{e["date"][:7]}/seznam'
        cizi = ' target="_blank" rel="noopener"' if zdroj.startswith('http') else ''
        # bulletka v barvě pořadatele; bez pořadatele podle kategorie (jako události v Kalendáři)
        kat = {'rada': 'field', 'zastupitelstvo': 'burgundy', 'vybor': 'gold', 'volby': 'slate', 'akce': 'gold-deep'}.get(e['category'], 'ink-soft')
        barva = f' style="--org-c:var(--org-{e["organizer"]})"' if e.get('organizer') else f' style="--org-c:var(--{kat})"'
        konec = ''
        if cas(e) and (e.get('date_end') or e['date']) == e['date']:   # jednodenní s časem: po konci (bez konce začátek + 2 h) zmizí
            h, m = map(int, (e.get('time_end') or cas(e)).split(':'))
            if not e.get('time_end'):
                h += DASH_DNES_TRVANI
            konec = f' data-konec="{min(h * 60 + m, 24 * 60 - 1)}"'
        out.append(f'    <li data-from="{e["date"]}" data-until="{e.get("date_end") or e["date"]}"{konec}{barva} hidden>'
                   f'<a href="{esc(zdroj)}"{cizi}>' + (f'<span class="dnes-cas">{esc(c)}</span>' if c else '')
                   + f'{esc(e["title"])}</a></li>')
    out.append('    <li class="dash-empty" hidden>Dnes nejsou v kalendáři žádné akce.</li>')
    out.append('  </ul>')
    # odkaz na polední menu: viditelný jen v dny, kdy je v naobed/data aspoň jedno menu (common.js)
    menu_dny = set()
    for f in (ROOT / 'naobed' / 'data').glob('*/*.json'):
        for d in json.loads(f.read_text(encoding='utf-8')).get('dny', []):
            if dnes <= d['date'] <= do and d.get('jidla'):
                menu_dny.add(d['date'])
    out.append('  <div class="dash-dnes-actions"><a class="dash-dnes-cta" href="/kalendar/">Celý kalendář</a>'
               f'<a class="dash-dnes-menu" href="/naobed/" data-dny="{",".join(sorted(menu_dny))}" hidden>🍽️ Polední menu</a>'
               '<a class="dash-dnes-share" href="/kalendar/insta.html" title="Dnešní program jako obrázek pro sociální sítě" aria-label="Sdílet dnešní program jako obrázek">'
               '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
               '<path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/></svg></a></div>')
    return ('<div class="card dash-card dash-card--dnes">\n'
            f'  <div class="dash-dnes-head"><h2 class="display dash-dnes-date">{esc(_den_txt(dnes)).capitalize()}</h2>'
            f'<span class="tag kal-dnes">Dnes</span></div>\n'
            + '\n'.join(out) + '\n</div>')


def _dash_noviny():
    """Zelený banner Pečeckých novin na Domů: obálka posledního čísla vlevo,
    poslední vydání (label z pecky-noviny.json), počet čísel s odkazem na redakci a tlačítko do vyhledávání."""
    editions = json.loads(read('noviny/pecky-noviny.json'))['editions']
    ed = max(editions, key=lambda e: e['slug'])
    pdf = ed['url'] or f'/noviny/Data/PN%20{ed["year"]}/{ed["slug"]}.pdf'
    obalka = f'noviny/pages/{ed["slug"]}/1.jpg'
    n = len(editions)
    pocet = (f'{n} vydané číslo' if n == 1 else f'{n} vydaná čísla' if 2 <= n <= 4
             else f'{n} vydaných čísel')
    img = (f'<a class="banner-media" href="{pdf}" title="Nejnovější číslo: {esc(ed["label"])}">'
           f'<img src="/{obalka}" alt="Titulní strana Pečeckých novin {esc(ed["label"])}" loading="lazy"></a>'
           if (ROOT / obalka).exists() else '')
    return ('<div class="banner banner--green banner--media dash-card--noviny">\n'
            f'  {img}\n'
            '  <div class="banner-body">\n'
            f'    <h3 class="banner-title">Pečecké noviny</h3>\n'
            f'    <p class="banner-text">Poslední vydání: <a class="tag rel-chip" href="{pdf}">{esc(ed["label"])}</a><br>{pocet} · <a href="/noviny/redakce.html">Redakce</a></p>\n'
            '    <div class="banner-actions">'
            f'<a class="banner-cta" href="/noviny/">{ICO_LUPA}Prohledat archiv</a>'
            '<a class="banner-share" href="/noviny/insta.html" title="Obrázek pro sociální sítě" aria-label="Sdílet poslední číslo jako obrázek">'
            '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/></svg></a></div>\n'
            '  </div>\n'
            '</div>')


def _noviny_insta_banner():
    """Banner pro /noviny/insta.html: jako widget z Domů, ale titulek je měsíc vydání
    (např. „Listopad 2026“) a text jen „N čísel v archivu“; patička s adresou."""
    editions = json.loads(read('noviny/pecky-noviny.json'))['editions']
    ed = max(editions, key=lambda e: e['slug'])
    h = _dash_noviny()
    h = re.sub(r'<a class="banner-share".*?</a>', '', h, count=1, flags=re.S)
    h = re.sub(r'(<h3 class="banner-title">).*?(</h3>)', lambda m: m.group(1) + esc(ed['label']) + m.group(2), h, count=1)
    h = re.sub(r'<p class="banner-text">.*?</p>', f'<p class="banner-text">{len(editions)} čísel v archivu</p>', h, count=1, flags=re.S)
    return h[:-len('</div>')] + '<span class="ji-pata"><span class="pata-nova">Celý archiv na <span class="ji-url">dopecek.cz/noviny</span></span><span class="pata-stara">DoPecek.cz/noviny</span></span></div>'


def _dash_zmeny():
    # Banner "Nově na webu" (#flashnews) se spravuje plně ručně v
    # domu/flashnews.json: [{"emoji", "text" (3-4 slova), "url"}], pořadí = pořadí
    # střídání. Nic se neodvozuje z jiných dat - odkazy vybírá vlastník webu.
    items = json.loads(read('domu/flashnews.json'))
    out = ['<div id="flashnews" class="banner banner--yellow dash-nove dash-card--zmeny">',
           '  <h3 class="dash-nove-title"><button type="button" class="dash-nove-toggle" aria-expanded="false" title="Zobrazit všechny novinky">Nově na webu</button></h3>',
           '  <ul class="dash-nove-list">']
    for it in items:
        out.append(f'    <li><a href="{it["url"]}">{it["emoji"]} {esc(it["text"])}</a></li>')
    out += ['  </ul>',
            '  <svg class="dash-nove-chevron" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
            '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
            '</div>']
    return '\n'.join(out)


def _zaznam_vse():
    """Sloupec menších šedých karet na konci pásu jednání, každá klikací celá: všechna jednání
    (s rozsahem archivu zápisů — rada, zastupitelstvo, výbory, komise, školská rada; počítá se
    z dat), přijatá usnesení, docházka zastupitelů a video z posledního proběhlého zastupitelstva na YouTube."""
    zapisy = [m['date'] for f in ('pecky-jednani', 'vybory', 'komise', 'skolska-rada')
              for m in json.loads(read(f'jednani/{f}.json'))['meetings'] if (m.get('links') or {}).get('minutes')]
    # video z posledního proběhlého zastupitelstva (stejné pravidlo odkazu jako _zaznam_video)
    from datetime import date
    s_videem = [m for m in json.loads(read('jednani/pecky-jednani.json'))['meetings']
                if m['date'] < date.today().isoformat() and _zaznam_video(m)]
    zm = max(s_videem, key=lambda m: m['date'])
    video = zm['links'].get('youtube') or zm['links']['livestream']
    karty = [
        ('/jednani/', 'Všechna jednání',
         f'V archivu je {len(zapisy)} zápisů od roku {min(zapisy)[:4]}, včetně výborů a komisí. Kompletní dokumenty tak, jak je zveřejňuje město.'),
        ('/usneseni/', 'Přijatá usnesení', 'Pouze přijatá rozhodnutí radních a zastupitelů'),
        ('/jednani/absence.html', 'Docházka zastupitelů',
         'Účast zastupitelů, radních a členů výborů na jednáních, spočítaná ze zápisů'),
        (video, 'Jednání zastupitelstva na YouTube',
         f'Video z posledního jednání: Zastupitelstvo {zm["number"]}/{zm["year"]}, {_datum_cz(zm["date"])}'),
    ]
    NOVY_PANEL = ' target="_blank" rel="noopener"'
    return ('<div class="zaznam-vse">' + ''.join(
        f'<a class="zaznam-vse-polozka" href="{esc(url)}"{NOVY_PANEL if url.startswith("http") else ""}><span class="zaznam-vse-nazev">{nazev}&nbsp;→</span><span class="zaznam-vse-popis">{popis}</span></a>'
        for url, nazev, popis in karty) + '</div>')


def _dash_zaznamy(kolik=10):
    """Vodorovně posuvný pás nad kartami témat: `kolik` nejnovějších karet jednání rady
    a zastupitelstva dohromady (viz _dash_shrnuti), seřazených podle data konání,
    nejnovější vlevo."""
    vyber = sorted(_dash_shrnuti('rada') + _dash_shrnuti('zm'), key=lambda k: k[0], reverse=True)[:kolik]
    if not vyber:
        raise SystemExit('CHYBA: dashboard - žádné jednání rady ani zastupitelstva s tématy')
    return ('<section class="zaznamy" aria-labelledby="zaznamy-nadpis">\n'
            '  <div class="zaznamy-hlava"><h2 class="display" id="zaznamy-nadpis"><a href="/jednani/">Poslední jednání</a></h2>'
            '<div class="zaznamy-sipky" hidden>'
            '<button type="button" class="zaznamy-zpet" aria-label="Předchozí karta" aria-controls="zaznamy-pas">‹</button>'
            '<button type="button" class="zaznamy-dal" aria-label="Další karta" aria-controls="zaznamy-pas">›</button></div></div>\n'
            '  <ol class="zaznamy-pas" id="zaznamy-pas">' + ''.join(f'<li>{html}</li>' for _, html in vyber)
            + f'<li>{_zaznam_vse()}</li></ol>\n</section>\n')


def _dash_temata():
    """Tři karty s hlavními tématy nad patičkou Domů: obrázek + název tématu, celá karta je odkaz.
    Obrázky: Obchvat = situační mapa v repu, Voda a Tělocvična = titulní obrázky z jejich stránek."""
    temata = [
        ('Obchvat', '/obchvat/', '/obchvat/situace.webp', 'Situační mapa trasy severního obchvatu Peček'),
        ('Voda', '/voda/', 'https://www.cestyapamatky.cz/img/galerie/pam/0571/2019-pecky-vodojem_02.jpg', 'Vodojem v Pečkách'),
        ('Tělocvična', '/telocvicna/', 'https://kolinsky.denik.cz/images/api/image/968x645/b4c/b4ceb93b-5fec-45ba-8cca-8886f71e2d78.webp', 'Vizualizace dostavby učeben a tělocvičny ZŠ Pečky'),
    ]
    karty = ''.join(
        f'<a class="tema-karta" href="{h}"><img src="{img}" alt="{esc(alt)}" loading="lazy">'
        f'<span class="tema-nazev">{esc(n)}</span></a>'
        for n, h, img, alt in temata)
    return f'<nav class="tema-karty" aria-label="Hlavní témata">{karty}</nav>'


def _dash_hra():
    """Banner na hru Prolet nad Pečkami (/hra/) nad bloky na Domů."""
    return ('<aside class="banner banner--sky banner--media dash-hra">\n'
            '  <div class="banner-body">\n'
            '    <h3 class="banner-title">Pojďte se proletět!</h3>\n'
            '    <p class="banner-text">PečkyBot létá nad Pečkami a sbírá kroužky, každý den přibude jedno místo.</p>\n'
            '    <div class="banner-actions"><a class="banner-cta" href="/hra/">Chci hrát</a></div>\n'
            '  </div>\n'
            '  <a class="dash-hra-img" href="/hra/" tabindex="-1" aria-hidden="true">'
            '<img src="/hra/banner-pilot.webp" width="600" height="604" alt=""></a>\n'
            '</aside>')


def render_dashboard(stav_rows):
    from datetime import date
    dnes = date.today().isoformat()
    zm, _volby = _dash_zastupitelstvo(dnes)  # banner „Zastupitelé pro období“ na Domů už není (odkaz je ve flashnews)
    # dva samostatné sloupce (vlevo Dnes a flashnews, vpravo noviny): sloupce se nenatahují podle sebe, takže mezi bloky nevznikají mezery;
    # na užších displejích se sloupce rozpustí do mřížky (grid-area v styles.css)
    levy = [_dash_dnes(dnes)]
    pravy = [_dash_noviny(), _dash_zmeny()]
    konec = [_dash_jednani(dnes), _dash_spolky()]   # až na konci stránky, pod kartami témat
    sloupec = lambda karty: '<div class="dash-col">\n' + '\n'.join(karty) + '\n</div>'
    return (zm + '\n'
            + _dash_hra() + '\n'
            # .dash-vrch drží horní bloky a pás jednání pohromadě, ať jde na mobilu pás před noviny
            + '<div class="dash-vrch">\n'
            + f'<div class="dash-grid dash-bento">\n'
            + sloupec(levy) + '\n' + sloupec(pravy) + '\n</div>\n'
            + _dash_zaznamy() + '\n</div>\n'
            + _dash_temata() + '\n'
            + '<div class="dash-grid dash-konec">\n' + '\n'.join(konec) + '\n</div>')


# Znovupoužitelná komponenta "rozcestník volebních ročníků" - řádek buttonů,
# od nejnovějšího po nejstarší. Používá se jak na rozcestníku /volby/ (bez
# nadpisu, mezi perexem a grafem účasti), tak nad nadpisem každé jednotlivé
# stránky ročníku (/volby/2018/, /volby/2022/, /volby/2026/), kde navíc
# zvýrazní aktivní rok. Zdroj pravdy pro seznam ročníků je tenhle slovník -
# při založení dalšího ročníku (po 2026) přidat sem, do MANIFEST i do
# volby/README.md.
VOLBY_ROCNIKY = ['2026', '2022', '2018', '2014']  # nejnovější -> nejstarší
VOLBY_SLUG_TO_ROK = {'volby2026': '2026', 'volby2022': '2022', 'volby2018': '2018', 'volby2014': '2014'}


def render_volby_rocniky(current_slug):
    current_rok = VOLBY_SLUG_TO_ROK.get(current_slug)
    items = []
    for rok in VOLBY_ROCNIKY:
        cls = 'year-btn active' if rok == current_rok else 'year-btn'
        items.append(f'<a class="{cls}" href="/volby/{rok}/">{rok}</a>')
    return ('<nav class="year-nav" aria-label="Volební ročníky">\n  '
            + '\n  '.join(items) + '\n</nav>')


def render_volby_zastupitele(current_slug):
    """Vystředěný výpis avatarů zvolených zastupitelů ročníku (7 na řádek).
    Zvolení = vazby `kandidatka` s rolí „(zvolen…)“ z lide/affiliations.json;
    pořadí podle osobních hlasů z tabulky „Hlasů“ ve stránce ročníku."""
    rok = VOLBY_SLUG_TO_ROK.get(current_slug)
    if not rok:
        return ''
    affs = json.loads(read('lide/affiliations.json'))['affiliations']
    people = {p['id']: p for p in json.loads(read('lide/people.json'))['people']}
    elected = [(a['person_id'], a['organization_id']) for a in affs
               if a['role_type'] == 'kandidatka' and a['from'].startswith(rok)
               and '(zvolen' in a['role'] and a['person_id'] in people]
    # pořadí podle tabulky s hlasy
    src = read(f'content/{current_slug}.html')
    order = []
    for t in re.findall(r'<table class="register">.*?</table>', src, re.S):
        if '<th>Hlasů</th>' in t:
            for row in re.findall(r'<tr[^>]*>\s*<td>[\d\s\u00a0]+</td>\s*<td>(.*?)</td>', t, re.S):
                tag = re.search(r'<span class="tag">([^<]*)</span>', row)
                funkce = tag.group(1).strip() if tag else ''
                if not re.search(r'starost|radní', funkce, re.I):
                    funkce = ''
                order.append((re.sub(r'<[^>]+>', '', row).replace('&nbsp;', ' ').replace('\u00a0', ' '), funkce))
            break

    def pos(pid):
        p = people[pid]
        for i, (n, _) in enumerate(order):
            if any(f"{p['first_name']} {ln}" in n
                   for ln in [p['last_name']] + list(p.get('former_last_names') or [])):
                return i
        return len(order)
    elected.sort(key=lambda e: pos(e[0]))
    items = []
    for pid, oid in elected:
        p = people[pid]
        name = ' '.join(x for x in (p.get('title_before'), p['first_name'], p['last_name']) if x)
        ph = [x for x in p.get('photos', []) if x.get('year') == int(rok)] or p.get('photos', [])
        color = f'var(--org-{oid})'
        if ph:
            inner = (f'<img class="av-img" src="{esc(ph[0]["url"])}" alt="{esc(name)}" '
                     f'title="{esc(name)}" loading="lazy" style="border-color:{color};">')
        else:
            ini = (p['first_name'][:1] + p['last_name'][:1]).upper()
            inner = f'<span class="av-init" style="background:{color};" title="{esc(name)}">{ini}</span>'
        i = pos(pid)
        funkce = order[i][1] if i < len(order) else ''
        chip = f'<span class="tag vz-funkce">{esc(funkce)}</span>' if funkce else ''
        items.append(f'<a class="av-link" href="/lide/{pid}.html">{inner}{chip}</a>')
    return ('<div class="volby-zastupitele" aria-label="Zvolení zastupitelé">\n  '
            + '\n  '.join(items) + '\n</div>')


def apply_pdf_url(html):
    """Odkazy na PDF Pečeckých novin přesměruje na PDF_BASE_URL (je-li vyplněné)."""
    if not PDF_BASE_URL:
        return html
    return html.replace('href="/noviny/Data/', f'href="{PDF_BASE_URL}/noviny/Data/')


def write_404():
    """404.html ze šablony content/404.html; GitHub Pages ji vydá pro každou
    neexistující adresu. Je-li vyplněné PDF_BASE_URL, odkazy na PDF, které skládá
    JavaScript nebo vedou odjinud, přesměruje tam i s #page=."""
    head = '<meta name="robots" content="noindex">'
    if PDF_BASE_URL:
        head += ("\n<script>if (location.pathname.indexOf('/noviny/Data/') === 0) "
                 f"location.replace({json.dumps(PDF_BASE_URL)} + location.pathname + location.hash);</script>")
    html = read('templates/page.html')
    # stránka nemá vlastní adresu — bez canonical a og:url
    html = re.sub(r'<(?:link rel="canonical"|meta property="og:url")[^>]*>\n', '', html)
    for klic, hodnota in (
            ('{{TITLE}}', 'Stránka nenalezena — Do Peček . cz'),
            ('{{DESCRIPTION}}', 'Na této adrese žádná stránka není.'),
            ('{{SITE_DOMAIN}}', SITE_DOMAIN),
            ('{{GA_MEASUREMENT_ID}}', GA_MEASUREMENT_ID),
            ('{{HEAD_SCRIPTS}}', head),
            ('{{NAV}}', build_nav('404')),
            ('{{CONTENT}}', read('content/404.html')),
            ('{{FOOTER}}', apply_active(read('assets/footer.html'), '404')),
            ('{{SITE_BASE_PATH}}', SITE_BASE_PATH)):
        html = html.replace(klic, hodnota)
    out = ROOT / '404.html'
    out.write_text(apply_base_path(nbsp_html(html)), encoding='utf-8')
    return ('404', out, '/404.html')


def apply_base_path(html):
    """Přepíše kořenově-absolutní interní odkazy (href="/...", src="/...",
    fetch('/...')) tak, aby fungovaly i při nasazení na GitHub Pages
    subcestě (SITE_BASE_PATH). Cíleně jen tyhle dva kontexty - ne plošně
    "každá uvozovka za lomítkem", to by rozbilo např. self-closing SVG
    tagy (rx="1.5"/><line .../>, kde "/" hned za uvozovkou není odkaz).
    Beze změny, pokud SITE_BASE_PATH == '' (vlastní doména na kořeni).
    """
    html = apply_pdf_url(html)
    if not SITE_BASE_PATH:
        return html
    html = re.sub(
        r'\b(href|src)="(/(?!/)[^"]*)"',
        lambda m: f'{m.group(1)}="{SITE_BASE_PATH}{m.group(2)}"', html)
    html = re.sub(
        r"fetch\('(/(?!/)[^']*)'",
        lambda m: f"fetch('{SITE_BASE_PATH}{m.group(1)}'", html)
    return html


def apply_active(html, current_slug):
    """Nahradí {{ACTIVE:slug}} placeholdery (navlinky žijí v assets/footer.html)."""
    def repl(m):
        slug = m.group(1)
        is_election_page = current_slug in {'volby', 'volby2014', 'volby2018', 'volby2022', 'volby2026'}
        return ' active' if slug == current_slug or (slug == 'volby' and is_election_page) else ''
    return re.sub(r'\{\{ACTIVE:([a-z0-9]+)\}\}', repl, html)


def build_nav(current_slug):
    # Slogan v hlavičce jen na homepage
    tagline = (f'<small class="tagline">{SLOGAN}</small>'
               if current_slug == 'domu' else '')
    sub = current_slug != 'domu'
    back = ('<svg class="brand-back" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4l-8 8 8 8" fill="none" '
            'stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>') if sub else ''
    html = (read('assets/nav.html').replace('{{TAGLINE}}', tagline)
            .replace('{{SUBCLASS}}', ' site--sub' if sub else '').replace('{{BACK}}', back))
    return apply_active(html, current_slug)


def out_file_for(path):
    """'/' -> index.html; '/jednani/' -> jednani/index.html;
    '/jednani/absence.html' -> jednani/absence.html (podstránka, ne adresář)"""
    if path == '/':
        return ROOT / 'index.html'
    if path.endswith('.html'):
        return ROOT / path.lstrip('/')
    return ROOT / path.strip('/') / 'index.html'


def build_all(stav_rows=None):
    _jednani_insta_json()
    _jednani_detail_json()
    _jednani_slozky()
    page_tpl = read('templates/page.html')
    footer_tpl = read('assets/footer.html')
    rows = stav_rows or parse_stav_sekci()
    stav_sekci = render_stav_sekci(rows)
    lastmods = lastmod_map(rows)
    kontroly = {r['url']: r['kontrola'] for r in rows if r['kontrola'] is not None}  # viditelné „Poslední kontrola“
    written = []
    extra_written = []
    extra_indexed = []  # podstránky z EXTRA_PAGES s lastmod (odkázané -> patří do sitemapy)

    stranky = [(slug, path, title, desc, helpers, slug, False, None)
               for slug, (path, title, desc, helpers) in MANIFEST.items()]
    stranky += [(slug, path, title, desc, helpers, nav_slug, True, lastmod)
                for slug, (path, title, desc, helpers, nav_slug, lastmod) in EXTRA_PAGES.items()]

    nejnovejsi_zmena = max((r['zmena']['iso'] for r in rows if r['zmena'] is not None), default=None)

    for slug, path, title, desc, needs_helpers, nav_slug, je_extra, extra_lastmod in stranky:
        if extra_lastmod == 'auto':
            extra_lastmod = nejnovejsi_zmena
        content = read(f'content/{slug}.html')
        content = content.replace('{{STAV_SEKCI}}', stav_sekci)
        if je_extra:
            if extra_lastmod is not None:
                content = apply_lastmod(
                    content, {'iso': extra_lastmod, 'raw': iso_to_cz(extra_lastmod), 'odhad': False})
        else:
            content = apply_lastmod(content, kontroly.get(path) or lastmods.get(path))
        if '{{NOVINY_INSTA}}' in content:
            content = content.replace('{{NOVINY_INSTA}}', _noviny_insta_banner())
        if '{{NOVINY_ZASTUPITELSTVO}}' in content:
            content = content.replace('{{NOVINY_ZASTUPITELSTVO}}', render_noviny_zastupitelstvo())
        if '{{DASHBOARD}}' in content:
            content = content.replace('{{DASHBOARD}}', render_dashboard(rows))
        if slug in VOLBY_SLUG_TO_ROK or slug == 'volby':
            content = content.replace('{{VOLBY_ROCNIKY}}', render_volby_rocniky(slug))
            content = content.replace('{{VOLBY_ZASTUPITELE}}', render_volby_zastupitele(slug))
        if slug == 'volby2026':  # tabulka všech kandidátů (zdroj zůstává ve content) → karty
            content = re.sub(r'<div class="table-scroll" style="margin-top:12px;">\s*<table class="register">\s*<thead><tr><th>Hlasů</th>.*?</table>\s*</div>',
                             lambda m: _volby_hlasy_karty('2026', vsichni=True), content, count=1, flags=re.S)
        if slug in ('volby2022', 'volby2018', 'volby2014'):  # tabulka zvolených podle hlasů → karty
            rok = VOLBY_SLUG_TO_ROK[slug]
            content = re.sub(r'<div class="table-scroll">\s*<table class="register">\s*<thead>\s*<tr><th>Hlasů</th>.*?</table>\s*</div>',
                             lambda m: _volby_hlasy_karty(rok, zdroj=m.group(0)), content, count=1, flags=re.S)
        if '{{VOLBY_HLASY_KARTY}}' in content:
            content = content.replace('{{VOLBY_HLASY_KARTY}}', _volby_hlasy_karty('2026'))
        nav = build_nav(nav_slug)
        footer = apply_active(footer_tpl, nav_slug)
        if slug in BEZ_RAMCE:
            nav = footer = ''
        head_scripts = '<script src="/assets/helpers.js"></script>' if needs_helpers else ''
        if je_extra and extra_lastmod is None:
            head_scripts = '<meta name="robots" content="noindex">\n' + head_scripts

        html = page_tpl
        if slug in ('kalendar-insta', 'jednani-insta', 'noviny-insta', 'usneseni-insta'):   # nástrojová stránka: bez přibližování na mobilu
            html = html.replace('initial-scale=1"', 'initial-scale=1, maximum-scale=1, user-scalable=no"', 1)
        html = html.replace('{{TITLE}}', title)
        html = html.replace('{{DESCRIPTION}}', desc)
        html = html.replace('{{PATH}}', path)
        html = html.replace('{{SITE_DOMAIN}}', SITE_DOMAIN)
        html = html.replace('{{GA_MEASUREMENT_ID}}', GA_MEASUREMENT_ID)
        html = html.replace('{{HEAD_SCRIPTS}}', head_scripts)
        html = html.replace('{{NAV}}', nav)
        html = html.replace('{{CONTENT}}', content)
        html = html.replace('{{FOOTER}}', footer)
        html = html.replace('{{SITE_BASE_PATH}}', SITE_BASE_PATH)
        if slug == 'peckybot':  # vlastní ikona: stejná jako web, na černém pozadí
            html = html.replace('<link rel="icon" href="/favicon.ico" sizes="48x48">\n', '')
            html = html.replace('/img/favicons/favicon-32.png', '/img/favicons/peckybot-favicon-32.png')
            html = html.replace('/img/favicons/icon-192.png', '/img/favicons/peckybot-icon-192.png')
            html = html.replace('/img/favicons/apple-touch-icon.png', '/img/favicons/peckybot-apple-touch-icon.png')
            html = html.replace('/img/og-image.png', '/img/peckybot/og-image.png')
        # vlastní náhled pro sdílení: <sekce>/og-image.png (1200×630); jinak výchozí /img/og-image.png
        elif path != '/' and path.endswith('/') and (ROOT / path.strip('/') / 'og-image.png').is_file():
            html = html.replace('/img/og-image.png', f'{path}og-image.png')
        html = nbsp_html(html)  # české pevné mezery, viz TYPOGRAFIE.md
        html = apply_base_path(html)

        out_path = out_file_for(path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html, encoding='utf-8')
        (extra_written if je_extra else written).append((slug, out_path, path))
        if je_extra and extra_lastmod is not None:
            extra_indexed.append((slug, out_path, path, extra_lastmod))

    return written, extra_written, extra_indexed


OSOBA_ZNACKA = '<!-- stranka-osoby:'


def _osoba_popis(p, vazby):
    """(zobrazené jméno, meta description) — u censor_surname jen iniciála."""
    if p.get('censor_surname'):
        ini = (p.get('last_name') or '').strip()[:1]
        jmeno = ' '.join(x for x in (p.get('first_name'), ini + '.' if ini else '') if x)
    else:
        jmeno = ' '.join(x for x in (p.get('title_before'), p.get('first_name'),
                                     p.get('last_name'), p.get('title_after')) if x)
    role = []
    for a in vazby:
        if a.get('current') and a['role_type'] != 'kandidatka':
            r = re.sub(r'\s*\((?:ne)?uvolněný\)\s*$', '', a['role'], flags=re.I).strip()
            if r and r not in role:
                role.append(r)
    if role:
        popis = f'{jmeno}: {", ".join(role[:3])}. Přehled funkcí a zdrojů na DoPeček.cz.'
    else:
        popis = f'{jmeno}: přehled funkcí a kandidatur v Pečkách se zdroji na DoPeček.cz.'
    return jmeno, popis


def build_osoby(stav_rows):
    """Samostatná stránka každé osoby: /lide/<id>.html ze šablony content/osoba.html.
    Stará id po sloučení záznamů (aliases) dostanou přesměrovací stránku.
    Indexují se (a jdou do sitemapy) jen osoby s funkcí a bez censor_surname."""
    people = json.loads(read('lide/people.json'))['people']
    vazby = {}
    for a in json.loads(read('lide/affiliations.json'))['affiliations']:
        vazby.setdefault(a['person_id'], []).append(a)
    zmena = lastmod_map(stav_rows).get('/lide/')

    zaklad = (read('templates/page.html')
              .replace('{{NAV}}', '')    # bez hlavičky a patičky, jako vyskakovací okno
              .replace('{{CONTENT}}', read('content/osoba.html'))
              .replace('{{FOOTER}}', '')
              .replace('{{SITE_DOMAIN}}', SITE_DOMAIN)
              .replace('{{GA_MEASUREMENT_ID}}', GA_MEASUREMENT_ID)
              .replace('{{SITE_BASE_PATH}}', SITE_BASE_PATH))

    written, indexed, soubory = [], [], set()
    for p in people:
        pid = p['id']
        for i in [pid] + p.get('aliases', []):
            if not re.fullmatch(r'[a-z0-9-]+', i) or i == 'index':
                raise SystemExit(f'CHYBA: id osoby „{i}“ nejde použít jako název stránky.')
        path = f'/lide/{pid}.html'
        jmeno, popis = _osoba_popis(p, vazby.get(pid, []))
        verejna = (not p.get('censor_surname')
                   and any(a['role_type'] != 'kandidatka' for a in vazby.get(pid, [])))
        head = '<script src="/assets/helpers.js"></script>'
        if not verejna:
            head = '<meta name="robots" content="noindex">\n' + head
        html = zaklad
        if verejna and p.get('photos'):
            foto = '/' + p['photos'][0]['url'].lstrip('/')
            html = re.sub(r'<meta property="og:image:(?:width|height)"[^>]*>\n', '', html)
            html = html.replace('/img/og-image.png', esc(foto)).replace('summary_large_image', 'summary')
        html = (html.replace('{{TITLE}}', esc(f'{jmeno} — Do Peček . cz'))
                .replace('{{DESCRIPTION}}', esc(popis))
                .replace('{{PATH}}', path)
                .replace('{{HEAD_SCRIPTS}}', head)
                .replace('{{OSOBA_JMENO}}', esc(jmeno))
                .replace('{{OSOBA_ID}}', pid))
        out = ROOT / path.lstrip('/')
        out.write_text(apply_base_path(nbsp_html(html)), encoding='utf-8')
        soubory.add(out)
        written.append((f'osoba:{pid}', out, path))
        if verejna and zmena:
            indexed.append((pid, out, path, zmena['iso']))

        for alias in p.get('aliases', []):
            cil = SITE_BASE_PATH + path
            stub = ROOT / 'lide' / f'{alias}.html'
            stub.write_text(
                f'<!DOCTYPE html>\n{OSOBA_ZNACKA} přesměrování starého id -->\n<html lang="cs"><head><meta charset="UTF-8">\n'
                f'<title>Přesměrování — Do Peček . cz</title>\n<meta name="robots" content="noindex">\n'
                f'<link rel="canonical" href="{SITE_DOMAIN}{path}">\n'
                f'<meta http-equiv="refresh" content="0; url={cil}">\n'
                f'<script>location.replace(\'{cil}\');</script>\n'
                f'</head><body><p><a href="{cil}">Pokračovat na vizitku</a></p></body></html>\n', encoding='utf-8')
            soubory.add(stub)

    # stránky osob, které z dat zmizely (poznají se podle značky generátoru)
    for f in (ROOT / 'lide').glob('*.html'):
        if f not in soubory and f.name != 'index.html' and OSOBA_ZNACKA in f.read_text(encoding='utf-8'):
            f.unlink()
    return written, indexed


JEDNANI_ZNACKA = '<!-- stranka-jednani:'


def _jednani_datum_cz(iso):
    r, m, d = iso.split('-')
    return f'{int(d)}. {int(m)}. {r}'


def _jednani_karta_nazev(m):
    """Název jednání jako na kartě (jKartaNazev v assets/jednani-detail.js)."""
    if not m.get('number'):
        return m.get('type') or ''
    bodies = m.get('bodies') or []
    if len(bodies) > 1:
        telesa = ' a '.join(b[:1].lower() + b[1:] for b in bodies if b != m['type'])
        return f'{m["type"]} a {telesa} č. {m["number"]}'
    jmeno = 'Rada města' if m['type'] == 'Rada' else m['type']
    return f'{jmeno} {m["number"]}/{m.get("year") or m["date"][:4]}'


def _jednani_nazev(zdroj, m):
    return m['doc_title'] if zdroj in ('starsi-jednani', 'noviny-jednani') and m.get('doc_title') else _jednani_karta_nazev(m)


def _jednani_stranka_popis(zdroj, m, temata):
    nazev, datum = _jednani_nazev(zdroj, m), _jednani_datum_cz(m['date'])
    polozky = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<p>(.*?)</p>', temata, re.S)]
    if polozky:
        popis = f'{nazev}, {datum}: ' + ' '.join(polozky[:2])
    elif zdroj in ('starsi-jednani', 'noviny-jednani'):
        popis = f'{nazev}: znění dokumentu z jednání ze dne {datum}.'
    else:
        popis = f'{nazev}, {datum}: program, usnesení a výsledky hlasování.'
    return popis if len(popis) <= 300 else popis[:297].rstrip() + '…'


def _jednani_stranka_staticky(zdroj, m, temata):
    """Obsah stránky jednání, který je v HTML už po buildu (pro vyhledávače a než se načte data.json)."""
    nazev, datum = _jednani_nazev(zdroj, m), _jednani_datum_cz(m['date'])
    out = [f'<h2 class="display">{esc(nazev)}</h2>', f'<p class="lede">{esc(datum)}</p>']
    if temata:
        out.append('<ul>' + temata.replace('<p>', '<li>').replace('</p>', '</li>') + '</ul>')
    body = [a.get('t') for a in m.get('agenda') or [] if a.get('t')]
    if body:
        out.append('<h3>Program</h3><ol>' + ''.join(f'<li>{esc(t)}</li>' for t in body) + '</ol>')
    out.append('<h3 class="search-status"><span class="spinner" aria-hidden="true"></span>Načítám jednání…</h3>')
    return '\n      '.join(out)


def _jednani_sousedi_nav(sousedi, zdroj_podle_id):
    """Odkazy na sousední jednání (další = novější vlevo, předchozí = starší vpravo) hned v HTML stránky,
    aby se vykreslily dřív než dorazí data.json; stejné značky jako jSousediHtml() v assets/jednani-detail.js."""
    def odkaz(x, trida, rel, text):
        plny = f'{_jednani_nazev(zdroj_podle_id.get(x["id"], ""), x)} ({_jednani_datum_cz(x["date"])})'
        return f'<a class="jd-soused jd-soused--{trida}" href="/jednani/{x["id"]}/" rel="{rel}" title="{esc(plny)}">{text}</a>'
    d, pr = sousedi.get('dalsi'), sousedi.get('predchozi')
    if not d and not pr:
        return ''
    return ('<nav class="jd-sousedi" aria-label="Další jednání">'
            + (odkaz(d, 'dalsi', 'next', '← Další jednání') if d else '')
            + (odkaz(pr, 'predchozi', 'prev', 'Předchozí jednání →') if pr else '') + '</nav>')


def build_jednani_stranky(stav_rows):
    """Samostatná stránka každého jednání: /jednani/<RRRR-MM-DD-typ>/ ze šablony content/jednani-detail.html
    (běžná stránka webu s hlavičkou a patičkou). Obsah vykresluje assets/jednani-detail.js z data.json ve stejné složce;
    v HTML je navíc titulek, popis, témata a program pro vyhledávače. Vrací (written, indexed) jako build_osoby."""
    zmena = lastmod_map(stav_rows).get('/jednani/')
    zaklad = (read('templates/page.html')
              .replace('{{NAV}}', build_nav('jednani'))    # běžné záhlaví a patička webu (sekce Jednání)
              .replace('{{CONTENT}}', read('content/jednani-detail.html'))
              .replace('{{FOOTER}}', apply_active(read('assets/footer.html'), 'jednani'))
              .replace('{{SITE_DOMAIN}}', SITE_DOMAIN)
              .replace('{{GA_MEASUREMENT_ID}}', GA_MEASUREMENT_ID)
              .replace('{{SITE_BASE_PATH}}', SITE_BASE_PATH)
              .replace('{{HEAD_SCRIPTS}}', '<script src="/assets/helpers.js"></script>'))
    zdroj_podle_id = {z[0]: z[2] for z in JEDNANI_ZAZNAMY}
    written, indexed, soubory = [], [], set()
    for jid, legacy, zdroj, m, temata in JEDNANI_ZAZNAMY:
        path = f'/jednani/{jid}/'
        nazev = _jednani_nazev(zdroj, m)
        titulek = f'{nazev} ({_jednani_datum_cz(m["date"])}) — Do Peček . cz'
        html = (zaklad.replace('{{TITLE}}', esc(titulek))
                .replace('{{DESCRIPTION}}', esc(_jednani_stranka_popis(zdroj, m, temata)))
                .replace('{{PATH}}', path)
                .replace('{{JEDNANI_STATICKY}}', _jednani_stranka_staticky(zdroj, m, temata))
                .replace('{{JEDNANI_SOUSEDI}}', _jednani_sousedi_nav(JEDNANI_SOUVISEJICI.get(jid, {}).get('sousedi', {}), zdroj_podle_id))
                .replace('{{JEDNANI_ID}}', jid)
                .replace('{{JEDNANI_TYP}}', {'Rada': 'rada', 'Zastupitelstvo': 'zm'}.get(m['type'], 'other')))   # barva stránky jako karta (jRowTypeClass)
        out = ROOT / 'jednani' / jid / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        text = apply_base_path(nbsp_html(html))
        if not out.exists() or out.read_text(encoding='utf-8') != text:
            out.write_text(text, encoding='utf-8')
        soubory.add(out)
        written.append((f'jednani:{jid}', out, path))
        if zmena:
            indexed.append((jid, out, path, zmena['iso']))
    # stránky jednání, která ve zdrojích už nejsou (poznají se podle značky generátoru)
    for slozka in (ROOT / 'jednani').iterdir():
        f = slozka / 'index.html'
        if slozka.is_dir() and JEDNANI_SLOZKA_RE.match(slozka.name) and f.exists() and f not in soubory \
                and JEDNANI_ZNACKA in f.read_text(encoding='utf-8'):
            f.unlink()
    return written, indexed


def build_sitemap(written, stav_rows, extra_indexed=None):
    """Vygeneruje sitemapu s datem poslední obsahové změny sekce.

    Tabulka „Stav sekcí“ v README je projektový changelog a její sloupec
    „Změna“ je zdroj pravdy pro <lastmod>. Datum kontroly sem nepatří:
    kontrola bez změny obsahu nemění stránku, kterou má vyhledávač indexovat.
    """
    lastmod_by_path = {url: d['iso'] for url, d in lastmod_map(stav_rows).items()}
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for slug, out_path, path in written:
        lastmod = lastmod_by_path.get(path)
        if lastmod is None:
            raise SystemExit(f'CHYBA: pro sitemapu chybí datum změny sekce {slug}.')
        lines.extend([
            '  <url>',
            f'    <loc>{SITE_DOMAIN}{path}</loc>',
            f'    <lastmod>{lastmod}</lastmod>',
            '  </url>',
        ])
    for slug, out_path, path, lastmod in (extra_indexed or []):
        lines.extend([
            '  <url>',
            f'    <loc>{SITE_DOMAIN}{path}</loc>',
            f'    <lastmod>{lastmod}</lastmod>',
            '  </url>',
        ])
    lines.append('</urlset>')
    (ROOT / 'sitemap.xml').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    robots = f"User-agent: *\nAllow: /\nSitemap: {SITE_DOMAIN}/sitemap.xml\n"
    (ROOT / 'robots.txt').write_text(robots, encoding='utf-8')


# ---------------------------------------------------------------- validace

TAG_RE = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)([^>]*)>')
VOID_TAGS = {'area','base','br','col','embed','hr','img','input','link',
             'meta','param','source','track','wbr'}


def strip_noise(html):
    html = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    html = re.sub(r'<script\b.*?</script>', '', html, flags=re.S)
    html = re.sub(r'<style\b.*?</style>', '', html, flags=re.S)
    return html


def check_tag_balance(html, label):
    stack = []
    for m in TAG_RE.finditer(strip_noise(html)):
        closing, name, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID_TAGS or attrs.rstrip().endswith('/'):
            continue
        if closing:
            if not stack or stack[-1] != name:
                print(f'  CHYBA tag balance ({label}): neočekávaný </{name}>, '
                      f'zásobník: {stack[-3:]}')
                return False
            stack.pop()
        else:
            stack.append(name)
    if stack:
        print(f'  CHYBA tag balance ({label}): nezavřené tagy: {stack}')
        return False
    return True


def check_js_syntax(stranky):
    """Syntaxe vložených skriptů u dvojic (label, html), všechny jedním procesem node.
    Vrací labely stránek s chybou."""
    bloky = [(label, i, m.group(1))
             for label, html in stranky
             for i, m in enumerate(re.finditer(r'<script\b[^>]*>(.*?)</script>', html, flags=re.S))
             if m.group(1).strip()]  # externí <script src="..."></script> nemá tělo ke kontrole
    skript = ('const bloky = JSON.parse(require("fs").readFileSync(0, "utf8"));'
              'console.log(JSON.stringify(bloky.map(b => { try { new Function(b); return null; }'
              ' catch (e) { return String(e); } })));')
    result = subprocess.run(['node', '-e', skript], input=json.dumps([b for _, _, b in bloky]),
                            capture_output=True, text=True, check=True)
    chybne = set()
    for (label, i, _), chyba in zip(bloky, json.loads(result.stdout)):
        if chyba:
            print(f'  CHYBA JS syntaxe ({label}, blok {i}): {chyba[:300]}')
            chybne.add(label)
    return chybne


def check_js_soubor(cesta):
    """Syntaxe samostatného skriptu (assets/*.js), který se nevkládá do stránky přímo."""
    result = subprocess.run(['node', '-e', f'new Function({read(cesta)!r})'], capture_output=True, text=True)
    if result.returncode != 0:
        print(f'  CHYBA JS syntaxe ({cesta}): {result.stderr.strip()[:300]}')
        return False
    print(f'  OK  {cesta}')
    return True


def validate(written):
    stranky = [(slug, out_path.read_text(encoding='utf-8')) for slug, out_path, _ in written]
    chybne_js = check_js_syntax(stranky)
    all_ok = not chybne_js
    for (slug, html), (_, _, path) in zip(stranky, written):
        ok = check_tag_balance(html, slug)
        if ok and slug not in chybne_js:
            print(f'  OK  {slug:12s} {path}')
        all_ok = all_ok and ok
    return all_ok


def check_ucast_bodu():
    """Rada/zastupitelstvo se zápisem musí mít u bodů údaje ze zápisu (`vyjadrili`, `predsedajici`, ...).

    Doplňuje je `jednani/scripts/doplnit-ucast-bodu.py` hned při zakládání dat nového jednání
    (jednani/README.md, krok 5b.4b). Bez nich by web u bodů bez důvodové
    zprávy ukazoval jen hlášku o chybějící zprávě."""
    meetings = json.loads(read('jednani/pecky-jednani.json'))['meetings']
    chybi = [m['label'].replace('\xa0', ' ') for m in meetings
             if m.get('type') in ('Rada', 'Zastupitelstvo') and (m.get('links') or {}).get('minutes') and m.get('agenda')
             and not any(a.get('vyjadrili') or a.get('predsedajici') for a in m['agenda'])]
    if chybi:
        print('CHYBA: jednání se zápisem bez údajů ze zápisu u bodů: ' + ', '.join(chybi))
        print('       spusť: python3 jednani/scripts/doplnit-ucast-bodu.py <datum>-<typ>   (např. 2026-12-07-rada)')
    return not chybi


def check_stitky_usneseni():
    """Štítek výsledku usnesení musí sedět s textem (scripts/kontrola-stitku.js)."""
    result = subprocess.run(['node', str(ROOT / 'scripts/kontrola-stitku.js')], capture_output=True, text=True)
    print('  ' + (result.stdout + result.stderr).strip())
    return result.returncode == 0


if __name__ == '__main__':
    nezname = [a for a in sys.argv[1:] if a != '--no-check']
    if nezname:  # --help i překlep: jen nápověda, nic se negeneruje
        print(__doc__.strip())
        sys.exit(0 if nezname[0] in ('-h', '--help') else 2)
    build_org_colors()
    build_noviny_issues()
    build_peckybot_index()
    build_peckybot_tools()
    stav_rows = parse_stav_sekci()
    written, extra_written, extra_indexed = build_all(stav_rows)
    osoby, osoby_indexed = build_osoby(stav_rows)
    jednani_stranky, jednani_indexed = build_jednani_stranky(stav_rows)
    build_sitemap(written, stav_rows, extra_indexed + osoby_indexed + jednani_indexed)
    chybova = write_404()
    indexed_slugs = {slug for slug, *_ in extra_indexed}
    hidden_count = len([e for e in extra_written if e[0] not in indexed_slugs])
    print(f'Vygenerováno {len(written)} stránek '
          f'(+ {len(extra_written)} podstránek z EXTRA_PAGES, '
          f'z toho {hidden_count} neprolinkovaných) '
          f'+ {len(osoby)} stránek osob ({len(osoby_indexed)} v sitemapě) '
          f'+ {len(jednani_stranky)} stránek jednání ({len(jednani_indexed)} v sitemapě) '
          f'+ sitemap.xml + robots.txt.')
    if '--no-check' not in sys.argv:
        print('Validace (tag balance + JS syntax + údaje ze zápisu k bodům):')
        ok = validate(written + extra_written + osoby[:1] + jednani_stranky[:1] + [chybova]) and check_js_soubor('assets/jednani-detail.js') and check_ucast_bodu()
        ok = check_stitky_usneseni() and ok
        if not ok:
            print('NĚKTERÉ STRÁNKY MAJÍ CHYBU — viz výš.')
            sys.exit(1)
        print('Vše OK.')
