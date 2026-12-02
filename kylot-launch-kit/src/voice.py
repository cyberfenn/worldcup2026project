"""Clean up the founder's narration take and split it into the 11 script lines.

Input: one continuous voice memo (any format ffmpeg reads).
  python3 kylot-launch-kit/src/voice.py path/to/memo.m4a
Output: video/vo/00.wav … 10.wav (processed) + src/timeline-real.json/.js (film timing).

Steps: steady-noise removal (spectral gating, profile from the silent lead-in), split at the
measured pauses, then polish each line with ffmpeg (low-cut, de-mud, presence, compression).
"""
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np
from scipy.signal import stft, istft

HERE = os.path.dirname(os.path.abspath(__file__))
VODIR = os.path.join(HERE, '..', 'video', 'vo')
SR = 48000

# Speech start/end of each line in the take (s), found from the pauses in the recording.
LINES = [(9.30, 13.91), (15.00, 18.99), (19.41, 20.93), (21.46, 23.76), (24.12, 29.23), (29.99, 33.85),
         (34.66, 40.25), (41.08, 45.70), (45.97, 50.95), (51.42, 53.90), (54.27, 57.76)]
NOISE = (1.0, 8.5)        # silent lead-in used as the noise profile
PRE, POST = 0.12, 0.30    # handles around each line

# Film timing (seconds). Scene changes stay on the 117 bpm grid; narration drives the rest.
TL = dict(BEAT=0.5125, s2=5.2, lose=7.85, logo=9.1, hit=9.75, phone=11.8, goals=15.9, fitness=22.05,
          nutrition=28.2, finance=34.35, montage=40.5, end=46.65, total=55.0,
          vo=[0.35, 5.4, 10.05, 12.2, 16.2, 22.35, 28.5, 34.65, 40.75, 47.0, 49.9])


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype='<i2').astype(float) / 32768


def denoise(x):
    f, t, Z = stft(x, SR, nperseg=2048, noverlap=1536)
    P = np.abs(Z) ** 2
    sel = (t > NOISE[0]) & (t < NOISE[1])
    N = np.mean(P[:, sel], axis=1, keepdims=True)
    G = np.maximum(1 - 4.0 * N / np.maximum(P, 1e-12), 0.02)
    k = np.ones(7) / 7                              # smooth gains over time and frequency: no "musical noise"
    G = np.apply_along_axis(lambda g: np.convolve(g, k, mode='same'), 1, G)
    G = np.apply_along_axis(lambda g: np.convolve(g, np.ones(3) / 3, mode='same'), 0, G)
    _, y = istft(Z * np.sqrt(G), SR, nperseg=2048, noverlap=1536)
    return y[: len(x)]


def save(path, y):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())


def word_onsets(x, lo, hi, thr_pct=45):
    f, t, Z = stft(x, SR, nperseg=512, noverlap=448)
    P = np.abs(Z) ** 2
    band = (f > 150) & (f < 4000)
    e = 10 * np.log10(P[band].sum(0) + 1e-12)
    sel = (t > lo) & (t < hi)
    ee, tt = e[sel], t[sel]
    act = ee > np.percentile(ee, thr_pct)
    on = [tt[i] for i in range(1, len(act)) if act[i] and not act[i - 1]]
    return on


if __name__ == '__main__':
    os.makedirs(VODIR, exist_ok=True)
    x = load(sys.argv[1])
    y = denoise(x)
    chain = ('highpass=f=85,agate=threshold=0.035:ratio=2.5:attack=4:release=180:range=0.2,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3500:t=q:w=1.0:g=3,'
             'equalizer=f=9000:t=h:w=1:g=1.5,acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=4,'
             'alimiter=limit=0.89')
    lines = []
    for k, (a, b) in enumerate(LINES):
        nxt = LINES[k + 1][0] if k + 1 < len(LINES) else len(y) / SR
        s, e = max(0, a - PRE), min(b + POST, nxt - 0.06)
        seg = y[int(s * SR): int(e * SR)].copy()
        fi, fo = int(0.02 * SR), int(0.12 * SR)
        seg[:fi] *= np.linspace(0, 1, fi); seg[-fo:] *= np.linspace(1, 0, fo)
        seg /= max(1e-6, np.max(np.abs(seg))) / 0.7
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:
            save(tmp.name, seg)
        out = os.path.join(VODIR, f'{k:02d}.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp.name, '-af', chain, '-ar', str(SR), out], check=True)
        os.unlink(tmp.name)
        lines.append({'file': f'{k:02d}.wav', 'start': round(TL['vo'][k] - (a - s), 3), 'dur': round(e - s, 2)})
        print(f'✓ {out}  {e - s:.2f}s')

    # word-level cues for the picture: opening lines and the montage words
    op = [o for o in word_onsets(x, 9.2, 14.0)]
    TL['lines'] = [round(TL['vo'][0] + (o - LINES[0][0]), 2) for o in (9.30, 10.80, 11.96, 13.38)]
    TL['words'] = [round(TL['vo'][8] + (o - LINES[8][0]), 2) for o in (45.97, 46.72, 47.30, 47.95, 48.97)]
    TL['vofiles'] = lines
    with open(os.path.join(HERE, 'timeline-real.json'), 'w') as f:
        json.dump(TL, f, indent=1)
    with open(os.path.join(HERE, 'timeline-real.js'), 'w') as f:
        f.write('window.TL = ' + json.dumps(TL) + ';\n')
    print('✓ timeline-real.json / .js')
