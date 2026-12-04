# Kylot launch video: Higgsfield prompt pack

Two parts:
- **Part A:** a brief to paste into Codex, so it can drive the whole job.
- **Part B:** the shot prompts themselves. Codex uses them, or you paste them into Higgsfield's web app one by one.

**Why this approach:** AI video models can't reliably draw real app screens or readable text. They invent gibberish UI. So Higgsfield generates the *cinematic* shots: people, moods, phone-in-hand, logo light. The real Kylot screens, your narration and the end card are added on top in the edit, from files already in this repo.

---

## Part A: brief for Codex

```
You are producing a 45–55 second vertical (9:16, 1080x1920) launch video for Kylot, a
life-management app (goals, fitness, nutrition and finance in one place).
Tagline: "Keep your life on track." Launching early 2027.

Repo: kylot-launch-kit/ (read video/LAUNCH-SCRIPT.md and video/HIGGSFIELD-PROMPTS.md first).

1. Generate the 10 shots in Part B of HIGGSFIELD-PROMPTS.md with Higgsfield
   (use its API if a key is set in HIGGSFIELD_API_KEY, and check Higgsfield's current
   API docs for the endpoint, model names and parameters; otherwise output a checklist
   for me to run in the web app). Use 9:16, 5-second clips, the highest-quality video
   model available, and the shared STYLE + NEGATIVE blocks on every shot.
   Where a shot lists a START FRAME, use image-to-video with that file.
2. Save clips to video/higgsfield/shot-NN.mp4. Generate 2 variations per shot; keep the
   best (sharp hands and faces, no warped phones, no on-screen text).
3. Edit with ffmpeg (or a Python script using it):
   - Order the shots as in Part B and trim them to the narration timing in
     src/timeline-real.json (scene start keys: s2, hit, phone, goals, fitness,
     nutrition, finance, montage, end).
   - Composite the real app UI: on shots 5–9, overlay frames from
     reference/app-recording-part1.mp4 (the clip times are listed in the SEGS table in
     src/make_founder_page.py) inside the phone screen area, or cut to the phone
     shots from video/launch-founder-1080x1920.mp4.
   - Audio: use video/launch-founder-audio.wav (narration plus score, already mixed).
   - End on the last 8 seconds of video/launch-founder-1080x1920.mp4 (the end card).
   - Grade every AI clip toward the palette: deep teal shadows, warm orange highlights.
   - Export H.264, yuv420p, 30 fps, AAC 256k, loudness -14 LUFS.
4. Output: video/kylot-launch-higgsfield-1080x1920.mp4, plus a contact sheet of
   one frame per shot for review.
Do not invent app screens, statistics or reviews. Do not put text in AI-generated clips.
```

---

## Part B: shot prompts (Higgsfield)

**Settings for every shot:** 9:16 vertical · 5 s · highest-quality model (e.g. Kling, Veo or Higgsfield's own; choose what your plan offers) · camera presets where noted.

**STYLE (append to every prompt):**
> cinematic commercial, shot on 35mm, shallow depth of field, soft volumetric light, color palette deep teal (#0F3D3E) and near-black (#0A0F14) with warm orange accent light (#C6601F), subtle film grain, premium, calm, hopeful, photoreal, natural skin texture

**NEGATIVE (if the model takes one):**
> text, captions, letters, logos, watermarks, readable screen UI, distorted hands, extra fingers, warped phone, cartoon, oversaturated, low quality

| # | Narration over it | Prompt | Camera |
|---|---|---|---|
| 1 | "Your goals. Your workouts. Your meals. Your money." | Close-up of a young adult in their late 20s at a kitchen table at night, lit only by a phone screen, surrounded by scattered sticky notes, a gym bag and a stack of unopened bills; they exhale, overwhelmed. | Slow push-in |
| 2 | "We track them in a dozen different places…" | Macro shot of a phone screen face-up on a dark desk with soft blurred notification glows piling up and stacking, glowing teal and orange, abstract and unreadable. | Slow orbit |
| 3 | "…and still lose track." | A runner at dusk on a city bridge slows to a stop, hands on knees, catching their breath; the background city lights blur; melancholic but not sad. | Dolly out |
| 4 | "Introducing Kylot." | **START FRAME:** `social/kylot-mark.png` on a near-black teal background. The logo stays still while a slow sweep of warm orange light passes across it, soft particles drift, and a gentle glow blooms behind it. | Static, slight push-in |
| 5 | "One app to keep your whole life on track." | A hand lifts a modern smartphone into frame against a deep teal gradient background; the phone rotates gently toward the camera, a clean bright screen facing the viewer, a premium product shot. *(Real UI is overlaid in the edit.)* | Product orbit |
| 6 | Goals line | Sunrise at a tidy desk, golden light through blinds; a person ticks a checkbox in a paper notebook, then checks their phone and smiles; a feeling of progress. | Slow push-in |
| 7 | Fitness line | A person doing a home workout in a bright living room with a yoga mat and dumbbells, mid squat, a phone propped on the floor in front of them, morning light, energetic but calm. | Handheld tracking |
| 8 | Nutrition line | Overhead shot of a colourful healthy bowl (quinoa, grilled chicken, avocado, cherry tomatoes) on a dark stone table; a hand holds a phone over it as if logging the meal; steam rising. | Top-down slow rotate |
| 9 | Finance line | A person in a warm, softly lit café scrolling their phone with a relieved, confident expression, coffee cup beside them, teal and amber tones. | Slow dolly in |
| 10 | "Goals. Fitness. Nutrition. Money. Finally, in one place." | Golden-hour wide shot of the same person from shot 1 walking confidently down a quiet street, phone in pocket, light flaring behind them, a feeling of calm control. | Steady tracking, ends in slow motion |

**Tip for consistency:** generate shot 1 first. Then use its best frame as a character reference (Higgsfield's character/Soul ID feature) for shots 6, 9 and 10, so it's the same person throughout.

---

## After generating
- Watch every clip for warped hands, melting phones and fake text. Regenerate anything off.
- The real app UI, narration, captions and end card come from this repo, so the brand stays exact.
