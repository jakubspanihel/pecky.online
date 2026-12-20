#!/usr/bin/env python3
"""
Vytěžení harmonogramu svozu odpadů z PDF města do kalendar/svoz-odpadu.json.

Harmonogram (jednostránkové PDF na pecky.cz, 2026 poprvé zapojené
24. 9. 2026) je roční kalendář, ve kterém je termín svozu vyznačený jen
BARVOU BUŇKY - text dne v PDF je stejný u všech dní. Skript proto:
1. vezme polohy čísel dnů z textové vrstvy (`pdftotext -bbox`),
2. přiřadí každé číslo ke sloupci dne v týdnu a dopočítá datum
   (po sobě jdoucí řádky, přechod 31 -> 1 = další měsíc; levá polovina
   leden-červen, pravá červenec-prosinec),
3. z vykreslené stránky (`pdftoppm`, 200 dpi, PPM bez PIL) přečte barvu
   pozadí buňky a podle legendy ji převede na typ svozu.
Každé dopočítané datum se kontroluje proti dni v týdnu jeho sloupce
(neshoda = skript spadne, nic nezapíše).

Závislost: poppler (`pdftotext`, `pdftoppm`) - na macOS `brew install poppler`.
Mimo `kalendar/scripts/update-kalendar.py` ho není potřeba pouštět:
výstup je uložený v repu, spouští se jen při novém harmonogramu (typicky
jednou ročně). Barvy a sloupce odpovídají šabloně 2026 - u dalšího
ročníku nejdřív zkontrolovat okem proti PDF (viz kalendar/README.md ->
"Svoz odpadů").

Harmonogram otištěný v Pečeckých novinách (2027: PN 12/2026, s. 16) je na
stránce otočený o 90° a jeho textová vrstva je zdvojená, takže polohy čísel
nejdou použít. Pro něj je režim `--mrizka STRANA`: skript v obrázku stránky
najde čáry mřížky (10 sloupců dnů v každé polovině, řádek = týden měsíce),
datum buňky dopočítá z kalendáře a barvu přečte stejně jako výše. Nesedí-li
počet řádků nebo sloupců s kalendářem, nic nezapíše.

Zapisují se jen termíny zadaného roku, ostatní roky v dates[] zůstávají.

Použití:
    python3 kalendar/scripts/extract-svoz-odpadu.py harmonogram.pdf 2026
    python3 kalendar/scripts/extract-svoz-odpadu.py "PN 2026-12.pdf" 2027 --mrizka 16
"""
import calendar
import collections
import datetime
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / 'kalendar' / 'svoz-odpadu.json'
DPI = 200

# středy sloupců (body PDF) v levé polovině; pravá je posunutá o POSUN
SLOUPCE_L = [107.3, 138.1, 167.9, 197.1, 226.2, 255.3, 284.5, 313.7, 342.9, 372.0]
POSUN_R = 354.4
DEN_SLOUPCE = [0, 0, 1, 1, 2, 3, 4, 4, 5, 6]   # po po út út st čt pá pá so ne
Y_MIN, Y_MAX = 70, 490                          # mezi záhlavím a legendou


def typ_podle_barvy(rgb):
    r, g, b = rgb
    if r > 235 and g > 235 and b > 235:
        return None                              # bílá = bez svozu
    if r > 200 and g < 60 and b < 60:
        return 'komunalni-jih'                   # červená
    if r > 230 and 150 < g < 215 and b < 60:
        return 'komunalni-sever'                 # oranžová
    if r > 230 and g > 230 and b < 100:
        return 'plast'                           # žlutá
    if r < 80 and g > 150 and b < 120:
        return 'bio'                             # zelená
    if r < 60 and g > 150 and b > 200:
        return 'papir'                           # modrá
    if 150 < r < 200 and 140 < g < 190 and b > 190:
        return 'komunalni-sidliste'              # levandulová
    raise SystemExit(f'Neznámá barva buňky {rgb} - zkontroluj legendu PDF')


def skupiny(indexy):
    """Sousedící indexy (tloušťka čáry) -> středy čar."""
    out = []
    for i in indexy:
        if out and i - out[-1][-1] <= 2:
            out[-1].append(i)
        else:
            out.append([i])
    return [(g[0] + g[-1]) / 2 for g in out]


def z_mrizky(pdf, rok, strana):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['pdftoppm', '-r', str(DPI), '-f', str(strana), '-l', str(strana),
                        '-singlefile', str(pdf), f'{tmp}/p'], check=True)
        raw = (Path(tmp) / 'p.ppm').read_bytes()
    hlav = re.match(rb'P6\s+(\d+)\s+(\d+)\s+(\d+)\s', raw)
    sw, sh, off = int(hlav[1]), int(hlav[2]), hlav.end()
    W, H = sh, sw                                   # po otočení na šířku

    def px(x, y):                                   # souřadnice otočeného obrázku
        o = off + (x * sw + (sw - 1 - y)) * 3
        return tuple(raw[o:o + 3])

    def tmavy(x, y):
        rgb = px(x, y)                              # neutrální tmavá = čára, ne olivový pruh
        return max(rgb) < 120 and max(rgb) - min(rgb) < 20

    def fialovy(x, y):
        r, g, b = px(x, y)
        return 110 < r < 145 and 85 < g < 115 and 145 < b < 180

    # záhlaví dnů = dva fialové pruhy (levá a pravá polovina)
    pruh = max(range(H // 3), key=lambda y: sum(fialovy(x, y) for x in range(W)))
    bloky = []
    for x in range(W):
        if any(fialovy(x, y) for y in range(pruh - 4, pruh + 5)):
            if bloky and x - bloky[-1][1] < 40:
                bloky[-1][1] = x
            else:
                bloky.append([x, x])
    bloky = [b for b in bloky if b[1] - b[0] > W // 4]
    if len(bloky) != 2:
        raise SystemExit(f'Záhlaví: čekány 2 poloviny, nalezeny {len(bloky)}')
    y0 = pruh
    while any(fialovy(x, y0) for x in range(bloky[0][0], bloky[0][1], 5)):
        y0 += 1

    vysledek = collections.defaultdict(set)
    for (bx0, bx1), mesic0 in zip(bloky, (1, 7)):
        dny = []                                    # (datum, sloupec, řádek)
        radek = 0
        for m in range(mesic0, mesic0 + 6):
            # před měsícem, který začíná v pondělí, má šablona prázdný řádek
            if m > mesic0 and datetime.date(rok, m, 1).weekday() == 0:
                radek += 1
            for tyden in calendar.monthcalendar(rok, m):
                for j, wd in enumerate(DEN_SLOUPCE):
                    if tyden[wd]:
                        dny.append((datetime.date(rok, m, tyden[wd]), j, radek))
                radek += 1
        vyska = int((H - y0) * 0.6)
        sl = skupiny(x for x in range(bx0 - 3, bx1 + 4)
                     if sum(tmavy(x, y) for y in range(y0 + 3, y0 + vyska)) > 0.85 * (vyska - 3))
        if len(sl) < 11:
            raise SystemExit(f'Sloupce: nalezeno jen {len(sl)} čar')
        roztec = sorted(b - a for a, b in zip(sl, sl[1:]))[len(sl) // 2]
        i = next(i for i in range(len(sl) - 10)
                 if all(abs(sl[i + k + 1] - sl[i + k] - roztec) < 0.12 * roztec for k in range(10)))
        sl = sl[i:i + 11]
        st = (int(sl[4]) + 3, int(sl[5]) - 3)       # sloupec středa je vždy bílý
        rd = skupiny(y for y in range(y0 - 3, H)
                     if sum(tmavy(x, y) for x in range(*st)) > 0.9 * (st[1] - st[0]))
        # konec tabulky = první rozteč, která se liší od běžné (pod ní je legenda)
        krok = sorted(b - a for a, b in zip(rd, rd[1:]))[len(rd) // 2]
        konec = 1
        while konec < len(rd) and abs(rd[konec] - rd[konec - 1] - krok) <= 0.15 * krok:
            konec += 1
        rd = rd[:konec]
        kroky = [b - a for a, b in zip(rd, rd[1:])]
        if len(rd) != radek + 1:
            raise SystemExit(f'Řádky: čekáno {radek} týdnů, čáry {len(rd)}, rozteče {kroky}')
        for datum, j, r in dny:
            x, y = sl[j], rd[r]
            w, h = sl[j + 1] - x, rd[r + 1] - y
            barvy = collections.Counter(
                t for t in (typ_podle_barvy(px(int(x + w * fx), int(y + h * fy)))
                            for fx in (0.1, 0.9) for fy in (0.2, 0.8)) if t)
            if barvy:
                vysledek[barvy.most_common(1)[0][0]].add(datum.isoformat())
    return vysledek


def z_textu(pdf, rok):
    with tempfile.TemporaryDirectory() as tmp:
        bbox = Path(tmp) / 'bbox.html'
        subprocess.run(['pdftotext', '-bbox', str(pdf), str(bbox)], check=True)
        subprocess.run(['pdftoppm', '-r', str(DPI), '-singlefile', str(pdf), f'{tmp}/p'], check=True)
        raw = (Path(tmp) / 'p.ppm').read_bytes()
        words = re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]+)<',
                           bbox.read_text(encoding='utf-8'))

    hlav = re.match(rb'P6\s+(\d+)\s+(\d+)\s+(\d+)\s', raw)
    sirka, off, s = int(hlav[1]), hlav.end(), DPI / 72

    def pixel(x, y):
        o = off + (int(y * s) * sirka + int(x * s)) * 3
        return tuple(raw[o:o + 3])

    vysledek = collections.defaultdict(set)
    for sloupce, mesic0 in ((SLOUPCE_L, 1), ([c + POSUN_R for c in SLOUPCE_L], 7)):
        cisla = []
        for x0, y0, x1, y1, t in words:
            x0, y0, x1, y1 = map(float, (x0, y0, x1, y1))
            if not t.isdigit() or not (Y_MIN < y0 < Y_MAX):
                continue
            cx = (x0 + x1) / 2
            j = min(range(10), key=lambda k: abs(sloupce[k] - cx))
            if abs(sloupce[j] - cx) > 10:
                continue                         # číslo týdne apod.
            cisla.append(((y0 + y1) / 2, sloupce[j], j, int(t)))
        cisla.sort()
        mesic, predchozi = mesic0, 0
        for yc, xc, j, den in cisla:
            if den < predchozi - 20:
                mesic += 1
            predchozi = den
            datum = datetime.date(rok, mesic, den)
            if datum.weekday() != DEN_SLOUPCE[j]:
                raise SystemExit(f'{datum} neodpovídá sloupci {j} - zkontroluj rozvržení PDF')
            barvy = collections.Counter(
                t for t in (typ_podle_barvy(pixel(xc + dx, yc + dy)) for dx in (-12, 12) for dy in (-4, 4)) if t)
            if barvy:
                vysledek[barvy.most_common(1)[0][0]].add(datum.isoformat())

    return vysledek


def main():
    pdf, rok = Path(sys.argv[1]), int(sys.argv[2])
    if '--mrizka' in sys.argv:
        vysledek = z_mrizky(pdf, rok, int(sys.argv[sys.argv.index('--mrizka') + 1]))
    else:
        vysledek = z_textu(pdf, rok)
    data = json.loads(OUT_JSON.read_text(encoding='utf-8'))
    for typ in data['types']:
        nove = vysledek.get(typ['id'], set())
        ostatni = [d for d in typ['dates'] if not d.startswith(f'{rok}-')]
        typ['dates'] = sorted(ostatni + list(nove))
        print(f'{typ["id"]}: {len(nove)} termínů v roce {rok}')
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
