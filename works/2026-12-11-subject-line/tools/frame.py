"""Draw the people's frame: 300 commits by seed 191 from CommitChronicle's test split.

Reads row by row through the public rows API of the dataset host. Keeps the original
message, repository, hash, date, language, licence and a summary of the changed files
(path, change type, lines added and removed, the first lines of each diff for the 30
commits the makers will see). Author ids are not kept.
Usage: python3 tools/frame.py OUTDIR
"""
import json, random, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor

N_TOTAL = 1486267  # rows in config default, split test (rows API num_rows_total, 2026-12-11)
SEED = 191
URL = ("https://datasets-server.huggingface.co/rows?dataset=JetBrains-Research/commit-chronicle"
       "&config=default&split=test&offset={}&length=1")

def fetch(off):
    for attempt in range(4):
        p = subprocess.run(["curl", "-sS", "--max-time", "60", URL.format(off)], capture_output=True, text=True)
        try:
            d = json.loads(p.stdout)
            r = d["rows"][0]["row"]
            break
        except Exception:
            r = None
    if r is None:
        return {"offset": off, "error": p.stdout[:200]}
    mods = []
    for m in r["mods"]:
        lines = m["diff"].split("\n")
        add = sum(1 for l in lines if l.startswith("+"))
        rem = sum(1 for l in lines if l.startswith("-"))
        mods.append({"change_type": m["change_type"], "path": m["new_path"] or m["old_path"],
                     "old_path": m["old_path"], "added": add, "removed": rem,
                     "diff_head": "\n".join(lines[:24])[:1400]})
    return {"offset": off, "repo": r["repo"], "hash": r["hash"], "date": r["date"],
            "language": r["language"], "license": r["license"],
            "original_message": r["original_message"], "mods": mods}

def main(out):
    rng = random.Random(SEED)
    offs = sorted(rng.sample(range(N_TOTAL), 300))
    with ThreadPoolExecutor(8) as ex:
        rows = list(ex.map(fetch, offs))
    with open(os.path.join(out, "frame-300.full.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("errors:", sum(1 for r in rows if "error" in r))

if __name__ == "__main__":
    main(sys.argv[1])
