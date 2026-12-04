"""Build timeline.json / timeline.js from voice/dur.json + voice/words.json and lines.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, "lines.json")))
dur = json.load(open(os.path.join(HERE, "voice/dur.json")))
words = json.load(open(os.path.join(HERE, "voice/words.json")))
GAP = {"n03": .35, "n05": .3, "n07": .2, "n08": .45, "n09": .4, "n10": .45, "n11": .3, "n12": .35, "n13": .3, "n16": .4, "n17": .5,
       "i02": .15, "i03": .15}
t = 0.25; out = []
for i, l in enumerate(L):
    if i: t += GAP.get(l["id"], .15)
    d = dur[l["id"]]
    ws = [[round(t + max(0, w[1]), 3), w[0]] for w in words[l["id"]]]
    out.append({"id": l["id"], "t0": round(t, 3), "t1": round(t + d, 3), "text": l["sub"].upper(), "words": ws})
    t += d
tl = {"dur": round(t + 2.2, 2), "lines": out}
json.dump(tl, open(os.path.join(HERE, "timeline.json"), "w"), indent=1, ensure_ascii=False)
open(os.path.join(HERE, "timeline.js"), "w").write("window.TL=" + json.dumps(tl, ensure_ascii=False) + ";")
print("dur", tl["dur"]); [print(l["id"], l["t0"], l["t1"]) for l in out]
