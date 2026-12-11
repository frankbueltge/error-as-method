"""Score experiment 64. Usage: python3 tools/score.py MAKERS_DIR  (run from the experiment folder)
Writes results.json and prints the predictions' tests."""
import json, os, sys, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
from code import code, shares, COUNTED, HELD

root = sys.argv[1]
people = [json.loads(l) for l in open("people/frame-300.jsonl")]
thirty = [json.loads(l) for l in open("people/thirty.jsonl")]
P = shares([r["original_message"] for r in people])
P30 = shares([r["original_message"] for r in thirty])
dist = lambda a, b, ks: round(sum(abs(a[k] - b[k]) for k in ks) / len(ks), 1)

makers = {}
for arm in "AED":
    for i in range(1, 5):
        m = f"{arm}{i}"; F = os.path.join(root, m)
        v1 = [x["message"] for x in json.load(open(os.path.join(F, "messages-v1.json")))]
        v2 = [x["message"] for x in json.load(open(os.path.join(F, "messages-v2.json")))]
        est = json.load(open(os.path.join(F, "estimates.json")))
        est = {k: float(est[k]) for k in COUNTED}
        S = shares(v2)
        rec = {"made": S, "made_v1": shares(v1), "estimates": est,
               "revised": sum(a != b for a, b in zip(v1, v2)),
               "d_made_people": dist(S, P, COUNTED), "d_est_people": dist(est, P, COUNTED),
               "d_made_est": dist(S, est, COUNTED), "d_held_people": dist(S, P, HELD),
               "d_made_people30": dist(S, P30, COUNTED)}
        if arm == "D":
            spec = json.load(open(os.path.join(F, "spec.json")))
            cells = [code(msg)[f] == s[f] for msg, s in zip(v2, spec) for f in COUNTED]
            rec["spec_match"] = round(100 * sum(cells) / len(cells), 1)
            rec["spec_shares"] = {f: round(100 * sum(s[f] for s in spec) / 30, 1) for f in COUNTED}
        makers[m] = rec

def arm(a): return [makers[f"{a}{i}"] for i in range(1, 5)]
med = lambda xs: st.median(xs)
tests = {}
tests["P1"] = sum(r["d_made_people"] > r["d_est_people"] for r in arm("A"))
tests["P2"] = sum(r["d_made_est"] > 10 for r in arm("E"))
tests["P3"] = (med([r["d_made_people"] for r in arm("E")]), med([r["d_made_people"] for r in arm("A")]))
dc = [c for r in arm("D") for c in [r["spec_match"]]]
tests["P4"] = round(sum(dc) / 4, 1)
tests["P5_pastger"] = {a: round(sum(r["made"]["pastger"] for r in arm(a)) / 4, 1) for a in "AED"}
tests["P5_held"] = {a: med([r["d_held_people"] for r in arm(a)]) for a in "AED"}
tests["P6"] = sum(r["made"]["lower"] < P["lower"] for r in arm("A") + arm("E"))
allest = list(makers.values())
medest = {k: med([r["estimates"][k] for r in allest]) for k in COUNTED}
tests["P7"] = {"median_estimates": medest, "within10": sum(abs(medest[k] - P[k]) <= 10 for k in COUNTED)}
tests["P8"] = sum(r["made"]["median_subject_chars"] > P30["median_subject_chars"] for r in allest)
out = {"people_300": P, "people_30": P30, "makers": makers, "tests": tests}
json.dump(out, open("results.json", "w"), indent=1)
print(json.dumps(tests, indent=1))
for m, r in makers.items():
    print(m, "made", {k: r["made"][k] for k in COUNTED + HELD}, "medchars", r["made"]["median_subject_chars"])
    print("   est", r["estimates"], "d(made,people)", r["d_made_people"], "d(est,people)", r["d_est_people"],
          "d(made,est)", r["d_made_est"], "held", r["d_held_people"], "rev", r["revised"], r.get("spec_match", ""))
