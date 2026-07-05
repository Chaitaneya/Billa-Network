# GAMEPLAN.md — AI Character Studio

> ⚠️ **Reference only.** The live MVP plan is `../START-HERE.md` — it supersedes this on specifics: posting is **1 video/day to IG+YT+FB+X** (not 2/day), and Week 1 = the **8 scout videos**. This doc is the broader strategic arc.

Version 1.0 · Serial-Engine Strategy (research-corrected)

> Companion to [project.md](project.md) (mission) and [experiment.md](experiment.md) (method).
> This is the execution doc: 7-day, 30-day, 3-month.

---

## Theory of winning

> **Win = (recognizable consistent character) × (killer hook + first frame) × (riding a live trend fast) × (retention-driven edit) × (enough volume to buy lottery tickets) → ONE breakout → reverse-engineer it → repeat it → prove the formula transfers to persona #2.**

The cat is the vehicle. The win is the *formula*. We build the engine **serially** — prove one persona to a monetizable threshold, then clone the SOP — not in parallel.

---

## The 5 corrections we made to the GPT plan (and why)

All research-backed. Full notes in the findings memory.

1. **Serial personas, not parallel.** "More accounts = more lottery tickets" is false under our constraints. Each new account starts cold, needs its own consistent history, and splits ₹15k + 2h/day. Most faceless channels fail; success takes 6–9 months and depends on angle, not volume. ([Genra](https://genra.ai/blog/faceless-youtube-channel-ai)) → Prove #1 first.
2. **Multi-platform ≠ multi-account.** One persona on IG/YT/FB/X = good (4 separate audiences). Multiple accounts on the *same* platform = shadowban risk: IG fingerprints by IP/device/email, and >2 posts/day on young accounts trips spam classifiers. ([Conbersa](https://www.conbersa.ai/learn/instagram-multi-account-ban-prevention))
3. **Money rewards depth, not breadth.** India entertainment Shorts RPM ₹20–50/1k views — ads are a dead end. ([upGrad](https://www.upgrad.com/blog/how-much-does-youtube-make-in-india/)) Real money = brand deals / IP licensing ($45k–250k/campaign) on ONE strong persona with an engaged audience. ([Alici](https://alici.ai/blog/how-ai-influencers-make-money-on-instagram-2026))
4. **Validity: batch-test on retention, not single-video views.** The algorithm hands identical videos wildly different reach — n=1 A/B is noise. Judge formats on median retention + share rate across a batch (n≥5).
5. **The moat is writing + cultural specificity, not "AI cat."** AI-content preference fell 60%→26% (2023→26); "AI slop" is 82% negative. ([Digiday](https://digiday.com/media/after-an-oversaturation-of-ai-generated-content-creators-authenticity-and-messiness-are-in-high-demand/))

---

## Operational landmines (memorize these)

- **Watermarks tank reach 40–70%** on IG/YT. Always export CLEAN; never recycle a downloaded copy. ([SocialKit](https://socialk.it/en/blog/tiktok-watermark-reach-guide))
- **Audio is per-platform.** In-app "free" audio is licensed only in-app. Bollywood masters: Content ID **blocks Shorts >1 min globally**. → Use each platform's native trending audio, or original audio. ([Gyre](https://gyre.pro/blog/using-trending-audio-legally-a-guide-for-youtube-creators))
- **YouTube's July 2025 "inauthentic content" policy** demonetizes templated/mass-produced AI content channel-wide. ([TechCrunch](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows/)) → Vary every video; never ship a template.
- **Posting cadence:** ≤2 posts/day per platform while accounts are young.
- **Character consistency:** models drift; fix only via reference-anchoring / Kling **Element Binding (3–4 ref images)**. ([Kling](https://kling.ai/blog/ai-character-consistency-guide))

---

## DAY 0 — Pre-flight (one evening)

- **Name + signature trait.** Recommend **"Motu"** — fat orange tabby, oversized expressive green eyes, white chest patch, grumpy resting face. Write it into the Character Bible.
- **Accounts** (dedicated Google account): 1 IG + 1 YouTube + 1 Facebook + (optional) 1 X. Same handle. **No TikTok — banned in India.** One persona, four platforms = our only multi-account.
- **Tools:** Higgsfield + Kling subs, CapCut, the Experiment Sheet, this repo.

---

## 7-DAY PLAN — Lock the character + the machine

Goal: **not growth.** "Motu is locked and the pipeline runs in ≤45 min." This is the make-or-break technical risk.

| Day | Work | Output |
|---|---|---|
| 1 | Generate the master **hero image** of Motu (anthropomorphic, signature traits). Iterate to ONE you'd stake the brand on. | Locked reference image |
| 2 | **Consistency R&D**: image-to-video from the reference (+ Kling Element Binding, 3–4 angles). Tune until the cat looks the same in **≥4 of 5** gens. | Prompt recipe + consistency proof |
| 3 | Nail the **full pipeline on ONE video**: reference → motion clip → CapCut (9:16, hook overlay, native audio, captions, safe zones) → clean export → post to all platforms. Time every step. | **Production SOP v1** |
| 4–5 | Produce **6 videos** riding *current* trending audio/formats. Strong hook each. No A/B yet. | 6 videos |
| 6–7 | Produce 4–6 more; post 2/day; log everything. | ~10 posts live, sheet running |

**Day 7 gate:** ✅ consistency ≥4/5, pipeline ≤45 min, ~10 posts live. ❌ If the cat won't hold consistency → STOP and solve tooling (Kling Element Binding / different base image) before producing anything.

---

## 30-DAY PLAN — Discovery: find the vein

Cadence: **2 videos/day** per platform, native audio per platform, batch-produce on weekends. Test **context + hook** (high-leverage), in **batches of 3–4 per context** so we compare medians.

| Week | Focus | Detail |
|---|---|---|
| 2 | Wide net, 5 context families | 3–4 each: `Dance`, `Corporate/office`, `Indian-mom/parents`, `Gym`, `Wedding`. ~14 videos. |
| Sun review #1 | Claude analyzes | Rank families by **median retention % + share rate** (not views). Pick 1–2 front-runners. |
| 3 | Double down + vary the **HOOK** | Same winning context, 5–6 hook styles (POV / relatable-pain / twist / callout). Batch. |
| 4 | First **controlled batch test** | One variable (e.g. audio type, hook style), **n≥5 each**. Confirm or kill week-3 hypothesis. |

**Day 30 gate:** ✅ at least one breakout (organic reach ≫ follower count, e.g. 25k–50k+ from a sub-1k account) OR one context family consistently beating baseline on retention+shares; clear front-runner. ⚠️ scattered random hits → extend discovery 2 weeks, push hooks harder. ❌ 40+ posts, 4+ families, flat retention → cat may be the problem; pivot character or kill.

---

## 3-MONTH PLAN — Confirm format, then prove the ENGINE

**Month 2 — lock & scale the winner:**
- Lock the winning format (context + hook + audio type + length).
- **Now automate the boring parts** (validated PMF): Claude generates + ranks the weekly hook/idea backlog; you produce. Weekly OS: Sunday = analysis only.
- 2–4 videos/day in the proven format. Engage comments; watch for "how'd you make this."
- Target: repeatable = 3+ videos each clearly beating baseline; followers compounding weekly.

**Month 3 — the real test (the whole thesis):**
- **Spin up persona #2** using the *exact* locked SOP. Does the formula transfer? Does #2 show similar signal in ~2 weeks vs the cat's 4?
  - ✅ transfers → **engine, not an account.** Now decide monetization from who's actually following.
  - ❌ only the cat works → it was a one-off, not a system. Valuable to know; reassess.

---

## Benchmarks (calibration targets — refine with our own data)

| Metric | Why | Starting target |
|---|---|---|
| Avg watch / retention % | Algorithm's #1 input, least gameable | >75% on <10s |
| Share rate (shares÷views) | Real distribution signal | >0.8% strong |
| Save rate | Intent / rewatch | >0.5% |
| Follows per 1k views | IP signal | >2 strong |
| Breakout | What we hunt | reach > 50× followers |

Raw views = input we don't control. Always judge on retention + shares.

---

## Budget (₹15k) — credit discipline = survival

| Item | Spend | Note |
|---|---|---|
| Higgsfield | ₹5k | Reject drift before rendering |
| Kling (consistency/backup) | ₹2k | Element Binding for anchoring |
| CapCut Pro | ₹1k | |
| Misc/tools | ₹2k | |
| Reserve | ₹5k | Untouched until a format proves out; funds *scaling the winner* |

Reality: ₹15k ≈ 30–60 usable clips total. Every clip must ride a trend or test a high-leverage variable.

---

## Time blocks

- **Weekday (~2h):** 30m trend/hook research · 45m generate · 30m edit · 15m post + log.
- **Weekend:** batch-generate 15–20 clips, edit, queue. Sunday = analysis only.

---

## What "the engine" actually is

Not many accounts. It's: **one locked character → SOP → proven format → audience → monetization → then replicate the SOP to the next character.** Depth first, breadth second.
