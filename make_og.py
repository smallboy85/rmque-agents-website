#!/usr/bin/env python3
"""og.jpg — 1200x630 social share card (Facebook/Messenger/Telegram/X preview).
Base: hero-poster.jpg frame + logo + headline. Run after changing the poster: python3 make_og.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

W, H = 1200, 630
HERE = Path(__file__).resolve().parent
CYAN, VIOLET, INK = (76, 201, 240), (123, 92, 255), (236, 243, 250)

poster = Image.open(HERE / "hero-poster.jpg").convert("RGB")
scale_h = round(poster.height * W / poster.width)
poster = poster.resize((W, scale_h), Image.LANCZOS)
top = max(0, (scale_h - H) // 2) // 2  # bias crop slightly up (robots centered)
card = poster.crop((0, top, W, top + H)).convert("RGBA")


def add_shadow(img, xy, txt, font, anchor, offset=(0, 3), alpha=200, blur=6):
    s = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).text((xy[0] + offset[0], xy[1] + offset[1]), txt, font=font,
                           fill=(0, 0, 0, alpha), anchor=anchor)
    return Image.alpha_composite(img, s.filter(ImageFilter.GaussianBlur(blur)))


def blob(img, box, color, blur):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(box, fill=color)
    return Image.alpha_composite(img, layer.filter(ImageFilter.GaussianBlur(blur)))


# --- shading layers -----------------------------------------------------------
card = Image.alpha_composite(card, Image.new("RGBA", (W, H), (8, 13, 20, 46)))
card = blob(card, (W - 430, -190, W + 170, 330), CYAN + (36,), 70)        # cyan glow top-right
card = blob(card, (-180, -140, 480, 320), (5, 8, 14, 150), 80)            # dark blob behind branding
grad = Image.new("L", (1, H), 0)                                          # strong bottom shade
for y in range(H):
    t = max(0.0, (y - H * 0.30) / (H * 0.70))
    grad.putpixel((0, y), int(245 * (t ** 1.35)))
shade = Image.new("RGBA", (W, H), (4, 7, 12, 255))
shade.putalpha(grad.resize((W, H)))
card = Image.alpha_composite(card, shade)

bold = lambda px: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", px)
f_big, f_tag = bold(57), bold(21)
L1 = ("Your Next Employee", (60, 340), "lt")
L2 = ("Does Not Need to Sleep.", (58, 396), "lt")
TAG = ("They sell, answer and deliver 24/7 — Taglish-ready.", (60, 545), "lm")

# --- shadows first (card re-binds), then one final draw pass -------------------
card = add_shadow(card, (158, 88), "RM QUE AI AUTOBOTS", bold(31), "lm")
for txt, xy, an in (L1, L2, TAG):
    card = add_shadow(card, xy, txt, f_big if txt is L1[0] else f_big if txt is L2[0] else f_tag, an)

grad_img = Image.new("RGB", (940, 100))                                   # 3-stop cyan→white→violet
# 3-stop cyan→white→violet gradient, painted as a 1-px strip then stretched to height
strip = Image.new("RGB", (940, 1))
for x in range(940):
    t = x / 939
    if t < 0.5:
        k = t / 0.5
        col = [round(CYAN[i] + (245 - CYAN[i]) * k) for i in range(3)]
    else:
        k = (t - 0.5) / 0.5
        col = [round(245 + (VIOLET[i] - 245) * k) for i in range(3)]
    strip.putpixel((x, 0), tuple(col))
grad_img = strip.resize((940, 100), Image.BILINEAR)
gmask = Image.new("L", (940, 100), 0)
ImageDraw.Draw(gmask).text((0, 0), "Does Not Need to Sleep.", font=f_big, fill=255, anchor="lt")
g_rgba = grad_img.convert("RGBA")
g_rgba.putalpha(gmask)
glayer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
glayer.paste(g_rgba, L2[1])
card = Image.alpha_composite(card, glayer)

# --- logo + all crisp text -----------------------------------------------------
logo = Image.open(HERE / "logo.jpg").convert("RGBA").resize((78, 78), Image.LANCZOS)
mask = Image.new("L", (78, 78), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, 78, 78), radius=18, fill=255)
card.paste(logo, (58, 50), mask)

d = ImageDraw.Draw(card)
d.text((158, 88), "RM QUE AI AUTOBOTS", font=bold(31), fill=INK, anchor="lm")
d.text((158, 122), "AI employees for PH businesses", font=bold(17), fill=(150, 168, 188), anchor="lm")
d.text(L1[1], L1[0], font=f_big, fill=INK, anchor=L1[2])
d.text(TAG[1], TAG[0], font=f_tag, fill=(200, 214, 230), anchor=TAG[2])

card.convert("RGB").save(HERE / "og.jpg", quality=90)
print(f"og.jpg written ({W}x{H})")
