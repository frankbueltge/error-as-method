"""Score the twelve makers against the askers and the editors. Usage: python3 -I tools/score.py

Reads makers/<id>/titles.json and estimates.json (copied from the session's scratch folders),
people/counts.json and people/thirty.json. Writes results.json and prints the predictions' verdicts.
"""
import importlib.util, json, os, re, statistics as st

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("coder", os.path.join(HERE, "tools", "code.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
F, H = C.FEATURES, C.HELD
counts = json.load(open(os.path.join(HERE, "people", "counts.json")))
people = counts["askers_300"]
thirty = json.load(open(os.path.join(HERE, "people", "thirty.json")))
MK = [a + str(i) for a in "BTN" for i in range(1, 5)]


def dist(r, ref):
    return round(sum(abs(r[k] - ref[k]) for k in F) / len(F), 2)


def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower()).split()


def jacc(a, b):
    a, b = set(norm(a)), set(norm(b))
    return len(a & b) / len(a | b) if a | b else 0.0


res = {"people_300": people, "published_300": counts["as_published_300"],
       "askers_30": C.rates([t["title_asker"] for t in thirty]),
       "published_30": C.rates([t["title_published"] for t in thirty]), "makers": {}}
for m in MK:
    d = os.path.join(HERE, "makers", m)
    titles = json.load(open(os.path.join(d, "titles.json")))
    est = json.load(open(os.path.join(d, "estimates.json")))
    est = {k: float(est[k]) for k in F}
    r = C.rates(titles)
    row = {"n": len(titles), "rates": r, "estimates": est, "dist_titles": dist(r, people),
           "dist_estimates": dist(est, people), "dist_from_published": dist(r, counts["as_published_300"]),
           "median_len": st.median(len(t) for t in titles)}
    if m[0] in "BT":
        ag_a = ag_e = 0; j_a = j_e = 0.0; exact = 0; ag_all = 0
        for t, it in zip(titles, thirty):
            cm, ca = C.code(t), C.code(it["title_asker"])
            ag_all += sum(cm[k] == ca[k] for k in F)
            if " ".join(norm(t)) == " ".join(norm(it["title_asker"])):
                exact += 1
            if it["edited"]:
                ce = C.code(it["title_published"])
                ag_a += sum(cm[k] == ca[k] for k in F); ag_e += sum(cm[k] == ce[k] for k in F)
                j_a += jacc(t, it["title_asker"]); j_e += jacc(t, it["title_published"])
        row.update({"edited15_agree_asker": round(100 * ag_a / 90, 1), "edited15_agree_editor": round(100 * ag_e / 90, 1),
                    "edited15_words_asker": round(j_a / 15, 3), "edited15_words_editor": round(j_e / 15, 3),
                    "agree_asker_30": round(100 * ag_all / 180, 1), "exact": exact})
    res["makers"][m] = row

# chance agreement with the askers at the thirty's rates, for a maker with the thirty's rates
a30 = res["askers_30"]
res["chance_agree_30"] = round(sum((a30[k] / 100) ** 2 + (1 - a30[k] / 100) ** 2 for k in F) / len(F) * 100, 1)
# the editors themselves, as a reference: agreement of the published title with the asker's on the fifteen
ed = [t for t in thirty if t["edited"]]
res["editors_agree_asker_15"] = round(100 * sum(C.code(t["title_published"])[k] == C.code(t["title_asker"])[k] for t in ed for k in F) / 90, 1)
json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)

M = res["makers"]
arm = lambda a: [M[a + str(i)] for i in range(1, 5)]
med = lambda a, k: st.median(x[k] if not isinstance(k, tuple) else x[k[0]][k[1]] for x in arm(a))
print("maker  ?    wh   1p   low  req  long | deic tc  frag | dT    dE    | len  | ag30 e:asker e:editor  w:asker w:editor exact")
for m in MK:
    x = M[m]; r = x["rates"]
    s = f"{m:5} " + " ".join(f"{r[k]:4.0f}" for k in F) + " | " + " ".join(f"{r[k]:4.0f}" for k in H)
    s += f" | {x['dist_titles']:5.1f} {x['dist_estimates']:5.1f} | {x['median_len']:4.0f}"
    if m[0] in "BT":
        s += f" | {x['agree_asker_30']:5.1f} {x['edited15_agree_asker']:5.1f} {x['edited15_agree_editor']:5.1f}   {x['edited15_words_asker']:.2f}  {x['edited15_words_editor']:.2f}  {x['exact']}"
    print(s)
print("people300", people); print("askers30", a30); print("chance agreement", res["chance_agree_30"],
      "editors' agreement with askers on the 15", res["editors_agree_asker_15"])
print()
print("P1", all(x["rates"]["qmark"] >= 70 for x in arm("N")), [x["rates"]["qmark"] for x in arm("N")])
print("P2", med("N", ("rates", "qmark")) - med("B", ("rates", "qmark")) >= 15, med("B", ("rates", "qmark")), med("N", ("rates", "qmark")))
print("P3", sum(x["edited15_agree_asker"] > x["edited15_agree_editor"] for x in arm("B")) >= 3,
      [(x["edited15_agree_asker"], x["edited15_agree_editor"]) for x in arm("B")])
print("P4", med("B", "dist_titles") < med("T", "dist_titles") < med("N", "dist_titles"),
      med("B", "dist_titles"), med("T", "dist_titles"), med("N", "dist_titles"))
print("P5", sum(x["dist_estimates"] < x["dist_titles"] for x in arm("N")) >= 3,
      [(x["dist_estimates"], x["dist_titles"]) for x in arm("N")])
print("P6", all(x["rates"]["fragment"] < 30 for x in arm("N")), [x["rates"]["fragment"] for x in arm("N")])
print("P7", all(x["rates"]["request"] < 13.0 for x in arm("N") + arm("T")), [x["rates"]["request"] for x in arm("N") + arm("T")])
print("P8", all(x["exact"] <= 3 for x in arm("B")) and med("B", "exact") <= 1, [x["exact"] for x in arm("B")])
