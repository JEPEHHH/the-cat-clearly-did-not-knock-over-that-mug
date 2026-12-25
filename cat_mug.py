#!/usr/bin/env python3
"""Generate a square picture: house cat sitting calmly beside a freshly knocked-over coffee mug.
The gag: calm cat, tipped mug, spilled coffee, innocent look.
Output: 1024x1024 PNG, saved to stdout (pipe to file)."""

from PIL import Image, ImageDraw, ImageFont
import sys, math, random

SIZE = 1024
img = Image.new("RGB", (SIZE, SIZE), "#f5f0e8")  # warm off-white wall
d = ImageDraw.Draw(img)

def ellipse_box(cx, cy, rx, ry, fill=None, outline=None, width=1):
    bbox = [cx-rx, cy-ry, cx+rx, cy+ry]
    d.ellipse(bbox, fill=fill, outline=outline, width=width)

def rectangle(x0,y0,x1,y1, fill=None, outline=None, width=1):
    d.rectangle([x0,y0,x1,y1], fill=fill, outline=outline, width=width)

def polygon(points, fill=None, outline=None, width=1):
    d.polygon(points, fill=fill, outline=outline, width=width)

# ---- Floor / ground ----
rectangle(0, int(SIZE*0.72), SIZE, SIZE, fill="#d4c4a8")  # wooden floor
for i in range(0, SIZE, 64):
    d.line([(i, int(SIZE*0.72)), (i, SIZE)], fill="#c8b898", width=2)

# ---- Wall subtle vertical lines ----
for i in range(0, SIZE, 128):
    d.line([(i, 0), (i, int(SIZE*0.72))], fill="#ece5d8", width=1)

# ---- Coffee table (low, beside mug) ----
table_x = int(SIZE*0.35)
table_top = int(SIZE*0.70)
table_h = int(SIZE*0.04)
rectangle(table_x, table_top, table_x+int(SIZE*0.30), table_top+table_h, fill="#8b6f47")
rectangle(table_x, table_top, table_x+int(SIZE*0.30), table_top+2, fill="#a08050")

# ---- Coffee mug (tipped over, spilling) ----
# Mug body - leaning to the right
mug_cx = int(SIZE*0.52)
mug_cy = int(SIZE*0.68)
# Mug is tipped ~35 degrees, spilling coffee to the right
angle = -0.55  # radians, tipped to right
import math
# Mug body (rectangle rotated)
mw, mh = int(SIZE*0.08), int(SIZE*0.10)
# Draw mug as simple shape: a tilted cylinder
mug_left = mug_cx - mw//2
mug_right = mug_cx + mw//2
mug_top = mug_cy - mh//2
mug_bot = mug_cy + mh//2

# Mug body - draw as tilted rectangle approximation
cos_a = math.cos(angle)
sin_a = math.sin(angle)
# Four corners of mug rectangle (centered at origin, then rotated + translated)
corners = [
    (-mw//2, -mh//2),
    (mw//2, -mh//2),
    (mw//2, mh//2),
    (-mw//2, mh//2),
]
rot_corners = [(mug_cx + x*cos_a - y*sin_a, mug_cy + x*sin_a + y*cos_a) for x,y in corners]
polygon(rot_corners, fill="#e8e4dc", outline="#b8b0a0", width=3)
# Mug handle (arc on left side)
handle_cx = mug_left
handle_top = mug_top
handle_bot = mug_bot
# simple handle as arc
d.arc([handle_cx-15, handle_top+5, handle_cx+5, handle_bot-5], 0, 180, fill="#b8b0a0", width=4)

# Coffee liquid spilling (brown puddle to the right of mug)
spill_cx = mug_right + 30
spill_cy = mug_bot + 10
spill_w = 120
spill_h = 30
# ellipse puddle
ellipse_box(spill_cx, spill_cy, spill_w, spill_h, fill="#6b4423")
# smaller drip
ellipse_box(spill_cx+40, spill_cy+25, 25, 15, fill="#5a3a1f")
ellipse_box(spill_cx-20, spill_cy+35, 30, 12, fill="#7a4f2b")

# Coffee stain on table
ellipse_box(mug_cx + 50, table_top + 10, 60, 15, fill="#8b6f47", outline="#6b4423", width=1)

# ---- Cat sitting calmly ----
cat_x = int(SIZE*0.22)
cat_y = int(SIZE*0.62)  # cat body center

# Cat body (rounded rectangle, sitting position)
cat_bw, cat_bh = int(SIZE*0.14), int(SIZE*0.12)
cat_body_top = cat_y - cat_bh//2
cat_body_bot = cat_y + cat_bh//2
cat_body_left = cat_x - cat_bw//2
cat_body_right = cat_x + cat_bw//2

# Cat body - fluffy oval
ellipse_box(cat_x, cat_y, cat_bw//2, cat_bh//2, fill="#f0ead6")  # cream colored
# Darker stripes on cat (tabby markings)
for i in range(3):
    stripe_x = cat_x - cat_bw//4 + i * cat_bw//4
    stripe_w = 8
    rectangle(stripe_x, cat_body_top+5, stripe_x+stripe_w, cat_body_bot-5, fill="#c8a878")

# Cat head
head_cx = cat_x
head_cy = cat_body_top - 10
head_r = int(SIZE*0.055)
ellipse_box(head_cx, head_cy, head_r, head_r, fill="#f0ead6", outline="#e0d0b0", width=2)
# Ears (triangles)
ear_left = (head_cx - head_r + 5, head_cy - head_r + 10)
ear_right = (head_cx + head_r - 5, head_cy - head_r + 10)
ear_top = (head_cx, head_cy - head_r - 15)
polygon([ear_left, (ear_left[0]+20, ear_left[1]+25), ear_top], fill="#f0ead6", outline="#e0d0b0", width=1)
polygon([ear_right, (ear_right[0]-20, ear_right[1]+25), ear_top], fill="#f0ead6", outline="#e0d0b0", width=1)
# Inner ear pink
polygon([ear_left, (ear_left[0]+12, ear_left[1]+18), ear_top], fill="#e8b8b8")
polygon([ear_right, (ear_right[0]-12, ear_right[1]+18), ear_top], fill="#e8b8b8")

# Cat eyes (innocent, wide open)
eye_y = head_cy + 5
eye_spacing = 18
for dx in [-eye_spacing, eye_spacing]:
    ex = head_cx + dx
    # eye white
    ellipse_box(ex, eye_y, 10, 12, fill="#ffffff")
    # pupil (looking slightly to the right - innocent)
    pupil_x = ex + 3
    ellipse_box(pupil_x, eye_y, 5, 7, fill="#2a2a2a")
    # eye shine
    ellipse_box(pupil_x+2, eye_y-3, 2, 2, fill="#ffffff")

# Cat nose (pink, small)
nose_x = head_cx
nose_y = head_cy + 18
ellipse_box(nose_x, nose_y, 5, 4, fill="#e8a0a0")

# Cat mouth (innocent "o" expression - slightly open)
mouth_y = nose_y + 8
d.arc([head_cx-8, mouth_y, head_cx+8, mouth_y+10], 200, 340, fill="#8a6a4a", width=2)
# small "o" tongue
ellipse_box(head_cx, mouth_y+8, 6, 4, fill="#e88080")

# Cat whiskers
for dx, dy_sign in [(-1,-1), (-1,1), (1,-1), (1,1)]:
    wx = head_cx + (dx * 25)
    wy = head_cy + 15 + (dy_sign * 8)
    d.line([(head_cx + dx*8, wy), (wx, wy + dy_sign*20)], fill="#8a7a6a", width=1)

# Cat front paws (resting calmly)
paw_y = cat_body_bot - 5
for dx in [-30, 30]:
    px = cat_x + dx
    ellipse_box(px, paw_y, 15, 10, fill="#f0ead6", outline="#e0d0b0", width=1)
    # paw details
    for i in range(3):
        ellipse_box(px-5+i*5, paw_y+2, 3, 2, fill="#e8d8b8")

# Cat tail (curled around calmly)
tail_start = (cat_body_right, cat_y - 10)
tail_control = (cat_body_right + 60, cat_y - 50)
tail_end = (cat_body_right + 40, cat_y - 70)
# Draw tail as thick curved line
d.line([tail_start, tail_control, tail_end], fill="#f0ead6", width=14)
d.line([tail_start, tail_control, tail_end], fill="#e8d8b8", width=2)
# Tail tip
ellipse_box(tail_end[0], tail_end[1], 12, 10, fill="#f0ead6", outline="#e0d0b0", width=1)

# ---- Innocent expression emphasis: single eyebrow-raise-like highlight ----
# Cat looks at viewer with "I didn't do it" eyes
# Add a subtle highlight on forehead (innocent look)
ellipse_box(head_cx-5, head_cy-25, 4, 3, fill="#ffffff")

# ---- Spilled coffee drops on floor ----
for i in range(5):
    dx = random.randint(mug_right+50, mug_right+200)
    dy = random.randint(int(SIZE*0.75), int(SIZE*0.82))
    r = random.randint(8, 20)
    ellipse_box(dx, dy, r, r*0.6, fill="#6b4423")

# ---- Caption text (subtle, "innocent" vibe) ----
# Small text at bottom (optional)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
except:
    font = ImageFont.load_default()
d.text((int(SIZE*0.05), SIZE-50), "I didn't do it.  (probably)", fill="#8a6a4a", font=font)

# ---- Output ----
img.save(sys.stdout.buffer, "PNG")
print("OK: generated 1024x1024 PNG to stdout", file=sys.stderr)
