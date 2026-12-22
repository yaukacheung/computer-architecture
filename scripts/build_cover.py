#!/usr/bin/env python3
"""Generate cover.jpg (1600x2400) for Computer Architecture book."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(OUT_DIR, "leanpub", "manuscript", "resources"), exist_ok=True)

W, H = 1600, 2400
img = Image.new("RGB", (W, H), "#0B1628")
draw = ImageDraw.Draw(img)

# Subtle gradient background bands
for y in range(H):
    r = int(11 + (18 - 11) * y / H)
    g = int(22 + (36 - 22) * y / H)
    b = int(40 + (68 - 40) * y / H)
    draw.line([(0, y), (W, y)], fill=(r, g, b))

# Draw subtle silicon die grid / PCB trace motif in lower-middle area
grid_color = (24, 48, 82)
for x in range(120, W - 120, 80):
    draw.line([(x, 980), (x, 1980)], fill=grid_color, width=1)
for y in range(980, 1980, 80):
    draw.line([(120, y), (W - 120, y)], fill=grid_color, width=1)

# Gold & Cyan stylized dual-chiplet die diagram
accent_gold = (232, 185, 73)
accent_cyan = (56, 189, 248)
accent_slate = (30, 58, 95)
accent_edge = (88, 130, 180)

# Outer substrate frame
draw.rounded_rectangle([180, 1060, 1420, 1900], radius=26, fill=(14, 29, 51), outline=accent_edge, width=4)

# Two reticle-scale compute chiplets
for x0, x1, label in [(250, 740, "CORE DIE 0"), (860, 1350, "CORE DIE 1")]:
    draw.rounded_rectangle([x0, 1130, x1, 1830], radius=16, fill=(19, 41, 70), outline=accent_cyan, width=4)
    # Sub-core tiles (2x4 grid)
    pad = 24
    tw = (x1 - x0 - pad * 3) // 2
    th = (1830 - 1130 - pad * 5) // 4
    for row in range(4):
        for col in range(2):
            tx0 = x0 + pad + col * (tw + pad)
            ty0 = 1130 + pad + row * (th + pad)
            fill_c = (26, 56, 94) if (row + col) % 2 == 0 else (22, 48, 82)
            draw.rounded_rectangle([tx0, ty0, tx0 + tw, ty0 + th], radius=8, fill=fill_c, outline=(72, 128, 178), width=2)
            # Inner micro-traces
            draw.line([(tx0 + 18, ty0 + th // 2), (tx0 + tw - 18, ty0 + th // 2)], fill=(45, 92, 140), width=2)
            draw.rectangle([tx0 + 18, ty0 + 18, tx0 + 52, ty0 + th - 18], outline=accent_gold, width=1)

# High-bandwidth die-to-die interconnect traces (NV-HBI / UCIe motif)
for iy in range(1180, 1790, 28):
    col = accent_gold if (iy // 28) % 3 == 0 else accent_cyan
    draw.line([(740, iy), (860, iy)], fill=col, width=4)
    draw.ellipse([735, iy - 4, 745, iy + 4], fill=col)
    draw.ellipse([855, iy - 4, 865, iy + 4], fill=col)

# Top accent bar
draw.rectangle([120, 140, 320, 152], fill=accent_gold)

def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

f_kicker = load_font(34, bold=True)
f_title = load_font(124, bold=True)
f_sub = load_font(44, bold=False)
f_author = load_font(56, bold=True)
f_copy = load_font(30, bold=False)

draw.text((120, 185), "SYSTEMS & HARDWARE ENGINEERING", fill=accent_cyan, font=f_kicker)
draw.text((120, 280), "COMPUTER", fill="#F8FAFC", font=f_title)
draw.text((120, 425), "ARCHITECTURE", fill="#F8FAFC", font=f_title)
draw.line([(120, 605), (1480, 605)], fill=(52, 82, 120), width=3)

draw.text((120, 650), "From Transistors and Digital Logic to", fill="#CBD5E1", font=f_sub)
draw.text((120, 715), "Microarchitecture, Operating Systems,", fill="#CBD5E1", font=f_sub)
draw.text((120, 780), "and Chiplet-Scale Parallel Computers", fill=accent_gold, font=f_sub)

# Bottom author block
draw.line([(120, 2060), (1480, 2060)], fill=(52, 82, 120), width=3)
draw.text((120, 2115), "YAU KA CHEUNG", fill="#F8FAFC", font=f_author)
draw.text((120, 2195), "Independent Edition  •  2026", fill="#94A3B8", font=f_copy)

cover_path = os.path.join(OUT_DIR, "leanpub", "cover.jpg")
tp_path = os.path.join(OUT_DIR, "leanpub", "manuscript", "resources", "title_page.jpg")
img.save(cover_path, "JPEG", quality=92)
img.save(tp_path, "JPEG", quality=92)
print("Generated cover:", cover_path, os.path.getsize(cover_path), "bytes")
