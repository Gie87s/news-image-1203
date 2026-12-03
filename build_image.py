from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (246, 241, 231)
CARD = (251, 247, 238)
INK = (20, 16, 12)
RED = (192, 57, 43)
GREY = (90, 84, 76)

F = "/usr/share/fonts/truetype/dejavu/"
def font(sz, bold=False):
    return ImageFont.truetype(F + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Masthead (centered)
d.text((W//2, 46), "THE WORLD — ONE DAY, ONE PAGE", font=font(34, True), fill=INK, anchor="mm")
d.text((W//2, 88), "THURSDAY 3 DECEMBER 2026", font=font(42, True), fill=RED, anchor="mm")
d.line([(24, 116), (W-24, 116)], fill=INK, width=2)

CW, CH, GAP = 480, 260, 16
X0, Y0 = 24, 132
cards = [
    ("AMERICAS", "Warren Buffett dies at 96",
     "The investing legend's death marks the end of an era in American finance.", "chart"),
    ("EUROPE", "Russian strikes kill 25 in Ukraine",
     "Drones hit central Kyiv; the German embassy damaged.", "drone"),
    ("AFRICA", "224 migrants feared dead",
     "Boat carrying ~300 capsizes off Mauritania.", "boat"),
    ("ASIA", "Kim Jong Un meets Xi in Beijing",
     "China vows firm support after first state visit in years.", "hands"),
    ("MIDDLE EAST", "UN: war crimes in Lebanon",
     "Report finds both Israel and Hezbollah likely responsible.", "scales"),
    ("CLIMATE", "World crosses 2°C threshold",
     "UN experts warn of catastrophic heatwaves ahead.", "thermo"),
]

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def draw_icon(d, kind, cx, cy):
    if kind == "chart":  # candlestick chart, rising
        for i, (x, top, bot) in enumerate([(cx-30, cy-8, cy+18), (cx-8, cy-18, cy+10), (cx+14, cy-30, cy+2)]):
            d.line([(x, cy+22), (x, bot+6)], fill=INK, width=3)
            d.rectangle([x-9, top, x+9, bot], fill=INK)
        d.line([(cx-34, cy+24), (cx+34, cy-32)], fill=RED, width=5)
    elif kind == "drone":  # drone over skyline
        for bx, bh in [(cx-38, 26), (cx-22, 18), (cx-6, 30), (cx+12, 20), (cx+28, 14)]:
            d.rectangle([bx, cy+34-bh, bx+10, cy+34], fill=INK)
        for sx in (-26, 26):
            d.ellipse([cx+sx-11, cy-30, cx+sx+11, cy-8], outline=INK, width=5)
        d.rectangle([cx-24, cy-22, cx+24, cy-6], outline=INK, width=5)
        d.line([(cx, cy-6), (cx, cy+2)], fill=INK, width=5)
    elif kind == "boat":  # capsized hull on waves
        d.pieslice([cx-34, cy-30, cx+34, cy+38], 180, 360, fill=INK)
        d.rectangle([cx-34, cy-2, cx+34, cy+4], fill=BG)
        for oy, wd in [(14, 5), (26, 4)]:
            for sx in (-36, 0, 36):
                d.arc([cx+sx, cy+oy-10, cx+sx+32, cy+oy+10], 180, 360, fill=INK, width=wd)
    elif kind == "hands":  # handshake
        d.line([(cx-38, cy+6), (cx-8, cy-10)], fill=INK, width=9)
        d.line([(cx+38, cy+6), (cx+8, cy-10)], fill=INK, width=9)
        d.line([(cx-14, cy-4), (cx+14, cy+4)], fill=INK, width=12)
        d.rectangle([cx-40, cy-38, cx-18, cy-24], fill=RED)
        d.rectangle([cx+18, cy-38, cx+40, cy-24], fill=(212, 175, 55))
    elif kind == "scales":
        d.line([(cx, cy-34), (cx, cy+30)], fill=INK, width=6)
        d.line([(cx-30, cy-28), (cx+30, cy-28)], fill=INK, width=6)
        d.rectangle([cx-16, cy+30, cx+16, cy+36], fill=INK)
        for sx in (-30, 30):
            d.line([(cx+sx, cy-28), (cx+sx, cy-6)], fill=INK, width=3)
            d.chord([cx+sx-16, cy-8, cx+sx+16, cy+12], 180, 360, fill=INK)
    elif kind == "thermo":
        d.rounded_rectangle([cx-10, cy-34, cx+10, cy+14], 10, outline=INK, width=5)
        d.ellipse([cx-13, cy+8, cx+13, cy+34], fill=RED)
        d.line([(cx+24, cy+22), (cx+24, cy-26)], fill=RED, width=6)
        d.polygon([(cx+16, cy-24), (cx+32, cy-24), (cx+24, cy-40)], fill=RED)

for i, (tag, head, det, icon) in enumerate(cards):
    cx = X0 + (i % 2) * (CW + GAP)
    cy = Y0 + (i // 2) * (CH + GAP)
    d.rectangle([cx, cy, cx+CW, cy+CH], fill=CARD, outline=INK, width=1)
    pad = 22
    # chip
    fchip = font(16, True)
    tw = d.textlength(tag, font=fchip)
    d.rectangle([cx+pad, cy+pad, cx+pad+tw+22, cy+pad+32], fill=RED)
    d.text((cx+pad+11, cy+pad+16), tag, font=fchip, fill=BG, anchor="lm")
    # icon (top-right box)
    draw_icon(d, icon, cx+CW-pad-44, cy+pad+34)
    # headline
    fh = font(29, True)
    lines = wrap(head, fh, CW-2*pad)
    y = cy + 118
    for ln in lines:
        d.text((cx+pad, y), ln, font=fh, fill=INK, anchor="la")
        y += 38
    # detail
    fd = font(17)
    for ln in wrap(det, fd, CW-2*pad)[:2]:
        d.text((cx+pad, y+8), ln, font=fd, fill=GREY, anchor="la")
        y += 24

d.line([(24, 972), (W-24, 972)], fill=INK, width=2)
d.text((W//2, 998), "Sources: international wire reports · 3 December 2026", font=font(19), fill=GREY, anchor="mm")

img.save("entry.png", optimize=True)
print("saved", img.size)
