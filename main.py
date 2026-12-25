#!/usr/bin/env python3
"""Entry point: generate a square picture of a house cat beside a knocked-over coffee mug.

Run: python3 main.py > cat_mug.png
"""

from PIL import Image, ImageDraw, ImageFont
import sys, math, random

SIZE = 1024
img = Image.new("RGB", (SIZE, SIZE), "#f5f0e8")
d = ImageDraw.Draw(img)

def ellipse_box(cx, cy, rx, ry, fill=None, outline=None, width=1):
    bbox = [cx-rx, cy-ry, cx+rx, cy+ry]
    d.ellipse(bbox, fill=fill, outline=outline, width=width)

def rectangle(x0,y0,x1,y1, fill=None, outline=None, width=1):
    d.rectangle([x0,y0,x1,y1], fill=fill, outline=outline, width=width)

def polygon(points, fill=None, outline=None, width=1):
    d.polygon(points, fill=fill, outline=outline, width=width)

# ---- Floor / ground ----
rectangle(0, int(SIZE*0.72), SIZE, SIZE, fill="#d4c4a8")
for i in range(0, SIZE, 64):
    d.line([(i, int(SIZE*0.72)), (i, SIZE)], fill="#c8b898", width=2)

# ---- Wall ----
for i in range(0, SIZE, 128):
    d.line([(i, 0), (i, int(SIZE*0.72))], fill="#ece5d8", width=1)

# ---- Coffee table ----
table_x = int(SIZE*0.35)
table_top = int(SIZE*0.70)
table_h = int(SIZE*0.04)
rectangle(table_x, table_top, table_x+int(SIZE*0.30), table_top+table_h, fill="#8b6f47")
rectangle(table_x, table_top, table_x+int(SIZE*0.30), table_top+2, fill="#a08050")

# ---- Coffee mug (tipped over) ----
mug_cx = int(SIZE*0.52)
mug_cy = int(SIZE*0.68)
angle = -0.55
mw, mh = int(SIZE*0.08), int(SIZE*0.10)
cos_a = math.cos(angle)
sin_a = math.sin(angle)
corners = [(-mw//2, -mh//2), (mw//2, -mh//2), (mw//2, mh//2), (-mw//2, mh//2)]
rot_corners = [(mug_cx + x*cos_a - y*sin_a, mug_cy + x*sin_a + y*cos_a) for x,y in corners]
polygon(rot_corners, fill="#e8e4dc", outline="#b8b0a0", width=3)

# Handle
handle_cx = mug_cx - mw//2
handle_top = mug_cy - mh//2
handle_bot = mug_cy + mh//2
d.arc([handle_cx-15, handle_top+5, handle_cx+5, handle_bot-5], 0, 180, fill="#b8b0a0", width=4)

# Spilled coffee
spill_cx = mug_cx + mw//2 + 30
spill_cy = mug_cy + mh//2 + 10
ellipse_box(spill_cx, spill_cy, 120, 30, fill="#6b4423")
ellipse_box(spill_cx+40, spill_cy+25, 25, 15, fill="#5a3a1f")
ellipse_box(spill_cx-20, spill_cy+35, 30, 12, fill="#7a4f2b")
ellipse_box(mug_cx + 50, table_top + 10, 60, 15, fill="#8b6f47", outline="#6b4423", width=1)

# ---- Cat sitting calmly ----
cat_x = int(SIZE*0.22)
cat_y = int(SIZE*0.62)
cat_bw, cat_bh = int(SIZE*0.14), int(SIZE*0.12)
cat_body_top = cat_y - cat_bh//2
cat_body_bot = cat_y + cat_bh//2
cat_body_left = cat_x - cat_bw//2
cat_body_right = cat_x + cat_bw//2

# Body (cream)
ellipse_box(cat_x, cat_y, cat_bw//2, cat_bh//2, fill="#f0ead6")
# Tabby stripes
for i in range(3):
    stripe_x = cat_x - cat_bw//4 + i * cat_bw//4
    rectangle(stripe_x, cat_body_top+5, stripe_x+8, cat_body_bot-5, fill="#c8a878")

# Head
head_cx = cat_x
head_cy = cat_body_top - 10
head_r = int(SIZE*0.055)
ellipse_box(head_cx, head_cy, head_r, head_r, fill="#f0ead6", outline="#e0d0b0", width=2)

# Ears
ear_left = (head_cx - head_r + 5, head_cy - head_r + 10)
ear_right = (head_cx + head_r - 5, head_cy - head_r + 10)
ear_top = (head_cx, head_cy - head_r - 15)
polygon([ear_left, (ear_left[0]+20, ear_left[1]+25), ear_top], fill="#f0ead6", outline="#e0d0b0", width=1)
polygon([ear_right, (ear_right[0]-20, ear_right[1]+25), ear_top], fill="#f0ead6", outline="#e0d0b0", width=1)
polygon([ear_left, (ear_left[0]+12, ear_left[1]+18), ear_top], fill="#e8b8b8")
polygon([ear_right, (ear_right[0]-12, ear_right[1]+18), ear_top], fill="#e8b8b8")

# Eyes (innocent, wide)
eye_y = head_cy + 5
for dx in [-18, 18]:
    ex = head_cx + dx
    ellipse_box(ex, eye_y, 10, 12, fill="#ffffff")
    pupil_x = ex + 3
    ellipse_box(pupil_x, eye_y, 5, 7, fill="#2a2a2a")
    ellipse_box(pupil_x+2, eye_y-3, 2, 2, fill="#ffffff")

# Nose
ellipse_box(head_cx, head_cy + 18, 5, 4, fill="#e8a0a0")

# Mouth (innocent "o")
mouth_y = head_cy + 26
d.arc([head_cx-8, mouth_y, head_cx+8, mouth_y+10], 200, 340, fill="#8a6a4a", width=2)
ellipse_box(head_cx, mouth_y+8, 6, 4, fill="#e88080")

# Whiskers
for dx, dy_sign in [(-1,-1), (-1,1), (1,-1), (1,1)]:
    wx = head_cx + (dx * 25)
    wy = head_cy + 15 + (dy_sign * 8)
    d.line([(head_cx + dx*8, wy), (wx, wy + dy_sign*20)], fill="#8a7a6a", width=1)

# Paws
paw_y = cat_body_bot - 5
for dx in [-30, 30]:
    px = cat_x + dx
    ellipse_box(px, paw_y, 15, 10, fill="#f0ead6", outline="#e0d0b0", width=1)
    for i in range(3):
        ellipse_box(px-5+i*5, paw_y+2, 3, 2, fill="#e8d8b8")

# Tail
tail_start = (cat_body_right, cat_y - 10)
tail_control = (cat_body_right + 60, cat_y - 50)
tail_end = (cat_body_right + 40, cat_y - 70)
d.line([tail_start, tail_control, tail_end], fill="#f0ead6", width=14)
d.line([tail_start, tail_control, tail_end], fill="#e8d8b8", width=2)
ellipse_box(tail_end[0], tail_end[1], 12, 10, fill="#f0ead6", outline="#e0d0b0", width=1)

# Forehead highlight (innocent look)
ellipse_box(head_cx-5, head_cy-25, 4, 3, fill="#ffffff")

# Spilled drops on floor
for i in range(5):
    dx = random.randint(mug_cx + mw//2 + 50, mug_cx + mw//2 + 200)
    dy = random.randint(int(SIZE*0.75), int(SIZE*0.82))
    r = random.randint(8, 20)
    ellipse_box(dx, dy, r, r*0.6, fill="#6b4423")

# Caption - refined innocent text
caption_text = "I didn't do it.  (probably)"
caption_x = int(SIZE*0.08)
caption_y = SIZE - 60
caption_color = "#8a6a4a"
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
except:
    font = ImageFont.load_default()
d.text((caption_x, caption_y), caption_text, fill=caption_color, font=font)

img.save(sys.stdout.buffer, "PNG")
print("OK: generated 1024x1024 PNG to stdout", file=sys.stderr)
