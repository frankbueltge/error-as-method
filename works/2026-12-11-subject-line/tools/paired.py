"""Paired reading of the thirty: per arm, how often a made message's counted features agree with the person's
message for the same commit; the agreement chance would give at the thirty's rates; references made where the
person's message has none; and (post hoc, labelled) voice marks: '?', '!', first person, 'finally'/'oops'/'wip'."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from code import code, COUNTED
people = [json.loads(l) for l in open("people/thirty.jsonl")]
frame = [json.loads(l)["original_message"] for l in open("people/frame-300.jsonl")]
pc = [code(r["original_message"]) for r in people]
rate = {f: sum(c[f] for c in pc) / 30 for f in COUNTED}
chance = 100 * sum(rate[f] ** 2 + (1 - rate[f]) ** 2 for f in COUNTED) / len(COUNTED)
VOICE = re.compile(r"(\?|!|\b(I|I'm|I've|we|We|finally|oops|wip|WIP|hopefully|maybe|try|trying)\b)")
def voice(m): return bool(VOICE.search(m.split("\n")[0]))
out = {"chance_agreement": round(chance, 1), "people_voice_300": round(100 * sum(map(voice, frame)) / 300, 1),
       "people_voice_30": round(100 * sum(voice(r["original_message"]) for r in people) / 30, 1), "arms": {}}
for arm in "AED":
    agree = tot = refs_new = 0; per = {f: 0 for f in COUNTED}; v = 0
    for i in range(1, 5):
        msgs = [x["message"] for x in json.load(open(f"makers/{arm}{i}/messages-v2.json"))]
        for m, p in zip(msgs, pc):
            c = code(m); v += voice(m)
            for f in COUNTED:
                tot += 1; agree += c[f] == p[f]; per[f] += c[f] == p[f]
            refs_new += c["ref"] and not p["ref"]
    out["arms"][arm] = {"agreement": round(100 * agree / tot, 1),
                        "by_feature": {f: round(100 * per[f] / 120, 1) for f in COUNTED},
                        "refs_where_person_has_none": refs_new, "voice": round(100 * v / 120, 1)}
json.dump(out, open("paired.json", "w"), indent=1)
print(json.dumps(out, indent=1))
