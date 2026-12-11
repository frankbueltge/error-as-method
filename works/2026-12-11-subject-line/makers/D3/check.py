import json, re, sys
spec = json.load(open(sys.argv[1]))
msgs = json.load(open(sys.argv[2]))
def feats(m):
    lines = [l for l in m.split("\n") if l.strip()]
    first = m.split("\n")[0]
    conv = re.match(r"^[A-Za-z][\w-]*(\([^)]*\))?!?:\s", first) is not None
    desc = re.sub(r"^([A-Za-z][\w-]*(\([^)]*\))?!?:\s*|\[[^\]]*\]\s*)", "", first)
    letter = re.search(r"[A-Za-z]", desc)
    return {"body": len(lines) > 1, "lower": bool(letter and letter.group().islower()), "conv": conv,
            "ref": re.search(r"#\d+|\b[A-Z][A-Z0-9]+-\d+\b", m) is not None,
            "period": first.rstrip().endswith("."), "long": len(first) > 50}
bad = 0
for s, m in zip(spec, msgs):
    f = feats(m["message"])
    d = [k for k in f if f[k] != s[k]]
    if d:
        bad += 1
        print(s["n"], d, len(m["message"].split("\n")[0]))
print("mismatches:", bad)
