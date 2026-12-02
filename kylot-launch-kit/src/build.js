// Renders the Kylot social launch kit to PNG at exact platform sizes.
// Usage: node kylot-launch-kit/src/build.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, '..', 'social');

// ---------- Brand ----------
const LOGO = (size, id = 'k') => `
<svg width="${size}" height="${size * 670 / 740}" viewBox="60 55 740 670" xmlns="http://www.w3.org/2000/svg" aria-label="Kylot">
  <defs>
    <linearGradient id="${id}a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5CCFCB"/><stop offset="1" stop-color="#1E4A52"/></linearGradient>
    <linearGradient id="${id}b" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#62D3CE"/><stop offset=".55" stop-color="#3E9CA0"/><stop offset="1" stop-color="#1D4650"/></linearGradient>
    <linearGradient id="${id}c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C6561F"/><stop offset="1" stop-color="#EE7E31"/></linearGradient>
  </defs>
  <path fill="url(#${id}a)" d="M72 510 V135 Q72 65 145 65 H278 Q297 65 297 85 V290 Z"/>
  <path fill="url(#${id}b)" d="M72 552 L566 68 H775 L128 714 H98 Q72 714 72 688 Z"/>
  <path fill="url(#${id}c)" d="M383 552 Q374 542 384 531 L478 425 Q492 410 506 424 L790 708 H568 Q556 708 546 698 Z"/>
</svg>`;

const ICON = {
  goals: '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
  fitness: '<path d="M14.4 14.4 9.6 9.6"/><path d="M18.657 21.485a2 2 0 1 1-2.829-2.828l-1.767 1.768a2 2 0 1 1-2.829-2.829l6.364-6.364a2 2 0 1 1 2.829 2.829l-1.768 1.767a2 2 0 1 1 2.828 2.829z"/><path d="m21.5 21.5-1.4-1.4"/><path d="M3.9 3.9 2.5 2.5"/><path d="M6.404 12.768a2 2 0 1 1-2.829-2.829l1.768-1.767a2 2 0 1 1-2.828-2.829l2.828-2.828a2 2 0 1 1 2.829 2.828l1.767-1.768a2 2 0 1 1 2.829 2.829z"/>',
  nutrition: '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
  finance: '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
  bell: '<path d="M10.268 21a2 2 0 0 0 3.464 0"/><path d="M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"/>',
  arrow: '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
  bookmark: '<path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z"/>',
  send: '<path d="M14.536 21.686a.5.5 0 0 0 .937-.024l6.5-19a.496.496 0 0 0-.635-.635l-19 6.5a.5.5 0 0 0-.024.937l7.93 3.18a2 2 0 0 1 1.112 1.11z"/><path d="m21.854 2.147-10.94 10.939"/>',
};
const icon = (name, size, color = 'currentColor', sw = 1.9) =>
  `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="${color}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">${ICON[name]}</svg>`;

const PILLARS = [
  { key: 'goals', name: 'Goals', line: 'Turn goals into daily action.' },
  { key: 'fitness', name: 'Fitness', line: 'Home or gym workouts, built around you.' },
  { key: 'nutrition', name: 'Nutrition', line: 'Log meals. Track calories and macros.' },
  { key: 'finance', name: 'Finance', line: 'Every account. Every dollar. One view.' },
];

const GRAIN = `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;

const CSS = `
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#0A0F14;--deep:#0F3D3E;--teal:#2E6F73;--mist:#7FB3B8;--sand:#EADCC8;--ember:#C6601F;--flame:#F2873A;--aqua:#5CCFCB;--text:#F5F1EA}
html,body{background:var(--ink)}
body{font-family:'Poppins',sans-serif;color:var(--text);-webkit-font-smoothing:antialiased}
.frame{position:relative;overflow:hidden;
  background:
   radial-gradient(55% 40% at 88% 6%, rgba(92,207,203,.30), transparent 70%),
   radial-gradient(60% 45% at 100% 0%, rgba(46,111,115,.55), transparent 75%),
   radial-gradient(55% 38% at -5% 105%, rgba(198,96,31,.38), transparent 72%),
   linear-gradient(165deg,#10403F 0%,#0C2A30 42%,#0A0F14 100%);}
.frame::after{content:"";position:absolute;inset:0;background-image:${GRAIN};opacity:.07;mix-blend-mode:overlay;pointer-events:none;z-index:50}
.abs{position:absolute}
.kicker{font-family:'Inter',sans-serif;font-weight:600;text-transform:uppercase;letter-spacing:.22em;color:var(--mist)}
.h{font-weight:700;letter-spacing:-.035em;line-height:1.02}
.hot{background:linear-gradient(100deg,#F79A4E 0%,#EE7A2C 45%,#C6601F 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.aqua{color:var(--aqua)}
.sub{font-family:'Inter',sans-serif;font-weight:400;color:rgba(234,220,200,.82);line-height:1.45}
.lockup{display:flex;align-items:center;gap:.32em;font-weight:700;letter-spacing:-.03em}
.lockup svg{display:block}
.rule{height:6px;width:120px;border-radius:6px;background:linear-gradient(90deg,#EE7A2C,#C6601F)}
.pill{display:inline-flex;align-items:center;gap:14px;border-radius:999px;font-family:'Inter';font-weight:600}
.dot{width:14px;height:14px;border-radius:50%;background:var(--flame);box-shadow:0 0 0 6px rgba(242,135,58,.18),0 0 24px rgba(242,135,58,.8)}
.glass{background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.03));border:1.5px solid rgba(127,179,184,.22);backdrop-filter:blur(10px);box-shadow:0 30px 60px -20px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.08)}
.tile{display:grid;place-items:center;border-radius:28%;background:linear-gradient(150deg,#1B5A5C,#0F3D3E);border:1.5px solid rgba(92,207,203,.35);box-shadow:0 0 30px rgba(92,207,203,.18), inset 0 1px 0 rgba(255,255,255,.1);color:var(--aqua)}
.glow{filter:drop-shadow(0 0 60px rgba(92,207,203,.35)) drop-shadow(0 0 120px rgba(238,122,44,.18))}
`;

// Orange swoosh motif (echoes the feature posters)
const SWOOSH = (w, h, opacity = 1) => `
<svg class="abs" style="right:0;bottom:0;opacity:${opacity}" width="${w}" height="${h}" viewBox="0 0 1000 1000" preserveAspectRatio="none">
  <defs><linearGradient id="sw" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#C6601F"/><stop offset="1" stop-color="#F2873A"/></linearGradient>
  <filter id="swb"><feGaussianBlur stdDeviation="18"/></filter></defs>
  <path d="M1000 260 C 760 520, 520 760, 180 1000 L 520 1000 C 760 820, 900 640, 1000 520 Z" fill="url(#sw)" opacity=".35" filter="url(#swb)"/>
  <path d="M1000 300 C 770 540, 540 770, 240 1000 L 470 1000 C 730 800, 890 620, 1000 470 Z" fill="url(#sw)"/>
</svg>`;

const lockup = (size, sub = '') =>
  `<div class="lockup" style="font-size:${size}px">${LOGO(size * 1.05, 'lk' + Math.round(size))}<span>Kylot${sub ? `<span style="font-weight:300;color:var(--aqua)"> ${sub}</span>` : ''}</span></div>`;

const page = (w, h, body) => `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Inter:wght@400;500;600;700&display=block" rel="stylesheet">
<style>${CSS} body,.frame{width:${w}px;height:${h}px}</style></head>
<body><div class="frame">${body}</div></body></html>`;

// ---------- Carousel chrome ----------
const carChrome = (n, total = 5, swipe = true) => `
  <div class="abs" style="left:88px;top:80px">${lockup(44)}</div>
  <div class="abs kicker" style="right:88px;top:94px;font-size:24px;color:rgba(234,220,200,.55)">${String(n).padStart(2, '0')} / ${String(total).padStart(2, '0')}</div>
  <div class="abs" style="left:88px;bottom:84px;display:flex;gap:12px">
    ${Array.from({ length: total }, (_, i) => `<div style="height:8px;border-radius:8px;width:${i + 1 === n ? 56 : 16}px;background:${i + 1 === n ? 'var(--flame)' : 'rgba(127,179,184,.35)'}"></div>`).join('')}
  </div>
  ${swipe ? `<div class="abs kicker" style="right:88px;bottom:72px;font-size:24px;display:flex;align-items:center;gap:14px;color:var(--sand)">Swipe ${icon('arrow', 34, '#F2873A', 2.2)}</div>` : ''}`;

// ---------- Assets ----------
const assets = [];
const add = (file, w, h, body) => assets.push({ file, w, h, html: page(w, h, body) });

// 1. Teaser post
add('01-teaser-post-1080x1350.png', 1080, 1350, `
  ${SWOOSH(560, 720)}
  <div class="abs glow" style="right:-150px;top:330px;opacity:.13">${LOGO(820, 'bg1')}</div>
  <div class="abs" style="left:96px;top:96px">${lockup(54)}</div>
  <div class="abs" style="left:96px;top:300px;width:900px">
    <div class="kicker" style="font-size:26px;margin-bottom:34px">Something new is coming</div>
    <div class="h" style="font-size:120px">Your whole life.<br><span class="hot">One app.</span></div>
    <div class="rule" style="margin:52px 0 40px"></div>
    <div class="sub" style="font-size:40px;width:780px">Goals, fitness, nutrition and money.<br>Finally in one place.</div>
  </div>
  <div class="abs" style="left:96px;top:830px;display:flex;gap:18px">
    ${PILLARS.map(p => `<div class="tile" style="width:96px;height:96px">${icon(p.key, 44)}</div>`).join('')}
  </div>
  <div class="abs" style="left:96px;right:96px;bottom:92px;display:flex;justify-content:space-between;align-items:center">
    <div class="pill glass" style="padding:22px 34px;font-size:30px"><span class="dot"></span>Launching early 2027</div>
    <div class="kicker" style="font-size:24px;color:var(--text);letter-spacing:.16em">Follow for launch day</div>
  </div>`);

// 2. Carousel
const notes = [
  { k: 'goals', t: 'Goals app', s: 'Last opened 3 weeks ago', r: -3, x: 0 },
  { k: 'fitness', t: 'Workout app', s: 'Streak lost · 12 days', r: 2, x: 70 },
  { k: 'nutrition', t: 'Calorie counter', s: 'Nothing logged today', r: -2, x: 20 },
  { k: 'finance', t: 'Budget spreadsheet', s: 'Last updated: August', r: 3, x: 50 },
];
add('02-carousel-1-hook-1080x1350.png', 1080, 1350, `
  ${carChrome(1)}
  <div class="abs" style="left:88px;top:220px;width:920px">
    <div class="kicker" style="font-size:26px;margin-bottom:28px">Be honest</div>
    <div class="h" style="font-size:104px">How many apps does it take to <span class="hot">run your life?</span></div>
  </div>
  <div class="abs" style="left:88px;top:640px;width:900px;display:flex;flex-direction:column;gap:16px">
    ${notes.map(n => `<div class="glass" style="margin-left:${n.x}px;width:720px;border-radius:30px;padding:24px 30px;display:flex;align-items:center;gap:26px;transform:rotate(${n.r}deg)">
      <div class="tile" style="width:76px;height:76px;flex:none">${icon(n.k, 36)}</div>
      <div style="flex:1"><div style="font-weight:600;font-size:32px">${n.t}</div><div class="sub" style="font-size:25px;color:rgba(234,220,200,.6)">${n.s}</div></div>
      <div style="width:14px;height:14px;border-radius:50%;background:#E5533D;box-shadow:0 0 16px #E5533D"></div>
    </div>`).join('')}
  </div>`);

add('03-carousel-2-problem-1080x1350.png', 1080, 1350, `
  ${carChrome(2)}
  <svg class="abs" style="left:0;top:760px" width="1080" height="360" viewBox="0 0 1080 360" fill="none">
    <defs><linearGradient id="tr" x1="0" x2="1"><stop offset="0" stop-color="#5CCFCB"/><stop offset="1" stop-color="#2E6F73"/></linearGradient></defs>
    <path d="M-20 300 C 160 300, 220 120, 420 120 S 600 230, 640 200" stroke="url(#tr)" stroke-width="10" stroke-linecap="round"/>
    <path d="M720 150 C 800 100, 860 260, 940 220" stroke="#2E6F73" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 26" opacity=".8"/>
    <path d="M990 200 L1100 160" stroke="#2E6F73" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 30" opacity=".35"/>
    <circle cx="640" cy="200" r="16" fill="#F2873A"/><circle cx="640" cy="200" r="38" stroke="#F2873A" stroke-width="3" opacity=".45"/>
  </svg>
  <div class="abs" style="left:88px;top:240px;width:900px">
    <div class="kicker" style="font-size:26px;margin-bottom:28px">The problem</div>
    <div class="h" style="font-size:112px">Somewhere in between, <span class="hot">you lose track.</span></div>
    <div class="sub" style="font-size:38px;margin-top:44px;width:820px">The streak breaks. The budget drifts. The goal you set in January goes quiet.</div>
  </div>`);

add('04-carousel-3-reveal-1080x1350.png', 1080, 1350, `
  ${carChrome(3)}
  <div class="abs" style="left:0;right:0;top:300px;display:flex;flex-direction:column;align-items:center;text-align:center">
    <div style="position:relative">
      <div class="abs" style="inset:-140px;border-radius:50%;background:radial-gradient(circle,rgba(92,207,203,.28),transparent 65%)"></div>
      <div class="glow" style="position:relative">${LOGO(330, 'rv')}</div>
    </div>
    <div class="h" style="font-size:150px;margin-top:70px">Meet Kylot.</div>
    <div class="h hot" style="font-size:62px;margin-top:18px;letter-spacing:-.02em">Keep your life on track.</div>
    <div class="sub" style="font-size:36px;margin-top:40px;width:760px">Your goals, fitness, nutrition and money, together in one app.</div>
  </div>`);

add('05-carousel-4-features-1080x1350.png', 1080, 1350, `
  ${carChrome(4)}
  <div class="abs" style="left:88px;top:210px;width:920px">
    <div class="kicker" style="font-size:26px;margin-bottom:26px">Everything that matters</div>
    <div class="h" style="font-size:96px">Four parts of life.<br><span class="hot">One place.</span></div>
  </div>
  <div class="abs" style="left:88px;right:88px;top:600px;display:grid;grid-template-columns:1fr 1fr;gap:28px">
    ${PILLARS.map(p => `<div class="glass" style="border-radius:36px;padding:40px 38px;height:300px;display:flex;flex-direction:column">
      <div class="tile" style="width:92px;height:92px">${icon(p.key, 44)}</div>
      <div style="font-weight:700;font-size:44px;margin-top:auto;letter-spacing:-.02em">${p.name}</div>
      <div class="sub" style="font-size:26px;margin-top:6px">${p.line}</div>
    </div>`).join('')}
  </div>`);

add('06-carousel-5-follow-1080x1350.png', 1080, 1350, `
  ${SWOOSH(700, 820)}
  ${carChrome(5, 5, false)}
  <div class="abs" style="left:88px;top:250px;width:920px">
    <div class="pill glass" style="padding:20px 32px;font-size:28px"><span class="dot"></span>Launching early 2027</div>
    <div class="h" style="font-size:130px;margin-top:56px">Be first<br><span class="hot">on track.</span></div>
    <div class="sub" style="font-size:38px;margin-top:44px;width:780px">Follow Kylot for launch day, early access and first looks inside the app.</div>
  </div>
  <div class="abs" style="left:88px;top:900px;display:flex;flex-direction:column;gap:30px">
    ${[['bell', 'Turn on post notifications'], ['bookmark', 'Save this for January'], ['send', 'Send it to someone who needs it']].map(([i, t]) => `
      <div style="display:flex;align-items:center;gap:24px;font-family:Inter;font-weight:500;font-size:32px">${icon(i, 40, '#5CCFCB', 2)}${t}</div>`).join('')}
  </div>`);

// 3. Stories (safe zone: keep content between y≈250 and y≈1580)
add('07-story-1-teaser-1080x1920.png', 1080, 1920, `
  ${SWOOSH(800, 1000, .9)}
  <div class="abs" style="left:0;right:0;top:330px;display:flex;flex-direction:column;align-items:center;text-align:center">
    <div class="kicker" style="font-size:28px">Something's coming</div>
    <div style="position:relative;margin-top:110px">
      <div class="abs" style="inset:-170px;border-radius:50%;background:radial-gradient(circle,rgba(92,207,203,.3),transparent 65%)"></div>
      <div class="glow" style="position:relative">${LOGO(380, 'st1')}</div>
    </div>
    <div class="h" style="font-size:118px;margin-top:130px">Your life,<br><span class="hot">back on track.</span></div>
    <div class="pill glass" style="padding:22px 36px;font-size:30px;margin-top:80px"><span class="dot"></span>Kylot · Early 2027</div>
  </div>`);

add('08-story-2-poll-1080x1920.png', 1080, 1920, `
  <div class="abs" style="left:96px;top:280px">${lockup(48)}</div>
  <div class="abs" style="left:96px;top:450px;width:900px">
    <div class="kicker" style="font-size:28px;margin-bottom:30px">Real talk</div>
    <div class="h" style="font-size:124px">What do you <span class="hot">fall off</span> first?</div>
  </div>
  <!-- Leave y≈930–1330 clear for the Instagram poll/quiz sticker -->
  <div class="abs" style="left:96px;right:96px;top:1380px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px">
    ${PILLARS.map(p => `<div style="display:flex;flex-direction:column;align-items:center;gap:16px"><div class="tile" style="width:110px;height:110px">${icon(p.key, 50)}</div><div style="font-family:Inter;font-weight:600;font-size:26px;color:var(--sand)">${p.name}</div></div>`).join('')}
  </div>
  <div class="abs sub" style="left:0;right:0;top:1600px;text-align:center;font-size:28px;color:rgba(234,220,200,.6)">We're building Kylot for all four.</div>`);

add('09-story-3-countdown-1080x1920.png', 1080, 1920, `
  ${SWOOSH(760, 900, .8)}
  <div class="abs" style="left:96px;top:280px">${lockup(48)}</div>
  <div class="abs" style="left:96px;top:450px;width:900px">
    <div class="kicker" style="font-size:28px;margin-bottom:30px">Early 2027</div>
    <div class="h" style="font-size:136px">Launch is<br><span class="hot">close.</span></div>
    <div class="sub" style="font-size:40px;margin-top:40px;width:800px">Tap the reminder below so you're first in.</div>
  </div>
  <!-- Leave y≈1050–1450 clear for the Instagram countdown sticker -->
  <div class="abs kicker" style="left:0;right:0;top:1520px;text-align:center;font-size:26px;color:var(--sand)">Goals · Fitness · Nutrition · Finance</div>`);

// 4. Profile picture
add('10-profile-picture-1080x1080.png', 1080, 1080, `
  <div class="abs" style="inset:0;display:grid;place-items:center">
    <div class="abs" style="width:860px;height:860px;border-radius:50%;background:radial-gradient(circle,rgba(92,207,203,.22),transparent 65%)"></div>
    <div class="glow" style="position:relative;transform:translateX(6px)">${LOGO(560, 'pp')}</div>
  </div>`);

// 5. Banners (profile photo overlaps bottom-left, so content sits right)
const banner = (w, h, s) => `
  <svg class="abs" style="left:0;top:0" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">
    <defs><linearGradient id="bs" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#C6601F"/><stop offset="1" stop-color="#F2873A"/></linearGradient></defs>
    <path d="M${w * 0.28} 0 C ${w * 0.36} ${h * 0.4}, ${w * 0.40} ${h * 0.7}, ${w * 0.47} ${h} L ${w * 0.43} ${h} C ${w * 0.37} ${h * 0.7}, ${w * 0.33} ${h * 0.4}, ${w * 0.25} 0 Z" fill="url(#bs)" opacity=".9"/>
  </svg>
  <div class="abs glow" style="left:${w * 0.03}px;top:${h * -0.1}px;opacity:.12">${LOGO(h * 1.25, 'bg' + w)}</div>
  <div class="abs" style="right:${s * 80}px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right">
    ${lockup(64 * s)}
    <div class="h" style="font-size:${66 * s}px;margin-top:${18 * s}px">Keep your life <span class="hot">on track.</span></div>
    <div class="kicker" style="font-size:${20 * s}px;margin-top:${22 * s}px;display:flex;gap:${18 * s}px;align-items:center">Goals · Fitness · Nutrition · Finance<span class="pill glass" style="padding:${10 * s}px ${20 * s}px;font-size:${20 * s}px;letter-spacing:.1em;color:var(--text);gap:${10 * s}px"><span class="dot" style="width:${10 * s}px;height:${10 * s}px"></span>Early 2027</span></div>
  </div>`;
add('11-x-header-1500x500.png', 1500, 500, banner(1500, 500, 1));
add('12-linkedin-banner-1584x396.png', 1584, 396, banner(1584, 396, 0.82));

// ---------- Render ----------
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const only = process.argv[2];
  for (const a of assets) {
    if (only && !a.file.includes(only)) continue;
    const page = await browser.newPage({ viewport: { width: a.w, height: a.h }, deviceScaleFactor: 1 });
    await page.setContent(a.html, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(OUT, a.file) });
    await page.close();
    console.log('✓', a.file);
  }
  await browser.close();
})();
