#!/usr/bin/env python
"""Render the FRONT OFFICE TANDEM TEASER creatives (LinkedIn / FB / IG) with pure PIL.

Teaser rules: no prices, no full reveal — big hook + curiosity gap only.
Every CTA funnels to Johnny @johnny_outbot + agents.rmqueonlinebusiness.com/tandem.
Reuses every helper from render_pil.py (same design system, same font quirks).

Run: ~/RM-Que-AI-AutoBot/.venv/bin/python render_pil_teaser.py
Out: teaser_linkedin_1200x627.png / teaser_facebook_1200x630.png /
     teaser_instagram_1080x1350.png (all @2x)
"""
import os
from PIL import Image, ImageDraw, ImageFilter

import render_pil as rp

HERE = os.path.dirname(os.path.abspath(__file__))
W = rp.W

# Sofia's identity color is PINK (Director: "sofia is pink"); Johnny stays GOLD.
PINK = (255, 105, 180)
PINK_RAW = (255, 77, 166)
PINK_LIGHT = (255, 143, 196)  # body-text highlight, readable like rp.CYAN


def center_text_plus_emoji(im, y_css, text, font, fill, emoji, esize_css,
                           canvas_w_css, gap_css=10):
    """Center a text + trailing-emoji group on one line."""
    e = rp.emoji_img(emoji, esize_css)
    tw = int(font.getlength(text))
    total = tw + (e.width + W(gap_css) if e else 0)
    x0 = (W(canvas_w_css) - total) // 2
    yy = W(y_css)
    ImageDraw.Draw(im).text((x0, yy), text, font=font, fill=fill)
    if e:
        im.alpha_composite(e, (int(x0 + tw + W(gap_css)),
                               int(yy + (font.size - e.height) // 2)))


def grad_text(im, x, y, text, font, c_top, c_bot, anchor="la", glow=None, blur=None):
    """Premium gradient-filled text (top→bottom) with optional colored glow."""
    x0, y0 = W(x), W(y)
    if glow:
        b = blur if blur is not None else W(14)
        for radius, alpha in ((b, 100), (max(3, b // 3), 140)):
            layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(layer).text((x0, y0), text, font=font,
                                        fill=glow + (alpha,), anchor=anchor)
            im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius)))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).text((x0, y0), text, font=font, fill=255, anchor=anchor)
    bbox = mask.getbbox()
    if not bbox:
        return
    gw, gh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    grad = Image.new("RGB", (gw, gh))
    gp = grad.load()
    for j in range(gh):
        t = j / max(1, gh - 1)
        col = tuple(int(a + (b - a) * t) for a, b in zip(c_top, c_bot))
        for i in range(gw):
            gp[i, j] = col
    tile = grad.convert("RGBA")
    tile.putalpha(mask.crop(bbox))
    im.alpha_composite(tile, (bbox[0], bbox[1]))


def avatar_tile(im, x, y, size, ring):
    """Official family avatar (agent-avatar.png) in a rounded tinted tile."""
    s = W(size)
    x0, y0 = W(x), W(y)
    rp.rrect(im, [x0, y0, x0 + s, y0 + s], radius=W(13), fill=ring + (26,),
             outline=ring + (255,), width=2)
    pad = W(5)
    d = s - 2 * pad
    av = Image.open(rp.AVATAR).convert("RGBA").resize((d, d), Image.LANCZOS)
    im.alpha_composite(av, (x0 + pad, y0 + pad))


def avatar_circle(im, cx_css, cy_css, d_css, ring):
    """Official family avatar, circular, with a soft ring — free-floating."""
    from PIL import ImageFilter
    cx, cy, d = W(cx_css), W(cy_css), W(d_css)
    ringim = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ringim).ellipse([cx - d // 2 - 3, cy - d // 2 - 3,
                                     cx + d // 2 + 3, cy + d // 2 + 3],
                                    outline=ring + (170,), width=3)
    im.alpha_composite(ringim.filter(ImageFilter.GaussianBlur(2)))
    av = Image.open(rp.AVATAR).convert("RGBA").resize((d, d), Image.LANCZOS)
    im.alpha_composite(av, (cx - d // 2, cy - d // 2))


def agent_card(im, x, y, w, h, ring, name, sub):
    rp.rrect(im, [W(x), W(y), W(x + w), W(y + h)], radius=W(18),
             fill=(15, 23, 34, 216), outline=rp.LINE + (255,), width=2)
    avatar_tile(im, x + 22, y + (h - 62) / 2, 62, ring)
    nf = rp.F(26, "bold")
    sf = rp.F(17)
    ImageDraw.Draw(im).text((W(x + 104), W(y + 22)), name, font=nf,
                             fill=ring)
    ImageDraw.Draw(im).text((W(x + 104), W(y + 62)), sub, font=sf, fill=rp.MUTED)


def teaser_card(im, x, y, w, h, emoji, tint, title, sub, use_avatar=False):
    """Right-side flow card row for the landscape formats (same as main set)."""
    rp.rrect(im, [W(x), W(y), W(x + w), W(y + h)], radius=W(14),
             fill=(15, 23, 34, 190), outline=rp.LINE + (255,), width=2)
    if use_avatar:
        avatar_tile(im, x + 18, y + (h - 52) / 2, 52, tint)
    else:
        rp.icon_tile(im, x + 18, y + (h - 52) / 2, 52, emoji, tint, tint)
    tf = rp.F(20, "bold")
    sf = rp.F(15)
    ImageDraw.Draw(im).text((W(x + 92), W(y + 16)), title, font=tf, fill=rp.WHITE)
    rp.draw_wrapped(im, x + 92, y + 48, [(sub, sf, rp.MUTED)], w - 110, 18)


# ─────────────────────────── INSTAGRAM 1080×1350 ───────────────────────────

def instagram():
    im = rp.canvas(1080, 1350, clear=[
        (280, 44, 800, 124),     # header avatar + label
        (240, 132, 840, 200),    # pill
        (100, 196, 980, 574),    # hero 3 lines
        (80, 574, 1000, 676),    # sub
        (100, 666, 980, 800),    # agent cards
        (120, 844, 960, 974),    # punchline + engagement line
        (220, 1004, 860, 1174),  # CTA pill + site link
        (220, 1194, 860, 1248),  # footer
    ])
    d = ImageDraw.Draw(im)

    # avatar + label, centered
    hf = rp.F(17, "bold")
    label = "RM QUE · AI AUTOBOTS"
    lw = rp.tracked_w(label, hf, W(1.5))
    avsz = W(58)
    hgap = W(14)
    gx = (W(1080) - (avsz + hgap + lw)) // 2
    ay0 = W(58)
    av = Image.open(rp.AVATAR).convert("RGBA").resize((avsz, avsz), Image.LANCZOS)
    mask = Image.new("L", av.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, av.width - 1, av.height - 1], fill=255)
    ring = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([gx - W(2), ay0 - W(2), gx + avsz + W(2), ay0 + avsz + W(2)],
                                 outline=(124, 228, 255, 150), width=3)
    from PIL import ImageFilter
    im.alpha_composite(ring.filter(ImageFilter.GaussianBlur(2)))
    im.alpha_composite(av, (gx, ay0))
    rp.draw_tracked(im, (gx + avsz + hgap) / S(), (ay0 + avsz // 2 - hf.size / 2) / S(),
                    label, hf, rp.MUTED, W(1.5))

    # pill
    pill_parts = [("t", "THE FRONT OFFICE TANDEM"), ("flag",)]
    _, ptw = rp.measure_pill(pill_parts, fsize=15, pad=18)
    rp.pill_row(im, (1080 - ptw / S()) / 2, 148, pill_parts)

    # big stacked hook — premium gradient fills (metallic gold on ONLINE.)
    hh = rp.F(96, "bold")
    grad_text(im, (1080 - hh.getlength("Your next") / S()) / 2, 212, "Your next", hh,
              (255, 255, 255), (152, 196, 240), glow=rp.CYAN_RAW, blur=W(8))
    hh2 = rp.F(96, "bold")
    grad_text(im, (1080 - hh2.getlength("hire is") / S()) / 2, 316, "hire is", hh2,
              (255, 255, 255), (152, 196, 240), glow=rp.CYAN_RAW, blur=W(8))
    h3 = rp.F(110, "bold")
    grad_text(im, (1080 - h3.getlength("ONLINE.") / S()) / 2, 430, "ONLINE.", h3,
              rp.GOLD, (255, 138, 42), glow=rp.GOLD2)

    # sub (tease, no full reveal)
    sub = rp.F(25)
    sb = rp.F(25, "bold")
    rp.draw_wrapped(im, 120, 588, [
        ("Isang AI na ", sub, rp.SUB), ("sumasagot ng lahat", sb, PINK_LIGHT),
        (" ng tawag. Isang AI na ", sub, rp.SUB), ("nagfa-follow up", sb, rp.GOLD),
        (" hanggang YES.", sub, rp.SUB),
    ], 840, 36)

    # two agent mini-cards (tease who they are — official avatar, per-agent ring)
    agent_card(im, 120, 680, 410, 110, PINK_RAW, "SOFIA", "sumasagot, 24/7")
    agent_card(im, 550, 680, 410, 110, rp.GOLD, "JOHNNY", "follow-up hanggang YES")

    # pro punchline + share-bait (trending energy)
    t1 = rp.F(24, "bold")
    d.text((W(540), W(880)), "Less missed calls. More closed deals.",
           font=t1, fill=rp.GOLD, anchor="ma")
    t2 = rp.F(20)
    center_text_plus_emoji(im, 934, "I-share mo sa boss mo na lagi nag-miss ng tawag",
                           t2, rp.SUB, "📲", 22, 1080)

    # CTA
    rp.gold_pill(im, 0, 1020, "ASK @JOHNNY_OUTBOT", fsize=26, h=62, pad=42,
                 emoji="💬", align_center_w=1080)
    sitef = rp.F(19, "bold")
    d.text((W(540), W(1132)), "agents.rmqueonlinebusiness.com/tandem",
           font=sitef, fill=rp.MUTED, anchor="mm")
    ff = rp.F(15, "bold")
    flabel = "RM QUE · AI AUTOBOTS · BUILT IN THE PH"
    rp.draw_tracked(im, (1080 - rp.tracked_w(flabel, ff, W(2)) / S()) / 2, 1210,
                    flabel, ff, rp.MUTED, W(2))

    out = os.path.join(HERE, "teaser_instagram_1080x1350.png")
    im.convert("RGB").save(out)
    print("✅", out, im.size)


def S():
    return rp.S


# ─────────────────────────── FACEBOOK 1200×630 ───────────────────────────

def facebook():
    im = rp.canvas(1200, 630, clear=[
        (36, 88, 648, 480),     # left column: hero + sub + chips
        (820, 108, 1188, 332),  # duo circles + labels
        (0, 548, 1200, 630),    # bottom bar
    ])
    d = ImageDraw.Draw(im)
    rp.pill_row(im, 52, 46, [("dot",), ("t", "PARA SA NEGOSYO MO")])
    fh = rp.F(64, "bold")
    grad_text(im, 52, 106, "Your next hire", fh, (255, 255, 255), (152, 196, 240))
    l2 = "is already "
    grad_text(im, 52, 186, l2, fh, (255, 255, 255), (152, 196, 240))
    grad_text(im, 52 + fh.getlength(l2) / S(), 186, "ONLINE.", fh,
              rp.GOLD, (255, 138, 42), glow=rp.GOLD2)
    sf = rp.F(23)
    sb = rp.F(23, "bold")
    rp.draw_wrapped(im, 52, 300, [
        ("Isang AI na ", sf, rp.SUB), ("sumasagot ng bawat tawag", sb, PINK_LIGHT),
        (" — kahit 2am, kahit brownout. Isang AI na ", sf, rp.SUB),
        ("nagfa-follow up hanggang YES.", sb, rp.GOLD),
    ], 1096, 34)
    rp.chip_row(im, 52, 424, [
        [("e", "📞"), ("t", "0 missed calls")],
        [("e", "🤝"), ("t", "Buyer? Auto-handoff")],
        [("e", "👀"), ("t", "How it works: /tandem")],
    ], max_x=1148)
    # the tandem duo — official avatars, free-floating on the right
    avatar_circle(im, 915, 205, 110, PINK_RAW)
    avatar_circle(im, 1090, 205, 110, rp.GOLD)
    pf = rp.F(40, "bold")
    ImageDraw.Draw(im).text((W(1002), W(205)), "+", font=pf, fill=rp.GOLD, anchor="mm")
    lf = rp.F(15, "bold")
    d.text((W(915), W(283)), "SOFIA", font=lf, fill=rp.MUTED, anchor="mm")
    d.text((W(1090), W(283)), "JOHNNY", font=lf, fill=rp.MUTED, anchor="mm")
    rp.bottom_bar(im, 72, "Chat @johnny_outbot", "💬", price_text="")
    out = os.path.join(HERE, "teaser_facebook_1200x630.png")
    im.convert("RGB").save(out)
    print("✅", out, im.size)


# ─────────────────────────── LINKEDIN 1200×627 ───────────────────────────

def linkedin():
    im = rp.canvas(1200, 627, clear=[
        (36, 88, 700, 352),     # hero + sub column
        (36, 356, 748, 420),    # chips
        (764, 96, 1164, 456),   # right teaser cards
        (0, 512, 1200, 627),    # bottom bar
    ])
    rp.pill_row(im, 44, 44, [("dot",), ("flag",), ("t", "PH-BUILT")])
    fh = rp.F(54, "bold")
    grad_text(im, 44, 108, "Your next hire", fh, (255, 255, 255), (152, 196, 240),
              glow=rp.CYAN_RAW, blur=W(6))
    grad_text(im, 44, 168, "is already online.", fh, rp.CYAN, rp.VIOLET, glow=rp.CYAN_RAW)
    sf = rp.F(20)
    sb = rp.F(20, "bold")
    rp.draw_wrapped(im, 44, 252, [
        ("One AI answers every call. One AI closes every lead. ", sf, rp.SUB),
        ("Zero coffee breaks.", sb, rp.GOLD),
    ], 600, 29)
    rp.chip_row(im, 44, 366, [
        [("check",), ("b", "24/7"), ("t", " coverage")],
        [("check",), ("t", "Auto buyer handoff")],
        [("check",), ("t", "Zero headcount")],
    ], max_x=740, fsize=17)
    # teaser card right
    cx, cw = 776, 380
    rows = [
        ("📞", PINK_RAW, "Sofia — answers", "Bawat tawag, 24/7 — po at opo", True),
        ("🤝", rp.GOLD, "Johnny — closes", "Quote → follow-up hanggang YES", True),
        ("👀", rp.VIOLET_RAW, "You — just watch", "How it works: /tandem", False),
    ]
    rh = 108
    ry = 108
    for emo, tint, title, sub, av_use in rows:
        teaser_card(im, cx, ry, cw, rh, emo, tint, title, sub, use_avatar=av_use)
        ry += rh + 16
    rp.bottom_bar(im, 72, "@johnny_outbot", "💬", price_text="")
    out = os.path.join(HERE, "teaser_linkedin_1200x627.png")
    im.convert("RGB").save(out)
    print("✅", out, im.size)


if __name__ == "__main__":
    instagram()
    facebook()
    linkedin()
