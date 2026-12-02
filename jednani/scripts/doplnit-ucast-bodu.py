#!/usr/bin/env python3
"""Doplní do bodů programu v pecky-jednani.json údaje ze zápisu, které web
dosud nezobrazoval:

  vyjadrili     seznam jmen z řádku „K tomuto bodu se vyjádřili: …“
  predsedajici  jméno z bloku „Předsedající:“
  zapisovatele  jména z bloku „Zapisovatelé:“
  podepisuji    jména z bloku „Zápis podepisující osoba:“

Zdroj: `minutes.agenda_items[].raw_text` v jednani/archive/<datum>-<typ>-<id>.json.
Pole, která bod v zápisu nemá, se vynechají (stejně jako `duvodova_zprava`).
Body se párují podle čísla (`n` ↔ `number`).

Použití:
  python3 jednani/scripts/doplnit-ucast-bodu.py 2026-11-23-rada     # jedno jednání
  python3 jednani/scripts/doplnit-ucast-bodu.py --vse               # všechna jednání se zápisem
  python3 jednani/scripts/doplnit-ucast-bodu.py --test              # jen ukázka rozboru
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'jednani', 'pecky-jednani.json')
ARCHIVE = os.path.join(ROOT, 'jednani', 'archive')


def jmena(text):
    return [j.strip() for j in text.split(',') if j.strip()]


def rozebrat(raw):
    """Z textu bodu vrátí slovník s poli výše (jen nalezená)."""
    out = {}
    m = re.search(r'K tomuto bodu se vyjádřili:\s*(.+)', raw)
    if m:
        out['vyjadrili'] = jmena(m.group(1))
    m = re.search(r'^Předsedající:\s*\n\s*(.+)$', raw, re.M)
    if m:
        out['predsedajici'] = m.group(1).strip()
    m = re.search(r'^Zapisovatelé:\s*\n\s*(.+)$', raw, re.M)
    if m:
        out['zapisovatele'] = jmena(m.group(1))
    m = re.search(r'^Zápis podepisující osoba:\s*\n\s*(.+)$', raw, re.M)
    if m:
        out['podepisuji'] = jmena(m.group(1))
    return out


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    if arg in ('', '--test'):
        print(__doc__)
        if arg == '--test':
            raw = ('Předkladatel: X\n\nPředsedající:\nMilan Paluska\nZapisovatelé:\nEva Strnadová\n'
                   'Zápis podepisující osoba:\nIvana Trčková, Milan Paluska\n\n'
                   'K tomuto bodu se vyjádřili: Milan Paluska\n')
            print(rozebrat(raw))
        return
    if arg == '--vse':
        soubory = sorted(glob.glob(os.path.join(ARCHIVE, '20*.json')))
    else:
        soubory = glob.glob(os.path.join(ARCHIVE, arg + '-*.json'))
        if len(soubory) != 1:
            sys.exit(f'CHYBA: předpona {arg!r} odpovídá {len(soubory)} souborům v archive/')
    with open(DATA, encoding='utf-8') as f:
        data = json.load(f)
    podle_uuid = {x['uuid']: x for x in data['meetings']}
    souhrn = [0, 0, 0]   # jednání, doplněné body, jednání bez zápisu / mimo data
    for soubor in soubory:
        arch = json.load(open(soubor, encoding='utf-8'))
        m = podle_uuid.get(arch['uuid'])
        agenda = (arch.get('minutes') or {}).get('agenda_items') or []
        if not m or not agenda:
            souhrn[2] += 1
            continue
        podle_cisla = {a['number']: rozebrat(a.get('raw_text') or '') for a in agenda}
        zmeneno = 0
        for a in m['agenda']:
            pole = podle_cisla.get(a['n'])
            if not pole:
                continue
            for k in ('vyjadrili', 'predsedajici', 'zapisovatele', 'podepisuji'):
                a.pop(k, None)
            a.update(pole)
            zmeneno += 1
        souhrn[0] += 1
        souhrn[1] += zmeneno
        if arg != '--vse':
            print(f'{m["label"]}: doplněno {zmeneno} z {len(m["agenda"])} bodů')
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'jednání se zápisem: {souhrn[0]}, doplněných bodů: {souhrn[1]}, přeskočeno (bez zápisu nebo mimo data): {souhrn[2]}')


if __name__ == '__main__':
    main()
