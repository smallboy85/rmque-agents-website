#!/usr/bin/env python
"""Render THE BACK OFFICE TANDEM (Mila + Kargo) creatives (LinkedIn / FB / IG)
with pure PIL — stock, deliveries and clean books, one back office.

Rules: NO printed prices (Mila/Kargo have no tiers yet — quote-via-Johnny,
same rule as the front office tandem total). Every CTA funnels to
@johnny_outbot + agents.rmqueonlinebusiness.com/backoffice.
Reuses every helper from render_pil.py (same design system, same font quirks).
Kargo = identity blue (96,165,250); Mila = identity green (74,222,128).

Run: ~/RM-Que-AI-AutoBot/.venv/bin/python render_pil_backoffice.py
Out: backoffice_linkedin_1200x627.png / backoffice_facebook_1200x630.png /
     backoffice_instagram_1080x1350.png (all @2x)
"""
import os
import shutil

from PIL import Image, ImageDraw

import render_pil as rp

HERE = os.path.dirname(os.path.abspath(__file__))

BLUE = (96, 165, 250)      # Kargo identity (site ring #60a5fa)
BLUE_RAW = (59, 130, 246)
ICE = (190, 235, 255)     # gradient top for Kargo word
GREENL = (74, 222, 128)   # Mila identity (site ring #4ade80)
GREENL_RAW = (34, 197, 94)
MINT = (180, 255, 210)    # gradient top for Mila word


def grad_text(im, x_css, y_css, text, fsize, top, bottom):
    """Vertical-gradient filled headline word (anna grad_text pattern)."""
    f = rp.F(fsize, "bold")
    tw = int(f.getlength(text))
    th = int(f.size * 1.35)
    x, y = rp.W(x_css), rp.W(y_css)
    grad = Image.new("RGB", (max(1, tw), max(1, th)))
    gp = grad.load()
    for j in range(max(1, th)):
        t = j / max(1, th - 1)
        col = tuple(int(a + (b - a) * t) for a, b in zip(top, bottom))
        for i in range(max(1, tw)):
            gp[i, j] = col
    mask = Image.new("L", grad.size, 0)
    ImageDraw.Draw(mask).text((0, 0), text, font=f, fill=255)
    im.paste(grad, (x, y), mask)


AGENT_AVATARS = {"kargo": BLUE, "mila": GREENL}
_AV_CACHE = {}


def avatar_dot(im, x, y, d, ring):
    """Official family avatar (circular) + glowing ring, at css (x, y), d px."""
    avp = os.path.join(os.path.dirname(HERE), "public", "agent-avatar.png")
    if not os.path.exists(avp):
        return
    if d not in _AV_CACHE:
        av = Image.open(avp).convert("RGBA")
        s = rp.W(d)
        av = av.resize((s, s), Image.LANCZOS)
        mask = Image.new("L", (s, s), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, s - 1, s - 1], fill=255)
        _AV_CACHE[d] = (av, mask)
    av, mask = _AV_CACHE[d]
    circ = Image.new("RGBA", (rp.W(d), rp.W(d)), (0, 0, 0, 0))
    circ.paste(av, (0, 0), mask)
    im.alpha_composite(circ, (rp.W(x), rp.W(y)))
    ringl = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ringl).ellipse(
        [rp.W(x) - 2, rp.W(y) - 2, rp.W(x + d) + 2, rp.W(y + d) + 2],
        outline=ring + (255,), width=3)
    im.alpha_composite(ringl.filter(__import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(2)))


def agent_chip(im, x, y, w, h, name, role, ring):
    """Agent card wearing the official family avatar with a colored ring."""
    rp.rrect(im, [rp.W(x), rp.W(y), rp.W(x + w), rp.W(y + h)], radius=rp.W(18),
             fill=(15, 23, 34, 214), outline=ring + (200,), width=2)
    avp = os.path.join(os.path.dirname(HERE), "public", "agent-avatar.png")
    if os.path.exists(avp):
        av = Image.open(avp).convert("RGBA")
        av.thumbnail((rp.W(44), rp.W(44)), Image.LANCZOS)
        im.alpha_composite(av, (rp.W(x + 20), rp.W(y + 20)))
        ringl = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(ringl).ellipse(
            [rp.W(x + 17), rp.W(y + 17), rp.W(x + 67), rp.W(y + 67)],
            outline=ring + (255,), width=3)
        im.alpha_composite(ringl.filter(__import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(2)))
    f1, f2 = rp.F(19, "bold"), rp.F(13)
    d = ImageDraw.Draw(im)
    d.text((rp.W(x + w - 20), rp.W(y + 18)), name, font=f1, fill=ring, anchor="ra")
    rp.draw_wrapped(im, x + 88, y + 44, [(role, f2, rp.MUTED)], w - 108, 17)


def steps_column(im, fx, fw, fy, steps):
    step_h, pad = 88, 26
    card_h = pad * 2 + step_h * len(steps)
    rp.rrect(im, [rp.W(fx), rp.W(fy), rp.W(fx + fw), rp.W(fy + card_h)], radius=rp.W(18),
             fill=(15, 23, 34, 214), outline=rp.LINE + (255,), width=2)
    ttf, tsf = rp.F(19, "bold"), rp.F(15)
    for i, step in enumerate(steps):
        emo, tint, title, sub = step[0], step[1], step[2], step[3]
        agent = step[4] if len(step) > 4 else None
        iy = fy + pad + i * step_h
        ix = fx + pad
        rp.icon_tile(im, ix, iy, 46, emo, tint, tint)
        ax = ix + 46 + 12
        if agent:
            avatar_dot(im, ax, iy + 3, 40, AGENT_AVATARS[agent])
        cx = ax + 40 + 12
        ImageDraw.Draw(im).text((rp.W(cx), rp.W(iy + 2)), title, font=ttf, fill=rp.WHITE)
        rp.draw_wrapped(im, cx, iy + 30, [(sub, tsf, rp.MUTED)], fx + fw - pad - cx, 18)
        if i < len(steps) - 1:
            lyy, gh = iy + 46, step_h - 46
            grad = Image.new("RGB", (1, rp.W(gh)))
            for j in range(rp.W(gh)):
                t = j / max(1, rp.W(gh) - 1)
                gp = tuple(int(a + (b - a) * t) for a, b in zip(BLUE_RAW, GREENL_RAW))
                grad.putpixel((0, j), gp)
            im.paste(grad, (rp.W(ix + 22), rp.W(lyy + 6)))


# ─────────────────────────── LINKEDIN 1200×627 ───────────────────────────
def linkedin():
    im = rp.canvas(1200, 627)
    rp.pill_row(im, 44, 46, [("dot",), ("t", "LIVE TODAY ·"), ("flag",), ("t", "PH-BUILT · BACK OFFICE")])
    fh = rp.F(54, "bold")
    rp.glow_text(im, 44, 112, "Kargo counts it.", fh, (255, 255, 255), BLUE_RAW, blur=rp.W(6))
    grad_text(im, 44, 184, "Mila books it.", 54, MINT, GREENL_RAW)
    sf, sb = rp.F(21), rp.F(21, "bold")
    rp.draw_wrapped(im, 44, 272, [
        ("Sales without cost is a guess. ", sb, rp.GOLD),
        ("The Back Office Tandem closes the loop: Kargo tracks stock, purchases "
         "and deliveries — ", sf, rp.SUB),
        ("Mila turns it all into clean books. ", sb, GREENL),
        ("Delivered-not-billed and paid-not-delivered get flagged ", sf, rp.SUB),
        ("before they become losses.", sb, rp.SUB),
    ], 560, 30.5)
    rp.chip_row(im, 44, 452, [
        [("check",), ("b", "0"), ("t", " lost receipts")],
        [("check",), ("t", "Real profit, weekly")],
        [("check",), ("t", "Records-ready")],
    ], max_x=640)
    steps_column(im, 690, 460, 100, [
        ("\U0001F4E6", BLUE_RAW, "Kargo logs the move", "Stock in/out, purchases, deliveries — the moment it happens", "kargo"),
        ("\U0001F4C8", GREENL_RAW, "Mila books it", "Income meets cost of goods — profit is real, not a guess", "mila"),
        ("\U0001F6A8", rp.VIOLET_RAW, "Mismatches flagged", "Low stock, unbilled deliveries, missing receipts — caught early", "mila"),
        ("\U0001F451", rp.GOLD, "You stay on top", "One weekly Taglish summary on your phone, records-ready", None),
    ])
    rp.bottom_bar(im, 72, "Chat @johnny_outbot for your quote", "💬", price_text="")
    im.save(os.path.join(HERE, "backoffice_linkedin_1200x627.png"))
    print("wrote backoffice_linkedin_1200x627.png")


# ─────────────────────────── FACEBOOK 1200×630 ───────────────────────────
def facebook():
    im = rp.canvas(1200, 630)
    rp.pill_row(im, 52, 48, [("dot",), ("flag",), ("t", "PARA SA NEGOSYO MO")])
    fh = rp.F(60, "bold")
    rp.glow_text(im, 52, 104, "Kargo ang stock.", fh, (255, 255, 255), BLUE_RAW)
    grad_text(im, 52, 182, "Mila ang books.", 60, MINT, GREENL_RAW)
    sf, sb = rp.F(23), rp.F(23, "bold")
    rp.draw_wrapped(im, 52, 290, [
        ("Benta mo lang, ", sb, rp.GOLD),
        ("huwag guessing. ", sf, rp.SUB),
        ("Ang Back Office Tandem — ", sb, rp.WHITE),
        ("Kargo, binabantayan ang stock, purchases at deliveries; Mila, "
         "ina-update ang books mo, araw-araw. ", sf, rp.SUB),
        ("Totoo ang profit mo. ", sb, GREENL),
        ("Hindi lang hulaan.", sf, rp.SUB),
    ], 940, 34.5)
    rp.chip_row(im, 52, 452, [
        [("check",), ("t", "Walang nawawalang receipts")],
        [("check",), ("t", "Low-stock heads-up")],
        [("check",), ("t", "Tax-time ready")],
    ], max_x=1148)
    rp.bottom_bar(im, 72, "Para sa quote: @johnny_outbot", "💬", price_text="")
    im.save(os.path.join(HERE, "backoffice_facebook_1200x630.png"))
    print("wrote backoffice_facebook_1200x630.png")


# ─────────────────────────── INSTAGRAM 1080×1350 ─────────────────────────
def instagram():
    im = rp.canvas(1080, 1350)
    d = ImageDraw.Draw(im)
    hf = rp.F(17, "bold")
    label = "THE BACK OFFICE TANDEM"
    lw = int(rp.tracked_w(label, hf, rp.W(1.5)))
    avp = os.path.join(os.path.dirname(HERE), "public", "agent-avatar.png")
    avsz = rp.W(58)
    hgap = rp.W(14)
    gx = (rp.W(1080) - (avsz + hgap + lw)) // 2
    ay0 = rp.W(64)
    if os.path.exists(avp):
        av = Image.open(avp).convert("RGBA")
        av = av.resize((avsz, avsz), Image.LANCZOS)
        mask = Image.new("L", av.size, 0)
        ImageDraw.Draw(mask).ellipse([0, 0, av.width - 1, av.height - 1], fill=255)
        circle = Image.new("RGBA", av.size, (0, 0, 0, 0))
        circle.paste(av, (0, 0), mask)
        im.alpha_composite(circle, (gx, ay0))
    rp.draw_tracked(im, (gx + avsz + hgap) / rp.S, (ay0 + avsz // 2 - hf.size / 2) / rp.S,
                    label, hf, rp.MUTED, rp.W(1.5))
    rp.pill_row(im, (1080 - 560) / 2, 158,
                [("dot",), ("t", "LIVE TODAY ·"), ("flag",), ("t", "PH-BUILT")])
    hh = rp.F(84, "bold")
    t1 = "Your books"
    rp.glow_text(im, int((1080 - hh.getlength(t1) / rp.S) / 2), 218, t1, hh, (255, 255, 255), BLUE_RAW)
    t2 = "balance themselves."
    grad_text(im, int((1080 - hh.getlength(t2) / rp.S) / 2), 310, t2, 84, MINT, GREENL_RAW)
    tg = rp.F(26, "bold")
    tag = "Kargo ang stock. Mila ang books."
    d.text((rp.W(540), rp.W(424)), tag, font=tg, fill=rp.GOLD, anchor="mm")

    # two agent chips side by side
    agent_chip(im, 76, 470, 420, 96, "KARGO", "binabantayan ang stock, purchases at deliveries", BLUE)
    agent_chip(im, 540, 470, 464, 96, "MILA", "nag-uupdate ng books, naka-flag ang mismatches", GREENL)

    advs = [
        ("\U0001F6A8", rp.VIOLET_RAW, "Mismatches, naka-flag agad",
         "Na-deliver pero hindi nabilang? Bayad na pero hindi na-deliver? Na-catch agad bago maging loss", "mila"),
        ("\U0001F451", rp.GOLD, "Ikaw, nakaka-decide na lang",
         "Isang Taglish summary bawat linggo — sold, cost, left, earned", None),
        ("\U0001F4C4", BLUE_RAW, "Records-ready, laging handa",
         "Tax time o loan time, malinis ang books mo — walang shoebox ng receipts", "mila"),
    ]
    for i, adv in enumerate(advs):
        emo, tint, title, sub = adv[0], adv[1], adv[2], adv[3]
        agent = adv[4] if len(adv) > 4 else None
        iy = 610 + i * 118
        rp.icon_tile(im, 54, iy, 54, emo, tint, tint)
        ax = 54 + 54 + 12
        if agent:
            avatar_dot(im, ax, iy + 5, 44, AGENT_AVATARS[agent])
        cx = ax + 44 + 14
        d.text((rp.W(cx), rp.W(iy)), title, font=rp.F(22, "bold"), fill=rp.WHITE)
        rp.draw_wrapped(im, cx, iy + 34, [(sub, rp.F(17), rp.MUTED)], 1080 - cx - 54, 24)

    rp.gold_pill(im, 540, 1016, "HIRE THE TANDEM — @johnny_outbot", fsize=19, h=54,
                 emoji="💬", align_center_w=960)
    d.text((rp.W(540), rp.W(1096)), "Back Office Tandem — para sa quote",
           font=rp.F(22, "bold"), fill=rp.GOLD, anchor="mm")
    d.text((rp.W(540), rp.W(1128)), "agents.rmqueonlinebusiness.com/backoffice",
           font=rp.F(16), fill=rp.MUTED, anchor="mm")
    d.text((rp.W(540), rp.W(1244)), "RM QUE AI AUTOBOTS · LILOAN, CEBU",
           font=rp.F(13), fill=rp.MUTED, anchor="mm")
    im.save(os.path.join(HERE, "backoffice_instagram_1080x1350.png"))
    print("wrote backoffice_instagram_1080x1350.png")


if __name__ == "__main__":
    instagram()
    facebook()
    linkedin()
    desk = os.path.expanduser("~/Desktop/BackOffice-Creatives")
    os.makedirs(desk, exist_ok=True)
    for f in ("backoffice_instagram_1080x1350.png", "backoffice_facebook_1200x630.png",
              "backoffice_linkedin_1200x627.png"):
        shutil.copy2(os.path.join(HERE, f), os.path.join(desk, f))
    print("copied to", desk)
