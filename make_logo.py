#!/usr/bin/env python3
"""Draw the RM Que AI AutoBots logo — flat robot head, cyan visor, violet circuit.

Run:  python3 make_logo.py   →  logo.jpg (512×512)
Reproducible vector-ish drawing at 4× then downscaled for smooth edges.
"""
from PIL import Image, ImageDraw, ImageFilter

S = 512 * 4  # draw at 4x, downscale for antialiasing
CYAN = (76, 201, 240)
CYAN_DARK = (31, 132, 175)
VIOLET = (123, 92, 255)
NAVY = (10, 16, 23)
HEAD = (22, 32, 46)
HEAD_LINE = (46, 66, 92)

img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# rounded-square app-icon background
d.rounded_rectangle([8, 8, S - 8, S - 8], radius=S // 5, fill=NAVY)

# soft cyan glow behind the head
glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([S * 0.18, S * 0.22, S * 0.82, S * 0.72], fill=CYAN + (60,))
glow = glow.filter(ImageFilter.GaussianBlur(S // 14))
img.alpha_composite(glow)
d = ImageDraw.Draw(img)

cx, head_top, head_bot = S / 2, S * 0.30, S * 0.72
head_l, head_r = S * 0.24, S * 0.76

# antenna: stem + tip dot
d.line([cx, S * 0.16, cx, head_top - S * 0.01], fill=CYAN_DARK, width=S // 90)
d.ellipse([cx - S * 0.035, S * 0.115, cx + S * 0.035, S * 0.185], fill=CYAN)
# antenna side ears
d.rounded_rectangle([head_l - S * 0.035, S * 0.46, head_l, S * 0.58], radius=S // 100, fill=CYAN_DARK)
d.rounded_rectangle([head_r, S * 0.46, head_r + S * 0.035, S * 0.58], radius=S // 100, fill=CYAN_DARK)

# head
d.rounded_rectangle([head_l, head_top, head_r, head_bot], radius=S // 9, fill=HEAD, outline=HEAD_LINE, width=S // 180)

# visor band
visor_l, visor_r = head_l + S * 0.055, head_r - S * 0.055
visor_t, visor_b = head_top + S * 0.075, head_top + S * 0.215
d.rounded_rectangle([visor_l, visor_t, visor_r, visor_b], radius=S // 22, fill=(6, 10, 16))

# two glowing eyes
eye_w, eye_h = S * 0.055, S * 0.095
eye_y = (visor_t + visor_b) / 2
for ex in (visor_l + S * 0.085, visor_r - S * 0.085 - eye_w):
    d.rounded_rectangle([ex, eye_y - eye_h / 2, ex + eye_w, eye_y + eye_h / 2], radius=S // 90, fill=CYAN)

# mouth: three small bars
mouth_y = head_top + S * 0.29
mw, gap = S * 0.045, S * 0.028
start = cx - (3 * mw + 2 * gap) / 2
for i in range(3):
    x0 = start + i * (mw + gap)
    d.rounded_rectangle([x0, mouth_y, x0 + mw, mouth_y + S * 0.016], radius=S // 200, fill=CYAN_DARK)

# violet circuit accent on the lower-left
d.line([S * 0.115, S * 0.62, S * 0.115, S * 0.82, S * 0.30, S * 0.82], fill=VIOLET, width=S // 130, joint="curve")
d.ellipse([S * 0.285, S * 0.805, S * 0.315, S * 0.835], fill=VIOLET)

# subtle neck/shoulders
d.rounded_rectangle([cx - S * 0.10, head_bot, cx + S * 0.10, head_bot + S * 0.045], radius=S // 110, fill=HEAD_LINE)
d.rounded_rectangle([cx - S * 0.19, head_bot + S * 0.045, cx + S * 0.19, S * 0.845], radius=S // 24, fill=HEAD)

img = img.resize((512, 512), Image.LANCZOS).convert("RGB")
LOGO = Path(__file__).resolve().parent / "logo.jpg"
img.save(LOGO, quality=92)
print(f"wrote {LOGO}")
