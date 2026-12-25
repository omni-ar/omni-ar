#!/usr/bin/env python3
"""
ship.py: the Ship of Theseus, rebuilt every day from my tech stack.

Every plank is a technology from assets/stack.json. A plank's length follows
how many of my repositories use it; its colour follows when it was last used,
meaning the latest push to any of those repos: bright cyan for the last 30
days, pale cyan for the last 6 months, bare timber after that. Planks keep
their place from day to day, so it stays the same ship while its parts change.

Colours are solid, with dark text on every plank and sail, so the drawing
reads on GitHub's light and dark themes alike (one file, no <picture>).
The ship bobs, the water moves and fresh planks glow; all motion stops
under prefers-reduced-motion.

Usage:
    python scripts/ship.py --user omni-ar --stack assets/stack.json --out assets/ship.svg

Requires: requests
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from xml.sax.saxutils import escape as esc

import requests

INK = "#1F2328"      # text on every plank and sail (all fills are light)
OUTLINE = "#57606A"  # visible on white and on GitHub's dark background
FRESH, RECENT, OLD = "#22C3E6", "#B6ECF7", "#EEF1F4"
SAIL = "#F6F8FA"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
W, H = 900, 380
SHEER, KEEL, STRAKES = 200, 344, 6
STERN, BOW = 40, 860


def pushed_dates(user, token):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-ship"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    dates, page = {}, 1
    while True:
        r = requests.get(f"https://api.github.com/users/{user}/repos", params={"per_page": 100, "page": page}, headers=headers, timeout=20)
        r.raise_for_status()
        batch = r.json()
        for x in batch:
            dates[x["name"].lower()] = dt.datetime.fromisoformat(x["pushed_at"].replace("Z", "+00:00"))
        if len(batch) < 100:
            return dates
        page += 1


def hull_x(y):
    """Left and right edges of the hull at height y (stern rakes, bow curves)."""
    t = (y - SHEER) / (KEEL - SHEER)
    return STERN + 50 * t ** 1.4, BOW - 120 * t ** 1.8


def ship(techs, now):
    order = sorted(techs, key=lambda t: hashlib.sha1(t["name"].encode()).hexdigest())
    rows = [order[i::STRAKES] for i in range(STRAKES)]
    sh = (KEEL - SHEER) / STRAKES
    planks, labels = [], []
    for i, row in enumerate(rows):
        y = SHEER + i * sh
        left, right = hull_x(y + sh / 2)
        weights = [1 + len(t["repos"]) for t in row]
        x, span = left - 30, right - left + 60
        for t, wgt in zip(row, weights):
            length = span * wgt / sum(weights)
            age = (now - t["last"]).days if t["last"] else 10_000
            fill, cls = (FRESH, ' class="fresh"') if age <= 30 else ((RECENT, "") if age <= 180 else (OLD, ""))
            when = f'last used {t["last"]:%d %b %Y}' if t["last"] else "not found"
            planks.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{length:.1f}" height="{sh:.1f}" fill="{fill}"{cls} stroke="{OUTLINE}" stroke-width="0.9">'
                f'<title>{esc(t["name"])}: {len(t["repos"])} repo(s), {when}</title></rect>'
            )
            a, b = max(x, left + 6), min(x + length, right - 6)  # the part the hull shows
            vis = b - a
            name = t["name"] if len(t["name"]) * 6.6 < vis - 8 else t["name"][: max(0, int((vis - 16) / 6.6))] + "…"
            if vis > 34:
                weight = "700" if fill == FRESH else "500"
                labels.append(f'<text x="{(a + b) / 2:.1f}" y="{y + sh / 2 + 4.2:.1f}" fill="{INK}" font-family="{SANS}" font-size="11.5" font-weight="{weight}" text-anchor="middle">{esc(name)}</text>')
            x += length
    pts = [(STERN, SHEER)] + [(hull_x(y)[0], y) for y in range(SHEER, KEEL + 1, 6)]
    rpts = [(hull_x(y)[1], y) for y in range(KEEL, SHEER - 1, -6)] + [(BOW, SHEER)]
    hull = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts + rpts) + " Z"

    fresh = sum(1 for t in techs if t["last"] and (now - t["last"]).days <= 30)
    stale = sum(1 for t in techs if not t["last"] or (now - t["last"]).days > 365)
    mast, water = 430, SHEER + 4 * sh
    waves = "".join(f"Q{x + 15} {water - 6} {x + 30} {water} T{x + 60} {water} " for x in range(-60, W + 60, 60))
    return f"""<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The Ship of Theseus built from my tech stack: {len(techs)} planks, {fresh} used in the last 30 days.">
<style>
  .boat {{ transform-origin: 450px {water}px; animation: bob 6s ease-in-out infinite; }}
  .waves {{ animation: drift 4s linear infinite; }}
  .fresh {{ animation: glow 2.4s ease-in-out infinite; }}
  @keyframes bob {{ 0%, 100% {{ transform: translateY(0) rotate(0deg); }} 50% {{ transform: translateY(-5px) rotate(-0.8deg); }} }}
  @keyframes drift {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-60px); }} }}
  @keyframes glow {{ 0%, 100% {{ fill: #22C3E6; }} 50% {{ fill: #8FE3F4; }} }}  /* stays light, so dark text always reads */
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<defs><clipPath id="hull"><path d="{hull}"/></clipPath></defs>
<g class="boat">
  <line x1="{mast}" y1="14" x2="{mast}" y2="{SHEER}" stroke="{OUTLINE}" stroke-width="3"/>
  <path d="M{mast + 8} 22 L{mast + 8} 182 L{mast + 310} 182 Z" fill="{SAIL}" stroke="{OUTLINE}" stroke-width="1.2"/>
  <path d="M{mast - 8} 40 L{mast - 8} 182 L{mast - 200} 182 Z" fill="{SAIL}" stroke="{OUTLINE}" stroke-width="1.2"/>
  <text font-family="{SANS}" fill="{INK}">
    <tspan x="{mast + 22}" y="122" font-size="32" font-weight="700" fill="#0598BC">{len(techs)}</tspan><tspan font-size="13.5" dx="6">technologies</tspan>
    <tspan x="{mast + 22}" y="147" font-size="13.5"><tspan font-weight="700" fill="#0598BC">{fresh}</tspan> used in the last 30 days</tspan>
    <tspan x="{mast + 22}" y="168" font-size="13.5"><tspan font-weight="700">{stale}</tspan> untouched for a year</tspan>
  </text>
  <text x="{mast - 20}" y="170" font-family="{SANS}" font-size="11.5" fill="{OUTLINE}" text-anchor="end">rebuilt {now:%d %b %Y}</text>
  <g clip-path="url(#hull)">{''.join(planks)}{''.join(labels)}</g>
  <path d="{hull}" fill="none" stroke="{OUTLINE}" stroke-width="2"/>
</g>
<path class="waves" d="M-60 {water} {waves}" fill="none" stroke="#0598BC" stroke-width="1.6" opacity=".75"/>
</svg>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--user", required=True)
    ap.add_argument("--stack", default="assets/stack.json")
    ap.add_argument("--out", default="assets/ship.svg")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    args = ap.parse_args()
    with open(args.stack, encoding="utf-8") as f:
        stack = json.load(f)["stack"]
    dates = pushed_dates(args.user, args.token)
    techs = []
    for name, repos in stack.items():
        seen = [dates[r.lower()] for r in repos if r.lower() in dates]
        techs.append({"name": name, "repos": repos, "last": max(seen) if seen else None})
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(ship(techs, dt.datetime.now(dt.timezone.utc)))
    print(f"wrote {args.out} ({len(techs)} planks)")


if __name__ == "__main__":
    main()
