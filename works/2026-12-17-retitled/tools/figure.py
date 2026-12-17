"""figure.svg: per feature, the askers' 300, the published 300, and the median maker of each arm. Usage: python3 -I tools/figure.py"""
import json, os, statistics as st

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r = json.load(open(os.path.join(HERE, "results.json")))
F = [("qmark", "ends with ?"), ("wh_open", "opens as a question"), ("first_pers", "I / my / we"),
     ("lower", "lowercase start"), ("request", "help / please / identify"), ("long", "over 60 characters"),
     ("fragment", "label, not a question (held out)")]
col = {"B": "#3d7a3a", "T": "#8a6d1f", "N": "#7a3d72"}
x0, x1 = 230, 650
X = lambda v: x0 + (x1 - x0) * v / 100
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 420" font-family="system-ui,sans-serif">',
       '<rect width="680" height="420" fill="#f6f4ee"/>',
       '<text x="10" y="22" font-size="14" fill="#1d1c19">Askers\' first titles (orange), the same titles as published after other users\' edits (blue dashed),</text>',
       '<text x="10" y="40" font-size="14" fill="#1d1c19">and the median of four machine makers per arm: read the question (B), tags only (T), nothing (N)</text>']
for v in (0, 25, 50, 75, 100):
    out.append(f'<line x1="{X(v)}" x2="{X(v)}" y1="56" y2="392" stroke="#d8d3c6"/><text x="{X(v)}" y="408" font-size="11" text-anchor="middle" fill="#6b675e">{v} %</text>')
for i, (k, lab) in enumerate(F):
    y = 76 + i * 46
    out.append(f'<text x="10" y="{y + 4}" font-size="13" fill="#1d1c19">{lab}</text>')
    out.append(f'<line x1="{X(r["people_300"][k])}" x2="{X(r["people_300"][k])}" y1="{y - 18}" y2="{y + 18}" stroke="#a8461f" stroke-width="3"/>')
    out.append(f'<line x1="{X(r["published_300"][k])}" x2="{X(r["published_300"][k])}" y1="{y - 18}" y2="{y + 18}" stroke="#2f5d8a" stroke-width="3" stroke-dasharray="4 3"/>')
    for j, a in enumerate("BTN"):
        v = st.median(r["makers"][a + str(n)]["rates"][k] for n in range(1, 5))
        out.append(f'<circle cx="{X(v)}" cy="{y - 10 + j * 10}" r="4.5" fill="{col[a]}"/><text x="{X(v) + 8}" y="{y - 6 + j * 10}" font-size="10" fill="{col[a]}">{a}</text>')
out.append("</svg>")
open(os.path.join(HERE, "figure.svg"), "w").write("\n".join(out))
print("ok")
