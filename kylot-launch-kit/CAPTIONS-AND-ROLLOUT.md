# Kylot: Social Launch Kit

**Goal:** get people to follow now so they are there on launch day (early 2027).
**Voice:** calm, confident and encouraging. Kylot is the friend who helps you get back on track, not a drill sergeant. Use short sentences, no guilt-tripping, at most one emoji per post.

## What's in `social/`

| File | Size | Where it goes |
|---|---|---|
| 01-teaser-post | 1080×1350 | Instagram / Facebook / LinkedIn feed (first post) |
| 02–06-carousel | 1080×1350 ×5 | Instagram / LinkedIn carousel "Meet Kylot". Post as one carousel, in order |
| 07-story-1-teaser | 1080×1920 | IG / FB stories, TikTok still, WhatsApp status |
| 08-story-2-poll | 1080×1920 | Story. Add an IG **Quiz** sticker in the empty middle (options: Goals / Fitness / Nutrition / Money) |
| 09-story-3-countdown | 1080×1920 | Story. Add an IG **Countdown** sticker in the empty middle, titled "Kylot launch" |
| 10-profile-picture | 1080×1080 | Profile photo on every platform (circle-safe) |
| 11-x-header | 1500×500 | X / Twitter header |
| 12-linkedin-banner | 1584×396 | LinkedIn company page banner |

Your existing feature posters (Finance, Nutrition, Fitness, Workouts, Goals) are the "deep dive" posts in week 3 below. They share the same palette, so the grid stays consistent.

---

## 4-week rollout (count back from launch day)

Once the launch date is set, put these on the calendar. Post at about 7–8 pm local time on weekdays, or about 10 am on weekends.

| When | Post | Asset |
|---|---|---|
| **Week −4** Mon | Teaser | 01-teaser-post + 07-story-1 |
| Week −4 Thu | "Meet Kylot" carousel | 02–06 |
| Week −4 Sat | Poll story | 08-story-2-poll |
| **Week −3** Mon | Deep dive: Goals | poster-goals |
| Week −3 Wed | Deep dive: Fitness | poster-fitness |
| Week −3 Fri | Deep dive: Nutrition | poster-nutrition |
| Week −3 Sun | Deep dive: Finance | poster-finance |
| **Week −2** | Behind the scenes: a short screen recording of the app, the founder's "why", and poll results ("Most of you said ___") | Reels / stories |
| **Week −1** Mon | Countdown story (keep it pinned as a Highlight) | 09-story-3-countdown |
| Week −1 Thu | Re-share teaser: "One week." | 01-teaser-post |
| **Launch day** | "Kylot is live" + store links | (launch asset, made once the date is final) |

---

## Captions

### 01 · Teaser post
> Your goals. Your workouts. Your meals. Your money.
> Right now they live in four different places. Soon, they live in one.
>
> Kylot: keep your life on track. Launching early 2027.
> Follow so you're here on day one.
>
> #Kylot #KeepYourLifeOnTrack #ComingSoon

### 02–06 · "Meet Kylot" carousel
> Be honest: how many apps does it take to run your life? 👇
>
> A goals app you stopped opening. A workout app with a broken streak. A calorie counter. A budget spreadsheet last touched in August.
>
> We built Kylot to put it all in one place, so you can see where you really are and keep moving.
>
> Launching early 2027. Follow for launch day, and send this to the friend with 14 productivity apps.
>
> #Kylot #KeepYourLifeOnTrack #LifeOrganization #HabitTracker #PersonalFinance #FitnessJourney

### Week −3 · Deep dives (one per poster)
**Goals**
> Goals don't fail in January. They fade in February.
> Kylot turns big goals into small daily actions, and shows you when one needs attention before it goes quiet.
> Early 2027. Follow to be first in. #Kylot #Goals

**Fitness**
> Home or gym. 20 minutes or 60. Kylot builds workouts around the life you actually have.
> Early 2027. #Kylot #FitnessJourney

**Nutrition**
> Log a meal in seconds. See calories and macros at a glance. Watch the trend, not just today.
> Early 2027. #Kylot #Nutrition

**Finance**
> Every account. Every dollar. One clear view of where your money goes.
> Early 2027. #Kylot #PersonalFinance

### Story text
- **Poll:** "Real talk: what do you fall off first?" Re-share the results later in the week.
- **Countdown:** "Launch is close. Tap the reminder 🔔"

### Bio (all platforms)
> Keep your life on track.
> Goals · Fitness · Nutrition · Finance, in one app.
> Launching early 2027 🔔

---

## Still needed from you
- **Your handle** (for example @kylotapp). It can be added to the CTA slide and stories.
- **The launch date**, once it's set, so a "We're live" post and App Store / Google Play badges can be made.
- **A short screen recording** of the app for the week −2 Reel.

---

## Editing or re-rendering
All the graphics are generated from `src/build.js` (HTML/CSS rendered with Playwright). To change copy or colors, edit that file and run:

```
node kylot-launch-kit/src/build.js            # all assets
node kylot-launch-kit/src/build.js carousel   # only files matching "carousel"
```

Brand palette used: `#0A0F14` ink · `#0F3D3E` deep teal · `#2E6F73` teal · `#7FB3B8` mist · `#EADCC8` sand · `#C6601F` ember (plus `#5CCFCB` aqua and `#F2873A` flame from the logo).
Fonts: Poppins (headlines), Inter (body).
