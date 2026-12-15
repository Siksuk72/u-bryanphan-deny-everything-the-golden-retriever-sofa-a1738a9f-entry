#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Procedural editorial cartoon drawn with Pillow at 2x supersampling,
downscaled to a 1024x1024 PNG at /output/entry.png.
A golden retriever sits proudly, deadpan, in the middle of an exploded
sofa cushion. It clearly did nothing.
"""
# Craft: dog dead-centre and deadpan amid maximal cushion wreckage — innocence reads instantly because chaos frames, never touches, him.
import math
import os
import random

from PIL import Image, ImageDraw

SS = 2                      # supersample factor
W = H = 1024
OUT = "/output/entry.png"

INK = (43, 30, 22)          # warm near-black outline
WALL = (23, 94, 99)         # deep teal
WALL_DARK = (17, 74, 79)
FLOOR = (176, 122, 69)      # warm wood
FLOOR_LINE = (146, 98, 52)
SOFA = (214, 73, 59)        # coral red
SOFA_DARK = (178, 52, 42)
SOFA_LIGHT = (228, 98, 80)
CUSHION = (244, 233, 212)   # cream side cushions
CUSHION_SHADE = (224, 207, 178)
TORN = (233, 161, 59)       # the late mustard cushion
TORN_DARK = (196, 128, 38)
GOLD = (232, 163, 61)       # retriever coat
GOLD_DARK = (199, 124, 36)  # ears / shading
GOLD_LIGHT = (246, 196, 110)
CREAM = (252, 238, 210)     # muzzle / chest
FLUFF = (255, 252, 246)
FLUFF_SHADE = (232, 226, 214)
COLLAR = (178, 52, 42)


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def pts(coords):
    return [(s(x), s(y)) for x, y in coords]


def blob(d, cx, cy, r, fill=FLUFF, outline=INK, width=6, seed=0, squash=0.82):
    """A wobbly cloud puff: one closed wavy polygon, filled + outlined."""
    rng = random.Random(seed)
    bumps = rng.randint(7, 10)
    phase = rng.uniform(0, math.tau)
    wob = [rng.uniform(0.78, 1.12) for _ in range(bumps)]
    points = []
    steps = bumps * 6
    for i in range(steps):
        t = i / steps
        ang = t * math.tau
        # smooth interpolation between per-bump radii
        f = t * bumps
        i0 = int(f) % bumps
        i1 = (i0 + 1) % bumps
        frac = f - int(f)
        frac = frac * frac * (3 - 2 * frac)
        rad = r * (wob[i0] * (1 - frac) + wob[i1] * frac)
        rad *= 1 + 0.10 * math.sin(ang * bumps + phase)
        points.append((cx + rad * math.cos(ang),
                       cy + rad * squash * math.sin(ang)))
    d.polygon(pts(points), fill=fill)
    d.line(pts(points + [points[0]]), fill=outline, width=s(width),
           joint="curve")


def rotated_ellipse(base, cx, cy, rx, ry, angle, fill, outline=INK, width=7):
    """Ellipse rotated about its centre, composited onto base."""
    pad = int(max(rx, ry) + width + 4)
    layer = Image.new("RGBA", (s(pad * 2), s(pad * 2)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(pad - rx, pad - ry, pad + rx, pad + ry),
               fill=fill + (255,), outline=outline + (255,), width=s(width))
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=False)
    base.alpha_composite(layer, (s(cx - pad), s(cy - pad)))


def thick_curve(d, coords, fill, width, outline_width=None):
    """A stroked curve with a dark underlay so it reads as outlined."""
    if outline_width:
        d.line(pts(coords), fill=INK, width=s(outline_width), joint="curve")
    d.line(pts(coords), fill=fill, width=s(width), joint="curve")


def draw_room(d, img):
    d.rectangle(box(0, 0, W, 852), fill=WALL)
    # subtle wall panels
    for x in (128, 896):
        d.rounded_rectangle(box(x - 78, 70, x + 78, 560), radius=s(10),
                            outline=WALL_DARK, width=s(5))
    # floor
    d.rectangle(box(0, 852, W, H), fill=FLOOR)
    d.line(pts([(0, 852), (W, 852)]), fill=INK, width=s(7))
    for y in (908, 964):
        d.line(pts([(0, y), (W, y)]), fill=FLOOR_LINE, width=s(4))
    for x, y in ((180, 880), (560, 880), (860, 936), (330, 936), (700, 990)):
        d.line(pts([(x, y - 26), (x, y + 26)]), fill=FLOOR_LINE, width=s(4))
    # crooked picture frame, knocked askew by the blast (left)
    frame = Image.new("RGBA", (s(300), s(300)), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle(box(55, 75, 245, 225), radius=s(8),
                         fill=CREAM + (255,), outline=INK + (255,), width=s(9))
    fd.rounded_rectangle(box(78, 98, 222, 202), radius=s(5),
                         fill=(127, 181, 173, 255), outline=INK + (255,),
                         width=s(5))
    # little bone portrait inside
    fd.line(pts([(112, 168), (188, 128)]), fill=FLUFF, width=s(26))
    for bx, by in ((104, 158), (118, 182), (182, 116), (196, 140)):
        fd.ellipse(box(bx - 17, by - 17, bx + 17, by + 17), fill=FLUFF)
    fd.line(pts([(112, 168), (188, 128)]), fill=FLUFF, width=s(20))
    frame = frame.rotate(11, resample=Image.BICUBIC, expand=False)
    img.alpha_composite(frame, (s(28), s(58)))
    # small round clock, also crooked (right), hands at blast o'clock
    clock = Image.new("RGBA", (s(240), s(240)), (0, 0, 0, 0))
    cd = ImageDraw.Draw(clock)
    cd.ellipse(box(45, 45, 195, 195), fill=CREAM + (255,),
               outline=INK + (255,), width=s(9))
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        cd.line(pts([(120 + 58 * math.cos(a), 120 + 58 * math.sin(a)),
                     (120 + 68 * math.cos(a), 120 + 68 * math.sin(a))]),
                fill=INK, width=s(5))
    cd.line(pts([(120, 120), (120, 74)]), fill=INK, width=s(8))
    cd.line(pts([(120, 120), (152, 138)]), fill=SOFA, width=s(8))
    cd.ellipse(box(112, 112, 128, 128), fill=INK)
    clock = clock.rotate(-14, resample=Image.BICUBIC, expand=False)
    img.alpha_composite(clock, (s(748), s(66)))


def draw_sofa_back(d):
    # shadow on the floor
    d.ellipse(box(70, 856, 954, 946), fill=(140, 92, 48))
    # backrest
    d.rounded_rectangle(box(118, 338, 906, 712), radius=s(64),
                        fill=SOFA, outline=INK, width=s(9))
    # back cushions (left / right intact, centre one is... gone)
    for x0, x1 in ((152, 392), (632, 872)):
        d.rounded_rectangle(box(x0, 372, x1, 618), radius=s(44),
                            fill=SOFA_LIGHT, outline=INK, width=s(7))
        cx = (x0 + x1) // 2
        d.ellipse(box(cx - 11, 484, cx + 11, 506), fill=SOFA_DARK,
                   outline=INK, width=s(4))
    # scorch-free blast scuffs where the centre cushion used to be
    d.rounded_rectangle(box(408, 380, 616, 612), radius=s(40),
                        fill=SOFA_DARK, outline=INK, width=s(6))
    for x, y, ln in ((448, 430, 46), (540, 470, 58), (470, 540, 40),
                     (566, 556, 34)):
        d.line(pts([(x, y), (x + ln, y - 14)]), fill=INK, width=s(5))


def draw_explosion(d):
    """Torn mustard fabric flaps + the stuffing mound the dog sits in."""
    # stuffing mound behind / under the dog
    blob(d, 392, 676, 96, seed=11)
    blob(d, 632, 676, 96, seed=12)
    blob(d, 512, 716, 120, seed=13)
    blob(d, 430, 742, 84, seed=14)
    blob(d, 594, 742, 84, seed=15)
    # torn fabric flaps, zigzag edges, pointing outward
    left_flap = [(404, 612), (330, 648), (378, 664), (318, 700),
                 (382, 706), (340, 752), (420, 742), (436, 668)]
    right_flap = [(1024 - x, y) for x, y in left_flap]
    for flap in (left_flap, right_flap):
        d.polygon(pts(flap), fill=TORN)
        d.line(pts(flap + [flap[0]]), fill=INK, width=s(7), joint="curve")
    # ripped seam stitching on the flaps
    for x, y in ((398, 648), (386, 686), (392, 722)):
        d.line(pts([(x - 12, y), (x + 12, y + 8)]), fill=TORN_DARK,
               width=s(5))
        d.line(pts([(1024 - x + 12, y), (1024 - x - 12, y + 8)]),
               fill=TORN_DARK, width=s(5))
    # loose threads curling off the wreckage
    for coords in ([(420, 640), (392, 612), (402, 584), (378, 566)],
                   [(604, 640), (632, 612), (622, 584), (646, 566)]):
        d.line(pts(coords), fill=TORN_DARK, width=s(5), joint="curve")


def draw_dog(d, img):
    cx = 512
    # tail sweeping out to the right, tip up, very pleased with itself
    tail = [(618, 742), (716, 752), (792, 716), (826, 648)]
    thick_curve(d, tail, GOLD, 52, outline_width=68)
    blob(d, 830, 636, 40, fill=GOLD_LIGHT, seed=21)
    # haunches
    for hx in (382, 642):
        d.ellipse(box(hx - 104, 668, hx + 104, 852), fill=GOLD,
                   outline=INK, width=s(8))
    # hind paws poking out sideways
    for px, flip in ((306, -1), (718, 1)):
        d.ellipse(box(px - 66, 806, px + 66, 866), fill=GOLD_LIGHT,
                   outline=INK, width=s(7))
        for t in (-30, 0, 30):
            d.line(pts([(px + t, 822), (px + t, 848)]), fill=INK, width=s(5))
    # body / chest
    d.ellipse(box(cx - 158, 478, cx + 158, 838), fill=GOLD,
               outline=INK, width=s(9))
    d.ellipse(box(cx - 92, 560, cx + 92, 828), fill=CREAM)
    # chest fur zigzag where cream meets gold
    zig = [(cx - 88 + i * 22, 606 + (16 if i % 2 else -6)) for i in range(9)]
    d.line(pts(zig), fill=INK, width=s(5), joint="curve")
    # front legs, ramrod straight, innocent posture
    for lx in (452, 572):
        d.rounded_rectangle(box(lx - 34, 676, lx + 34, 848), radius=s(30),
                            fill=GOLD, outline=INK, width=s(8))
        d.ellipse(box(lx - 48, 820, lx + 48, 874), fill=GOLD_LIGHT,
                   outline=INK, width=s(7))
        for t in (-22, 0, 22):
            d.line(pts([(lx + t, 838), (lx + t, 862)]), fill=INK, width=s(5))
    # collar + tag
    d.polygon(pts([(cx - 118, 520), (cx + 118, 520),
                   (cx + 96, 574), (cx - 96, 574)]), fill=COLLAR)
    d.line(pts([(cx - 118, 520), (cx + 118, 520), (cx + 96, 574),
                (cx - 96, 574), (cx - 118, 520)]),
           fill=INK, width=s(7), joint="curve")
    d.ellipse(box(cx - 24, 566, cx + 24, 614), fill=TORN,
              outline=INK, width=s(6))
    d.ellipse(box(cx - 7, 578, cx + 7, 592), fill=INK)
    # floppy ears first (behind the head)
    rotated_ellipse(img, cx - 158, 428, 62, 128, -18, GOLD_DARK, width=8)
    rotated_ellipse(img, cx + 158, 428, 62, 128, 18, GOLD_DARK, width=8)
    d = ImageDraw.Draw(img)
    # head
    d.ellipse(box(cx - 172, 252, cx + 172, 552), fill=GOLD,
               outline=INK, width=s(9))
    # cheek fur tufts
    for side in (-1, 1):
        for i, dy in enumerate((452, 492)):
            bx = cx + side * 160
            d.polygon(pts([(bx, dy - 26), (bx + side * 44, dy + 6),
                           (bx - side * 6, dy + 30)]), fill=GOLD)
            d.line(pts([(bx, dy - 26), (bx + side * 44, dy + 6),
                        (bx - side * 6, dy + 30)]),
                   fill=INK, width=s(6), joint="curve")
    # forehead shine
    d.ellipse(box(cx - 96, 282, cx + 30, 348), fill=GOLD_LIGHT)
    # muzzle
    d.ellipse(box(cx - 104, 420, cx + 104, 552), fill=CREAM,
               outline=INK, width=s(7))
    # nose
    d.rounded_rectangle(box(cx - 42, 428, cx + 42, 478), radius=s(24),
                        fill=INK)
    d.ellipse(box(cx - 26, 438, cx - 4, 454), fill=(120, 104, 92))
    # deadpan mouth: one flat line, the tiniest smug hook
    d.line(pts([(cx, 478), (cx, 506)]), fill=INK, width=s(7))
    d.line(pts([(cx - 52, 514), (cx + 40, 514), (cx + 58, 504)]),
           fill=INK, width=s(7), joint="curve")
    # freckle dots on the muzzle
    for fx, fy in ((-72, 486), (-56, 502), (72, 486), (56, 502)):
        d.ellipse(box(cx + fx - 5, fy - 5, cx + fx + 5, fy + 5), fill=INK)
    # half-lidded eyes staring straight at the camera: pure denial
    for ex in (cx - 76, cx + 76):
        d.ellipse(box(ex - 21, 372, ex + 21, 420), fill=(255, 255, 255),
                   outline=INK, width=s(6))
        d.ellipse(box(ex - 13, 384, ex + 13, 418), fill=INK)
        d.ellipse(box(ex - 5, 388, ex + 5, 398), fill=(255, 255, 255))
        # heavy eyelid line across the top of the eye
        d.line(pts([(ex - 26, 382), (ex + 26, 382)]), fill=INK, width=s(10))
        d.polygon(pts([(ex - 24, 380), (ex + 24, 380),
                       (ex + 18, 366), (ex - 18, 366)]), fill=GOLD)
        d.line(pts([(ex - 24, 380), (ex + 24, 380)]), fill=INK, width=s(7))
    # raised, unbothered eyebrows
    d.line(pts([(cx - 108, 334), (cx - 48, 334)]), fill=INK, width=s(9))
    d.line(pts([(cx + 48, 334), (cx + 108, 334)]), fill=INK, width=s(9))
    return d


def draw_sofa_front(d):
    # seat cushions left / right, still smugly intact
    for x0, x1 in ((196, 408), (616, 828)):
        d.rounded_rectangle(box(x0, 640, x1, 776), radius=s(34),
                            fill=CUSHION, outline=INK, width=s(8))
        d.line(pts([(x0 + 26, 668), (x1 - 26, 668)]), fill=CUSHION_SHADE,
               width=s(6))
    # arms
    for x0, x1 in ((66, 216), (808, 958)):
        d.rounded_rectangle(box(x0, 516, x1, 846), radius=s(52),
                            fill=SOFA_DARK, outline=INK, width=s(9))
        d.ellipse(box(x0 + 18, 532, x1 - 18, 618), fill=SOFA,
                  outline=INK, width=s(6))
    # base front + legs
    d.rounded_rectangle(box(118, 762, 906, 872), radius=s(26),
                        fill=SOFA, outline=INK, width=s(9))
    d.line(pts([(150, 806), (874, 806)]), fill=SOFA_DARK, width=s(6))
    for lx in (176, 848):
        d.polygon(pts([(lx - 26, 866), (lx + 26, 866),
                       (lx + 16, 922), (lx - 16, 922)]), fill=INK)


def draw_wreckage_front(d):
    """The exploded centre cushion, stated in front of the seat so the
    joke reads at a glance: torn mustard flaps, stuffing spilling over
    the intact cushions, one flap draped over the sofa's front edge,
    the tail sweeping through the debris, and ramrod front legs."""
    # tail sweeping over the right seat cushion, tip up
    tail = [(636, 736), (724, 724), (788, 682), (812, 624)]
    thick_curve(d, tail, GOLD, 48, outline_width=64)
    blob(d, 816, 612, 38, fill=GOLD_LIGHT, seed=22)
    # torn flaps spilling onto the intact seat cushions
    left_flap = [(424, 618), (332, 646), (384, 668), (314, 706),
                 (384, 712), (338, 758), (432, 752), (448, 672)]
    right_flap = [(1024 - x, y) for x, y in left_flap]
    for flap in (left_flap, right_flap):
        d.polygon(pts(flap), fill=TORN)
        d.line(pts(flap + [flap[0]]), fill=INK, width=s(7), joint="curve")
    for x, y in ((410, 656), (398, 696), (404, 732)):
        d.line(pts([(x - 12, y), (x + 12, y + 8)]), fill=TORN_DARK,
               width=s(5))
        d.line(pts([(1024 - x + 12, y), (1024 - x - 12, y + 8)]),
               fill=TORN_DARK, width=s(5))
    # stuffing mounded around his waist — he is sitting IN the cushion
    blob(d, 378, 722, 60, seed=61)
    blob(d, 646, 722, 60, seed=62)
    blob(d, 420, 766, 44, seed=63)
    blob(d, 604, 766, 44, seed=64)
    # one torn flap draped over the front edge, between his paws
    drape = [(468, 760), (556, 760), (546, 838), (512, 810), (478, 838)]
    d.polygon(pts(drape), fill=TORN)
    d.line(pts(drape + [drape[0]]), fill=INK, width=s(7), joint="curve")
    d.line(pts([(492, 786), (532, 786)]), fill=TORN_DARK, width=s(5))
    # front legs re-stated over the wreckage, paws on the sofa edge
    for lx in (452, 572):
        d.rounded_rectangle(box(lx - 34, 668, lx + 34, 792), radius=s(30),
                            fill=GOLD, outline=INK, width=s(8))
        d.ellipse(box(lx - 50, 756, lx + 50, 812), fill=GOLD_LIGHT,
                   outline=INK, width=s(7))
        for t in (-22, 0, 22):
            d.line(pts([(lx + t, 774), (lx + t, 798)]), fill=INK, width=s(5))


def draw_fluff_everywhere(d):
    """Stuffing in the air, on the arms, on the floor. Everywhere."""
    airborne = [
        (150, 300, 44), (262, 196, 34), (392, 128, 30), (640, 116, 36),
        (786, 210, 30), (884, 330, 42), (96, 452, 36), (928, 470, 34),
        (300, 330, 26), (724, 322, 26), (512, 92, 28), (196, 120, 26),
        (838, 110, 24),
    ]
    for i, (x, y, r) in enumerate(airborne):
        blob(d, x, y, r, seed=100 + i)
    # small drifting bits
    rng = random.Random(7)
    for i in range(26):
        x = rng.uniform(60, 964)
        y = rng.uniform(70, 620)
        if 330 < x < 694 and 230 < y < 580:
            continue  # keep the face clear
        r = rng.uniform(7, 14)
        d.ellipse(box(x - r, y - r * 0.7, x + r, y + r * 0.7),
                  fill=FLUFF, outline=INK, width=s(3))
    # landed on the arms and seat
    blob(d, 140, 556, 40, seed=31)
    blob(d, 884, 556, 40, seed=32)
    blob(d, 282, 664, 36, seed=33)
    blob(d, 742, 664, 36, seed=34)
    # drifts on the floor
    blob(d, 168, 946, 62, seed=41, squash=0.55)
    blob(d, 856, 946, 62, seed=42, squash=0.55)
    blob(d, 392, 978, 48, seed=43, squash=0.5)
    blob(d, 632, 978, 48, seed=44, squash=0.5)
    blob(d, 512, 936, 40, seed=45, squash=0.55)
    # one incriminating tuft stuck to each ear
    blob(d, 352, 500, 30, seed=51)
    blob(d, 672, 500, 30, seed=52)


def main():
    img = Image.new("RGBA", (s(W), s(H)), WALL + (255,))
    d = ImageDraw.Draw(img)

    draw_room(d, img)
    d = ImageDraw.Draw(img)
    draw_sofa_back(d)
    draw_explosion(d)
    d = draw_dog(d, img)
    # sofa front overlaps the dog's lower body so he sits *in* the wreck
    # (arms + base only; seat cushions drawn before re-stating the paws)
    draw_sofa_front(d)
    draw_wreckage_front(d)
    draw_fluff_everywhere(d)
    # the single most damning piece of evidence: fluff on his head
    blob(d, 512, 246, 52, seed=99)
    blob(d, 458, 268, 30, seed=98)

    img = img.convert("RGB").resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size[0]}x{img.size[1]} "
          f"{os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
