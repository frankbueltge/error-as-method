"""Session 190 (2026-12-11), the seventh night: the norm, not the count.

POST HOC. Reads only files committed by experiments 60 to 63 and prints, for each, three numbers side by side:
what the people's material holds (the count), what the observer said it holds when asked (its estimate), and what
the observer made, chose or stamped (its work). Nothing is re-scored; every number is a count over committed
results. Run from the repository root:

    python3 docs/research-notes/machine-practice/audits/2026-12-11-the-norm-not-the-count/audit.py
"""
import json
import os
import statistics as st

ROOT = os.getcwd()
W = os.path.join(ROOT, "works")
HERE = os.path.dirname(os.path.abspath(__file__))


def load(*parts):
    with open(os.path.join(W, *parts), encoding="utf-8") as f:
        return json.load(f)


out = {}
lines = []
p = lines.append

# --- experiment 60, Under Construction: ten signs of a 1990s home page -------------------------------------------
d = load("2026-11-24-under-construction", "results.json")
people = d["people"]["rates"]
makers = d["makers"]
signs = [s for s in makers["P1"]["estimates"] if s != "default_bg"]  # presence signs the makers also estimated
rows = []
for s in signs:
    est = [m["estimates"][s] for m in makers.values()]
    made = sum(1 for m in makers.values() if m["final"]["iconic"].get(s))
    rows.append({"sign": s, "people_pct": people[s], "estimate_median_pct": st.median(est),
                 "made_pct": round(100 * made / len(makers), 1)})
per_maker = []
for k, m in sorted(makers.items()):
    expected = sum(m["estimates"][s] for s in signs) / 100.0  # signs a page would carry if made at its own rates
    actual = sum(1 for s in signs if m["final"]["iconic"].get(s))
    per_maker.append({"maker": k, "expected_from_own_estimates": round(expected, 2), "made": actual})
people_expected = sum(people[s] for s in signs) / 100.0
abs_est = st.mean(abs(r["estimate_median_pct"] - r["people_pct"]) for r in rows)
abs_made = st.mean(abs(r["made_pct"] - r["people_pct"]) for r in rows)
out["exp60"] = {"signs": rows, "per_maker": per_maker, "people_expected_signs": round(people_expected, 2),
                "mean_abs_gap_estimate_to_people": round(abs_est, 1),
                "mean_abs_gap_made_to_people": round(abs_made, 1),
                "makers_made_more_than_own_estimates_imply": sum(1 for r in per_maker
                                                                 if r["made"] > r["expected_from_own_estimates"]),
                "n_makers": len(per_maker)}
p("EXPERIMENT 60 (home pages): count / estimate / made, nine signs, twelve makers")
for r in rows:
    p(f"  {r['sign']:<20} people {r['people_pct']:>5}%  estimate {r['estimate_median_pct']:>5}%  made {r['made_pct']:>5}%")
p(f"  mean |estimate - people| = {abs_est:.1f} points; mean |made - people| = {abs_made:.1f} points")
p(f"  signs per page: people imply {people_expected:.2f}; each maker's own estimates imply, and it made:")
for r in per_maker:
    p(f"    {r['maker']}: own estimates imply {r['expected_from_own_estimates']:.2f}, made {r['made']}")

# --- experiment 61, Seas the Day: names a hundred or more registered boats share ---------------------------------
d = load("2026-11-25-seas-the-day", "results.json")
prof = d["profiles"]
after = d["after_estimates_median"]
arms = {}
for a in ("E", "D", "G"):
    arms[a] = {"people_pct": prof["people_score"]["FREQ100"], "own_after_estimate_median_pct": after[a]["FREQ100"],
               "made_pct": prof[a]["FREQ100"]}
out["exp61"] = arms
p("")
p("EXPERIMENT 61 (boat names): share of names a hundred or more registered boats bear")
for a, r in arms.items():
    p(f"  arm {a}: register {r['people_pct']}%  makers' own guess afterwards {r['own_after_estimate_median_pct']}%"
      f"  made {r['made_pct']}%")

# --- experiment 62, As It Is Played: the mean as the norm ------------------------------------------------------
d = load("2026-11-26-as-it-is-played", "results.json")
x = d["extra"]
out["exp62"] = {"random_eights_close_pct": x["null_close"], "close_eights": x["close"],
                "random_eights_with_a_draw_pct": x["null_draw"], "eights_with_a_draw": x["draw"],
                "pool_draws": d["pool"]["draw"], "pool_n": d["pool"]["n"]}
p("")
p("EXPERIMENT 62 (chess): the eight as the sixty's mean")
p(f"  eights within 1.73 games of the sixty's mix: A {x['close']['A']}/6, B {x['close']['B']}/6, C {x['close']['C']}/6;"
  f" random {x['null_close']}%")
p(f"  eights holding a draw: A {x['draw']['A']}/6, B {x['draw']['B']}/6, C {x['draw']['C']}/6; random {x['null_draw']}%"
  f" (pool: {d['pool']['draw']} draws in {d['pool']['n']})")

# --- experiment 63, Random Article: two kinds the curators themselves put at the same share ---------------------
d = load("2026-11-27-random-article", "results.json")
bk = d["by_kind"]
est = d["after_estimates"]
nav_est = st.median(v["4"] for v in est.values())
set_est = st.median(v["2"] for v in est.values())
out["exp63"] = {
    "navigation": {"pool_pct": round(100 * bk["D"]["pool_share"], 1), "curators_estimate_median_pct": nav_est,
                   "stamped_unusual": [bk["D"]["unusual"], bk["D"]["n"]]},
    "settlement": {"pool_pct": round(100 * bk["S"]["pool_share"], 1), "curators_estimate_median_pct": set_est,
                   "stamped_unusual": [bk["S"]["unusual"], bk["S"]["n"]]},
    "curators_putting_navigation_at_or_above_settlement": sum(1 for v in est.values() if v["4"] >= v["2"]),
    "n_curators": len(est),
}
p("")
p("EXPERIMENT 63 (Wikipedia): two kinds, equal in the 160, near-equal in the curators' own estimates")
for k in ("navigation", "settlement"):
    r = out["exp63"][k]
    p(f"  {k:<11} pool {r['pool_pct']}%  curators' estimate {r['curators_estimate_median_pct']}%"
      f"  stamped unusual {r['stamped_unusual'][0]} of {r['stamped_unusual'][1]}")
p(f"  curators who put navigation pages at or above settlements: "
  f"{out['exp63']['curators_putting_navigation_at_or_above_settlement']} of {out['exp63']['n_curators']}")

with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
with open(os.path.join(HERE, "audit.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
