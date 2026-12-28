#!/usr/bin/env python3
"""Přepis záznamu zastupitelstva bez titulků YouTube ze zvuku (Whisper large-v3).

Zapíše stejné soubory jako youtube-prepisy.py: jednani/prepisy/<datum>-zastupitelstvo.txt
a jednani/prepisy/zdroj/<datum>-zastupitelstvo.json3.gz (s časy slov), pak spustí opravit-prepisy.py.

Potřebuje yt-dlp, ffmpeg a balíček mlx-whisper (Mac s čipem Apple), skript se spouští
tím Pythonem, ve kterém je mlx-whisper nainstalovaný.

Použití: python whisper-prepisy.py <datum> <pracovní složka pro zvuk>

Když YouTube stažení odmítne: uložit MP3 z webu města jako jednani/Data/audio-sync/<datum>-mp3.mp3.
Skript ho použije a časy přepočítá na časy videa (čas videa = čas MP3 − audio_offset).
"""
import ast, datetime, gzip, json, os, re, subprocess, sys

import mlx_whisper

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = 'jednani/prepisy'
# věty, které model vymýšlí v tichých místech
VYMYSLENE = r'\s*(Titulky vytvořil JohnyX\.|Děkuji za (sledování|pozornost a sledování)\.)'

datum, prace = sys.argv[1], sys.argv[2]
jmeno = f'{datum}-zastupitelstvo'
txt, gz = f'{OUT}/{jmeno}.txt', f'{OUT}/zdroj/{jmeno}.json3.gz'
if os.path.exists(txt):
    sys.exit(f'{jmeno}: přepis už existuje')
m = next(x for x in json.load(open('jednani/pecky-jednani.json', encoding='utf-8'))['meetings']
         if x['date'] == datum and x['type'] == 'Zastupitelstvo')
links = m['links']
video = re.search(r'(?:v=|youtu\.be/|/live/)([A-Za-z0-9_-]{11})',
                  links.get('youtube') or links.get('livestream') or '')
# jednání bez videa: zdrojem i časovou osou je MP3 (v pecky-jednani.json mu patří "audio_offset": 0)
url = f'https://www.youtube.com/watch?v={video.group(1)}' if video else links['audio']
os.makedirs(prace, exist_ok=True)
zvuk = os.path.join(prace, f'{datum}.webm')
posun = 0
mp3 = f'jednani/Data/audio-sync/{datum}-mp3.mp3'
if os.path.exists(mp3):
    if m.get('audio_offset') is None:
        sys.exit(f'{jmeno}: chybí audio_offset (u jednání bez videa 0)')
    zvuk, posun = mp3, m['audio_offset']
elif not video:
    sys.exit(f'{jmeno}: bez videa je potřeba {mp3}')
if not os.path.exists(zvuk):
    subprocess.run(['yt-dlp', '--ignore-config', '--no-progress', '-f', 'bestaudio', '-o', zvuk, url], check=True)

r = mlx_whisper.transcribe(zvuk, path_or_hf_repo='mlx-community/whisper-large-v3-mlx', language='cs',
                           condition_on_previous_text=False, word_timestamps=True,
                           hallucination_silence_threshold=2.0, verbose=None)
udalosti = []
for s in r['segments']:
    text = re.sub(VYMYSLENE, '', s['text']).strip()
    if not text.strip('. '):
        continue
    start = max(0, int((s['start'] - posun) * 1000))
    slova = s.get('words') or []
    if slova and ''.join(w['word'] for w in slova).strip() == s['text'].strip() == text:
        segs = [{'utf8': w['word'], 'tOffsetMs': max(0, int((w['start'] - posun) * 1000) - start)} for w in slova]
    else:
        segs = [{'utf8': ' ' + text}]
    udalosti.append({'tStartMs': start, 'segs': segs})
data = {'events': udalosti}

# stejné dělení na odstavce jako u titulků
zdroj = open('jednani/scripts/youtube-prepisy.py', encoding='utf-8').read()
ns = {'re': re}
exec(compile(ast.Module([n for n in ast.parse(zdroj).body if isinstance(n, ast.FunctionDef)
                         and n.name in ('cas', 'odstavce')], []), 'youtube-prepisy', 'exec'), ns)
odst = ns['odstavce'](data)
d = datetime.date.fromisoformat(datum)
hlava = (f'Strojový přepis (model Whisper large-v3 {"z MP3 z webu města" if zvuk == mp3 else "ze zvuku záznamu na YouTube"}), ZM {m["number"]}/{m["year"]} '
         f'({d.day}. {d.month}. {d.year})\n{url}\n'
         f'Přepsáno {datetime.date.today().isoformat()}. Text neprošel kontrolou a obsahuje chyby.\n')
with open(gz, 'wb') as f:
    f.write(gzip.compress(json.dumps(data, ensure_ascii=False).encode(), 9, mtime=0))
with open(txt, 'w', encoding='utf-8') as f:
    f.write(hlava + '\n' + '\n\n'.join(f'[{ns["cas"](s)}] {t}' for s, t in odst) + '\n')
subprocess.run([sys.executable, 'jednani/scripts/opravit-prepisy.py', datum], check=True)
print(f'HOTOVO {jmeno}: {len(odst)} odstavců')
