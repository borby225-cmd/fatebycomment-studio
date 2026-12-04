"""Comment FC ep04: original chiptune score, synthesised foley, voice mix -> mix.wav (48 kHz stereo).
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
T = {k: lines[v]["t0"] for k, v in {"s1": "n03", "s3": "n05", "s4": "n06", "s5": "n07", "s6": "n08", "s7": "n09", "s8": "n10", "s11": "n13", "s14": "n16", "s15": "n17"}.items()}
T["s0"] = 0.0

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


# cold open + the accusation: tense, minor
section(T["s0"], T["s3"], 57, minor=True, duty=0.125)
# red card stinger, then the rule: a steady pulse
for i, n in enumerate([45, 44, 43]):
    add(music, pulse(hz(n), 0.35, 0.5, 0.12), T["s3"] + i * 0.12)
t = T["s4"]
while t < T["s5"] - 0.05:
    add(music, tri(hz(45), B * 0.45, 0.2), t); t += B
# Kessler off, chairman out, full time: the motif in major, full band
section(T["s5"], T["s7"], 64)
for i, n in enumerate([72, 76, 79, 84]):
    add(music, pulse(hz(n), 0.3 if i < 3 else 1.0, 0.25, 0.1), T["s6"] + 0.4 + i * 0.1)
# the ankle: music cuts out (heartbeats in the foley); Sunday to Saturday: slow minor bass
t = T["s8"]
while t < T["s11"] - 0.05:
    add(music, tri(hz(40), B * 0.9, 0.2), t)
    if int((t - T["s8"]) / B) % 2 == 0:
        add(music, pulse(hz(64), B * 0.8, 0.125, 0.05), t)
    t += B
# the injection and the risk: rising single-note build
t = T["s11"]
while t < T["s14"] - 0.05:
    add(music, pulse(hz(57), B / 2 * 0.8, 0.125, 0.05 + 0.05 * (t - T["s11"]) / (T["s14"] - T["s11"])), t)
    add(music, tri(hz(33), B / 2 * 0.9, 0.2), t)
    t += B / 2
t = T["s14"]
loop = [57, 60, 64, 60, 62, 65, 69, 68]
k = 0
while t < DUR - 0.6:
    add(music, pulse(hz(loop[k % 8]), B * 0.45, 0.25, 0.08), t)
    if k % 2 == 0:
        add(music, tri(hz(40 if (k // 4) % 2 else 33), B * 0.9, 0.22), t)
    t += B / 2
    k += 1
add(music, pulse(hz(64), 1.2, 0.5, 0.08), DUR - 1.4)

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
def lowpass(x, fc):
    try:
        from scipy.signal import lfilter
        a = np.exp(-2 * np.pi * fc / SR)
        return lfilter([1 - a], [1, -a], x).astype(np.float32)
    except ImportError:
        return x
crowd = np.zeros(N, np.float32)
for e in ev:
    t, ty = e["t"], e["type"]
    if ty == "type":
        n = int(e["dur"] * 14)
        for i in range(n):
            add(fx, blip(hz(84 + (i % 3)), 0.02, 0.022), t + i / 14)
    elif ty == "cut":
        add(fx, noise(0.06, 0.07, 60), t)
    elif ty == "window":
        add(fx, blip(hz(79), 0.05, 0.05), t); add(fx, blip(hz(84), 0.05, 0.05), t + 0.05)
    elif ty == "heart":
        for i, n in enumerate([84, 88, 91]):
            add(fx, blip(hz(n), 0.05, 0.06, 0.25), t + 0.04 * i)
    elif ty == "stamp":
        add(fx, tri(70, 0.2, 0.45) + noise(0.2, 0.18, 25, hp=False), t)
    elif ty == "slide":
        add(fx, noise(0.35, 0.16, 8, hp=False), t - 0.25)
        add(fx, tri(55, 0.25, 0.5) + noise(0.25, 0.25, 18, hp=False), t)
    elif ty == "whistle":
        d = 0.5; tt = np.arange(int(d * SR)) / SR
        f = 2900 + 60 * np.sin(2 * np.pi * 28 * tt)
        w = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.12 * np.minimum(1, tt / 0.02) * np.minimum(1, (d - tt) / 0.05)
        add(fx, w.astype(np.float32), t); add(fx, w.astype(np.float32), t + 0.6)
    elif ty == "roar":
        d = 2.2; n = int(d * SR); tt = np.arange(n) / SR
        r = lowpass(rng.standard_normal(n).astype(np.float32), 900) * (np.minimum(1, tt / 0.15) * np.exp(-tt * 1.1)) * 0.9
        add(crowd, r.astype(np.float32), t)
    elif ty == "whistle1":
        d = 0.6; tt = np.arange(int(d * SR)) / SR
        f = 2900 + 60 * np.sin(2 * np.pi * 28 * tt)
        add(fx, (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.12 * np.minimum(1, tt / 0.02) * np.minimum(1, (d - tt) / 0.05)).astype(np.float32), t)
    elif ty == "flag":
        for i in range(4):
            add(fx, noise(0.06, 0.08, 50), t + i * 0.12)
        add(fx, blip(hz(88), 0.08, 0.05), t)
    elif ty == "boo":
        d = 2.0; n = int(d * SR); tt = np.arange(n) / SR
        r = lowpass(rng.standard_normal(n).astype(np.float32), 300) * np.minimum(1, tt / 0.3) * np.exp(-tt * 0.9) * 1.2
        add(crowd, r.astype(np.float32), t)
    elif ty == "item":
        for i, n in enumerate([84, 91, 96]):
            add(fx, blip(hz(n), 0.06, 0.05, 0.25), t + 0.05 * i)
    elif ty == "kick":
        add(fx, tri(90, 0.12, 0.5) + noise(0.12, 0.2, 40, hp=False), t)
    elif ty == "goal":
        add(fx, noise(0.5, 0.18, 6, hp=False), t + 0.3)
    elif ty == "hit":
        add(fx, noise(0.3, 0.2, 10, hp=False), t)
    elif ty == "og":
        add(fx, noise(0.12, 0.2, 30), t); add(fx, blip(hz(60), 0.25, 0.05, 0.5), t + 0.1)
    elif ty == "pop":
        add(fx, blip(hz(86), 0.04, 0.05, 0.125), t)
    elif ty == "tick":
        add(fx, blip(hz(96), 0.015, 0.03), t)
    elif ty == "freeze":
        d = 0.6; tt = np.arange(int(d * SR)) / SR
        w = np.where((np.cumsum(1200 - 1000 * tt / d) / SR) % 1 < 0.5, 1, -1) * 0.05 * np.exp(-tt * 3)
        add(fx, w.astype(np.float32), t)
    elif ty == "heartbeat":  # the one organic sound
        for o, g in ((0, 0.55), (0.18, 0.4)):
            hb = np.sin(2 * np.pi * 48 * np.arange(int(0.16 * SR)) / SR) * np.exp(-np.arange(int(0.16 * SR)) / SR * 22) * g
            add(fx, hb.astype(np.float32), t + o)
    elif ty == "step":
        add(fx, noise(0.03, 0.04, 90), t)
    elif ty == "cursor":
        add(fx, blip(hz(91), 0.03, 0.06, 0.25), t)
# stadium bed: filtered noise, swells with the scene, quiet during the phone freeze
bed = lowpass(rng.standard_normal(N).astype(np.float32), 700) * 0.18
lvl = np.ones(N, np.float32)
lvl[int(T["s3"] * SR):int((T["s3"] + 2) * SR)] = 1.4
lvl[int(T["s4"] * SR):int(T["s5"] * SR)] = 0.1
lvl[int(T["s6"] * SR):int((T["s6"] + 3) * SR)] = 1.6
lvl[int(T["s8"] * SR):] = 0.0
crowd += bed * lowpass(lvl, 2)
fx += crowd * 0.5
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
