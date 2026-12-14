"""Loaf Achieved: a flour-dusted robot presents its first sourdough.

Procedural PIL illustration, 1024x1024. Writes entry.png into the
MAKEFUN_OUTPUT_DIR folder when set, otherwise /output. A local copy is
kept only as a best-effort extra so a read-only working folder can
never fail the run.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
INK = (74, 44, 26)
CREAM = (255, 243, 214)
TEAL = (38, 150, 143)
TEAL_DARK = (24, 105, 104)
TEAL_LIGHT = (96, 196, 183)
AMBER = (245, 166, 35)
CRUST = (214, 138, 58)
CRUST_DARK = (166, 94, 36)
CRUST_LIGHT = (244, 190, 105)
FLOUR = (255, 250, 238)


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for y in range(y0, y1):
        draw.line([(x0, y), (x1, y)], fill=mix(top, bottom, (y - y0) / span))


def thick_line(draw, pts, fill, width, outline=INK, ow=5):
    if outline:
        draw.line(pts, fill=outline, width=width + ow * 2, joint="curve")
    draw.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width // 2
        draw.ellipse([x - r, y - r, x + r, y + r], fill=fill,
                     outline=outline, width=ow if outline else 1)


def blob(draw, cx, cy, r, fill, rng, outline=None, ow=5, wobble=0.22):
    phase = rng.uniform(0, math.tau)
    pts = []
    for i in range(72):
        ang = i / 72 * math.tau
        rr = r * (1 + wobble * math.sin(3 * ang + phase)
                  + 0.45 * wobble * math.sin(7 * ang + phase * 2))
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.82))
    draw.polygon(pts, fill=fill, outline=outline, width=ow if outline else 1)
    return pts


def speckle(draw, box, count, rng, color=FLOUR, rmax=7):
    x0, y0, x1, y1 = box
    for _ in range(count):
        x = rng.uniform(x0, x1)
        y = rng.uniform(y0, y1)
        r = rng.uniform(1.5, rmax)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=color)


def kitchen(draw, rng):
    vgrad(draw, (0, 0, W, 780), (246, 199, 138), (219, 145, 84))
    # tiled backsplash
    for row in range(4):
        for col in range(9):
            x = col * 118 - (40 if row % 2 else 0)
            y = 452 + row * 82
            tone = mix((168, 196, 170), (222, 226, 190), (row + col) % 3 / 2)
            draw.rounded_rectangle([x + 4, y + 4, x + 114, y + 78], 10,
                                   fill=tone, outline=(150, 128, 92), width=3)
    # arched window, left
    draw.rounded_rectangle([38, 52, 336, 452], 90, fill=INK)
    draw.rounded_rectangle([54, 68, 320, 436], 78, fill=(255, 224, 160))
    vgrad(draw, (70, 84, 304, 420), (255, 236, 180), (255, 190, 110))
    draw.ellipse([92, 104, 212, 224], fill=(255, 246, 200))
    draw.ellipse([108, 120, 196, 208], fill=(255, 214, 120))
    for hx, hy, hr in [(120, 436, 90), (260, 436, 80)]:
        draw.pieslice([hx - hr, hy - hr // 2, hx + hr, hy + hr // 2],
                      180, 360, fill=(214, 150, 92))
    draw.line([(187, 68), (187, 436)], fill=INK, width=12)
    draw.line([(54, 252), (320, 252)], fill=INK, width=12)
    # shelf with jars, right
    draw.rounded_rectangle([648, 196, 992, 222], 8, fill=(122, 76, 42),
                           outline=INK, width=5)
    jar_cols = [(196, 84, 60), (240, 200, 120), (120, 170, 120), (90, 140, 180)]
    for i, col in enumerate(jar_cols):
        x = 672 + i * 82
        draw.rounded_rectangle([x, 118, x + 58, 198], 14, fill=col,
                               outline=INK, width=5)
        draw.rounded_rectangle([x + 6, 104, x + 52, 124], 8,
                               fill=(90, 56, 32), outline=INK, width=4)
        draw.ellipse([x + 14, 140, x + 44, 172], fill=mix(col, CREAM, 0.45))
    # hanging pans
    for x, r in [(716, 46), (836, 58), (948, 42)]:
        draw.line([(x, 238), (x, 282)], fill=INK, width=7)
        draw.ellipse([x - r, 282, x + r, 282 + r * 2], fill=(70, 74, 84),
                     outline=INK, width=6)
        draw.ellipse([x - r + 14, 296, x + r - 14, 282 + r * 2 - 14],
                     fill=(112, 118, 130))
    # string lights across the top
    for i in range(11):
        x = 30 + i * 96
        y = 26 + int(20 * math.sin(i / 10 * math.pi))
        draw.line([(x - 48, y - 14), (x, y + 8), (x + 48, y - 14)],
                   fill=(90, 56, 32), width=4)
        draw.ellipse([x - 13, y + 6, x + 13, y + 34], fill=(255, 214, 110),
                     outline=INK, width=4)
    # counter
    vgrad(draw, (0, 768, W, H), (150, 94, 52), (96, 56, 30))
    draw.rectangle([0, 768, W, 792], fill=(186, 124, 70))
    for i in range(6):
        y = 830 + i * 34
        draw.line([(0, y), (W, y + rng.randint(-6, 6))],
                  fill=(80, 46, 24), width=4)
    # small props: bowl of eggs + rolling pin, left
    draw.pieslice([52, 726, 238, 846], 0, 180, fill=(196, 84, 60),
                  outline=INK, width=6)
    for ex, ey in [(104, 762), (146, 748), (186, 764)]:
        draw.ellipse([ex - 24, ey - 30, ex + 24, ey + 22], fill=CREAM,
                      outline=INK, width=4)
    thick_line(draw, [(56, 918), (268, 884)], (222, 170, 110), 34)
    thick_line(draw, [(56, 918), (16, 926)], (150, 94, 52), 16)
    thick_line(draw, [(268, 884), (310, 878)], (150, 94, 52), 16)


def robot(draw, rng):
    # stubby legs and feet
    for x in (356, 486):
        draw.rounded_rectangle([x, 852, x + 58, 928], 18, fill=TEAL_DARK,
                               outline=INK, width=6)
        draw.rounded_rectangle([x - 16, 918, x + 84, 956], 16,
                               fill=(196, 84, 60), outline=INK, width=6)
    # round body
    draw.ellipse([238, 478, 634, 896], fill=TEAL, outline=INK, width=9)
    draw.ellipse([276, 508, 470, 680], fill=TEAL_LIGHT)
    draw.ellipse([238, 478, 634, 896], outline=INK, width=9)
    # rivets
    for ang in range(0, 360, 45):
        x = 436 + 186 * math.cos(math.radians(ang))
        y = 687 + 196 * math.sin(math.radians(ang))
        draw.ellipse([x - 8, y - 8, x + 8, y + 8], fill=TEAL_DARK,
                     outline=INK, width=3)
    # antenna with a warm bulb
    thick_line(draw, [(436, 486), (436, 420)], TEAL_DARK, 16)
    draw.ellipse([404, 372, 468, 436], fill=AMBER, outline=INK, width=6)
    draw.ellipse([420, 386, 446, 412], fill=(255, 236, 170))
    # one big amber eye, squinting with pride, glancing up at the loaf
    draw.ellipse([352, 540, 520, 708], fill=(255, 252, 240),
                 outline=INK, width=9)
    draw.ellipse([392, 566, 492, 666], fill=AMBER, outline=INK, width=6)
    draw.ellipse([426, 590, 478, 642], fill=(40, 26, 18))
    draw.ellipse([440, 596, 462, 618], fill=(255, 255, 255))
    # heavy proud eyelid sweeping down over the top of the eye
    draw.pieslice([346, 528, 526, 700], 180, 360, fill=TEAL)
    draw.arc([346, 528, 526, 700], 180, 360, fill=INK, width=9)
    draw.line([(352, 614), (520, 600)], fill=INK, width=10)
    # raised brow
    draw.arc([356, 500, 516, 600], 200, 335, fill=INK, width=12)
    # smug little smirk tucked under the eye + rosy cheeks
    draw.arc([424, 682, 512, 730], 20, 140, fill=INK, width=9)
    draw.line([(500, 700), (518, 688)], fill=INK, width=9)
    draw.ellipse([292, 648, 356, 694], fill=(244, 150, 120))
    draw.ellipse([516, 648, 580, 694], fill=(244, 150, 120))
    # apron
    draw.polygon([(338, 724), (534, 724), (566, 892), (306, 892)],
                 fill=CREAM, outline=INK, width=7)
    thick_line(draw, [(356, 726), (330, 648)], CREAM, 20)
    thick_line(draw, [(516, 726), (542, 648)], CREAM, 20)
    draw.rounded_rectangle([386, 792, 486, 868], 12, outline=(196, 150, 96),
                           width=6)
    draw.line([(306, 760), (566, 760)], fill=(196, 150, 96), width=5)
    # flour dusting: patches and speckles all over
    blob(draw, 330, 560, 52, FLOUR, rng, wobble=0.35)
    blob(draw, 560, 800, 44, FLOUR, rng, wobble=0.35)
    blob(draw, 436, 838, 40, FLOUR, rng, wobble=0.4)
    speckle(draw, (260, 500, 620, 880), 130, rng, rmax=6)


def arms_and_board(draw, rng):
    # arms reaching up: left steady, right straining under the heavy end
    thick_line(draw, [(268, 660), (196, 540), (238, 448)], TEAL, 52)
    thick_line(draw, [(604, 660), (720, 590), (812, 540)], TEAL, 52)
    # board, tilting down toward the right under the loaf's weight
    board = [(150, 408), (928, 516), (928, 556), (150, 448)]
    draw.polygon(board, fill=(186, 124, 70), outline=INK, width=8)
    for t in (0.25, 0.55, 0.85):
        y0 = 408 + 40 * t
        draw.line([(170, y0 + 4), (908, y0 + 108)], fill=(150, 94, 52),
                   width=5)
    draw.ellipse([150, 408, 196, 448], fill=(150, 94, 52), outline=INK,
                 width=6)
    # mitten hands gripping the board underside
    for hx, hy in [(238, 446), (812, 538)]:
        draw.ellipse([hx - 42, hy - 30, hx + 42, hy + 40], fill=TEAL_LIGHT,
                     outline=INK, width=7)
        for fx in (-24, 0, 24):
            draw.line([(hx + fx, hy - 26), (hx + fx, hy + 6)], fill=INK,
                       width=5)
    speckle(draw, (180, 420, 900, 540), 60, rng, rmax=5)


def loaf_layer(rng):
    layer = Image.new("RGBA", (820, 460), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # giant round loaf, layered crust tones for a baked gradient feel
    d.ellipse([40, 60, 780, 430], fill=CRUST_DARK, outline=INK, width=10)
    d.ellipse([58, 66, 762, 404], fill=CRUST)
    d.ellipse([96, 78, 720, 330], fill=mix(CRUST, CRUST_LIGHT, 0.55))
    d.ellipse([170, 92, 640, 260], fill=CRUST_LIGHT)
    # flour-dusted crown
    blob(d, 410, 150, 150, (250, 226, 182), rng, wobble=0.3)
    blob(d, 280, 180, 90, (250, 226, 182), rng, wobble=0.3)
    # scoring slashes that opened in the oven
    for i, cx in enumerate((250, 410, 570)):
        cy = 210 + (18 if i == 1 else 0)
        d.arc([cx - 105, cy - 70, cx + 105, cy + 90], 195, 345,
              fill=(120, 66, 28), width=26)
        d.arc([cx - 105, cy - 78, cx + 105, cy + 82], 195, 345,
              fill=(255, 238, 200), width=15)
    speckle(d, (90, 80, 740, 380), 90, rng, color=(255, 240, 210), rmax=6)
    return layer.rotate(-9, resample=Image.BICUBIC, expand=True)


def flour_burst(draw, rng):
    # exploded flour bag, bottom right, tipped over
    for cx, cy, r in [(786, 726, 62), (884, 700, 76), (958, 762, 60),
                       (856, 786, 84), (742, 800, 48)]:
        blob(draw, cx, cy, r, FLOUR, rng, wobble=0.28)
    bag = [(768, 800), (916, 762), (958, 922), (806, 962)]
    draw.polygon(bag, fill=(222, 196, 150), outline=INK, width=8)
    draw.polygon([(768, 800), (916, 762), (928, 812), (782, 850)],
                 fill=(240, 220, 180), outline=INK, width=6)
    # wheat stalk emblem drawn with shapes, no text anywhere
    thick_line(draw, [(862, 936), (862, 856)], (196, 138, 58), 8, outline=None)
    for i in range(4):
        y = 928 - i * 20
        draw.ellipse([826, y - 26, 862, y + 6], fill=(230, 176, 84),
                      outline=INK, width=4)
        draw.ellipse([862, y - 26, 898, y + 6], fill=(230, 176, 84),
                      outline=INK, width=4)
    # flour pile spilling across the counter
    blob(draw, 716, 946, 84, FLOUR, rng, wobble=0.25)
    blob(draw, 588, 966, 58, FLOUR, rng, wobble=0.25)
    speckle(draw, (620, 620, 1010, 980), 160, rng, rmax=8)
    speckle(draw, (0, 0, W, H), 70, rng, rmax=4)


def render():
    rng = random.Random(20261214)
    img = Image.new("RGB", (W, H), (246, 199, 138))
    draw = ImageDraw.Draw(img, "RGBA")
    kitchen(draw, rng)
    # warm window light slanting across the scene
    draw.polygon([(60, 90), (330, 90), (760, 780), (300, 780)],
                 fill=(255, 226, 150, 52))
    draw.polygon([(330, 200), (330, 440), (980, 900), (760, 900)],
                 fill=(255, 214, 130, 36))
    robot(draw, rng)
    arms_and_board(draw, rng)
    loaf = loaf_layer(rng)
    img.paste(loaf, (128, 66), loaf)
    draw = ImageDraw.Draw(img, "RGBA")
    # the loaf sagging and drooping over the right tip of the board
    blob(draw, 902, 512, 74, CRUST, rng, outline=INK, ow=8, wobble=0.18)
    blob(draw, 918, 576, 46, CRUST_LIGHT, rng, outline=INK, ow=7, wobble=0.2)
    blob(draw, 928, 636, 26, CRUST_LIGHT, rng, outline=INK, ow=6, wobble=0.2)
    draw.arc([852, 470, 952, 560], 200, 330, fill=(255, 238, 200), width=13)
    flour_burst(draw, rng)
    # steam curls rising off the crust
    for sx in (330, 520, 700):
        pts = [(sx + int(15 * math.sin(t / 16)), 156 - t)
               for t in range(0, 116, 4)]
        draw.line(pts, fill=(255, 252, 244, 150), width=12, joint="curve")
    # cinematic warm glow + vignette
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-220, -260, 760, 720], fill=120)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    warm = Image.new("RGB", (W, H), (255, 206, 130))
    img = Image.composite(warm, img, glow.point(lambda v: int(v * 0.55)))
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-260, -200, W + 260, H + 240], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(120))
    dark = Image.new("RGB", (W, H), (52, 28, 16))
    img = Image.composite(img, dark, vig.point(lambda v: int(90 + v * 0.65)))
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    img = render()
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)
    try:
        img.save("entry.png", optimize=True)
    except OSError:
        pass


if __name__ == "__main__":
    main()
