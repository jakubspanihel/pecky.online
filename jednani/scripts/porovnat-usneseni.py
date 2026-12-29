#!/usr/bin/env python3
"""Vstup pro porovnání usnesení s usneseni.cz (jednani/scripts/porovnat-usneseni.js).

  priprav --vystup F --jednani ID [ID …]  zapíše usnesení vybraných jednání do F
                                          (ID = např. 2026-12-21-rada; v běžné kontrole
                                          jen nově přidaná nebo doplněná jednání)

Postup: jednani/README.md → „Porovnání usnesení s usneseni.cz“.
"""
import argparse
import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def priprav(vystup, jednani):
    fronta, bez_odkazu = [], []
    for f in sorted(glob.glob(str(ROOT / 'jednani/20*/data.json')), reverse=True):
        jid = Path(f).parent.name
        m = json.loads(Path(f).read_text(encoding='utf-8'))['meeting']
        if m.get('type') not in ('Rada', 'Zastupitelstvo') or not m.get('resolutions') or jid not in jednani:
            continue
        url = (m.get('links') or {}).get('resolutions')
        if not url:
            bez_odkazu.append(jid)
            continue
        fronta.append({'id': jid, 'url': url, 'usneseni': [
            {k: r.get(s) for k, s in (('n', 'n'), ('item', 'item'), ('text', 'text'), ('pro', 'pro'),
                                      ('proti', 'proti'), ('zdrzel', 'zdrzel'), ('jmena', 'vote_names'))}
            for r in m['resolutions']]})
    chybi = set(jednani) - {j['id'] for j in fronta} - set(bez_odkazu)
    if chybi:
        raise SystemExit('jednání bez usnesení nebo neznámé: ' + ', '.join(sorted(chybi)))
    Path(vystup).write_text(json.dumps(fronta, ensure_ascii=False), encoding='utf-8')
    print(f'{len(fronta)} jednání, {sum(len(j["usneseni"]) for j in fronta)} usnesení -> {vystup}')
    if bez_odkazu:
        print('bez odkazu na usnesení (neporovnají se):', ', '.join(bez_odkazu))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    a = s.add_parser('priprav')
    a.add_argument('--vystup', required=True)
    a.add_argument('--jednani', nargs='+', required=True)
    args = p.parse_args()
    priprav(args.vystup, args.jednani)
