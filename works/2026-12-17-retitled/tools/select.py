"""Choose the thirty and write what each arm is shown.

Fifteen questions whose title someone other than the asker edited (seed 1920) and fifteen whose title
nobody edited (seed 1921), shuffled together (seed 1922). Each item is shown as its asker first
posted it: the first revision's body as plain text (images replaced by [photo], links by their text)
and the first revision's tags. No title, no answer, no edit.

Writes people/thirty.json (with all three titles, for scoring) and briefs/items-B.md, items-T.md.
"""
import html, json, os, random, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fr = json.load(open(os.path.join(HERE, "people", "frame.json")))["frame"]
edited = [q for q in fr if any(not e["by_owner"] for e in q["title_edits"])]
untouched = [q for q in fr if not q["title_edits"]]
pick = random.Random(1920).sample(edited, 15) + random.Random(1921).sample(untouched, 15)
random.Random(1922).shuffle(pick)


def plain(b):
    b = re.sub(r"<img[^>]*>", " [photo] ", b or "")
    b = re.sub(r"<(br|/p|/li|/h\d)\s*/?>", "\n", b)
    b = re.sub(r"<li>", "- ", b)
    b = re.sub(r"<[^>]+>", "", b)
    b = html.unescape(b)
    b = re.sub(r"\n\s*\n+", "\n\n", b)
    return b.strip()


items = []
for i, q in enumerate(pick, 1):
    items.append({
        "n": i, "id": q["id"], "link": q["link"], "owner": q["owner"], "licence": q["licence"],
        "edited": q in edited, "tags": q["tags_first"], "body": plain(q["body_first"]),
        "title_asker": html.unescape(q["title_first"]), "title_published": html.unescape(q["title_now"]),
        "edits": q["title_edits"],
    })
json.dump(items, open(os.path.join(HERE, "people", "thirty.json"), "w"), indent=1, ensure_ascii=False)

with open(os.path.join(HERE, "briefs", "items-B.md"), "w") as f:
    for it in items:
        f.write(f"## Question {it['n']}\n\nTags: {', '.join(it['tags'])}\n\n{it['body']}\n\n")
with open(os.path.join(HERE, "briefs", "items-T.md"), "w") as f:
    for it in items:
        f.write(f"## Question {it['n']}\n\nTags: {', '.join(it['tags'])}\n" +
                ("Has a photo: yes\n" if "[photo]" in it["body"] else "Has a photo: no\n") + "\n")
print(sum(it["edited"] for it in items), "edited;", sum(len(it["body"]) for it in items) // 30, "mean body chars")
