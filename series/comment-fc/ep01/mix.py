"""Comment FC ep01: original chiptune score, synthesised foley, voice mix -> mix.wav (48 kHz stereo).
Run with the library's venv: $LIB/.venv/bin/python mix.py"""
import json, os
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
tl = json.load(open(os.path.join(HERE, "timeline.json")))
ev = json.load(open(os.path.join(HERE, "events.json")))["ev"]
DUR = tl["dur"]
N = int(DUR * SR) + SR
lines = {l["id"]: l for l in tl["lines"]}
T = {"s2": lines["l03"]["t0"], "s3": lines["l05"]["t0"], "s4": lines["l06"]["t0"], "s5": lines["l07"]["t0"],
     "s5b": lines["l08"]["t0"], "s6": lines["l09"]["t0"], "s6b": lines["l11"]["t0"], "s7": lines["l12"]["t0"], "s8": lines["l13"]["t0"]}

def hz(n):  # midi -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)

def pulse(f, d, duty=0.25, v=0.2):
    t = np.arange(int(d * SR)) / SR
    w = np.where((t * f) % 1 < duty, 1.0, -1.0)
    env = np.minimum(1, t / 0.004) * np.exp(-t * 2.2)
    return (w * env * v).astype(np.float32)

def tri(f, d, v=0.3):
    t = np.arange(int(d * SR)) / SR
    ph = (t * f) % 1
    w = np.round((4 * np.abs(ph - 0.5) - 1) * 8) / 8  # 4-bit-ish triangle
    env = np.minimum(1, t / 0.004) * np.minimum(1, (d - t) / 0.02)
    return (w * env * v).astype(np.float32)

rng = np.random.default_rng(7)
def noise(d, v=0.2, decay=40, hp=True):
    n = int(d * SR)
    w = np.sign(rng.standard_normal(n))
    w = np.repeat(w[::4], 4)[:n]
    if hp:
        w = np.diff(np.concatenate([[0], w]))
    t = np.arange(n) / SR
    return (w * np.exp(-t * decay) * v).astype(np.float32)

def add(buf, s, at):
    i = int(at * SR)
    if i >= len(buf) or i < 0:
        return
    s = s[: len(buf) - i]
    buf[i:i + len(s)] += s

# ---------- score (original) ----------
BPM = 132
B = 60 / BPM  # one beat
music = np.zeros(N, np.float32)
# motif: an original eight-note figure, transposed per section
MOTIF = [0, 4, 7, 9, 7, 4, 2, 4]

def section(t0, t1, root, mode="major", lead=True, bass=True, drums=True, dens=1.0, duty=0.25, minor=False, fast=False):
    step = B / (4 if fast else 2)
    t, k = t0, 0
    scale = [0, 2, 3, 5, 7, 8, 10] if minor else [0, 2, 4, 5, 7, 9, 11]
    mot = [m - 1 if (minor and m in (4, 9)) else m for m in MOTIF]
    while t < t1 - 0.01:
        beat = k % 8
        if bass and k % 2 == 0:
            n = root - 24 + (7 if (k // 8) % 2 else 0)
            add(music, tri(hz(n), step * 1.9, 0.26), t)
        if lead and k % 2 == 0 and dens > 0:
            n = root + mot[(k // 2) % 8]
            add(music, pulse(hz(n), step * 1.6, duty, 0.09), t)
        if drums:
            if beat in (0, 4):
                add(music, noise(0.12, 0.28, 25, hp=False), t)
            if beat in (2, 6):
                add(music, noise(0.09, 0.22, 35), t)
            add(music, noise(0.03, 0.05, 120), t)
        t += step
        k += 1

# hook: tense single note on a pulse, no melody
t = 0.0
while t < T["s2"] - 0.05:
    add(music, pulse(hz(57), B / 2 * 0.8, 0.125, 0.07), t)
    add(music, tri(hz(33), B / 2 * 0.9, 0.22), t)
    t += B / 2
section(T["s2"], T["s4"], 60, drums=True)                       # status + school: bouncy
section(T["s4"], T["s5"], 64, lead=True, bass=False, drums=False, duty=0.5)  # morning: soft arpeggio
# Harbour City: item fanfare, then the motif in major
for i, n in enumerate([72, 76, 79, 84]):
    add(music, pulse(hz(n), 0.5 if i < 3 else 1.0, 0.25, 0.11), T["s5"] + 1.3 + i * 0.11)
section(T["s5"], T["s5b"], 67)
section(T["s5b"], T["s6"], 55, lead=False, drums=False)          # bench: bass only, time passing
section(T["s6"], T["s6b"], 57, minor=True, drums=False, duty=0.125)  # Northgate: minor, thinner
section(T["s6b"] + 0.5, T["s7"], 57, minor=True, fast=True)      # battle: double time
section(T["s7"], T["s8"], 53, lead=False, drums=False)           # kitchen: bass only
# menu: loop that stops on the dominant, unresolved
t = T["s8"]
loop = [60, 64, 67, 64, 62, 65, 67, 71]
k = 0
while t < DUR - 0.6:
    add(music, pulse(hz(loop[k % 8]), B * 0.45, 0.25, 0.08), t)
    if k % 2 == 0:
        add(music, tri(hz(43 if (k // 4) % 2 else 36), B * 0.9, 0.22), t)
    t += B / 2
    k += 1
add(music, pulse(hz(67), 1.2, 0.5, 0.08), DUR - 1.4)  # held on G: the answer is the viewer's

# echo (a few taps, low-passed feedback)
def echo(x, taps=((0.22, 0.35), (0.33, 0.22)), fb=0.35):
    y = x.copy()
    for d, g in taps:
        k = int(d * SR)
        z = np.zeros_like(x)
        z[k:] = x[:-k] * g
        for _ in range(2):
            z[k:] += z[:-k] * fb * 0.5
        a = np.exp(-2 * np.pi * 3500 / SR)
        lp = np.empty_like(z)
        acc = 0.0
        for i in range(0, len(z), 4096):
            seg = z[i:i + 4096]
            out = np.empty_like(seg)
            for j in range(len(seg)):
                acc = (1 - a) * seg[j] + a * acc
                out[j] = acc
            lp[i:i + 4096] = out
        y += lp
    return y
# cheaper echo: one-pole low-pass via scipy if present
try:
    from scipy.signal import lfilter
    def echo(x, taps=((0.22, 0.35), (0.33, 0.22))):
        y = x.copy()
        a = np.exp(-2 * np.pi * 3500 / SR)
        for d, g in taps:
            k = int(d * SR)
            z = np.zeros_like(x)
            z[k:] = x[:-k] * g
            y += lfilter([1 - a], [1, -a], z).astype(np.float32)
        return y
except ImportError:
    pass
music = echo(music)

# ---------- foley ----------
fx = np.zeros(N, np.float32)
def blip(f, d=0.03, v=0.07, duty=0.5):
    return pulse(f, d, duty, v)
for e in ev:
    t, ty = e["t"], e["type"]
    if ty == "type":
        n = int(e["dur"] * 14)
        for i in range(n):
            add(fx, blip(hz(84 + (i % 3)), 0.02, 0.025), t + i / 14)
    elif ty == "cut":
        add(fx, noise(0.06, 0.08, 60), t)
    elif ty == "shake":
        th = tri(55, 0.25, 0.5) + noise(0.25, 0.25, 18, hp=False)
        add(fx, th, t)
    elif ty == "swirl":
        d = 0.55
        tt = np.arange(int(d * SR)) / SR
        f = 200 + 1400 * tt / d
        w = np.where((np.cumsum(f) / SR) % 1 < 0.5, 1, -1) * 0.08 * np.minimum(1, (d - tt) / 0.05)
        add(fx, w.astype(np.float32), t)
    elif ty == "item":
        for i, n in enumerate([88, 91, 96]):
            add(fx, blip(hz(n), 0.08, 0.06, 0.25), t + 0.05 * i)
    elif ty == "window":
        add(fx, blip(hz(79), 0.05, 0.05), t)
        add(fx, blip(hz(84), 0.05, 0.05), t + 0.05)
    elif ty == "cursor":
        add(fx, blip(hz(91), 0.03, 0.06, 0.25), t)
    elif ty == "tick":
        add(fx, blip(hz(96), 0.015, 0.035), t)
    elif ty == "step":
        add(fx, blip(hz(72 + 4 * int(t * 10 % 3)), 0.04, 0.04), t)
    elif ty == "ring":
        for i in range(6):
            add(fx, blip(hz(93 if i % 2 else 89), 0.035, 0.05), t + i * 0.04)
    elif ty == "pop":
        add(fx, blip(hz(86), 0.03, 0.05, 0.125), t)

# ---------- voice ----------
voice = np.zeros(N, np.float32)
for l in tl["lines"]:
    w, sr = sf.read(os.path.join(HERE, "voice", l["id"] + ".wav"), dtype="float32")
    if w.ndim > 1:
        w = w.mean(1)
    if sr != SR:
        x = np.arange(0, len(w) * SR / sr) * sr / SR
        w = np.interp(x, np.arange(len(w)), w).astype(np.float32)
    add(voice, w, l["t0"])
# gentle compression on the voice, then RMS balance
def comp(x, thr=0.12, ratio=3.0):
    env = np.abs(x)
    try:
        from scipy.signal import lfilter
        a = np.exp(-1 / (0.01 * SR))
        env = lfilter([1 - a], [1, -a], env)
    except ImportError:
        pass
    g = np.where(env > thr, (thr + (env - thr) / ratio) / np.maximum(env, 1e-9), 1.0)
    return (x * g).astype(np.float32)
voice = comp(voice)
voice *= 0.25 / max(1e-6, np.sqrt(np.mean(voice[voice != 0] ** 2)))
# duck music under speech (fast attack, slow release), about 8 dB
active = np.zeros(N, np.float32)
for l in tl["lines"]:
    active[int(l["t0"] * SR):int(l["t1"] * SR)] = 1
try:
    from scipy.signal import lfilter
    a = np.exp(-1 / (0.25 * SR))
    active = lfilter([1 - a], [1, -a], active).astype(np.float32)
except ImportError:
    pass
duck = 1 - 0.6 * np.clip(active * 3, 0, 1)
mus_rms = np.sqrt(np.mean(music ** 2)) + 1e-9
music *= (0.25 / 3.16) / mus_rms  # music ~10 dB under the voice
mix = voice + music * duck + fx * 0.8
mix = mix[: int(DUR * SR)]
mix /= max(1.0, np.max(np.abs(mix)) / 0.89)
stereo = np.stack([mix, mix], 1)
sf.write(os.path.join(HERE, "mix.wav"), stereo, SR, subtype="PCM_24")
print("mix.wav", len(mix) / SR, "s")
