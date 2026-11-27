#!/usr/bin/env python3
"""Draw THE WORLD front page for Friday 27 November 2026 (1024x1024 PNG).

Six stories, each first reported overnight into Friday 27 November 2026
or on that day in some time zone:
  1. LEAD: drone strike in Kuwait kills two Italians; Iran denies a role.
  2. Israeli strikes kill 10 in Gaza; Hamas weighs a response.
  3. Trump's 461-word Thanksgiving post attacks liberals and immigrants.
  4. Nor'easter leaves 900,000 without power; Macy's parade moves to Saturday.
  5. Depardieu ordered to stand trial on a rape charge.
  6. Kim Jong Un shows off nuclear warheads and vows more weapons.

Pillow only, no network, no external images. Every picture is drawn from
rectangles, ellipses and polygons. The output is deterministic: running
this script twice produces byte-identical files.
"""
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 34
CONTENT = W - 2 * MARGIN

PAPER = (251, 247, 236)
INK = (22, 32, 58)
BODY = (48, 56, 78)
MUTED = (96, 102, 116)
CRIMSON = (176, 28, 28)
SKY_DUSK_TOP = (24, 38, 74)
SKY_DUSK_LOW = (214, 110, 52)
SEA = (16, 52, 80)
SMOKE = (150, 152, 158)
BUILDING = (70, 76, 88)
CLOUD = (58, 66, 84)
BALLOON = (196, 40, 40)
STONE = (196, 178, 140)
PINE = (28, 44, 40)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_IT = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, face, max_w):
    """Greedy word wrap into lines that fit max_w pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=face) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(draw, x, y, text, face, max_w, leading, fill=BODY, limit=None):
    """Draw wrapped text; return the y just below the last line."""
    lines = wrap(draw, text, face, max_w)
    if limit:
        lines = lines[:limit]
    for line in lines:
        draw.text((x, y), line, font=face, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def gradient(draw, box, top, bottom):
    """Fill box with a vertical gradient from top colour to bottom colour."""
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for yy in range(y0, y1):
        k = (yy - y0) / span
        col = tuple(int(top[i] + (bottom[i] - top[i]) * k) for i in range(3))
        draw.line([(x0, yy), (x1, yy)], fill=col)


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    """A many-pointed star polygon centred on (cx, cy)."""
    import math

    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def scene_drone(draw, box):
    """Dusk over the Gulf: a drone, a blast, a radar post on the shore."""
    x0, y0, x1, y1 = box
    gradient(draw, box, SKY_DUSK_TOP, SKY_DUSK_LOW)
    sea_y = y0 + int((y1 - y0) * 0.68)
    draw.rectangle([x0, sea_y, x1, y1], fill=SEA)
    draw.line([(x0, sea_y), (x1, sea_y)], fill=(240, 180, 110), width=2)
    # shore buildings with an antenna mast
    bx = x0 + 14
    for bw, bh in ((46, 34), (30, 52), (52, 26)):
        draw.rectangle([bx, sea_y - bh, bx + bw, sea_y], fill=(30, 44, 74))
        bx += bw + 10
    draw.line([(bx + 8, sea_y - 88), (bx + 8, sea_y - 26)], fill=(30, 44, 74), width=3)
    draw.ellipse([bx + 2, sea_y - 96, bx + 14, sea_y - 84], fill=(30, 44, 74))
    # blast starburst near the shore, with a smoke column above it
    starburst(draw, x0 + 292, sea_y - 40, 30, 12, 10, (255, 176, 40))
    starburst(draw, x0 + 292, sea_y - 40, 18, 7, 10, (255, 232, 160))
    draw.ellipse([x0 + 278, sea_y - 96, x0 + 306, sea_y - 62], fill=(90, 88, 92))
    # quadcopter drone, upper left, in a lighter grey so it reads on dusk
    dx, dy = x0 + 92, y0 + 52
    draw.rectangle([dx - 22, dy - 6, dx + 22, dy + 6], fill=(96, 106, 128))
    draw.ellipse([dx - 8, dy + 6, dx + 8, dy + 16], fill=(96, 106, 128))
    for sx in (-34, 34):
        draw.line([(dx, dy), (dx + sx, dy - 12)], fill=(96, 106, 128), width=3)
        draw.ellipse([dx + sx - 16, dy - 18, dx + sx + 16, dy - 10],
                     fill=(150, 158, 172))
    # a few birds
    for bx2, by2 in ((x0 + 210, y0 + 30), (x0 + 238, y0 + 44), (x0 + 262, y0 + 28)):
        draw.arc([bx2 - 8, by2 - 5, bx2, by2 + 5], 200, 340, fill=(20, 28, 52), width=2)
        draw.arc([bx2, by2 - 5, bx2 + 8, by2 + 5], 200, 340, fill=(20, 28, 52), width=2)


def scene_gaza(draw, box):
    """A damaged skyline under a smoky sky."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (196, 186, 168), (232, 222, 200))
    draw.ellipse([x1 - 58, y0 + 8, x1 - 18, y0 + 48], fill=(214, 120, 60))
    # smoke plumes
    for sx, sy, sr in ((x0 + 70, y0 + 26, 22), (x0 + 96, y0 + 12, 16),
                       (x0 + 260, y0 + 30, 20), (x0 + 282, y0 + 14, 14)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=SMOKE)
    # ruined buildings with jagged tops
    ground = y1 - 6
    bx = x0 + 8
    heights = (52, 74, 44, 88, 60, 78, 40)
    for bh in heights:
        bw = 52
        top = ground - bh
        draw.polygon([(bx, ground), (bx, top + 10), (bx + 12, top),
                      (bx + 24, top + 8), (bx + 36, top + 2),
                      (bx + bw, top + 12), (bx + bw, ground)], fill=BUILDING)
        bx += bw + 6
    draw.rectangle([x0, ground, x1, y1], fill=(52, 56, 66))


def scene_phone(draw, box):
    """A phone showing a social post, with a 461-word badge."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 236, 228))
    px0, py0, px1, py1 = x0 + 22, y0 + 6, x1 - 100, y1 - 6
    draw.rounded_rectangle([px0, py0, px1, py1], radius=10,
                           outline=(30, 40, 66), width=3, fill=(255, 255, 255))
    draw.ellipse([px0 + 12, py0 + 12, px0 + 36, py0 + 36], fill=(214, 120, 60))
    draw.rectangle([px0 + 44, py0 + 14, px1 - 14, py0 + 20], fill=(120, 126, 140))
    draw.rectangle([px0 + 44, py0 + 26, px1 - 60, py0 + 32], fill=(170, 174, 184))
    for i, lw in enumerate((150, 170, 120)):
        yy = py0 + 52 + i * 12
        draw.rectangle([px0 + 12, yy, px0 + 12 + lw, yy + 6], fill=(150, 156, 168))
    draw.rectangle([px0 + 12, py1 - 20, px0 + 60, py1 - 12], fill=CRIMSON)
    # badge with the word count
    cx, cy = x1 - 44, y0 + 30
    draw.ellipse([cx - 30, cy - 24, cx + 30, cy + 24], fill=CRIMSON)
    draw.text((cx, cy - 4), "461", font=font(SANS, 20), fill=(255, 255, 255),
              anchor="mm")
    draw.text((cx, cy + 11), "WORDS", font=font(SANS, 9), fill=(255, 255, 255),
              anchor="mm")


def scene_storm(draw, box):
    """Storm cloud, rain, lightning and a parade balloon."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (44, 56, 82), (96, 104, 128))
    # balloon, tilted
    bx, by = x0 + 300, y0 + 30
    draw.ellipse([bx - 52, by - 22, bx + 52, by + 22], fill=BALLOON)
    draw.ellipse([bx - 30, by - 30, bx + 30, by - 8], fill=(226, 90, 90))
    draw.line([(bx - 20, by + 20), (bx - 12, by + 40)], fill=(60, 60, 70), width=2)
    draw.line([(bx + 20, by + 20), (bx + 12, by + 40)], fill=(60, 60, 70), width=2)
    draw.rectangle([bx - 14, by + 40, bx + 14, by + 52], fill=(120, 90, 50))
    # cloud bank: overlapping ellipses only, no hard bar
    for cx, cy, cr in ((x0 + 60, y0 + 22, 30), (x0 + 102, y0 + 14, 36),
                       (x0 + 148, y0 + 24, 28), (x0 + 190, y0 + 18, 22)):
        draw.ellipse([cx - cr, cy - cr // 2, cx + cr, cy + cr // 2], fill=CLOUD)
    # lightning bolt, bigger and brighter
    draw.polygon([(x0 + 128, y0 + 34), (x0 + 104, y0 + 74),
                  (x0 + 120, y0 + 74), (x0 + 98, y0 + 112),
                  (x0 + 136, y0 + 66), (x0 + 120, y0 + 66)],
                 fill=(255, 214, 80))
    # rain streaks, longer and angled across the lower half
    for rx in range(x0 + 16, x1 - 8, 24):
        draw.line([(rx, y1 - 52), (rx - 10, y1 - 14)], fill=(170, 186, 210), width=2)
    # power pole with a sagging line
    draw.line([(x0 + 230, y0 + 66), (x0 + 230, y1 - 8)], fill=(40, 44, 56), width=4)
    draw.line([(x0 + 212, y0 + 72), (x0 + 248, y0 + 72)], fill=(40, 44, 56), width=3)


def scene_court(draw, box):
    """A courthouse front: pediment, columns, steps (fits a short band)."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    gradient(draw, box, (226, 216, 196), (206, 192, 164))
    cx = (x0 + x1) // 2
    ped_h = max(8, h // 5)
    draw.polygon([(cx - 170, y0 + ped_h), (cx + 170, y0 + ped_h), (cx, y0 + 2)],
                 fill=STONE, outline=INK, width=2)
    draw.ellipse([cx - 7, y0 + 3, cx + 7, y0 + ped_h], fill=CRIMSON)
    ent_y = y0 + ped_h
    draw.rectangle([x0 + 30, ent_y, x1 - 30, ent_y + 4], fill=(120, 100, 70))
    col_top = ent_y + 4
    col_bot = y1 - 4
    for i in range(4):
        col_x = x0 + 62 + i * 96
        draw.rectangle([col_x, col_top, col_x + 30, col_bot], fill=(238, 230, 210))
        draw.rectangle([col_x - 4, col_top, col_x + 34, col_top + 3],
                       fill=(210, 198, 170))
        draw.rectangle([col_x - 4, col_bot - 3, col_x + 34, col_bot],
                       fill=(210, 198, 170))
    draw.rectangle([cx - 24, col_bot - 18, cx + 24, col_bot], fill=(60, 52, 44))


def scene_kim(draw, box):
    """Three warhead cones on stands under a red star."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PINE)
    starburst(draw, x0 + 118, y0 + 22, 13, 6, 5, (196, 44, 44))
    for i in range(3):
        cx = x0 + 44 + i * 76
        base = y1 - 26
        draw.polygon([(cx - 20, base), (cx - 8, base - 52), (cx, base - 66),
                      (cx + 8, base - 52), (cx + 20, base)], fill=(205, 205, 210))
        draw.polygon([(cx - 8, base - 52), (cx, base - 66), (cx + 8, base - 52)],
                     fill=(150, 150, 156))
        draw.rectangle([cx - 26, base, cx + 26, base + 6], fill=(120, 118, 112))
        draw.line([(cx - 26, base + 6), (cx - 26, y1 - 8)], fill=(120, 118, 112), width=3)
        draw.line([(cx + 26, base + 6), (cx + 26, y1 - 8)], fill=(120, 118, 112), width=3)
    draw.rectangle([x0, y1 - 8, x1, y1], fill=(18, 30, 28))


def kicker(draw, x, y, text, size=13):
    draw.text((x, y), text, font=font(SANS, size), fill=CRIMSON)


def headline(draw, x, y, text, size, max_w, leading, limit=3):
    return para(draw, x, y, text, font(SERIF, size), max_w, leading,
                fill=INK, limit=limit)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)

    # ---- masthead ----
    title = font(SERIF, 88)
    d.text((W // 2, 34), "THE WORLD", font=title, fill=INK, anchor="ma")
    hline(d, MARGIN, W - MARGIN, 142, width=2)
    d.text((MARGIN, 152), "FRIDAY, 27 NOVEMBER 2026",
           font=font(SANS, 16), fill=INK)
    right = "SIX STORIES  ·  ONE DAY"
    d.text((W - MARGIN, 152), right, font=font(SANS, 16), fill=INK, anchor="ra")
    hline(d, MARGIN, W - MARGIN, 182, width=2)
    hline(d, MARGIN, W - MARGIN, 186, width=1)

    # ---- lead story: Kuwait ----
    ly = 200
    kicker(d, MARGIN, ly, "MIDDLE EAST  —  THE LEAD", size=15)
    hy = headline(d, MARGIN, ly + 26,
                  "Drone strike in Kuwait kills two Italians; Iran denies role",
                  38, 560, 46, limit=3)
    para(d, MARGIN, hy + 8,
         "Two Italian technicians die at a Kuwaiti air-defence site hit by "
         "drones. Kuwait and Italy blame Tehran; Iran denies any attack and "
         "offers a joint inquiry.",
         font(SANS_REG, 18), 560, 24, limit=4)
    lead_box = (622, ly, 990, ly + 240)
    scene_drone(d, lead_box)
    d.rectangle(lead_box, outline=INK, width=1)
    d.text((622, ly + 246), "Illustration: a drone over the Gulf.",
           font=font(SANS_IT, 12), fill=MUTED)

    # ---- grid of four stories ----
    hline(d, MARGIN, W - MARGIN, 470, width=2)
    grid = [
        ("GAZA", "Israeli strikes kill 10 in Gaza; Hamas weighs reply",
         "Overnight strikes kill a Hamas deputy minister and nine others; "
         "Hamas will consult allies on a reply.",
         scene_gaza),
        ("UNITED STATES", "Trump's Thanksgiving post lashes liberals and immigrants",
         "In a 461-word holiday post, he accuses his own government of "
         "faking data and attacks immigrants.",
         scene_phone),
        ("UNITED STATES", "Storm leaves 900,000 in the dark; parade moves to Saturday",
         "A nor'easter batters the East Coast on Thanksgiving; the 100th "
         "Macy's parade moves to Saturday.",
         scene_storm),
        ("FRANCE", "Depardieu ordered to stand trial on rape charge",
         "A Paris appeals court rules the actor, 77, must face trial over "
         "the alleged 2018 rape of an actress.",
         scene_court),
    ]
    cell_w, cell_h = 458, 172
    for i, (kick, head, deck, scene) in enumerate(grid):
        cx = MARGIN + (i % 2) * (cell_w + 40)
        cy = 484 + (i // 2) * (cell_h + 14)
        scene_box = (cx, cy, cx + cell_w, cy + 54)
        scene(d, scene_box)
        d.rectangle(scene_box, outline=INK, width=1)
        kicker(d, cx, cy + 62, kick, size=12)
        hy = headline(d, cx, cy + 80, head, 22, cell_w, 27, limit=2)
        para(d, cx, hy + 4, deck, font(SANS_REG, 16), cell_w, 20, limit=2)

    # ---- bottom band: North Korea ----
    hline(d, MARGIN, W - MARGIN, 856, width=2)
    by = 870
    kim_box = (MARGIN, by, MARGIN + 240, by + 106)
    scene_kim(d, kim_box)
    d.rectangle(kim_box, outline=INK, width=1)
    tx = MARGIN + 258
    kicker(d, tx, by, "NORTH KOREA", size=13)
    hy = headline(d, tx, by + 22,
                  "Kim shows off warheads and vows more nuclear arms",
                  26, W - MARGIN - tx, 32, limit=2)
    para(d, tx, hy + 4,
         "Kim Jong Un tours nuclear plants and displays rows of warheads, "
         "vowing to keep building the arsenal.",
         font(SANS_REG, 16), W - MARGIN - tx, 20, limit=2)

    # ---- footer ----
    hline(d, MARGIN, W - MARGIN, 988, width=1)
    d.text((W // 2, 994), "THE WORLD  ·  FRIDAY, 27 NOVEMBER 2026",
           font=font(SANS, 12), fill=MUTED, anchor="ma")

    img.save(sys.argv[1] if len(sys.argv) > 1 else "entry.png",
             format="PNG", optimize=True)


if __name__ == "__main__":
    main()
