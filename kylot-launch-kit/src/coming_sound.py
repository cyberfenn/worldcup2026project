"""Original score + sound design for the Kylot coming-soon film (src/coming.html).

Usage: python3 kylot-launch-kit/src/coming_sound.py -> video/coming-soon-audio.wav
"""
import os
import wave

import numpy as np

import sound as S

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, '..', 'video')
BEAT = 0.5125
T = dict(hit=8.4, phone=16.0, walk=21.6, end=26.6, total=31.0)

S.DUR = T['total']
S.N = int(S.SR * S.DUR)
S.music = np.zeros((S.N, 2))
S.sfx = np.zeros((S.N, 2))
S.send = np.zeros((S.N, 2))
place, music, sfx, SR = S.place, S.music, S.sfx, S.SR


def click():
    t = S.tt(int(0.05 * SR))
    return (np.sin(2 * np.pi * 1800 * t) * 0.5 + S.hp(S.rng.standard_normal(len(t)), 4000) * 0.4) * np.exp(-t * 140)


def buzz(dur=0.55):
    """Phone vibrating on a table."""
    t = S.tt(int(dur * SR))
    body = np.sin(2 * np.pi * 170 * t) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 9 * t)))
    rattle = S.bp(S.rng.standard_normal(len(t)), 300, 1200) * 0.25
    return (body + rattle) * np.minimum(1, t * 60) * np.minimum(1, (dur - t) * 20)


def score():
    groove0 = T['phone'] - 4 * BEAT                                   # 13.95: groove enters on the grid
    # Act 1: night, tense
    S.pad([45, 52, 60, 64], 0.0, 7.4, 0.55, cutoff=850, attack=1.0, release=0.6)
    b = groove0 - BEAT * int(groove0 / BEAT)
    while b < 7.3:
        place(music, b, S.lp(S.kick(0.3 + 0.4 * b / 7.3), 280))
        b += BEAT
    # reveal: C major from the hit
    S.pad([36, 48, 55, 64, 74], T['hit'], 10.0, 0.7, cutoff=2400, attack=0.05, release=0.5)
    # morning: warm, open
    S.pad([41, 53, 60, 65, 69], 10.0, groove0, 0.6, cutoff=2000, attack=0.6, release=0.3)
    # groove: workout -> app -> walk
    prog = [([43, 55, 62, 67, 71], 43), ([45, 57, 60, 67, 72], 45), ([41, 53, 60, 67, 69], 41), ([43, 55, 62, 67, 71], 43)]
    s, bar = groove0, 0
    while s < T['end'] - 0.05:
        ch, root = prog[bar % 4]
        S.pad(ch, s, min(s + 4 * BEAT, T['end']), 0.55, cutoff=2600, attack=0.05, release=0.3)
        for q in range(4):
            bt = s + q * BEAT
            if bt >= T['end'] - 0.02:
                break
            full = bt >= T['phone']
            place(music, bt, S.kick(0.85 if full else 0.6))
            place(music, bt, S.bass(root - 12 if q % 2 == 0 else root, BEAT * 0.95))
            if full:
                place(music, bt + BEAT / 2, S.hat(), pan=0.3)
                place(music, bt + BEAT * 0.75, S.hat() * 0.5, pan=-0.3)
                if q in (1, 3):
                    place(music, bt, S.clap(), rev=0.25)
        s += 4 * BEAT
        bar += 1
    # end card: resolve to C and ring out
    S.pad([36, 48, 55, 62, 64, 71], T['end'], T['total'] - 1.0, 0.7, cutoff=2800, attack=0.05, release=1.0)
    place(music, T['end'], S.kick(1.0))
    place(music, T['end'], S.bass(36, 3.2))


def effects():
    place(sfx, 0.9, buzz(), 0.35, pan=0.2)                              # phone lights up on the table
    place(sfx, 2.6, buzz(0.4), 0.25, pan=0.2)
    for i in range(4):                                                 # Bills. Workouts. Meals. Goals.
        place(sfx, 0.5 + i * 0.7 + 0.05, S.pop(420 + 70 * i), 0.45, pan=-0.2 + 0.13 * i, rev=0.25)
    place(sfx, 4.3, S.whoosh(0.6, 3000, 500, 0.5), 0.3)
    place(sfx, 6.0, S.impact(0.4), 0.3, rev=0.35)                       # "It's a lot."
    place(sfx, 7.25, S.riser(T['hit'] - 7.25, 150, 2600), 0.55)
    L0 = T['hit'] - 0.75
    place(sfx, L0 + 0.42, S.impact(0.35), 0.4, pan=-0.3)
    place(sfx, L0 + 0.58, S.impact(0.35), 0.4, pan=0.3)
    place(sfx, T['hit'], S.impact(1.0), 0.85, rev=0.45)
    place(sfx, T['hit'], S.shimmer([72, 76, 79, 86], 3.0), 0.28, rev=0.6)
    place(sfx, 9.85, S.whoosh(0.6, 400, 4000, 0.8), 0.3)                # into morning light
    place(sfx, 10.6, S.shimmer([79, 84], 1.6), 0.2, rev=0.5)            # "Introducing"
    place(sfx, 11.3, S.shimmer([84, 88, 91], 1.8), 0.18, rev=0.5)       # tagline
    place(sfx, T['phone'] - 0.1, S.whoosh(1.0, 250, 3500, 0.75), 0.4)   # phone rises
    for ts in (17.2, 18.3, 19.4, 20.5):                                # tab switches
        place(sfx, ts - 0.12, click(), 0.3)
        place(sfx, ts - 0.05, S.whoosh(0.5, 5000, 900, 0.3), 0.22, pan=0.3)
    place(sfx, T['walk'] - 0.3, S.whoosh(0.9, 2000, 300, 0.5), 0.3)     # phone away, out into the street
    place(sfx, T['walk'] + 0.7, S.shimmer([76, 79, 84], 2.0), 0.18, rev=0.5)
    place(sfx, T['end'] - 0.1, S.whoosh(1.1, 300, 4000, 0.55), 0.4)
    place(sfx, T['end'], S.impact(0.7), 0.55, rev=0.5)
    place(sfx, T['end'], S.shimmer([72, 76, 79, 83, 86], 3.5, 0.09), 0.3, rev=0.6)
    for i in range(6):
        place(sfx, T['end'] + 0.25 + i * 0.16, S.tick(1600 + 120 * i), 0.16, pan=-0.2 + 0.08 * i)


if __name__ == '__main__':
    score()
    effects()
    mix = music * 0.85 + sfx + S.reverb(S.send) * 0.5
    mix = S.hp(mix, 28)
    fade = int(1.4 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 1.5
    mix /= np.max(np.abs(mix)) / 0.89
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    out = os.path.join(VID, 'coming-soon-audio.wav')
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype('<i2').tobytes())
    print('✓', out)
