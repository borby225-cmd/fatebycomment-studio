"""Build timeline.json / timeline.js from voice/dur.json + voice/words.json and lines.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, "lines.json")))
dur = json.load(open(os.path.join(HERE, "voice/dur.json")))
words = json.load(open(os.path.join(HERE, "voice/words.json")))
GAP = {"y02": .1, "i02": .1, "n03": .2, "n04": .1, "n05": .3, "n06": .15, "n07": .15, "n08": .15, "n09": .1, "n10": .1, "n11": .15, "n12": .2}
t = 0.25; out = []
for i, l in enumerate(L):
    if i: t += GAP.get(l["id"], .15)
    d = dur[l["id"]]
    ws = [[round(t + max(0, w[1]), 3), w[0]] for w in words[l["id"]]]
    out.append({"id": l["id"], "t0": round(t, 3), "t1": round(t + d, 3), "text": l["sub"].upper(), "words": ws})
    t += d
tl = {"dur": round(t + 1.1, 2), "lines": out}
json.dump(tl, open(os.path.join(HERE, "timeline.json"), "w"), indent=1, ensure_ascii=False)
open(os.path.join(HERE, "timeline.js"), "w").write("window.TL=" + json.dumps(tl, ensure_ascii=False) + ";")
print("dur", tl["dur"]); [print(l["id"], l["t0"], l["t1"]) for l in out]
