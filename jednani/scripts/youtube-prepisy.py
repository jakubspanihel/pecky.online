#!/usr/bin/env python3
"""Stáhne automatické české titulky záznamů zastupitelstva z YouTube.

Videa bere z jednani/pecky-jednani.json (links.youtube, jinak links.livestream).
Pro každé uloží do jednani/prepisy/:
  <datum>-zastupitelstvo.txt            čitelný text, odstavce s časem ve videu
  zdroj/<datum>-zastupitelstvo.json3.gz původní data z YouTube
Nakonec spustí opravit-prepisy.py na přepisy bez opravené verze.
Už stažená přeskočí (--znovu je stáhne znovu). Přeskočí i dnešní a budoucí
jednání a starší záznamy bez titulků (BEZ_TITULKU).

Potřebuje yt-dlp: v PATH, nebo cesta v proměnné YT_DLP.
Použití: python3 jednani/scripts/youtube-prepisy.py [--znovu]
"""
import datetime, glob, gzip, json, os, re, shutil, subprocess, sys, tempfile, time

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = 'jednani/prepisy'
# Starší záznamy, které 1. 12. 2026 titulky neměly; zkouší je jen --znovu.
BEZ_TITULKU = {'2022-05-25', '2022-06-15', '2022-08-10', '2022-09-21', '2022-10-20',
               '2022-11-23', '2022-12-14', '2023-02-15', '2023-06-21', '2023-08-09'}
YT_DLP = os.environ.get('YT_DLP') or shutil.which('yt-dlp')
if not YT_DLP:
    sys.exit('CHYBA: yt-dlp nenalezen (nainstalovat, nebo nastavit YT_DLP)')


def cas(ms):
    s = ms // 1000
    return f'{s // 3600}:{s // 60 % 60:02}:{s % 60:02}'


def odstavce(data):
    """Nový odstavec: značka >> (změna řečníka), po 60 s na konci věty, nejpozději po 90 s."""
    hotove, text, start = [], '', None

    def uzavri():
        nonlocal text, start
        t = ' '.join(text.split())
        if t:
            hotove.append((start, t))
        text, start = '', None

    for e in data.get('events', []):
        kus = ''.join(s.get('utf8', '') for s in e.get('segs', []))
        if not kus.strip():
            text += ' '
            continue
        ms = e.get('tStartMs', 0)
        if start is not None and (
                kus.lstrip().startswith('>>') or ms - start >= 90000
                or (ms - start >= 60000 and re.search(r'[.?!]\s*$', text))):
            uzavri()
        if start is None:
            start = ms
        text += kus
    uzavri()
    return hotove


meetings = json.load(open('jednani/pecky-jednani.json', encoding='utf-8'))['meetings']
os.makedirs(f'{OUT}/zdroj', exist_ok=True)
nove, preskocene, bez, chyby = [], [], [], []
for m in sorted(meetings, key=lambda m: m['date']):
    if m['type'] != 'Zastupitelstvo' or m['date'] >= datetime.date.today().isoformat():
        continue
    if m['date'] in BEZ_TITULKU and '--znovu' not in sys.argv:
        continue
    links = m.get('links') or {}
    x = re.search(r'(?:v=|youtu\.be/|/live/)([A-Za-z0-9_-]{11})',
                  links.get('youtube') or links.get('livestream') or '')
    if not x:
        continue
    video, jmeno = x.group(1), f"{m['date']}-zastupitelstvo"
    txt, gz = f'{OUT}/{jmeno}.txt', f'{OUT}/zdroj/{jmeno}.json3.gz'
    if os.path.exists(txt) and os.path.exists(gz) and '--znovu' not in sys.argv:
        preskocene.append(jmeno)
        continue
    url = f'https://www.youtube.com/watch?v={video}'
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(
            [YT_DLP, '--ignore-config', '--skip-download', '--write-auto-subs',
             '--sub-langs', 'cs', '--sub-format', 'json3',
             '-o', f'{tmp}/s.%(ext)s', url],
            capture_output=True, text=True, timeout=180)
        soubor = f'{tmp}/s.cs.json3'
        if r.returncode:
            chyby.append((jmeno, (r.stderr.strip().splitlines() or ['?'])[-1]))
            print(jmeno, 'CHYBA', chyby[-1][1], flush=True)
            if '429' in r.stderr:
                print('YouTube omezil počet požadavků, běh končí.')
                break
            continue
        if not os.path.exists(soubor):
            bez.append(jmeno)
            print(jmeno, 'bez titulků', flush=True)
            continue
        raw = open(soubor, 'rb').read()
    p = odstavce(json.loads(raw))
    if not p:
        chyby.append((jmeno, 'prázdné titulky'))
        continue
    d = datetime.date.fromisoformat(m['date'])
    hlava = (f'Strojový přepis (automatické titulky YouTube), ZM {m["number"]}/{m["year"]} '
             f'({d.day}. {d.month}. {d.year})\n{url}\n'
             f'Staženo {datetime.date.today().isoformat()}. Text neprošel kontrolou a obsahuje chyby; '
             'značka >> naznačuje změnu řečníka.\n')
    with open(txt, 'w', encoding='utf-8') as f:
        f.write(hlava + '\n' + '\n\n'.join(f'[{cas(s)}] {t}' for s, t in p) + '\n')
    with open(gz, 'wb') as f:
        f.write(gzip.compress(raw, 9, mtime=0))
    slov = sum(len(t.split()) for _, t in p)
    if os.path.exists(f'{OUT}/opravene/{jmeno}.txt'):
        os.remove(f'{OUT}/opravene/{jmeno}.txt')
    nove.append(jmeno)
    print(jmeno, f'{slov} slov, poslední odstavec {cas(p[-1][0])}', flush=True)
    time.sleep(5)

print(f'\nnově {len(nove)}, přeskočeno {len(preskocene)}, bez titulků {len(bez)}, chyb {len(chyby)}')

# Opravy všech přepisů, které ještě nemají opravenou verzi (i po dřívějším neúspěchu).
bez_oprav = [os.path.basename(t)[:10] for t in sorted(glob.glob(f'{OUT}/*-zastupitelstvo.txt'))
             if not os.path.exists(f'{OUT}/opravene/{os.path.basename(t)}')]
chyba_oprav = False
if bez_oprav:
    print('\nOpravy přepisů:', flush=True)
    chyba_oprav = subprocess.run(
        [sys.executable, 'jednani/scripts/opravit-prepisy.py', *bez_oprav]).returncode != 0
    if chyba_oprav:
        print('CHYBA: opravy přepisů selhaly, surové přepisy zůstaly uložené')
else:
    print('opravy: nic nového')
sys.exit(1 if chyby or chyba_oprav else 0)
