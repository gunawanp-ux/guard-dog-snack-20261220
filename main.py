#!/usr/bin/env python3
"""Wordless sight gag: a proud guard dog holds the ladder for a snack thief.

Drawn entirely with PIL shapes at 2x and downscaled to 1024x1024.
No text, letters, labels or speech bubbles anywhere in the picture.
"""
import math
import os

from PIL import Image, ImageDraw

S = 2  # supersample factor


def P(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [P(x0), P(y0), P(x1), P(y1)]


def pts(seq):
    return [(P(x), P(y)) for x, y in seq]


INK = (43, 32, 48)
WALL = (38, 52, 92)
WALL2 = (52, 70, 118)
FLOOR = (92, 62, 74)
FLOOR2 = (112, 78, 88)
MOON = (250, 238, 190)
WOOD = (146, 96, 58)
WOOD_D = (110, 68, 40)
COUNTER = (214, 196, 168)
CABINET = (70, 118, 128)
CABINET_D = (52, 92, 102)
DOG = (232, 178, 106)
DOG_L = (250, 222, 172)
DOG_D = (196, 132, 70)
COLLAR = (204, 52, 64)
GOLD = (250, 196, 60)
RAC = (128, 134, 150)
RAC_L = (214, 218, 228)
RAC_D = (74, 78, 96)
COOKIE = (196, 138, 76)
CHIP = (96, 58, 34)
PINK = (244, 150, 160)
WHITE = (255, 252, 244)
RED = (214, 64, 64)
GREEN = (96, 178, 110)
BLUE = (84, 150, 220)
PURPLE = (150, 104, 196)


def ellipse(d, b, fill, outline=INK, w=5):
    d.ellipse(box(*b), fill=fill, outline=outline, width=P(w))


def rrect(d, b, r, fill, outline=INK, w=5):
    d.rounded_rectangle(box(*b), radius=P(r), fill=fill, outline=outline, width=P(w))


def line(d, seq, fill=INK, w=6):
    d.line(pts(seq), fill=fill, width=P(w), joint="curve")


def poly(d, seq, fill, outline=INK, w=5):
    d.polygon(pts(seq), fill=fill)
    if outline:
        d.line(pts(seq + [seq[0]]), fill=outline, width=P(w), joint="curve")


def star(d, cx, cy, r_out, r_in, fill=GOLD, rot=-math.pi / 2):
    seq = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = rot + i * math.pi / 5
        seq.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    poly(d, seq, fill, INK, 4)


def cookie(d, cx, cy, r):
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), COOKIE, INK, 4)
    for dx, dy in [(-0.4, -0.3), (0.35, -0.45), (0.05, 0.15), (-0.45, 0.4), (0.5, 0.4)]:
        cr = max(3, r * 0.16)
        ellipse(d, (cx + dx * r - cr, cy + dy * r - cr,
                    cx + dx * r + cr, cy + dy * r + cr), CHIP, None, 1)


def heart(d, cx, cy, s, fill=PINK):
    seq = []
    for i in range(41):
        t = i / 40 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t)
             - 2 * math.cos(3 * t) - math.cos(4 * t))
        seq.append((cx + x * s / 16, cy - y * s / 16))
    poly(d, seq, fill, INK, 3)


def draw():
    img = Image.new("RGB", (P(1024), P(1024)), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- night kitchen: wall, floor, window with moon ----
    d.rectangle(box(0, 0, 1024, 760), fill=WALL)
    for x in range(0, 1024, 128):  # subtle wall panels
        d.rectangle(box(x, 0, x + 64, 760), fill=WALL2)
    d.rectangle(box(0, 760, 1024, 1024), fill=FLOOR)
    for i in range(7):  # floor boards
        y = 760 + i * 42
        line(d, [(0, y), (1024, y)], FLOOR2, 5)
    for x in (-200, 120, 440, 760):
        line(d, [(x, 1024), (x + 260, 760)], FLOOR2, 5)
    # window, top-left
    rrect(d, (56, 52, 316, 330), 18, (24, 34, 70), INK, 8)
    ellipse(d, (196, 84, 286, 174), MOON, None, 1)
    ellipse(d, (176, 76, 252, 152), (24, 34, 70), None, 1)
    for sx, sy in [(96, 110), (140, 180), (104, 250), (250, 240), (180, 290)]:
        star(d, sx, sy, 13, 5, (255, 246, 200))
    line(d, [(186, 52), (186, 330)], INK, 8)
    line(d, [(56, 192), (316, 192)], INK, 8)
    # hanging lamp glow over the counter
    line(d, [(770, 0), (770, 96)], INK, 7)
    poly(d, [(706, 168), (834, 168), (798, 92), (742, 92)], GOLD)
    ellipse(d, (748, 150, 792, 194), (255, 244, 190), None, 1)
    d.polygon(pts([(700, 180), (840, 180), (960, 470), (580, 470)]),
              fill=(255, 226, 140, 46))

    # ---- counter (right) with cabinets and snack haul on top ----
    rrect(d, (560, 452, 1010, 500), 14, COUNTER, INK, 7)
    d.rectangle(box(584, 500, 986, 788), fill=CABINET)
    for x in (584, 718, 852):
        rrect(d, (x + 14, 522, x + 120, 660), 12, CABINET_D, INK, 5)
        ellipse(d, (x + 58, 584, x + 76, 602), GOLD, INK, 3)
    rrect(d, (598, 682, 972, 766), 12, CABINET_D, INK, 5)
    # open cookie jar, lid tipped off, cookies spilling
    cookie(d, 892, 404, 30)
    cookie(d, 942, 392, 34)
    cookie(d, 914, 356, 30)
    rrect(d, (852, 348, 976, 458), 26, (190, 224, 234, 110), INK, 7)
    line(d, [(852, 348), (976, 348)], INK, 8)
    line(d, [(874, 372), (874, 434)], (255, 255, 255, 170), 9)
    ellipse(d, (958, 428, 1014, 470), RED, INK, 5)  # fallen lid
    # snack boxes / bags (plain shapes, no lettering), clear of the raccoon
    rrect(d, (770, 352, 832, 456), 8, PURPLE, INK, 6)
    star(d, 801, 402, 22, 9, WHITE)
    poly(d, [(566, 456), (574, 380), (624, 364), (636, 456)], BLUE)
    cookie(d, 602, 416, 23)
    # cake on a plate at the counter's left end, one slice already gone
    ellipse(d, (540, 430, 640, 462), WHITE, INK, 5)
    d.pieslice(box(552, 362, 628, 452), 195, 345, fill=PINK, outline=INK, width=P(5))
    ellipse(d, (578, 352, 602, 376), RED, INK, 4)

    # ---- ladder leaning on the counter (the dog holds it steady) ----
    for x0, x1 in [(486, 606), (578, 698)]:
        line(d, [(x0, 896), (x1, 446)], WOOD, 24)
        line(d, [(x0, 896), (x1, 446)], WOOD_D, 6)
    for i in range(6):
        t = i / 5
        y = 846 - t * 336
        line(d, [(498 + t * 120, y), (590 + t * 120, y)], WOOD, 17)
        line(d, [(498 + t * 120, y), (590 + t * 120, y)], WOOD_D, 4)

    # ---- the guard dog: huge, beaming, holding the ladder with both paws ----
    # wagging tail with motion arcs (behind body, far left)
    for r, a0, a1 in [(118, 150, 235), (158, 150, 235), (198, 155, 230)]:
        d.arc(box(210 - r, 640 - r, 210 + r, 640 + r), a0, a1,
              fill=(255, 240, 200), width=P(9))
    line(d, [(238, 742), (128, 640), (96, 540)], DOG_D, 44)
    line(d, [(238, 742), (128, 640), (96, 540)], DOG, 30)
    ellipse(d, (66, 500, 130, 566), DOG_L, INK, 5)
    # hind legs and big feet
    rrect(d, (238, 760, 330, 918), 40, DOG, INK, 7)
    rrect(d, (352, 760, 444, 918), 40, DOG, INK, 7)
    ellipse(d, (206, 884, 356, 946), DOG_L, INK, 7)
    ellipse(d, (336, 884, 486, 946), DOG_L, INK, 7)
    for fx in (262, 392):
        for dx in (-34, 0, 34):
            line(d, [(fx + dx, 896), (fx + dx, 922)], INK, 5)
    # round belly body
    ellipse(d, (196, 470, 500, 830), DOG, INK, 8)
    ellipse(d, (258, 560, 438, 806), DOG_L, None, 1)
    # front legs stretched out: one paw grips the ladder, one props the sack
    line(d, [(420, 596), (566, 612)], DOG, 56)
    line(d, [(428, 508), (584, 538)], DOG, 56)
    ellipse(d, (540, 576, 614, 650), DOG_L, INK, 7)   # paw under loot sack
    ellipse(d, (552, 500, 626, 576), DOG_L, INK, 7)   # paw gripping ladder rail
    for px, py in [(577, 613), (589, 538)]:
        for dx in (-20, 0, 20):
            line(d, [(px + dx, py + 16), (px + dx, py + 34)], INK, 5)
    # head: floppy ears, dopey proud grin, tongue out
    ellipse(d, (196, 300, 286, 520), DOG_D, INK, 7)   # left ear
    ellipse(d, (404, 292, 492, 500), DOG_D, INK, 7)   # right ear
    ellipse(d, (228, 252, 472, 520), DOG, INK, 8)
    ellipse(d, (300, 300, 400, 400), DOG_L, None, 1)  # forehead patch
    # happy closed eyes (upward arcs) + raised brows
    d.arc(box(272, 330, 336, 392), 200, 340, fill=INK, width=P(11))
    d.arc(box(368, 330, 432, 392), 200, 340, fill=INK, width=P(11))
    d.arc(box(268, 300, 340, 348), 205, 335, fill=INK, width=P(8))
    d.arc(box(364, 300, 436, 348), 205, 335, fill=INK, width=P(8))
    # muzzle, nose, huge grin, tongue lolling
    ellipse(d, (288, 404, 424, 512), DOG_L, INK, 6)
    ellipse(d, (326, 402, 388, 452), INK, None, 1)
    ellipse(d, (340, 410, 366, 428), (120, 110, 130), None, 1)
    d.arc(box(300, 420, 416, 516), 15, 165, fill=INK, width=P(10))
    rrect(d, (336, 478, 392, 566), 24, PINK, INK, 6)
    line(d, [(364, 492), (364, 548)], (214, 110, 128), 6)
    ellipse(d, (252, 420, 308, 462), (246, 170, 150), None, 1)  # blush
    ellipse(d, (404, 420, 460, 462), (246, 170, 150), None, 1)
    # guard collar with a big shiny star badge (no words needed)
    d.arc(box(252, 452, 452, 580), 25, 155, fill=COLLAR, width=P(34))
    d.arc(box(252, 452, 452, 580), 25, 155, fill=INK, width=P(4))
    star(d, 352, 560, 46, 19, GOLD)
    ellipse(d, (340, 548, 364, 572), (255, 232, 150), INK, 3)
    heart(d, 168, 330, 30)
    heart(d, 516, 300, 22)

    # ---- the tiny raccoon thief, atop the ladder, cheeks stuffed ----
    # striped tail curling behind
    line(d, [(648, 470), (724, 520), (742, 428)], RAC_D, 40)
    line(d, [(648, 470), (724, 520), (742, 428)], RAC, 26)
    for tx, ty in [(700, 512), (730, 478), (740, 440)]:
        ellipse(d, (tx - 16, ty - 16, tx + 16, ty + 16), RAC_D, None, 1)
    # body leaning toward the jar, one foot on a rung
    ellipse(d, (596, 392, 716, 540), RAC, INK, 7)
    ellipse(d, (624, 446, 692, 530), RAC_L, None, 1)
    line(d, [(640, 522), (632, 512)], RAC, 30)        # foot planted on top rung
    ellipse(d, (604, 492, 664, 526), RAC_D, INK, 5)
    line(d, [(692, 522), (716, 578)], RAC, 30)        # other leg dangling happily
    ellipse(d, (692, 562, 748, 596), RAC_D, INK, 5)
    # arm stretched deep toward the cookie jar, paw clutching a cookie
    line(d, [(688, 440), (806, 386)], RAC, 32)
    ellipse(d, (788, 360, 840, 412), RAC_D, INK, 5)
    cookie(d, 838, 356, 34)
    # other arm hugging a bulging loot sack
    poly(d, [(560, 470), (640, 446), (668, 560), (596, 620), (540, 566)],
         (176, 140, 96))
    cookie(d, 592, 470, 26)
    cookie(d, 632, 458, 22)
    ellipse(d, (604, 428, 646, 462), RED, INK, 4)     # lollipop poking out
    line(d, [(625, 458), (618, 492)], WHITE, 7)
    line(d, [(648, 470), (588, 516)], RAC, 30)
    ellipse(d, (560, 498, 610, 546), RAC_D, INK, 5)
    # head: mask, pointy ears, smug stuffed cheeks, wink
    poly(d, [(612, 330), (626, 272), (664, 318)], RAC)
    poly(d, [(688, 318), (722, 270), (736, 332)], RAC)
    poly(d, [(626, 322), (634, 292), (654, 318)], PINK, None, 1)
    poly(d, [(696, 316), (716, 292), (722, 324)], PINK, None, 1)
    ellipse(d, (600, 306, 748, 452), RAC, INK, 7)
    ellipse(d, (604, 352, 744, 410), RAC_D, None, 1)  # bandit mask
    ellipse(d, (640, 362, 676, 398), WHITE, INK, 4)
    ellipse(d, (648, 372, 668, 392), INK, None, 1)    # open eye, gleeful
    d.arc(box(688, 362, 724, 396), 200, 340, fill=WHITE, width=P(8))  # wink
    ellipse(d, (606, 398, 668, 452), RAC_L, None, 1)  # stuffed cheek L
    ellipse(d, (684, 398, 746, 452), RAC_L, None, 1)  # stuffed cheek R
    ellipse(d, (656, 402, 696, 434), INK, None, 1)    # nose
    d.arc(box(644, 408, 714, 462), 20, 160, fill=INK, width=P(8))  # smug grin
    cookie(d, 724, 446, 20)                            # cookie in mouth corner

    # ---- falling cookies, crumb trail, paw prints: the heist trail ----
    cookie(d, 770, 560, 26)
    cookie(d, 700, 660, 22)
    cookie(d, 806, 726, 28)
    for cx, cy, r in [(640, 760, 9), (586, 812, 8), (520, 856, 9),
                      (452, 900, 8), (880, 830, 9), (820, 884, 8)]:
        ellipse(d, (cx - r, cy - r, cx + r, cy + r), COOKIE, INK, 3)
    for px, py, a in [(150, 962, 0.4), (262, 986, -0.3), (700, 952, 0.3),
                      (812, 978, -0.4)]:
        ellipse(d, (px - 17, py - 13, px + 17, py + 13), (70, 46, 58), None, 1)
        for k in (-1, 0, 1):
            tx = px + k * 20 + 14 * math.sin(a)
            ty = py - 24 - 6 * abs(k)
            ellipse(d, (tx - 8, ty - 10, tx + 8, ty + 10), (70, 46, 58), None, 1)
    # sparkle of triumph around the jar
    for sx, sy in [(830, 300), (986, 300), (770, 330)]:
        star(d, sx, sy, 18, 7, (255, 240, 170))

    return img.resize((1024, 1024), Image.LANCZOS)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    draw().save(out, "PNG", optimize=True)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
