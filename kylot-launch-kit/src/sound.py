"""Original sound design for the Kylot teaser (synthesised from scratch, royalty-free).

Every cue below is timed to an event in src/video.html.
Usage: python3 kylot-launch-kit/src/sound.py  -> video/kylot-teaser-audio.wav
"""
import os
import wave

import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
DUR = 24.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
OUT = os.path.join(os.path.dirname(__file__), '..', 'video')

music = np.zeros((N, 2))
sfx = np.zeros((N, 2))
send = np.zeros((N, 2))  # reverb send

BEAT = 0.5125            # 117 bpm; pillar cuts land every 4 beats
GRID0 = 12.1             # first pillar cut sits on the grid


def tt(n):
    return np.arange(n) / SR


def lp(x, hz, order=2):
    return sosfilt(butter(order, hz, 'low', fs=SR, output='sos'), x, axis=0)


def hp(x, hz, order=2):
    return sosfilt(butter(order, hz, 'high', fs=SR, output='sos'), x, axis=0)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x, axis=0)


def place(bus, start, sig, gain=1.0, pan=0.0, rev=0.0):
    """Mix a mono or stereo signal into a bus at time `start` (s)."""
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l, sig * r], axis=1) * np.sqrt(2)
    i = int(start * SR)
    if i >= N:
        return
    j = min(N, i + len(sig))
    if i < 0:
        sig, i = sig[-i:], 0
    seg = sig[: j - i] * gain
    bus[i:j] += seg
    if rev:
        send[i:j] += seg * rev


def env(n, a, d, curve=4.0):
    """Attack (s) then exponential-ish decay over the rest."""
    x = np.ones(n)
    na = max(1, int(a * SR))
    x[:na] = np.linspace(0, 1, na) ** 1.5
    rest = n - na
    if rest > 0:
        x[na:] = np.exp(-curve * np.linspace(0, 1, rest) * (len(x) / SR) / max(d, 1e-3))
    return x


def note(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# ---------------- sound effects ----------------
def pop(freq=520, dur=0.22):
    t = tt(int(dur * SR))
    f = freq * (1 + 0.8 * np.exp(-t * 60))
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 22)
    click = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 400) * 0.25
    return body + click


def blip(f1, f2, dur=0.32):
    """Two-tone notification ping."""
    t = tt(int(dur * SR))
    half = len(t) // 3
    s = np.where(np.arange(len(t)) < half, np.sin(2 * np.pi * f1 * t), np.sin(2 * np.pi * f2 * t))
    s += 0.3 * np.where(np.arange(len(t)) < half, np.sin(4 * np.pi * f1 * t), np.sin(4 * np.pi * f2 * t))
    e = np.minimum(1, t * 400) * np.exp(-t * 9)
    return s * e * 0.7


def whoosh(dur, f0, f1, peak=0.6):
    """Band-passed noise sweeping from f0 to f1 (Hz); loudest at `peak` (fraction)."""
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    bands = [180, 350, 700, 1400, 2800, 5600, 9000]
    centre = np.exp(np.log(f0) + (np.log(f1) - np.log(f0)) * t)
    out = np.zeros(n)
    for c in bands:
        w = np.exp(-((np.log(centre) - np.log(c)) ** 2) / 0.35)
        out += bp(noise, c / 1.5, min(c * 1.5, SR / 2 - 100)) * w
    shape = np.where(t < peak, (t / peak) ** 2, ((1 - t) / (1 - peak)) ** 1.6)
    return out * shape * 0.9


def riser(dur, f0=200, f1=1800):
    n = int(dur * SR)
    t = tt(n)
    x = np.linspace(0, 1, n)
    f = f0 * (f1 / f0) ** x
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    noise = hp(rng.standard_normal(n), 1500) * 0.35
    return (tone + noise) * x ** 2.6


def impact(size=1.0):
    n = int(2.2 * SR)
    t = tt(n)
    f = 45 + 95 * np.exp(-t * 18)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (3.2 / size))
    thump = lp(rng.standard_normal(n), 900) * np.exp(-t * 30) * 0.8
    crack = hp(rng.standard_normal(n), 2500) * np.exp(-t * 60) * 0.25
    return (sub * 1.1 + thump + crack) * size


def shimmer(midis, dur=3.0, spread=0.06):
    n = int(dur * SR)
    t = tt(n)
    out = np.zeros(n)
    for k, m in enumerate(midis):
        d = int(k * spread * SR)
        f = note(m)
        s = (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 1.6)
        s *= 1 + 0.15 * np.sin(2 * np.pi * 5.5 * t)
        out[d:] += s[: n - d]
    return out / len(midis)


def tick(freq=2400):
    t = tt(int(0.06 * SR))
    return np.sin(2 * np.pi * freq * t) * np.exp(-t * 90) * 0.6


def snap():
    n = int(0.25 * SR)
    t = tt(n)
    x = hp(rng.standard_normal(n), 1200) * np.exp(-t * 35)
    crushed = np.round(x * 6) / 6  # light bit-crush for a "glitch"
    gate = (np.sin(2 * np.pi * 38 * t) > -0.2).astype(float)
    return crushed * gate * 0.8


# ---------------- music ----------------
def pad(midis, start, end, gain, cutoff=1400, attack=0.8, release=1.0):
    n = int((end - start + release) * SR)
    t = tt(n)
    sig = np.zeros((n, 2))
    for m in midis:
        f = note(m)
        for det, ch in ((-0.11, 0), (0.0, None), (0.12, 1)):
            ff = f * 2 ** (det / 12)
            v = sum(np.sin(2 * np.pi * k * ff * t + rng.uniform(0, 6)) / k for k in range(1, 9))
            if ch is None:
                sig += v[:, None] * 0.5
            else:
                sig[:, ch] += v
    sig = lp(sig, cutoff, 2)
    hold = int((end - start) * SR)
    e = np.ones(n)
    na = int(attack * SR)
    e[:na] = np.linspace(0, 1, na) ** 2
    e[hold:] = np.linspace(1, 0, n - hold) ** 2
    sig *= e[:, None] / (len(midis) * 2.5)
    place(music, start, sig, gain, rev=0.5)


def kick(gain=1.0):
    t = tt(int(0.45 * SR))
    f = 46 + 110 * np.exp(-t * 32)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * gain


def hat():
    t = tt(int(0.07 * SR))
    return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 70) * 0.35


def clap():
    t = tt(int(0.25 * SR))
    x = bp(rng.standard_normal(len(t)), 900, 3500)
    e = np.exp(-t * 28) + 0.6 * np.exp(-np.maximum(t - 0.012, 0) * 40) * (t > 0.012)
    return x * e * 0.45


def bass(midi, dur):
    t = tt(int(dur * SR))
    f = note(midi)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return lp(s * np.minimum(1, t * 200) * np.exp(-t * 3.2), 600) * 0.55


def build():
    # Act 1 — the problem: dark A minor bed, heartbeat pulse building
    pad([45, 52, 60, 64], 0.0, 6.3, 0.55, cutoff=900, attack=1.2)        # Am
    pad([41, 48, 57, 64], 6.3, 8.9, 0.6, cutoff=1100, attack=0.4, release=0.7)  # Fmaj7: unresolved
    b = GRID0 - 23 * BEAT
    while b < 8.85:
        if b > 3.2:
            lvl = 0.35 + 0.5 * (b - 3.2) / 5.6
            place(music, b, lp(kick(lvl), 300))
        b += BEAT

    # Act 2 — the reveal: silence, riser, then C major lift
    pad([36, 48, 55, 64, 74], 9.78, 12.1, 0.75, cutoff=2400, attack=0.05, release=0.6)  # Cadd9
    # Act 3 — pillars: F(add9) · G · Am7 · F, full groove
    chords = [([41, 53, 60, 67, 69], 41), ([43, 55, 62, 67, 71], 43), ([45, 57, 60, 67, 72], 45), ([41, 53, 60, 65, 69], 41)]
    for k, (ch, root) in enumerate(chords):
        s = GRID0 + k * 4 * BEAT
        pad(ch, s, s + 4 * BEAT, 0.6, cutoff=2600, attack=0.05, release=0.35)
        for q in range(4):
            bt = s + q * BEAT
            place(music, bt, kick(0.9))
            place(music, bt + BEAT / 2, hat(), pan=0.3)
            place(music, bt + BEAT * 0.75, hat() * 0.5, pan=-0.3)
            if q in (1, 3):
                place(music, bt, clap(), rev=0.25)
            place(music, bt, bass(root - 12 if q % 2 == 0 else root, BEAT * 0.95))
    # Act 4 — end card: resolve to C, let it ring
    end = GRID0 + 16 * BEAT  # 20.3
    pad([36, 48, 55, 62, 64, 71], end, 23.2, 0.7, cutoff=2800, attack=0.05, release=0.8)
    place(music, end, kick(1.0))
    place(music, end, bass(36, 2.5))

    # ---------- SFX cues ----------
    for i in range(4):                                   # opening lines
        place(sfx, 0.25 + i * BEAT + 0.04, pop(420 + 70 * i), 0.5, pan=-0.2 + 0.13 * i, rev=0.25)
    place(sfx, 2.3, shimmer([69, 76], 1.6), 0.18, rev=0.4)   # "All in different places"
    place(sfx, 2.95, whoosh(0.55, 4000, 600, 0.5), 0.35)     # scene out
    place(sfx, 3.25, whoosh(0.6, 500, 2500, 0.7), 0.25)      # headline in
    for i in range(4):                                   # notification cards (a little "off")
        place(sfx, 3.7 + i * 0.22 + 0.13, blip(988 - 40 * i, 740 - 50 * i), 0.42, pan=-0.3 + 0.2 * i, rev=0.3)
    place(sfx, 5.65, whoosh(0.9, 3000, 250, 0.35), 0.55)     # cards fall away
    place(sfx, 6.25, whoosh(0.6, 400, 2000, 0.7), 0.25)      # scene 3 in
    place(sfx, 6.9, impact(0.45), 0.35, rev=0.3)             # "you lose track."
    place(sfx, 6.6, riser(1.15, 260, 900), 0.3)              # line drawing
    place(sfx, 7.76, snap(), 0.55, rev=0.35)                 # the line breaks
    for k, tk in enumerate((7.95, 8.08, 8.2)):               # dotted fragments
        place(sfx, tk, tick(2200 - 200 * k), 0.35 * (1 - 0.25 * k), pan=0.4)
    place(sfx, 8.45, riser(1.33, 150, 2600), 0.6)            # build into the logo
    place(sfx, 9.4, impact(0.35), 0.45, pan=-0.3)            # logo piece 1
    place(sfx, 9.58, impact(0.35), 0.45, pan=0.3)            # logo piece 2
    place(sfx, 9.78, impact(1.0), 0.9, rev=0.45)             # logo lands
    place(sfx, 9.78, shimmer([72, 76, 79, 86], 3.5), 0.3, rev=0.6)
    place(sfx, 10.48, shimmer([84, 88], 1.6), 0.15, rev=0.5)  # tagline
    place(sfx, 11.65, whoosh(0.55, 500, 6000, 0.85), 0.35)   # into pillars
    for k in range(4):                                   # poster swipes
        place(sfx, GRID0 + k * 4 * BEAT - 0.08, whoosh(0.7, 5000, 700, 0.3), 0.32, pan=0.35)
    place(sfx, 20.1, whoosh(1.1, 300, 4000, 0.55), 0.4)      # orange swoosh
    place(sfx, 20.3, impact(0.6), 0.5, rev=0.5)
    place(sfx, 20.3, shimmer([72, 76, 79, 83, 86], 3.5, 0.09), 0.3, rev=0.6)
    for i in range(6):                                   # end-card elements arriving
        place(sfx, 20.3 + i * 0.18 + 0.05, tick(1600 + 120 * i), 0.18, pan=-0.2 + 0.08 * i)


def reverb(x, seconds=2.4):
    n = int(seconds * SR)
    t = tt(n)
    ir = np.stack([rng.standard_normal(n), rng.standard_normal(n)], axis=1) * np.exp(-t * 3.0)[:, None]
    ir = lp(ir, 5000)
    ir /= np.sqrt((ir ** 2).sum(axis=0))
    wet = np.stack([fftconvolve(x[:, c], ir[:, c])[: len(x)] for c in range(2)], axis=1)
    return wet


if __name__ == '__main__':
    build()
    mix = music * 0.9 + sfx + reverb(send) * 0.55
    mix = hp(mix, 28)                                    # clear sub-rumble
    fade = int(1.2 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 1.5
    mix /= np.max(np.abs(mix)) / 0.89
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)               # gentle glue / soft clip
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, 'kylot-teaser-audio.wav')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype('<i2').tobytes())
    print('✓', path)
