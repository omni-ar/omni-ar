#!/usr/bin/env python3
"""
masthead.py: my name, large, on a narrow canvas so it stays readable when
GitHub shrinks it on phones. (The ship below it is drawn by ship.py.)

Usage:
    python scripts/masthead.py --out assets
"""
import argparse

INK = {"light": "#24292F", "dark": "#E6EDF3"}
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="assets")
    args = ap.parse_args()
    for t, ink in INK.items():
        svg = f"""<svg viewBox="0 0 560 84" width="560" height="84" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Arjit Tripathi">
<text x="0" y="66" fill="{ink}" font-family="{SANS}" font-size="68" font-weight="700" letter-spacing="-1.6">Arjit Tripathi</text>
</svg>
"""
        with open(f"{args.out}/masthead-{t}.svg", "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"wrote {args.out}/masthead-{t}.svg")


if __name__ == "__main__":
    main()
