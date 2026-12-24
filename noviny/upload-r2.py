#!/usr/bin/env python3
"""Nahraje PDF z noviny/Data/ do R2 (bucket pecky-noviny) přes wrangler.

  python3 noviny/upload-r2.py --dry-run     jen vypíše, co by nahrál
  python3 noviny/upload-r2.py               nahraje nové a změněné soubory
  python3 noviny/upload-r2.py --overit URL  porovná velikosti na adrese Workeru

Nahrané soubory eviduje noviny/r2-manifest.json (velikost a SHA-256).
"""
import hashlib
import json
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

NOVINY = Path(__file__).resolve().parent
DATA = NOVINY / 'Data'
MANIFEST = NOVINY / 'r2-manifest.json'
BUCKET = 'pecky-noviny'
# wrangler je nainstalovaný u Workeru PečkyBota
WRANGLER = NOVINY.parent / 'peckybot/worker/node_modules/.bin/wrangler'


def soubory():
    return sorted((p.relative_to(DATA).as_posix(), p) for p in DATA.rglob('*.pdf'))


def otisk(p):
    return {'size': p.stat().st_size, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}


def overit(zaklad):
    chyby = 0
    for klic, p in soubory():
        url = f'{zaklad.rstrip("/")}/noviny/Data/{urllib.parse.quote(klic)}'
        req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'pdf-check'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                delka = int(r.headers.get('content-length') or -1)
        except urllib.error.URLError as e:
            delka = str(e)
        if delka != p.stat().st_size:
            chyby += 1
            print(f'NESEDÍ {klic}: {delka} != {p.stat().st_size}')
    print(f'{len(soubory())} souborů, {chyby} nesedí')
    return 1 if chyby else 0


def nahrat(nanecisto):
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8')) if MANIFEST.exists() else {}
    fronta = [(k, p, o) for k, p in soubory() for o in [otisk(p)] if manifest.get(k) != o]
    print(f'K nahrání: {len(fronta)} souborů, {sum(o["size"] for _, _, o in fronta) / 1e6:.0f} MB')
    if nanecisto:
        for k, _, o in fronta:
            print(f'  {o["size"] / 1e6:6.1f} MB  {k}')
        return 0
    for n, (k, p, o) in enumerate(fronta, 1):
        print(f'[{n}/{len(fronta)}] {k}', flush=True)
        subprocess.run([str(WRANGLER), 'r2', 'object', 'put', f'{BUCKET}/{k}', '--remote',
                        '--file', str(p), '--content-type', 'application/pdf'], check=True)
        manifest[k] = o
        # po každém souboru, aby se přerušené nahrávání dalo dokončit
        MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=1, sort_keys=True) + '\n',
                            encoding='utf-8')
    return 0


if __name__ == '__main__':
    if sys.argv[1:2] == ['--overit'] and len(sys.argv) == 3:
        sys.exit(overit(sys.argv[2]))
    if sys.argv[1:] not in ([], ['--dry-run']):
        sys.exit(__doc__)
    sys.exit(nahrat(bool(sys.argv[1:])))
