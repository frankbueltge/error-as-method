"""Build face-data.js from people/, makers/ (copied into the experiment) and results.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from code import code, COUNTED
FE = lambda m: [int(code(m)[f]) for f in COUNTED]
R = json.load(open("results.json"))
thirty = [json.loads(l) for l in open("people/thirty.jsonl")]
M = {}
for m in sorted(os.listdir("makers")):
    F = os.path.join("makers", m)
    if not os.path.isdir(F): continue
    msgs = [x["message"] for x in json.load(open(os.path.join(F, "messages-v2.json")))]
    M[m] = {"msgs": msgs, "f": [FE(x) for x in msgs], "est": R["makers"][m]["estimates"], "made": R["makers"][m]["made"]}
    if os.path.exists(os.path.join(F, "spec.json")):
        M[m]["spec"] = json.load(open(os.path.join(F, "spec.json")))
data = {"people": R["people_300"], "people30": R["people_30"],
        "commits": [{"n": r["n"], "repo": r["repo"], "hash": r["hash"], "lang": r["language"], "date": r["date"][:10],
                     "files": r["files"][:6], "nfiles": len(r["files"]), "msg": r["original_message"], "f": FE(r["original_message"])} for r in thirty],
        "makers": M, "paired": json.load(open("paired.json")), "feats": COUNTED}
open("face-data.js", "w").write("window.SL=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
print(os.path.getsize("face-data.js"))
