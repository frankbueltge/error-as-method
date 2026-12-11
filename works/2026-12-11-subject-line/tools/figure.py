"""figure.svg: per arm, agreement with the person's message for the same commit (against chance), the mean distance
of the made shares from the 300, and issue numbers made where the person wrote none."""
import json, statistics as st
R = json.load(open("results.json")); P = R["paired"]
col = {"A": "#7a5c99", "E": "#3f7a4a", "D": "#b2441f"}
lab = {"A": "A · wrote, then estimated", "E": "E · estimated, then wrote", "D": "D · wrote to dice from own estimates"}
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 300" font-family="Georgia,serif" font-size="13">',
     '<rect width="860" height="300" fill="#f3f1ec"/>',
     '<text x="20" y="26" font-size="15" fill="#1d2023">Agreement with the person\'s message, same commit</text>',
     '<text x="560" y="26" font-size="15" fill="#1d2023">Off the archive\'s count</text>']
x0, w = 20, 420
for i, a in enumerate("AED"):
    y = 50 + i * 70; v = P["arms"][a]["agreement"]
    d = st.mean(R["makers"][f"{a}{k}"]["d_made_people"] for k in range(1, 5))
    n = P["arms"][a]["refs_where_person_has_none"]
    o.append(f'<text x="{x0}" y="{y}" fill="{col[a]}" font-weight="bold">{lab[a]}</text>')
    o.append(f'<rect x="{x0}" y="{y+8}" width="{w}" height="24" fill="none" stroke="#c9c2b5"/>')
    o.append(f'<rect x="{x0}" y="{y+8}" width="{w*v/100:.1f}" height="24" fill="{col[a]}"/>')
    o.append(f'<text x="{x0+w+8}" y="{y+25}" fill="#1d2023">{v:.1f} %</text>')
    o.append(f'<text x="560" y="{y+25}" fill="#1d2023">{d:.1f} points on average · {n} invented issue number{"s" if n!=1 else ""}</text>')
cx = x0 + w * P["chance_agreement"] / 100
o.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="52" y2="248" stroke="#1d2023" stroke-dasharray="4 3"/>')
o.append(f'<text x="{cx-4:.1f}" y="266" text-anchor="end" fill="#1d2023">chance at the thirty\'s rates: {P["chance_agreement"]} %</text>')
o.append('<text x="20" y="290" font-size="11" fill="#5d6468">12 machine makers × 30 real commits (CommitChronicle); six mechanically coded features; the archive\'s count from 300 commits.</text>')
o.append('</svg>')
open("figure.svg", "w").write("\n".join(o))
