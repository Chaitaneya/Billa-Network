# Workflow — capture new posts from the internet

Goal: refill `sourcing/inbox/` with candidate parenting posts, then triage them so only the good ones
reach scripting. Two capture paths (automated feeds + manual browser), one triage gate.

## Path 1 — automated feeds (Substack) via the script
Run the engine from the repo root:
```
sourcing/.venv/bin/python sourcing/capture.py            # or --dry-run to preview
```
(First time: `python3 -m venv sourcing/.venv && sourcing/.venv/bin/python -m pip install -r sourcing/requirements.txt`.)

It reads `sourcing/sources.yaml`, applies the Layer-0 filters, pre-ranks, dedupes against
`index.csv`, and writes new `inbox/<id>.md` records + index rows. Edit `sources.yaml` to add Substack
feed URLs (any public Substack = `<publication>/feed`).

## Path 2 — manual browser capture (X, and Reddit for now)
X has no clean programmatic route, and **Reddit currently 403s scripted access** — so both are captured
by hand through the logged-in browser (claude-in-chrome). For each search/handle listed under `x:` (and
any subreddit you want) in `sources.yaml`:
1. Open the search/subreddit in the browser.
2. For each post worth keeping, **screenshot it with the username visible** → save to
   `sourcing/inbox/media/<id>.png` (the on-screen visual is the real post — see source-post.md).
3. Write a matching `inbox/<id>.md` record (same frontmatter the script uses: id, source, url, author,
   captured_at, screenshot, status: new) + append an `index.csv` row.

Only capture from your own logged-in session; don't defeat a login wall.

## Triage — the real filter (run every candidate through `vet-idea`)
The script only pre-ranks; it makes no quality call. Go through the inbox (highest `prerank` first) and
run each post through `vet-idea.md`. For each:
- **Keep** → set `status: vetted`, move the file to `sourcing/vetted/`, and fill the tags: `topic`,
  `form` (brain-science / reframe / micro-skill / break-the-cycle / EQ→IQ), `register` (our buyer's
  feel-seen/permission register), `role_dynamic` (mom-guilt / strict-dad / joint-family — a tag for
  portfolio balance + voice, never an audience filter), `fit_score` (1–5). Update the `index.csv` row.
- **Reject** → set `status: rejected` (leave in inbox or delete). One-line reason is enough.

Balance the `vetted/` queue across the 5 forms and avoid topics already covered (check
`experiment-log.csv`). Then point the user at `source-post.md` to turn a vetted post into a script.
