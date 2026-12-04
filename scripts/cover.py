"""Episode cover: the episode's first frame plus an EP N band, drawn in the series' own pixel font.
Usage: python3 scripts/cover.py <poster.jpg 1080x1920> <episode number> <out.jpg>
The band sits at framebuffer y 242-278 (output 1452-1668): inside Instagram's 3:4 grid crop and the Shorts shelf."""
import re, sys
from PIL import Image, ImageDraw
ROOT = __file__.rsplit('/scripts/', 1)[0]
src = open(ROOT + '/series/comment-fc/ep04-yt/index.html', encoding='utf-8').read()
font = src[src.index('const G={') + 9: src.index('};', src.index('const G={'))]
G = {}
for m in re.finditer(r'(?:"((?:\\.|[^"\\])+)"|([A-Z]))\s*:\s*"([.#|]+)"', font):
    k = m.group(1) if m.group(1) is not None else m.group(2)
    G[k.encode().decode('unicode_escape') if '\\' in k else k] = m.group(3).split('|')
S = 6
PAL = {'ink': (24, 20, 37), 'win': (18, 78, 137), 'edge': (255, 255, 255), 'edge2': (192, 203, 220), 'gold': (255, 194, 58), 'white': (255, 255, 255), 'yel': (254, 231, 97), 'dim': (139, 155, 180)}
def tw(s, sc=1):
    w = 0
    for ch in s:
        w += 3 if ch == ' ' else (len(G[ch][0]) + 1 if ch in G else 4)
    return max(0, w - 1) * sc
def text(d, s, x, y, col, sc=1):
    X = x
    for ch in s:
        if ch == ' ': X += 3 * sc; continue
        g = G.get(ch)
        if not g: X += 4 * sc; continue
        for j, row in enumerate(g):
            for i, c in enumerate(row):
                if c == '#':
                    d.rectangle([(X + i * sc + 1) * S, (y + j * sc + 1) * S, (X + i * sc + sc + 1) * S - 1, (y + j * sc + sc + 1) * S - 1], fill=PAL['ink'])
        for j, row in enumerate(g):
            for i, c in enumerate(row):
                if c == '#':
                    d.rectangle([(X + i * sc) * S, (y + j * sc) * S, (X + i * sc + sc) * S - 1, (y + j * sc + sc) * S - 1], fill=col)
        X += (len(g[0]) + 1) * sc
def box(d, x, y, w, h):
    R = lambda a, b, c, e, f: d.rectangle([a * S, b * S, (a + c) * S - 1, (b + e) * S - 1], fill=f)
    R(x + 1, y, w - 2, h, PAL['ink']); R(x, y + 1, w, h - 2, PAL['ink']); R(x + 1, y + 1, w - 2, h - 2, PAL['edge']); R(x + 2, y + 2, w - 4, h - 4, PAL['edge2']); R(x + 3, y + 3, w - 6, h - 6, PAL['win'])
def cover(poster, ep, out):
    im = Image.open(poster).convert('RGB').resize((1080, 1920), Image.NEAREST)
    d = ImageDraw.Draw(im)
    box(d, 4, 242, 148, 36)
    label = 'EP %d' % ep
    text(d, label, 10, 249, PAL['gold'], 3)
    x2 = 10 + tw(label, 3) + 5
    text(d, 'COMMENT FC', x2, 251, PAL['white'])
    text(d, 'START AT EP 1' if ep > 1 else 'YOU DECIDE', x2, 263, PAL['yel'] if ep > 1 else PAL['dim'])
    im.save(out, quality=88)
if __name__ == '__main__':
    cover(sys.argv[1], int(sys.argv[2]), sys.argv[3])
