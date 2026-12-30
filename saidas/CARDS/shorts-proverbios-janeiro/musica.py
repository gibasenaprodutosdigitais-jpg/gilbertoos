"""Trilhas originais pros Shorts de Provérbios no TikTok (compostas aqui, sem direito de terceiros).
Piano suave em arpejo sobre um colchão de cordas, com reverberação. Cinco trilhas em tons e sequências de acordes
diferentes, revezadas pelos dias do mês. Saem em musicas/trilha-N.wav (fora do GitHub), com 9 s cada.
Uso: python3 musica.py"""
import os, wave
import numpy as np

SR = 44100
DUR = 9.0
N = int(SR * DUR)
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, 'musicas'); os.makedirs(OUT, exist_ok=True)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def piano(m, dur, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m); s = np.zeros(n)
    for k in range(1, 8):
        fk = f * k * (1 + 0.0004 * k * k)
        if fk > 9000: break
        s += np.sin(2 * np.pi * fk * t) * (1 / k ** 1.6) * np.exp(-t * (0.9 + 0.9 * k) * (f / 260) ** 0.3)
    na = int(0.004 * SR); s[:na] *= np.linspace(0, 1, na)
    nr = int(0.05 * SR); s[-nr:] *= np.linspace(1, 0, nr)
    return s * vel

def pad(ms, dur):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for m in ms:
        for det in (-0.004, 0.0, 0.004):
            s += np.sin(2 * np.pi * hz(m) * (1 + det) * t) + 0.25 * np.sin(2 * np.pi * 2 * hz(m) * (1 + det) * t)
    e = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 0.6).clip(0)
    return s * e / (3 * len(ms))

def reverb(x, seg=2.2, mistura=0.28, seed=3):
    rng = np.random.default_rng(seed); n = int(seg * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t / (seg / 6.5)); ir[: int(0.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
    L = len(x) + n; F = 1 << (L - 1).bit_length()
    w = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(ir, F), F)[: len(x)]
    return (1 - mistura) * x + mistura * w * 3

# (tom em MIDI da fundamental de cada acorde, tipo) — 4 acordes de 2,25 s
SEQS = [
    [(60, 'M'), (55, 'M'), (57, 'm'), (53, 'M')],   # Dó: C G Am F
    [(62, 'M'), (57, 'M'), (59, 'm'), (55, 'M')],   # Ré: D A Bm G
    [(57, 'm'), (53, 'M'), (60, 'M'), (55, 'M')],   # Lá menor: Am F C G
    [(63, 'M'), (58, 'M'), (60, 'm'), (56, 'M')],   # Mi bemol: Eb Bb Cm Ab
    [(55, 'M'), (52, 'm'), (60, 'M'), (62, 'M')],   # Sol: G Em C D
]

def acorde(r, tipo): return [r, r + (4 if tipo == 'M' else 3), r + 7]

def faixa(i):
    seq = SEQS[i]; L = np.zeros(N); R = np.zeros(N); passo = DUR / 4; colc = passo / 4
    padrao = [0, 1, 2, 4, 2, 1, 3, 2] if i % 2 == 0 else [0, 2, 1, 2, 4, 2, 1, 3]
    for c, (r, tipo) in enumerate(seq):
        tri = acorde(r, tipo); t0 = c * passo
        notas = [tri[0] - 12, tri[1], tri[2], tri[0] + 12, tri[1] + 12]
        bx = piano(tri[0] - 24, passo + 0.6, 0.55); a = int(t0 * SR); b = min(N, a + len(bx))
        L[a:b] += bx[: b - a] * 0.6; R[a:b] += bx[: b - a] * 0.5
        p = pad([x - 12 for x in tri] + [tri[0]], passo + 0.8); b = min(N, a + len(p))
        L[a:b] += p[: b - a] * 0.22; R[a:b] += p[: b - a] * 0.22
        for k, idx in enumerate(padrao):
            if c == 3 and k >= 6: break
            m = notas[idx]; tn = t0 + k * colc * 0.5
            nt = piano(m, 1.6, 0.42 if k % 2 else 0.5); a = int(tn * SR); b = min(N, a + len(nt))
            pan = (idx - 2) * 0.18
            L[a:b] += nt[: b - a] * (0.5 - pan * 0.5); R[a:b] += nt[: b - a] * (0.5 + pan * 0.5)
    # nota longa de fecho na tônica do primeiro acorde
    fim = piano(acorde(*seq[0])[0] + 12, 2.0, 0.35); a = int(7.1 * SR); b = min(N, a + len(fim))
    L[a:b] += fim[: b - a] * 0.5; R[a:b] += fim[: b - a] * 0.5
    L = reverb(L, seed=3 + i); R = reverb(R, seed=11 + i)
    t = np.arange(N) / SR; e = np.minimum(1, t / 0.35) * np.minimum(1, (DUR - t) / 1.2).clip(0)
    st = np.stack([L * e, R * e], 1); st /= np.abs(st).max() / 0.85
    return st

for i in range(len(SEQS)):
    st = faixa(i); p = os.path.join(OUT, f'trilha-{i + 1}.wav')
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
    print(p)
