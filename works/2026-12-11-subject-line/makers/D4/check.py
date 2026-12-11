import json, re, sys
msgs = json.load(open(sys.argv[1]))
for m in msgs:
    t = m["message"]; lines = [l for l in t.split("\n") if l.strip()]
    first = t.split("\n")[0]
    body = len(lines) > 1
    conv = bool(re.match(r"^\w[\w-]*(\([^)]*\))?!?:", first))
    desc = re.sub(r"^(\[[^\]]*\]\s*)+", "", first)
    desc = re.sub(r"^\w[\w-]*(\([^)]*\))?!?:\s*", "", desc)
    letter = re.search(r"[A-Za-z]", desc)
    lower = bool(letter and letter.group().islower())
    ref = bool(re.search(r"#\d+|\b[A-Z][A-Z0-9]+-\d+", t))
    period = first.endswith(".")
    long = len(first) > 50
    print(m["n"], "body" if body else "one", "lower" if lower else "Cap", "conv" if conv else "-", "ref" if ref else "-", "period" if period else "-", "long" if long else "short", len(first))
