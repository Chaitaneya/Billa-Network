# Workflow — a specific post → reaction-video setup

Goal: take one parenting post and turn it into everything needed to shoot a Dr. Billu reaction: the
**on-screen post visual**, the **psychological read**, and the **reaction beats**. The real post is the
visual hook and carries the human energy the AI face lacks.

## Step 1 — get the post
Either the user names a post, or you pull one from the pipeline:
- **From the inbox** ("next post" / "pick one") → read `sourcing/index.csv`, prefer `vetted/` then
  high-`prerank` `new/` items, and open its `sourcing/<status>/<id>.md`.
- **Ad-hoc URL / pasted text** → use it directly. For a URL, WebFetch can pull Substack/Reddit text;
  X usually blocks fetching — ask the user to paste the text/screenshot rather than fighting a login wall.

If the post isn't vetted yet, run it through `vet-idea.md` first — don't script a weak post.

## Step 2 — the on-screen visual = the REAL screenshot (username shown)
The on-screen post is the **actual screenshot of the original post, with the username visible.** This is
the niche norm (the reference creators show usernames) and the authenticity is a core reason the format
works. **Do not blur the username, and do not rebuild it as a "branded card" or paraphrase it** — that
manufactured look kills the "this is a real human" trust signal.
- If a screenshot already exists (`sourcing/inbox/media/<id>.png`), use it.
- If not, capture it now: open the post URL in the browser (claude-in-chrome) and screenshot it into
  `sourcing/<status>/media/<id>.png`, or ask the user for a screenshot if the browser can't reach it.
- Keep it legible at 9:16 (crop tight to the post).

**The one guardrail that holds: never mock the poster.** Billu translates what's really going on; he
never dunks. That — not anonymity — is what keeps showing a real person's post fair.

## Step 3 — the psychological read + reaction beats
Hand back, in text:
1. **What the parent is *actually* struggling with** underneath the surface complaint.
2. **The science reframe** — the named, real mechanism/study (rule #1: verify it — never invent one).
3. **The tactical fix** — the one thing to do tonight.
4. **Billu's reaction beats**, following the hero skeleton in START-HERE.md (verbal hook → show the real
   screenshot → name the real issue → science reframe → tactical fix). Authority tone; indict the pattern,
   not the parent.

## Step 4 — advance the pipeline
Move the post to `sourcing/scripted/`, set `status: scripted` and (once posted) its `exp_id` in
`index.csv`. Then offer to continue into `write-script.md` to turn these beats into the full script, and
`log-review.md` to log the result.
