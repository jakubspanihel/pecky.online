#!/usr/bin/env python3
"""Navrhne začátky bodů v přepisech zastupitelstva (vstup pro prepisy-po-bodech.py).

Pro jednání bez ručně zapsaných začátků v jednani/prepisy-body.json hledá ve zdrojových titulcích
ohlášení bodu („bod číslo sedm“, „bodu 12“) a vybírá je podle pořadí programu a očekávané polohy:
  - očekávaný začátek = `agenda[].video_ts`, jinak začátek předchozího bodu + jeho `duration_seconds`;
  - bod bez nalezeného ohlášení se položí na nejbližší začátek odstavce k očekávanému času (příznak „odhad“).
Zapíše do prepisy-body.json položky ve stejném formátu jako ručně psané (klíč = id jednání,
u bodu [čas odstavce, první slova]) a vypíše tabulku ke kontrole. Ručně zapsaná jednání nepřepisuje.

Použití: python3 jednani/scripts/prepisy-zacatky-bodu.py <datum> […]    (--nahled nic nezapíše)
"""
import gzip, json, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

CISLA = {'jedna': 1, 'jeden': 1, 'jedno': 1, 'dvě': 2, 'dva': 2, 'tři': 3, 'čtyři': 4, 'pět': 5, 'šest': 6, 'sedm': 7,
         'osm': 8, 'devět': 9, 'deset': 10, 'jedenáct': 11, 'dvanáct': 12, 'třináct': 13, 'čtrnáct': 14,
         'patnáct': 15, 'šestnáct': 16, 'sedmnáct': 17, 'osmnáct': 18, 'devatenáct': 19, 'dvacet': 20,
         'třicet': 30, 'čtyřicet': 40}


def slova(text):
    return re.findall(r'\w+', text.lower())


def cislo(w, i):
    """Číslo bodu ze slova na pozici i (číslice, „sedm“, „dvacet pět“, „dvacátý pátý“ ne). → (číslo, počet slov)."""
    x = w[i]
    if x.isdigit():
        return int(x), 1
    if x in CISLA:
        n = CISLA[x]
        if n % 10 == 0 and n >= 20 and i + 1 < len(w) and w[i + 1] in CISLA and CISLA[w[i + 1]] < 10:
            return n + CISLA[w[i + 1]], 2
        return n, 1
    return None, 0


def sekundy(c):
    h, m, s = map(int, c.split(':'))
    return h * 3600 + m * 60 + s


def cas(s):
    return f'{s // 3600}:{s // 60 % 60:02}:{s % 60:02}'


def nacti(datum):
    data = json.loads(gzip.open(f'jednani/prepisy/zdroj/{datum}-zastupitelstvo.json3.gz').read())
    proud = []
    for e in data.get('events', []):
        for s in e.get('segs', []):
            ms = e.get('tStartMs', 0) + s.get('tOffsetMs', 0)
            proud += [(w, ms // 1000) for w in slova(s.get('utf8', ''))]
    txt = open(f'jednani/prepisy/opravene/{datum}-zastupitelstvo.txt', encoding='utf-8').read()
    odst = [(sekundy(c), t.strip()) for c, t in re.findall(r'^\[(\d+:\d\d:\d\d)\] (.*)$', txt, re.M)]
    return proud, odst


def ohlaseni(proud):
    """[(sekunda, číslo bodu, index slova)] pro všechny výskyty „bod/bodu/bodem [číslo] N“."""
    w = [x for x, _ in proud]
    res = []
    for i, x in enumerate(w):
        if x in ('bod', 'bodu', 'bodem', 'bodě', 'body', 'pod'):  # „pod číslo 14“ = chybně rozpoznané „bod“
            j = i + 1
            if any(x.startswith(('ukonč', 'uzavř', 'uzavír')) for x in w[max(0, i - 1):i]):
                continue  # „můžeme ukončit bod číslo čtyři“ je konec bodu, ne začátek
            if j < len(w) and w[j] == 'číslo':
                j += 1
            if j < len(w):
                n, k = cislo(w, j)
                if n is not None:
                    res.append((proud[i][1], n, i))
    return res


def navrh(m, proud, odst):
    ag = m['agenda']
    hl = ohlaseni(proud)
    vysl, prev_t, prev_d = {}, None, 0
    zacatek_odst = [t for t, _ in odst]
    pauzy = [proud[i][1] for i in range(1, len(proud)) if proud[i][1] - proud[i - 1][1] > 240]  # přestávky v záznamu
    for k, a in enumerate(ag):
        n = a['n']
        if a.get('video_ts') is not None:
            ocek = a['video_ts']
        elif prev_t is not None:
            ocek = prev_t + prev_d
        else:
            ocek = 0
        if k == 0:
            vysl[n] = (odst[0][0], 'začátek', ocek)
            prev_t, prev_d = odst[0][0], a.get('duration_seconds') or 0
            continue
        lo = (prev_t + 5) if prev_t is not None else 0
        kand = [(t, nn) for t, nn, _ in hl if nn == n and t > lo and abs(t - ocek) <= 400]
        if not kand:  # po přestávce se očekávaná poloha posune: širší okno, ohlášení musí jít až za předchozím bodem
            kand = [(t, nn) for t, nn, _ in hl if nn == n and t > lo and 0 < t - ocek <= 1500
                    and any(lo < p < t for p in pauzy)]
        if kand:
            t = min(kand, key=lambda x: abs(x[0] - ocek))[0]
            vysl[n] = (t, 'ohlášení', ocek)
        else:
            t = min((x for x in zacatek_odst if x > lo), key=lambda x: abs(x - ocek), default=ocek)
            vysl[n] = (t, 'odhad', ocek)
        prev_t, prev_d = t, a.get('duration_seconds') or 0
    return vysl


def odstavec_s(odst, t):
    """Index odstavce, ve kterém zní sekunda t (poslední začínající nejpozději v t)."""
    k = 0
    for i, (ot, _) in enumerate(odst):
        if ot <= t:
            k = i
    return k


def fraze_v_odstavci(text, slov):
    """Podřetězec odstavce tvořený postupně slovy `slov` (oddělenými čímkoli), jinak None."""
    rx = r'(?<!\w)' + r'\W+'.join(re.escape(x) for x in slov) + r'(?!\w)'
    m = re.search(rx, text, re.I)
    return m.group(0) if m else None


def zacatek_odstavce(text):
    sl = re.findall(r'\w+', text)
    for k in (3, 2, 1):
        f = fraze_v_odstavci(text, sl[:k]) if len(sl) >= k else None
        if f:
            return f
    return None


def zapis(m, proud, odst, v):
    """Položka pro prepisy-body.json: {'prepis', 'body': {n: [čas odstavce, první slova]}, 'konec': […]}."""
    w = [x for x, _ in proud]
    hl = {(t, n): i for t, n, i in ohlaseni(proud)}
    body = {}
    for a in m['agenda']:
        n = a['n']
        t, zdroj, _ = v[n]
        if zdroj == 'ohlášení':
            i = hl[(t, n)]
            k = odstavec_s(odst, t)
            ot, text = odst[k]
            f = None
            for pred in (2, 1, 0):  # slova před „bod“ pro přirozený začátek věty
                f = fraze_v_odstavci(text, w[i - pred:i + 3] if i - pred >= 0 else [])
                if f:
                    break
            if f and [x for x in slova(f)][:5] == w[i - pred:i + 3][:5]:
                body[str(n)] = [cas(ot), f]
                continue
            v[n] = (ot, 'odhad', v[n][2])
            t = ot
        k = odstavec_s(odst, t) if zdroj != 'ohlášení' else odstavec_s(odst, t)
        ot, text = odst[k]
        f = zacatek_odstavce(text)
        body[str(n)] = [cas(ot), f]
    # začátky musí jít za sebou; bod, který by začal na stejném místě jako předchozí nebo dřív, se vynechá
    odst_cas = {}
    for i, (ot, text) in enumerate(odst):
        odst_cas.setdefault(cas(ot), []).append((i, text))

    def pozice(c, f):
        for i, text in odst_cas[c]:
            if f in text:
                return i, text.index(f)
        return None

    prev, ok = None, {}
    for n, (c, f) in body.items():
        pz = pozice(c, f)
        if pz is not None and (prev is None or pz > prev):
            ok[n] = [c, f]
            prev = pz
    vynechano = [n for n in body if n not in ok]
    if vynechano:
        print('  vynecháno (nejdou za sebou):', ', '.join(vynechano))
    body = ok
    # konec: poslední rozloučení za začátkem posledního bodu
    posledni = sekundy(body[list(body)[-1]][0])
    konec = None
    for k in range(len(odst) - 1, -1, -1):
        ot, text = odst[k]
        if ot < posledni:
            break
        mm = list(re.finditer(r'(na shledanou|děkuji za pozornost|hezký (?:večer|den)|ukončuji|zasedání ukončeno|děkuji vám)', text, re.I))
        if mm:
            konec = [cas(ot), mm[-1].group(0)]
            break
    if not konec:
        ot, text = odst[-1]
        sl = re.findall(r'\w+', text)
        konec = [cas(ot), fraze_v_odstavci(text, sl[-2:])]
    return {'prepis': f"{m['date']}-zastupitelstvo", 'body': body, 'konec': konec}


if __name__ == '__main__':
    nahled = '--nahled' in sys.argv
    data = [a for a in sys.argv[1:] if not a.startswith('--')]
    db = json.load(open('jednani/pecky-jednani.json', encoding='utf-8'))['meetings']
    for d in data:
        m = next(x for x in db if x['type'] == 'Zastupitelstvo' and x['date'] == d)
        proud, odst = nacti(d)
        v = navrh(m, proud, odst)
        pol = zapis(m, proud, odst, v)
        print(d, len(m['agenda']), 'bodů')
        for a in m['agenda']:
            t, zdroj, ocek = v[a['n']]
            t, zdroj, ocek = v[a['n']]
            print(f"  {a['n']:>3} {cas(t):>8}  {zdroj:<9} očekáváno {cas(ocek) if ocek is not None else '-':>8} (rozdíl {t - ocek:>5})  {a['t'][:50]}")
        print('  konec:', pol['konec'])
        cesta = 'jednani/prepisy-body.json'
        db_b = json.load(open(cesta, encoding='utf-8'))
        mid = f'zastupitelstvo-{d}'
        if not nahled and mid not in db_b:
            db_b[mid] = pol
            json.dump(db_b, open(cesta, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
            print('  zapsáno do prepisy-body.json')
