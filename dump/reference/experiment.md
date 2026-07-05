# EXPERIMENTS.md

# AI Character Studio

> ⚠️ **Reference only.** The live MVP plan is `../START-HERE.md` (8 scout videos, 1/day, 4 platforms, pivot logic). This doc is the deeper method reference.

Version: 1.1 (research-corrected)

> Changes from v1.0: batch-based testing + retention metrics (single-video A/B is statistically invalid), Stage 1 reordered to high-leverage variables first, batch-based kill rule (was "50 uploads"), operational rules added. See [gameplan.md](gameplan.md).

---

# Philosophy

This document is the brain of the company.

Every upload is an experiment.

Every experiment exists to answer ONE question.

If an upload cannot answer a question, it should not be created.

We optimize for learning velocity. Not content velocity.

---

# Statistical Validity (READ FIRST — this is why v1.0 was broken)

The algorithm hands two *identical* videos wildly different reach (5k vs 500k is normal). So a single video proves NOTHING. Rules:

1. **Test in batches, not singles.** A variant = a **batch of ≥5 videos**, judged on the **median**, not one lucky upload.
2. **Judge on retention + shares, not raw views.** Avg watch %, share rate (shares÷views), save rate are far less algorithm-dependent. Raw views are an input we don't control.
3. **Change ONE major variable per batch.** Everything else constant.
4. **A "finding" needs confirmation.** One batch = hypothesis. Repeat before it enters the Knowledge Base.

---

# Experiment Lifecycle

Idea → Hypothesis → Production → Publishing → Measurement → Analysis → Decision → Knowledge Base

---

# Success Rule

Every experiment batch changes ONLY ONE major variable.

Bad: different cat + music + caption + duration + hook → impossible to learn.

Good: everything identical, only audio changes, n≥5 each side → now we learn something.

---

# Experiment Template

**Experiment ID:** EXP-001
**Status:** Planned / Running / Completed / Archived / Killed
**Date:** YYYY-MM-DD
**Batch size:** n ≥ 5 per variant

**Objective** — what are we trying to learn?
> e.g. Does relatable-pain hook beat POV hook in the Office context?

**Hypothesis** — expected direction + why.
> e.g. Relatable-pain hooks get higher shares because viewers tag friends.

**Primary Variable (ONE):** Hook / Context / Character / Emotion / Motion / Audio / Duration / Caption

**Constants:** Character, lighting, prompt recipe, camera, duration, edit style, posting cadence, caption format.

**Video Details:** theme · context · character · emotion · audio · duration · platforms

**Metrics (per variant, median across batch):**
- 24h / 72h / 7d: Views · Avg watch % · Share rate · Save rate · Follows/1k · Comments
- Verdict metrics = **retention % + share rate** (not views)

**Decision:** Scale / Iterate / Kill / Archive

**Reasoning:** what happened, was the hypothesis right, what surprised us.

**Knowledge Added (one sentence, only after confirmation):**
> e.g. In Office context, relatable-pain hooks beat POV hooks on share rate.

---

# Current Experiment Roadmap (reordered: high-leverage first)

**Priority order = Hook & Context first, micro-variables last.** With ~30–60 usable clips total, we cannot waste credits A/B-testing caption presence before knowing anyone wants the cat.

### Stage 1 — Context & Hook (highest leverage)
- EXP-001 — Context sweep: Dance vs Office vs Indian-mom vs Gym vs Wedding (batch each)
- EXP-002 — Hook style within winning context: POV vs Relatable-pain vs Twist vs Callout
- EXP-003 — First-frame test: text-overlay hook vs cold open
- EXP-004 — Emotion: Happy vs Angry vs Embarrassed (within winning context)

### Stage 2 — Audio & Trend (medium leverage)
- EXP-010 — Native trending audio vs original audio
- EXP-011 — Trend-jacking (ride live meme/song) vs evergreen
- EXP-012 — Music-driven vs dialogue/skit-driven

### Stage 3 — Optimization (lowest leverage — only after a format wins)
- EXP-020 — 7s vs 10s duration
- EXP-021 — Static camera vs dynamic
- EXP-022 — Caption vs no caption
- EXP-023 — Morning vs evening upload

### Stage 4 — Persona transfer (the engine test, Month 3)
- EXP-030 — Apply locked SOP to persona #2; does the formula transfer?

---

# Experiment Priority Matrix

- **Highest:** Hook · Character · Context · Emotion
- **Medium:** Audio · Camera · Lighting
- **Lowest (optimization, not growth):** Caption · Hashtags · Posting time

Don't spend scarce credits on the bottom row until the top row is solved.

---

# Operational Rules (non-negotiable)

- **Clean exports only.** A foreign watermark cuts reach 40–70%.
- **Native audio per platform.** In-app audio is licensed only in-app; Bollywood masters get Content ID-blocked on Shorts >1 min.
- **≤2 posts/day per platform** while accounts are young (spam classifiers).
- **Vary every video** — YouTube's 2025 "inauthentic content" policy demonetizes templated/mass-produced AI content channel-wide.
- **Reject any video where the character drifts.** Consistency > volume.

---

# Kill Rules (batch-based, not "50 uploads")

Kill a format if **2 consecutive batches (~12–16 videos)** show:
- median retention below target, AND
- consistently poor share rate, AND
- no repeatable pattern.

Never continue on sunk cost. Slow signal = the answer is no.

---

# Scale Rules

Scale if **2 confirming batches** (not single videos) hold the same hypothesis. Then double production in that format, create follow-up experiments, document.

---

# Weekly Review (every Sunday — analysis only, no production)

Claude returns: Top Winners · Top Losers · Unexpected Insights · Patterns · Recommendations · Kill list · Double-down list. Always median-based, retention-weighted.

---

# Monthly Review

Best context? Best hook? Best emotion? Best duration? Best audio type? Best upload time? Which expression? — each answered from confirmed batches only.

---

# Company Knowledge Base

Every confirmed experiment produces ONE permanent lesson (e.g. "Office context beats Dance on share rate"). Over months this becomes the studio's proprietary intelligence — and the SOP we transfer to persona #2.

---

# Claude Responsibilities

Weekly: review every batch · find patterns · **reject weak/unconfirmed conclusions** · detect false positives (low-n flukes) · suggest the next highest-value experiment · update the Knowledge Base · challenge assumptions · prevent repeating failed ideas.

The goal is not to generate content. It's to continuously improve the operating system that creates successful AI-native entertainment.
