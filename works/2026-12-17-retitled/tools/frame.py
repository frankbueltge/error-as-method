"""Draw the frame: 300 questions of Gardening & Landscaping Stack Exchange, and every revision of each.

Seed 192. Ten start dates are drawn by seed, uniformly between the site's first question and
2026-12-01; for each, the first 100 questions created on or after it (sort creation, ascending) are
read. (The first design drew pages; the anonymous API refuses pages beyond 25, HTTP 400.) Then 300
questions are drawn from the pooled windows, then the revision history of each of the 300 through the public
API (no key; quota 300 requests a day). Raw responses go to the directory given as argv[1] (kept
out of the repository); the processed frame is written to people/frame.json.

Usage: python3 -I tools/frame.py <rawdir>
"""
import gzip, io, json, os, random, sys, time, urllib.request, urllib.parse

API = "https://api.stackexchange.com/2.3"
FILTER = "!20aKG._8Oscv*6c.e*9jz"  # default + question.body, revision title/body/last_title/last_body/tags
SITE = "gardening"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = sys.argv[1]
os.makedirs(raw, exist_ok=True)


def get(path, params, name):
    cache = os.path.join(raw, name + ".json")
    if os.path.exists(cache):
        return json.load(open(cache))
    q = dict(params, site=SITE, filter=FILTER)
    url = f"{API}/{path}?{urllib.parse.urlencode(q)}"
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip", "User-Agent": "nightly-research-frame/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            data = gzip.decompress(data)
    j = json.loads(data)
    json.dump(j, open(cache, "w"))
    if j.get("backoff"):
        time.sleep(j["backoff"] + 1)
    time.sleep(0.4)
    return j


info = get("info", {}, "info")
total = info["items"][0]["total_questions"]
first_q = get("questions", {"page": 1, "pagesize": 1, "order": "asc", "sort": "creation"}, "first")["items"][0]["creation_date"]
end = 1795996800  # 2026-12-01T00:00:00Z
rng = random.Random(192)
pages = sorted(rng.randrange(first_q, end) for _ in range(10))
pool, seen = [], set()
for d in pages:
    j = get("questions", {"page": 1, "pagesize": 100, "order": "asc", "sort": "creation", "fromdate": d}, f"questions-from{d}")
    for q in j["items"]:
        if q["question_id"] not in seen:
            seen.add(q["question_id"]); pool.append(q)
pool = [q for q in pool if q.get("owner", {}).get("user_type") in ("registered", "unregistered")]
sample = rng.sample(pool, 300)
ids = [q["question_id"] for q in sample]
revs = {}
for i in range(0, len(ids), 20):
    chunk = ids[i:i + 20]
    page = 1
    while True:
        j = get(f"posts/{';'.join(map(str, chunk))}/revisions", {"page": page, "pagesize": 100}, f"rev-{i}-p{page}")
        for r in j["items"]:
            revs.setdefault(r["post_id"], []).append(r)
        if not j.get("has_more"):
            break
        page += 1

def licence(t):
    # https://stackoverflow.com/help/licensing: before 2011-04-08 CC BY-SA 2.5; to 2018-05-02 3.0; after 4.0
    # (the licence of the first revision, which is what this work shows; the API filter used did not carry it)
    return "CC BY-SA 2.5" if t < 1302220800 else "CC BY-SA 3.0" if t < 1525219200 else "CC BY-SA 4.0"


frame = []
for q in sample:
    rs = sorted([r for r in revs.get(q["question_id"], []) if r.get("revision_type") == "single_user"],
                key=lambda r: (r.get("revision_number") or 0, r["creation_date"]))
    first = next((r for r in rs if r.get("revision_number") == 1), None)
    owner_id = q["owner"].get("user_id")
    title_edits = []
    for r in rs:
        if r.get("revision_number", 0) > 1 and "title" in r and r.get("last_title") is not None and r["title"] != r["last_title"]:
            title_edits.append({
                "rev": r["revision_number"],
                "by_owner": (r.get("user") or {}).get("user_id") == owner_id and owner_id is not None,
                "from": r["last_title"], "to": r["title"], "comment": r.get("comment", ""),
            })
    frame.append({
        "id": q["question_id"], "link": q["link"], "created": q["creation_date"],
        "owner": q["owner"].get("display_name"), "owner_link": q["owner"].get("link"),
        "licence": licence(q["creation_date"]), "tags": q["tags"], "score": q["score"],
        "title_now": q["title"], "body_now": q.get("body", ""),
        "title_first": first["title"] if first and "title" in first else None,
        "body_first": first.get("body") if first else None,
        "tags_first": first.get("tags") if first else None,
        "title_edits": title_edits,
    })
json.dump({"seed": 192, "window_starts": pages, "total_questions": total, "pool": len(pool), "frame": frame},
          open(os.path.join(HERE, "people", "frame.json"), "w"), indent=1, ensure_ascii=False)
print("pages", pages, "pool", len(pool), "frame", len(frame))
print("with first revision", sum(1 for f in frame if f["title_first"]))
print("title edited by someone else", sum(1 for f in frame if any(not e["by_owner"] for e in f["title_edits"])))
print("title edited by owner only", sum(1 for f in frame if f["title_edits"] and all(e["by_owner"] for e in f["title_edits"])))
