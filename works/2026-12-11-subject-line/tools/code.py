"""Mechanical coder for commit messages. Fixed before any maker ran (Session 191).

Counted features (asked of the makers as estimates; in arm D handed to dice):
  body    more than one non-empty line
  lower   the description's first letter is lowercase (after a conventional prefix or a [tag])
  conv    subject opens with a conventional prefix: type(scope)!: 
  ref     an issue or ticket reference anywhere: #123, GH-123, ABC-123
  period  subject ends with a full stop
  long    subject longer than 50 characters
Held-out features (never named to any maker; coded afterwards):
  pastger the description's first word ends in -ed or -ing (Fixed, Added, Updating)
  code    subject names a code object: backticks, name(), or a file name with an extension
  terse   subject of three words or fewer
  tag     subject opens with a [bracket tag]
"""
import re, json, sys

CONV = re.compile(r"^[A-Za-z]+(\([^)]*\))?!?:\s")
TAG = re.compile(r"^\[[^\]]+\]\s*")
REF = re.compile(r"(#\d+|\bGH-\d+\b|\b[A-Z][A-Z0-9]+-\d+\b)")
CODE = re.compile(r"(`[^`]+`|\b\w+\(\)|\b[\w./-]+\.(py|js|ts|tsx|jsx|java|kt|go|rs|rb|php|c|h|cpp|hpp|cs|md|json|ya?ml|toml|xml|html|css|scss|sh|txt|cfg|ini|gradle|lock|swift|m|scala|sql|vue|dart)\b)")
COUNTED = ["body", "lower", "conv", "ref", "period", "long"]
HELD = ["pastger", "code", "terse", "tag"]

def lines(msg):
    return [l for l in msg.replace("\r", "").split("\n")]

def subject(msg):
    for l in lines(msg):
        if l.strip():
            return l.strip()
    return ""

def description(subj):
    s = TAG.sub("", subj)
    s = CONV.sub("", s)
    return s.strip()

def code(msg):
    subj = subject(msg)
    desc = description(subj)
    nonempty = [l for l in lines(msg) if l.strip()]
    first_word = re.split(r"\s+", desc)[0] if desc else ""
    fw = re.sub(r"[^A-Za-z]", "", first_word)
    first_letter = next((c for c in desc if c.isalpha()), "")
    return {
        "body": len(nonempty) > 1,
        "lower": bool(first_letter) and first_letter.islower(),
        "conv": bool(CONV.match(TAG.sub("", subj))),
        "ref": bool(REF.search(msg)),
        "period": subj.endswith("."),
        "long": len(subj) > 50,
        "pastger": len(fw) > 3 and (fw.lower().endswith("ed") or fw.lower().endswith("ing")),
        "code": bool(CODE.search(subj)),
        "terse": len(subj.split()) <= 3,
        "tag": bool(TAG.match(subj)),
        "subject_chars": len(subj),
        "message_chars": len(msg.strip()),
    }

def shares(msgs):
    cs = [code(m) for m in msgs]
    n = len(cs)
    out = {k: round(100 * sum(c[k] for c in cs) / n, 1) for k in COUNTED + HELD}
    sc = sorted(c["subject_chars"] for c in cs)
    out["median_subject_chars"] = sc[n // 2] if n % 2 else (sc[n // 2 - 1] + sc[n // 2]) / 2
    out["n"] = n
    return out

if __name__ == "__main__":
    msgs = [json.loads(l)["original_message"] for l in open(sys.argv[1])]
    print(json.dumps(shares(msgs), indent=1))
