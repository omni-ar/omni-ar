#!/usr/bin/env python3
"""
ship.py: the Ship of Theseus, rebuilt from my repositories every day.

Every plank is one public repository. A plank's length follows the repo's
size; its colour follows when it was last replaced (pushed to): bright for
the last 30 days, faint for the last 6 months, bare timber after that.
Planks keep their place from day to day (placement is hashed from the repo
name), so the hull stays the same ship while its planks change. The sail
carries the day's counts.

Usage:
    python scripts/ship.py --user omni-ar --out assets/ship
    (writes assets/ship-light.svg and assets/ship-dark.svg)

Requires: requests
"""
import argparse
import datetime as dt
import hashlib
import math
import os
from xml.sax.saxutils import escape as esc

import requests

THEMES = {
    "light": {"ink": "#24292F", "mute": "#6E7781", "timber": "#EAEEF2", "accent": "#0598BC", "on": "#FFFFFF"},
    "dark": {"ink": "#E6EDF3", "mute": "#8B949E", "timber": "#161B22", "accent": "#00D9FF", "on": "#0D1117"},
}
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
W, H = 900, 360
SHEER, KEEL, STRAKES = 196, 340, 6
STERN, BOW = 40, 860


def fetch(user, token):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-ship"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    repos, page = [], 1
    while True:
        r = requests.get(f"https://api.github.com/users/{user}/repos", params={"per_page": 100, "page": page}, headers=headers, timeout=20)
        r.raise_for_status()
        batch = r.json()
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    return [
        {"name": x["name"], "size": max(1, x["size"]), "pushed": dt.datetime.fromisoformat(x["pushed_at"].replace("Z", "+00:00"))}
        for x in repos
        if not x["fork"] and x["name"].lower() != user.lower()
    ]


def hull_x(y):
    """Left and right edges of the hull at height y (stern rakes, bow curves)."""
    t = (y - SHEER) / (KEEL - SHEER)
    left = STERN + 50 * t ** 1.4
    right = BOW - 120 * t ** 1.8
    return left, right


def ship(repos, theme, now):
    c = THEMES[theme]
    order = sorted(repos, key=lambda r: hashlib.sha1(r["name"].encode()).hexdigest())
    rows = [order[i::STRAKES] for i in range(STRAKES)]
    sh = (KEEL - SHEER) / STRAKES
    planks, labels = [], []
    for i, row in enumerate(rows):
        y = SHEER + i * sh
        left, right = hull_x(y + sh / 2)
        weights = [math.log(r["size"] + 10) for r in row]
        x = left - 30
        span = right - left + 60
        for r, wgt in zip(row, weights):
            length = span * wgt / sum(weights)
            age = (now - r["pushed"]).days
            if age <= 30:
                fill, op, tc = c["accent"], 0.92, c["on"]
            elif age <= 180:
                fill, op, tc = c["accent"], 0.28, c["ink"]
            else:
                fill, op, tc = c["timber"], 1, c["mute"]
            planks.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{length:.1f}" height="{sh:.1f}" fill="{fill}" fill-opacity="{op}" '
                f'stroke="{c["ink"]}" stroke-width="0.9"><title>{esc(r["name"])} · last replaced {r["pushed"]:%d %b %Y}</title></rect>'
            )
            # label inside the part of the plank the hull actually shows
            a, b = max(x, left + 6), min(x + length, right - 6)
            vis = b - a
            name = r["name"] if len(r["name"]) * 6.1 < vis - 10 else r["name"][: max(0, int((vis - 16) / 6.1))] + "…"
            if vis > 46:
                labels.append(f'<text x="{(a + b) / 2:.1f}" y="{y + sh / 2 + 3.8:.1f}" fill="{tc}" font-family="{SANS}" font-size="10.5" text-anchor="middle">{esc(name)}</text>')
            x += length
    pts = [(STERN, SHEER)] + [(hull_x(y)[0], y) for y in range(SHEER, KEEL + 1, 6)]
    rpts = [(hull_x(y)[1], y) for y in range(KEEL, SHEER - 1, -6)] + [(BOW, SHEER)]
    hull = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts + rpts) + " Z"

    fresh = sum((now - r["pushed"]).days <= 30 for r in repos)
    stale = sum((now - r["pushed"]).days > 365 for r in repos)
    mast = 430
    sh = (KEEL - SHEER) / STRAKES
    return f"""<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The Ship of Theseus drawn from my repositories: {len(repos)} planks, {fresh} replaced in the last 30 days, {stale} untouched for a year.">
<defs><clipPath id="hull"><path d="{hull}"/></clipPath></defs>
<line x1="{mast}" y1="14" x2="{mast}" y2="{SHEER}" stroke="{c['ink']}" stroke-width="3"/>
<path d="M{mast + 8} 24 L{mast + 8} 176 L{mast + 300} 176 Z" fill="{c['timber']}" stroke="{c['ink']}" stroke-width="1.2"/>
<path d="M{mast - 8} 40 L{mast - 8} 176 L{mast - 190} 176 Z" fill="{c['timber']}" stroke="{c['ink']}" stroke-width="1.2"/>
<text font-family="{SANS}" fill="{c['ink']}">
  <tspan x="{mast + 22}" y="118" font-size="30" font-weight="700" fill="{c['accent']}">{len(repos)}</tspan><tspan font-size="13" dx="6">planks</tspan>
  <tspan x="{mast + 22}" y="142" font-size="13"><tspan font-weight="700" fill="{c['accent']}">{fresh}</tspan> replaced in the last 30 days</tspan>
  <tspan x="{mast + 22}" y="162" font-size="13"><tspan font-weight="700">{stale}</tspan> untouched for a year</tspan>
</text>
<text x="{mast - 22}" y="162" font-family="{SANS}" font-size="11.5" fill="{c['mute']}" text-anchor="end">rebuilt {now:%d %b %Y}</text>
<g clip-path="url(#hull)">{''.join(planks)}{''.join(labels)}</g>
<path d="{hull}" fill="none" stroke="{c['ink']}" stroke-width="2"/>
<line x1="0" y1="{SHEER + 4 * sh:.1f}" x2="{W}" y2="{SHEER + 4 * sh:.1f}" stroke="{c['accent']}" stroke-width="1" stroke-dasharray="7 6" opacity=".55"/>
</svg>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--user", required=True)
    ap.add_argument("--out", default="assets/ship")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    args = ap.parse_args()
    repos = fetch(args.user, args.token)
    now = dt.datetime.now(dt.timezone.utc)
    for theme in THEMES:
        path = f"{args.out}-{theme}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ship(repos, theme, now))
        print(f"wrote {path} ({len(repos)} planks)")


if __name__ == "__main__":
    main()
