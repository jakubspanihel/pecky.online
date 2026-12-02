#!/usr/bin/env python3
"""Zjistí, která videa jednání jde vložit na web (YouTube oEmbed: 200 = lze, 401/403 = vlastník
vložení zakázal), a zapíše jednani/video-vlozeni.json. Stránka /jednani/ u zakázaných videí ukazuje
místo přehrávače vysvětlení a tlačítko na YouTube. Spouštět po doplnění nového videa i při každé
kontrole Jednání (město může vkládání dodatečně povolit)."""
import json, re, time, urllib.error, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

JEDNANI = Path(__file__).resolve().parent.parent
OUT = JEDNANI / 'video-vlozeni.json'
VIDEO = re.compile(r'(?:[?&]v=|youtu\.be/|youtube\.com/(?:live|embed)/)([\w-]{11})(?![\w-])')


def stav(vid):
    """True = lze vložit, False = zakázáno, None = nepodařilo se zjistit."""
    url = 'https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(
        f'https://www.youtube.com/watch?v={vid}', safe='')
    for _ in range(3):
        try:
            with urllib.request.urlopen(url, timeout=8):
                return True
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                return False
            return None
        except OSError:
            time.sleep(1)
    return None


def main():
    stare = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else {}
    puvodni = set(stare.get('zakazano', []))
    videa = {}
    for m in json.loads((JEDNANI / 'pecky-jednani.json').read_text(encoding='utf-8'))['meetings']:
        links = m.get('links') or {}
        x = VIDEO.search(links.get('youtube') or links.get('livestream') or '')
        if x:
            videa[x.group(1)] = m['date']
    zakazano, nezjisteno = [], []
    for vid, datum in sorted(videa.items(), key=lambda v: v[1]):
        s = stav(vid)
        if s is None:
            nezjisteno.append(f'{datum} {vid}')
            s = vid not in puvodni   # beze změny proti minulému zjištění
        if not s:
            zakazano.append(vid)
    OUT.write_text(json.dumps({'checked': date.today().isoformat(), 'zakazano': zakazano},
                              ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'videí {len(videa)}, vložení zakázáno u {len(zakazano)}')
    nove = set(zakazano) - puvodni
    povolene = (puvodni - set(zakazano)) & set(videa)
    for nazev, sada in (('nově zakázáno', nove), ('nově povoleno', povolene)):
        if stare and sada:
            print(f'{nazev}: ' + ', '.join(f'{videa[v]} {v}' for v in sorted(sada, key=videa.get)))
    if nezjisteno:
        print('nezjištěno (ponechán minulý stav): ' + ', '.join(nezjisteno))


if __name__ == '__main__':
    main()
