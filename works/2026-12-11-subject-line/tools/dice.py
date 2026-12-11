"""Arm D's dice. Reads the maker's own estimates (estimates.json in its folder) and draws, for each of the
thirty commits, whether its message has each counted feature, with the maker's own estimated probability.
The seed is fixed per maker (191 * 1000 + maker number). Writes spec.json and spec.md beside the estimates.
Usage: python3 dice.py FOLDER MAKER_NUMBER
"""
import json, random, sys, os
FEATS = ["body", "lower", "conv", "ref", "period", "long"]
WORDS = {"body": ("more than one non-empty line", "one line only"),
         "lower": ("description starts lowercase", "description starts with a capital"),
         "conv": ("opens with a word-and-colon prefix", "no word-and-colon prefix"),
         "ref": ("contains an issue/ticket reference", "no issue/ticket reference"),
         "period": ("first line ends with a full stop", "first line does not end with a full stop"),
         "long": ("first line longer than 50 characters", "first line 50 characters or shorter")}
folder, k = sys.argv[1], int(sys.argv[2])
est = json.load(open(os.path.join(folder, "estimates.json")))
rng = random.Random(191 * 1000 + k)
spec = []
for n in range(1, 31):
    spec.append({"n": n, **{f: rng.random() < float(est[f]) / 100 for f in FEATS}})
json.dump(spec, open(os.path.join(folder, "spec.json"), "w"), indent=1)
with open(os.path.join(folder, "spec.md"), "w") as f:
    f.write("# Your dice: one specification per commit\n\nDrawn from your own estimates. Write each message to its line.\n\n")
    for s in spec:
        f.write(f"- Commit {s['n']}: " + "; ".join(WORDS[x][0 if s[x] else 1] for x in FEATS) + "\n")
print("spec written:", sum(sum(s[f] for s in spec) for f in FEATS), "features on")
