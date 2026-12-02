"""Score + sound design + narration mix for the Kylot launch film (src/launch.html).

Timeline constants mirror `T` in launch.html. If narration clips exist in video/vo/NN.wav
(see src/tts.py, or record your own with the same names), they are placed at the times in
VO below and the music ducks under them automatically.

Usage: python3 kylot-launch-kit/src/launch_sound.py  -> video/launch-audio.wav
"""
import json
import os
import wave

import numpy as np

import sound as S  # reuse the synth voices from the teaser

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, '..', 'video')
VODIR = os.path.join(VID, 'vo')

BEAT = 0.5125
T = dict(s2=3.6, lose=6.0, logo=8.4, hit=9.05, phone=11.1, goals=15.2, fitness=21.35, nutrition=27.5,
         finance=33.65, montage=39.8, end=43.9, total=51.0,
         lines=[0.25 + i * BEAT * 1.25 for i in range(4)],
         words=[39.8 + 0.25 + BEAT * k for k in (0, 1.5, 3, 4.5)] + [41.9])
REAL = os.environ.get('TIMELINE')          # e.g. src/timeline-real.json (founder narration version)
if REAL:
    T = json.load(open(REAL))
NAME = os.environ.get('NAME', 'launch')

VO = [  # (start time, line) — the narration script
    (0.30, "Your goals. Your workouts. Your meals. Your money."),
    (3.85, "We track them in a dozen different places... and still lose track."),
    (9.40, "Introducing Kylot."),
    (11.60, "One app to keep your whole life on track."),
    (15.60, "Set a goal, break it into daily actions, and see exactly what needs your attention."),
    (21.75, "Train at home or in the gym, with workouts built around your life."),
    (27.90, "Log your meals, track calories and macros, and watch your progress add up."),
    (34.05, "See every account, every expense, and where your money really goes."),
    (40.00, "Goals. Fitness. Nutrition. Money. Finally, in one place."),
    (44.30, "Kylot. Keep your life on track."),
    (47.00, "Coming early 2027. Follow us for launch day."),
]

# ---- resize the shared buses to this film's length
S.DUR = T['total']
S.N = int(S.SR * S.DUR)
S.music = np.zeros((S.N, 2))
S.sfx = np.zeros((S.N, 2))
S.send = np.zeros((S.N, 2))
place, music, sfx = S.place, S.music, S.sfx
SR = S.SR


def click():
    t = S.tt(int(0.05 * SR))
    return (np.sin(2 * np.pi * 1800 * t) * 0.5 + S.hp(S.rng.standard_normal(len(t)), 4000) * 0.4) * np.exp(-t * 140)


def chime(midis, dur=1.4):
    return S.shimmer(midis, dur, 0.07)


def counter(start, dur, n=14):
    """Accelerating ticks for a number counting up, then a chime."""
    for k in range(n):
        x = (k / n) ** 0.7
        place(sfx, start + x * dur, S.tick(2600 + 40 * k), 0.12 + 0.08 * k / n, pan=0.15)
    place(sfx, start + dur, chime([84, 88, 91]), 0.22, rev=0.5)


def score():
    # Act 1: the problem
    S.pad([45, 52, 60, 64], 0.0, T['lose'], 0.55, cutoff=900, attack=1.2)
    S.pad([41, 48, 57, 64], T['lose'], T['hit'] - 0.45, 0.6, cutoff=1100, attack=0.4, release=0.6)
    b = T['goals'] - BEAT * int((T['goals']) / BEAT)
    while b < T['hit'] - 0.75:
        if b > T['s2'] - 0.1:
            place(music, b, S.lp(S.kick(0.35 + 0.45 * (b - T['s2']) / (T['hit'] - T['s2'])), 300))
        b += BEAT
    # Act 2: reveal
    S.pad([36, 48, 55, 64, 74], T['hit'], T['phone'], 0.75, cutoff=2400, attack=0.05, release=0.5)
    # phone rise: light groove, F -> G
    for k, (ch, root) in enumerate([([41, 53, 60, 65, 69], 41), ([43, 55, 62, 67, 71], 43)]):
        s = T['phone'] + k * 4 * BEAT
        S.pad(ch, s, s + 4 * BEAT, 0.55, cutoff=2000, attack=0.05, release=0.3)
        for q in range(4):
            place(music, s + q * BEAT, S.kick(0.7))
            place(music, s + q * BEAT, S.bass(root - 12, BEAT * 0.9))
    # Act 3: features — 4 scenes x 12 beats, then montage 8 beats
    prog = [([41, 53, 60, 67, 69], 41), ([43, 55, 62, 67, 71], 43), ([45, 57, 60, 67, 72], 45)]
    s = T['goals']
    bar = 0
    while s < T['end'] - 0.01:
        ch, root = prog[bar % 3] if s < T['montage'] else ([41, 53, 60, 65, 69], 41) if bar % 2 == 0 else ([43, 55, 62, 67, 71], 43)
        S.pad(ch, s, s + 4 * BEAT, 0.55, cutoff=2600, attack=0.05, release=0.3)
        for q in range(4):
            bt = s + q * BEAT
            place(music, bt, S.kick(0.85))
            place(music, bt + BEAT / 2, S.hat(), pan=0.3)
            if s >= T['montage']:  # montage drives harder: 16th hats
                place(music, bt + BEAT / 4, S.hat() * 0.5, pan=-0.3)
            place(music, bt + BEAT * 0.75, S.hat() * 0.5, pan=-0.3)
            if q in (1, 3):
                place(music, bt, S.clap(), rev=0.25)
            place(music, bt, S.bass(root - 12 if q % 2 == 0 else root, BEAT * 0.95))
        s += 4 * BEAT
        bar += 1
    # Act 4: end card resolves to C
    S.pad([36, 48, 55, 62, 64, 71], T['end'], T['total'] - 1.2, 0.7, cutoff=2800, attack=0.05, release=1.0)
    place(music, T['end'], S.kick(1.0))
    place(music, T['end'], S.bass(36, 3.0))


def effects():
    for i in range(4):
        place(sfx, T['lines'][i] + 0.04, S.pop(420 + 70 * i), 0.5, pan=-0.2 + 0.13 * i, rev=0.25)
    place(sfx, T['s2'] - 0.4, S.whoosh(0.55, 4000, 600, 0.5), 0.3)
    for i in range(4):
        place(sfx, T['s2'] + 0.25 + i * 0.22 + 0.13, S.blip(988 - 40 * i, 740 - 50 * i), 0.4, pan=-0.3 + 0.2 * i, rev=0.3)
    L = T['lose']
    tk_draw = min(1.0, (T['hit'] - L) * 0.45)       # the line draws, breaks, then the riser takes over
    place(sfx, L - 0.2, S.whoosh(0.9, 3000, 250, 0.35), 0.5)
    place(sfx, L, S.impact(0.45), 0.3, rev=0.3)
    place(sfx, L + 0.1, S.riser(tk_draw, 260, 900), 0.25)
    place(sfx, L + 0.1 + tk_draw, S.snap(), 0.5, rev=0.35)
    for k in range(3):
        place(sfx, L + 0.25 + tk_draw + 0.1 * k, S.tick(2200 - 200 * k), 0.3 * (1 - 0.25 * k), pan=0.4)
    rs = L + 0.2 + tk_draw
    place(sfx, rs, S.riser(T['hit'] - rs, 150, 2600), 0.55)
    L0 = T['hit'] - 0.75
    place(sfx, L0 + 0.42, S.impact(0.35), 0.4, pan=-0.3)
    place(sfx, L0 + 0.58, S.impact(0.35), 0.4, pan=0.3)
    place(sfx, T['hit'], S.impact(1.0), 0.85, rev=0.45)
    place(sfx, T['hit'], S.shimmer([72, 76, 79, 86], 3.5), 0.28, rev=0.6)
    place(sfx, T['phone'] - 0.1, S.whoosh(1.0, 250, 3500, 0.75), 0.4)          # phone rises
    # tab switches
    sw = [T['goals'], T['fitness'], T['nutrition'], T['finance']]
    sw += T['words'][:4]
    if REAL:
        sw += [T['goals'] + 2.7, T['words'][4]]
    for k, ts in enumerate(sw):
        place(sfx, ts - 0.05, S.whoosh(0.45 if k > 3 else 0.6, 5000, 900, 0.3), 0.25, pan=0.3)
        place(sfx, ts, click(), 0.18)
    if REAL:  # real app footage: one highlight cue on "Needs attention"
        place(sfx, T['goals'] + 3.7, S.blip(880, 1175, 0.3), 0.25, rev=0.3)
    else:
        # Goals: ring + bars fill, attention flag, tap
        ga = T['goals'] + 0.5
        place(sfx, ga, S.riser(1.6, 400, 1200) * 0.6, 0.18)
        place(sfx, ga + 1.6, chime([79, 84]), 0.2, rev=0.5)
        place(sfx, ga + 2.0, S.blip(660, 520, 0.28), 0.3, rev=0.2)
        place(sfx, ga + 3.4, click(), 0.35)
        # Fitness: category highlights, tap, progress
        fa = T['fitness'] + 0.5
        for k in range(5):
            place(sfx, fa + 0.4 + k * 0.6, S.tick(1700 + 150 * k), 0.2, pan=-0.4 + 0.2 * k)
        place(sfx, fa + 3.3, click(), 0.35)
        place(sfx, fa + 3.6, chime([76, 79, 84]), 0.22, rev=0.5)
        # Nutrition: tap log meal, meal pops in, counters
        na = T['nutrition'] + 1.4
        place(sfx, na, click(), 0.4)
        place(sfx, na + 0.2, S.pop(600), 0.3, rev=0.3)
        counter(na + 0.25, 1.35)
        # Finance: balance counts up, transactions slide in, tap
        fi = T['finance'] + 0.45
        counter(fi, 1.5, 18)
        for i in range(3):
            place(sfx, fi + 1.2 + i * 0.3, S.whoosh(0.35, 3500, 1500, 0.4), 0.15, pan=0.4)
        place(sfx, fi + 3.6, click(), 0.35)
    # pull back + end
    place(sfx, T['end'] - 1.2, S.whoosh(0.9, 2000, 300, 0.5), 0.25)
    place(sfx, T['end'] - 0.1, S.whoosh(1.1, 300, 4000, 0.55), 0.4)
    place(sfx, T['end'], S.impact(0.6), 0.5, rev=0.5)
    place(sfx, T['end'], S.shimmer([72, 76, 79, 83, 86], 3.5, 0.09), 0.3, rev=0.6)
    for i in range(6):
        place(sfx, T['end'] + 0.15 + i * 0.18, S.tick(1600 + 120 * i), 0.16, pan=-0.2 + 0.08 * i)


def read_wav(path):
    with wave.open(path) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype='<i2').astype(float) / 32768
    x = x.reshape(-1, ch).mean(axis=1)
    if sr != SR:  # simple resample
        x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x)
    return x


def narration():
    vo = np.zeros((S.N, 2))
    duck = np.zeros(S.N)
    found = 0
    starts = [v['start'] for v in T['vofiles']] if REAL else [t0 for t0, _ in VO]
    for k, t0 in enumerate(starts):
        p = os.path.join(VODIR, f'{k:02d}.wav')
        if not os.path.exists(p):
            continue
        found += 1
        x = read_wav(p)
        x = S.hp(x, 80)
        x /= max(1e-6, np.max(np.abs(x))) / 0.8
        i = int(t0 * SR)
        j = min(S.N, i + len(x))
        vo[i:j] += np.stack([x[: j - i]] * 2, axis=1)
        duck[max(0, i - int(0.15 * SR)): j + int(0.25 * SR)] = 1
    # smooth the duck envelope (fast attack, slower release)
    k = int(0.12 * SR)
    duck = np.convolve(duck, np.ones(k) / k, mode='same')
    return vo, duck, found


if __name__ == '__main__':
    os.makedirs(VODIR, exist_ok=True)
    if not REAL:
      with open(os.path.join(VODIR, 'lines.json'), 'w') as f:
        json.dump([{'file': f'{k:02d}.wav', 'start': t0, 'text': line} for k, (t0, line) in enumerate(VO)], f, indent=2)
    score()
    effects()
    vo, duck, found = narration()
    bed = music * 0.85 + sfx + S.reverb(S.send) * 0.5
    bed *= (1 - 0.55 * duck)[:, None]          # ~ -7 dB under the voice
    mix = bed + vo * 1.15
    mix = S.hp(mix, 28)
    fade = int(1.6 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 1.5
    mix /= np.max(np.abs(mix)) / 0.89
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    out = os.path.join(VID, NAME + '-audio.wav')
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype('<i2').tobytes())
    print('✓', out, f'(narration clips found: {found}/{len(VO)})')
