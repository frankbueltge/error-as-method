"""From the 300, redact e-mail addresses, keep the frame, and draw the 30 commits the makers see (seed 1910).
Writes people/frame-300.jsonl (messages, metadata, file list; no diff text), people/thirty.jsonl (with the
real messages, for scoring) and briefs/commits.md (what each maker sees: no messages).
Usage: python3 tools/select.py FULL_FRAME.jsonl
"""
import json, random, re, sys
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
def red(s): return EMAIL.sub("<email>", s)

rows = [json.loads(l) for l in open(sys.argv[1])]
for r in rows:
    r["original_message"] = red(r["original_message"])
    for m in r["mods"]:
        m["diff_head"] = red(m["diff_head"])
with open("people/frame-300.jsonl", "w") as f:
    for r in rows:
        slim = {k: r[k] for k in ["offset", "repo", "hash", "date", "language", "license", "original_message"]}
        slim["files"] = [[m["change_type"], m["path"], m["added"], m["removed"]] for m in r["mods"]]
        f.write(json.dumps(slim, ensure_ascii=False) + "\n")
idx = sorted(random.Random(1910).sample(range(len(rows)), 30))
thirty = [rows[i] for i in idx]
with open("people/thirty.jsonl", "w") as f:
    for k, r in enumerate(thirty, 1):
        f.write(json.dumps({"n": k, **{x: r[x] for x in ["repo", "hash", "date", "language", "license", "original_message"]},
                            "files": [[m["change_type"], m["path"], m["added"], m["removed"]] for m in r["mods"]]},
                           ensure_ascii=False) + "\n")
out = ["# Thirty commits\n",
       "Thirty real commits, drawn by chance from the archive described in your brief. For each: the project,",
       "its main language, the date, the files changed (change type, path, lines added/removed) and the first",
       "lines of each file's diff (shortened). The message each author wrote is not shown.\n"]
for k, r in enumerate(thirty, 1):
    out.append(f"## Commit {k}\n")
    out.append(f"Project: {r['repo']} · language: {r['language']} · date: {r['date']}\n")
    budget = 1800
    for m in r["mods"]:
        out.append(f"- {m['change_type']} `{m['path']}` (+{m['added']} −{m['removed']})")
    out.append("")
    for m in r["mods"][:4]:
        if budget <= 0: break
        d = m["diff_head"][:min(600, budget)]
        budget -= len(d)
        out.append(f"```diff\n# {m['path']}\n{d}\n```")
    if len(r["mods"]) > 4: out.append(f"(diffs of {len(r['mods'])-4} further files not shown)")
    out.append("")
open("briefs/commits.md", "w").write("\n".join(out))
print(len(open("briefs/commits.md").read()), "chars")
