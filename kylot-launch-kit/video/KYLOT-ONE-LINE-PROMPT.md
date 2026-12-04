# Kylot: "One Line"

## The prompt

**GOAL**
Make a launch ad for **Kylot**, a life-management app (goals, fitness, nutrition and money in one place). **24 s + a 2 s end card, 30 fps, 9:16 (1080×1920)**, plus a real 16:9 re-layout (1920×1080, not a crop: wider staging, type re-wrapped). Hybrid build: the **person shots are generated in Higgsfield** (one consistent character); **everything else is built in code** (a Python 2.5D compositor with numpy / Pillow / OpenCV): the line of light, the app UI, the type and the logo. It plays as one continuous camera move with no hard cuts; every transition is carried by the line. Premium, warm, readable on a phone.

**IDEA**
**"One Line."** Kylot's promise is *keep your life on track*, so the whole ad is **one line of light that becomes the track**. It starts as **four tangled threads** (goals, fitness, nutrition, money), each a different colour, pulling a young adult in four directions. When the tangle snaps, the threads fall, gather and **braid into a single line** that draws the Kylot K. From then on, that one line does every job: it becomes the phone's edge, ticks a goal, traces a workout route, fills a macro bar, and draws a rising balance curve. Then it runs ahead of our person on the pavement like a track they're walking on, and finally **pulls up into the orange leg of the K** on the last hit.

**LOOK**
A near-black stage (#0A0F14) with a deep teal glow (#0F3D3E → #2E6F73) that drifts and breathes, a warm orange corner light, and fine grain.
- **Before Kylot:** the four threads are teal #5CCFCB, mist #7FB3B8, sand #EADCC8 and orange #F2873A. The lighting is cool and slightly harsh; the frame feels cramped.
- **After the braid:** **one accent only**, Kylot orange #F2873A → #C6601F, used for the line and at most one word per line of type. Lighting turns golden and soft, and the frame opens up.
- The app: the real Kylot UI from a screen recording of a **demo account with realistic sample data** (never personal data).
- Type: Poppins Bold for headlines, Inter for small text.
- Heavy motion blur on fast moves, shallow depth of field, a camera that always drifts, long eases. Dark stage, bright heroes: the person, the phone and the type are big and well lit.

**CHARACTER (Higgsfield)**
One person throughout: a young adult in their late 20s, relatable, casual clothes (an oversized hoodie in act 1, a fitted tee in act 2). Generate the first shot, then lock that face with a character reference (Soul ID) for every later shot. Photoreal, natural skin texture, no text or logos in frame, no warped hands or phones.

---

## Beat sheet (seconds, 30 fps)

| | Seconds | What happens |
|---|---|---|
| **S1** | 0.00–2.40 | **The tangle.** Frame 0 is already moving. Night, a cramped desk, our person lit by a phone. Four thin threads of light (teal, mist, sand, orange) wrap their wrists and shoulders like tangled cables. The phone buzzes; blurred notification glows stack up beside them. VO starts. |
| **S2** | 2.40–5.20 | **The pull.** Each thread tugs toward a different thing: a gym bag by the door, a half-eaten takeaway box, a stack of bills, a wall calendar full of red. On each tug (beats at 2.9 / 3.4 / 3.9 / 4.4) the camera jolts slightly and a thread tightens. They drop their head into their hands. |
| **S3** | 5.20–7.60 | **The snap.** Silence for a breath (music out at 5.20). They exhale and the threads **snap** (6.00: light shards, a sub hit) and go slack, drifting down like loose string. The camera follows them falling into darkness, where they gather into a single glowing point (7.30). |
| **S4** | 7.60–9.60 | **The braid.** The four threads spiral up and **braid into one orange line** (7.60–8.60). It draws the Kylot K in one stroke: stem, diagonal, and lands on the orange leg (**hit at 9.00**: logo rest, glow bloom). VO: "Kylot." |
| **S5** | 9.60–12.40 | **One place.** The K's leg extends into a line that traces the edge of a phone rising out of the dark. It lands on the beat (10.20), and the real Kylot Home screen lights up inside it. The line wraps the Goals tile as a progress ring that fills to 84%. The camera pushes in. |
| **S6** | 12.40–17.20 | **Four jobs, one line** (1.2 s each, intercut with our person, now calm, in warm daylight). **Goals** (12.40): the line ticks "Check in", and our person ticks a notebook at a sunlit desk. **Fitness** (13.60): the line becomes a running route on a map, and our person mid-squat in a bright living room. **Nutrition** (14.80): the line fills the protein bar, and an overhead bowl is logged on the phone. **Money** (16.00): the line draws a rising balance curve, and our person relaxed in a café. Each switch is a whip-pan carried by the line. |
| **S7** | 17.20–20.40 | **In control.** Golden hour, a quiet street. Our person walks toward camera with an easy smile, phone in pocket. The orange line runs ahead of them along the pavement **like a track**, and they step onto it. Slow motion from 19.40. |
| **S8** | 20.40–23.40 | **Hero.** The line lifts off the pavement, flies at camera and **slots into the orange leg of the Kylot K** (hit at 21.00). The wordmark reveals beside it. "Keep your life **on track**." sets below, with the line running under "on track" and stopping on a single dot. The logo breathes; a slow light passes beneath it. |
| **S9** | 23.40–25.40 | **End card.** "Launching early 2027" · "Follow for launch day" · Kylot wordmark. |

---

## VOICE-OVER
The founder's voice, or ElevenLabs as a fallback: warm, friendly, natural speed (never sped up). Record the whole script in one take with short pauses; do 2 takes and keep the word-perfect one. Each line is placed at its own start time:

- *"Goals here. Workouts there."* (0.40)
- *"Meals in one app. Money in another."* (2.60)
- *"And somehow… you still lose track."* (6.20)
- *"Kylot."* (9.10)
- *"Your goals, fitness, nutrition and money — finally in one place."* (10.40)
- *"So you can see where you are…"* (13.20)
- *"…and where you're going."* (16.20)
- *"Your whole life. On track."* (19.60)
- *"Kylot. Launching early 2027."* (22.20)

## MUSIC
Original, made in code: 117 BPM (one bar = 2.05 s).
- **Act 1 (0–5.2):** A minor, tense and cramped: a ticking clock-like pulse, a low drone and muted plucks that get faster with each tug.
- **5.20–7.30:** music out, room tone only.
- **7.60 →:** a reversed swell into the braid. **9.00:** the hit, resolving to C major.
- **From 10.20:** the full groove (warm keys, soft sub, kick, claps, hats), F → G → Am → F.
- **20.40:** a breath (reversed swell only). **21.00:** a full warm chord and a low hit, ringing under the end card.

## SOUND
Every visible move has a sound:
- **Act 1:** a phone buzz, a thread creak and tighten on each tug, a soft groan of frustration (non-verbal), the snap with glass shards.
- **The braid:** a rising shimmer as the threads twist, and the logo hit.
- **App:** a UI click on each tick and tap, a soft ring-fill tone, a whoosh on each whip-pan, a small success chime on the balance curve.
- **Street:** footsteps on the pavement, a hum as the line runs ahead.
- **End:** a deep hit on the K.

Nothing but the hero hit within 60 ms of 21.00. Mix: voice about −16 LUFS, music always ≥ 12 dB under every word, master −14 LUFS / −1 dBTP.

## BRAND
- **Logo:** the official Kylot K (`social/kylot-mark.svg`). Only move, scale, fade or mask it; never redraw or recolour it. The line of light is our own drawing and slots into the K; it never replaces it.
- **App:** the real Kylot UI from a demo-account screen recording, with no personal names, bills, banks or balances.
- **Wording:** no invented statistics, reviews or store ratings. Say "Launching early 2027", or "Available now" on launch day.
- **Other brands:** no other brands' logos in any shot, including the AI shots (no visible branded products).

## PROCESS
1. Gather assets: the logo, a demo-account screen recording, the palette and fonts.
2. Brief with frame-exact timings (this sheet).
3. Voice first, then lock the timeline to it.
4. Generate the person shots in Higgsfield (9:16, 5 s clips, 2 variations each, Soul ID for consistency). Pick the takes with clean hands and faces and no fake text.
5. Build in parallel (line + logo + type / phone + UI / composite over the AI plates / sound), all drawing the line through **one shared path function**, so it stays continuous from the tangle to the final K.
6. Preview a contact sheet and do a frame-by-frame motion check, then one fix round.
7. Deliver: 9:16 final, 16:9 re-layout, stems (voice / music / SFX), and on request a layered DaVinci Resolve project.

---

### Higgsfield shot list (person plates)
Append this STYLE to every prompt: *cinematic commercial, 35mm, shallow depth of field, soft volumetric light, deep teal and near-black palette with warm orange accent light, subtle film grain, photoreal, natural skin texture.*
NEGATIVE: *text, captions, logos, brand names, readable screens, distorted hands, extra fingers, warped phone, cartoon.*

1. **S1–S2 (night, frustrated):** Late-20s person in an oversized hoodie at a cramped desk at night, lit by a phone, gym bag by the door, takeaway box, stack of bills, calendar on the wall; they rub their temples, then drop their head into their hands. Slow push-in. *(The threads are added in code.)*
2. **S3 (the exhale):** Same person, same room; they lean back and exhale slowly, shoulders dropping, eyes closed. Static, slight push-in.
3. **S6a Goals:** Same person at a tidy sunlit desk ticking a box in a notebook, then glancing at their phone with a small smile. Slow dolly.
4. **S6b Fitness:** Same person doing a bodyweight squat in a bright living room, phone propped on the floor. Handheld tracking.
5. **S6c Nutrition:** Overhead of a colourful healthy bowl on a dark stone table; the same person's hand holds a phone over it. Slow rotate.
6. **S6d Money:** Same person relaxed in a warm café, scrolling their phone, coffee beside them. Slow push-in.
7. **S7 In control:** Same person walking toward camera down a quiet street at golden hour with an easy, confident smile, phone in pocket. Steady tracking, slow motion at the end.
