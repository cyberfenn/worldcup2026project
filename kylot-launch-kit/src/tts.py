"""Generate the launch-film narration with Kokoro (open-source TTS, Apache-2.0).

Needs: pip install kokoro-onnx soundfile, plus kokoro-v1.0.onnx and voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0), placed in KOKORO_DIR.

Usage: KOKORO_DIR=/path/to/models VOICE=af_heart python3 kylot-launch-kit/src/tts.py
Writes video/vo/00.wav … 10.wav; then run launch_sound.py and re-render.
Prefer your own voice? Record each line from video/vo/lines.json with the same file names instead.
"""
import json
import os

import soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__))
VODIR = os.path.join(HERE, '..', 'video', 'vo')
MD = os.environ.get('KOKORO_DIR', '.')
VOICE = os.environ.get('VOICE', 'af_heart')    # warm female; 'am_michael' / 'bm_george' for male
SPEED = float(os.environ.get('SPEED', '1.0'))

k = Kokoro(os.path.join(MD, 'kokoro-v1.0.onnx'), os.path.join(MD, 'voices-v1.0.bin'))
for item in json.load(open(os.path.join(VODIR, 'lines.json'))):
    audio, sr = k.create(item['text'], voice=VOICE, speed=SPEED, lang='en-us')
    sf.write(os.path.join(VODIR, item['file']), audio, sr, subtype='PCM_16')
    print(f"✓ {item['file']}  {len(audio) / sr:.2f}s  {item['text']}")
