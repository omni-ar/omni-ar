#!/usr/bin/env python3
"""
activity.py: draws the contribution graph (daily contributions, last 31 days)
in the profile's own colours, light and dark.

Replaces github-readme-activity-graph.vercel.app, whose public instance is
switched off (HTTP 402, DEPLOYMENT_DISABLED). Data comes from GitHub's GraphQL
API when a token is available (the workflow passes one), otherwise from the
public github-contributions-api.jogruber.de mirror.

Usage:
    python scripts/activity.py --user omni-ar --out assets/activity
    (writes assets/activity-light.svg and assets/activity-dark.svg)

Requires: requests
"""
import argparse
import datetime as dt
import os

import requests

THEMES = {
    "light": {"ink": "#24292F", "mute": "#57606A", "grid": "#D0D7DE", "accent": "#0598BC"},
    "dark": {"ink": "#E6EDF3", "mute": "#8B949E", "grid": "#30363D", "accent": "#00D9FF"},
}
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
DAYS = 31

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }"""


def fetch(user, token):
    """Returns ([(date, count), ...] oldest first, total over the last year)."""
    if token:
        r = requests.post(
            "https://api.github.com/graphql",
            json={"query": QUERY, "variables": {"login": user}},
            headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-activity"},
            timeout=20,
        )
        if r.ok and "errors" not in r.json():
            cal = r.json()["data"]["user"]["contributionsCollection"]["contributionCalendar"]
            days = [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
            return days, cal["totalContributions"]
    r = requests.get(f"https://github-contributions-api.jogruber.de/v4/{user}?y=last", timeout=20)
    r.raise_for_status()
    data = r.json()
    return [(d["date"], d["count"]) for d in data["contributions"]], data["total"]["lastYear"]


def svg(days, total, theme):
    c = THEMES[theme]
    W, H = 640, 230
    L, R, T, B = 40, 10, 58, 190  # plot box
    counts = [n for _, n in days]
    top = max(4, max(counts))
    # square-root scale so one big day doesn't flatten the rest; labels show true counts
    ypos = lambda v: B - ((v / top) ** 0.5) * (B - T)
    step = (W - L - R) / (len(days) - 1)
    pts = [(L + i * step, ypos(n)) for i, n in enumerate(counts)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"{L},{B} {line} {W - R},{B}"
    out = [
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" '
        f'aria-label="Contribution graph: {sum(counts)} contributions in the last {DAYS} days, {total} in the last year">',
        "<style>.trace{stroke-dasharray:3000;animation:draw 1.6s cubic-bezier(.6,0,.2,1) both}"
        "@keyframes draw{from{stroke-dashoffset:3000}to{stroke-dashoffset:0}}"
        "@media (prefers-reduced-motion: reduce){*{animation:none!important}}</style>",
        f'<text x="0" y="24" fill="{c["ink"]}" font-family="{SANS}" font-size="18" font-weight="600">'
        f'<tspan fill="{c["accent"]}">{sum(counts)}</tspan> contributions in the last {DAYS} days</text>',
        f'<text x="{W}" y="24" fill="{c["mute"]}" font-family="{SANS}" font-size="13" text-anchor="end">'
        f'<tspan fill="{c["accent"]}" font-weight="600">{total:,}</tspan> in the last year</text>',
    ]
    for k in range(5):  # gridlines at true counts, evenly spaced on the root scale
        v = round(top * (k / 4) ** 2)
        y = ypos(v)
        out.append(f'<line x1="{L}" y1="{y:.1f}" x2="{W - R}" y2="{y:.1f}" stroke="{c["grid"]}" stroke-width="1" stroke-dasharray="2 4"/>')
        out.append(f'<text x="{L - 10}" y="{y + 3.5:.1f}" fill="{c["mute"]}" font-family="{MONO}" font-size="10" text-anchor="end">{v}</text>')
    out.append(f'<text x="{W - R}" y="{T - 8}" fill="{c["mute"]}" font-family="{MONO}" font-size="9.5" text-anchor="end">√ scale</text>')
    out.append(f'<polygon points="{area}" fill="{c["accent"]}" fill-opacity="0.16"/>')
    out.append(f'<polyline class="trace" points="{line}" fill="none" stroke="{c["accent"]}" stroke-width="2" stroke-linejoin="round"/>')
    for x, y in pts:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{c["ink"]}"/>')
    for i, (date, _) in enumerate(days):  # x labels weekly, plus the last day
        last = i == len(days) - 1
        if last or (i % 7 == 0 and len(days) - 1 - i >= 4):
            d = dt.date.fromisoformat(date)
            anchor = "end" if last else ("start" if i == 0 else "middle")
            out.append(f'<text x="{L + i * step:.1f}" y="{B + 22}" fill="{c["mute"]}" font-family="{MONO}" font-size="10" text-anchor="{anchor}">{d.day} {d.strftime("%b")}</text>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--user", required=True)
    ap.add_argument("--out", default="assets/activity")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    args = ap.parse_args()
    days, total = fetch(args.user, args.token)
    today = dt.date.today().isoformat()
    days = [d for d in days if d[0] <= today][-DAYS:]
    for theme in THEMES:
        path = f"{args.out}-{theme}.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg(days, total, theme))
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
