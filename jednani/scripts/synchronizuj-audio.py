#!/usr/bin/env python3
"""Napárování MP3 záznamu zastupitelstva na video z YouTube podle samotného zvuku.

Výchozí osa jsou časy videa (YouTube). Pro každé 30s okno videa se v MP3
hledá nejpodobnější úsek (křížová korelace spektrálního příznaku) a z dvojic
(čas videa → čas MP3) se složí posun po úsecích.

Vstup (jednani/Data/audio-sync/, složka je v .gitignore):
  <datum>-yt.m4a    zvuk z YouTube    (yt-dlp -f 140 <url>)
  <datum>-mp3.mp3   MP3 z usneseni.cz (stažený přes Chrome, viz krok 7d dokumentu
                    automation-kontrola-usneseni-cz.md)
Výstup: jednani/Data/audio-sync/<datum>-sync.json
  {"kotvy": [[cas_videa, cas_mp3, jistota], ...],
   "useky": [[od_videa_s, posun_s, pocet_kotev], ...]}   # čas_mp3 = čas_videa + posun

Použití: python3 jednani/scripts/synchronizuj-audio.py 2024-11-13 [další data…]
Převod do WAV dělá afconvert (macOS) nebo ffmpeg, pokud je k dispozici.
"""
import json
import os
import shutil
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import fftconvolve, stft

SR = 8000
HOP = 0.1            # s, krok příznaku
OKNO = 30            # s, délka hledaného okna
KROK = 120           # s, rozestup oken ve videu
HLEDAT = 900         # s, rozsah hledání kolem očekávané polohy (±)
MIN_JISTOTA = 8.0    # minimální jistota kotvy (platné kotvy mají 10–19, falešné pod 9)
SKOK = 3.0           # s, změna posunu, od níž se začíná nový úsek
ADRESAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Data', 'audio-sync')


def na_wav(zdroj, cil):
    if os.path.exists(cil) and os.path.getmtime(cil) >= os.path.getmtime(zdroj):
        return
    if shutil.which('ffmpeg'):
        cmd = ['ffmpeg', '-y', '-v', 'error', '-i', zdroj, '-ac', '1', '-ar', str(SR), cil]
    else:
        cmd = ['afconvert', '-f', 'WAVE', '-d', f'LEI16@{SR}', '-c', '1', zdroj, cil]
    subprocess.run(cmd, check=True)


def nacti(cesta):
    with wave.open(cesta) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1, 'čekám mono %d Hz' % SR
        data = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(np.float32)
    return data / 32768.0


def priznak(x):
    """Log-energie v 24 pásmech 100–3500 Hz po 0,1 s, odečtený průměr pásma."""
    nper = int(SR * 0.032 * 2) // 2 * 2
    nper = 512
    hop = int(SR * HOP)
    f, t, Z = stft(x, fs=SR, nperseg=nper, noverlap=nper - hop, boundary=None, padded=False)
    P = np.abs(Z) ** 2
    hrany = np.geomspace(100, 3500, 25)
    pasma = []
    for a, b in zip(hrany[:-1], hrany[1:]):
        m = (f >= a) & (f < b)
        pasma.append(P[m].sum(axis=0) if m.any() else np.zeros(P.shape[1]))
    F = np.log(np.array(pasma) + 1e-8)
    # odečíst klouzavý průměr (~3 s) – zbaví se hlasitosti a barvy mikrofonu
    k = int(3 / HOP) | 1
    ker = np.ones(k) / k
    F = F - np.array([np.convolve(r, ker, mode='same') for r in F])
    F /= (F.std(axis=1, keepdims=True) + 1e-6)
    return F.astype(np.float32)  # (pásma, snímky)


def najdi(vz, mp, v0, ocekavany):
    """Okno videa od snímku v0 hledat v mp kolem snímku `ocekavany`. → (snímek, jistota)."""
    n = int(OKNO / HOP)
    okno = vz[:, v0:v0 + n]
    if okno.shape[1] < n:
        return None
    a = max(0, ocekavany - int(HLEDAT / HOP))
    b = min(mp.shape[1], ocekavany + int(HLEDAT / HOP) + n)
    if b - a < n:
        return None
    useky = mp[:, a:b]
    # normalizovaná korelace přes všechna pásma
    num = sum(fftconvolve(useky[i], okno[i][::-1], mode='valid') for i in range(vz.shape[0]))
    e2 = (useky ** 2).sum(axis=0)
    c = np.concatenate([[0], np.cumsum(e2)])
    ew = c[n:] - c[:-n]
    # úseky skoro bez signálu (ticho, digitální nuly) by po normalizaci dávaly falešně vysokou korelaci
    pod = ew < 0.25 * np.median(e2) * n
    en = np.sqrt(np.maximum(ew, 0.25 * np.median(e2) * n)) * np.sqrt((okno ** 2).sum())
    r = num / en
    r[pod] = 0
    i = int(np.argmax(r))
    # jistota = výška píku vůči okolnímu šumu (mimo ±2 s od píku)
    maska = np.ones_like(r, dtype=bool)
    maska[max(0, i - int(2 / HOP)):i + int(2 / HOP) + 1] = False
    sum_ = np.std(r[maska]) + 1e-9
    return a + i, float((r[i] - np.mean(r[maska])) / sum_)


def useky_z_kotev(kotvy):
    """Seskupí kotvy do úseků s konstantním posunem (medián), skok > SKOK = nový úsek."""
    if not kotvy:
        return []
    res, akt = [], [kotvy[0]]
    for k in kotvy[1:]:
        med = float(np.median([a[1] - a[0] for a in akt[-3:]]))
        if abs((k[1] - k[0]) - med) > SKOK:
            res.append(akt)
            akt = [k]
        else:
            akt.append(k)
    res.append(akt)
    # jednotlivé osamělé kotvy (šum) připojit k sousedovi
    cist = [u for u in res if len(u) >= 2] or res
    return [[round(u[0][0]), round(float(np.median([a[1] - a[0] for a in u])), 1), len(u)] for u in cist]


def zpracuj(datum):
    yt, mp3 = (os.path.join(ADRESAR, f'{datum}-{s}') for s in ('yt.m4a', 'mp3.mp3'))
    wy, wm = (os.path.join(ADRESAR, f'{datum}-{s}.wav') for s in ('yt', 'mp3'))
    na_wav(yt, wy)
    na_wav(mp3, wm)
    vz, mp = priznak(nacti(wy)), priznak(nacti(wm))
    print(f'{datum}: video {vz.shape[1]*HOP:.0f} s, mp3 {mp.shape[1]*HOP:.0f} s', flush=True)
    kotvy, posun = [], 0
    for t in range(0, int(vz.shape[1] * HOP) - OKNO, KROK):
        v0 = int(t / HOP)
        ocek = v0 + int(posun / HOP)
        r = najdi(vz, mp, v0, max(0, ocek))
        if not r:
            continue
        snimek, jist = r
        p = snimek * HOP - t
        if jist >= MIN_JISTOTA:
            kotvy.append([t, round(snimek * HOP, 1), round(jist, 1)])
            posun = p
        print(f'  video {t:6d} s → mp3 {snimek*HOP:8.1f} s  posun {p:7.1f}  jistota {jist:5.1f}'
              + ('' if jist >= MIN_JISTOTA else '  (zahozeno)'), flush=True)
    u = useky_z_kotev(kotvy)
    with open(os.path.join(ADRESAR, f'{datum}-sync.json'), 'w') as f:
        json.dump({'kotvy': kotvy, 'useky': u}, f, indent=1)
    print('  úseky (od videa s, posun s, kotev):', u)
    for w in (wy, wm):  # mezivýsledek (stovky MB), znovu se vyrobí z originálů
        os.remove(w)


if __name__ == '__main__':
    for d in sys.argv[1:]:
        zpracuj(d)
