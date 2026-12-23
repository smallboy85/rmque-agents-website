#!/usr/bin/env python
"""Render the FAMILY — ALMOST COMPLETE creatives (LinkedIn / FB / IG) with pure PIL.

Theme (Director 2026-12-21, after Mila joined the shelf): "almost complete" —
celebrate the growing family. Every agent wears his/her identity color.
No prices. CTA funnels to Johnny @johnny_outbot + agents.rmqueonlinebusiness.com.
Reuses every helper from render_pil.py + render_pil_teaser.py.

Run: ~/RM-Que-AI-AutoBot/.venv/bin/python render_pil_family.py
Out: family_linkedin_1200x627.png / family_facebook_1200x630.png /
     family_instagram_1080x1350.png (all @2x) + copies to ~/Desktop/Family-Creatives/
"""
import os
import shutil
from PIL import ImageDraw

import render_pil as rp
import render_pil_teaser as rt

HERE = os.path.dirname(os.path.abspath(__file__))

ORANGE = (251, 146, 60)        # Kargo
ORANGE_L = (253, 186, 116)
ICE_TOP = (255, 255, 255)
ICE_BOT = (152, 196, 240)
MILA = (255, 209, 102)         # Mila gold
EMERALD = (110, 231, 183)      # Anna
EMERALD_RAW = (34, 197, 94)
GOLDR = (255, 179, 71)         # Rico solar amber

# The family, shelf order — (name, role, ring color)
FAMILY = [
    ("SOFIA", "Receptionist", rt.PINK),
    ("JOHNNY", "Sales", rp.GOLD),
    ("RICO", "Solar Shop", GOLDR),
    ("ANNA", "Seller Copilot", EMERALD),
    ("TALA", "Content", rp.VIOLET),
    ("LEO", "Video", rp.CYAN),
    ("MILA", "Bookkeeper", MILA),
    ("KARGO", "Logistics", ORANGE),
    ("QUEBOT", "IT Agent", rp.WHITE),
]


def name_row(im, x, y, name, role, ring):
    """Compact 'dot + NAME + role' row in the agent's identity color."""
    d = ImageDraw.Draw(im)
    d.ellipse([rp.W(x), rp.W(y + 7), rp.W(x + 10), rp.W(y + 17)], fill=ring)
    nf, rf = rp.F(18, "bold"), rp.F(16)
    d.text((rp.W(x + 20), rp.W(y)), name, font=nf, fill=ring)
    d.text((rp.W(x + 20 + nf.getlength(name) / rp.S + 8), rp.W(y + 2)), role, font=rf, fill=rp.MUTED)


def family_list(im, x0, y0, col_w, row_h):
    """Two compact name columns (5 + 4) instead of big cards."""
    cols = [FAMILY[:5], FAMILY[5:]]
    for ci, col in enumerate(cols):
        cx0 = x0 + ci * col_w
        for ri, (name, role, ring) in enumerate(col):
            name_row(im, cx0, y0 + ri * row_h, name, role, ring)
def family_grid(im, x0, y0, card_w, card_h, gap, per_row):
    """Rows of mini agent cards: avatar tile + name + role, ring = identity color."""
    for i, (name, role, ring) in enumerate(FAMILY):
        r, c = divmod(i, per_row)
        x, y = x0 + c * (card_w + gap), y0 + r * (card_h + gap)
        rt.agent_card(im, x, y, card_w, card_h, ring, name, role)


# ─────────────────────────── INSTAGRAM 1080×1350 ───────────────────────────

def instagram():
    im = rp.canvas(1080, 1350, clear=[
        (200, 40, 880, 112), (300, 134, 780, 186), (60, 192, 1020, 520),
        (80, 560, 1000, 940), (100, 980, 980, 1066), (250, 1162, 830, 1198),
        (180, 1232, 900, 1264),
    ])
    d = ImageDraw.Draw(im)
    # header avatar + label, centered
    hf = rp.F(17, "bold")
    label = "RM QUE · AI AUTOBOTS"
    lw = rp.tracked_w(label, hf, rp.W(1.5))
    avsz, hgap = rp.W(54), rp.W(14)
    gx = (rp.W(1080) - (avsz + hgap + lw)) // 2
    ay0 = rp.W(44)
    rt.avatar_circle(im, gx / rp.S + avsz / rp.S / 2, ay0 / rp.S + avsz / rp.S / 2,
                     avsz / rp.S, rp.CYAN)
    rp.draw_tracked(im, (gx + avsz + hgap) / rp.S, (ay0 + avsz // 2 - hf.size / 2) / rp.S,
                    label, hf, rp.MUTED, rp.W(1.5))

    pill_parts = [("t", "THE FAMILY · "), ("b", "ALMOST COMPLETE"), ("flag",)]
    _, ptw = rp.measure_pill(pill_parts, fsize=15, pad=18)
    rp.pill_row(im, (1080 - ptw / rp.S) / 2, 138, pill_parts)

    # stacked hook — COMPLETE. in gold gradient (the apple-of-eye word)
    hh = rp.F(92, "bold")
    rt.grad_text(im, (1080 - hh.getlength("The AI team is") / rp.S) / 2, 200,
                 "The AI team is", hh, ICE_TOP, ICE_BOT, glow=rp.CYAN_RAW, blur=rp.W(8))
    h3 = rp.F(104, "bold")
    rt.grad_text(im, (1080 - h3.getlength("ALMOST COMPLETE.") / rp.S) / 2, 300,
                 "ALMOST COMPLETE.", h3, (255, 244, 214), rp.GOLD2,
                 glow=rp.GOLD, blur=rp.W(9))

    # sub — the pitch
    reg, bold = rp.F(25), rp.F(25, "bold")
    rp.draw_wrapped(im, 120, 452, [
        ("Sofia answers the calls, ", reg, rp.SUB),
        ("Johnny closes the deals", bold, rt.PINK_LIGHT),
        (", Anna fixes the listings, Mila keeps the books, Kargo guards the stock — ", reg, rp.SUB),
        ("isang pamilya ng AI workers, gawang PH.", bold, rp.GOLD),
    ], 840, 34)

    # family grid — 9 agent cards, 3×3
    family_grid(im, 120, 610, 264, 84, 24, 3)

    # punchline + share-bait
    d.text((rp.W(540), rp.W(968)), "Isang negosyo. Siyam na AI workers. Di natutulog.",
           font=rp.F(24, "bold"), fill=rp.GOLD, anchor="ma")
    rt.center_text_plus_emoji(im, 1032, "I-share mo sa negosyanteng isang tao lang ang staff",
                              rp.F(19), rp.SUB, "📲", 21, 1080)

    # CTA + site + footer
    rp.gold_pill(im, 0, 1078, "MEET THE FAMILY — @JOHNNY_OUTBOT", fsize=24, h=60, pad=40,
                 emoji="💬", align_center_w=1080)
    d.text((rp.W(540), rp.W(1170)), "AGENTS FOR EVERY JOB · MANAGED BY RM QUE",
           font=rp.F(19, "bold"), fill=rp.CYAN, anchor="mm")
    d.text((rp.W(540), rp.W(1202)), "agents.rmqueonlinebusiness.com",
           font=rp.F(19, "bold"), fill=rp.MUTED, anchor="mm")
    ff = rp.F(15, "bold")
    flabel = "RM QUE · AI AUTOBOTS · BUILT IN THE PH"
    rp.draw_tracked(im, (1080 - rp.tracked_w(flabel, ff, rp.W(2)) / rp.S) / 2, 1248,
                    flabel, ff, rp.MUTED, rp.W(2))

    out = os.path.join(HERE, "family_instagram_1080x1350.png")
    im.convert("RGB").save(out)
    print("OK", out, im.size)


# ─────────────────────────── FACEBOOK 1200×630 ───────────────────────────

def facebook():
    im = rp.canvas(1200, 630, clear=[
        (36, 84, 760, 500), (780, 96, 1170, 470), (0, 558, 1200, 630),
    ])
    d = ImageDraw.Draw(im)
    rp.pill_row(im, 52, 46, [("dot",), ("flag",), ("t", "PARA SA NEGOSYO MO")])
    fh = rp.F(58, "bold")
    rt.grad_text(im, 52, 104, "The AI team is", fh, ICE_TOP, ICE_BOT)
    rt.grad_text(im, 52, 178, "ALMOST", fh, (255, 244, 214), rp.GOLD2,
                 glow=rp.GOLD, blur=rp.W(6))
    rt.grad_text(im, 52 + fh.getlength("ALMOST ") / rp.S, 178, "COMPLETE.", fh,
                 (255, 244, 214), rp.GOLD2, glow=rp.GOLD, blur=rp.W(6))
    reg, bold = rp.F(21), rp.F(21, "bold")
    rp.draw_wrapped(im, 52, 282, [
        ("Si ", reg, rp.SUB), ("Sofia", bold, rt.PINK_LIGHT),
        (" sa tawag, ", reg, rp.SUB), ("Johnny", bold, rp.GOLD),
        (" sa benta, ", reg, rp.SUB), ("Anna", bold, EMERALD),
        (" sa listings, ", reg, rp.SUB), ("Mila", bold, MILA),
        (" sa books, ", reg, rp.SUB), ("Kargo", bold, ORANGE_L),
        (" sa stock — ", reg, rp.SUB),
        ("at di pa tapos ang pamilya.", bold, rp.GOLD),
    ], 620, 30)
    # right: compact name list (fits, never cut) — two columns
    family_list(im, 724, 132, 226, 50)
    d.text((rp.W(830), rp.W(452)), "9 AI workers · 1 family",
           font=rp.F(16, "bold"), fill=rp.CYAN, anchor="mm")
    rp.bottom_bar(im, 72, "Chat @johnny_outbot", "💬", price_text="9 AI agents · one family")
    out = os.path.join(HERE, "family_facebook_1200x630.png")
    im.convert("RGB").save(out)
    print("OK", out, im.size)


# ─────────────────────────── LINKEDIN 1200×627 ───────────────────────────

def linkedin():
    im = rp.canvas(1200, 627, clear=[
        (36, 88, 700, 352), (36, 356, 748, 420), (764, 96, 1164, 456),
        (0, 512, 1200, 627),
    ])
    d = ImageDraw.Draw(im)
    rp.pill_row(im, 44, 44, [("dot",), ("t", "THE FAMILY IS GROWING ·"), ("flag",)])
    fh = rp.F(54, "bold")
    rt.grad_text(im, 44, 104, "Nine AI workers.", fh, ICE_TOP, ICE_BOT,
                 glow=rp.CYAN_RAW, blur=rp.W(6))
    rt.grad_text(im, 44, 164, "Almost complete.", fh, (255, 244, 214), rp.GOLD2,
                 glow=rp.GOLD)
    reg, bold = rp.F(20), rp.F(20, "bold")
    rp.draw_wrapped(im, 44, 248, [
        ("Receptionist, salesman, seller copilot, content, video, bookkeeper, ", reg, rp.SUB),
        ("logistics and IT — one AI family for a PH business", bold, rp.GOLD),
        (", each with a job, a memory, and a clear handoff to a human.", reg, rp.SUB),
    ], 600, 29)
    rows = [
        (rt.PINK, "Sofia", "answers every call, 24/7"),
        (rp.GOLD, "Johnny", "works every lead to a close"),
        (EMERALD, "Anna", "grades listings, drafts replies"),
        (ORANGE, "Kargo", "guards the warehouse stock"),
    ]
    cx, cw, rh, ry = 776, 380, 78, 104
    for ring, name, sub in rows:
        rt.agent_card(im, cx, ry, cw, rh, ring, name, sub)
        ry += rh + 14
    d.text((rp.W(44), rp.W(388)), "+ content, video, bookkeeping and IT agents on the same shelf.",
           font=rp.F(18, "bold"), fill=rp.CYAN)
    rp.bottom_bar(im, 72, "@johnny_outbot", "💬", price_text="agents.rmqueonlinebusiness.com")
    out = os.path.join(HERE, "family_linkedin_1200x627.png")
    im.convert("RGB").save(out)
    print("OK", out, im.size)


if __name__ == "__main__":
    instagram()
    facebook()
    linkedin()
    desk = os.path.expanduser("~/Desktop/Family-Creatives")
    os.makedirs(desk, exist_ok=True)
    for f in ("family_instagram_1080x1350.png", "family_facebook_1200x630.png",
              "family_linkedin_1200x627.png"):
        shutil.copy2(os.path.join(HERE, f), os.path.join(desk, f))
    print("copied to", desk)
