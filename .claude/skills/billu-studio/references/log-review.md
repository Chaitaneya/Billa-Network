# Workflow — log a video / run the weekly review

Goal: keep the feedback loop honest. Two modes: **append a row** when a video posts, and the **Sunday
review** to decide what to make next. The whole MVP is a search for which content form drives saves +
follows — that only works if the data is captured.

## Mode A — log a posted video
Append one row to **experiment-log.csv**. Columns:
`exp_id, batch, content_form, topic, hook, date_posted, platform, video_url, views_7d, avg_watch_pct,
save_rate_pct, share_rate_pct, comments_count, follows, verdict, notes`

- `exp_id` — next `EXP-###` in sequence.
- `content_form` — one of: brain-science / reframe / micro-skill / break-the-cycle / EQ→IQ.
- Metrics may be blank at post time; fill them at the ~7-day mark.
- `verdict` — leave blank until reviewed.
- One row per video per **primary** platform (or note cross-post platforms in `notes` — stay consistent
  with how existing rows are done; check the file first).

## Mode B — the Sunday review
Rank the week's rows by the real metric ladder, **not views**:
> **saves > shares > meaningful comments ("this is my house") > follows > retention (avg_watch_pct).**

A 20k-view video with strong saves/DMs beats 200k passive views. Then:
1. **Which content form is out-pulling** on saves+follows? Name it.
2. **Which hooks** (archetype/phrasing) correlate with the wins?
3. Set each reviewed row's `verdict`: ✅ double-down / ⚠️ mixed / ❌ kill.
4. **Recommend next week's videos** — lean into the leading form, vary only the hook (per the 60-day
   plan in START-HERE.md). Watch the Day-30 gate: one form clearly winning on saves+follows → double
   down; nothing saving across 25+ videos → it's a format/positioning problem, not a hook problem.

## Guardrail
Don't let a high-view / low-save video read as a "win" — that's exactly the vanity trap the brand
rules (#4) call out. Report the ladder honestly even when views look flattering.
