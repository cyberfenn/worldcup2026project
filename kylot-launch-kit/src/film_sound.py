"""Score + sound design for the product-led Kylot coming-soon film (src/film.html).

Everything sits on a 117 bpm grid (one beat = 0.5125 s), matching the picture's cuts.
Usage: python3 kylot-launch-kit/src/film_sound.py -> video/film-audio.wav
"""
import os
import wave

import numpy as np

import sound as S

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, '..', 'video')
B = 0.5125
T = dict(s2=4 * B, s3=8 * B, hit=12 * B, f0=16 * B, f1=20 * B, f2=24 * B, f3=28 * B, f4=32 * B, s6=36 * B, end=40 * B)
T['total'] = 48 * B + 0.4

S.DUR = T['total']
S.N = int(S.SR * S.DUR)
S.music = np.zeros((S.N, 2))
S.sfx = np.zeros((S.N, 2))
S.send = np.zeros((S.N, 2))
place, music, sfx, SR = S.place, S.music, S.sfx, S.SR


def click():
    t = S.tt(int(0.05 * SR))
    return (np.sin(2 * np.pi * 1800 * t) * 0.5 + S.hp(S.rng.standard_normal(len(t)), 4000) * 0.4) * np.exp(-t * 140)


def stab(midis, dur=0.45):
    """Short muted synth chord for the opening word hits."""
    t = S.tt(int(dur * SR))
    s = sum(sum(np.sin(2 * np.pi * k * S.note(m) * t) / k for k in range(1, 6)) for m in midis)
    return S.lp(s * np.exp(-t * 9) / len(midis), 1800) * 0.6


def score():
    # Opening: one hit per word, on the beat
    words = [[57, 60, 64], [55, 59, 62], [53, 57, 60], [52, 55, 59]]
    for i in range(4):
        place(music, i * B, S.kick(0.9))
        place(music, i * B, stab(words[i]), 0.8, rev=0.3)
    # Scatter: tense pulse under the icons
    S.pad([45, 52, 60, 64], T['s2'], T['hit'] - 0.4, 0.5, cutoff=900, attack=0.3, release=0.4)
    for k in range(8):
        place(music, T['s2'] + k * B, S.lp(S.kick(0.45 + 0.05 * k), 300))
    # Reveal
    S.pad([36, 48, 55, 64, 74], T['hit'], T['f0'], 0.7, cutoff=2400, attack=0.04, release=0.4)
    for q in range(4):
        place(music, T['hit'] + q * B, S.bass(36 if q % 2 == 0 else 48, B * 0.9))
    # Features: full groove, F G Am F ... one chord per section
    prog = [([41, 53, 60, 65, 69], 41), ([43, 55, 62, 67, 71], 43), ([45, 57, 60, 67, 72], 45),
            ([41, 53, 60, 65, 69], 41), ([43, 55, 62, 67, 71], 43), ([48, 55, 60, 64, 67], 36)]
    for k, key in enumerate(['f0', 'f1', 'f2', 'f3', 'f4', 's6']):
        ch, root = prog[k]
        s = T[key]
        S.pad(ch, s, s + 4 * B, 0.55, cutoff=2600, attack=0.03, release=0.25)
        for q in range(4):
            bt = s + q * B
            place(music, bt, S.kick(0.85))
            place(music, bt + B / 2, S.hat(), pan=0.3)
            place(music, bt + B * 0.75, S.hat() * 0.5, pan=-0.3)
            if q in (1, 3):
                place(music, bt, S.clap(), rev=0.25)
            place(music, bt, S.bass(root - 12 if q % 2 == 0 else root, B * 0.95))
    # End: resolve and ring
    S.pad([36, 48, 55, 62, 64, 71], T['end'], T['total'] - 1.0, 0.7, cutoff=2800, attack=0.04, release=1.0)
    place(music, T['end'], S.kick(1.0))
    place(music, T['end'], S.bass(36, 3.5))


def counter(start, dur, n=14, pan=0.15):
    for k in range(n):
        x = (k / n) ** 0.7
        place(sfx, start + x * dur, S.tick(2600 + 40 * k), 0.1 + 0.07 * k / n, pan=pan)
    place(sfx, start + dur, S.shimmer([84, 88, 91], 1.2), 0.18, rev=0.5)


def effects():
    for i in range(4):
        place(sfx, i * B, S.tick(1500 + 200 * i), 0.3)
    # icons burst out
    place(sfx, T['s2'] - 0.05, S.whoosh(0.6, 600, 5000, 0.3), 0.4)
    for i in range(4):
        place(sfx, T['s2'] + 0.25 + i * 0.06, S.pop(380 + 90 * i), 0.4, pan=[-0.5, 0.5, -0.4, 0.4][i], rev=0.3)
    # sucked in -> logo hit
    place(sfx, T['s3'] + 0.4, S.riser(T['hit'] - T['s3'] - 0.4, 150, 2800), 0.6)
    place(sfx, T['hit'] - 0.55 + 0.42, S.impact(0.3), 0.35, pan=-0.3)
    place(sfx, T['hit'], S.impact(1.0), 0.85, rev=0.45)
    place(sfx, T['hit'], S.shimmer([72, 76, 79, 86], 3.0), 0.28, rev=0.6)
    place(sfx, T['hit'] + 0.55, S.whoosh(0.5, 800, 3000, 0.6), 0.18)
    # section cuts
    for key in ['f0', 'f1', 'f2', 'f3', 'f4', 's6']:
        place(sfx, T[key] - 0.12, S.whoosh(0.5, 4500, 800, 0.35), 0.3, pan=0.25)
        place(sfx, T[key], click(), 0.25)
    place(sfx, T['f0'], S.whoosh(1.0, 250, 3500, 0.7), 0.3)            # phone rises
    # goals: ring fills, water tap
    counter(T['f1'] + 0.35, 1.1)
    place(sfx, T['f1'] + 0.95, click(), 0.4)
    # fitness: chip ticks, steps line
    for k in range(4):
        place(sfx, T['f2'] + 0.4 + k * 0.3, S.tick(1800 + 150 * k), 0.2, pan=0.4)
    counter(T['f2'] + 0.4, 1.3, 12, -0.15)
    # nutrition and finance count-ups
    counter(T['f3'] + 0.35, 1.15)
    counter(T['f4'] + 0.3, 1.2, 18)
    # tiles land
    for i in range(4):
        place(sfx, T['s6'] + 0.1 + i * B / 2 + 0.3, S.pop(500 + 60 * i), 0.35, pan=[-0.4, 0.4, -0.4, 0.4][i], rev=0.3)
    # end
    place(sfx, T['end'] - 0.15, S.whoosh(1.0, 300, 4000, 0.6), 0.35)
    place(sfx, T['end'], S.impact(0.7), 0.55, rev=0.5)
    place(sfx, T['end'], S.shimmer([72, 76, 79, 83, 86], 3.5, 0.09), 0.3, rev=0.6)


if __name__ == '__main__':
    score()
    effects()
    mix = music * 0.85 + sfx + S.reverb(S.send) * 0.5
    mix = S.hp(mix, 28)
    fade = int(1.2 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 1.5
    mix /= np.max(np.abs(mix)) / 0.89
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    out = os.path.join(VID, 'film-audio.wav')
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype('<i2').tobytes())
    print('✓', out)
