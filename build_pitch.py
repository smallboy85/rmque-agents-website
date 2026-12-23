#!/usr/bin/env python
"""build_pitch.py — Anna: The Seller Copilot, an 11-slide pitch deck (A4 landscape PDF).

Reuses the lead-magnet ebook pipeline (pure PIL design + dependency-free
JPEG→PDF writer, run under the hub venv) but rendered in LANDSCAPE for
presenting. Guardrails baked into the copy: printed tiers only
(SOLO Php 1,500 / GROWTH Php 3,500 / CUSTOM quote, 12-mo Php 15,000/yr),
no invented sales percentages, no fake testimonials, approval-gated
positioning ("Anna never sends without your OK").

Run:  ~/RM-Que-AI-AutoBot/.venv/bin/python ~/rmque-agents-website/build_pitch.py
Out:  ~/rmque-agents-website/public/anna-pitch-deck.pdf
      + copy to ~/Desktop/Anna-Pitch-Deck.pdf
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.expanduser("~/rmque-lead-magnet"))
import build_ebook as eb  # noqa: E402  (pure helpers, no side effects)

# ── flip to A4 LANDSCAPE for presenting ─────────────────────────────────────
eb.PAGE_W, eb.PAGE_H = 841.89, 595.28
eb.RW, eb.RH = 1754, 1240
eb.CW = eb.RW - 2 * eb.MX  # recompute for the new width

RW, RH, MX, CW = eb.RW, eb.RH, eb.MX, eb.CW
F = eb.F
WHITE, SUB, MUTED = eb.WHITE, eb.SUB, eb.MUTED
CYAN, GOLD, GREEN, PINK = eb.CYAN, eb.GOLD, eb.GREEN, eb.PINK
GREEN_RAW = (34, 197, 94)
LINE, PANEL = eb.LINE, eb.PANEL
HERE = os.path.dirname(os.path.abspath(__file__))
AVATAR = os.path.join(HERE, "agent-avatar.png")
OUT_PDF = os.path.join(HERE, "public", "anna-pitch-deck.pdf")
DESK = os.path.expanduser("~/Desktop/Anna-Pitch-Deck.pdf")

DECK_TAG = "ANNA · SELLER COPILOT"


def deck_page(tag):
    im = eb.new_page()
    d = eb.ImageDraw.Draw(im)
    d.text((MX, 78), "RM QUE  ·  AI AUTOBOTS", font=F(20, "medium"), fill=MUTED)
    tf = F(18, "bold")
    tw = d.textlength(tag, font=tf)
    d.rounded_rectangle([RW - MX - int(tw) - 40, 64, RW - MX, 96],
                        radius=16, outline=LINE, width=2)
    d.text((RW - MX - int(tw) - 22, 68), tag, font=tf, fill=GREEN)
    d.line([MX, 132, RW - MX, 132], fill=LINE, width=2)
    return im, d


def deck_footer(im, d, pageno, total):
    d.line([MX, RH - 92, RW - MX, RH - 92], fill=LINE, width=2)
    d.text((MX, RH - 70), "Anna — The Seller Copilot  ·  agents.rmqueonlinebusiness.com/anna",
           font=F(16), fill=MUTED)

    d.text((RW - MX - d.textlength(f"{pageno} / {total}", font=F(16, "medium")), RH - 70),
           f"{pageno} / {total}", font=F(16, "medium"), fill=MUTED)
    return im


def chip(d, x, y, text, color, filled=False):
    f = F(20, "bold")
    w = int(d.textlength(text, font=f))
    d.rounded_rectangle([x, y, x + w + 44, y + 52], radius=26,
                        fill=(color if filled else (15, 23, 34, 235)),
                        outline=None if filled else LINE, width=2)
    d.text((x + 22, y + 13), text, font=f, fill=(8, 16, 32) if filled else color)
    return x + w + 44 + 18


def hand_arrow(d, x, y, length, color, head=12):
    d.line([x, y, x + length, y], fill=color, width=4)
    d.polygon([(x + length, y), (x + length - head, y - head // 2),
               (x + length - head, y + head // 2)], fill=color)


# ── SLIDE 1 · cover ──────────────────────────────────────────────────────────
def s_cover(total):
    im, d = deck_page(DECK_TAG)
    eb.avatar_tile(im, RW - MX - 400, 210, 400, GREEN)
    d = eb.ImageDraw.Draw(im)
    x = MX
    d.text((x, 230), "ANNA", font=F(150, "bold"), fill=WHITE)
    eb.accent_rule(d, x, 424, 340, color=GREEN)
    d.text((x, 466), "The Seller Copilot", font=F(62, "bold"), fill=GREEN)
    y = eb.para(d, x, 576, "Your listings fixed. Your buyers answered. Your follow-ups kept.",
                size=34, color=SUB, lead=48, maxw=1000)
    eb.para(d, x, y + 6, "One AI teammate for your online shop — and you approve every word it sends.",
            size=26, color=MUTED, lead=38, maxw=1000)

    cx = MX
    cx = chip(d, cx, 900, "LISTING DOCTOR 0–100", GREEN)
    cx = chip(d, cx, 900, "REPLIES IN YOUR TONE", CYAN)
    cx = chip(d, cx, 900, "YOU APPROVE EVERYTHING", GOLD)
    deck_footer(im, d, 1, total)
    return im


# ── SLIDE 2 · the problem ────────────────────────────────────────────────────
def s_problem(total):
    im, d = deck_page("THE PROBLEM")
    eb.heading(d, MX, 190, "Running an online shop alone is a race you lose quietly", size=48)
    y = 320
    y = eb.bullet(d, MX, y, "Buyers message at midnight — and buy where they get an answer first",
                  "Every hour a question waits, the sale quietly walks to another shop.", CYAN, w=CW)
    y = eb.bullet(d, MX, y, "Weak listings stay invisible",
                  "Missing details, messy titles, and vague photos make careful buyers scroll past.", GOLD, w=CW)
    y = eb.bullet(d, MX, y, "One risky claim can get a listing removed",
                  "\"100% guaranteed\", \"cure\", \"original/authentic\" wording — marketplaces flag and delist it.", PINK, w=CW)
    y = eb.bullet(d, MX, y, "Interested buyers go cold without follow-up",
                  "The chat that stalled on Tuesday is forgotten by Friday — the money was still there.", GREEN, w=CW)
    d = eb.ImageDraw.Draw(im)
    eb.para(d, MX, y + 26, "A VA helps — but a VA also costs, trains, and takes over. Anna is the part of that job a machine truly does well.",
            size=24, color=MUTED, lead=34, maxw=CW)
    deck_footer(im, d, 2, total)
    return im


# ── SLIDE 3 · meet anna ──────────────────────────────────────────────────────
def s_meet(total):
    im, d = deck_page("MEET ANNA")
    eb.avatar_tile(im, RW - MX - 320, 180, 320, GREEN)
    d = eb.ImageDraw.Draw(im)
    eb.heading(d, MX, 190, "Meet Anna — she runs the seller's side of the shop", size=48)
    y = 320
    y = eb.bullet(d, MX, y, "Listing doctor — scores any listing 0–100, with the exact fixes",
                  "Transparent score, honest checks, fixes ranked from first to last.", GREEN, w=1080)
    y = eb.bullet(d, MX, y, "Buyer replies — drafted in your tone, in plain text",
                  "Price questions, stock checks, complaints — drafted for your OK, never sent on its own.", CYAN, w=1080)
    y = eb.bullet(d, MX, y, "Catches risky claims before they cost you",
                  "Regulated wording (medical, financial, authenticity) is flagged — blocked claims can't be approved.", PINK, w=1080)
    y = eb.bullet(d, MX, y, "Follow-ups — interested buyers don't get forgotten",
                  "Stalled chats and money questions resurface as one-tap reminders.", GOLD, w=1080)
    d = eb.ImageDraw.Draw(im)
    eb.para(d, MX, y + 24, "Works on Shopee, Lazada, Facebook Marketplace, and TikTok Shop workflows. One dashboard, phone-friendly.",
            size=24, color=MUTED, lead=34, maxw=CW)
    deck_footer(im, d, 3, total)
    return im


# ── SLIDE 4 · a day with anna ────────────────────────────────────────────────
def s_day(total):
    im, d = deck_page("HOW A DAY GOES")
    eb.heading(d, MX, 180, "A morning with Anna", size=48)
    steps = [
        ("Paste the listing", "Anna scores it on the spot — e.g. 42/100 — and lists the fixes"),
        ("Apply the fixes", "Rewritten title, complete details, risky claim softened to safe wording"),
        ("Buyer asks a question", "Anna drafts the reply in your tone — you read it in the queue"),
        ("Tap Approve", "The approved reply goes to the buyer on WhatsApp, Messenger, or Instagram"),
        ("Follow-up resurfaces", "The buyer who went quiet gets a one-tap nudge — you press send"),
    ]
    y = 290
    for i, (label, sub) in enumerate(steps):
        h = 78
        d.rounded_rectangle([MX, y, MX + CW, y + h], radius=14,
                            fill=(15, 23, 34, 235), outline=LINE, width=2)
        d.ellipse([MX + 18, y + 24, MX + 42, y + 48], fill=GREEN)
        d.text((MX + 36, y + 27), str(i + 1), font=F(18, "bold"), fill=(8, 16, 32))
        d.text((MX + 62, y + 12), label, font=F(26, "bold"), fill=WHITE)
        d.text((MX + 62, y + 44), sub, font=F(19), fill=MUTED)
        if i < len(steps) - 1:
            # draw_arrow is a helper in build_ebook that draws a hand-drawn chevron
            eb.draw_arrow(d, MX + CW - 44, y + h + 2, 0, color=GREEN) # length 0 = just head

        y += h + 26
    deck_footer(im, d, 4, total)
    return im


# ── SLIDE 5 · the dashboard ──────────────────────────────────────────────────
def s_dashboard(total):
    im, d = deck_page("THE DECISION DASHBOARD")
    eb.heading(d, MX, 180, "Open it and know what to do next", size=48)
    eb.para(d, MX, 268, "Not a chatbot toy — a seller decision system. Five pages, each answering one question:",
            size=26, color=SUB, maxw=CW)
    cards = [
        ("TODAY", "What needs me right now?", GREEN),
        ("INBOX", "Which buyer is waiting?", CYAN),
        ("LISTINGS", "Which listing to fix?", GOLD),
        ("FOLLOW-UPS", "Who went quiet?", PINK),
        ("REPORTS", "What did Anna save me?", VIOLET := eb.VIOLET),
    ]
    gap = 26
    cwid = (CW - gap * 4) // 5
    y0 = 360
    for i, (name, q, color) in enumerate(cards):
        x = MX + i * (cwid + gap)
        d.rounded_rectangle([x, y0, x + cwid, y0 + 300], radius=20,
                            fill=(15, 23, 34, 235), outline=LINE, width=2)
        d.line([x + 10, y0 + 18, x + 10, y0 + 282], fill=color, width=6)
        d.text((x + 34, y0 + 40), name, font=F(30, "bold"), fill=color)
        yy = eb.para(d, x + 34, y0 + 110, q, size=23, color=WHITE, lead=33,
                     weight="bold", maxw=cwid - 68)
        eb.para(d, x + 34, yy + 8, "One tap — decide, approve, or move on.",
                size=17, color=MUTED, lead=25, maxw=cwid - 68)
    eb.para(d, MX, 760, "Ranked action queue: escalations first, then money questions, then the oldest wait — one decision per card.",
            size=25, color=SUB, maxw=CW)
    deck_footer(im, d, 5, total)
    return im


# ── SLIDE 6 · approval-gated trust ───────────────────────────────────────────
def s_trust(total):
    im, d = deck_page("BUILT ON TRUST")
    eb.heading(d, MX, 190, "Anna prepares. You decide. Nothing sends without your OK.", size=48)
    y = 320
    y = eb.bullet(d, MX, y, "Approval-gated by design — the core promise",
                  "Every buyer-facing reply sits in your queue until you tap Approve. There is no auto-send, ever.", GREEN, w=CW)
    y = eb.bullet(d, MX, y, "Blocked claims cannot be approved",
                  "If a draft carries a regulated claim, the approve is refused until the text is fixed — the guardrail is in the software, not in a policy PDF.", PINK, w=CW)
    y = eb.bullet(d, MX, y, "Edit before you approve",
                  "Change any wording right on the card; the edited text is what the buyer receives.", CYAN, w=CW)
    y = eb.bullet(d, MX, y, "Plain text, always readable",
                  "No markdown clutter in buyer chats — clean messages on WhatsApp, Messenger, and Instagram.", GOLD, w=CW)
    d = eb.ImageDraw.Draw(im)
    eb.para(d, MX, y + 26, "You keep the number, the account, and the relationship. Anna is staff, not a landlord.",
            size=24, color=MUTED, lead=34, maxw=CW)
    deck_footer(im, d, 6, total)
    return im


# ── SLIDE 7 · proof it's live ────────────────────────────────────────────────
def s_proof(total):
    im, d = deck_page("IT'S LIVE TODAY")
    eb.heading(d, MX, 190, "Not a roadmap — it runs now", size=48)
    y = 320
    y = eb.bullet(d, MX, y, "The audit engine is public — try it free",
                  "free.rmqueonlinebusiness.com/audit — paste any listing, get the score and fixes in seconds. Same engine Anna uses.", GREEN, w=CW)
    y = eb.bullet(d, MX, y, "Real inbox mirror on real channels",
                  "Buyer messages from WhatsApp, Messenger, and Instagram land in Anna's queue as ready-to-decide drafts.", CYAN, w=CW)
    y = eb.bullet(d, MX, y, "Open source, PH-built",
                  "MIT-licensed core, built in the Philippines for PH sellers. Your data stays on hardware you own.", GOLD, w=CW)
    y = eb.bullet(d, MX, y, "The family is already working",
                  "Sofia answers calls 24/7, Johnny works leads in Telegram — Anna joins a proven front office.", PINK, w=CW)
    d = eb.ImageDraw.Draw(im)
    eb.para(d, MX, y + 26, "Every claim on this page is a shipped feature you can click and test right now.",
            size=24, color=MUTED, lead=34, maxw=CW)
    deck_footer(im, d, 7, total)
    return im


# ── SLIDE 8 · pricing ────────────────────────────────────────────────────────
def s_pricing(total):
    im, d = deck_page("WAYS TO HIRE")
    eb.heading(d, MX, 180, "Simple monthly tiers — no lock-in", size=48)
    tiers = [
        ("SOLO", "Php 1,500/mo", "About Php 50 a day", "One shop, one seller. Listing doctor, reply drafts, follow-ups, dashboard.", GREEN),
        ("GROWTH", "Php 3,500/mo", "For busy shops", "Higher volume: more products, more channels, priority fixes and setup help.", CYAN),
        ("CUSTOM", "Quote", "Your workflow", "Multi-store teams, custom integrations, and setups beyond the tiers.", GOLD),
    ]
    gap = 40
    cwid = (CW - gap * 2) // 3
    y0, ch = 320, 560
    for i, (name, price, role, body, color) in enumerate(tiers):
        x = MX + i * (cwid + gap)
        d.rounded_rectangle([x, y0, x + cwid, y0 + ch], radius=24,
                            fill=(15, 23, 34, 235), outline=LINE, width=2)
        d.line([x + 12, y0 + 20, x + 12, y0 + ch - 20], fill=color, width=7)
        d.text((x + 44, y0 + 44), name, font=F(40, "bold"), fill=color)
        d.text((x + 44, y0 + 116), price, font=F(56, "bold"), fill=WHITE)
        d.text((x + 44, y0 + 196), role, font=F(22, "medium"), fill=MUTED)
        eb.para(d, x + 44, y0 + 260, body, size=23, color=SUB, lead=34,
                maxw=cwid - 88)
    d = eb.ImageDraw.Draw(im)
    eb.para(d, MX, 920, "12-month plan: Php 15,000/year on SOLO — two months free. Johnny quotes your exact fit in chat; the Php 1,500 floor never moves.",
            size=25, color=SUB, lead=36, maxw=CW)

    deck_footer(im, d, 8, total)
    return im


# ── SLIDE 9 · the family ─────────────────────────────────────────────────────
def s_family(total):
    im, d = deck_page("THE FAMILY")
    eb.heading(d, MX, 180, "Anna doesn't work alone — she joins a proven front office", size=46)
    trio = [
        ("SOFIA", PINK, "AI Receptionist", "Answers every call 24/7, books appointments, keeps your own number."),
        ("JOHNNY", GOLD, "AI Sales Agent", "Qualifies the lead, answers, follows up — to a yes."),
        ("ANNA", GREEN, "The Seller Copilot", "Fixes the listings, drafts the replies, keeps the buyers warm."),
    ]
    gap = 60
    cwid = (CW - gap * 2) // 3
    y0 = 300
    for i, (name, color, role, body) in enumerate(trio):
        x = MX + i * (cwid + gap)
        eb.avatar_tile(im, x + cwid // 2 - 90, y0, 180, color)
        d = eb.ImageDraw.Draw(im)
        d.text((x, y0 + 210), name, font=F(36, "bold"), fill=color)
        d.text((x, y0 + 264), role, font=F(24, "bold"), fill=WHITE)
        eb.para(d, x, y0 + 310, body, size=21, color=SUB, lead=31, maxw=cwid)
    d = eb.ImageDraw.Draw(im)
    eb.para(d, MX, 830, "The Front Office Tandem (Sofia + Johnny) wins the customer. Anna keeps the shop that serves them.",
            size=26, color=SUB, lead=38, maxw=CW, weight="bold")
    eb.para(d, MX, 890, "Hire one, or run the whole bench — same dashboard philosophy: you approve the important things.",
            size=24, color=MUTED, lead=34, maxw=CW)
    deck_footer(im, d, 9, total)
    return im


# ── SLIDE 10 · start free ────────────────────────────────────────────────────
def s_start(total):
    im, d = deck_page("START FREE")
    eb.heading(d, MX, 200, "Try Anna on your own listing — right now, free", size=48)
    eb.para(d, MX, 310, "No account, no call, no sales pitch. Paste one listing and see what a careful buyer sees.",
            size=27, color=SUB, lead=38, maxw=CW)
    y0 = 430
    d.rounded_rectangle([MX, y0, MX + CW, y0 + 200], radius=24, fill=(15, 23, 34, 235),
                        outline=GREEN, width=3)
    d.text((MX + 44, y0 + 40), "free.rmqueonlinebusiness.com/audit", font=F(46, "bold"), fill=GREEN)
    d.text((MX + 44, y0 + 120), "Score in seconds  ·  exact fixes  ·  same engine paying sellers use",
           font=F(23), fill=MUTED)

    y = 720
    y = eb.bullet(d, MX, y, "Ready to hire her?", "Chat @johnny_outbot on Telegram — he quotes, sets up, and walks you through day one.", GOLD, w=CW)
    y = eb.bullet(d, MX, y, "Prefer to read first?", "agents.rmqueonlinebusiness.com/anna — what she does, how a day goes, the tiers.", CYAN, w=CW)
    deck_footer(im, d, 10, total)
    return im


# ── SLIDE 11 · close ─────────────────────────────────────────────────────────
def s_close(total):
    im, d = deck_page("RM QUE · AI AUTOBOTS")
    eb.avatar_tile(im, RW // 2 - 110, 170, 220, GREEN)
    d = eb.ImageDraw.Draw(im)
    eb._center(d, 440, "Hire the AI agents that actually do the work.", 52, WHITE, "bold")
    eb._center(d, 530, "Sofia answers. Johnny sells. Anna runs your listings.", 32, GREEN, "bold")
    eb._center(d, 600, "You stay the boss — you approve what goes out.", 26, SUB)
    x = RW // 2 - 640
    x = chip(d, x, 720, "BUILT IN THE PH", CYAN)
    x = chip(d, x, 720, "OPEN-SOURCE MIT", GREEN)
    x = chip(d, x, 720, "YOU APPROVE EVERYTHING", GOLD)

    x = chip(d, x, 720, "YOU APPROVE EVERYTHING", GOLD)
    eb._center(d, 880, "agents.rmqueonlinebusiness.com  ·  @johnny_outbot  ·  m.me/RMQueOurBusiness",
               24, MUTED)

    deck_footer(im, d, 11, total)
    return im


def main():
    renderers = [s_cover, s_problem, s_meet, s_day, s_dashboard, s_trust,
                 s_proof, s_pricing, s_family, s_start, s_close]
    total = len(renderers)
    jpeg_dir = os.path.join(HERE, "creatives", "_pitch")
    os.makedirs(jpeg_dir, exist_ok=True)
    paths = []
    for i, fn in enumerate(renderers, 1):
        im = fn(total)
        p = os.path.join(jpeg_dir, f"p{i:02d}.jpg")
        im.convert("RGB").save(p, "JPEG", quality=86)
        paths.append(p)
    out = eb.write_jpeg_pdf(paths, OUT_PDF)
    shutil.copy(OUT_PDF, DESK)
    print(f"✅ {out}  ({total} slides, landscape)")
    print(f"   copy → {DESK}")
    try:
        from pypdf import PdfReader
        r = PdfReader(out)
        box = r.pages[0].mediabox
        print(f"   pypdf OK: {len(r.pages)} pages, {box.width}x{box.height}")
    except Exception as e:
        print("   pypdf validate skipped:", e)


if __name__ == "__main__":
    main()
