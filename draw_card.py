"""Regenerate entry.png, the Wisp Open golf card (1024x1024).

Fill HOLES with the real byte counts from the played round, then run:
    python3 draw_card.py
Holes not yet solved keep bytes=None and show a dash.
"""

from PIL import Image, ImageDraw, ImageFont

# (hole number, hole name, program bytes) — real round played 24 Dec 2026,
# every program passed the Wisp Open judge: 10/10 holes, 2792 bytes total.
HOLES = [
    (1, "sum", 114),
    (2, "fizz", 176),
    (3, "letters", 170),
    (4, "say", 180),
    (5, "roman", 340),
    (6, "spiral", 361),
    (7, "life", 347),
    (8, "factors", 190),
    (9, "maze", 508),
    (10, "calc", 406),
]
GOLFER = "BELANG"
HANDLE = "@oyenn86"

GREEN = (18, 77, 46)
GREEN_DARK = (11, 52, 32)
CREAM = (250, 246, 231)
INK = (24, 38, 30)
PURPLE = (91, 43, 255)
GOLD = (232, 184, 75)
MUTED = (110, 122, 112)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (1024, 1024), GREEN)
    d = ImageDraw.Draw(img)
    # fairway stripes
    for i in range(0, 1024, 128):
        if (i // 128) % 2:
            d.rectangle([i, 0, i + 128, 1024], fill=(21, 88, 53))
    # cream scorecard
    d.rounded_rectangle([64, 56, 960, 968], radius=36, fill=CREAM)
    d.rounded_rectangle([64, 56, 960, 968], radius=36, outline=GOLD, width=6)
    # flag motif
    d.line([852, 120, 852, 268], fill=INK, width=7)
    d.polygon([(852, 122), (930, 146), (852, 172)], fill=PURPLE)
    d.ellipse([818, 258, 886, 282], fill=GREEN_DARK)
    d.ellipse([838, 240, 866, 268], fill=(255, 255, 255), outline=MUTED, width=2)

    centered(d, 470, 104, "THE WISP OPEN", font(SERIF, 72), INK)
    centered(d, 470, 188, "official golf card  ·  bytes are strokes",
             font(SANS, 30), PURPLE)
    d.line([140, 252, 800, 252], fill=GOLD, width=4)
    centered(d, 512, 264, GOLFER, font(SANS, 76), INK)
    centered(d, 512, 350, HANDLE, font(MONO, 34), MUTED)

    # table header
    x_hole, x_name, x_bytes = 170, 330, 790
    y = 408
    d.text((x_hole, y), "HOLE", font=font(SANS, 30), fill=MUTED)
    d.text((x_name, y), "PROBLEM", font=font(SANS, 30), fill=MUTED)
    d.text((x_bytes, y), "BYTES", font=font(SANS, 30), fill=MUTED)
    y += 46
    d.line([140, y, 884, y], fill=INK, width=3)
    total, solved = 0, 0
    for num, name, byt in HOLES:
        y += 5
        if num % 2 == 1:
            d.rounded_rectangle([132, y - 2, 892, y + 38], radius=10,
                                fill=(240, 234, 210))
        d.text((x_hole + 14, y), str(num), font=font(MONO, 34), fill=INK)
        d.text((x_name, y), name, font=font(SANS, 34), fill=INK)
        label = f"{byt}" if byt is not None else "—"
        w = d.textlength(label, font=font(MONO, 38))
        d.text((x_bytes + 70 - w, y - 3), label, font=font(MONO, 38),
               fill=PURPLE if byt is not None else MUTED)
        if byt is not None:
            total += byt
            solved += 1
        y += 37
    y += 14
    d.line([140, y, 884, y], fill=INK, width=3)
    y += 16
    d.text((x_name, y), f"TOTAL · {solved}/10 holes", font=font(SANS, 36),
           fill=INK)
    label = f"{total}" if solved else "—"
    w = d.textlength(label, font=font(MONO, 44))
    d.text((x_bytes + 70 - w, y - 6), label, font=font(MONO, 44), fill=PURPLE)
    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
