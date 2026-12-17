"""The coder: mechanical features of a question title. Fixed before any maker ran (Session 192).

Counted (shown to makers as the features they will be asked to estimate):
  qmark      ends with a question mark (trailing spaces ignored)
  wh_open    opens as a question: first word is a wh-word or an auxiliary
  first_pers contains I, I'm, I've, my, me, we, our, us as a word
  lower      first letter is lowercase
  request    asks for help outright: help, please, identify/identification, need, anyone, advice as a word
  long       longer than 60 characters
Held out (never named to the makers):
  deictic    'this' or 'these' as a word (pointing at a photo or a thing in hand)
  titlecase  three or more words of four letters or more, all capitalised
  fragment   neither a question mark nor a question opening (a label, not a sentence)
"""
import html, re

WH = {"what", "why", "how", "when", "where", "which", "who", "whats", "what's", "whether",
      "is", "are", "can", "could", "should", "would", "will", "do", "does", "did", "has", "have",
      "was", "were", "may", "might", "shall", "must", "any", "anyone"}
FP = {"i", "i'm", "im", "i've", "ive", "my", "me", "we", "our", "us", "i'd", "i'll", "mine"}
REQ = {"help", "please", "identify", "identification", "id", "need", "anyone", "advice", "plz", "pls"}
FEATURES = ["qmark", "wh_open", "first_pers", "lower", "request", "long"]
HELD = ["deictic", "titlecase", "fragment"]


def words(t):
    return re.findall(r"[a-z0-9']+", t.lower().replace("\u2019", "'"))


def code(title):
    t = html.unescape(title or "").strip()
    w = words(t)
    first = w[0] if w else ""
    caps = [x for x in re.findall(r"[A-Za-z][A-Za-z']{3,}", t)]
    c = {
        "qmark": t.rstrip().endswith("?"),
        "wh_open": first in WH,
        "first_pers": any(x in FP for x in w),
        "lower": bool(re.match(r"^[^A-Za-z]*[a-z]", t)),
        "request": any(x in REQ for x in w),
        "long": len(t) > 60,
        "deictic": any(x in ("this", "these") for x in w),
        "titlecase": len(caps) >= 3 and all(x[0].isupper() for x in caps),
    }
    c["fragment"] = not c["qmark"] and not c["wh_open"]
    return c


def rates(titles):
    cs = [code(t) for t in titles]
    n = len(cs)
    return {k: round(100 * sum(c[k] for c in cs) / n, 1) for k in FEATURES + HELD}


if __name__ == "__main__":
    import json, os, statistics
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fr = json.load(open(os.path.join(here, "people", "frame.json")))["frame"]
    first = [q["title_first"] for q in fr]
    now = [q["title_now"] for q in fr]
    ed = [q for q in fr if any(not e["by_owner"] for e in q["title_edits"])]
    out = {
        "n": len(fr), "edited_by_others": len(ed),
        "askers_300": rates(first), "as_published_300": rates(now),
        "askers_edited": rates([q["title_first"] for q in ed]), "editors_edited": rates([q["title_now"] for q in ed]),
        "median_len_askers": statistics.median(len(html.unescape(t)) for t in first),
        "median_len_published": statistics.median(len(html.unescape(t)) for t in now),
    }
    json.dump(out, open(os.path.join(here, "people", "counts.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
