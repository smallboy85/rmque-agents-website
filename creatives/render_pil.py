#!/usr/bin/env python
"""Render the Front Office Tandem creatives (LinkedIn / FB / IG) with pure PIL.

No browser needed — the sandbox on this Mac kills every engine, so this
replicates the HTML creatives (tandem_creatives.html) directly with PIL.

Run: ~/RM-Que-AI-AutoBot/.venv/bin/python render_pil.py
Out: tandem_linkedin_1200x627.png / tandem_facebook_1200x630.png /
     tandem_instagram_1080x1350.png (all @2x)
"""
import os
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

S = 2  # retina scale

def W(v):
    return int(round(v * S))

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOGO = os.path.join(ROOT, "logo.jpg")
AVATAR = os.path.join(ROOT, "agent-avatar.png")

HN = "/System/Library/Fonts/HelveticaNeue.ttc"
EMOJI = "/System/Library/Fonts/Apple Color Emoji.ttc"
_HN_IDX = {"regular": 0, "bold": 1, "cond_black": 9, "medium": 10}

def F(size, weight="regular"):
    return ImageFont.truetype(HN, max(1, W(size)), index=_HN_IDX[weight])

# palette
BG_TOP = (8, 16, 32)
BG_BOT = (5, 8, 14)
WHITE = (238, 245, 252)
SUB = (199, 215, 230)
MUTED = (159, 182, 201)
CYAN = (124, 228, 255)
CYAN_RAW = (68, 204, 255)
GOLD = (255, 215, 0)
GOLD2 = (255, 179, 71)
VIOLET = (155, 135, 255)
VIOLET_RAW = (123, 92, 255)
GREEN = (74, 222, 128)
LINE = (36, 52, 74)
PANEL = (15, 23, 34)
DARKTXT = (26, 18, 0)

_EMOJI_CACHE = {}

def emoji_img(ch, size_css):
    """Render a color emoji at its native 160px strike, crop, resize."""
    key = (ch, size_css)
    if key in _EMOJI_CACHE:
        return _EMOJI_CACHE[key]
    f = ImageFont.truetype(EMOJI, 160)
    im = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((30, 20), ch, font=f, embedded_color=True)
    bbox = im.getbbox()
    if not bbox:
        _EMOJI_CACHE[key] = None
        return None
    im = im.crop(bbox)
    target = W(size_css)
    scale = target / max(im.size)
    im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    _EMOJI_CACHE[key] = im
    return im

def ph_flag_img(h_css):
    """Tiny hand-drawn Philippine flag (this system has no flag emoji glyph)."""
    key = ("__phflag__", h_css)
    if key in _EMOJI_CACHE:
        return _EMOJI_CACHE[key]
    h = W(h_css)
    w = int(h * 1.9)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h // 2 - 1], fill=(0, 56, 168, 255))
    d.rectangle([0, h // 2, w - 1, h - 1], fill=(206, 17, 38, 255))
    d.polygon([(0, 0), (0, h - 1), (int(h * 0.85), h // 2)], fill=(255, 255, 255, 255))
    sx, sy = h * 0.27, h // 2
    r = max(2, int(h * 0.14))
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(253, 185, 19, 255))
    pad = max(1, W(1))
    out = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=max(2, h // 7), fill=255)
    out.paste(im, (pad, pad), m)
    ImageDraw.Draw(out).rounded_rectangle([0, 0, out.width - 1, out.height - 1],
                                          radius=max(2, h // 7), outline=(255, 255, 255, 80), width=pad)
    _EMOJI_CACHE[key] = out
    return out

def add_glow(im, cx, cy, r, color, strength):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (strength,))
    layer = layer.filter(ImageFilter.GaussianBlur(max(8, int(r * 0.55))))
    im.alpha_composite(layer)

def starfield(im, n=18, clear=()):
    """Fixed-seed stars; `clear` = device-px rects (x0, y0, x1, y2) to keep star-free."""
    rnd = random.Random(20261217)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = im.size
    for _ in range(n):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h * 0.85)
        r = rnd.uniform(1.4, 4.0)
        a = rnd.randint(80, 200)
        if any(c0 <= x <= c1 and c2 <= y <= c3 for c0, c2, c1, c3 in clear):
            continue  # skip (rng draw already consumed — remaining stars stay put)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
    im.alpha_composite(layer)

def canvas(w_css, h_css, clear=()):
    w, h = W(w_css), W(h_css)
    base = Image.new("RGB", (1, h))
    px = base.load()
    for y in range(h):
        t = y / max(1, h - 1)
        px[0, y] = tuple(int(a + (b - a) * t) for a, b in zip(BG_TOP, BG_BOT))
    im = base.resize((w, h)).convert("RGBA")
    add_glow(im, w * 0.78, h * 0.06, max(w, h) * 0.42, CYAN_RAW, 42)
    add_glow(im, w * 0.10, h * 0.94, max(w, h) * 0.40, VIOLET_RAW, 46)
    starfield(im, clear=[(W(a), W(b), W(c), W(d)) for a, b, c, d in clear])
    return im

def rrect(im, box, radius, fill=None, outline=None, width=1):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    im.alpha_composite(layer)

def glow_text(im, x, y, text, font, fill, glow_rgb, blur=None, anchor="la"):
    x, y = W(x), W(y)
    if blur is None:
        blur = W(22)
    for radius, alpha in ((blur, 105), (max(3, blur // 3), 150)):
        layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((x, y), text, font=font, fill=glow_rgb + (alpha,), anchor=anchor)
        im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius)))
    ImageDraw.Draw(im).text((x, y), text, font=font, fill=fill, anchor=anchor)

def tracked_w(text, font, tracking):
    if not text:
        return 0
    return int(sum(font.getlength(c) for c in text) + tracking * (len(text) - 1))

def draw_tracked(im, x, y, text, font, fill, tracking):
    x, y = W(x), W(y)
    d = ImageDraw.Draw(im)
    for c in text:
        d.text((x, y), c, font=font, fill=fill)
        x += font.getlength(c) + tracking

def measure_pill(parts, fsize=15, pad=18, gap_t=10, gap_e=7):
    f = F(fsize, "bold")
    tr = max(2, W(fsize * 0.12))
    segs, total = [], W(pad) * 2
    for part in parts:
        kind = part[0]
        val = part[1] if len(part) > 1 else None
        if kind == "dot":
            segs.append(("dot", W(9)))
            total += W(9) + W(gap_t)
        elif kind == "t":
            w_ = tracked_w(val, f, tr)
            segs.append(("t", (val, f, tr, w_)))
            total += w_ + W(gap_t)
        elif kind == "e":
            e = emoji_img(val, fsize + 6)
            if e is None:
                continue
            segs.append(("img", e))
            total += e.width + W(gap_e)
        elif kind == "flag":
            e = ph_flag_img(fsize + 5)
            segs.append(("img", e))
            total += e.width + W(gap_e)
    total -= W(gap_t)
    return segs, total

def pill_row(im, x, y, parts, fsize=15, h=40, pad=18, fg=GOLD, gap_t=10, gap_e=7):
    """parts: ("dot",) | ("t", text) | ("e", emoji) | ("flag",). Returns end x (css)."""
    segs, total = measure_pill(parts, fsize, pad, gap_t, gap_e)
    ch = W(h)
    x, y = W(x), W(y)
    rrect(im, [x, y, x + total, y + ch], radius=ch // 2, fill=(255, 215, 0, 24), outline=(255, 215, 0, 110), width=2)
    cx = x + W(pad)
    cy = y + ch // 2
    d = ImageDraw.Draw(im)
    for kind, val in segs:
        if kind == "dot":
            r = val // 2
            glow = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(glow).ellipse([cx - r - W(4), cy - r - W(4), cx + r + W(4), cy + r + W(4)], fill=GREEN + (180,))
            im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(W(4))))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN)
            cx += val + W(gap_t)
        elif kind == "t":
            text, fnt, trk, w_ = val
            draw_tracked(im, cx / S, (cy - fnt.size / 2) / S, text, fnt, fg, trk)
            cx += w_ + W(gap_t)
        elif kind == "img":
            im.alpha_composite(val, (int(cx), int(cy - val.height / 2)))
            cx += val.width + W(gap_e)
    return (cx) / S

def chip_row(im, x, y, chips, fsize=19, h=43, gap=12, pad=18, max_x=None):
    """chips: list of part-lists; parts: ("check",) ("t", txt) ("b", txt) ("e", emoji).
    Auto-shrinks the font until every chip fits on one row inside max_x."""
    while True:
        f = F(fsize)
        fb = F(fsize, "bold")
        widths = []
        for parts in chips:
            w_ = W(pad) * 2
            for part in parts:
                kind, val = part[0], (part[1] if len(part) > 1 else None)
                if kind == "check":
                    w_ += W(fsize * 0.7) + W(9)
                elif kind == "t":
                    w_ += int(f.getlength(val))
                elif kind == "b":
                    w_ += int(fb.getlength(val))
                elif kind == "e":
                    e = emoji_img(val, fsize + 3)
                    if e:
                        w_ += e.width + W(9)
            widths.append(w_)
        total = sum(widths) + W(gap) * (len(chips) - 1)
        if max_x is None or total <= W(max_x - x) or fsize <= 14:
            break
        fsize -= 1
    ch = W(h)
    cx = W(x)
    y = W(y)
    for parts, w_ in zip(chips, widths):
        segs = []
        for part in parts:
            kind, val = part[0], (part[1] if len(part) > 1 else None)
            if kind == "check":
                segs.append(("check", W(fsize * 0.7)))
            elif kind == "t":
                segs.append(("t", (val, f)))
            elif kind == "b":
                segs.append(("b", (val, fb)))
            elif kind == "e":
                e = emoji_img(val, fsize + 3)
                if e:
                    segs.append(("e", e))
        rrect(im, [cx, y, cx + w_, y + ch], radius=W(12), fill=(15, 23, 34, 216), outline=LINE + (255,), width=2)
        px = cx + W(pad)
        d = ImageDraw.Draw(im)
        for kind, val in segs:
            if kind == "check":
                s_ = val
                x0, y0 = px, y + ch // 2 - s_ // 2
                d.line([(x0, y0 + int(s_ * 0.55)), (x0 + int(s_ * 0.38), y0 + s_), (x0 + s_, y0 + int(s_ * 0.05))],
                       fill=(148, 210, 189), width=max(2, W(2)), joint="curve")
                px += s_ + W(9)
            elif kind == "t":
                txt, fnt = val
                d.text((px, y + ch // 2), txt, font=fnt, fill=(219, 234, 254), anchor="lm")
                px += int(fnt.getlength(txt))
            elif kind == "b":
                txt, fnt = val
                d.text((px, y + ch // 2), txt, font=fnt, fill=GOLD, anchor="lm")
                px += int(fnt.getlength(txt))
            elif kind == "e":
                im.alpha_composite(val, (int(px), int(y + ch // 2 - val.height / 2)))
                px += val.width + W(9)
        cx += w_ + W(gap)
    return cx / S

def gold_pill(im, x, y, text, fsize=17, h=46, pad=22, emoji=None, align_center_w=None, glow=True):
    fb = F(fsize, "bold")
    tw = int(fb.getlength(text)) + (emoji_img(emoji, fsize + 2).width + W(8) if emoji else 0)
    w_, h_ = tw + W(pad) * 2, W(h)
    x = W(x) if align_center_w is None else W(align_center_w) // 2 - w_ // 2
    y = W(y)
    if glow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([x, y, x + w_, y + h_], radius=h_ // 2, fill=(255, 183, 71, 115))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(W(10))))
    grad = Image.new("RGB", (w_, h_))
    gp = grad.load()
    for i in range(w_):
        t = i / max(1, w_ - 1)
        col = tuple(int(a + (b - a) * t) for a, b in zip(GOLD, GOLD2))
        for j in range(h_):
            gp[i, j] = col
    mask = Image.new("L", (w_, h_), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=h_ // 2, fill=255)
    im.paste(grad, (x, y), mask)
    tx = x + W(pad)
    ty = y + h_ // 2
    d = ImageDraw.Draw(im)
    if emoji:
        e = emoji_img(emoji, fsize + 2)
        im.alpha_composite(e, (int(tx), int(ty - e.height / 2)))
        tx += e.width + W(8)
    d.text((tx, ty), text, font=fb, fill=DARKTXT, anchor="lm")
    return (x + w_) / S

def rounded_logo(size_css, radius_css):
    src = Image.open(LOGO).convert("RGB")
    src = ImageOps.fit(src, (W(size_css), W(size_css)), Image.LANCZOS)
    mask = Image.new("L", src.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, src.width - 1, src.height - 1], radius=W(radius_css), fill=255)
    out = Image.new("RGBA", src.size, (0, 0, 0, 0))
    out.paste(src, (0, 0), mask)
    return out

def bottom_bar(im, h_css, cta_text, cta_emoji, price_text="From ₱2,500/mo", pad=44, cta_fsize=17):
    w_img, h_img = im.size
    bh = W(h_css)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle([0, h_img - bh, w_img, h_img], fill=(5, 8, 14, 196))
    im.alpha_composite(layer)
    ImageDraw.Draw(im).line([(0, h_img - bh), (w_img, h_img - bh)], fill=LINE + (255,), width=2)
    ymid = h_img - bh // 2
    lg = rounded_logo(30, 8)
    im.alpha_composite(lg, (W(pad), int(ymid - lg.height / 2)))
    bx = W(pad) + lg.width + W(12)
    fb = F(17, "bold")
    draw_tracked(im, bx / S, (ymid - fb.size / 2) / S, "RM QUE AI AUTOBOTS", fb, WHITE, W(1))
    # right side: price + CTA
    fb2 = F(17, "bold")
    cta_e = emoji_img(cta_emoji, cta_fsize + 2)
    cta_w = int(fb2.getlength(cta_text)) + cta_e.width + W(8) + W(22) * 2
    price_w = int(fb2.getlength(price_text))
    cx_right = w_img - W(pad)
    cta_x = cx_right - cta_w
    price_x = cta_x - W(26) - price_w
    ImageDraw.Draw(im).text((price_x, ymid), price_text, font=fb2, fill=MUTED, anchor="lm")
    gold_pill(im, cta_x / S, (ymid - W(23)) / S, cta_text, fsize=cta_fsize, h=46, pad=22, emoji=cta_emoji, glow=False)
    return cta_x / S

def icon_tile(im, x, y, size, emoji, tint, tint_border):
    s = W(size)
    x, y = W(x), W(y)
    rrect(im, [x, y, x + s, y + s], radius=W(13), fill=tint + (26,), outline=tint_border + (255,), width=2)
    e = emoji_img(emoji, size * 0.55)
    if e:
        im.alpha_composite(e, (int(x + (s - e.width) / 2), int(y + (s - e.height) / 2)))

def wrap_runs(runs, max_w):
    words = []
    for text, f, col in runs:
        for w_ in text.split(" "):
            if w_ == "→":
                words.append((w_, f, None))
            elif w_:
                words.append((w_, f, col))
    sp = lambda f: f.getlength(" ")
    lines, cur, cw = [], [], 0
    for w_, f, col in words:
        wlen = ARROW_W_EM * f.size if w_ == "→" else f.getlength(w_)
        add = wlen + (sp(f) if cur else 0)
        if cur and cw + add > max_w:
            lines.append(cur)
            cur, cw = [], 0
            add = wlen
        cur.append((w_, f, col))
        cw += add
    if cur:
        lines.append(cur)
    return lines

ARROW_W_EM = 0.72

def draw_wrapped(im, x, y, runs, max_w_css, line_h_css):
    d = ImageDraw.Draw(im)
    max_w = W(max_w_css)
    line_h = W(line_h_css)
    y = W(y)
    for line in wrap_runs(runs, max_w):
        cx = W(x)
        for w_, f, col in line:
            if w_ == "→":
                aw = ARROW_W_EM * f.size
                mid = y + f.size * 0.48
                hl = aw * 0.34
                c = col if col else MUTED
                lw_ = max(2, int(f.size // 16))
                d.line([(cx, mid), (cx + aw, mid)], fill=c, width=lw_)
                d.line([(cx + aw - hl, mid - hl), (cx + aw, mid)], fill=c, width=lw_)
                d.line([(cx + aw - hl, mid + hl), (cx + aw, mid)], fill=c, width=lw_)
                cx += int(aw + f.getlength(" "))
                continue
            d.text((cx, y), w_, font=f, fill=col)
            cx += int(f.getlength(w_) + f.getlength(" "))
        y += line_h
    return y / S

def draw_mixed_line(im, x, y, text, font, fill):
    """Single line that may contain '→' (drawn by hand — the font lacks it)."""
    d = ImageDraw.Draw(im)
    cx = W(x)
    y = W(y)
    for tok in text.split(" "):
        if tok == "→":
            aw = ARROW_W_EM * font.size
            mid = y + font.size * 0.48
            hl = aw * 0.34
            lw_ = max(2, int(font.size // 16))
            d.line([(cx, mid), (cx + aw, mid)], fill=fill, width=lw_)
            d.line([(cx + aw - hl, mid - hl), (cx + aw, mid)], fill=fill, width=lw_)
            d.line([(cx + aw - hl, mid + hl), (cx + aw, mid)], fill=fill, width=lw_)
            cx += int(aw + font.getlength(" "))
        else:
            d.text((cx, y), tok, font=font, fill=fill)
            cx += int(font.getlength(tok) + font.getlength(" "))
    return cx / S

# ─────────────────────────── LINKEDIN 1200×627 ───────────────────────────

def linkedin():
    im = canvas(1200, 627)
    pill_row(im, 44, 46, [("dot",), ("t", "LIVE TODAY ·"), ("flag",), ("t", "PH-BUILT")])
    fh = F(56, "bold")
    glow_text(im, 44, 116, "Your front office", fh, WHITE, CYAN_RAW, blur=W(6))
    glow_text(im, 44, 174, "never sleeps.", fh, CYAN, CYAN_RAW)
    sf = F(21)
    sb = F(21, "bold")
    draw_wrapped(im, 44, 254, [
        ("Sofia answers every call 24/7", sb, GOLD),
        (" — Taglish or English, po at opo included. The moment a caller is a buyer, she hands the lead to ", sf, SUB),
        ("Johnny", sb, GOLD),
        (", who follows up until YES while you run the business.", sf, SUB),
    ], 600, 30.5)
    chip_row(im, 44, 384, [
        [("check",), ("b", "0"), ("t", " missed calls")],
        [("check",), ("t", "Instant buyer handoff")],
        [("check",), ("t", "One managed front office")],
    ], max_x=740)
    # flow card right
    steps = [
        ("📞", CYAN_RAW, "Sofia answers", "\u201cMagandang umaga po!\u201d — 24/7, in your shop\u2019s name"),
        ("🤝", GOLD, "Buyer detected", "Instant handoff — name, business, what they need"),
        ("💼", VIOLET_RAW, "Johnny closes", "Demo → quote → follow-up hanggang YES"),
        ("📈", GREEN, "You close the loop", "Every lead, task & draft in one Deal Room"),
    ]
    fx, fw = 776, 380
    pad = 26
    step_h = 88
    card_h = pad * 2 + step_h * len(steps)
    fy = 84
    rrect(im, [W(fx), W(fy), W(fx + fw), W(fy + card_h)], radius=W(18), fill=(15, 23, 34, 214), outline=LINE + (255,), width=2)
    ttf = F(19, "bold")
    tsf = F(15)
    for i, (emo, tint, title, sub) in enumerate(steps):
        sy = fy + pad + i * step_h
        ix, iy = fx + pad, sy
        icon_tile(im, ix, iy, 46, emo, tint, tint)
        cx = ix + 46 + 16
        ImageDraw.Draw(im).text((W(cx), W(iy + 2)), title, font=ttf, fill=WHITE)
        draw_wrapped(im, cx, iy + 30, [(sub, tsf, MUTED)], fx + fw - pad - cx, 18)
        if i < len(steps) - 1:
            lyy = iy + 46
            gh = step_h - 46
            grad = Image.new("RGB", (1, W(gh)))
            gp = grad.load()
            for j in range(W(gh)):
                t = j / max(1, W(gh) - 1)
                gp[0, j] = tuple(int(a + (b - a) * t) for a, b in zip(CYAN_RAW, VIOLET_RAW))
            im.paste(grad.resize((3, W(gh))), (W(ix + 22), W(lyy + 6)))
    bottom_bar(im, 72, "@johnny_outbot", "💬")
    out = os.path.join(HERE, "tandem_linkedin_1200x627.png")
    im.convert("RGB").save(out)
    print("✅", out, im.size)

# ─────────────────────────── FACEBOOK 1200×630 ───────────────────────────

def facebook():
    im = canvas(1200, 630)
    pill_row(im, 52, 48, [("dot",), ("flag",), ("t", "PARA SA NEGOSYO MO")])
    fh = F(66, "bold")
    t1 = "Missed call = "
    ImageDraw.Draw(im).text((W(52), W(106)), t1, font=fh, fill=WHITE)
    glow_text(im, 52 + fh.getlength(t1) / S, 106, "miss na sale.", fh, GOLD, GOLD2)
    sf = F(23)
    sb = F(23, "bold")
    draw_wrapped(im, 52, 208, [
        ("Si ", sf, SUB), ("Sofia", sb, GOLD),
        (" sumasagot ng telepono mo 24/7 — kahit 2am, kahit Sunday, kahit brownout. Kapag buyer ang tumawag, ", sf, SUB),
        ("pasa agad kay Johnny", sb, GOLD),
        (" — siya na ang magfo-follow up hanggang YES. Ikaw, bantay ng Deal Room na lang.", sf, SUB),
    ], 940, 34.5)
    chip_row(im, 52, 402, [
        [("e", "📞"), ("t", "Walang naiwang ring")],
        [("e", "🤝"), ("t", "Auto-handoff kay Johnny")],
        [("e", "📈"), ("t", "Leads, hindi lang tawag")],
    ], max_x=1148)
    bottom_bar(im, 72, "Chat @johnny_outbot", "💬")
    out = os.path.join(HERE, "tandem_facebook_1200x630.png")
    im.convert("RGB").save(out)
    print("✅", out, im.size)

# ─────────────────────────── INSTAGRAM 1080×1350 ─────────────────────────

def instagram():
    im = canvas(1080, 1350)
    d = ImageDraw.Draw(im)
    # avatar + label as one centered group
    hf = F(17, "bold")
    label = "RM QUE · AI AUTOBOTS"
    lw = tracked_w(label, hf, W(1.5))
    avsz = W(58)
    hgap = W(14)
    gx = (W(1080) - (avsz + hgap + lw)) // 2
    ay0 = W(64)
    av = Image.open(AVATAR).convert("RGBA").resize((avsz, avsz), Image.LANCZOS)
    mask = Image.new("L", av.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, av.width - 1, av.height - 1], fill=255)
    ring = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([gx - W(2), ay0 - W(2), gx + avsz + W(2), ay0 + avsz + W(2)], outline=(255, 215, 0, 140), width=3)
    im.alpha_composite(ring.filter(ImageFilter.GaussianBlur(2)))
    im.alpha_composite(av, (gx, ay0))
    draw_tracked(im, (gx + avsz + hgap) / S, (ay0 + avsz // 2 - hf.size / 2) / S, label, hf, MUTED, W(1.5))
    # pill centered (measured with the same code that draws it)
    pill_parts = [("t", "THE FRONT OFFICE TANDEM ·"), ("flag",)]
    _, ptw = measure_pill(pill_parts, fsize=15, pad=18)
    pill_row(im, (1080 - ptw / S) / 2, 158, pill_parts)
    # headline
    hh = F(88, "bold")
    t1, t2 = "SOFIA answers.", "JOHNNY closes."
    glow_text(im, (1080 - hh.getlength(t1) / S) / 2, 224, t1, hh, CYAN, CYAN_RAW)
    glow_text(im, (1080 - hh.getlength(t2) / S) / 2, 318, t2, hh, GOLD, GOLD2)
    tg = F(26, "bold")
    tag = "Dalawang AI agents. Isang front office. Walang missed sale."
    d.text((W(540), W(432)), tag, font=tg, fill=SUB, anchor="mm")
    # advantage cards
    advs = [
        ("📞", CYAN_RAW, "24/7 ang telepono mo", "Taglish o English — kahit 2am, kahit Sunday, kahit brownout"),
        ("🤝", GOLD, "Buyer tumawag? Auto-handoff", "Sofia passes the lead to Johnny in seconds"),
        ("💬", VIOLET_RAW, "Follow-up hanggang YES", "Demo → quote → setup, sa Telegram & Messenger"),
        ("📈", GREEN, "Ikaw, bosing na lang", "Every lead, task & draft — nakita mo sa Deal Room"),
    ]
    tf = F(25, "bold")
    sf2 = F(18)
    aw, ax = 840, 120
    ay = 478
    ah = 96
    for i, (emo, tint, title, sub) in enumerate(advs):
        y0 = ay + i * (ah + 14)
        rrect(im, [W(ax), W(y0), W(ax + aw), W(y0 + ah)], radius=W(18), fill=(15, 23, 34, 216), outline=LINE + (255,), width=2)
        icon_tile(im, ax + 22, y0 + (ah - 58) / 2, 58, emo, tint, tint)
        ImageDraw.Draw(im).text((W(ax + 100), W(y0 + 22)), title, font=tf, fill=WHITE)
        draw_mixed_line(im, ax + 100, y0 + 58, sub, sf2, MUTED)
    # price + CTA + site
    fb = F(22, "bold")
    price = "FROM ₱2,500/MO · MANAGED"
    ptrack = W(3)
    pw = tracked_w(price, fb, ptrack) + W(30) * 2
    ph = W(47)
    px0, py0 = (W(1080) - pw) // 2, W(1004)
    rrect(im, [px0, py0, px0 + pw, py0 + ph], radius=ph // 2, fill=(255, 215, 0, 18), outline=(255, 215, 0, 120), width=3)
    draw_tracked(im, (px0 + W(30)) / S, (py0 + ph // 2 - fb.size / 2) / S, price, fb, GOLD, ptrack)
    gold_pill(im, 0, 1080, "CHAT @JOHNNY_OUTBOT", fsize=26, h=62, pad=42, emoji="💬", align_center_w=1080)
    sitef = F(19, "bold")
    d.text((W(540), W(1210)), "agents.rmqueonlinebusiness.com/tandem", font=sitef, fill=MUTED, anchor="mm")
    out = os.path.join(HERE, "tandem_instagram_1080x1350.png")
    im.convert("RGB").save(out)
    print("✅", out, im.size)

if __name__ == "__main__":
    linkedin()
    facebook()
    instagram()
