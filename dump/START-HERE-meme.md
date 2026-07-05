# START HERE — Motu MVP (manual, no automation)

The whole MVP in one page. You brainstorm + plan here, create manually in Higgsfield, post, log one row. Everything else is parked in `reference/`.

---

## The loop (this is the entire business right now)

```
Pick a hook  →  Make Motu video in Higgsfield  →  Edit + clean export  →  Post to IG+YT+FB+X  →  Log 1 row
                                                                                    ↓
                                                            (Sunday) 20-min review → pick next week's videos
```

No MCP, no Make.com, no scheduler. Hands on keyboard. We automate only after one format clearly wins.

---

## Motu (the character)

Pixar/3D-animated **chubby orange tabby** — oversized green eyes, white chest patch, mackerel stripes, grumpy-but-lovable. Reads as Motu in 1 second, or reject the clip.

---

## PART 1 — One-time setup: lock Motu (do ONCE, ~half a day)

Higgsfield's consistency engine is **Soul ID** — train it on 20+ images of a character and it locks the identity across every future image and video. ([Higgsfield](https://higgsfield.ai/blog/Soul-ID-AI-Character-Consistency)) Motu's fictional, so there's a chicken-and-egg — fix it like this:

1. **Generate the hero image** in Higgsfield **Soul**:
   > *3D animated character, chubby orange tabby cat named Motu, Pixar/Illumination style, soft cinematic lighting, large expressive green eyes, white chest patch, mackerel tabby stripes, grumpy lovable expression, upright anthropomorphic posture, clean neutral background, character sheet, high detail*

   Reroll until you get **ONE** image worth staking the brand on.
2. **Build ~20 training images** — use the hero as reference to generate Motu in different angles/expressions/poses. Keep only the ones that look like the same cat.
3. **Train Soul ID** on those (~3–5 min). Motu is now a reusable locked asset, not a lucky reroll.
4. **Save** to `assets/motu/` (hero.png, training set, Soul ID name).

> ✅ Setup gate: generate Motu in a brand-new pose — does he look identical? If not, add better images and retrain. **No content videos until this passes.**

---

## PART 2 — The per-video process (repeat, ≤45 min)

### First, pick the production MODE (per video):
- **Mode A — Prompt-driven image→video** (expressions + simple actions: glaring, fuming, crying, flexing). Just a still + a motion prompt. *Most videos are this.*
- **Mode B — Motion transfer** (a *specific* dance/choreography). **Needs a real reference video** — find a clip of a human doing the exact move (trending Reel, or film yourself) and upload it. Only use when the precise moves matter.

### HF-ready inputs you assemble per video:
`Soul ID (locked once)` → `scene image prompt` → `mode A or B` → `[reference video if B]` → `motion prompt`.
Hook text and audio are added AFTER Higgsfield (in CapCut / in-app), not in HF.

### Example — video #1 fully expanded:
> - **Mode:** A (prompt-driven)
> - **Scene image prompt:** *"Motu, chubby orange tabby, Pixar 3D style, corporate lanyard ID badge, at an office cubicle desk with monitor, smug self-satisfied grin, warm office lighting, 9:16 vertical"* → lock the still.
> - **Motion prompt:** *"Motu stands up and breaks into a cocky, exaggerated little victory dance, confident smirk, looking at camera"* → ~7s.
> - **Hook (CapCut):** "POV: your HR after saying 'we're a family'" on frame 1.
> - **Audio (in-app):** trending office-meme sound.
> - **Export:** clean 9:16, no watermark.

### The 10 steps:
| # | Step | How |
|---|------|-----|
| 1 | Pick the hook | The hook is 80% of the win. |
| 2 | Scene still | Soul ID image of Motu in the scenario. Lock the one you like. |
| 3 | Choose mode | A (prompt) or B (motion transfer + reference video). |
| 4 | Generate video | Image→video (Mode A) or Wan Animate / Kling Motion Control (Mode B). Keep **<10s**. ([HF](https://higgsfield.ai/wan-animate-ai-video)) |
| 5 | Consistency check | Still reads as Motu? Drift = reject + regenerate. |
| 6 | Edit (CapCut) | 9:16, trim <10s, **hook text on frame 1**, captions, safe zones. |
| 7 | Audio | Native trending audio added *inside each app* (no Bollywood masters — Content ID blocks Shorts >1 min). |
| 8 | Export CLEAN | No watermark (foreign watermark cuts reach 40–70%). |
| 9 | Post | IG + YT + FB + X. Vary caption per platform. Stagger ~1–2h. |
| 10 | Log | One row in `experiment-log.csv`. |

---

## WEEK 1 — the 8 scout videos

**Goal: not a winner — find the 2–3 contexts worth batch-testing in Week 2.** One video per context = a scout (n=1, noisy). Read **retention %** as truth (content quality), shares as bonus.

Keep constant: same Motu, ~7–8s, same edit style, hook on frame 1, all 4 platforms. **Only context + hook change.**

| # | Context | Hook (frame 1) | Scene (Soul ID still) | Mode | Audio | Tests |
|---|---|---|---|---|---|---|
| 1 | Corporate/office | "POV: your HR after saying 'we're a family'" | Motu smug at office cubicle, lanyard | A | Office-meme trend | Workplace humor |
| 2 | Indian mom | "Mom when the neighbour's kid scores 98%" | Motu as angry aunty in kitchen, hands on hips | A | Dramatic desi sound | Family humor |
| 3 | Relatable pain | "Bangalore techie seeing this month's rent" | Motu devastated, slumped on sofa, phone in paw | A | Sad violin → beat drop | Pain→comedy whiplash |
| 4 | Gym | "Me on international chest day" | Muscular Motu struggling with dumbbell, tank top | A | Gym phonk trend | Fitness humor |
| 5 | Wedding | "Every baraat after 11pm" | Motu in sherwani going wild on dance floor | B | Dhol/wedding trend | Festive chaos |
| 6 | Pure dance (baseline) | "Orange cat said let's go 🔥" | Motu mid-dance, clean studio, confident | B | Current viral dance audio | The "easy" control format |
| 7 | Cricket/IPL | "When we need 6 off the last ball" | Motu in jersey, tense fists → explosive celebration | A | Stadium roar / hype | Sports/event humor |
| 8 | Daily life | "Swiggy guy: '5 mins' (4th time)" | Motu fuming at a doorway, phone in paw | A | Comedic-timing audio | Everyday relatability |

Hooks also span 3 styles — POV (#1), relatable-callout (#2,3,8), hype (#6,7). Secondary read: did a *style* win regardless of context?

---

## How we decide (pivot logic)

After ~72h–7 days, rank the 8 by **retention % first, share rate second.**

- **A — 2–3 clear front-runners:** the goal. Week 2 = make 4–5 more in each winning context, varying only the hook (the real batch test). Drop the bottom 3.
- **B — one video explodes** (reach ≫ followers): don't wait — make 3–4 more in that exact vein immediately, reverse-engineer why.
- **C — all mid, no separation:** context isn't the problem, the **hook/first-frame** is. Week 2: keep 2 least-bad contexts, go hard on sharper hooks.
- **D — everything bombs** (low retention everywhere): upstream problem — **Motu himself or production quality**, not the scenario. Fix that before making more.

**Kill discipline:** never hard-kill a context on ONE bad video (could be the algo). But low *retention* twice = dead. Confirm winners with a batch before believing them.

---

## Posting cadence — 1 new video/day

**1 video → posted to all 4 platforms = 1 post per platform per day.** Safe and sustainable.
- 1 video ≠ 1 post. Two *different* videos to the same IG account in a day trips spam classifiers on young accounts; 1/day stays clear.
- Quality > volume. Consistency (every day) beats count.
- 8 scout videos at 1/day ≈ spread across Days 3–10.

**Daily rhythm:**
```
Daytime:  produce tomorrow's video (or pull from weekend batch)
Evening:  ~7–10pm IST (India scroll peak) — post the day's video
          IG → YT → FB → X, stagger ~1–2h, vary caption per platform,
          add native trending audio inside EACH app
Then:     log 1 row in the CSV
```
Don't optimize posting time — it's our lowest-leverage variable. Pick a consistent evening slot.

---

## Platforms

Post to **IG + YT + FB + X**. Read the real signal from **IG / YT / FB** (algorithmic vertical feeds push to non-followers). **X is a free bonus** — post it, don't optimize for it; non-Premium reach is throttled and the audience skews different.

---

## Tracking

Log every video in `experiment-log.csv`. The columns that decide things are **avg_watch_pct** and **share_rate_pct** — NOT raw views (the algo makes views random). Judge a format on the median of a few videos, never one.

---

## Sunday review (20 min, no production)

1. Which **context** had the best median retention + shares?
2. Which **hook style** worked?
3. What's the **one experiment** for next week?

Double down on winners, kill losers.

---

## First-week target

- Days 1–2: lock Motu (Part 1).
- Days 3–10: ship the 8 scout videos at ~1/day (Part 2).
- Goal is NOT views — it's: the pipeline works + you have baseline numbers to read.

When you've got Motu's hero image or your first video, drop it here — I'll pressure-test it before you scale.
