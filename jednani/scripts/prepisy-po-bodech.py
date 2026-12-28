#!/usr/bin/env python3
"""Rozdělí opravené přepisy po bodech programu podle jednani/prepisy-body.json.

Pro každé jednání zapíše jednani/prepisy/body/<id jednání>.json:
  {"body": {"<číslo bodu>": [[sekunda ve videu, text odstavce], …]}}
Sekunda u bodu, který začíná uprostřed odstavce, se bere z časů slov ve zdrojových titulcích.
Do jednani/prepisy/body/zacatky.json zapíše {id jednání: {číslo bodu: začátek v sekundách}}; stránka
Jednání z něj pozná, které body mají přepis a od kdy je pustit ve videu.

Použití: python3 jednani/scripts/prepisy-po-bodech.py
"""
import gzip, json, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = 'jednani/prepisy/body'


def sekundy(cas):
    h, m, s = map(int, cas.split(':'))
    return h * 3600 + m * 60 + s


def slova(text):
    return re.findall(r'\w+', text.lower())


def cas_slov(jmeno, od, fraze):
    """Sekunda, kdy ve zdrojových titulcích zazní první slova fráze (od sekundy `od`)."""
    data = json.loads(gzip.open(f'jednani/prepisy/zdroj/{jmeno}.json3.gz').read())
    proud = []
    for e in data.get('events', []):
        for s in e.get('segs', []):
            ms = e.get('tStartMs', 0) + s.get('tOffsetMs', 0)
            # váhací zvuky opravit-prepisy.py z textu odstraňuje, fráze je proto neobsahuje
            proud += [(w, ms // 1000) for w in slova(s.get('utf8', '')) if not re.fullmatch(r'e+h+m*|e{2,}m*', w)]
    # zdvojené spojky a předložky opravit-prepisy.py slučuje, hledá se proto v proudu bez opakování
    zdvojene = set('a aby ale do i já je jsme k která které který na o po pro protože s se takže to u v ve z za že'.split())
    proud = [x for i, x in enumerate(proud) if not (i and x[0] in zdvojene and x[0] == proud[i - 1][0])]
    for k in (5, 4, 3, 2):   # názvy opravené v textu se v surových titulcích neshodují, proto i kratší začátek
        hledat = slova(fraze)[:k]
        for i, (_, t) in enumerate(proud):
            if t >= od and [w for w, _ in proud[i:i + len(hledat)]] == hledat:
                return t
    return None


nastaveni = json.load(open('jednani/prepisy-body.json', encoding='utf-8'))
os.makedirs(OUT, exist_ok=True)
zacatky = {}
for mid, cfg in nastaveni.items():
    if mid.startswith('_'):
        continue
    jmeno = cfg['prepis']
    txt = open(f'jednani/prepisy/opravene/{jmeno}.txt', encoding='utf-8').read()
    odst = [(sekundy(c), t.strip()) for c, t in re.findall(r'^\[(\d+:\d\d:\d\d)\] (.*)$', txt, re.M)]

    def pozice(cas, fraze):
        for i, (t, text) in enumerate(odst):
            if t == sekundy(cas) and fraze in text:
                return i, text.index(fraze)
        sys.exit(f'CHYBA: {mid}: v odstavci {cas} není „{fraze}“')

    hranice = [(n, *pozice(*v), v) for n, v in cfg['body'].items()]
    i_konec, z_konec = pozice(*cfg['konec'])
    konec = (i_konec, z_konec + len(cfg['konec'][1]))
    body = {}
    for k, (n, i, z, (cas, fraze)) in enumerate(hranice):
        j, y = hranice[k + 1][1:3] if k + 1 < len(hranice) else konec
        if (j, y) <= (i, z):
            sys.exit(f'CHYBA: {mid}: začátky bodů nejdou po sobě (bod {n})')
        useky = []
        for x in range(i, j + 1):
            t, text = odst[x]
            od, do = z if x == i else 0, y if x == j else len(text)
            kus = text[od:do].strip()
            if not kus.strip('> '):
                continue
            if od:
                presne = cas_slov(jmeno, t, fraze)
                if presne is None:
                    sys.exit(f'CHYBA: {mid}: čas „{fraze}“ ve zdrojových titulcích nenalezen')
                t = presne
                kus = kus[0].upper() + kus[1:]
            useky.append([t, re.sub(r'\s*>>$', '', kus)])
        body[n] = useky
    zacatky[mid] = {n: u[0][0] for n, u in body.items()}
    with open(f'{OUT}/{mid}.json', 'w', encoding='utf-8') as f:
        json.dump({'body': body}, f, ensure_ascii=False, separators=(',', ':'))
    print(mid, f'{len(body)} bodů')
    for n, u in body.items():
        t = u[0][0]
        print(f'  {n:>3}  {t // 3600}:{t // 60 % 60:02}:{t % 60:02}  {sum(len(x[1].split()) for x in u):>5} slov  {u[0][1][:60]}')
with open(f'{OUT}/zacatky.json', 'w', encoding='utf-8') as f:
    json.dump(zacatky, f, ensure_ascii=False, separators=(',', ':'))
