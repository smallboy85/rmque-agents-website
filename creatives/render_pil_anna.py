#!/usr/bin/env python
"""Render the ANNA — SELLER COPILOT creatives (LinkedIn / FB / IG) with pure PIL.

Theme (Director 2026-12-18): "apple of eye" — the seller assistant is RISING.
Anna's identity color is emerald green (Sofia owns pink, Johnny owns gold).
No prices — every CTA funnels to Johnny @johnny_outbot + /anna page.
Reuses every helper from render_pil.py + render_pil_teaser.py.

Run: ~/RM-Que-AI-AutoBot/.venv/bin/python render_pil_anna.py
Out: anna_linkedin_1200x627.png / anna_facebook_1200x630.png /
     anna_instagram_1080x1350.png (all @2x) + copies to ~/Desktop/Anna-Creatives/
"""
import math
import os
import shutil
from PIL import Image, ImageDraw, ImageFilter

import render_pil as rp
import render_pil_teaser as rt

HERE = os.path.dirname(os.path.abspath(__file__))

# Anna = emerald (site --green:#7fe0b0); raw tone for glows/tiles.
ANNA = (110, 231, 183)          # rings, labels, bold highlights
ANNA_RAW = (34, 197, 94)        # glows, icon tiles
MINT = (140, 255, 200)          # gradient top for big words
EMERALD = (24, 178, 110)        # gradient bottom for big words

ICE_TOP = (255, 255, 255)
ICE_BOT = (152, 196, 240)


def rising_bars(im, x0, base_y, heights=(44, 70, 100, 134), bar_w=26, gap=12):
    """Ascending emerald bars with a soft glow — the 'rising' motif."""
    for i, hh in enumerate(heights):
        x, bw, bh, by = rp.W(x0 + i * (bar_w + gap)), rp.W(bar_w), rp.W(hh), rp.W(base_y)
        gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(gl).rounded_rectangle([x, by - bh, x + bw, by], radius=rp.W(6),
                                             fill=ANNA_RAW + (95,))
        im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(rp.W(6))))
        grad = Image.new("RGB", (bw, bh))
        gp = grad.load()
        for j in range(bh):
            t = j / max(1, bh - 1)
            col = tuple(int(a + (b - a) * t) for a, b in zip(MINT, EMERALD))
            for ii in range(bw):
                gp[ii, j] = col
        mask = Image.new("L", grad.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=rp.W(6), fill=255)
        im.paste(grad, (x, by - bh), mask)


def up_arrow(im, x0, y0, x1, y1, width=5):
    """Hand-drawn glowing up arrow (the font has no glyphs for this job)."""
    x0, y0, x1, y1 = rp.W(x0), rp.W(y0), rp.W(x1), rp.W(y1)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).line([(x0, y0), (x1, y1)], fill=ANNA_RAW + (170,), width=rp.W(width) + rp.W(7))
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(rp.W(5))))
    d = ImageDraw.Draw(im)
    d.line([(x0, y0), (x1, y1)], fill=ANNA, width=rp.W(width))
    ang = math.atan2(y1 - y0, x1 - x0)
    hl = rp.W(17)
    for da in (math.radians(153), math.radians(-153)):
        d.line([(x1, y1), (x1 + hl * math.cos(ang + da), y1 + hl * math.sin(ang + da))],
               fill=ANNA, width=rp.W(width))


def anna_card(im, x, y, w, h, emoji, tint, title, sub):
    """IG feature card — title drawn via draw_mixed_line so → renders by hand."""
    rp.rrect(im, [rp.W(x), rp.W(y), rp.W(x + w), rp.W(y + h)], radius=rp.W(18),
             fill=(15, 23, 34, 216), outline=rp.LINE + (255,), width=2)
    rp.icon_tile(im, x + 20, y + (h - 56) / 2, 56, emoji, tint, tint)
    rp.draw_mixed_line(im, x + 96, y + 15, title, rp.F(23, "bold"), rp.WHITE)
    rp.draw_wrapped(im, x + 96, y + 50, [(sub, rp.F(16), rp.MUTED)], w - 112, 21)


# ─────────────────────────── INSTAGRAM 1080×1350 ───────────────────────────

def instagram():
    im = rp.canvas(1080, 1350, clear=[
        (200, 40, 880, 112), (300, 134, 780, 186), (60, 192, 1020, 520),
        (100, 552, 980, 668), (116, 678, 964, 978), (100, 980, 980, 1066),
        (270, 1072, 810, 1146), (250, 1162, 830, 1198), (180, 1232, 900, 1264),
    ])
    d = ImageDraw.Draw(im)
    # header avatar (green ring) + label, centered
    hf = rp.F(17, "bold")
    label = "RM QUE · AI AUTOBOTS"
    lw = rp.tracked_w(label, hf, rp.W(1.5))
    avsz, hgap = rp.W(54), rp.W(14)
    gx = (rp.W(1080) - (avsz + hgap + lw)) // 2
    ay0 = rp.W(44)
    av = Image.open(rp.AVATAR).convert("RGBA").resize((avsz, avsz), Image.LANCZOS)
    mask = Image.new("L", av.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, av.width - 1, av.height - 1], fill=255)
    ring = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([gx - rp.W(2), ay0 - rp.W(2), gx + avsz + rp.W(2), ay0 + avsz + rp.W(2)],
                                 outline=ANNA + (150,), width=3)
    im.alpha_composite(ring.filter(ImageFilter.GaussianBlur(2)))
    im.alpha_composite(av, (gx, ay0))
    rp.draw_tracked(im, (gx + avsz + hgap) / rp.S, (ay0 + avsz // 2 - hf.size / 2) / rp.S,
                    label, hf, rp.MUTED, rp.W(1.5))

    pill_parts = [("t", "THE SELLER COPILOT · LIVE"), ("flag",)]
    _, ptw = rp.measure_pill(pill_parts, fsize=15, pad=18)
    rp.pill_row(im, (1080 - ptw / rp.S) / 2, 138, pill_parts)

    # stacked hook — RISE. in emerald gradient (the apple-of-eye word)
    hh = rp.F(96, "bold")
    rt.grad_text(im, (1080 - hh.getlength("Your shop") / rp.S) / 2, 200, "Your shop", hh,
                 ICE_TOP, ICE_BOT, glow=rp.CYAN_RAW, blur=rp.W(8))
    rt.grad_text(im, (1080 - hh.getlength("is about to") / rp.S) / 2, 300, "is about to", hh,
                 ICE_TOP, ICE_BOT, glow=rp.CYAN_RAW, blur=rp.W(8))
    h3 = rp.F(108, "bold")
    rt.grad_text(im, (1080 - h3.getlength("RISE.") / rp.S) / 2, 404, "RISE.", h3,
                 MINT, EMERALD, glow=ANNA_RAW, blur=rp.W(9))

    # sub — the pitch
    reg, bold = rp.F(25), rp.F(25, "bold")
    rp.draw_wrapped(im, 120, 560, [
        ("Si ", reg, rp.SUB), ("Anna", bold, ANNA),
        (", ang Seller Copilot mo — ", reg, rp.SUB),
        ("grina-grade niya ang listings", bold, rp.GOLD),
        (", ", reg, rp.SUB), ("siya nagdidraft ng sagot sa buyers", bold, ANNA),
        (" — at ", reg, rp.SUB), ("hindi siya nagse-send nang walang OK mo.", bold, rp.WHITE),
    ], 840, 34)

    # three proof cards
    cards = [
        ("📋", ANNA_RAW, "Listing score: 42 → 96", "Paste mo lang ang listing — may fix list ka agad"),
        ("✍️", rp.GOLD, "Replies drafted, ikaw ang O-K", "\u201cStill available po?\u201d may sagot na — hintay lang ng tap mo"),
        ("🚨", rp.VIOLET_RAW, "Risky claims, na-catch agad", "Yung sobrang-pangako, nahuli bago ma-flag ng mods"),
    ]
    cy = 684
    for emo, tint, title, sub in cards:
        anna_card(im, 120, cy, 840, 86, emo, tint, title, sub)
        cy += 86 + 11

    # punchline + share-bait
    d.text((rp.W(540), rp.W(992)), "Better listings. Faster replies. Mas maraming YES.",
           font=rp.F(24, "bold"), fill=rp.GOLD, anchor="ma")
    rt.center_text_plus_emoji(im, 1038, "I-share mo sa seller friend mong laging naghahabol sa messages",
                              rp.F(19), rp.SUB, "📲", 21, 1080)

    # CTA + site + footer
    rp.gold_pill(im, 0, 1078, "HIRE ANNA — ASK @JOHNNY_OUTBOT", fsize=24, h=60, pad=40,
                 emoji="💬", align_center_w=1080)
    d.text((rp.W(540), rp.W(1170)), "FROM ₱1,500/MO · MANAGED BY RM QUE",
           font=rp.F(19, "bold"), fill=ANNA, anchor="mm")
    d.text((rp.W(540), rp.W(1202)), "agents.rmqueonlinebusiness.com/anna",
           font=rp.F(19, "bold"), fill=rp.MUTED, anchor="mm")
    ff = rp.F(15, "bold")
    flabel = "RM QUE · AI AUTOBOTS · BUILT IN THE PH"
    rp.draw_tracked(im, (1080 - rp.tracked_w(flabel, ff, rp.W(2)) / rp.S) / 2, 1248,
                    flabel, ff, rp.MUTED, rp.W(2))

    out = os.path.join(HERE, "anna_instagram_1080x1350.png")
    im.convert("RGB").save(out)
    print("OK", out, im.size)


# ─────────────────────────── FACEBOOK 1200×630 ───────────────────────────

def facebook():
    im = rp.canvas(1200, 630, clear=[
        (36, 84, 760, 500), (780, 96, 1170, 470), (0, 558, 1200, 630),
    ])
    d = ImageDraw.Draw(im)
    rp.pill_row(im, 52, 46, [("dot",), ("flag",), ("t", "PARA SA ONLINE SELLERS")])
    fh = rp.F(60, "bold")
    rt.grad_text(im, 52, 104, "Your shop is", fh, ICE_TOP, ICE_BOT)
    l2 = "about to "
    rt.grad_text(im, 52, 182, l2, fh, ICE_TOP, ICE_BOT)
    rt.grad_text(im, 52 + fh.getlength(l2) / rp.S, 182, "RISE.", fh, MINT, EMERALD,
                 glow=ANNA_RAW, blur=rp.W(6))
    reg, bold = rp.F(22), rp.F(22, "bold")
    rp.draw_wrapped(im, 52, 288, [
        ("Si ", reg, rp.SUB), ("Anna", bold, ANNA),
        (" grades ang listings mo, drafts ang replies sa buyers — at ", reg, rp.SUB),
        ("hindi niya ipinapadala kahit isa nang walang OK mo.", bold, rp.GOLD),
    ], 640, 32)
    rp.chip_row(im, 52, 430, [
        [("e", "📋"), ("t", "0–100 listing score")],
        [("e", "✍️"), ("t", "Ikaw ang O-K")],
        [("e", "🛒"), ("t", "Shopee · Lazada · TikTok")],
    ], max_x=760)
    # right: rising bars + arrow + Anna (official avatar, emerald ring)
    rising_bars(im, 800, 380, heights=(44, 70, 100, 134))
    up_arrow(im, 824, 240, 946, 150)
    rt.avatar_circle(im, 1075, 180, 120, ANNA)
    d.text((rp.W(1075), rp.W(268)), "ANNA", font=rp.F(15, "bold"), fill=ANNA, anchor="mm")
    d.text((rp.W(1075), rp.W(292)), "the Seller Copilot", font=rp.F(13), fill=rp.MUTED, anchor="mm")
    rp.bottom_bar(im, 72, "Chat @johnny_outbot", "💬", price_text="From ₱1,500/mo")
    out = os.path.join(HERE, "anna_facebook_1200x630.png")
    im.convert("RGB").save(out)
    print("OK", out, im.size)


# ─────────────────────────── LINKEDIN 1200×627 ───────────────────────────

def linkedin():
    im = rp.canvas(1200, 627, clear=[
        (36, 88, 700, 352), (36, 356, 748, 420), (764, 96, 1164, 456),
        (0, 512, 1200, 627),
    ])
    rp.pill_row(im, 44, 44, [("dot",), ("t", "ANNA IS LIVE ·"), ("flag",)])
    fh = rp.F(54, "bold")
    rt.grad_text(im, 44, 104, "The Seller Copilot", fh, ICE_TOP, ICE_BOT,
                 glow=rp.CYAN_RAW, blur=rp.W(6))
    rt.grad_text(im, 44, 164, "is rising.", fh, MINT, EMERALD, glow=ANNA_RAW)
    reg, bold = rp.F(20), rp.F(20, "bold")
    rp.draw_wrapped(im, 44, 248, [
        ("Anna grades every listing, drafts every buyer reply, and ", reg, rp.SUB),
        ("never sends without your OK.", bold, ANNA),
        (" Shopee, Lazada, FB Marketplace, TikTok.", reg, rp.SUB),
    ], 600, 29)
    rp.chip_row(im, 44, 366, [
        [("check",), ("b", "0–100"), ("t", " listing score")],
        [("check",), ("t", "You approve every send")],
        [("check",), ("t", "PH platforms built-in")],
    ], max_x=740, fsize=17)
    rows = [
        (None, ANNA, "Paste any listing", "0–100 score + fix list in seconds", True),
        ("✍️", rp.GOLD, "Anna drafts the replies", "Buyer DMs in your tone — you tap OK", False),
        ("📈", rp.GREEN, "Your shop rises", "Cleaner listings, faster YES", False),
    ]
    cx, cw, rh, ry = 776, 380, 108, 108
    for emo, tint, title, sub, av_use in rows:
        rt.teaser_card(im, cx, ry, cw, rh, emo or "📋", tint, title, sub, use_avatar=av_use)
        ry += rh + 16
    rp.bottom_bar(im, 72, "@johnny_outbot", "💬", price_text="From ₱1,500/mo")
    out = os.path.join(HERE, "anna_linkedin_1200x627.png")
    im.convert("RGB").save(out)
    print("OK", out, im.size)


if __name__ == "__main__":
    instagram()
    facebook()
    linkedin()
    desk = os.path.expanduser("~/Desktop/Anna-Creatives")
    os.makedirs(desk, exist_ok=True)
    for f in ("anna_instagram_1080x1350.png", "anna_facebook_1200x630.png",
              "anna_linkedin_1200x627.png"):
        shutil.copy2(os.path.join(HERE, f), os.path.join(desk, f))
    print("copied to", desk)
