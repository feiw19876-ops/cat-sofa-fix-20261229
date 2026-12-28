from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024

img = Image.new("RGB", (W, H), "#b0bec5")
d = ImageDraw.Draw(img)

# Wall
d.rectangle([0, 0, W, 640], fill="#b0bec5")

# Window with sun
d.rectangle([430, 80, 710, 320], fill="#e1f5fe", outline="#4fc3f7", width=8)
d.line([570, 80, 570, 320], fill="#4fc3f7", width=8)
d.line([430, 200, 710, 200], fill="#4fc3f7", width=8)
d.ellipse([510, 120, 610, 220], fill="#ffeb3b")
for ang in range(0, 360, 30):
    import math
    x1 = 560 + 52 * math.cos(math.radians(ang))
    y1 = 170 + 52 * math.sin(math.radians(ang))
    x2 = 560 + 78 * math.cos(math.radians(ang))
    y2 = 170 + 78 * math.sin(math.radians(ang))
    d.line([x1, y1, x2, y2], fill="#ffeb3b", width=6)

# Floor
d.rectangle([0, 640, W, H], fill="#a1887f")

# Rug
d.ellipse([150, 690, 950, 980], fill="#d7ccc8", outline="#bcaaa4", width=6)
d.arc([250, 760, 850, 940], start=180, end=360, fill="#bcaaa4", width=6)

# Brown sofa
sofa_x0, sofa_y0, sofa_x1, sofa_y1 = 140, 380, 960, 640
d.rounded_rectangle([sofa_x0, sofa_y0, sofa_x1, sofa_y0 + 220], radius=30, fill="#6d4c41")
d.rounded_rectangle([sofa_x0 + 40, sofa_y0 + 150, sofa_x1 - 40, sofa_y1], radius=30, fill="#8d6e63")
# Left armrest (the scratched one)
d.rounded_rectangle([sofa_x0, sofa_y0, sofa_x0 + 150, sofa_y1], radius=45, fill="#6d4c41")
# Right armrest
d.rounded_rectangle([sofa_x1 - 150, sofa_y0, sofa_x1, sofa_y1], radius=45, fill="#6d4c41")

# Very obvious scratch marks on left armrest
scratches = [
    (160, 410, 290, 365),
    (150, 440, 300, 395),
    (170, 480, 310, 435),
    (160, 510, 300, 465),
    (180, 545, 320, 500),
    (155, 575, 295, 530),
    (175, 605, 315, 560),
]
for sx0, sy0, sx1, sy1 in scratches:
    d.line([sx0, sy0, sx1, sy1], fill="#3e2723", width=9)
    d.line([sx0 - 10, sy0 + 15, sx0 + 16, sy0 - 10], fill="#3e2723", width=6)

# Cushions
for cx0 in (220, 400, 580, 760):
    d.rounded_rectangle([cx0, 420, cx0 + 160, 580], radius=20, fill="#a1887f")

# Orange cat sitting on floor beside sofa, looking innocently sideways
cx, cy = 830, 860
# Tail curled innocently
d.arc([700, 770, 830, 930], start=150, end=350, fill="#f57c00", width=18)
# Body
d.ellipse([735, 790, 895, 935], fill="#f57c00")
# Head (slightly tilted, innocent)
d.ellipse([815, 715, 970, 865], fill="#f57c00")
# Ears big and perky
d.polygon([(828, 720), (862, 650), (896, 725)], fill="#f57c00")
d.polygon([(900, 725), (938, 660), (975, 730)], fill="#f57c00")
d.polygon([(840, 705), (862, 685), (882, 705)], fill="#ffccbc")
d.polygon([(918, 705), (938, 685), (958, 710)], fill="#ffccbc")
# Big innocent eyes looking sideways (pupils shifted far right)
d.ellipse([858, 755, 898, 790], fill="#fffde7")
d.ellipse([878, 758, 896, 790], fill="#3e2723")
d.ellipse([910, 755, 950, 790], fill="#fffde7")
d.ellipse([928, 758, 946, 790], fill="#3e2723")
# Nose and sweet small mouth
d.polygon([(938, 790), (965, 798), (954, 820)], fill="#ffccbc")
d.arc([915, 805, 955, 835], start=0, end=180, fill="#4e342e", width=3)
# Whiskers
for wy in (786, 798, 810):
    d.line([968, wy, 1020, wy - 2], fill="#3e2723", width=3)
# Blush spots for innocence
d.ellipse([848, 795, 875, 815], fill="#ffab91")
d.ellipse([935, 795, 962, 815], fill="#ffab91")
# Front paws
d.ellipse([765, 900, 825, 935], fill="#f57c00")
d.ellipse([825, 900, 885, 935], fill="#f57c00")

# Caption strip
d.rectangle([0, 940, W, H], fill="#37474f")
d.line([0, 940, W, 940], fill="#b0bec5", width=5)

font_path = None
for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
          "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
    if os.path.exists(p):
        font_path = p
        break
font = ImageFont.truetype(font_path, 42) if font_path else ImageFont.load_default()

text = "I definitely did not touch the sofa."
bbox = d.textbbox((0, 0), text, font=font)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
d.text(((W - tw) / 2, (H - th) / 2 - 14), text, font=font, fill="#fffde7",
       stroke_width=3, stroke_fill="#37474f")

img.save("cat-sofa.png")
try:
    os.makedirs("/output", exist_ok=True)
    img.save("/output/cat-sofa.png")
except OSError:
    pass

# Self-check: verify saved image is 1024x1024
with Image.open("cat-sofa.png") as _check:
    assert _check.size == (1024, 1024), f"Unexpected size: {_check.size}"

print("Saved cat-sofa.png")