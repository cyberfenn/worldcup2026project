#!/usr/bin/env bash
# Turns the Higgsfield clips (video/higgsfield/h1..h5.mp4) into 30 fps 1080x1920 JPEG frames
# for src/coming.html, and writes src/coming-frames.js with each clip's frame count.
set -euo pipefail
cd "$(dirname "$0")/.."
echo -n "window.FRAMES = {" > src/coming-frames.js
for c in h1 h2 h3 h4 h5; do
  mkdir -p video/.cache/$c
  rm -f video/.cache/$c/*.jpg
  ffmpeg -v error -y -i video/higgsfield/$c.mp4 \
    -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920" \
    -q:v 2 video/.cache/$c/%04d.jpg
  n=$(ls video/.cache/$c | wc -l)
  echo -n " $c: $n," >> src/coming-frames.js
done
echo " };" >> src/coming-frames.js
cat src/coming-frames.js
