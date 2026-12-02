// Renders a page (default src/video.html; PAGE=launch.html NAME=kylot-launch) frame by frame and encodes an MP4 with ffmpeg.
// Usage: node kylot-launch-kit/src/video.js [fps] [--stills]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');

const FPS = Number(process.argv[2]) || 30;
const STILLS = process.argv.includes('--stills');
const OUT = path.join(__dirname, '..', 'video');
const NAME = process.env.NAME || 'kylot-teaser';

(async () => {
  require('fs').mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, process.env.PAGE || 'video.html') + (process.env.HASH || ''), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const dur = await page.evaluate(() => window.DURATION);

  if (STILLS) {
    for (const t of (process.env.STILLS || '1.5,2.8,4.8,7.9,9.6,11,13.2,17.3,22.5').split(',').map(Number)) {
      await page.evaluate((t) => window.render(t), t);
      await page.screenshot({ path: path.join(OUT, `still-${NAME}-${t}.png`) });
    }
    await browser.close();
    return;
  }

  const file = path.join(OUT, NAME + '-1080x1920.mp4');
  const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', file],
    { stdio: ['pipe', 'ignore', 'inherit'] });
  const total = Math.round(dur * FPS);
  for (let f = 0; f < total; f++) {
    await page.evaluate((t) => window.render(t), f / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (f % 90 === 0) console.log(`frame ${f}/${total}`);
  }
  ff.stdin.end();
  await new Promise((r) => ff.on('close', r));
  await browser.close();
  console.log('✓', file);

  // Add the sound track (from src/sound.py), loudness-normalised for social (-14 LUFS, -1 dBTP)
  const wav = path.join(OUT, NAME + '-audio.wav');
  if (require('fs').existsSync(wav)) {
    const withSound = path.join(OUT, NAME + '-1080x1920-sound.mp4');
    const mux = spawn('ffmpeg', ['-y', '-i', file, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
      '-af', 'loudnorm=I=-14:TP=-1:LRA=9', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', withSound],
      { stdio: ['ignore', 'ignore', 'inherit'] });
    await new Promise((r) => mux.on('close', r));
    console.log('✓', withSound);
  }
})();
