"""Create an editable linear time-series SVG from verified observations."""
import csv
import math
from pathlib import Path
import sys
from html import escape


def chart(path, unit, baseline):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    points = [(float(r["seconds"]), float(r["value"]) if r["value"].strip() else None) for r in rows]
    values = [y for _, y in points if y is not None]
    if len(points) < 2 or not values or not unit.strip():
        raise ValueError("Provide timed measurements and units")
    if not all(math.isfinite(v) for v in values + [baseline] + [t for t, _ in points]):
        raise ValueError("Nonfinite data")
    if any(a[0] >= b[0] for a, b in zip(points, points[1:])):
        raise ValueError("Seconds must strictly increase")
    low, high = min(values+[baseline]), max(values+[baseline])
    pad = (high-low)*0.12 or max(abs(low)*0.1, 1)
    low, high = low-pad, high+pad
    first, last = points[0][0], points[-1][0]

    def ypixel(value):
        return 860-(value-low)/(high-low)*660

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 1080" width="2400" height="1080">',
           '<g font-family="sans-serif" font-size="56" fill="#20201f">',
           f'<text x="420" y="90">{escape(unit)}</text>',
           f'<text x="420" y="990">{first:.10g} s</text>',
           f'<text x="1900" y="990" text-anchor="end">{last:.10g} s</text>']
    for v in (low, high):
        y = ypixel(v)
        svg += [f'<path d="M420 {y}H1900" stroke="#999" stroke-width="2"/>',
                f'<text x="385" y="{y+18}" text-anchor="end">{v:.8g}</text>']
    y = ypixel(baseline)
    svg += [f'<path id="baseline" d="M420 {y}H1900" stroke="#555" stroke-width="4" stroke-dasharray="18 16"/>',
            f'<text x="1940" y="{y-18}">Baseline</text>',
            f'<text x="1940" y="{y+50}">{baseline:.8g}</text>']
    line, marks, command = [], [], "M"
    for i, (t, value) in enumerate(points):
        if value is None:
            command = "M"
            continue
        x, y = 420+1480*(t-first)/(last-first), ypixel(value)
        line.append(f"{command}{x} {y}")
        command = "L"
        marks.append(f'<circle id="sample-{i}" cx="{x}" cy="{y}" r="10"/>')
    svg.append(f'<path id="trace" d="{" ".join(line)}" fill="none" stroke="#20201f" stroke-width="6"/>')
    return "\n".join(svg + marks + ["</g></svg>"])


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit("Use plot.py data.csv unit baseline new.svg")
    result = chart(Path(sys.argv[1]), sys.argv[2], float(sys.argv[3]))
    with Path(sys.argv[4]).open("x", encoding="utf-8") as output:
        output.write(result)
