#!/usr/bin/env python3
"""
Billu sourcing engine — pulls candidate parenting posts from Substack (RSS) and
Reddit (JSON) into a local inbox for the billu-studio skill to triage.

Deliberately dumb: it applies cheap Layer-0 filters and a light pre-rank so the
inbox is roughly best-first. It makes NO judgement about quality — that's the job
of the `vet-idea` gate at triage. Don't make regex do taste.

X is NOT handled here (no clean/allowed programmatic route) — it's captured via
the logged-in browser in the `capture.md` skill workflow.

Usage:
    python3 sourcing/capture.py            # pull everything in sources.yaml
    python3 sourcing/capture.py --dry-run  # show what would be captured, write nothing

Only public/allowed endpoints are used (Substack RSS, Reddit .json). Reddit is
polled with a descriptive User-Agent at low volume.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import re
import sys
import time
from pathlib import Path

try:
    import feedparser  # Substack RSS
    import requests    # Reddit JSON
    import yaml        # sources.yaml
except ImportError as e:  # pragma: no cover
    sys.exit(
        f"Missing dependency ({e.name}). Install with:\n"
        "    python3 -m pip install -r sourcing/requirements.txt"
    )

ROOT = Path(__file__).resolve().parent
INBOX = ROOT / "inbox"
INDEX = ROOT / "index.csv"
CONFIG = ROOT / "sources.yaml"

INDEX_FIELDS = [
    "id", "source", "url", "captured_at", "screenshot", "prerank", "status",
    "topic", "form", "role_dynamic", "fit_score", "exp_id", "snippet",
]

USER_AGENT = "billu-studio-sourcing/0.1 (personal parenting-content research; contact: local)"


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def load_config() -> dict:
    if not CONFIG.exists():
        sys.exit(f"No config at {CONFIG}. Create it (see the seeded template).")
    with CONFIG.open() as fh:
        cfg = yaml.safe_load(fh) or {}
    # A key present but empty (e.g. all entries commented out) parses as None,
    # so coerce rather than setdefault.
    cfg["substack"] = cfg.get("substack") or []
    cfg["reddit"] = cfg.get("reddit") or []
    cfg["keywords"] = cfg.get("keywords") or []
    cfg["min_length"] = cfg.get("min_length") or 200
    cfg["max_age_days"] = cfg.get("max_age_days") or 30
    cfg["reddit_limit"] = cfg.get("reddit_limit") or 25
    return cfg


def load_seen_urls() -> set[str]:
    """URLs already captured, so re-runs don't duplicate."""
    if not INDEX.exists():
        return set()
    with INDEX.open(newline="") as fh:
        return {row["url"] for row in csv.DictReader(fh) if row.get("url")}


def short_id(url: str) -> str:
    return hashlib.sha1(url.encode()).hexdigest()[:8]


def clean(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")      # strip any HTML
    return re.sub(r"\s+", " ", text).strip()


def keyword_hits(text: str, keywords: list[str]) -> int:
    low = text.lower()
    return sum(1 for kw in keywords if kw.lower() in low)


def passes_layer0(text: str, cfg: dict) -> bool:
    """Cheap filters: real body, min length, at least one parenting keyword."""
    if len(text) < cfg["min_length"]:
        return False
    if cfg["keywords"] and keyword_hits(text, cfg["keywords"]) == 0:
        return False
    return True


def prerank(text: str, keywords: list[str], engagement: int) -> int:
    """
    Light heuristic sort only — never a gate. Rough 0–10 scale:
    engagement (where we have it) + a length bump + keyword density.
    """
    kd = keyword_hits(text, keywords)
    length_bump = min(len(text) // 400, 4)          # up to +4 for substance
    eng_bump = min(engagement // 50, 4)             # up to +4 for resonance
    score = kd + length_bump + eng_bump
    return max(0, min(score, 10))


def write_record(rec: dict, body: str, dry_run: bool) -> None:
    """Write one inbox/<id>.md + append a row to index.csv."""
    if dry_run:
        return
    fm = (
        "---\n"
        f"id: {rec['id']}\n"
        f"source: {rec['source']}\n"
        f"url: {rec['url']}\n"
        f"author: {rec['author']}\n"          # shown on the reel screenshot
        f"captured_at: {rec['captured_at']}\n"
        f"screenshot: media/{rec['id']}.png\n"  # grabbed later (browser)
        f"prerank: {rec['prerank']}\n"
        "status: new\n"
        "# filled at triage:\n"
        "topic:\n"
        "form:\n"
        "register:\n"
        "role_dynamic:\n"
        "fit_score:\n"
        "exp_id:\n"
        "---\n\n"
    )
    (INBOX / f"{rec['id']}.md").write_text(fm + body + "\n")

    new_index = not INDEX.exists()
    with INDEX.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=INDEX_FIELDS)
        if new_index:
            w.writeheader()
        w.writerow({
            "id": rec["id"], "source": rec["source"], "url": rec["url"],
            "captured_at": rec["captured_at"], "screenshot": f"media/{rec['id']}.png",
            "prerank": rec["prerank"], "status": "new", "topic": "", "form": "",
            "role_dynamic": "", "fit_score": "", "exp_id": "",
            "snippet": body[:120].replace("\n", " "),
        })


# --------------------------------------------------------------------------- #
# sources
# --------------------------------------------------------------------------- #
def fetch_substack(feed_url: str, cfg: dict, seen: set[str], today: str):
    out = []
    parsed = feedparser.parse(feed_url)
    if parsed.bozo and not parsed.entries:
        print(f"  ! substack feed unreadable: {feed_url} ({parsed.bozo_exception})")
        return out
    cutoff = time.time() - cfg["max_age_days"] * 86400
    for e in parsed.entries:
        url = e.get("link", "")
        if not url or url in seen:
            continue
        if e.get("published_parsed") and time.mktime(e.published_parsed) < cutoff:
            continue
        body = clean(e.get("summary", "") or (e.get("content", [{}])[0].get("value", "")))
        if not passes_layer0(body, cfg):
            continue
        rid = f"{today}-substack-{short_id(url)}"
        out.append(({
            "id": rid, "source": "substack", "url": url,
            "author": clean(e.get("author", "") or "unknown"),
            "captured_at": today,
            "prerank": prerank(body, cfg["keywords"], engagement=0),
        }, body))
        seen.add(url)
    return out


def fetch_reddit(sub_cfg, cfg: dict, seen: set[str], today: str):
    out = []
    # accept "r/Parenting" or {"sub": "Parenting", "sort": "hot"}
    if isinstance(sub_cfg, dict):
        sub, sort = sub_cfg.get("sub"), sub_cfg.get("sort", "hot")
    else:
        sub, sort = str(sub_cfg).removeprefix("r/"), "hot"
    api = f"https://www.reddit.com/r/{sub}/{sort}.json?limit={cfg['reddit_limit']}"
    try:
        resp = requests.get(api, headers={"User-Agent": USER_AGENT}, timeout=15)
        resp.raise_for_status()
        children = resp.json()["data"]["children"]
    except Exception as ex:  # network / rate limit / bad sub — skip, don't crash
        print(f"  ! reddit r/{sub} failed: {ex}")
        return out
    cutoff = time.time() - cfg["max_age_days"] * 86400
    for c in children:
        d = c.get("data", {})
        if d.get("stickied") or d.get("over_18") or not d.get("is_self"):
            continue
        if d.get("created_utc", 0) < cutoff:
            continue
        url = "https://www.reddit.com" + d.get("permalink", "")
        if not url or url in seen:
            continue
        body = clean(f"{d.get('title','')}\n\n{d.get('selftext','')}")
        if not passes_layer0(body, cfg):
            continue
        eng = int(d.get("ups", 0)) + int(d.get("num_comments", 0)) * 2
        rid = f"{today}-reddit-{short_id(url)}"
        out.append(({
            "id": rid, "source": "reddit", "url": url,
            "author": f"u/{d.get('author','unknown')}",
            "captured_at": today,
            "prerank": prerank(body, cfg["keywords"], engagement=eng),
        }, body))
        seen.add(url)
        time.sleep(0.5)  # be polite
    return out


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #
def main() -> None:
    ap = argparse.ArgumentParser(description="Capture parenting posts into the inbox.")
    ap.add_argument("--dry-run", action="store_true", help="show, don't write")
    args = ap.parse_args()

    cfg = load_config()
    seen = load_seen_urls()
    today = dt.date.today().isoformat()
    INBOX.mkdir(parents=True, exist_ok=True)

    captured = []
    print("Substack:")
    for feed in cfg["substack"]:
        got = fetch_substack(feed, cfg, seen, today)
        print(f"  {len(got):3d} new  <- {feed}")
        captured += got

    print("Reddit:")
    for sub in cfg["reddit"]:
        got = fetch_reddit(sub, cfg, seen, today)
        label = sub.get("sub") if isinstance(sub, dict) else sub
        print(f"  {len(got):3d} new  <- r/{str(label).removeprefix('r/')}")
        captured += got

    captured.sort(key=lambda pair: pair[0]["prerank"], reverse=True)
    for rec, body in captured:
        write_record(rec, body, args.dry_run)

    verb = "would capture" if args.dry_run else "captured"
    print(f"\n{verb} {len(captured)} new post(s)"
          + ("" if not captured else f" (top prerank {captured[0][0]['prerank']}).")
          + ("\n(dry run — nothing written)" if args.dry_run else ""))
    print("X is captured separately via the browser — see the skill's capture.md workflow.")


if __name__ == "__main__":
    main()
