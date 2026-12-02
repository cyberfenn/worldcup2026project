"""Builds src/launch-founder.html from src/launch.html.

The founder version swaps the rebuilt demo screens for the real app screen recording,
and takes its timing from the narration (src/timeline-real.js, written by voice.py).
Usage: python3 kylot-launch-kit/src/make_founder_page.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, 'launch.html')).read()


def sub(old, new):
    global s
    assert old in s, f'not found: {old[:70]}'
    s = s.replace(old, new)


# timeline from the narration
sub('<script>\n// ================= timeline', '<script src="timeline-real.js"></script>\n<script>\n// ================= timeline')
sub("const T = { s2: 3.6, logo: 8.4, hit: 9.05, phone: 11.1, goals: 15.2, fitness: 21.35, nutrition: 27.5, finance: 33.65, montage: 39.8, end: 43.9, total: 51.0 };",
    "const T = window.TL;\nconst TD = Math.min(1, (T.hit - T.lose) * 0.45); // line draw time before it breaks")

# real footage layers in the phone (light app theme, dark status bar)
sub('.num{font-variant-numeric:tabular-nums}',
    '.num{font-variant-numeric:tabular-nums}\n#screen{background:#F2F0ED}.status{color:#14262A}.status svg rect{fill:#14262A}#screens,#nav{display:none}\n'
    '.rec{position:absolute;left:0;top:56px;width:556px;height:1120px;transform-origin:50% 0}\n'
    '#hl{position:absolute;left:17px;top:475px;width:522px;height:142px;border-radius:24px;border:4px solid #E7782E;box-shadow:0 0 34px rgba(231,120,46,.65);opacity:0;z-index:25}')
sub('<div id="screens"></div>', '<div id="screens"></div><img id="rb" class="rec" alt=""><img id="ra" class="rec" alt=""><div id="hl"></div>')

# opening lines land on the narration's words
sub('const st = .25 + i * BEAT * 1.25, p', 'const st = T.lines[i] - .12, p')
sub('const s1out = eio(seg(t, 3.25, 3.65));', 'const s1out = eio(seg(t, T.s2 - .35, T.s2 + .05));')

# scene 2 keyed to "and still lose track"
sub("win(t, T.s2, 6.0, .45, .3)", "win(t, T.s2, T.lose, .45, .3)")
sub("win(t, 6.0, T.logo, .4, .35), `translateY(${(1 - eo(seg(t, 6.0, 6.5))) * 40}px)`",
    "win(t, T.lose, T.logo, .4, .35), `translateY(${(1 - eo(seg(t, T.lose, T.lose + .5))) * 40}px)`")
sub("const out = eio(seg(t, 5.85 + i * .08, 6.45 + i * .08));", "const out = eio(seg(t, T.lose - .15 + i * .08, T.lose + .45 + i * .08));")
sub("const trk = win(t, 6.2, T.logo, .3, .35);", "const trk = win(t, T.lose + .1, T.logo + .3, .3, .35);")
sub("seg(t, 6.3, 7.3)", "seg(t, T.lose + .1, T.lose + .1 + TD)")
sub("seg(t, 7.45, 7.8)", "seg(t, T.lose + .25 + TD, T.lose + .6 + TD)")
sub("const dp = eback(seg(t, 7.3, 7.6));", "const dp = eback(seg(t, T.lose + .1 + TD, T.lose + .4 + TD));")
sub("const pull = eio(seg(t, T.montage + BEAT * 6.5, T.montage + BEAT * 7.8));", "const pull = eio(seg(t, T.end - 1.3, T.end - .3));")

# replace the demo screen animations with the real recording
a = s.index('  // screens: tab-style slide between them')
b = s.index('  // S10 end card')
s = s[:a] + r"""  // ---- real app footage inside the phone (60 fps frames from the screen recording)
  const RF = (x) => `../video/.cache/rec/${String(Math.min(2065, Math.max(1, Math.round(x * 60) + 1))).padStart(5, '0')}.jpg`;
  const SEGS = [ // [film start, rec start, rec end, speed, nav tab]
    [T.phone, 2.45, 6.9, 1, 0],          // splash -> home
    [T.goals, 11.5, 12.33, .5, 1],       // Goals: next up, habits (app title flips at 12.38)
    [T.goals + 2.7, 9.5, 11.2, 1, 0],    // Home: needs attention
    [T.fitness, 12.85, 14.18, .45, 2],   // stable until title flips at 14.23
    [T.nutrition, 14.5, 16.18, .55, 3],  // title flips at 16.25
    [T.finance, 16.5, 18.3, .6, 4],
    [T.words[0], 11.95, 11.95, 1, 1],    // "Goals."
    [T.words[1], 13.7, 13.7, 1, 2],      // "Fitness."
    [T.words[2], 15.9, 15.9, 1, 3],      // "Nutrition."
    [T.words[3], 17.9, 17.9, 1, 4],      // "Money."
    [T.words[4], 25.0, 27.0, 1, 0],      // "Finally, in one place."
  ];
  const NAVX = [104, 191, 277, 364, 452];
  let ci = 0;
  for (let k = 0; k < SEGS.length; k++) if (t >= SEGS[k][0]) ci = k;
  const cs = SEGS[ci], ps = ci > 0 ? SEGS[ci - 1] : null;
  const fr = (sg, x) => Math.min(sg[2], sg[1] + Math.max(0, x - sg[0]) * sg[3]);
  const fast = cs[0] >= T.montage;
  const sp = ci === 0 ? 1 : eio(seg(t, cs[0], cs[0] + (fast ? .3 : .5)));
  const dir = ps && cs[4] < ps[4] ? -1 : 1;
  const ra = $('#ra'), rb = $('#rb');
  const srcA = RF(fr(cs, t));
  if (ra.getAttribute('src') !== srcA) ra.setAttribute('src', srcA);
  const nextStart = ci + 1 < SEGS.length ? SEGS[ci + 1][0] : T.end;
  ra.style.transform = `translateX(${dir * (1 - sp) * 556}px) scale(${1 + .035 * seg(t, cs[0], nextStart)})`;
  let showB = false;
  if (ps && sp < 1) {
    showB = true;
    const srcB = RF(fr(ps, cs[0]));
    if (rb.getAttribute('src') !== srcB) rb.setAttribute('src', srcB);
    rb.style.opacity = 1 - sp * .6;
    rb.style.transform = `translateX(${-dir * sp * 180}px) scale(1.035)`;
  } else rb.style.opacity = 0;
  // a tap on the tab bar just before each switch
  $('#tap').style.opacity = 0;
  for (let k = 1; k < SEGS.length; k++) {
    if (SEGS[k][4] === SEGS[k - 1][4]) continue;
    const s0 = SEGS[k][0] - (SEGS[k][0] >= T.montage ? .16 : .3);
    const p = seg(t, s0, s0 + .45);
    if (p > 0 && p < 1) {
      const el = $('#tap'); el.style.left = NAVX[SEGS[k][4]] + 'px'; el.style.top = '1100px';
      el.style.opacity = (1 - p) * .9; el.style.transform = `scale(${.5 + p * .9})`;
    }
  }
  // highlight "Needs attention" as the narration says it
  const hl = win(t, T.goals + 3.6, T.fitness - .2, .35, .3);
  $('#hl').style.opacity = hl * (.75 + .25 * Math.sin((t - T.goals) * 6));
  $('#hl').style.transform = `scale(${1 + .05 * (1 - eo(seg(t, T.goals + 3.6, T.goals + 4.0)))})`;
  window.__imgs = [ra].concat(showB ? [rb] : []);

""" + s[b:]

# make render wait for the footage frame to decode before the screenshot
sub("  set($('#swoosh'), sw, `translate(${(1 - sw) * 300}px, ${(1 - sw) * 300}px)`);\n};",
    "  set($('#swoosh'), sw, `translate(${(1 - sw) * 300}px, ${(1 - sw) * 300}px)`);\n"
    "  return Promise.all((window.__imgs || []).filter((i) => i.getAttribute('src')).map((i) => i.decode().catch(() => {})));\n};")

open(os.path.join(HERE, 'launch-founder.html'), 'w').write(s)
print('✓ launch-founder.html')
