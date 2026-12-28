#!/usr/bin/env python3
"""Opraví zjevné chyby ve strojových přepisech (jednani/prepisy/).

Surový přepis se nemění. Vzniká:
  jednani/prepisy/opravene/<datum>-zastupitelstvo.txt
  jednani/prepisy/opravene/<datum>-zastupitelstvo.zmeny.md  (změny a návrhy k ověření)

1. ruční slovník jednani/prepisy-opravy.json (celá slova a přesné fráze),
2. názvy sdružení a organizací podle lide/organizations.json (např. „Lidé pro pičky“ → „Lidé pro Pečky“):
   opraví se slovo, které se od názvu liší o jedno písmeno; jiné velikosti písmen u běžně znějících
   názvů („naše Pečky“) se nemění; zkomoleniny „Velké Chvalovice“ a „Pečecké noviny“ se opravují
   ve všech pádech,
3. datumy zapsané číslicemi bez teček („169 2026“ → „16. 9. 2026“, „k 3112“ → „k 31. 12.“),
4. zkomolená příjmení podle adresáře lide/ – automaticky jen při jednoznačné
   shodě s kontextem, jinak se jen vypíší k ověření.

U titulků YouTube navíc odstraní váhací zvuky („eh“, „ehm“) a slučuje zdvojené spojky a předložky („a a“),
v seznamu změn jsou jen počty.
Mluvené tvary, výplňová slova („jako“, „prostě“), čísla a stavbu vět neupravuje.

Použití: python3 jednani/scripts/opravit-prepisy.py 2026-11-25 [další data…]
         python3 jednani/scripts/opravit-prepisy.py --vse
         přepínač --nahled nic nezapíše, jen vypíše změny
"""
import glob, json, os, re, sys, unicodedata

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLOVNIK = json.load(open('jednani/prepisy-opravy.json', encoding='utf-8'))
LIDE = json.load(open('lide/people.json', encoding='utf-8'))['people']
VAZBY = json.load(open('lide/affiliations.json', encoding='utf-8'))['affiliations']

FUNKCE = {'zastupitel', 'rada', 'starosta', 'mistostarosta', 'vedeni-urad', 'zamestnanec'}
JADRO_STITKY = {'zastupitel', 'byvaly-zastupitel', 'rada', 'vedeni-mesta', 'urednik', 'vybor-zm'}
OSLOVENI = r'(?:pan|paní|pana|panu|panem|pane|pánové|slečna|slečny|inženýr|inženýra|inženýrem|ing|inž)'
DOMACKY = {'Lubomír': ['Luboš'], 'Ondřej': ['Ondra'], 'Jakub': ['Kuba'], 'Eva': ['Evo'],
           'Oto': ['Ota', 'Otu'], 'Tadeáš': ['Tadeáši']}
SLOVO = re.compile(r'\b[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ][a-záčďéěíňóřšťúůýž]{3,}\b')


def bez_hacku(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))


def vzdalenost(a, b):
    d = [[i + j if i * j == 0 else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (a[i-1] != b[j-1]))
            if i > 1 and j > 1 and a[i-1] == b[j-2] and a[i-2] == b[j-1]:
                d[i][j] = min(d[i][j], d[i-2][j-2] + 1)
    return d[-1][-1]


def zenske(prijmeni):
    return prijmeni.endswith(('ová', 'á'))


def tvary(prijmeni):
    s = prijmeni.split()[0]
    if s.endswith(('á', 'ý')):
        k = ('á', 'é', 'ou', 'ý') if s.endswith('á') else ('ý', 'ého', 'ému', 'ém', 'ým', 'ýho', 'ýmu')
        return [s[:-1] + x for x in k]
    if s.endswith('í'):
        return [s + x for x in ('', 'ho', 'mu', 'm')]
    if s.endswith('a'):
        return [s[:-1] + x for x in ('a', 'y', 'ovi', 'u', 'ou', 'o', 'ově', 'ových')]
    if s.endswith('ek'):
        return [s] + [s[:-2] + 'k' + x for x in ('a', 'ovi', 'u', 'em', 'ové')]
    if s.endswith('ec') and len(s) > 4:
        return [s] + [s[:-2] + 'c' + x for x in ('e', 'i', 'ovi', 'em', 'ové')]
    v = [s + x for x in ('', 'a', 'ovi', 'em', 'e', 'u', 'ové', 'ovu', 'ových')]
    if s.endswith('er'):
        v += [s[:-2] + 'r' + x for x in ('a', 'ovi', 'em')]
    return v


def krestni_tvary(jmeno):
    j = jmeno.split()[0]
    zaklady = [j] + DOMACKY.get(j, [])
    vysl = set()
    for z in zaklady:
        kmen = z[:-1] if z.endswith(('a', 'e', 'o')) else z
        vysl.add(z)
        vysl.update(kmen + x for x in ('', 'a', 'o', 'y', 'e', 'ě', 'u', 'ou', 'ovi', 'em', 'i', 'ovo'))
        if z.endswith('ek'):
            vysl.update(z[:-2] + 'ňk' + x for x in ('a', 'ovi', 'u', 'em'))
        if z.endswith('el'):
            vysl.update(z[:-2] + 'l' + x for x in ('a', 'ovi', 'e', 'em'))
    return {x.lower() for x in vysl}


VSECHNA_PRIJMENI = {f for p in LIDE for f in tvary(p['last_name'])}
VSECHNA_KRESTNI = {f for p in LIDE for f in krestni_tvary(p['first_name'])}


def ve_funkci(datum):
    return {v['person_id'] for v in VAZBY if v['role_type'] in FUNKCE
            and (v.get('from') or '0') <= datum <= (v.get('to') or '9')
            and v.get('organization_id') == 'mesto-pecky'}


def koncovka_zenska(slovo):
    """Mluvený pád u příjmení na -ová; 'ovi' je zkomolené hovorové 'ový'."""
    for k, n in (('ové', 'é'), ('ovou', 'ou'), ('ovou', 'ou'), ('ový', 'ý'), ('ovi', 'ý'), ('ová', 'á'), ('á', 'á')):
        if slovo.endswith(k):
            return n
    return None


def navrhy_tvaru(slovo, osoby):
    """Nejbližší příjmení z daného okruhu: [(vzdálenost, tvar, osoba)]."""
    mez = 1 if len(slovo) < 8 else 2
    nalezy = []
    for p in osoby:
        for f in tvary(p['last_name']):
            if bez_hacku(f)[0] != bez_hacku(slovo)[0] or abs(len(f) - len(slovo)) > 2:
                continue
            d = vzdalenost(bez_hacku(slovo), bez_hacku(f))
            if d <= mez:
                stejny_konec = f[-1] != slovo[-1]
                nalezy.append(((d, stejny_konec, vzdalenost(slovo.lower(), f.lower())), f, p))
    if not nalezy:
        return []
    nejlepsi = min(n[0][0] for n in nalezy)
    return sorted((n for n in nalezy if n[0][0] == nejlepsi), key=lambda n: n[0])


def oprav_jmena(odstavce, datum, zmeny, overit):
    funkce = ve_funkci(datum)
    jadro = [p for p in LIDE if p['id'] in funkce or JADRO_STITKY & set(p.get('tags', []))]
    cely_text = ' '.join(t for _, t in odstavce)
    mala_slova = set(re.findall(r'\b[a-záčďéěíňóřšťúůýž]+\b', cely_text))
    for i, (cas, text) in enumerate(odstavce):
        def nahrad(m):
            w = m.group(0)
            if (w in VSECHNA_PRIJMENI or w.lower() in VSECHNA_KRESTNI or w.lower() in mala_slova
                    or w in SLOVNIK['neopravovat']):
                return w
            n = navrhy_tvaru(w, jadro)
            if not n:
                return w
            osoba = n[0][2]
            tvar = n[0][1]
            if zenske(osoba['last_name']) and osoba['last_name'].endswith('ová'):
                k = koncovka_zenska(w)
                if k:
                    tvar = osoba['last_name'][:-1] + k
            pred = text[max(0, m.start() - 25):m.start()]
            slova_pred = re.findall(r'\w+', pred.lower())
            predchozi = slova_pred[-1] if slova_pred else ''
            ma_krestni = predchozi in krestni_tvary(osoba['first_name'])
            ma_osloveni = bool(re.fullmatch(OSLOVENI, predchozi))
            # Křestní jméno v 1. pádě před příjmením znamená 1. pád i u příjmení.
            if predchozi in {x.lower() for x in [osoba['first_name']] + DOMACKY.get(osoba['first_name'], [])
                             if x not in ('Otu', 'Evo', 'Tadeáši')}:
                tvar = osoba['last_name'].split()[0]
            elif predchozi == 'pane' and osoba['last_name'].endswith('a'):
                tvar = osoba['last_name'][:-1] + 'o'  # 5. pád: pane Kejdo
            jednoznacne = len({x[2]['last_name'] for x in n}) == 1
            ukazka = (pred + w + text[m.end():m.end() + 20]).strip()
            # Mimo okruh lidí ve funkci v den jednání stačí jen shoda křestního jména.
            # Rod z oslovení nebo ženská koncovka nesedí k nalezené osobě: jen k ověření.
            okoli = slova_pred[-2:]
            zena = osoba['gender'] != 'm'
            nesedi_rod = (not zena and ('paní' in okoli or w.endswith(('ová', 'ové')))) or \
                (zena and bool({'pan', 'pana', 'panu', 'panem', 'pane'} & set(okoli[-1:])))
            if nesedi_rod:
                overit.append((cas, w, f"{tvar}? (nesedí rod) – „…{ukazka}…“"))
                return w
            if jednoznacne and (ma_krestni or (ma_osloveni and osoba['id'] in funkce)):
                if tvar == w:
                    return w
                zmeny.append((cas, w, tvar, f"jméno: {osoba['first_name']} {osoba['last_name']}"))
                return tvar
            duvod = 'víc možných osob' if not jednoznacne else 'chybí jasný kontext'
            overit.append((cas, w, f"{tvar}? ({duvod}) – „…{ukazka}…“"))
            return w
        odstavce[i] = (cas, SLOVO.sub(nahrad, text))


def oprav_slovnikem(odstavce, datum, zmeny, nepouzite):
    def nahrad(i, z, na, pravidlo):
        cas, text = odstavce[i]
        novy, pocet = re.subn(rf'(?<!\w){re.escape(z)}(?!\w)', lambda _: na, text)
        if pocet and z != na:
            odstavce[i] = (cas, novy)
            zmeny.extend([(cas, z, na, pravidlo)] * pocet)
        return pocet

    for polozka in SLOVNIK['jednani'].get(datum, []):
        pocet = sum(nahrad(i, polozka['z'], polozka['na'], 'slovník pro jednání')
                    for i, (cas, _) in enumerate(odstavce) if cas == polozka['cas'])
        if not pocet:
            nepouzite.append((polozka['cas'], polozka['z']))
    for z, na in SLOVNIK['vsude']:
        for i in range(len(odstavce)):
            nahrad(i, z, na, 'slovník')


def _varianty_organizaci():
    """Víceslovné názvy a bývalé názvy organizací bez závorek: [(slova kanonicky, počet slov)]."""
    data = json.load(open('lide/organizations.json', encoding='utf-8'))
    seznam = data['organizations'] if isinstance(data, dict) and 'organizations' in data else data
    seznam = seznam if isinstance(seznam, list) else list(seznam.values())
    res = set()
    for o in seznam:
        for v in [o.get('name'), o.get('short_name')] + list(o.get('former_names') or []):
            if not v:
                continue
            v = re.sub(r'\s*\([^)]*\)', '', v).strip()
            kandidati = {v}
            if ' s podporou ' in v:
                kandidati.add(v.split(' s podporou ')[0])
            for k in kandidati:
                sl = tuple(re.findall(r'[\wÀ-ž&.-]+', k))
                if len(sl) >= 2:
                    res.add(sl)
    return sorted(res, key=lambda x: -len(x))


VARIANTY_ORG = _varianty_organizaci()


def _kanon(slovo, prvni):
    if slovo.isupper() and len(slovo) > 4:
        slovo = slovo.capitalize()
    return slovo


_VZD = {}


def _vzd(a, b):
    if abs(len(a) - len(b)) > 1:
        return 9
    k = (a, b)
    if k not in _VZD:
        _VZD[k] = vzdalenost(a, b)
    return _VZD[k]


def oprav_organizace(odstavce, datum, zmeny, overit):
    for i, (cas, text) in enumerate(odstavce):
        tok = [(m.group(0), m.start(), m.end()) for m in re.finditer(r'\w+', text)]
        norm = [bez_hacku(t[0]) for t in tok]
        zasahy = []  # (start, end, nove)
        obsazeno = set()
        for var in VARIANTY_ORG:
            k = len(var)
            vn = [bez_hacku(w) for w in var]
            for j in range(len(tok) - k + 1):
                if _vzd(norm[j], vn[0]) > 1:
                    continue
                if any(x in obsazeno for x in range(j, j + k)):
                    continue
                d = [_vzd(norm[j + x], vn[x]) for x in range(k)]
                if sum(d) > 1 or any(dd and len(vn[x]) < 5 for x, dd in enumerate(d)):
                    continue
                nove = {}
                for x in range(k):
                    slovo = tok[j + x][0]
                    if d[x]:
                        # chyba rozpoznání uprostřed slova u vlastního jména („pičky“ → „Pečky“); jiná koncovka
                        # je skloňování („města“ / „Město“, „Pečáků“ / „Pečákům“) a nemění se
                        if var[x][0].isupper() and norm[j + x][-1:] == vn[x][-1:]:
                            nove[x] = var[x]
                    elif k >= 3 and x > 0 and var[x][0].isupper() and not var[x].isupper() and slovo != var[x] \
                            and slovo.lower() == var[x].lower():
                        nove[x] = var[x]  # jen velikost písmen: „lidé pro pečky“ → „Lidé pro Pečky“
                for x, nv in nove.items():
                    nv = _kanon(nv, x == 0)
                    zasahy.append((tok[j + x][1], tok[j + x][2], nv))
                if nove or sum(d) == 0:
                    obsazeno.update(range(j, j + k))
        if zasahy:
            novy = text
            for a, b, nove in sorted(zasahy, reverse=True):
                zmeny.append((cas, novy[a:b], nove, 'název organizace'))
                novy = novy[:a] + nove + novy[b:]
            odstavce[i] = (cas, novy)


_SCHUZE = None
PREDLOZKY_DATA = r'(?:dne|dni|k|do|od|ze dne|konalo|konaly|konala|ze)'
JEDNOTKY = r'(?:Kč|korun|tisíc|tis|hodin|hod|metrů|m|procent|hlasů|let|měsíců|dní|dnů|lidí|osob)'


def _schuze():
    """Množina (rok, den, měsíc) všech jednání z jednani/pecky-jednani.json."""
    global _SCHUZE
    if _SCHUZE is None:
        _SCHUZE = set()
        for m in json.load(open('jednani/pecky-jednani.json', encoding='utf-8'))['meetings']:
            r, mm, d = m['date'].split('-')
            _SCHUZE.add((int(r), int(d), int(mm)))
    return _SCHUZE


def _dm(cislice):
    """Možné (den, měsíc) pro číslice zapsané bez teček: „169“ → [(16, 9)], „112“ → [(1, 12), (11, 2)]."""
    res = []
    if len(cislice) == 3:
        d, m = int(cislice[0]), int(cislice[1:])
        if 1 <= d <= 9 and 10 <= m <= 12:
            res.append((d, m))
        d, m = int(cislice[:2]), int(cislice[2])
        if 10 <= d <= 31 and 1 <= m <= 9:
            res.append((d, m))
    elif len(cislice) == 4:
        d, m = int(cislice[:2]), int(cislice[2:])
        if 10 <= d <= 31 and 10 <= m <= 12:
            res.append((d, m))
    return res


def _vyber(kand, rok):
    if len(kand) == 1:
        return kand[0]
    shoda = [k for k in kand if rok and (rok, k[0], k[1]) in _schuze()]
    return shoda[0] if len(shoda) == 1 else None


def oprav_datumy(odstavce, datum, zmeny, overit):
    rok_jednani = int(datum[:4])
    # s rokem: „169 2026“, „313. 2026“, „3112.2022“, „k 318 2023“
    re_rok = re.compile(r'(?<![\d.,/])(\d{3,4})(?:\s*\.\s*|\s+)(20[12]\d|200[12]\d)(?!\d)(?!\s*(?:Kč|korun))')
    # bez roku, jen po předložce: „k 3112“, „dne 306“, „do 1011“
    re_bez = re.compile(rf'(?<![\w.,/])({PREDLOZKY_DATA}) (\d{{3,4}})(?![\d])(?!\.\s*(?:20\d\d|\d))(?!\s*{JEDNOTKY}\b)(?!\s*\d)')
    for i, (cas, text) in enumerate(odstavce):
        def s_rokem(m):
            rok = m.group(2)
            rok = int(rok if len(rok) == 4 else '20' + rok[3:])
            kand = _dm(m.group(1))
            v = _vyber(kand, rok) if kand else None
            if not kand:
                return m.group(0)
            if v is None:
                overit.append((cas, m.group(0), f'datum, nejednoznačné: {" nebo ".join(f"{d}. {mm}." for d, mm in kand)} {rok}'))
                return m.group(0)
            nove = f'{v[0]}. {v[1]}. {rok}'
            zmeny.append((cas, m.group(0), nove, 'datum'))
            return nove

        # „k 3112 24“ = 31. 12. 2024 (rok zkrácený na dvě číslice)
        def s_kratkym_rokem(m):
            kand = _dm(m.group(2))
            rok = 2000 + int(m.group(3))
            v = _vyber(kand, rok) if kand else None
            if v is None:
                return m.group(0)
            nove = f'{m.group(1)} {v[0]}. {v[1]}. {rok}'
            zmeny.append((cas, m.group(0), nove, 'datum'))
            return nove

        novy = re.sub(rf'(?<![\w.,/])({PREDLOZKY_DATA}) (\d{{3,4}}) (2[2-7])\b(?!\s*{JEDNOTKY}\b)(?!\d)', s_kratkym_rokem, text)
        novy = re_rok.sub(s_rokem, novy)

        def bez_roku(m):
            kand = _dm(m.group(2))
            if not kand:
                return m.group(0)
            v = _vyber(kand, rok_jednani) or _vyber(kand, rok_jednani - 1)
            if v is None:
                overit.append((cas, m.group(0), f'datum bez roku, nejednoznačné: {" nebo ".join(f"{d}. {mm}." for d, mm in kand)}'))
                return m.group(0)
            nove = f'{m.group(1)} {v[0]}. {v[1]}.'
            zmeny.append((cas, m.group(0), nove, 'datum'))
            return nove

        novy = re_bez.sub(bez_roku, novy)

        def zacatek_obdobi(m):  # „148 do 29. 8. 2023“ → „14. 8. do 29. 8. 2023“
            kand = _dm(m.group(1))
            v = _vyber(kand, int(m.group(3)[-4:])) if kand else None
            if v is None:
                return m.group(0)
            nove = f'{v[0]}. {v[1]}. {m.group(2)} {m.group(3)}'
            zmeny.append((cas, m.group(0), nove, 'datum'))
            return nove

        novy = re.sub(r'(?<![\d.,/])(\d{3,4}) (do|až) (\d{1,2}\. \d{1,2}\. 20\d\d)', zacatek_obdobi, novy)
        if novy != text:
            odstavce[i] = (cas, novy)


# váhací zvuky v titulcích YouTube („eh“, „ehm“, „ee“); „hm“ a „mhm“ zůstávají, bývají odpovědí
VYPLN = r'(?<![\w-])(?:e+h+m*|e{2,}m*)(?![\w-])'


def vyhod_vyplne(odstavce):
    """Odstraní váhací zvuky i s čárkou kolem nich. Vrátí počet odstraněných."""
    pocet = 0
    for i, (cas, text) in enumerate(odstavce):
        novy, n = re.subn(VYPLN, '\x00', text, flags=re.I)
        if not n:
            continue
        pocet += n
        novy = re.sub(r'\x00(?:[ ,…]*\x00)+', '\x00', novy)
        # zvuk jako celá věta mizí i s tečkou
        novy = re.sub(r'(^|[.?!]|>>) *\x00 *(?:\.\.\.|[.?!…])', r'\1', novy)
        # na začátku věty: další slovo převezme velké písmeno
        novy = re.sub(r'(^|[.?!] |>> )\x00[ ,…]*(\w?)', lambda m: m[1] + m[2].upper(), novy)
        novy = re.sub(r',? *\x00(?=[.?!])', '', novy)
        novy = re.sub(r'(,)? *\x00(,)?', lambda m: ',' if m[1] or m[2] else '', novy)
        novy = re.sub(r' {2,}', ' ', novy).strip()
        odstavce[i] = (cas, novy)
    odstavce[:] = [(c, t) for c, t in odstavce if t.strip('> .,')]
    return pocet


# spojky, předložky a podobná krátká slova, jejichž zdvojení v titulcích je jen zaváhání; „ne“, „tak“, „jo“ a čísla se neslučují
ZDVOJENE = ('a aby ale do i já je jsme k která které který na o po pro protože s se takže to u v ve z za že').split()
ZDVOJENE_RX = r'(?<![\w-])(' + '|'.join(ZDVOJENE) + r')(?: +\1(?![\w-]))+'


def sluc_zdvojene(odstavce):
    """„a a“ → „a“ (jen bez interpunkce mezi nimi). Vrátí počet odstraněných slov."""
    pocet = 0
    for i, (cas, text) in enumerate(odstavce):
        novy = re.sub(ZDVOJENE_RX, r'\1', text, flags=re.I)
        pocet += len(text.split()) - len(novy.split())
        odstavce[i] = (cas, novy)
    return pocet


# známé názvy, které přepisy komolí: Velké Chvalovice (i „Velkých Válovic“, „chválovice“) a Pečecké noviny
_CHVAL = re.compile(r'(?<!\w)(?:(velk(?:é|ý|ých|ým|ými|ýma|ej|ejch)) +((?:ch)?v[aá]l[ou]v\w*)|()([Cc]hv[aá]lov(?:ice|ic|icích|icím|icemi|icema)))(?!\w)', re.I)
_NOVINY = re.compile(r'(?<!\w)(?:pečeck|pičeck|pětck|petčeck)(é|ý|ých|ým|ými|ej|ejch) +(novin(?:y|ám|ách|ami|ama)?)(?!\w)', re.I)


def oprav_mistni_nazvy(odstavce, zmeny):
    for i, (cas, text) in enumerate(odstavce):
        def chvalovice(m):
            prid, jm = m.group(1), m.group(2) or m.group(4)
            konec = re.search(r'(?i)v[aá]l[ou]v(.*)$', jm).group(1).lower()
            if konec not in ('ice', 'ic', 'icích', 'icím', 'icemi', 'icema'):   # nedořečený nebo zkomolený konec
                pad = prid.lower()[4:]
                v_kom = re.search(r'(?i)(?<!\w)ve? +$', m.string[:m.start()])
                konec = 'icích' if konec == 'icova' or v_kom else 'ice' if pad in ('é', 'ý', 'ej') else 'ic'
            nove = (prid[0].upper() + prid[1:].lower() + ' ' if prid else '') + 'Chvalov' + konec
            if nove != m.group(0):
                zmeny.append((cas, m.group(0), nove, 'místní název'))
            return nove

        def noviny(m):
            nove = f'Pečeck{m.group(1).lower()} {m.group(2).lower()}'
            if nove != m.group(0):
                zmeny.append((cas, m.group(0), nove, 'název novin'))
            return nove

        odstavce[i] = (cas, _NOVINY.sub(noviny, _CHVAL.sub(chvalovice, text)))


def sekundy(cas):
    h, m, s = map(int, cas.split(':'))
    return h * 3600 + m * 60 + s


def zpracuj(cesta, nahled):
    datum = os.path.basename(cesta)[:10]
    hlava, telo = open(cesta, encoding='utf-8').read().split('\n\n', 1)
    video = re.search(r'https://\S+', hlava).group(0)
    odstavce = []
    for blok in telo.strip().split('\n\n'):
        m = re.match(r'\[(\d+:\d\d:\d\d)\] (.*)', blok, re.S)
        odstavce.append((m.group(1), m.group(2)))
    zmeny, overit, nepouzite = [], [], []
    vyplne = vyhod_vyplne(odstavce) if 'titulky YouTube' in hlava else 0
    zdvojene = sluc_zdvojene(odstavce) if 'titulky YouTube' in hlava else 0
    oprav_slovnikem(odstavce, datum, zmeny, nepouzite)
    oprav_mistni_nazvy(odstavce, zmeny)
    oprav_organizace(odstavce, datum, zmeny, overit)
    oprav_datumy(odstavce, datum, zmeny, overit)
    oprav_jmena(odstavce, datum, zmeny, overit)
    zmeny.sort(key=lambda z: sekundy(z[0]))
    for p in SLOVNIK['k_overeni'].get(datum, []):
        overit.append((p['cas'], p['text'], p['pozn']))
    overit.sort(key=lambda z: sekundy(z[0]))

    def radek(*bunky):
        return '| ' + ' | '.join(str(b).replace('|', '\\|').replace('\n', ' ') for b in bunky) + ' |'

    def odkaz(cas):
        return f'[{cas}]({video}#t={sekundy(cas)})' if '.mp3' in video else f'[{cas}]({video}&t={sekundy(cas)}s)'

    zprava = [f'# Úpravy přepisu {datum}', '', f'Změn: {len(zmeny)}, k ověření: {len(overit)}.', '',
              *([f'Odstraněné váhací zvuky („eh“, „ehm“): {vyplne}.', ''] if vyplne else []),
              *([f'Sloučená zdvojená slova (spojky, předložky): {zdvojene}.', ''] if zdvojene else []),
              '## Provedené změny', '', '| Čas | Původně | Po úpravě | Pravidlo |', '|---|---|---|---|']
    zprava += [radek(odkaz(c), a, b, r) for c, a, b, r in zmeny]
    zprava += ['', '## K ověření (beze změny)', '', '| Čas | V přepisu | Návrh nebo poznámka |', '|---|---|---|']
    zprava += [radek(odkaz(c), a, b) for c, a, b in overit]
    if nepouzite:
        zprava += ['', '## Nepoužité položky slovníku pro jednání', '']
        zprava += [f'- {c} „{z}“' for c, z in nepouzite]
    print(f'{datum}: změn {len(zmeny)}, k ověření {len(overit)}, nepoužitých položek {len(nepouzite)}')
    if nahled:
        print('\n'.join(zprava[4:]))
        return
    os.makedirs('jednani/prepisy/opravene', exist_ok=True)
    zaklad = f'jednani/prepisy/opravene/{datum}-zastupitelstvo'
    hlava += '\nUpraveno skriptem opravit-prepisy.py; seznam změn je v souboru .zmeny.md.'
    with open(zaklad + '.txt', 'w', encoding='utf-8') as f:
        f.write(hlava + '\n\n' + '\n\n'.join(f'[{c}] {t}' for c, t in odstavce) + '\n')
    with open(zaklad + '.zmeny.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(zprava) + '\n')


data = [a for a in sys.argv[1:] if not a.startswith('--')]
soubory = sorted(glob.glob('jednani/prepisy/*-zastupitelstvo.txt')) if '--vse' in sys.argv else \
    [f'jednani/prepisy/{d}-zastupitelstvo.txt' for d in data]
if not soubory:
    sys.exit(__doc__)
for s in soubory:
    zpracuj(s, '--nahled' in sys.argv)
