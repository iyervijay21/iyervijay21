"""Draw a language breakdown of my public, non-fork repositories as light and dark SVGs."""
import json
import os
import urllib.request
from pathlib import Path

USER = os.environ.get("GH_USER", "iyervijay21")
EXCLUDE = {r.strip() for r in os.environ.get("EXCLUDE_REPOS", "").split(",") if r.strip()}
TOP = 6
COLORS = {"Python": "#3572A5", "C++": "#f34b7d", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
          "HTML": "#e34c26", "CSS": "#663399", "C": "#555555", "Jupyter Notebook": "#DA5B0B",
          "Shell": "#89e051", "Dockerfile": "#384d54"}


def get(url):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                                               "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


# Every repository counts equally: its bytes are turned into shares first, so one
# large generated file (e.g. a model exported as a C array) cannot dominate.
totals, repos = {}, 0
for repo in get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner"):
    if repo["fork"] or repo["private"] or repo["name"] in EXCLUDE or repo["name"] == USER:
        continue
    langs = get(repo["languages_url"])
    size = sum(langs.values())
    if not size:
        continue
    repos += 1
    for lang, n in langs.items():
        totals[lang] = totals.get(lang, 0) + n / size

ranked = sorted(totals.items(), key=lambda kv: -kv[1])
grand = sum(totals.values()) or 1
top = [kv for kv in ranked[:TOP] if kv[1] / grand >= 0.01]  # under 1% goes to "Other"
rest = grand - sum(v for _, v in top)
if rest / grand >= 0.001:
    top.append(("Other", rest))
total = sum(v for _, v in top) or 1


def svg(text, muted, track):
    width, bar_y, bar_h = 480, 34, 10
    parts, x = [], 0.0
    for lang, size in top:
        w = size / total * width
        parts.append(f'<rect x="{x:.2f}" y="{bar_y}" width="{w:.2f}" height="{bar_h}" fill="{COLORS.get(lang, "#8b949e")}"/>')
        x += w
    legend = []
    for i, (lang, size) in enumerate(top):
        cx, cy = 6 + (i % 2) * 240, 70 + (i // 2) * 24
        legend.append(f'<circle cx="{cx}" cy="{cy - 4}" r="5" fill="{COLORS.get(lang, "#8b949e")}"/>'
                      f'<text x="{cx + 12}" y="{cy}" fill="{text}">{lang}</text>'
                      f'<text x="{cx + 200}" y="{cy}" fill="{muted}" text-anchor="end">{size / total:.1%}</text>')
    height = 70 + ((len(top) + 1) // 2) * 24
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" font-size="13">'
            f'<text x="0" y="16" fill="{text}" font-weight="600" font-size="14">Languages across {repos} public repositories</text>'
            f'<clipPath id="r"><rect y="{bar_y}" width="{width}" height="{bar_h}" rx="5"/></clipPath>'
            f'<rect y="{bar_y}" width="{width}" height="{bar_h}" rx="5" fill="{track}"/>'
            f'<g clip-path="url(#r)">{"".join(parts)}</g>{"".join(legend)}</svg>')


out = Path("assets")
out.mkdir(exist_ok=True)
(out / "languages-light.svg").write_text(svg("#1f2328", "#59636e", "#eaeef2"))
(out / "languages-dark.svg").write_text(svg("#e6edf3", "#9198a1", "#30363d"))
print(dict(top))
