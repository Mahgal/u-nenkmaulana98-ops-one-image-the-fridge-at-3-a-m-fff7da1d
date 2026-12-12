"""Draw the fridge-at-3am entry image (1024x1024 PNG), build-time generator.

One frame, one joke in two seconds: at 3 a.m. the leftovers hold a secret
meeting around a tiny table, the milk stands guard with a flashlight, and
the cake on the top shelf — one bite already missing — looks away, guilty.
No text except the clock face showing 3:00. Deterministic: fixed geometry,
no randomness, no clock reads, no timestamps in the PNG.
"""
import os

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")


def eyes(d, cx, cy, r, look=(0, 0), sleepy=False):
    """Two cartoon eyes centred at (cx, cy); look shifts the pupils."""
    for ex in (cx - r * 1.35, cx + r * 1.35):
        if sleepy:
            d.arc([ex - r, cy - r * 0.4, ex + r, cy + r * 0.4],
                  start=200, end=340, fill=(20, 20, 30), width=3)
            continue
        d.ellipse([ex - r, cy - r, ex + r, cy + r],
                  fill=(255, 255, 255), outline=(20, 20, 30), width=2)
        px, py = ex + look[0], cy + look[1]
        d.ellipse([px - r * 0.45, py - r * 0.45, px + r * 0.45, py + r * 0.45],
                  fill=(15, 15, 25))
        d.ellipse([px - r * 0.15, py - r * 0.2, px + r * 0.12, py + r * 0.07],
                  fill=(255, 255, 255))


def mouth(d, cx, cy, w, kind="smile"):
    if kind == "smile":
        d.arc([cx - w, cy - w * 0.4, cx + w, cy + w * 0.7],
              start=15, end=165, fill=(20, 20, 30), width=3)
    elif kind == "o":  # small shocked "o"
        d.ellipse([cx - w * 0.4, cy - w * 0.4, cx + w * 0.4, cy + w * 0.4],
                  fill=(40, 20, 25), outline=(20, 20, 30), width=2)
    elif kind == "flat":
        d.line([cx - w, cy, cx + w, cy], fill=(20, 20, 30), width=3)


def jar(d, x, y, w, h, body, lid, look=(0, 0)):
    """A leftover container with a lid and a face."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=14,
                        fill=body, outline=(20, 20, 30), width=3)
    d.rounded_rectangle([x - 4, y - 16, x + w + 4, y + 6], radius=8,
                        fill=lid, outline=(20, 20, 30), width=3)
    eyes(d, x + w / 2, y + h * 0.42, 9, look=look)
    mouth(d, x + w / 2, y + h * 0.68, 12)


def main():
    img = Image.new("RGB", (W, H), (10, 18, 32))
    d = ImageDraw.Draw(img)

    # Fridge interior: back wall + side walls, cold and dark at 3 a.m.
    d.rounded_rectangle([56, 36, 968, 988], radius=28,
                        fill=(22, 42, 66), outline=(58, 92, 128), width=6)
    d.rounded_rectangle([76, 56, 948, 968], radius=20, fill=(27, 50, 78))
    # Side walls shading
    d.polygon([(76, 56), (150, 56), (150, 968), (76, 968)], fill=(20, 38, 60))
    d.polygon([(948, 56), (874, 56), (874, 968), (948, 968)], fill=(20, 38, 60))
    # Moonlight beam from the top-left vent
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.polygon([(150, 56), (560, 56), (760, 968), (330, 968)],
               fill=(150, 200, 255, 26))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"),
              (0, 0))
    d = ImageDraw.Draw(img)
    # Ceiling light strip, dim at night
    d.rounded_rectangle([380, 62, 644, 84], radius=10, fill=(210, 225, 240))
    d.rounded_rectangle([396, 66, 628, 78], radius=7, fill=(140, 175, 210))

    # Wall clock showing 3:00
    cx, cy, r = 862, 158, 46
    d.ellipse([cx - r, cy - r, cx + r, cy + r],
              fill=(235, 238, 242), outline=(20, 20, 30), width=4)
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        x1 = cx + (r - 8) * math.sin(a)
        y1 = cy - (r - 8) * math.cos(a)
        x2 = cx + (r - 3) * math.sin(a)
        y2 = cy - (r - 3) * math.cos(a)
        d.line([x1, y1, x2, y2], fill=(20, 20, 30), width=3)
    d.line([cx, cy, cx + 26, cy], fill=(20, 20, 30), width=5)   # hour -> 3
    d.line([cx, cy, cx, cy - 32], fill=(20, 20, 30), width=4)   # minute -> 12
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(180, 40, 40))

    # Shelves
    for y in (330, 600, 836):
        d.rounded_rectangle([96, y, 928, y + 20], radius=8,
                            fill=(58, 92, 128), outline=(90, 130, 170), width=2)
        d.line([96, y + 4, 928, y + 4], fill=(120, 160, 200), width=2)

    # ---- Top shelf: the cake, one bite missing, looking away guilty ----
    # Cake body + frosting + cherry
    d.rounded_rectangle([300, 210, 540, 330], radius=18,
                        fill=(244, 214, 226), outline=(20, 20, 30), width=3)
    d.rounded_rectangle([300, 210, 540, 252], radius=18,
                        fill=(255, 245, 250), outline=(20, 20, 30), width=3)
    d.ellipse([398, 168, 438, 206], fill=(200, 40, 60),
              outline=(20, 20, 30), width=3)
    d.line([418, 168, 428, 148], fill=(40, 120, 60), width=4)
    # The bite: a dark wedge taken out of the cake's right side
    d.pieslice([470, 230, 560, 320], start=300, end=60, fill=(27, 50, 78))
    d.ellipse([500, 252, 548, 300], fill=(27, 50, 78))
    # Guilty eyes glancing sideways at the missing bite, small flat mouth
    eyes(d, 392, 292, 10, look=(8, 0))
    mouth(d, 392, 318, 10, kind="flat")
    # A few crumbs leading away from the bite
    for (px, py, pr) in [(560, 322, 4), (578, 326, 3), (596, 330, 3)]:
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(244, 214, 226))

    # A sleepy butter dish on the top shelf, far right
    d.rounded_rectangle([660, 272, 800, 330], radius=14,
                        fill=(250, 230, 140), outline=(20, 20, 30), width=3)
    d.rounded_rectangle([660, 262, 800, 282], radius=8,
                        fill=(220, 235, 245), outline=(20, 20, 30), width=3)
    eyes(d, 730, 308, 8, sleepy=True)

    # ---- Middle shelf: the leftovers' secret meeting ----
    # Little round table
    d.ellipse([452, 470, 572, 500], fill=(120, 82, 50),
              outline=(20, 20, 30), width=3)
    d.rectangle([500, 496, 524, 596], fill=(96, 64, 40),
                outline=(20, 20, 30), width=2)
    d.ellipse([470, 588, 554, 600], fill=(96, 64, 40),
              outline=(20, 20, 30), width=2)
    # A tiny candle on the table: the meeting is conspiratorial
    d.rectangle([508, 440, 516, 470], fill=(255, 244, 200),
                outline=(20, 20, 30), width=2)
    d.ellipse([506, 428, 518, 444], fill=(255, 190, 60),
              outline=(200, 110, 20), width=2)
    # Four containers seated around the table, all facing in
    jar(d, 330, 500, 96, 84, (150, 220, 180), (90, 160, 120), look=(6, 0))
    jar(d, 598, 500, 96, 84, (250, 200, 170), (200, 140, 90), look=(-6, 0))
    jar(d, 420, 516, 88, 76, (200, 180, 235), (150, 120, 200), look=(0, -2))
    jar(d, 516, 516, 88, 76, (255, 235, 150), (220, 190, 90), look=(0, -2))
    # The speaker: front-left container with its lid tipped open, mid-sentence
    d.rounded_rectangle([330, 500, 426, 584], radius=14,
                        fill=(150, 220, 180), outline=(20, 20, 30), width=3)
    d.polygon([(340, 492), (420, 478), (430, 496), (348, 508)],
              fill=(90, 160, 120), outline=(20, 20, 30))
    eyes(d, 378, 536, 9, look=(6, -2))
    mouth(d, 378, 560, 12, kind="o")
    # Whisper bubble above the speaker: "..."
    d.ellipse([300, 420, 400, 470], fill=(255, 255, 255),
              outline=(20, 20, 30), width=3)
    d.polygon([(330, 466), (318, 492), (352, 468)], fill=(255, 255, 255),
              outline=(20, 20, 30))
    for i, bx in enumerate((322, 344, 366)):
        d.ellipse([bx, 440, bx + 8, 448], fill=(20, 20, 30))
    # Two jars eavesdropping from the back of the shelf
    jar(d, 150, 512, 84, 72, (170, 200, 240), (120, 150, 200), look=(8, 0))
    jar(d, 770, 512, 84, 72, (240, 170, 180), (190, 120, 130), look=(-8, 0))

    # ---- Bottom shelf: the milk standing guard with a flashlight ----
    # Milk carton
    d.polygon([(150, 700), (230, 700), (220, 660), (160, 660)],
              fill=(230, 235, 240), outline=(20, 20, 30))
    d.rectangle([150, 700, 230, 836], fill=(245, 248, 250),
                outline=(20, 20, 30), width=3)
    d.rectangle([150, 700, 230, 742], fill=(70, 130, 200))
    d.text((158, 712), "MILK", fill=(255, 255, 255))
    eyes(d, 190, 786, 10, look=(4, -3))
    mouth(d, 190, 812, 10, kind="flat")
    # Guard's arm + flashlight, beam sweeping left into the dark
    d.line([230, 760, 268, 736], fill=(20, 20, 30), width=6)
    d.polygon([(268, 726), (292, 720), (292, 752), (268, 746)],
              fill=(60, 60, 70), outline=(20, 20, 30))
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(292, 726), (292, 746), (96, 800), (96, 660)],
               fill=(255, 240, 170, 60))
    beam = beam.filter(ImageFilter.GaussianBlur(6))
    img.paste(Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB"),
              (0, 0))
    d = ImageDraw.Draw(img)
    # A pickle jar asleep next to the guard
    d.rounded_rectangle([640, 730, 740, 836], radius=16,
                        fill=(140, 180, 90), outline=(20, 20, 30), width=3)
    d.rounded_rectangle([648, 716, 732, 738], radius=8,
                        fill=(200, 200, 200), outline=(20, 20, 30), width=3)
    d.ellipse([676, 770, 704, 798], fill=(60, 110, 40),
              outline=(20, 20, 30), width=2)
    eyes(d, 690, 786, 8, sleepy=True)
    # Egg box dozing on the far right
    d.rounded_rectangle([780, 772, 900, 836], radius=12,
                        fill=(235, 225, 200), outline=(20, 20, 30), width=3)
    for ex in (800, 830, 860, 888):
        d.ellipse([ex, 748, ex + 22, 772], fill=(255, 250, 240),
                  outline=(20, 20, 30), width=2)

    # Fridge door frame + handle on the right edge
    d.rounded_rectangle([928, 36, 968, 988], radius=14,
                        fill=(14, 28, 48), outline=(58, 92, 128), width=4)
    d.rounded_rectangle([934, 380, 956, 640], radius=10,
                        fill=(90, 130, 170), outline=(20, 20, 30), width=3)
    # Cold condensation dots on the back wall
    for (px, py, pr) in [(220, 120, 3), (260, 200, 2), (700, 120, 3),
                         (640, 420, 2), (880, 420, 3), (200, 660, 2),
                         (600, 90, 2), (830, 640, 2)]:
        d.ellipse([px - pr, py - pr, px + pr, py + pr],
                  fill=(180, 210, 235))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
