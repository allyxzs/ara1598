#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, offline, deterministic).

Rich render faithful to the real UI: same dark glass panel, accent colour,
hero motif and the exact numbers/items of the offline demo.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W, H = 1200, 675
BG = (7, 11, 20); PANEL = (17, 24, 39); CARD = (255, 255, 255)
INK = (241, 245, 249); MUT = (148, 163, 184); LINE = (255, 255, 255)
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def font(sz, bold=True):
    names = ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf") if bold else ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf")
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        for name in names:
            p = base + name
            if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
def canvas(accent):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA"); ac = rgb(accent)
    d.ellipse([-260, -300, 620, 300], fill=ac + (52,))
    d.ellipse([W - 420, H - 260, W + 260, H + 320], fill=ac + (30,))
    d.rounded_rectangle([34, 28, W - 34, H - 28], 30, fill=PANEL + (235,), outline=(255, 255, 255, 48), width=2)
    return im, d, ac
def header(d, ac, n, motif, name, tagline):
    d.rounded_rectangle([64, 52, 64 + 30 + len(motif) * 11 + 92, 94], 21, fill=(255, 255, 255, 20), outline=(255, 255, 255, 60), width=1)
    d.text((84, 62), f"ARA {n} \u00b7 {motif}", fill=INK, font=font(19))
    x = W - 64
    for lab in ("ES", "PT", "EN"):
        x -= 58
        on = lab == "EN"
        d.rounded_rectangle([x, 52, x + 50, 94], 21, fill=ac if on else (255, 255, 255, 22))
        d.text((x + 11, 62), lab, fill=(17, 24, 39) if on else INK, font=font(18))
    d.text((64, 108), name, fill=INK, font=font(42))
    d.text((64, 160), tagline, fill=MUT, font=font(21, False))
def footer(d, ac, n):
    d.text((64, H - 62), f"EN / PT / ES   \u00b7   127.0.0.1:{n}0   \u00b7   local & private   \u00b7   offline demo", fill=ac, font=font(18))
def card(d, box, ac=None, fill=18):
    d.rounded_rectangle(box, 20, fill=(255, 255, 255, fill), outline=(255, 255, 255, 42), width=1)
    if ac: d.rounded_rectangle([box[0], box[1], box[0] + 7, box[3]], 3, fill=ac)
def metric(d, x, y, w, value, label, ac):
    card(d, [x, y, x + w, y + 92])
    d.text((x + 20, y + 12), str(value), fill=ac, font=font(36 if len(str(value)) <= 6 else 25))
    d.text((x + 20, y + 56), label, fill=MUT, font=font(16, False))
def bar(d, x, y, w, frac, ac, h=12):
    d.rounded_rectangle([x, y, x + w, y + h], h // 2, fill=(255, 255, 255, 28))
    if frac > 0: d.rounded_rectangle([x, y, x + max(h, int(w * min(1.0, frac))), y + h], h // 2, fill=ac)
def reveal(frac, n): return max(1, math.ceil(frac * n))
def save(frame):
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame((i + 1) / 12).resize((960, 540)) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=160, loop=0)
    print("assets ok")

ACCENT = "#34d399"
# Real demo output: 7 cases, capacity 4, scores below, avg wait 16.4 days.
SCHED = [("S1", "C-04", "housing", 115, 30), ("S2", "C-01", "housing", 91, 12),
         ("S3", "C-02", "family", 90, 20), ("S4", "C-07", "work", 79, 25)]
WAIT = [("C-06", "family", 78), ("C-03", "work", 52), ("C-05", "consumer", 51)]
def frame(frac):
    im, d, ac = canvas(ACCENT)
    header(d, ac, 1598, "clinic queue board", "Community Legal Clinic Planner",
           "A fair queue for community legal help.")
    for i, (v, lab) in enumerate([(7, "cases"), (4, "capacity slots"), (3, "waitlisted"), ("16.4d", "avg wait")]):
        metric(d, 64 + i * 196, 202, 184, v, lab, ac)
    d.rounded_rectangle([864, 202, 1136, 294], 20, fill=(239, 68, 68, 36), outline=(239, 68, 68, 180), width=1)
    d.text((888, 220), "! missing documents", fill=(252, 165, 165), font=font(19))
    d.text((888, 250), "C-02 \u00b7 C-07", fill=INK, font=font(22))
    # scheduled slot cards (left border like .card in the UI)
    d.text((64, 316), "Scheduled today", fill=INK, font=font(22))
    for i, (slot, cid, area, score, wait) in enumerate(SCHED):
        if i >= reveal(frac, len(SCHED)): break
        x = 64 + i * 272
        card(d, [x, 352, x + 256, 512], ac=ac)
        d.rounded_rectangle([x + 22, 372, x + 86, 410], 19, fill=ac)
        d.text((x + 38, 380), slot, fill=(17, 24, 39), font=font(19))
        d.text((x + 104, 374), cid, fill=INK, font=font(28))
        d.text((x + 22, 424), f"{area} \u00b7 waiting {wait}d", fill=MUT, font=font(17, False))
        d.text((x + 22, 450), str(int(score * frac)), fill=ac, font=font(34))
        d.text((x + 22 + d.textlength(str(score), font=font(34)) + 10, 466), "triage score", fill=MUT, font=font(15, False))
        bar(d, x + 22, 492, 212, score / 115 * frac, ac, 10)
    # waitlist strip
    d.text((64, 532), "Waitlist", fill=MUT, font=font(19))
    for i, (cid, area, score) in enumerate(WAIT):
        x = 176 + i * 272
        card(d, [x, 526, x + 256, 578], fill=10)
        d.text((x + 20, 539), f"{cid}  \u00b7  {area}", fill=INK, font=font(18))
        lab = str(score)
        d.text((x + 236 - d.textlength(lab, font=font(20)), 538), lab, fill=MUT, font=font(20))
    footer(d, ac, 1598)
    return im
if __name__ == "__main__": save(frame)
