#!/usr/bin/env python3
"""
Aktualizace všech odkazů na katastrální parcely na webu pecky.online —
jediný skript pro dvě navazující věci:

A) Sekce Pozemky (panel-pozemky v content/pozemky.html): tabulky
   Nákup/Prodej sestavené z usnesení o prodeji/nákupu pozemku, s klikacím
   sloupcem Parcela.
B) Obecné prolinkování zmínek "parc. NNNN" kdekoli v textu usnesení
   a bodů programu v sekci Jednání (jLinkParcely() v content/jednani.html) —
   dřív jednani/katastr-odkazy.json, teď parcely-odkazy.json
   generovaný tímhle skriptem.

DŮLEŽITÉ (od migrace na vícestránkový web):
tenhle skript edituje content/pozemky.html, ne přímo veřejnou stránku —
po jeho běhu je vždy potřeba ještě spustit `python3 scripts/build.py`,
ať se změna promítne i do vygenerovaného pozemky/index.html.

Co dělá (v pořadí):
1. Načte/aktualizuje jednani/parcely-pozemky.json — katastr-přesnou
   cache "katastr|číslo parcely" -> RUIAN ID (zdroj pravdy pro obě části A i B).
2. (A) Projde usnesení o prodeji/nákupu pozemku, vytáhne parcelní číslo,
   katastr, cenu, klasifikuje nákup/prodej, dohledá chybějící RUIAN ID
   a přegeneruje obě HTML tabulky přímo v content/pozemky.html. Ověří
   balanci HTML tagů po zásahu.
3. (B) Projde úplně všechna usnesení a body programu (ne jen ty
   o pozemcích), najde všechny zmínky "parc. NNNN", pro každé číslo
   zjistí katastr ze všech míst, kde se objevuje — pokud se katastr
   napříč výskyty shoduje, dohledá RUIAN ID a přidá do ploché mapy
   parcely-odkazy.json; pokud koliduje (stejné číslo, různý katastr —
   viz POZOR níže), číslo se záměrně nepodlinkuje.

POZOR — proč katastr-odkazy.json (do 23. 8. 2026) obsahoval chybu a byl smazán:
Byl to globální mapa "číslo parcely -> URL" bez rozlišení katastrálního
území, ale číslo parcely je unikátní jen v rámci jednoho katastru —
různé katastry mají běžně stejná čísla. Potvrzený příklad: parcela
"254" existuje jak v k.ú. Pečky (362 m²), tak jako 254/1 a 254/2 v k.ú.
Velké Chvalovice (483 a 36 m²) — stará mapa měla pro klíč "254" jen
jednu z nich, špatnou pro usnesení, které mluvilo o té druhé. Tenhle
skript už tuhle třídu chyby nemůže zopakovat — u kolidujících čísel
raději nepodlinkuje (viz build_general_links), než aby odkázal na
špatnou parcelu.

Spouštět: `python3 jednani/scripts/update-pozemky.py`
(z kořene repa; síťové dohledávání běží jen pro nová čísla, jinak rychlé).
"""
import datetime
import json
import re
import sys
import time
import html
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JEDNANI_JSON = ROOT / 'jednani' / 'pecky-jednani.json'
CACHE_JSON = ROOT / 'jednani' / 'parcely-pozemky.json'
POZEMKY_CONTENT = ROOT / 'content' / 'pozemky.html'
TODAY = datetime.date.today().isoformat()

# katastrální území použitá v tabulkách Pozemky a jejich kód (kodKuDr na vdp.cuzk.gov.cz)
# POZOR: u víceznačných názvů (např. "Radim" existuje jako "Radim", "Radim u Jičína",
# "Radim u Kolína" atd.) vybrat konkrétní kód ručně přes vdp.cuzk.gov.cz/vdp/ruian/parcely
# (vyhledání dle katastrálního území) — needit hádat podle prvního našeptaného výsledku.
KAT_CODES = {
    'Pečky': '718823',
    'Velké Chvalovice': '778842',
    'Dobřichov': '627801',
    'Plaňany': '721387',
    'Blinka': '721361',
    'Tatce': '765171',
    'Radim': '737780',  # = "Radim u Kolína" (NE plain "Radim", to je jiné k.ú. jinde v ČR)
}

# ruční přepisy pro parcely, které se v mezičase rozdělily (kmenové číslo bez
# poddělení už v aktuální evidenci neexistuje, ale usnesení jej tak uvádí) —
# vybrané sub-parcely odpovídají výměře/kontextu v textu usnesení, viz
# katastr-parcely-v-usneseních.md / poznámka u "531" a "254" v tomto skriptu.
MANUAL_OVERRIDES = {
    ('Dobřichov', '164'): '34411757010',       # pozemková (ne "st. 164" stavební)
    ('Pečky', '531'): '98114311010',            # 531/1 — původní 531 (12 345 m2) se rozdělila na 531/1+531/2
    ('Velké Chvalovice', '254'): '103482869010',  # 254/2 (36 m2) — odpovídá "prodej části pozemku cca 36 m2"
}

SALE_KW = re.compile(r'prodej|prodat|prodává|prodeji|koup[ei]|odkoup|výkup|nákup|nakoupit', re.I)
PARC_ITEM_RE = re.compile(r'č\.?\s*p(?:arc)?\.?\s*(\d+(?:/\d+)?)', re.I)
KATASTR_RE = re.compile(r'k\.?\s*ú\.?\s*([A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ][\wÁ-ž]*(?:\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ][\wÁ-ž]*)*)')
# fallback pro případy, kdy text zmiňuje obec/katastr jen skloněně a bez "k.ú." prefixu
# (např. "ve Velkých Chvalovicích") — porovnání podle neměnného slovního základu, ne přesné shody
KATASTR_STEM_FALLBACK = [
    ('Chvalovic', 'Velké Chvalovice'),
    ('Dobřichov', 'Dobřichov'),
    ('Plaňan', 'Plaňany'),
    ('Tatc', 'Tatce'),
    ('Blink', 'Blinka'),
]
LV_RE = re.compile(r'LV\s*\d+', re.I)
CELK_RE = re.compile(r'celkov\w*\s+(?:kupní\s+)?cen\w*[^.]*?([\d][\d\s.,]*\d)\s*,?-?\s*Kč(\s*bez DPH)?', re.I)
PERSQM_RE = re.compile(r'([\d][\d\s.,]{0,10}\d)\s*,?-?\s*Kč\s*/{1,2}\s*m\s*2', re.I)
ANYPRICE_RE = re.compile(r'([\d][\d\s.,]{0,12}\d)\s*,?-?\s*Kč', re.I)

# usnesení, která obsahují klíčová slova, ale nejsou skutečný nákup/prodej
# (společné položky programu sdílející item-label se skutečným usnesením) —
# doplňovat ručně, pokud se objeví další podobný případ.
EXCLUDE_N = {'UZ-38-5/21'}  # mandát k přípravě projektu na už koupených pozemcích, ne nová koupě


def classify(item):
    return 'prodej' if re.search(r'prodej|prodat|prodává', item.lower()) else 'nákup'


def detect_katastr(*texts):
    """Zkusí určit katastrální území z jednoho nebo více textů (typicky item + text
    usnesení, nebo jen text bodu programu). Vrací '' pokud se nepodaří — needit hádat."""
    for t in texts:
        if not t:
            continue
        if 'V.Ch' in t:
            # zkratka "k.ú. V.Ch." by generický regex níže matchnul jen jako "V" (zastaví se na tečce)
            return 'Velké Chvalovice'
        kat_m = KATASTR_RE.search(t)
        if kat_m:
            return kat_m.group(1).strip()
    for t in texts:
        if not t:
            continue
        for stem, name in KATASTR_STEM_FALLBACK:
            if stem in t:
                return name
    return ''


def norm_num(s):
    s = s.strip().rstrip('.,').replace(' ', '')
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r'[.,](?=\d{3}(\D|$))', '', s)
    s = re.sub(r'[.,]\d{1,2}$', '', s)
    try:
        return int(s)
    except ValueError:
        return None


STARSI_SALE_JSON = ROOT / 'jednani' / 'starsi-jednani.json'
STARSI_SPLIT_RE = re.compile(r'(?:(?<=\s)|^)(?=(?:[a-zA-Z]|\d{1,2})\)\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ„"])')
STARSI_EXCLUDE_HEAD_RE = re.compile(r'^(?:[a-zA-Z]|\d{1,2})\)\s+(?:přesunutí|zrušení|odložení|stažení)', re.I)


def extract_rows_starsi(skip_dates):
    """Řádky z textů starších jednání (starsi-jednani.json: úřední deska + archiv města). Bod zápisu/usnesení
    = úsek textu od „a) …“ po další „b) …“. Berou se body s klíčovými slovy nákupu/prodeje a parcelou v úvodu.
    Noviny (noviny-jednani.json) se nezpracovávají — jsou to přepisy výtahů, ne celé zápisy."""
    if not STARSI_SALE_JSON.exists():
        return []
    inferred = {}
    if STARSI_LINKS_JSON.exists():
        inferred = json.loads(STARSI_LINKS_JSON.read_text(encoding='utf-8')).get('inferred_katastr', {})
    out = []
    for m in json.loads(STARSI_SALE_JSON.read_text(encoding='utf-8'))['meetings']:
        if m['date'] in skip_dates:
            continue
        text = re.sub(r'\s+', ' ', m.get('text') or '')
        for part in STARSI_SPLIT_RE.split(text):
            head = part[:220]
            if STARSI_EXCLUDE_HEAD_RE.match(head):
                continue
            if not (SALE_KW.search(head) and re.search(r'pozemk|parc', head, re.I)):
                continue
            body = re.split(r'\bHlasování\b', part, 1)[0].strip()
            parcs = list(dict.fromkeys(STARSI_PARC_RE.findall(body[:600])))   # ne PARC_ITEM_RE: „čp. 990“ je číslo popisné
            if not parcs:
                continue
            title = re.sub(r'^(?:[a-zA-Z]|\d{1,2})\)\s+', '', body)
            cut = re.search(r'(?<=[a-zěščřžýáíé\)])\.\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])', title[60:])
            title = title[:60 + cut.start()] if cut else title
            if len(title) > 230:
                title = title[:230].rsplit(' ', 1)[0] + ' …'
            kat = detect_katastr(body[:600]) or (inferred.get(m['id']) or {}).get(parcs[0], '')
            parc = ', '.join(parcs[:4]) + (f' + {len(parcs) - 4} dalších' if len(parcs) > 4 else '')
            price_disp, price_num = '', None
            celk_m = CELK_RE.search(body)
            celkem_m = re.search(r'tzn\.?\s*celkem\s+([\d][\d\s.,]*\d)\s*,?-?\s*Kč', body)
            persqm_m = PERSQM_RE.search(body)
            any_m = ANYPRICE_RE.search(body)
            if celkem_m and norm_num(celkem_m.group(1)) and not celk_m:
                price_num = norm_num(celkem_m.group(1))
                price_disp = f'{price_num:,}'.replace(',', ' ') + ' Kč'
            elif celk_m and norm_num(celk_m.group(1)):
                price_num = norm_num(celk_m.group(1))
                price_disp = f'{price_num:,}'.replace(',', ' ') + ' Kč' + (' bez DPH' if celk_m.group(2) else '')
            elif persqm_m and (not any_m or persqm_m.start() <= any_m.start()) and norm_num(persqm_m.group(1)):
                price_disp = f'{norm_num(persqm_m.group(1)):,}'.replace(',', ' ') + ' Kč/m2'
            elif any_m and norm_num(any_m.group(1)):
                price_num = norm_num(any_m.group(1))
                price_disp = f'{price_num:,}'.replace(',', ' ') + ' Kč'
            zm = m['type'] == 'Zastupitelstvo'
            out.append(dict(
                date=m['date'], typ=m['type'], n=('usnesení ZM' if zm else 'zápis RM'), item=title, parc=parc,
                kat=kat, cls=classify(head), price_disp=price_disp, price_num=price_num,
                url=(m.get('links') or {}).get('minutes', ''), meeting_number=m.get('number'),
                meeting_label=None if (zm and m.get('number')) else f'Jednání {meeting_genitive(m["type"])} {fmt_date(m["date"])}',
            ))
    return out


def extract_rows(data):
    rows = []
    for m in data['meetings']:
        for r in m['resolutions']:
            item = r.get('item', '')
            if r['n'] in EXCLUDE_N:
                continue
            if not (SALE_KW.search(item) and re.search(r'pozemk|parc', item, re.I)):
                continue
            text = re.sub(r'\s+', ' ', r.get('text', '') or '')

            parcs = PARC_ITEM_RE.findall(item) or PARC_ITEM_RE.findall(text)
            parc_list = list(dict.fromkeys(parcs))
            if len(parc_list) > 4:
                parc = ', '.join(parc_list[:4]) + f' + {len(parc_list) - 4} dalších'
            else:
                parc = ', '.join(parc_list)
            if not parc:
                lvs = LV_RE.findall(item) or LV_RE.findall(text)
                parc = ', '.join(dict.fromkeys(lvs)) if lvs else ''

            kat = detect_katastr(item, text)

            celk_m = CELK_RE.search(text)
            persqm_m = PERSQM_RE.search(text)
            price_disp, price_num = '', None
            if celk_m:
                num = norm_num(celk_m.group(1))
                price_num = num
                if num:
                    price_disp = f'{num:,}'.replace(',', ' ') + ' Kč' + (' bez DPH' if celk_m.group(2) else '')
            else:
                any_m = ANYPRICE_RE.search(text)
                if persqm_m and (not any_m or persqm_m.start() <= (any_m.start() if any_m else 1 << 30)):
                    num = norm_num(persqm_m.group(1))
                    if num:
                        price_disp = f'{num:,}'.replace(',', ' ') + ' Kč/m2'
                elif any_m:
                    num = norm_num(any_m.group(1))
                    price_num = num
                    if num:
                        price_disp = f'{num:,}'.replace(',', ' ') + ' Kč'

            rows.append(dict(
                date=m['date'], typ=r['n'][1] if False else ('Zastupitelstvo' if r['n'].startswith('UZ') else 'Rada'),
                n=r['n'], item=item, parc=parc, kat=kat, cls=classify(item),
                price_disp=price_disp, price_num=price_num, url=r.get('url', ''),
                meeting_number=m.get('number'),
            ))
    rows += extract_rows_starsi({m['date'] for m in data['meetings']})
    rows.sort(key=lambda x: x['date'], reverse=True)

    # dedup: "kanonický" řádek = zastupitelstvo, pokud ke stejnému (cls,parc,kat,price) existuje,
    # jinak rada (viz metodika v odpovědi z 23. 8. 2026 — dřívější schvalovací krok se nepočítá dvakrát)
    from collections import defaultdict
    groups = defaultdict(list)
    for r in rows:
        groups[(r['cls'], r['parc'], r['kat'], r['price_disp'])].append(r)
    canonical_ids = set()
    for grp in groups.values():
        zm = [r for r in grp if r['typ'] == 'Zastupitelstvo']
        canonical_ids.add(id(zm[0] if zm else grp[0]))
    for r in rows:
        r['canonical'] = id(r) in canonical_ids
    return rows


def lookup_ruian(kat, parcelnum):
    if (kat, parcelnum) in MANUAL_OVERRIDES:
        return MANUAL_OVERRIDES[(kat, parcelnum)], None
    kod = KAT_CODES.get(kat)
    if not kod:
        return None, f'neznámý katastr kód pro "{kat}" — doplnit do KAT_CODES'
    km, pod = (parcelnum.split('/', 1) + [''])[:2] if '/' in parcelnum else (parcelnum, '')
    url = (f'https://vdp.cuzk.gov.cz/vdp/ruian/parcely?kodKuDr={kod}&druhCislovaniPa='
           f'&kmCisPa={km}&podCisPa={pod}&sort=PARCELA1&search=')
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read().decode('utf-8', errors='ignore')
    except Exception as e:  # noqa: BLE001
        return None, str(e)
    ids = list(dict.fromkeys(re.findall(r'/vdp/ruian/parcely/(\d+)', body)))
    if len(ids) == 1:
        return ids[0], None
    if not ids:
        return None, 'nenalezeno (zkontrolovat kmenové číslo/poddělení/katastr ručně)'
    return None, f'nejednoznačné, vyžaduje ruční MANUAL_OVERRIDES: {ids}'


def load_cache():
    if CACHE_JSON.exists():
        return json.loads(CACHE_JSON.read_text(encoding='utf-8')).get('parcely', {})
    return {}


def save_cache(cache):
    CACHE_JSON.write_text(json.dumps({
        '_comment': ('Katastr-přesná mapa "katastr|číslo parcely" -> RUIAN ID. Zdroj pravdy '
                     'pro odkazy na parcely na celém webu (tabulky Pozemky i obecné prolinkování '
                     'v Jednání, viz parcely-odkazy.json). Generuje a doplňuje '
                     'jednani/scripts/update-pozemky.py.'),
        'count': len(cache),
        'parcely': dict(sorted(cache.items())),
    }, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def update_cache(rows, cache):
    needed = set()
    for r in rows:
        if r['kat'] not in KAT_CODES or not r['parc']:
            continue
        for token in r['parc'].split(', '):
            token = token.strip()
            if not token or token.startswith('LV') or 'dalších' in token:
                continue
            needed.add((r['kat'], token))

    new_count = 0
    errors = []
    for kat, num in sorted(needed):
        key = f'{kat}|{num}'
        if key in cache:
            continue
        rid, err = lookup_ruian(kat, num)
        if rid:
            cache[key] = rid
            new_count += 1
        else:
            errors.append((key, err))
        time.sleep(0.15)

    save_cache(cache)

    if errors:
        print(f'POZOR: {len(errors)} parcel se nepodařilo dohledat automaticky:', file=sys.stderr)
        for key, err in errors:
            print(f'  {key}: {err}', file=sys.stderr)
        print('Doplň je ručně do MANUAL_OVERRIDES v tomto skriptu a spusť znovu.', file=sys.stderr)

    return cache


# ===== Obecné prolinkování zmínek "parc. NNNN" v celém Jednání (nahrazuje katastr-odkazy.json) =====
# Na rozdíl od tabulek Pozemky (kde katastr u řádku už známe) tady skenujeme VŠechna usnesení
# i body programu v celém pecky-jednani.json — číslo parcely bez katastru je nejednoznačné,
# takže pro každé číslo sesbíráme katastr ze VŠECH míst, kde se objeví, a:
#  - pokud se katastr napříč všemi výskyty shoduje (nebo ho neznáme jen u části z nich) → dohledáme
#    a přidáme do finální ploché mapy (GENERAL_LINKS_JSON), kterou používá jLinkParcely() v content/jednani.html,
#  - pokud se katastr u různých výskytů LIŠÍ (kolize, viz případ parcely "254" — Pečky vs.
#    Velké Chvalovice) → číslo se do mapy vůbec nepřidá (raději nepodlinkovat, než odkázat špatně).
GENERAL_LINKS_JSON = ROOT / 'jednani' / 'parcely-odkazy.json'
GENERAL_PARC_RE = re.compile(r'parc\.?\s*(\d{1,5}(?:/\d{1,3})?)', re.I)
# výčet za prvním číslem: další čísla s lomítkem navazující čárkou nebo „a“ („parc. 355 a 342/37“);
# stejné pravidlo jako J_PARC_RE v assets/helpers.js
PARC_LIST_RE = re.compile(r'parc\.?\s*\d{1,5}(?:/\d{1,3})?((?:\s*(?:,|a(?![^\W\d_]))\s*(?:č\.\s*)?\d{1,5}/\d{1,3}(?![\d/])'
                          r'(?!\s*(?:ideál|id\.|podíl|spoluvlast|z\s+celku)))+)', re.I)


def list_nums(text):
    return {n for tail in PARC_LIST_RE.findall(text) for n in re.findall(r'\d{1,5}/\d{1,3}', tail)}


def jmenovane_katastry(text):
    """Všechny katastry jmenované v textu. detect_katastr() vrací jen první, což u výčtů ze dvou
    katastrů nestačí."""
    nalez = set()
    for k in KATASTR_RE.findall(text):
        k = k.strip()
        if k == 'V':
            continue    # zkratka „k.ú. V.Ch.“, doplní se níž
        nalez.add(next((n for n in KAT_CODES if k.startswith(n)), 'Pečky' if k.startswith('Peč') else k))
    if 'V.Ch' in text:
        nalez.add('Velké Chvalovice')
    nalez.update(name for stem, name in KATASTR_STEM_FALLBACK if stem in text)
    return nalez


def scan_general_mentions(data):
    """Vrátí dict {parcelové číslo: set(katastr nebo '' pokud nezjištěno)} ze všech
    usnesení (item+text) a bodů programu (t) v celém datasetu. Číslo z výčtu (ne hned za „parc“)
    v textu, který jmenuje víc katastrů, se nepodlinkuje vůbec: nejde poznat, do kterého patří."""
    mentions = {}
    prvni, nejiste = set(), set()

    def pridej(texty):
        za_parc = {n for t in texty for n in GENERAL_PARC_RE.findall(t)}
        z_vyctu = {n for t in texty for n in list_nums(t)} - za_parc
        prvni.update(za_parc)
        if len(jmenovane_katastry(' '.join(texty))) > 1:
            nejiste.update(z_vyctu)
            z_vyctu = set()
        if za_parc or z_vyctu:
            kat = detect_katastr(*texty)
            for num in za_parc | z_vyctu:
                mentions.setdefault(num, set()).add(kat)

    for m in data['meetings']:
        for r in m['resolutions']:
            pridej((r.get('item', '') or '', re.sub(r'\s+', ' ', r.get('text', '') or '')))
        for a in m['agenda']:
            pridej((a.get('t', '') or '',))
    for num in nejiste - prvni:
        mentions.pop(num, None)
    return mentions


def build_general_links(mentions, cache):
    """Pro každé číslo s jednoznačným (nekolidujícím) katastrem dohledá/použije RUIAN ID
    a uloží plochou mapu číslo->URL do GENERAL_LINKS_JSON. Číslo bez jednoznačného katastru
    (buď nezjištěn nikde, nebo kolize více katastrů) se do mapy nepřidá."""
    links = {}
    skipped_unknown = []
    skipped_collision = []
    new_count = 0

    for num, kats in sorted(mentions.items()):
        known = {k for k in kats if k}
        if len(known) == 0:
            skipped_unknown.append(num)
            continue
        if len(known) > 1:
            skipped_collision.append((num, sorted(known)))
            continue
        kat = next(iter(known))
        if kat not in KAT_CODES:
            skipped_unknown.append(num)
            continue
        key = f'{kat}|{num}'
        rid = cache.get(key)
        if not rid:
            rid, err = lookup_ruian(kat, num)
            if rid:
                cache[key] = rid
                new_count += 1
            else:
                skipped_unknown.append(num)
                time.sleep(0.15)
                continue
            time.sleep(0.15)
        links[num] = f'https://vdp.cuzk.gov.cz/vdp/ruian/parcely/{rid}'

    GENERAL_LINKS_JSON.write_text(json.dumps({
        '_comment': ('Plochá mapa "číslo parcely" -> URL detailu na vdp.cuzk.gov.cz pro obecné '
                     'prolinkování zmínek "parc. NNNN" v textu usnesení a bodů programu kdekoli '
                     'na webu (jLinkParcely() v content/jednani.html, fetch v loadJednani()). Nahrazuje '
                     'dřívější katastr-odkazy.json (smazaný 23. 8. 2026 — obsahoval prokázanou '
                     'chybu u kolidujících čísel, viz AUTOMATION.md). Číslo, u kterého se '
                     'katastr nepodařilo jednoznačně určit nebo koliduje mezi více katastry, '
                     'se sem záměrně nepřidává — raději nepodlinkovat, než odkázat na špatnou '
                     'parcelu. Generuje jednani/scripts/update-pozemky.py.'),
        'count': len(links),
        'skipped_unknown_katastr': len(skipped_unknown),
        'skipped_collision': [{'cislo': n, 'katastry': k} for n, k in skipped_collision],
        'parcely': dict(sorted(links.items())),
    }, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    print(f'Obecné odkazy (Jednání): {len(links)} čísel, {new_count} nově dohledáno, '
          f'{len(skipped_unknown)} bez zjištěného katastru, {len(skipped_collision)} kolizí.')
    if skipped_collision:
        print('Kolize (víc katastrů pro stejné číslo — nepodlinkováno):', file=sys.stderr)
        for n, k in skipped_collision:
            print(f'  {n}: {k}', file=sys.stderr)

    if new_count:
        save_cache(cache)
    return cache


def esc(s):
    return html.escape(s or '', quote=True)


def fmt_date(d):
    y, m, dd = d.split('-')
    return f'{dd}. {int(m)}. {y}'


def parcela_cell(r, cache):
    if not r['parc']:
        return '–'
    parts = []
    for token in r['parc'].split(', '):
        token = token.strip()
        if not token:
            continue
        key = f'{r["kat"]}|{token}'
        rid = cache.get(key)
        if rid:
            url = f'https://vdp.cuzk.gov.cz/vdp/ruian/parcely/{rid}'
            parts.append(f'<a href="{url}" target="_blank" rel="noopener">{esc(token)}</a>')
        else:
            parts.append(esc(token))
    return ', '.join(parts)


def meeting_genitive(typ):
    return 'rady' if typ == 'Rada' else 'zastupitelstva'


def meeting_slug(typ, date):
    """Trvalý hash jednání dle jSlugForMeeting() v content/jednani.html
    (typ-YYYY-MM-DD) — jRouteHash() na stránce Jednání jím při načtení
    rovnou otevře správný řádek, viz J_MEETING_HASH_RE."""
    return ('zastupitelstvo' if typ == 'Zastupitelstvo' else 'rada') + '-' + date


def row_html(r, cache):
    kat = esc(r['kat'] or 'neuvedeno')
    price = esc(r['price_disp'] or '–')
    item = esc(r['item'])
    typ_tag = 'ZM' if r['typ'] == 'Zastupitelstvo' else 'RM'
    note = '' if r['canonical'] else f' <span style="color:var(--ink-soft); font-size:12px;">({typ_tag} — dřívější krok schvalování)</span>'
    n_esc = esc(r['n'])
    item_link = f'<a href="{esc(r["url"])}" target="_blank" rel="noopener">{item}</a>' if r['url'] else item
    parc_html = parcela_cell(r, cache)
    meeting_link = ''
    if r.get('meeting_number') or r.get('meeting_label'):
        meeting_label = r.get('meeting_label') or f'Jednání {meeting_genitive(r["typ"])} č. {r["meeting_number"]}'
        is_future = r['date'] > TODAY
        prefix = 'bude se řešit na: ' if is_future else 'řešilo se na: '
        chip = ' <span class="tag" style="margin-left:4px;">PLÁNOVÁNO</span>' if is_future else ''
        slug = meeting_slug(r['typ'], r['date'])
        meeting_link = (f'<br><span class="pozemek-jednani-meta">{prefix}'
                         f'<a href="/jednani/{slug[-10:]}-{slug[:-11]}/">{esc(meeting_label)}</a>{chip}</span>')
    return (f'        <tr><td>{fmt_date(r["date"])}</td><td>{parc_html}</td><td>{kat}</td>'
            f'<td>{item_link}{note} <span class="tag" style="margin-left:4px;">{n_esc}</span>{meeting_link}</td>'
            f'<td style="white-space:nowrap;">{price}</td></tr>')


def build_table(rows, cls, cache):
    subset = [r for r in rows if r['cls'] == cls]
    lines = ['    <table class="register">',
             '      <thead><tr><th>Datum</th><th>Parcela č.</th><th>Katastr obce</th>'
             '<th>Název bodu jednání</th><th>Cena</th></tr></thead>',
             '      <tbody>']
    lines += [row_html(r, cache) for r in subset]
    lines += ['      </tbody>', '    </table>']
    return '\n'.join(lines)


def splice_into_index(nakup_html, prodej_html):
    content = POZEMKY_CONTENT.read_text(encoding='utf-8')

    pat_nakup = re.compile(
        r'(<div class="subpanel active" id="subpanel-pozemky-nakup">\n)(.*?)'
        r'(\n    </div>\n\n    <div class="subpanel" id="subpanel-pozemky-prodej">)', re.S)
    m = pat_nakup.search(content)
    if not m:
        raise SystemExit('subpanel-pozemky-nakup nenalezen v content/pozemky.html — zkontroluj strukturu panelu Pozemky')
    content = content[:m.start()] + m.group(1) + nakup_html + m.group(3) + content[m.end():]

    pat_prodej = re.compile(
        r'(<div class="subpanel" id="subpanel-pozemky-prodej">\n)(.*?)'
        r'(\n    </div>\n\n    <div class="callout" style="margin-top:26px;">)', re.S)
    m2 = pat_prodej.search(content)
    if not m2:
        raise SystemExit('subpanel-pozemky-prodej nenalezen v content/pozemky.html — zkontroluj strukturu panelu Pozemky')
    content = content[:m2.start()] + m2.group(1) + prodej_html + m2.group(3) + content[m2.end():]

    POZEMKY_CONTENT.write_text(content, encoding='utf-8')


def check_tag_balance():
    content = POZEMKY_CONTENT.read_text(encoding='utf-8')
    clean = re.sub(r'<script\b[^>]*>.*?</script>', '', content, flags=re.S)
    clean = re.sub(r'<style\b[^>]*>.*?</style>', '', clean, flags=re.S)
    clean = re.sub(r'<!--.*?-->', '', clean, flags=re.S)
    void_tags = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
                 'link', 'meta', 'param', 'source', 'track', 'wbr'}
    stack, errors = [], []
    for m in re.finditer(r'<(/?)([a-zA-Z0-9]+)([^>]*)>', clean):
        closing, name, attrs = m.groups()
        name = name.lower()
        if name in void_tags or attrs.strip().endswith('/'):
            continue
        if not closing:
            stack.append(name)
        elif stack and stack[-1] == name:
            stack.pop()
        else:
            errors.append(f'mismatch at </{name}>')
    if errors or stack:
        raise SystemExit(f'HTML tag balance selhala po zásahu — errors={errors[:5]} zbylo otevřených={stack[:5]}')
    print('HTML tag balance OK.')

# ===== Prolinkování parcel ve starších jednáních (starsi-jednani.json, noviny-jednani.json) =====
# Starší jednání jsou jen souvislý text zápisu/usnesení, každý bod jiného katastru — jednu plochou mapu
# "číslo -> URL" (parcely-odkazy.json) tu použít nejde (viz případ parcely 254). Proto se katastr určuje
# u KAŽDÉ zmínky zvlášť z jejího bodu (od zmínky po konec bodu, nejvýš STARSI_WINDOW znaků) a výsledek se
# ukládá po jednáních: jednani/parcely-starsi.json {id jednání: {číslo: URL}}. Zmínka bez katastru v bodu,
# s katastrem mimo KAT_CODES nebo s dvěma různými katastry u téhož čísla v jednom dokumentu se nepodlinkuje.
STARSI_JSONS = [ROOT / 'jednani' / 'starsi-jednani.json', ROOT / 'jednani' / 'noviny-jednani.json']
STARSI_LINKS_JSON = ROOT / 'jednani' / 'parcely-starsi.json'
STARSI_PARC_RE = re.compile(r'parc\.?\s*(?:č\.?\s*)?(\d{1,5}(?:/\d{1,3})?)', re.I)
# výčet za prvním číslem, jako PARC_LIST_RE, navíc s „parc. č.“; skupina 1 = zbytek výčtu
STARSI_LIST_RE = re.compile(r'parc\.?\s*(?:č\.?\s*)?\d{1,5}(?:/\d{1,3})?((?:\s*(?:,|a(?![^\W\d_]))\s*(?:č\.\s*)?\d{1,5}/\d{1,3}(?![\d/])'
                            r'(?!\s*(?:ideál|id\.|podíl|spoluvlast|z\s+celku)))*)', re.I)
STARSI_PRED_VYCTEM = 200    # kolik znaků před zmínkou se u výčtu prohledá na druhý katastr
STARSI_ITEM_END_RE = re.compile(r'\n\s*(?:[a-zA-Z]|\d{1,2})\)\s|\n\s*\d{1,2}\.\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]')
STARSI_WINDOW = 400
STARSI_MISSING_JSON = ROOT / 'jednani' / 'parcely-neexistuje.json'   # "katastr|číslo", které RUIAN v katastru nenašlo
JUNK_KAT_RE = re.compile(r'^(?:Pe[čc]k|V\b|Ing\b|J\b)', re.I)    # „Pečky …“ (přilepené slovo), zkratky, tituly


def doc_katastry(text):
    """(katastry z KAT_CODES, které dokument jmenuje; True pokud jmenuje i jiný, neznámý katastr)."""
    t = re.sub(r'\s+', ' ', text)
    named, unknown = set(), False
    for x in KATASTR_RE.finditer(t):
        name = x.group(1).strip()
        if name in KAT_CODES:
            named.add(name)
        elif JUNK_KAT_RE.match(name):
            named.add('Pečky') if re.match(r'Pe[čc]k', name, re.I) else None
        elif not any(stem in name for stem, _ in KATASTR_STEM_FALLBACK):
            unknown = True
    for stem, name in KATASTR_STEM_FALLBACK:
        if stem in t:
            named.add(name)
    if 'V.Ch' in t:
        named.add('Velké Chvalovice')
    return named, unknown


def scan_starsi_mentions():
    """{id jednání: {číslo: set(katastr)}} — katastr z bodu, ve kterém zmínka stojí ('' = nezjištěn).
    Číslo z výčtu, u kterého je v okolí jmenováno víc katastrů, se bere jen tehdy, když v témž
    dokumentu stojí i hned za „parc“."""
    out = {}
    for path in STARSI_JSONS:
        if not path.exists():
            continue
        for m in json.loads(path.read_text(encoding='utf-8'))['meetings']:
            text = m.get('text') or ''
            za_parc = {x.group(1) for x in STARSI_PARC_RE.finditer(text)}
            nejiste = set()
            for x in STARSI_LIST_RE.finditer(text):
                z_vyctu = set(re.findall(r'\d{1,5}/\d{1,3}', x.group(1)))
                if not z_vyctu:
                    continue
                okoli = text[max(0, x.start() - STARSI_PRED_VYCTEM):max(x.end(), x.start() + STARSI_WINDOW)]
                konec = STARSI_ITEM_END_RE.search(text[x.start():x.start() + STARSI_WINDOW], 1)
                if konec:
                    okoli = text[max(0, x.start() - STARSI_PRED_VYCTEM):max(x.end(), x.start() + konec.start())]
                if len(jmenovane_katastry(re.sub(r'\s+', ' ', okoli))) > 1:
                    nejiste |= z_vyctu - za_parc
            for x in STARSI_PARC_RE.finditer(text):
                rest = text[x.start():x.start() + STARSI_WINDOW]
                end = STARSI_ITEM_END_RE.search(rest, 1)
                if end:
                    rest = rest[:end.start()]
                kat = detect_katastr(re.sub(r'\s+', ' ', rest))
                out.setdefault(m['id'], {}).setdefault(x.group(1), set()).add(kat)
            # katastry ze zmínek hned za „parc“; zmínka ve výčtu je smí jen zpochybnit jiným katastrem
            z_hlavni = {n: set(k) for n, k in out.get(m['id'], {}).items()}
            for x in STARSI_LIST_RE.finditer(text):
                cisla = [n for n in re.findall(r'\d{1,5}/\d{1,3}', x.group(1)) if n not in nejiste]
                if not cisla:
                    continue
                rest = text[x.start():max(x.end(), x.start() + STARSI_WINDOW)]
                end = STARSI_ITEM_END_RE.search(rest, len(x.group(0)))
                if end:
                    rest = rest[:end.start()]
                kat = detect_katastr(re.sub(r'\s+', ' ', rest))
                for num in cisla:
                    if num in z_hlavni and not (kat and any(z_hlavni[num])):
                        continue
                    out.setdefault(m['id'], {}).setdefault(num, set()).add(kat)
    return out


STARSI_TEXTS = {}


def infer_katastr(mid, num, cache, missing, stats):
    """Zmínka bez katastru v bodu: kandidáti = katastry, které dokument jmenuje (z KAT_CODES) + Pečky.
    Parcela musí podle RUIAN existovat právě v jednom z nich; dokument, který jmenuje neznámý katastr, se vynechá."""
    named, unknown = doc_katastry(STARSI_TEXTS.get(mid, ''))
    if unknown:
        return None
    found = []
    for kat in sorted(named | {'Pečky'}):
        key = f'{kat}|{num}'
        if key in cache:
            found.append(kat)
            continue
        if key in missing:
            continue
        rid, err = lookup_ruian(kat, num)
        time.sleep(0.15)
        if rid:
            cache[key] = rid
            found.append(kat)
        elif err and err.startswith('nenalezeno'):
            missing.add(key)
    if len(found) != 1:
        return None
    if found[0] != 'Pečky':
        # mimo Pečky stačí existence parcely jen s názvem katastru poblíž zmínky (±600 znaků)
        text = re.sub(r'\s+', ' ', STARSI_TEXTS.get(mid, ''))
        stems = [st for st, nm in KATASTR_STEM_FALLBACK if nm == found[0]] + [found[0].split()[0]]
        zminka = (r'parc\.?\s*(?:č\.?\s*)?(?:\d{1,5}(?:/\d{1,3})?\s*(?:,|a)\s*(?:č\.\s*)?)*'    # i uvnitř výčtu
                  + re.escape(num) + r'(?!\d)')
        near = any(re.search(zminka, text[max(0, m.start() - 600):m.end() + 600])
                   for m in re.finditer(r'|'.join(re.escape(x) for x in stems), text))
        if not near:
            return None
    return found[0]


def build_starsi_links(cache):
    mentions = scan_starsi_mentions()
    missing = set(json.loads(STARSI_MISSING_JSON.read_text(encoding='utf-8'))) if STARSI_MISSING_JSON.exists() else set()
    inferred = {}
    global STARSI_TEXTS
    STARSI_TEXTS = {m['id']: m.get('text') or '' for path in STARSI_JSONS if path.exists()
                    for m in json.loads(path.read_text(encoding='utf-8'))['meetings']}
    result, stats = {}, {'mentions': 0, 'linked': 0, 'inferred': 0, 'no_kat': 0, 'kat_unknown': 0, 'conflict': 0, 'no_ruian': 0}
    new_count = 0
    cache_before = len(cache)
    for mid, nums in sorted(mentions.items()):
        for num, kats in sorted(nums.items()):
            stats['mentions'] += 1
            known = {k for k in kats if k}
            if not known:
                kat = infer_katastr(mid, num, cache, missing, stats)
                if not kat:
                    stats['no_kat'] += 1
                    continue
                key = f'{kat}|{num}'
                result.setdefault(mid, {})[num] = f'https://vdp.cuzk.gov.cz/vdp/ruian/parcely/{cache[key]}'
                inferred.setdefault(mid, {})[num] = kat
                stats['linked'] += 1
                stats['inferred'] += 1
                continue
            if len(known) > 1 or '' in kats:
                # dvě různé katastry, nebo číslo se v dokumentu objevuje i bez určitelného katastru
                stats['conflict'] += 1
                continue
            kat = next(iter(known))
            if kat not in KAT_CODES:
                stats['kat_unknown'] += 1
                continue
            key = f'{kat}|{num}'
            rid = cache.get(key)
            if not rid:
                rid, err = lookup_ruian(kat, num)
                time.sleep(0.15)
                if not rid:
                    stats['no_ruian'] += 1
                    continue
                cache[key] = rid
                new_count += 1
            result.setdefault(mid, {})[num] = f'https://vdp.cuzk.gov.cz/vdp/ruian/parcely/{rid}'
            stats['linked'] += 1
    STARSI_LINKS_JSON.write_text(json.dumps({
        '_comment': ('Odkazy na parcely ve starších jednáních (jednani/starsi-jednani.json, noviny-jednani.json): '
                     '{id jednání: {číslo parcely: URL detailu na vdp.cuzk.gov.cz}}. Katastr se určuje u každé zmínky '
                     'z jejího bodu; nejednoznačné zmínky se vynechávají. Generuje jednani/scripts/update-pozemky.py '
                     '(--starsi), čte ho jLinkParcelyStarsi() v content/jednani.html.'),
        'stats': stats,
        'inferred_katastr': inferred,
        'meetings': result,
    }, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    STARSI_MISSING_JSON.write_text(json.dumps(sorted(missing), ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print(f'Odkazy ve starších jednáních: {stats}, {new_count} nově dohledáno.')
    new_count = len(cache) - cache_before
    if new_count:
        save_cache(cache)
    return cache


def main():
    if '--starsi' in sys.argv:
        build_starsi_links(load_cache())
        return
    data = json.loads(JEDNANI_JSON.read_text(encoding='utf-8'))
    cache = load_cache()

    rows = extract_rows(data)
    print(f'Nalezeno {len(rows)} usnesení o prodeji/nákupu pozemku '
          f'({sum(1 for r in rows if r["cls"]=="nákup")} nákup, '
          f'{sum(1 for r in rows if r["cls"]=="prodej")} prodej).')
    cache = update_cache(rows, cache)

    nakup_html = build_table(rows, 'nákup', cache)
    prodej_html = build_table(rows, 'prodej', cache)
    splice_into_index(nakup_html, prodej_html)
    check_tag_balance()
    print('Hotovo — content/pozemky.html aktualizován. Teď spustit `python3 scripts/build.py`, ať se to promítne i do pozemky/index.html.')

    mentions = scan_general_mentions(data)
    cache = build_general_links(mentions, cache)
    build_starsi_links(cache)


if __name__ == '__main__':
    main()
