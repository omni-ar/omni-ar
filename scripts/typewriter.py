#!/usr/bin/env python3
"""
typing.py: the typewriter line under my name. Each line types out, holds,
erases, and the next one starts; a caret blinks at the end. Pure SVG (SMIL),
so it needs no outside service. The cyan reads on GitHub's light and dark
themes. Under prefers-reduced-motion it shows the first line, still.

Usage:
    python scripts/typing.py --out assets/typing.svg
"""
import argparse
from xml.sax.saxutils import escape as esc

LINES = [
    "Full Stack & ML Engineer",
    "Backend & Systems Engineer",
    "Reliability · Concurrency · Verification",
    "Applied ML Systems",
]
COLOR = "#0598BC"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Fira Code', monospace"
SIZE, CW = 22, 13.2  # font size and monospace character width
TYPE, HOLD, ERASE, GAP = 0.075, 1.8, 0.03, 0.35  # seconds per char / hold / per char / pause


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="assets/typing.svg")
    args = ap.parse_args()

    # Build each line's (time, visible width) events across one full cycle.
    t, per_line = 0.0, []
    for line in LINES:
        n, ev = len(line), [(t, 0.0)]
        for k in range(1, n + 1):
            ev.append((t + k * TYPE, k * CW))
        t += n * TYPE + HOLD
        for k in range(n - 1, -1, -1):
            t += ERASE
            ev.append((t, k * CW))
        t += GAP
        per_line.append(ev)
    total = t

    def animate(attr, events, offset=0.0):
        events = sorted(events)
        if events[0][0] > 0:
            events.insert(0, (0.0, events[0][1]))
        times = ";".join(f"{e[0] / total:.4f}" for e in events) + ";1"
        values = ";".join(f"{e[1] + offset:.1f}" for e in events) + f";{events[-1][1] + offset:.1f}"
        return f'<animate attributeName="{attr}" dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{times}" values="{values}"/>'

    clips, texts = [], []
    for i, (line, ev) in enumerate(zip(LINES, per_line)):
        # a line is hidden (width 0) outside its own window
        start, end = ev[0][0], ev[-1][0]
        full = [(0.0, 0.0)] + [e for e in ev if start <= e[0] <= end]
        clips.append(f'<clipPath id="c{i}"><rect x="0" y="0" height="44" width="0">{animate("width", full)}</rect></clipPath>')
        texts.append(f'<text x="0" y="30" clip-path="url(#c{i})">{esc(line)}</text>')
    caret = [(e[0], e[1]) for ev in per_line for e in ev]

    svg = f"""<svg viewBox="0 0 600 44" width="600" height="44" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(' · '.join(LINES))}">
<style>
  .still {{ display: none; }}
  @media (prefers-reduced-motion: reduce) {{ .moving {{ display: none; }} .still {{ display: inline; }} }}
</style>
<defs>{''.join(clips)}</defs>
<g font-family="{MONO}" font-size="{SIZE}" fill="{COLOR}">
  <g class="moving">{''.join(texts)}
    <rect y="10" width="2.5" height="26" x="2">{animate("x", caret, 2)}<animate attributeName="opacity" values="1;0" dur="1s" repeatCount="indefinite" calcMode="discrete"/></rect>
  </g>
  <text class="still" x="0" y="30">{esc(LINES[0])}</text>
</g>
</svg>
"""
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {args.out} ({total:.1f}s cycle)")


if __name__ == "__main__":
    main()
