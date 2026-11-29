#!/usr/bin/env python3
"""Přehledy dat Kalendáře pro kontroly. Jen čte, nic nezapisuje.

Nahrazuje jednorázové `python3 -c "…"` v kontrolách (viz
kalendar/automation-nove-akce.md → „Bezobslužný běh bez potvrzování“).
Skript se smí povolit v allowlistu jako celek, proto musí zůstat jen pro
čtení: čte pevně dané soubory z repa, nebere cesty jako argumenty,
nespouští jiné programy a nepřipojuje se k síti.

Použití:
  python3 scripts/kalendar-prehled.py akce [--od D] [--do D] [--den D …]
          [--hledat TEXT] [--kurzy] [--detail]
  python3 scripts/kalendar-prehled.py ucty
  python3 scripts/kalendar-prehled.py hala [--od D] [--hash]
D = datum RRRR-MM-DD, výchozí --od je dnešek.
"""
import argparse
import datetime
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AKCE = ROOT / 'kalendar' / 'akce.json'
HALA = ROOT / 'kalendar' / 'sportovni-hala.json'
STAV = ROOT / 'kalendar' / 'nove-akce-stav.json'
OWEBU = ROOT / 'content' / 'owebu.html'


def nacti(cesta):
    return json.loads(cesta.read_text(encoding='utf-8'))


def datum(text):
    return datetime.date.fromisoformat(text).isoformat()


def akce(a):
    n = 0
    for e in nacti(AKCE)['events']:
        konec = e.get('date_end') or e['date']
        if a.den:
            if not any(e['date'] <= d <= konec for d in a.den):
                continue
        elif konec < a.od or (a.do and e['date'] > a.do):
            continue
        if a.hledat:
            if a.hledat.casefold() not in json.dumps(e, ensure_ascii=False).casefold():
                continue
        if e.get('category') == 'kurz' and not a.kurzy:
            continue
        n += 1
        if a.detail:
            print(json.dumps(e, ensure_ascii=False))
            continue
        obdobi = e['date'] + (f'..{konec}' if konec != e['date'] else '')
        poradatel = e.get('organizer') or e.get('organizer_name') or '—'
        print(f"{obdobi} {e.get('time') or '--:--'} {e['title'][:80]} | "
              f"{poradatel} | {(e.get('place') or '')[:50]} | {e['id']}")
    print(f'Akcí: {n}')


def ucty(_):
    html = OWEBU.read_text(encoding='utf-8')
    start = html.find('id="subpanel-owebu-socialni"')
    if start < 0:
        raise SystemExit('CHYBA: v content/owebu.html chybí blok subpanel-owebu-socialni')
    konec = html.find('class="footer-note"', start)
    blok = html[start:konec if konec > 0 else len(html)]
    vsechny = [u for u in re.findall(r'<a class="qlink" href="([^"]+)"', blok)
               if not u.startswith('/')]
    seznam = [u.replace('&amp;', '&') for u in dict.fromkeys(vsechny)]
    data = nacti(STAV)
    stav, lhuty = data['ucty'], data['tiers_dny']
    print(f'Účtů v O webu: {len(seznam)} (řádků {len(vsechny)}), ve stavovém souboru: {len(stav)}')
    print('Chybí ve stavovém souboru:', *([u for u in seznam if u not in stav] or ['nic']), sep='\n  ')
    print('Navíc ve stavovém souboru:', *([u for u in stav if u not in seznam] or ['nic']), sep='\n  ')
    dnes = datetime.date.today()
    print('Zdroje po lhůtě (od nejstarší kontroly):')
    po = []
    for url, u in stav.items():
        for zdroj in ('events', 'posts', 'photos'):
            if zdroj not in u:
                continue
            # Instagram a YouTube nemají Události ani záložku Fotky
            if zdroj != 'posts' and ('instagram.com' in url or 'youtube.com' in url):
                continue
            kdy = u[zdroj]
            if kdy is None or (dnes - datetime.date.fromisoformat(kdy)).days >= lhuty[u['tier']]:
                po.append((kdy or '', zdroj, u['tier'], url, u.get('photo_marker')))
    for kdy, zdroj, tier, url, znacka in sorted(po, key=lambda r: r[:4]):
        extra = f' značka={znacka}' if zdroj == 'photos' else ''
        print(f'  {kdy or "nikdy":<10} {zdroj:<6} {tier:<5} {url}{extra}')
    print(f'Po lhůtě: {len(po)}')


def otisk(text):
    """djb2 ořezaný na 24 bitů, v soustavě o základu 36 (porovnání s JS v prohlížeči)."""
    v = 5381
    for c in text:
        v = (v * 33 + ord(c)) & 0xffffff
    znaky = '0123456789abcdefghijklmnopqrstuvwxyz'
    out = ''
    while v:
        out = znaky[v % 36] + out
        v //= 36
    return out


def hala(a):
    data = nacti(HALA)
    rez = [e for e in data['events'] if e['date'] >= a.od]
    print(json.dumps(data['meta'], ensure_ascii=False, indent=1))
    if a.hash:
        radky = []
        for e in rez:
            mmdd = e['date'][5:7] + e['date'][8:]
            cas = e['time'].replace(':', '') + '-' + (e.get('time_end') or '').replace(':', '')
            stav = 'P' if e['status'] == 'potvrzeno' else 'N'
            radky.append(f"{mmdd} {cas} {e['title']} {stav}")
        print(' '.join(otisk(r) for r in radky))
    else:
        for e in rez:
            print(e['date'], e['time'], e.get('time_end') or '-', e['title'],
                  e['status'][0], e['category'])
    print(f'Rezervací: {len(rez)}')


def main():
    dnes = datetime.date.today().isoformat()
    p = argparse.ArgumentParser(description='Přehledy dat Kalendáře (jen čtení).')
    sub = p.add_subparsers(dest='prikaz', required=True)
    s = sub.add_parser('akce')
    s.add_argument('--od', type=datum, default=dnes)
    s.add_argument('--do', type=datum)
    s.add_argument('--den', type=datum, nargs='+')
    s.add_argument('--hledat')
    s.add_argument('--kurzy', action='store_true')
    s.add_argument('--detail', action='store_true')
    s.set_defaults(fn=akce)
    sub.add_parser('ucty').set_defaults(fn=ucty)
    s = sub.add_parser('hala')
    s.add_argument('--od', type=datum, default=dnes)
    s.add_argument('--hash', action='store_true')
    s.set_defaults(fn=hala)
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
