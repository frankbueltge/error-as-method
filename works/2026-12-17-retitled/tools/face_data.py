"""Write face-data.js for the face: the thirty (body excerpt, attribution, asker's title, editor's title,
twelve makers' titles), the counts, and every maker's rates. Usage: python3 -I tools/face_data.py"""
import json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
thirty = json.load(open(os.path.join(HERE, "people", "thirty.json")))
res = json.load(open(os.path.join(HERE, "results.json")))
MK = [a + str(i) for a in "BTN" for i in range(1, 5)]
titles = {m: json.load(open(os.path.join(HERE, "makers", m, "titles.json"))) for m in MK}
items = []
for it in thirty:
    body = it["body"]
    if len(body) > 700:
        body = body[:700].rsplit(" ", 1)[0] + " …"
    items.append({"n": it["n"], "link": it["link"], "owner": it["owner"], "licence": it["licence"],
                  "edited": it["edited"], "tags": it["tags"], "body": body,
                  "asker": it["title_asker"], "editor": it["title_published"] if it["edited"] else None,
                  "makers": {m: titles[m][it["n"] - 1] for m in MK}})
out = {"items": items, "people": res["people_300"], "published": res["published_300"],
       "makers": {m: {"rates": res["makers"][m]["rates"], "estimates": res["makers"][m]["estimates"]} for m in MK},
       "N_titles": {m: titles[m] for m in MK if m[0] == "N"}}
with open(os.path.join(HERE, "face-data.js"), "w") as f:
    f.write("window.RETITLED=" + json.dumps(out, ensure_ascii=False) + ";\n")
print("ok", os.path.getsize(os.path.join(HERE, "face-data.js")))
