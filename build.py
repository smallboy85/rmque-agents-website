#!/usr/bin/env python3
"""Build the RM Que AI AutoBots platform marketing website — read-only, static.

Run:  python3 build.py
Writes: public/index.html plus the media assets (logo.jpg, hero.mp4,
hero-poster.jpg, agent-avatar.png).

The site is 100% static HTML/CSS — no server, no login, no JavaScript,
no forms, nothing a visitor can edit. The only things they can do are
scroll and click the chat buttons. Every call-to-action funnels to
Johnny (@johnny_outbot), the platform's own AI Sales Agent — the agents
sell the platform.
"""

import html
from pathlib import Path

# Served from its own folder so the generator script is never downloadable.
OUT = Path(__file__).resolve().parent / "public" / "index.html"

# ── contacts — every CTA funnels to Johnny, the platform's own salesman ──────
JOHNNY_URL = "https://t.me/johnny_outbot"   # AI Sales Agent — sells the platform
JOHNNY_HANDLE = "johnny_outbot"
RICO_URL = "https://t.me/ricosolaxbot"      # Solar Sales Agent — live demo
MESSENGER_URL = "https://m.me/RMQueOurBusiness"  # family Messenger door (Sofia) — PAGE username of "RM Que International Business Platform" (Director moved Sofia here 2026-12-18; NOT rmque2.0: that is his personal profile)
WHATSAPP_URL = "https://wa.me/639090801236"  # team WhatsApp — HUMAN staff replies (Director choice 2026-12-20: human door first, shop SIM 0909-080-1236; NOT a bot channel)
SITE_URL = "https://agents.rmqueonlinebusiness.com"
BRAND_NAME = "RM Que AI AutoBots"

# ── the agent family — live today ────────────────────────────────────────────
AGENTS = [
    {"emoji": "💼", "name": "Johnny", "role": "AI Sales Agent", "status": "live",
     "page": "/johnny/",
     "tagline": "The platform's own closer. He sells this platform — message him and watch an AI agent do his job on you.",
     "bullets": ["Qualifies leads and follows up until YES",
                 "Works Telegram + Messenger, 24/7 — straight quotes",
                 "Hands warm leads to a human closer"],
     "cta": ("💬 Chat with Johnny", JOHNNY_URL)},
    {"emoji": "🌞", "name": "Rico", "role": "Solar Sales Agent", "status": "live",
     "tagline": "Turns a monthly electric bill into an honest solar quote — real sizing, real payback math, no overselling.",
     "bullets": ["Sizes a full hybrid system from one bill",
                 "Computed savings and payback, in minutes",
                 "Free estimate — Taglish welcome"],
     "cta": ("💬 Chat with Rico", RICO_URL)},
    {"emoji": "📞", "name": "Sofia", "role": "AI Receptionist", "status": "live",
     "page": "/sofia/",
     "tagline": "The front desk that never closes — greets every caller and message, qualifies, books, routes to the right person.",
     "bullets": ["Voice + chat reception, day and night",
                 "Books appointments while you sleep",
                 "Never puts a customer on hold"],
     "cta": ("💬 Chat with Sofia on Messenger", MESSENGER_URL)},
    {"emoji": "🛒", "name": "Anna", "role": "The Seller Copilot", "status": "live",
     "badge": "✦ NEW — NOW HIRING",
     "price": "From ₱1,500/mo",
     "tagline": "Your online shop's copilot — she grades your listings, drafts your buyer replies, and never sends anything without your approval.",
     "bullets": ["Listing score: 42 → 96 — with the fix list to match",
                 "Drafts buyer replies while you pack orders",
                 "Catches risky claims before buyers see them"],
     "cta": ("See what Anna does", "/anna/")},
    {"emoji": "🎬", "name": "Leo", "role": "Video Agent", "status": "live",
     "tagline": "Turns a product photo and a one-line brief into scroll-stopping reels and shorts for your pages.",
     "bullets": ["Reels & shorts from a photo + one line",
                 "Captions, cuts and music handled",
                 "Batch-render a week of content"],
     "cta": ("See what Leo does", JOHNNY_URL)},
    {"emoji": "🛠️", "name": "Quebot", "role": "IT & Ops Agent", "status": "live",
     "tagline": "The agent that keeps the agents alive — watches every service, restarts the wobbling ones, files the morning report.",
     "bullets": ["Monitors servers and bots, 24/7",
                 "Morning-check report before you wake",
                 "Self-healing restarts when things wobble"],
     "cta": ("See what Quebot does", JOHNNY_URL)},
]

# ── coming soon — teased, never overpromised ─────────────────────────────────
COMING = [
    {"emoji": "✨", "name": "Your Agent", "role": "Custom build", "status": "custom",
     "tagline": "Have a repetitive job that eats your whole day? Commission a custom agent trained on exactly how you work.",
     "bullets": ["Built on your process and your data",
                 "Same 24/7 brain as the family",
                 "Starts with one chat with Johnny"],
     "cta": ("💬 Commission yours", JOHNNY_URL)},
]


CSS = """  /* ── self-hosted fonts (absolute paths — subpages live one dir deeper) ── */
  @font-face { font-family:"Bricolage Grotesque"; src:url("/fonts/bricolage.woff2") format("woff2");
               font-weight:500 800; font-style:normal; font-display:swap }
  @font-face { font-family:"Public Sans"; src:url("/fonts/publicsans.woff2") format("woff2");
               font-weight:400 800; font-style:normal; font-display:swap }
  @font-face { font-family:"IBM Plex Mono"; src:url("/fonts/plexmono-500.woff2") format("woff2");
               font-weight:500; font-style:normal; font-display:swap }
  @font-face { font-family:"IBM Plex Mono"; src:url("/fonts/plexmono-600.woff2") format("woff2");
               font-weight:600; font-style:normal; font-display:swap }
  /* ── Muse tokens + legacy aliases (markup references --ac/--ac2/--text/--green) ── */
  :root { --bg:#050d1f; --bg2:#08142b; --panel:#0b1a36; --panel2:#0e2147;
          --ink:#f2f6ff; --muted:#a9bce0; --faint:#7e93bd;
          --cyan:#3fd9f6; --yellow:#ffd60a; --coral:#ff7a66; --teal:#2ee6a8;
          --violet:#b79cff; --amber:#ffb454; --line:rgba(148,184,255,.18); --radius:22px;
          --ac:var(--cyan); --ac2:var(--violet); --text:var(--ink); --green:var(--teal) }
  * { box-sizing:border-box }
  html { scroll-behavior:smooth; background-color:#050d1f; color-scheme:dark }
  body { margin:0;
         background:linear-gradient(180deg,var(--bg) 0%,var(--bg2) 46%,var(--bg) 100%);
         color:var(--ink);
         font:16px/1.6 "Public Sans",system-ui,sans-serif;
         -webkit-font-smoothing:antialiased }
  /* aurora glow lives on its own fixed, GPU-composited layer and drifts via transform —
     animating background-position on <body> repainted the whole page every frame (scroll jank) */
  body::before { content:""; position:fixed; inset:-15%; z-index:-1; pointer-events:none;
         background:
           radial-gradient(900px 520px at 80% 4%, rgba(63,217,246,.16), transparent 60%),
           radial-gradient(760px 500px at 4% 40%, rgba(255,214,10,.09), transparent 60%);
         will-change:transform; animation:aurora 22s ease-in-out infinite }
  h1, h2, h3 { font-family:"Bricolage Grotesque","Public Sans",sans-serif;
               letter-spacing:-.01em; line-height:1.08 }
  /* ── motion — 100% CSS, zero JS ── */
  @keyframes aurora { 0%,100% { transform:translate3d(0,0,0) } 50% { transform:translate3d(-6%,5%,0) } }
  @keyframes float-y { 0%,100% { transform:translateY(0) } 50% { transform:translateY(-10px) } }
  @keyframes orbit { to { transform:rotate(360deg) } }
  /* pulse glows fade a pre-drawn shadow layer's opacity (composited) instead of animating box-shadow (repaint) */
  @keyframes livepulse { 0%,100% { opacity:0 } 50% { opacity:1 } }
  .pill.live::after, .pill.new::after, .vid-label i::after, .dash-bar .dot::after {
          content:""; position:absolute; inset:0; border-radius:inherit; pointer-events:none;
          box-shadow:0 0 14px 2px rgba(46,230,168,.35); opacity:0;
          animation:livepulse 2.6s ease-in-out infinite }
  .pill.new::after { animation-duration:2.4s }
  .dash-bar .dot::after { animation-duration:2.4s }
  @keyframes ticker { to { transform:translateX(-50%) } }
  @keyframes scan { 0% { transform:translateY(-12vh); opacity:0 } 10% { opacity:1 } 90% { opacity:1 } 100% { transform:translateY(112vh); opacity:0 } }
  @keyframes gridmove { to { transform:translate3d(0,44px,0) } }
  @keyframes shimmer { to { background-position:200% center } }
  .scan { position:fixed; left:0; right:0; top:0; height:90px; pointer-events:none; z-index:99;
          background:linear-gradient(to bottom, transparent, rgba(63,217,246,.05) 45%,
                     rgba(63,217,246,.15) 50%, rgba(63,217,246,.05) 55%, transparent);
          animation:scan 8s linear infinite }
  .wrap { max-width:1080px; margin:0 auto; padding:0 20px }
  a { color:var(--cyan) }
  /* nav — floating glass pill (Muse) */
  nav { position:sticky; top:10px; z-index:50; margin-top:12px; background:transparent; border:none }
  nav .wrap { display:flex; align-items:center; justify-content:space-between; gap:6px;
              background:rgba(8,20,43,.95);
              border:1px solid var(--line); border-radius:999px; padding:7px 8px 7px 18px; min-height:58px }
  .brand { display:flex; align-items:center; gap:10px; font-weight:800; letter-spacing:.02em;
           color:var(--ink); text-decoration:none; font-size:15px; white-space:nowrap;
           font-family:"Bricolage Grotesque","Public Sans",sans-serif }
  .brand b { color:var(--yellow) }
  .brand-logo { width:38px; height:38px; border-radius:12px; display:block; flex-shrink:0 }
  .nav-links { display:flex; gap:2px; align-items:center; font-size:13.5px }
  .nav-links a { color:var(--muted); text-decoration:none; font-weight:600; padding:10px 11px;
                 border-radius:999px; display:inline-flex; align-items:center }
  .nav-links a:hover { color:var(--ink); background:rgba(148,184,255,.12) }
  a:focus-visible, summary:focus-visible { outline:3px solid var(--cyan); outline-offset:2px; border-radius:6px }
  .btn { display:inline-flex; align-items:center; gap:9px; min-height:46px;
         background:linear-gradient(135deg,#ffd60a,#ffb454); color:#1a1400;
         font-weight:800; text-decoration:none; border-radius:999px; padding:11px 22px; font-size:14px;
         border:1px solid transparent; transition:transform .15s ease, background .15s ease, box-shadow .15s ease }
  .btn:hover { background:linear-gradient(135deg,#ffe14d,#ffc06b); transform:translateY(-1px);
               box-shadow:0 6px 20px rgba(255,214,10,.30) }
  .btn:active { transform:scale(.98) }
  .btn.ghost { background:rgba(148,184,255,.08); color:var(--ink); border:1px solid var(--line) }
  .btn.ghost:hover { background:rgba(148,184,255,.16); box-shadow:none }
  /* hero */
  header.hero { position:relative; z-index:0; overflow:hidden; text-align:center; padding:76px 0 64px }
  .eyebrow { font-size:12px; letter-spacing:.16em; text-transform:uppercase; color:var(--yellow);
             font-weight:800; font-family:"Bricolage Grotesque","Public Sans",sans-serif }
  header.hero h1 { font-size:clamp(30px,5.4vw,52px); line-height:1.06; margin:14px auto 16px;
                   max-width:780px; color:var(--ink); font-weight:800 }
  header.hero h1 .glow { background:linear-gradient(135deg,#3fd9f6,#b79cff,#3fd9f6); background-size:200% auto;
       -webkit-background-clip:text; background-clip:text; color:transparent; animation:shimmer 5s linear infinite }
  header.hero p { color:var(--muted); max-width:620px; margin:0 auto 30px; font-size:17px }
  .hero-btns { display:flex; gap:12px; justify-content:center; flex-wrap:wrap }
  .hero-trust { color:var(--faint); font-size:13px; margin:16px auto 0; letter-spacing:.02em }
  .hero-floor { position:absolute; left:-25%; right:-25%; bottom:-60px; height:300px; pointer-events:none;
                overflow:hidden;
                transform:perspective(420px) rotateX(62deg); transform-origin:50% 0;
                -webkit-mask-image:linear-gradient(to bottom,transparent,#000 35%,transparent 96%);
                mask-image:linear-gradient(to bottom,transparent,#000 35%,transparent 96%) }
  /* the grid slides one tile via transform inside the static mask — no per-frame repaint */
  .hero-floor::before { content:""; position:absolute; left:0; right:0; top:-44px; bottom:0;
                background-image:linear-gradient(rgba(63,217,246,.14) 1px,transparent 1px),
                                 linear-gradient(90deg,rgba(63,217,246,.14) 1px,transparent 1px);
                background-size:44px 44px;
                will-change:transform; animation:gridmove 1.6s linear infinite }
  .hero-logo { width:96px; height:96px; border-radius:24px; display:block; margin:0 auto 14px;
               box-shadow:0 0 26px rgba(63,217,246,.35), 0 0 64px rgba(183,156,255,.28) }
  .hero-logo-wrap { position:relative; width:96px; margin:0 auto 14px; animation:float-y 5s ease-in-out infinite }
  .hero-logo-wrap .hero-logo { margin:0 }
  .hero-logo-wrap .o { position:absolute; inset:-26px; border-radius:50%; border:1px dashed rgba(63,217,246,.14);
               animation:orbit 14s linear infinite }
  .hero-logo-wrap .o2 { animation-duration:22s; animation-direction:reverse; border-color:rgba(183,156,255,.14) }
  .hero-logo-wrap .o::before { content:""; position:absolute; top:0; left:50%; width:8px; height:8px;
               margin:-4px 0 0 -4px; border-radius:50%; background:var(--cyan); box-shadow:0 0 10px var(--cyan) }
  .hero-logo-wrap .o2::before { background:var(--violet); box-shadow:0 0 10px var(--violet) }
  /* the video floats free in the cosmos — no device chrome, edges feathered into space */
  .vid-label { display:inline-flex; align-items:center; gap:8px; margin:26px auto 0; padding:7px 16px;
               border:1px solid rgba(46,230,168,.45); border-radius:999px; background:rgba(46,230,168,.08);
               color:var(--teal); font-size:12.5px; font-weight:800; letter-spacing:.06em }
  .vid-label i { position:relative; width:8px; height:8px; border-radius:50%; background:var(--teal);
                 box-shadow:0 0 8px var(--teal); flex-shrink:0 }
  .vid-scene { position:relative; max-width:720px; margin:16px auto 0; padding:0 10px }
  .vid-float { position:relative; animation:vidfloat 22s ease-in-out infinite }
  .vid-float::before { content:""; position:absolute; inset:-56px -50px; z-index:-1; border-radius:50%;
                       background:radial-gradient(55% 60% at 34% 42%,rgba(63,217,246,.20),transparent 70%),
                                  radial-gradient(55% 65% at 68% 58%,rgba(183,156,255,.20),transparent 70%);
                       filter:blur(9px); animation:vidglow 10s ease-in-out infinite }
  .vid-float video { display:block; width:100%; aspect-ratio:16/9; object-fit:cover;
                     -webkit-mask-image:radial-gradient(72% 72% at 50% 50%,#000 30%,rgba(0,0,0,.4) 52%,transparent 67%);
                     mask-image:radial-gradient(72% 72% at 50% 50%,#000 30%,rgba(0,0,0,.4) 52%,transparent 67%) }
  @keyframes vidfloat { 0%,100% { transform:translate(0,0) rotate(-.5deg) }
                        22% { transform:translate(12px,-14px) rotate(.4deg) scale(1.015) }
                        47% { transform:translate(-8px,-22px) rotate(.6deg) scale(1.03) }
                        74% { transform:translate(-14px,-6px) rotate(-.3deg) scale(1.01) } }
  @keyframes vidglow { 0%,100% { opacity:.75 } 50% { opacity:1 } }
  /* shooting star — streaks across the sky behind the floating video every ~9s */
  .vid-scene::after { content:""; position:absolute; top:-30px; left:-8%; width:150px; height:2px;
                       z-index:-1; border-radius:2px; opacity:0;
                       background:linear-gradient(90deg,rgba(223,243,255,0),#dff3ff 55%,#fff 82%,rgba(255,255,255,0));
                       animation:shootstar 9s ease-in infinite }
  @keyframes shootstar { 0%,70% { opacity:0; transform:translate(0,0) rotate(13deg) }
                         75% { opacity:.95 } 84% { opacity:.35 }
                         89%,100% { opacity:0; transform:translate(700px,150px) rotate(13deg) } }
  /* second shooting star — crosses the other way on its own rhythm */
  .vid-scene::before { content:""; position:absolute; top:-58px; right:-8%; width:130px; height:2px;
                       z-index:-1; border-radius:2px; opacity:0;
                       background:linear-gradient(270deg,rgba(223,243,255,0),#dff3ff 55%,#fff 82%,rgba(255,255,255,0));
                       animation:shootstar2 13s ease-in infinite }
  @keyframes shootstar2 { 0%,30% { opacity:0; transform:translate(0,0) rotate(-12deg) }
                          35% { opacity:.85 } 44% { opacity:.3 }
                          49%,100% { opacity:0; transform:translate(-660px,110px) rotate(-12deg) } }
  /* cosmos across the whole hero — borderless, wide-masked so the universe fills the section */
  header.hero::before { content:""; position:absolute; inset:0; z-index:-1;
                        -webkit-mask-image:radial-gradient(ellipse 105% 88% at 50% 44%,#000 62%,transparent 98%);
                        mask-image:radial-gradient(ellipse 105% 88% at 50% 44%,#000 62%,transparent 98%);
                        background:
                          radial-gradient(55% 60% at 50% 45%,rgba(63,217,246,.16),transparent 72%),
                          radial-gradient(60% 70% at 14% 16%,rgba(63,217,246,.28),transparent 70%),
                          radial-gradient(65% 75% at 86% 18%,rgba(183,156,255,.30),transparent 70%),
                          radial-gradient(55% 65% at 10% 78%,rgba(183,156,255,.16),transparent 72%),
                          radial-gradient(60% 70% at 88% 74%,rgba(63,217,246,.16),transparent 72%),
                          linear-gradient(118deg,transparent 30%,rgba(160,190,255,.08) 42%,rgba(183,156,255,.13) 50%,rgba(63,217,246,.10) 57%,rgba(160,190,255,.06) 66%,transparent 78%),
                          linear-gradient(180deg,#08142b,#050d1f) }
  /* dense tiled starfield — twinkles AND drifts slowly across the hero (feather-masked, no edges) */
  header.hero::after { content:""; position:absolute; inset:0; z-index:-1;
                       -webkit-mask-image:radial-gradient(ellipse 105% 88% at 50% 44%,#000 62%,transparent 98%);
                       mask-image:radial-gradient(ellipse 105% 88% at 50% 44%,#000 62%,transparent 98%);
                       background-image:
                         radial-gradient(1.3px 1.3px at 12% 22%,rgba(255,255,255,.95),transparent 60%),
                         radial-gradient(1px 1px at 38% 68%,rgba(255,255,255,.65),transparent 60%),
                         radial-gradient(1.6px 1.6px at 64% 30%,rgba(180,225,255,.9),transparent 60%),
                         radial-gradient(1px 1px at 82% 76%,rgba(255,255,255,.6),transparent 60%),
                         radial-gradient(1.2px 1.2px at 90% 14%,rgba(210,190,255,.85),transparent 60%),
                         radial-gradient(1px 1px at 26% 88%,rgba(255,255,255,.6),transparent 60%),
                         radial-gradient(1.5px 1.5px at 52% 12%,rgba(255,255,255,.85),transparent 60%),
                         radial-gradient(1px 1px at 6% 58%,rgba(190,235,255,.7),transparent 60%),
                         radial-gradient(1px 1px at 46% 46%,rgba(255,255,255,.55),transparent 60%),
                         radial-gradient(1.1px 1.1px at 72% 60%,rgba(255,255,255,.7),transparent 60%),
                         radial-gradient(7px 7px at 20% 40%,rgba(190,225,255,.20),transparent 60%),
                         radial-gradient(8px 8px at 68% 78%,rgba(210,190,255,.18),transparent 60%),
                         radial-gradient(6px 6px at 86% 34%,rgba(255,255,255,.16),transparent 60%);
                       background-size:210px 170px;
                       will-change:opacity; animation:startwinkle 4.5s ease-in-out infinite }
  @keyframes startwinkle { 0%,100% { opacity:.55 } 50% { opacity:1 } }
  .vid-cap { font:600 15px/1.6 "Public Sans",system-ui,sans-serif; color:var(--muted);
             letter-spacing:.02em; margin:14px auto 0; text-align:center }
  .vid-cap .cap-glow { background:linear-gradient(90deg,var(--cyan),var(--violet),var(--cyan));
                       -webkit-background-clip:text; background-clip:text; color:transparent }
  /* trust strip — glass tiles */
  .strip { display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px; padding:8px 0 40px }
  .strip div { background:rgba(11,26,54,.72); border:1px solid var(--line); border-radius:18px; padding:16px 14px;
               text-align:center; font-size:13.5px; font-weight:700; color:var(--muted) }
  .strip b { font-family:"Bricolage Grotesque","Public Sans",sans-serif; color:var(--ink); display:block;
             font-size:19px; margin-bottom:2px; letter-spacing:-.01em }
  /* ticker */
  .ticker { overflow:hidden; border-bottom:1px solid var(--line); background:rgba(8,20,43,.55); padding:11px 0 }
  .ticker-track { display:flex; width:max-content; white-space:nowrap; will-change:transform;
                  animation:ticker 28s linear infinite }
  .ticker-track:hover { animation-play-state:paused }
  .ticker span { font-size:12.5px; font-weight:800; letter-spacing:.14em; text-transform:uppercase;
                 color:var(--muted); padding:0 20px }
  .ticker i { color:var(--cyan); font-style:normal }
  /* sections */
  section { padding:56px 0 }
  h2.sec { text-align:center; font-size:clamp(24px,3.4vw,34px); margin:0 0 8px; color:var(--ink); font-weight:800 }
  p.sec-sub { text-align:center; color:var(--muted); margin:0 auto 40px; max-width:600px }
  /* agent cards — glass, Muse radius */
  .p-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(290px,1fr)); gap:20px }
  .p-card { position:relative; border:1px solid var(--line); border-radius:var(--radius);
            background:linear-gradient(180deg,var(--panel2),var(--panel));
            padding:24px; display:flex; flex-direction:column;
            transition:border-color .25s, box-shadow .25s, transform .25s;
            box-shadow:0 8px 26px rgba(0,0,0,.35) }
  .p-card::before { content:""; position:absolute; inset:-1px; border-radius:var(--radius); pointer-events:none;
            background:radial-gradient(420px circle at 50% 0%, rgba(63,217,246,.10), transparent 60%);
            opacity:0; transition:opacity .25s }
  .p-card:hover { border-color:var(--cyan); transform:translateY(-4px);
            box-shadow:0 0 18px rgba(63,217,246,.25), 0 0 46px rgba(63,217,246,.12), 0 16px 40px rgba(0,0,0,.45) }
  .p-card:hover::before { opacity:1 }
  .pill { position:absolute; top:-12px; right:18px; font-size:11px; font-weight:800; padding:4px 12px; border-radius:999px }
  .pill.live { background:rgba(46,230,168,.15); border:1px solid rgba(46,230,168,.55); color:var(--teal) }
  .pill.soon { background:rgba(183,156,255,.16); border:1px solid rgba(183,156,255,.6); color:var(--violet) }
  .pill.custom { background:rgba(63,217,246,.14); border:1px solid rgba(63,217,246,.55); color:var(--cyan) }
  .pill.new { top:-12px; right:56px; background:rgba(46,230,168,.18); border:1px solid rgba(46,230,168,.65);
              color:var(--teal) }
  .p-price { font-weight:800; font-size:13px; letter-spacing:.4px; color:var(--teal); margin-top:8px;
             font-variant-numeric:tabular-nums }
  .p-head { display:flex; align-items:center; gap:12px; margin-bottom:2px }
  .p-head h3 { margin:0; font-size:20px; color:var(--ink); font-weight:800 }
  .p-avatar { width:46px; height:46px; border-radius:50%; object-fit:cover; flex-shrink:0;
              background:rgba(63,217,246,.08); border:1px solid rgba(63,217,246,.45);
              box-shadow:0 0 12px rgba(63,217,246,.18) }
  .soon-card .p-avatar { border-color:rgba(183,156,255,.5); box-shadow:0 0 12px rgba(183,156,255,.18) }
  .p-role { font-size:12px; letter-spacing:.12em; text-transform:uppercase; font-weight:800; color:var(--cyan); margin:0 0 12px }
  .p-desc { color:var(--muted); font-size:14px; margin:0 0 14px; flex:1 }
  .p-specs { list-style:none; margin:0 0 16px; padding:0; display:grid; gap:6px;
             color:var(--muted); font-size:14px }
  .p-specs li::before { content:"⚡"; margin-right:8px; font-size:12px }
  .p-cta { text-align:center; text-decoration:none; font-weight:800; font-size:13.5px;
           padding:10px 6px; border-radius:999px; border:1px solid var(--cyan); color:var(--cyan);
           transition:background .15s, color .15s }
  .p-cta:hover { background:rgba(63,217,246,.1) }
  .p-more { display:block; text-align:center; text-decoration:none; font-weight:700; font-size:12.5px;
            color:var(--muted); margin-top:8px }
  .p-more:hover { color:var(--cyan) }
  .soon-card { border-style:dashed; border-color:rgba(183,156,255,.4); background:var(--panel) }
  .soon-card:hover { border-color:var(--violet); box-shadow:0 0 18px rgba(183,156,255,.22), 0 16px 40px rgba(0,0,0,.45) }
  .soon-card .p-specs li::before { content:"◌"; color:var(--violet) }
  .p-note { text-align:center; color:var(--muted); font-size:12.5px; margin:18px auto 0; max-width:680px }
  /* use-case chooser — pick the problem, get pointed to the agent */
  .uc-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:16px }
  .uc-card { display:flex; flex-direction:column; background:rgba(11,26,54,.72); border:1px solid var(--line);
             border-radius:18px; padding:20px; transition:border-color .2s, transform .2s, box-shadow .2s }
  .uc-card:hover { border-color:var(--cyan); transform:translateY(-3px); box-shadow:0 10px 30px rgba(0,0,0,.4) }
  .uc-problem { margin:0 0 8px; font-size:17px; color:var(--ink); font-weight:800 }
  .uc-agent { display:inline-block; align-self:flex-start; font-size:11px; font-weight:800; letter-spacing:.1em;
              text-transform:uppercase; color:var(--cyan); background:rgba(63,217,246,.1);
              border:1px solid rgba(63,217,246,.4); border-radius:999px; padding:3px 10px; margin-bottom:10px }
  .uc-out { color:var(--muted); font-size:14px; margin:0 0 16px; flex:1 }
  .uc-cta { text-align:center; text-decoration:none; font-weight:800; font-size:13px; padding:10px 6px;
            border-radius:999px; border:1px solid var(--cyan); color:var(--cyan); transition:background .15s, color .15s }
  .uc-cta:hover { background:rgba(63,217,246,.1) }
  /* proof / results — the work itself, zero fabricated numbers */
  .proof { display:grid; grid-template-columns:repeat(auto-fit,minmax(290px,1fr)); gap:16px }
  .proof .step { text-align:left }
  .proof-ico { font-size:30px; margin-bottom:10px }
  .score-bar { position:relative; height:12px; border-radius:999px; background:rgba(255,255,255,.06);
               overflow:hidden; margin:12px 0 6px }
  .score-bar .s-old { position:absolute; top:0; bottom:0; left:0; width:42%; background:rgba(126,147,189,.5) }
  .score-bar .s-new { position:absolute; top:0; bottom:0; left:0; width:96%; transform-origin:left;
                      background:linear-gradient(90deg,#1ec98f,#2ee6a8); animation:dgrow 1.1s ease-out both }
  .score-legend { display:flex; justify-content:space-between; font-size:12px; color:var(--muted);
                  font-variant-numeric:tabular-nums }
  .score-legend b { color:var(--teal) }
  .flow-line { font-size:15px; font-weight:800; color:var(--ink); margin:12px 0 14px }
  .flow-line em { font-style:normal; color:var(--cyan) }
  /* insight dashboard mock — pure CSS graphs, zero JS */
  .dash { background:linear-gradient(180deg,var(--panel2),var(--panel)); border:1px solid rgba(63,217,246,.22);
          border-radius:18px; overflow:hidden;
          box-shadow:0 18px 50px rgba(0,0,0,.45); max-width:860px; margin:0 auto }
  .dash-bar { display:flex; align-items:center; gap:9px; padding:12px 16px; background:rgba(5,13,31,.55);
          border-bottom:1px solid var(--line); font-size:12.5px; font-weight:800; letter-spacing:.06em; color:var(--muted) }
  .dash-bar .dot { position:relative; width:9px; height:9px; border-radius:50%; background:var(--teal);
          box-shadow:0 0 8px var(--teal); flex-shrink:0 }
  .dash-bar em { margin-left:auto; font-style:normal; font-weight:600; color:var(--cyan) }
  .dash-body { padding:18px; display:grid; gap:14px }
  .dash-tiles { display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:10px }
  .d-tile { background:rgba(11,26,54,.72); border:1px solid var(--line); border-radius:12px; padding:12px }
  .d-tile b { display:block; font-size:24px; color:var(--ink); line-height:1.15;
              font-family:"Bricolage Grotesque","Public Sans",sans-serif }
  .d-tile span { font-size:11.5px; color:var(--muted) }
  .d-tile.ok b { color:var(--teal) } .d-tile.warn b { color:var(--amber) } .d-tile.urgent b { color:var(--coral) }
  .d-bars { background:rgba(11,26,54,.72); border:1px solid var(--line); border-radius:12px; padding:14px; display:grid; gap:10px }
  .d-bars h4 { margin:0 0 2px; font-size:12px; letter-spacing:.1em; text-transform:uppercase; color:var(--cyan) }
  .d-row { display:grid; grid-template-columns:minmax(110px,150px) 1fr 46px; gap:10px; align-items:center; font-size:12.5px; color:var(--muted) }
  .d-track { height:10px; border-radius:999px; background:rgba(255,255,255,.06); overflow:hidden }
  .d-fill { height:100%; border-radius:999px; background:linear-gradient(90deg,var(--cyan),var(--violet));
          transform-origin:left; animation:dgrow 1.1s ease-out both }
  .d-fill.g { background:linear-gradient(90deg,#1ec98f,#2ee6a8) }
  .d-fill.gold { background:linear-gradient(90deg,#c98f1b,#ffb454) }
  @keyframes dgrow { from { transform:scaleX(0) } }
  .d-val { text-align:right; font-weight:800; color:var(--ink); font-variant-numeric:tabular-nums }
  .d-card { background:rgba(11,26,54,.72); border:1px solid var(--line); border-radius:12px; padding:12px 14px; font-size:13px; color:var(--muted) }
  .d-card b { color:var(--ink) }
  .d-chips { display:flex; flex-wrap:wrap; gap:8px }
  .d-chip { font-size:11.5px; font-weight:700; padding:5px 11px; border-radius:999px; border:1px solid rgba(63,217,246,.4);
          color:var(--cyan); background:rgba(63,217,246,.07) }
  .d-chip.lock { border-color:rgba(183,156,255,.5); color:var(--violet); background:rgba(183,156,255,.08) }
  .d-cap { text-align:center; font-size:12px; color:var(--muted); margin:12px auto 0; max-width:640px }
  /* steps */
  .steps { display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:16px }
  .step { background:rgba(11,26,54,.72); border:1px solid var(--line); border-radius:19px; padding:24px }
  .step .n { display:inline-grid; place-items:center; width:38px; height:38px; border-radius:12px;
             background:rgba(148,184,255,.12); border:1px solid var(--line); color:var(--muted);
             font-weight:800; margin-bottom:12px;
             font-family:"Bricolage Grotesque","Public Sans",sans-serif }
  .step h3 { margin:0 0 6px; font-size:17px; color:var(--ink); font-weight:800 }
  .step p { margin:0; color:var(--muted); font-size:14px }
  /* why */
  .why { display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:16px }
  .why .step { text-align:center }
  .why .ico { font-size:34px; margin-bottom:8px }
  /* johnny sell card — violet-ringed glass */
  .johnny { display:flex; align-items:center; gap:16px; background:rgba(11,26,54,.72);
            border:1px solid rgba(183,156,255,.45); border-radius:19px; padding:18px 20px;
            margin:0 auto 26px; max-width:860px; flex-wrap:wrap;
            box-shadow:0 0 20px rgba(183,156,255,.10); transition:box-shadow .25s }
  .johnny:hover { box-shadow:0 0 30px rgba(183,156,255,.20) }
  .johnny-avatar { width:62px; height:62px; object-fit:cover; flex-shrink:0;
           border-radius:50%; background:rgba(183,156,255,.14); border:1px solid rgba(183,156,255,.45);
           box-shadow:0 0 14px rgba(183,156,255,.22) }
  .johnny h3 { margin:0 0 4px; color:var(--ink); font-size:17px; font-weight:800 }
  .johnny p { margin:0; color:var(--muted); font-size:13.5px }
  .johnny-btns { display:flex; gap:10px; margin-left:auto; flex-wrap:wrap }
  @media (max-width:720px) { .johnny-btns { margin-left:0 } }
  /* faq — Muse details */
  details { background:rgba(11,26,54,.72); border:1px solid var(--line); border-radius:16px;
            padding:4px 18px; margin:0 auto 10px; max-width:720px }
  summary { cursor:pointer; font-weight:800; color:var(--ink); padding:14px 0; min-height:44px;
            display:flex; align-items:center }
  details p { color:var(--muted); font-size:14.5px; margin:0 0 16px }
  /* final cta + footer */
  .final { text-align:center; border:1px solid var(--line); border-radius:30px; padding:48px 24px;
           background:radial-gradient(560px 260px at 50% -60px, rgba(255,214,10,.22), transparent 65%), var(--panel) }
  .final h2 { font-weight:800 }
  footer { border-top:1px solid var(--line); margin-top:56px; padding:32px 0; text-align:center;
           color:var(--faint); font-size:13.5px }
  footer .f-links { display:flex; gap:20px; justify-content:center; flex-wrap:wrap; margin-bottom:12px }
  footer .f-links a { color:var(--muted); text-decoration:none }
  footer .f-links a:hover { color:var(--ink) }
  @media (max-width:720px) { .nav-links { display:none } .brand span { display:none } }
  @media (max-width:480px) { .vid-scene { margin-top:22px; padding:0 6px } .vid-scene::after { width:110px } .vid-scene::before { width:100px } }
  @media (prefers-reduced-motion:reduce) { *,*::before,*::after { animation-duration:.01ms !important;
        animation-iteration-count:1 !important; transition:none !important } }
"""


def esc(s: str) -> str:
    return html.escape(s, quote=True)


AVATAR = "agent-avatar.png"   # official family avatar — all 7 agent cards


def agent_card(a: dict) -> str:
    """Live agent card — official avatar + status pill + 3 proof bullets + chat CTA.

    Optional keys: badge (a second pill, e.g. Anna's '✦ NEW — NOW HIRING') and
    price (a hiring-price hook line, e.g. 'From ₱1,500/mo')."""
    cta_label, cta_url = a["cta"]
    more = (f'\n        <a class="p-more" href="{a["page"]}">See {esc(a["name"])}&rsquo;s page →</a>'
            if a.get("page") else "")
    badge = (f'\n        <div class="pill new">{esc(a["badge"])}</div>'
             if a.get("badge") else "")
    price = (f'\n        <div class="p-price">{esc(a["price"])}</div>'
             if a.get("price") else "")
    return f"""
      <article class="p-card">
        <div class="pill live">● LIVE</div>{badge}
        <div class="p-head"><img class="p-avatar" src="{AVATAR}" alt="{esc(a['name'])} avatar" width="46" height="46"><h3>{esc(a['name'])}</h3></div>
        <div class="p-role">{esc(a['role'])}</div>{price}
        <p class="p-desc">{esc(a['tagline'])}</p>
        <ul class="p-specs">{''.join(f"<li>{esc(b)}</li>" for b in a['bullets'])}</ul>
        <a class="p-cta" href="{cta_url}" target="_blank" rel="noopener">{esc(cta_label)}</a>{more}
      </article>"""


def coming_card(a: dict) -> str:
    """Coming-soon card — dimmer, dashed border, violet 'SOON' pill."""
    cta_label, cta_url = a["cta"]
    pill = '<div class="pill soon">◔ COMING SOON</div>' if a["status"] == "soon" \
        else '<div class="pill custom">✦ BY REQUEST</div>'
    return f"""
      <article class="p-card soon-card">
        {pill}
        <div class="p-head"><img class="p-avatar" src="{AVATAR}" alt="{esc(a['name'])} avatar" width="46" height="46"><h3>{esc(a['name'])}</h3></div>
        <div class="p-role">{esc(a['role'])}</div>
        <p class="p-desc">{esc(a['tagline'])}</p>
        <ul class="p-specs">{''.join(f"<li>{esc(b)}</li>" for b in a['bullets'])}</ul>
        <a class="p-cta" href="{cta_url}" target="_blank" rel="noopener">{esc(cta_label)}</a>
      </article>"""


def build() -> str:
    live_cards = "\n".join(agent_card(a) for a in AGENTS)
    soon_cards = "\n".join(coming_card(a) for a in COMING)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Employees for Philippine Businesses | {BRAND_NAME}</title>
<meta name="description" content="Hire practical AI agents for sales, customer replies, solar quotes, seller operations, video content, and IT support. Built for Philippine businesses and Taglish conversations.">
<meta property="og:title" content="AI Employees for Philippine Businesses | {BRAND_NAME}">
<meta property="og:description" content="AI agents that sell, answer, quote, create, and handle repetitive work 24/7. Start with one business job.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:site_name" content="{BRAND_NAME}">
<meta property="og:image" content="{SITE_URL}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="AI Employees for Philippine Businesses | {BRAND_NAME}">
<meta name="twitter:description" content="AI agents that sell, answer, quote, create, and handle repetitive work 24/7. Start with one business job.">
<meta name="twitter:image" content="{SITE_URL}/og.jpg">
<link rel="icon" type="image/jpeg" href="logo.jpg">
<style>
{CSS}</style>
</head>
<body>

<div class="scan" aria-hidden="true"></div>

<nav><div class="wrap">
  <a class="brand" href="#top"><img class="brand-logo" src="logo.jpg" alt="{BRAND_NAME}"><span><b>RM QUE</b> ⚡ AI AUTOBOTS</span></a>
  <div class="nav-links">
    <a href="#agents">The Agents</a><a href="#results">Results</a><a href="/sofia/">Sofia</a><a href="/johnny/">Johnny</a><a href="/anna/">Anna</a><a href="/tandem/">The Tandem</a><a href="#how">How It Works</a><a href="#why">Why Us</a><a href="#faq">FAQ</a>
  </div>
  <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">Get a recommendation</a>
</div></nav>

<header class="hero" id="top"><div class="wrap">
  <div class="eyebrow">AI employees for Philippine businesses</div>
  <h1>Your next employee <span class="glow">does not need to sleep.</span></h1>
  <p>RM Que AI AutoBots builds practical AI workers that sell, answer customers,
     compute quotes, create content, and handle repetitive operations — 24/7,
     in English or Taglish. And the agent selling you this platform right now?
     Also one of them.</p>
  <div class="hero-btns">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener" data-cta="hero-recommendation" data-agent="johnny">Get a free agent recommendation</a>
    <a class="btn ghost" href="#use-cases">See which job to automate ↓</a>
  </div>
  <p class="hero-trust">Start with one job. See it work. Expand from there.</p>
  <div class="vid-label"><i aria-hidden="true"></i>Live agent workflows — not a scripted demo</div>
  <div class="vid-scene">
    <div class="vid-float">
      <video autoplay muted loop playsinline preload="auto" poster="hero-poster.jpg"
             aria-label="Video: RM Que AI agent family animation">
        <source src="hero.mp4" type="video/mp4">
      </video>
    </div>
  </div>
  <div class="vid-cap">From code → chatbot → autobots → real agents and now <span class="cap-glow">your human/business assistant</span></div>
</div>
  <div class="hero-floor" aria-hidden="true"></div>
</header>

<div class="ticker" aria-hidden="true"><div class="ticker-track">
  <span><i>▶</i> Johnny closes deals</span><span><i>▶</i> Rico sizes solar in minutes</span><span><i>▶</i> Sofia answers at 2 am</span><span><i>▶</i> Leo renders your reels</span><span><i>▶</i> Quebot watches the servers</span><span><i>▶</i> Anna grades your listings — 42 → 96</span><span><i>◆</i> WhatsApp — chat with the team</span><span><i>▶</i> 24/7 · Taglish-ready · PH-built</span>
  <span><i>▶</i> Johnny closes deals</span><span><i>▶</i> Rico sizes solar in minutes</span><span><i>▶</i> Sofia answers at 2 am</span><span><i>▶</i> Leo renders your reels</span><span><i>▶</i> Quebot watches the servers</span><span><i>▶</i> Anna grades your listings — 42 → 96</span><span><i>◆</i> WhatsApp — chat with the team</span><span><i>▶</i> 24/7 · Taglish-ready · PH-built</span>
</div></div>

<div class="wrap"><div class="strip">
  <div><b>6</b>agents live today</div>
  <div><b>24/7</b>they never sleep</div>
  <div><b>1 min</b>typical reply time</div>
  <div><b>🇵🇭</b>PH-built, Taglish-ready</div>
</div></div>

<section id="use-cases"><div class="wrap">
  <h2 class="sec">What keeps eating your time?</h2>
  <p class="sec-sub">Pick the job you want off your plate. We will point you to the agent built for it.</p>
  <div class="uc-grid">
    <div class="uc-card">
      <h3 class="uc-problem">Leads go cold</h3>
      <div class="uc-agent">Johnny · AI Sales Agent</div>
      <p class="uc-out">Qualifies prospects and follows up until a human needs to close.</p>
      <a class="uc-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener" data-cta="use-case-johnny">Chat with Johnny</a>
    </div>
    <div class="uc-card">
      <h3 class="uc-problem">Customers message after hours</h3>
      <div class="uc-agent">Sofia · AI Receptionist</div>
      <p class="uc-out">Answers, qualifies, books, and routes enquiries day and night.</p>
      <a class="uc-cta" href="{MESSENGER_URL}" target="_blank" rel="noopener" data-cta="use-case-sofia">Chat with Sofia</a>
    </div>
    <div class="uc-card">
      <h3 class="uc-problem">Solar quotes take too long</h3>
      <div class="uc-agent">Rico · Solar Sales Agent</div>
      <p class="uc-out">Turns an electric bill into a clear system, savings, and payback estimate.</p>
      <a class="uc-cta" href="{RICO_URL}" target="_blank" rel="noopener" data-cta="use-case-rico">Try Rico free</a>
    </div>
    <div class="uc-card">
      <h3 class="uc-problem">Product listings do not convert</h3>
      <div class="uc-agent">Anna · Seller Copilot</div>
      <p class="uc-out">Scores listings, gives a fix list, and drafts buyer replies for approval.</p>
      <a class="uc-cta" href="/anna/" data-cta="use-case-anna">See Anna</a>
    </div>
    <div class="uc-card">
      <h3 class="uc-problem">There is never enough content</h3>
      <div class="uc-agent">Leo · Video Agent</div>
      <p class="uc-out">Turns a product photo and one-line brief into reels and shorts.</p>
      <a class="uc-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener" data-cta="use-case-leo">Ask about Leo</a>
    </div>
    <div class="uc-card">
      <h3 class="uc-problem">Operations keep breaking</h3>
      <div class="uc-agent">Quebot · IT &amp; Ops Agent</div>
      <p class="uc-out">Monitors services, restarts problems, and reports what needs attention.</p>
      <a class="uc-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener" data-cta="use-case-quebot">Ask how Quebot works</a>
    </div>
  </div>
</div></section>

<section id="agents"><div class="wrap">
  <h2 class="sec">The Agents — online &amp; ready</h2>
  <p class="sec-sub">Every card below is a real agent you can message right now. These are trained workers with a job, a memory, and a clear handoff to a human.</p>
  <div class="p-grid">{live_cards}
  </div>
</div></section>

<section id="coming" style="background:rgba(183,156,255,.04); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Coming soon</h2>
  <p class="sec-sub">The family is growing. New agents are being trained — ask Johnny to be first in line when they ship.</p>
  <div class="p-grid">{soon_cards}
  </div>
</div></section>

<section id="results"><div class="wrap">
  <h2 class="sec">See the work before you hire the worker</h2>
  <p class="sec-sub">The proof is not a promise on this page. It is what the agents produce when you message them.</p>
  <div class="proof">
    <div class="step">
      <div class="proof-ico" aria-hidden="true">🛒</div>
      <h3>Listing score: 42 → 96</h3>
      <p>Anna identifies weak titles, missing specifications, unclear benefits, and risky claims — then gives the seller a practical fix list.</p>
      <div class="proof-kpi" aria-hidden="true">
        <div class="score-bar"><span class="s-old"></span><span class="s-new"></span></div>
        <div class="score-legend"><span>before · 42</span><b>after · 96</b></div>
      </div>
      <a class="p-cta" href="/anna/" data-cta="proof-anna">See Anna&rsquo;s workflow</a>
    </div>
    <div class="step">
      <div class="proof-ico" aria-hidden="true">🌞</div>
      <h3>From electric bill to solar estimate</h3>
      <p>Send Rico a bill and receive a plain-language estimate with system sizing, savings, and payback math.</p>
      <p class="flow-line" aria-hidden="true">₱ bill <em>→</em> system size <em>→</em> savings <em>→</em> payback</p>
      <a class="p-cta" href="{RICO_URL}" target="_blank" rel="noopener" data-cta="proof-rico">Try Rico free</a>
    </div>
    <div class="step">
      <div class="proof-ico" aria-hidden="true">💼</div>
      <h3>From first message to qualified lead</h3>
      <p>Johnny asks the right questions, explains the offer, follows up, and hands warm opportunities to a human closer.</p>
      <p class="flow-line" aria-hidden="true">first message <em>→</em> questions <em>→</em> follow-up <em>→</em> warm lead</p>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener" data-cta="proof-johnny">Test Johnny</a>
    </div>
  </div>
</div></section>

<section id="how"><div class="wrap">
  <h2 class="sec">How it works</h2>
  <p class="sec-sub">From first chat to a working agent — the same way every agent in this family was built.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Tell us the job</h3>
      <p>Describe the repetitive work that steals time — sales chats, missed calls, quotes, content, listings, or operations.</p></div>
    <div class="step"><span class="n">2</span><h3>We train the worker</h3>
      <p>Your products, prices, process, tone, approval rules, and escalation path become the agent&rsquo;s working memory.</p></div>
    <div class="step"><span class="n">3</span><h3>Your agent goes live</h3>
      <p>The agent handles routine work day and night, then hands you only the conversations and decisions that need a human.</p></div>
  </div>
  <p class="p-note">Basic agents can be live in days. Johnny will give you an honest timeline.</p>
</div></section>

<section id="trust" style="background:rgba(183,156,255,.04); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Trust and safety</h2>
  <p class="sec-sub">A human always stays in charge — here is how the family is wired.</p>
  <div class="why">
    <div class="step"><div class="ico" aria-hidden="true">🤝</div><h3>Human handoff</h3>
      <p>When a customer needs judgment, payment approval, or a sensitive decision, the agent routes the conversation to a human.</p></div>
    <div class="step"><div class="ico" aria-hidden="true">✅</div><h3>Approval before sending</h3>
      <p>Seller actions such as buyer replies can be drafted first and sent only after approval.</p></div>
    <div class="step"><div class="ico" aria-hidden="true">💬</div><h3>Honest AI disclosure</h3>
      <p>Agents identify themselves as AI assistants of the business.</p></div>
    <div class="step"><div class="ico" aria-hidden="true">🧠</div><h3>Business-specific memory</h3>
      <p>Your agent is trained on your process and business information.</p></div>
  </div>
</div></section>

<section id="why" style="background:rgba(63,217,246,.03); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Why RM Que AI AutoBots</h2>
  <p class="sec-sub">Four reasons Philippine businesses hire from this family.</p>
  <div class="why">
    <div class="step"><div class="ico">🤖</div><h3>Workers, not widgets</h3>
      <p>They complete jobs and produce outputs, not just answer FAQs.</p></div>
    <div class="step"><div class="ico">🗣️</div><h3>Taglish-ready</h3>
      <p>Plain English and Taglish for Philippine customers.</p></div>
    <div class="step"><div class="ico">⚡</div><h3>Days, not months</h3>
      <p>Start with one focused job instead of a massive transformation project.</p></div>
    <div class="step"><div class="ico">👥</div><h3>Human when it matters</h3>
      <p>Routine work is automated; judgment and sensitive decisions stay with people.</p></div>
  </div>
</div></section>

<section id="faq"><div class="wrap">
  <h2 class="sec">FAQ</h2>
  <p class="sec-sub">Quick answers before you even ask — tap a question to open it.</p>
  <div class="johnny">
    <img class="johnny-avatar" src="{AVATAR}" alt="Johnny avatar" width="62" height="62">
    <div><h3>Hi, I'm Johnny 👋</h3>
      <p>I'm the AI Sales Agent of RM Que — yes, the one this whole page funnels to.
         Ask me anything about hiring your own agent. Selling you one is literally my job.</p></div>
    <div class="johnny-btns">
      <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Chat Johnny</a>
    </div>
  </div>
  <details><summary>How much does an AI agent cost?</summary><p>Every business needs a different job done, so there's no one price — and we don't do mystery pricing either. Tell Johnny what you need and he'll give you a straight quote. No hidden charges.</p></details>
  <details><summary>How long until my agent is live?</summary><p>A basic agent can be live in days, not months. The more it needs to know about your business, the more training time — Johnny will give you an honest timeline, not a sales fantasy.</p></details>
  <details><summary>Will customers know they are talking to AI?</summary><p>The agents introduce themselves as AI assistants of your business — honesty is the policy, and it works: customers care that someone answers at 2&nbsp;am, not whether that someone is human.</p></details>
  <details><summary>What happens when the agent is unsure?</summary><p>Agents should not guess when the answer matters. They can ask a clarifying question, use an approved business rule, or hand the conversation to a human.</p></details>
  <details><summary>Can I approve replies before they are sent?</summary><p>Yes, workflows can be designed so the agent drafts a reply or recommendation first and waits for your approval before sending or taking an external action.</p></details>
  <details><summary>What channels can my agent work on?</summary><p>The family already works on Telegram, Messenger and voice — and our team is reachable on WhatsApp too. Ask Johnny what fits your customers best.</p></details>
  <details><summary>Can it speak Taglish?</summary><p>Yes — the whole family is built for Philippine customers. Plain Taglish is home turf, and English when needed.</p></details>
  <details><summary>What does Anna do for my shop?</summary><p>Anna is live — she grades your product
    listings 0–100 (title, specs, photos, price framing), catches risky claims, and drafts your buyer replies,
    then sends nothing until you tap approve. Built for Shopee, Lazada, Facebook Marketplace and TikTok
    sellers. Hiring from ₱1,500/mo — see her page for the full menu.</p></details>
  <p class="p-note">Still have a question? That's literally Johnny's job — he's online now.</p>
</div></section>

<section><div class="wrap"><div class="final">
  <h2 class="sec">Start with the job that is costing you the most time.</h2>
  <p class="sec-sub">Tell Johnny what your business does and what keeps repeating. He will recommend the right agent, explain the workflow, and give you a straight next step.</p>
  <div class="hero-btns" style="margin-top:22px">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener" data-cta="final-johnny">Chat with Johnny</a>
    <a class="btn ghost" href="{MESSENGER_URL}" target="_blank" rel="noopener" data-cta="final-messenger">Message us on Messenger</a>
    <a class="btn ghost" href="{WHATSAPP_URL}" target="_blank" rel="noopener" data-cta="final-whatsapp">💬 WhatsApp — chat with the team</a>
  </div>
  <p class="p-note" style="margin-top:20px">Telegram, Messenger and WhatsApp are all open today — Telegram and Messenger reach the AI agents; WhatsApp reaches our human team.</p>
  <p class="p-note">Want a live demo first? Chat <a href="{RICO_URL}" target="_blank" rel="noopener">Rico</a> — he'll size a solar system from your electric bill in minutes, free.</p>
</div></div></section>

<footer><div class="wrap">
  <div class="f-links">
    <a href="{JOHNNY_URL}" target="_blank" rel="noopener">Telegram: @{JOHNNY_HANDLE}</a>
    <a href="{RICO_URL}" target="_blank" rel="noopener">Telegram: @ricosolaxbot</a>
    <a href="{MESSENGER_URL}" target="_blank" rel="noopener">Messenger: @RMQueOurBusiness</a>
  </div>
  <div>© 2026 {BRAND_NAME} · AI agents that sell, answer and deliver — 24/7.</div>
</div></footer>

</body>
</html>"""


def page_shell(*, path: str, title: str, desc: str, og_title: str, og_desc: str,
               nav_links: str, body: str) -> str:
    """Shared head/nav/footer shell for the sub sales pages — same design system,
    same zero-JS/zero-form rules. Assets use absolute /paths (subpages live one
    directory deeper)."""
    url = f"{SITE_URL}{path}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{BRAND_NAME}">
<meta property="og:image" content="{SITE_URL}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{og_desc}">
<meta name="twitter:image" content="{SITE_URL}/og.jpg">
<link rel="icon" type="image/jpeg" href="/logo.jpg">
<style>
{CSS}</style>
</head>
<body>

<div class="scan" aria-hidden="true"></div>

<nav><div class="wrap">
  <a class="brand" href="/"><img class="brand-logo" src="/logo.jpg" alt="{BRAND_NAME}"><span><b>RM QUE</b> ⚡ AI AUTOBOTS</span></a>
  <div class="nav-links">{nav_links}</div>
  <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Hire Johnny</a>
</div></nav>

{body}

<footer><div class="wrap">
  <div class="f-links">
    <a href="/">← Back to the platform</a>
    <a href="/sofia/">Sofia — AI Receptionist</a>
    <a href="/johnny/">Johnny — AI Sales Agent</a>
    <a href="/anna/">Anna — Seller Copilot</a>
    <a href="/tandem/">Sofia + Johnny — The Tandem</a>
    <a href="/backoffice/">Mila + Kargo — Back Office</a>
    <a href="{JOHNNY_URL}" target="_blank" rel="noopener">Telegram: @{JOHNNY_HANDLE}</a>
  </div>
  <div>© 2026 {BRAND_NAME} · AI agents that sell, answer and deliver — 24/7.</div>
</div></footer>

</body>
</html>"""


def build_sofia() -> str:
    """Sofia's sales page — the AI receptionist pitch (Messenger door, PH intro price)."""
    body = f"""
<header class="hero" id="top"><div class="wrap">
  <div class="eyebrow">AI Receptionist — live today</div>
  <h1>Sofia, the Receptionist <span class="glow">That Never Misses</span></h1>
  <p>Real phone calls answered in your shop's name, appointments booked, messages taken —
     24/7, in natural Taglish or English. You run the shop; Sofia runs the phone.</p>
  <div class="hero-btns">
    <a class="btn" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 DM &ldquo;SOFIA&rdquo; — Messenger</a>
    <a class="btn ghost" href="{JOHNNY_URL}" target="_blank" rel="noopener">Ask Johnny about Sofia</a>
  </div>
</div>
  <div class="hero-floor" aria-hidden="true"></div>
</header>

<div class="wrap"><div class="strip">
  <div><b>24/7</b>answers — days &amp; nights</div>
  <div><b>~24s</b>hello → booked (demo call)</div>
  <div><b>0</b>calls left ringing</div>
  <div><b>🇵🇭</b>Taglish-ready, PH-built</div>
</div></div>

<section id="skills"><div class="wrap">
  <h2 class="sec">What Sofia does all day</h2>
  <p class="sec-sub">A front desk with one job: never leave a customer unheard.</p>
  <div class="why">
    <div class="step"><div class="ico">📞</div><h3>Answers real calls</h3>
      <p>Picks up in your shop's name — warm greeting, zero hold music, day or night.</p></div>
    <div class="step"><div class="ico">📅</div><h3>Books appointments</h3>
      <p>Checks the schedule, offers slots, confirms the booking while the caller is still on the line.</p></div>
    <div class="step"><div class="ico">📝</div><h3>Takes messages</h3>
      <p>Names, numbers, what they need — delivered to you instantly, nothing lost on a sticky note.</p></div>
    <div class="step"><div class="ico">💰</div><h3>Knows your menu</h3>
      <p>Trained on your services and prices — she answers &ldquo;magkano po?&rdquo; without asking you.</p></div>
    <div class="step"><div class="ico">🗣️</div><h3>Speaks Taglish</h3>
      <p>Natural Philippine talk — po at opo included. English when the customer switches.</p></div>
    <div class="step"><div class="ico">💬</div><h3>Chats too</h3>
      <p>Telegram chat and voice notes for your team, plus a live dashboard of every call and booking.</p></div>
  </div>
</div></section>

<section id="flow"><div class="wrap">
  <h2 class="sec">How a call goes</h2>
  <p class="sec-sub">The customer does the easiest thing possible: calls the number they already know.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Customer calls your shop number</h3>
      <p>The same number on your flyers, receipts and Facebook page. Nothing changes for them.</p></div>
    <div class="step"><span class="n">2</span><h3>The network forwards to Sofia</h3>
      <p>One quick dial code on your shop SIM — even with your phone off or busy (modes below).</p></div>
    <div class="step"><span class="n">3</span><h3>Sofia answers &amp; does the work</h3>
      <p>Greets in your shop's name, qualifies, books the slot or takes the message — Taglish or English.</p></div>
    <div class="step"><span class="n">4</span><h3>You see it instantly</h3>
      <p>Every booking and message lands on your dashboard with a notification. Nothing to check, it just tells you.</p></div>
  </div>
</div></section>

<section id="number" style="background:rgba(63,217,246,.03); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Keep your own number — 3 forwarding modes</h2>
  <p class="sec-sub">Sofia answers <em>your existing shop number</em>. One quick dial on the shop SIM sets the
     mode — no app, no new number to print, and the customer needs nothing but a phone call.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Forward everything</h3>
      <p>Dial <b>**21*&lt;Sofia's number&gt;#</b> — every call goes straight to Sofia. Full hands-off mode:
         your phone can be off, dead or in your pocket.</p></div>
    <div class="step"><span class="n">2</span><h3>Catch only overflow</h3>
      <p>Dial <b>**67*&lt;Sofia's number&gt;#</b> — you still answer when you're free; Sofia catches calls
         only while you're busy on the other line.</p></div>
    <div class="step"><span class="n">3</span><h3>Catch dead-phone calls</h3>
      <p>Dial <b>**62*&lt;Sofia's number&gt;#</b> — phone off, battery dead or no signal? Those callers still
         reach Sofia instead of ringing into nothing.</p></div>
    <div class="step"><span class="n">↩</span><h3>Take it back anytime</h3>
      <p>One dial of <b>##21#</b> (or <b>##002#</b> to clear all modes) and your SIM rings normally again.
         Your number, your rules.</p></div>
  </div>
  <p class="p-note">Good to know: forwarding is voice-only — text messages and OTP codes still land on your SIM.
     The shop SIM needs a small regular load for the forwarding leg. We set the codes up with you on day one.</p>
</div></section>

<section id="safety"><div class="wrap">
  <h2 class="sec">What if things get busy — or break?</h2>
  <p class="sec-sub">Sofia has a fallback chain, so the line never dies silently.</p>
  <div class="why">
    <div class="step"><div class="ico">🖥️</div><h3>Your PC first</h3>
      <p>Sofia lives on a computer in your shop — your data stays home, and the software costs you nothing per month.</p></div>
    <div class="step"><div class="ico">☁️</div><h3>Cloud brain on busy hours</h3>
      <p>Rush of calls? They overflow to a small cloud safety net — built into the ₱3,000 Cloud plan (₱300/mo add-on on Basic).</p></div>
    <div class="step"><div class="ico">🔔</div><h3>Worst case: instant alert</h3>
      <p>If everything is saturated, the caller gets voicemail and you get an instant alert. No silent dead line, ever.</p></div>
  </div>
</div></section>

<section id="pricing" style="background:rgba(183,156,255,.04); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Simple, managed pricing</h2>
  <p class="sec-sub">Two straight plans — you pick where Sofia lives. We set her up, train her on your shop, and keep her running either way.</p>
  <p class="sec-sub" style="margin-top:-28px;color:var(--ink)"><strong>Worth knowing:</strong> a full-time human receptionist in the Philippines costs <strong>₱23,000+/month</strong> — and she sleeps. Sofia starts at <strong>₱2,500/month</strong> and answers every call, 24/7.</p>
  <div class="p-grid" style="max-width:760px;margin:0 auto">
    <article class="p-card">
      <div class="pill custom">✦ BASIC</div>
      <div class="p-head"><h3>₱2,500/mo</h3></div>
      <div class="p-role">Sofia on your own PC</div>
      <p class="p-desc">The classic setup — she lives on a computer in your shop, and your data stays home.</p>
      <ul class="p-specs">
        <li>Setup, training &amp; updates — handled by RM Que</li>
        <li>Trained on your services, prices &amp; style</li>
        <li>Runs on a PC you already own</li>
        <li>Cancel anytime — your number stays yours</li>
      </ul>
      <a class="p-cta" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 DM &ldquo;SOFIA&rdquo; — Basic</a>
    </article>
    <article class="p-card">
      <div class="pill live">● RECOMMENDED</div>
      <div class="p-head"><h3>₱3,000/mo</h3></div>
      <div class="p-role">Cloud included</div>
      <p class="p-desc">Everything in Basic, plus a cloud safety net — busy hours overflow to the cloud, so no caller waits in line.</p>
      <ul class="p-specs">
        <li>Everything in Basic</li>
        <li>Cloud safety net built in — rush-hour overflow covered</li>
        <li>Instant owner alerts, kahit brownout sa shop</li>
        <li>Cancel anytime — your number stays yours</li>
      </ul>
      <a class="p-cta" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 DM &ldquo;SOFIA&rdquo; — Cloud</a>
    </article>
  </div>
  <p class="p-note">Final quote confirmed by RM Que after one short chat — every shop is a little different,
     and we price honestly.</p>
</div></section>

<section id="proof"><div class="wrap">
  <h2 class="sec">Why trust a bot with your phone?</h2>
  <p class="sec-sub">Fair question. Here's the honest answer.</p>
  <div class="why">
    <div class="step"><div class="ico">🔍</div><h3>Open source</h3>
      <p>Sofia's brain is public — github.com/smallboy85/sofia-ai-receptionist (MIT license). Nothing hidden, no lock-in.</p></div>
    <div class="step"><div class="ico">🎧</div><h3>Hear her yourself</h3>
      <p>A real recorded demo call exists — ask for it in the DM and listen before you decide anything.</p></div>
    <div class="step"><div class="ico">🤖</div><h3>Honest by default</h3>
      <p>Sofia introduces herself as your shop's AI assistant. Customers respect a business that answers — human or not.</p></div>
  </div>
</div></section>

<section id="faq"><div class="wrap">
  <h2 class="sec">FAQ</h2>
  <p class="sec-sub">Quick answers before you even ask.</p>
  <details><summary>Will my customers know she's AI?</summary><p>Yes — Sofia introduces herself as your shop's AI
    assistant. Honesty is the policy, and it works: customers care that someone answers at 2&nbsp;am, not whether
    that someone is human.</p></details>
  <details><summary>Do I need a new number?</summary><p>No — Sofia answers your existing shop number through
    network call forwarding. One dial code to turn on, one dial code to turn off. Your number stays yours.</p></details>
  <details><summary>What if my shop's PC or internet dies?</summary><p>Calls overflow to the cloud safety net
    (built into the ₱3,000 Cloud plan); if everything is saturated the caller reaches voicemail and you get an
    instant alert. The line never just goes silent.</p></details>
  <details><summary>Can she speak Taglish?</summary><p>Naturally — po at opo included. She switches to English
    when the customer does.</p></details>
  <details><summary>Can she text customers back?</summary><p>Forwarding is voice-only: texts and OTP codes still
    land on your own SIM. Sofia handles the calls and bookings; you keep full control of your SMS.</p></details>
  <details><summary>How fast can she start?</summary><p>Days, not months. We train her on your services, prices and
    tone, test the call flow with you, then flip the forwarding on together.</p></details>
</div></section>

<section><div class="wrap"><div class="final">
  <h2 class="sec">Every missed call is a customer at the next shop</h2>
  <p class="sec-sub">DM &ldquo;SOFIA&rdquo; on Messenger and hear exactly what your customers will hear.</p>
  <div class="hero-btns" style="margin-top:22px">
    <a class="btn" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Messenger — DM &ldquo;SOFIA&rdquo;</a>
    <a class="btn ghost" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Telegram — ask Johnny</a>
  </div>
</div></div></section>
"""
    return page_shell(
        path="/sofia/",
        title="Sofia — AI Receptionist That Never Misses a Call | RM Que AI AutoBots",
        desc="Sofia answers your shop's real phone number 24/7 — books appointments, takes messages, speaks Taglish. Keep your own number, from ₱2,500/mo managed. DM \u201cSOFIA\u201d on Messenger.",
        og_title="Sofia — the AI Receptionist That Never Misses",
        og_desc="Real calls answered in your shop's name, appointments booked, 24/7 — and you keep your own number. From ₱2,500/mo managed.",
        nav_links='<a href="/">Home</a><a href="#flow">How It Works</a><a href="#number">Keep Your Number</a><a href="#pricing">Pricing</a><a href="/tandem/">The Tandem</a>',
        body=body)


def build_anna() -> str:
    """Anna's sales page — the Seller Copilot pitch (hire door = Johnny, quote via chat)."""
    body = f"""
<header class="hero" id="top"><div class="wrap">
  <div class="eyebrow">AI Seller Copilot — live today</div>
  <h1>Anna Works Your Shop While <span class="glow">You Pack Orders</span></h1>
  <p>She grades your product listings, drafts your buyer replies and flags the risky claims —
     and she never sends a single message without your approval. Built for Shopee, Lazada,
     Facebook Marketplace and TikTok sellers.</p>
  <div class="hero-btns">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Hire Anna — chat Johnny</a>
    <a class="btn ghost" href="#flow">See how she works</a>
  </div>
</div>
  <div class="hero-floor" aria-hidden="true"></div>
</header>

<div class="wrap"><div class="strip">
  <div><b>0–100</b>listing score in seconds</div>
  <div><b>✍️</b>replies drafted, you approve</div>
  <div><b>🚫</b>never messages without your OK</div>
  <div><b>🇵🇭</b>Taglish-ready, PH-built</div>
</div></div>

<section id="skills"><div class="wrap">
  <h2 class="sec">What Anna does all day</h2>
  <p class="sec-sub">A copilot with one job: make every listing and every reply earn its keep.</p>
  <div class="why">
    <div class="step"><div class="ico">📋</div><h3>Grades your listings</h3>
      <p>A straight 0–100 score with a fix list — title quality, missing specs per category, readability and the words buyers search for.</p></div>
    <div class="step"><div class="ico">🚨</div><h3>Catches risky claims</h3>
      <p>&ldquo;Effective po ba talaga?&rdquo; — the over-promises that get listings flagged by platform mods get caught before a buyer ever reports them.</p></div>
    <div class="step"><div class="ico">✍️</div><h3>Drafts buyer replies</h3>
      <p>Questions, haggle, &ldquo;still available po?&rdquo; — Anna drafts the answer in your tone, Taglish or English, while you pack the orders.</p></div>
    <div class="step"><div class="ico">👀</div><h3>You approve everything</h3>
      <p>Every draft lands in your approval queue. One tap and it goes out — nothing is ever sent to a buyer without your OK.</p></div>
    <div class="step"><div class="ico">🛒</div><h3>Knows PH selling</h3>
      <p>Shopee, Lazada, Facebook Marketplace, TikTok shops — the categories, the buyer habits and the COD ritual included.</p></div>
    <div class="step"><div class="ico">📊</div><h3>One dashboard</h3>
      <p>Scores, fix lists, drafts and approvals in one place — your copilot dashboard, not another app to learn.</p></div>
  </div>
</div></section>

<section id="flow"><div class="wrap">
  <h2 class="sec">How a day goes</h2>
  <p class="sec-sub">No new number, no new app for your buyers — Anna works behind your existing shop.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Paste a listing</h3>
      <p>Anna scores it in seconds and hands you the fix list — what to change, what to add, what to drop.</p></div>
    <div class="step"><span class="n">2</span><h3>Apply the fixes</h3>
      <p>Sharper title, complete specs, honest claims, a real call to action. Listings climb, buyers stop asking the basics.</p></div>
    <div class="step"><span class="n">3</span><h3>Buyers message — Anna drafts</h3>
      <p>Every question gets a ready reply draft, in your tone, before you even look at your phone.</p></div>
    <div class="step"><span class="n">4</span><h3>You tap approve</h3>
      <p>Approved replies go out. Nothing leaves the shop without you — copilot, not autopilot.</p></div>
  </div>
</div></section>

<section id="dashboard" style="background:rgba(46,230,168,.03); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Inside Anna's dashboard</h2>
  <p class="sec-sub">This is the screen you open every morning — five numbers, one decision queue, zero spreadsheets.</p>
  <div class="dash">
    <div class="dash-bar"><span class="dot"></span> anna · seller copilot — Today <em>Manila · live</em></div>
    <div class="dash-body">
      <div class="dash-tiles">
        <div class="d-tile urgent"><b>4</b><span>Buyer inquiries waiting</span></div>
        <div class="d-tile warn"><b>3</b><span>High-intent buyers</span></div>
        <div class="d-tile warn"><b>2</b><span>Listings needing fixes</span></div>
        <div class="d-tile warn"><b>2</b><span>Follow-ups due today</span></div>
        <div class="d-tile ok"><b>3h 40m</b><span>Time saved this week</span></div>
      </div>
      <div class="d-bars">
        <h4>Listing score — one product, before and after</h4>
        <div class="d-row"><span>Before Anna</span><div class="d-track"><div class="d-fill gold" style="width:42%"></div></div><span class="d-val">42</span></div>
        <div class="d-row"><span>After her fix list</span><div class="d-track"><div class="d-fill g" style="width:96%"></div></div><span class="d-val">96</span></div>
      </div>
      <div class="d-card"><b>Decision queue:</b> &ldquo;Is this original po?&rdquo; — buyer question, WhatsApp ·
        Anna drafted the reply · flagged <b>1 risky claim</b> in the listing · waiting on your <b>one-tap OK</b> ✅</div>
      <div class="d-chips">
        <span class="d-chip">audit_listing</span>
        <span class="d-chip">draft_buyer_reply</span>
        <span class="d-chip">copilot_summary</span>
        <span class="d-chip lock">🔒 add_product — owner</span>
        <span class="d-chip lock">🔒 approve_reply — owner</span>
      </div>
    </div>
  </div>
  <p class="d-cap">Sample day from the demo shop — the tools are the real ones Anna calls. Every send passes your approval gate;
     the 🔒 tools answer to you alone.</p>
</div></section>

<section id="tiers" style="background:rgba(63,217,246,.03); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Ways to hire Anna</h2>
  <p class="sec-sub">Three ways to work with her — a starter price you can see, a growth plan for bigger teams, and a custom build for your own process. No mystery pricing.</p>
  <p class="sec-sub" style="margin-top:-28px;color:var(--ink)"><strong>Worth knowing:</strong> an online-seller VA in the Philippines costs <strong>₱20,000+/month</strong> — Anna starts at <strong>₱1,500/month</strong> (≈ ₱50 a day) and never misses a buyer message.</p>
  <div class="p-grid">
    <article class="p-card">
      <div class="pill custom">✦ SOLO</div>
      <div class="p-head"><h3>₱1,500/mo</h3></div>
      <div class="p-role">≈ ₱50 a day · one shop, one seller</div>
      <p class="p-desc">Your first AI hire — listing doctor plus reply drafts for one shop.</p>
      <ul class="p-specs">
        <li>Listing scores + fix lists, unlimited</li>
        <li>Buyer-reply drafts in your approval queue</li>
        <li>Live in days</li>
      </ul>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Get your exact quote</a>
    </article>
    <article class="p-card">
      <div class="pill live">● GROWTH</div>
      <div class="p-head"><h3>₱3,500/mo</h3></div>
      <div class="p-role">≈ ₱117 a day · team &amp; multi-shop</div>
      <p class="p-desc">Anna covering every shop and every admin on your team.</p>
      <ul class="p-specs">
        <li>Multiple shops and platforms</li>
        <li>Batch listing audits for the whole catalog</li>
        <li>Approval queue per teammate</li>
      </ul>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Get your exact quote</a>
    </article>
    <article class="p-card">
      <div class="pill soon">✦ CUSTOM</div>
      <div class="p-head"><h3>Quote</h3></div>
      <div class="p-role">Commission a build</div>
      <p class="p-desc">Have a selling process nobody else has? Anna can be trained on exactly how you work.</p>
      <ul class="p-specs">
        <li>Built on your process and your data</li>
        <li>Same 24/7 brain as the family</li>
        <li>Starts with one chat with Johnny</li>
      </ul>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Commission yours</a>
    </article>
  </div>
  <p class="p-note">₱1,500/mo ≈ ₱50 a day. Lock the 12-month plan and you save 2 months (₱15,000/year).
     CUSTOM is quoted by RM Que after one chat — every shop is a little different, and we price honestly.</p>
</div></section>

<section id="faq"><div class="wrap">
  <h2 class="sec">FAQ</h2>
  <p class="sec-sub">Quick answers before you even ask.</p>
  <details><summary>Will Anna message my buyers without me?</summary><p>Never. Everything she writes lands
    in your approval queue first. She proposes, you decide — nothing is sent until you tap approve.</p></details>
  <details><summary>Which platforms does she know?</summary><p>The Philippine selling world — Shopee, Lazada,
    Facebook Marketplace and TikTok shops — with the categories, buyer habits and COD ritual included.</p></details>
  <details><summary>Will buyers know she's AI?</summary><p>Your approved replies go out under your name — Anna
    is your copilot, not a fake version of you. And if a buyer asks, honesty is the policy, always.</p></details>
  <details><summary>Can she speak Taglish?</summary><p>Naturally — po at opo included. She drafts in English
    when the buyer switches, and in straight Tagalog when they prefer it.</p></details>
  <details><summary>How fast can she start?</summary><p>Days, not months. We point her at your shop, calibrate
    the analyzer to your categories, then walk your first week of drafts with you.</p></details>
  <details><summary>I already have a VA. Why Anna?</summary><p>Keep them — Anna drafts while you sleep, your VA
    sends with judgment. Or let Anna carry the 2&nbsp;am &ldquo;still available po?&rdquo; messages so nobody wakes up for them.</p></details>
</div></section>

<section><div class="wrap"><div class="final">
  <h2 class="sec">Your buyers are messaging right now</h2>
  <p class="sec-sub">Give your shop a copilot that grades every listing and drafts every reply — you keep the final word on everything.</p>
  <div class="hero-btns" style="margin-top:22px">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Telegram — hire Anna via Johnny</a>
    <a class="btn ghost" href="/tandem/">Meet the Tandem — Sofia + Johnny</a>
  </div>
</div></div></section>
"""
    return page_shell(
        path="/anna/",
        title="Anna — Seller Copilot for Online Sellers | RM Que AI AutoBots",
        desc="Anna grades your product listings and drafts your buyer replies — you approve everything before it sends. For Shopee, Lazada, FB Marketplace and TikTok sellers. Hire her via Johnny.",
        og_title="Anna — the Seller Copilot That Never Sends Without You",
        og_desc="Listing scores, fix lists and ready-to-approve buyer replies for your online shop. PH-built, Taglish-ready.",
        nav_links='<a href="/">Home</a><a href="#skills">What She Does</a><a href="#dashboard">Dashboard</a><a href="#tiers">Ways to Hire</a><a href="/tandem/">The Tandem</a>',
        body=body)


def build_johnny() -> str:
    """Johnny's sales page — the AI sales agent pitch (Telegram door, tiers via quote)."""
    body = f"""
<header class="hero" id="top"><div class="wrap">
  <div class="eyebrow">AI Sales Agent — live today</div>
  <h1>Johnny Sells While <span class="glow">You Sleep</span></h1>
  <p>He qualifies every lead, answers the hard questions, follows up until YES and hands you
     warm, ready buyers — on Telegram and Messenger, 24/7.
     The agent who sold you this page? Him.</p>
  <div class="hero-btns">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Chat Johnny — try to waste his time</a>
    <a class="btn ghost" href="/sofia/">Need the phone answered? Meet Sofia →</a>
  </div>
</div>
  <div class="hero-floor" aria-hidden="true"></div>
</header>

<div class="wrap"><div class="strip">
  <div><b>24/7</b>selling, no shifts</div>
  <div><b>1 min</b>typical first reply</div>
  <div><b>0</b>leads left on read</div>
  <div><b>🇵🇭</b>Taglish-ready, PH-built</div>
</div></div>

<section id="job"><div class="wrap">
  <h2 class="sec">His job description</h2>
  <p class="sec-sub">Not a chatbot with a script — a closer with a quota.</p>
  <div class="why">
    <div class="step"><div class="ico">🎯</div><h3>Qualifies every lead</h3>
      <p>Budget, need, timeline — sorted out before a human ever gets involved.</p></div>
    <div class="step"><div class="ico">💬</div><h3>Answers the hard questions</h3>
      <p>Trained on your products, prices and the objections your customers actually raise.</p></div>
    <div class="step"><div class="ico">🔁</div><h3>Follows up until YES</h3>
      <p>Polite, persistent, tireless — no lead quietly forgotten at the bottom of the inbox.</p></div>
    <div class="step"><div class="ico">🤝</div><h3>Hands you warm buyers</h3>
      <p>Johnny does the chasing; a human closes. You only talk to people who are ready.</p></div>
    <div class="step"><div class="ico">🧠</div><h3>Remembers everyone</h3>
      <p>Every customer's history lives in his memory — not on a sticky note or a dead group chat.</p></div>
    <div class="step"><div class="ico">🌙</div><h3>Works the night shift</h3>
      <p>The 2&nbsp;am inquiry gets the same sharp answer as the 2&nbsp;pm one. Especially the 2&nbsp;am one.</p></div>
  </div>
</div></section>

<section id="console" style="background:rgba(183,156,255,.04); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Inside Johnny's console</h2>
  <p class="sec-sub">Not a chat window — a working sales desk: pipeline, quotes, follow-ups and an approval gate on every send.</p>
  <div class="dash">
    <div class="dash-bar"><span class="dot"></span> johnny · sales console — pipeline <em>Telegram · Messenger · live</em></div>
    <div class="dash-body">
      <div class="dash-tiles">
        <div class="d-tile ok"><b>24/7</b><span>Selling, no shifts</span></div>
        <div class="d-tile ok"><b>1 min</b><span>Typical first reply</span></div>
        <div class="d-tile urgent"><b>0</b><span>Leads left on read</span></div>
        <div class="d-tile ok"><b>0</b><span>Messages sent without your OK</span></div>
      </div>
      <div class="d-bars">
        <h4>Where a week of inquiries lands</h4>
        <div class="d-row"><span>New inquiries</span><div class="d-track"><div class="d-fill" style="width:100%"></div></div><span class="d-val">100%</span></div>
        <div class="d-row"><span>Qualified</span><div class="d-track"><div class="d-fill" style="width:68%"></div></div><span class="d-val">68%</span></div>
        <div class="d-row"><span>Quote sent</span><div class="d-track"><div class="d-fill gold" style="width:41%"></div></div><span class="d-val">41%</span></div>
        <div class="d-row"><span>Closed — you</span><div class="d-track"><div class="d-fill g" style="width:18%"></div></div><span class="d-val">18%</span></div>
      </div>
      <div class="d-card"><b>Outbound desk:</b> 12 follow-ups queued · 3 drafts awaiting your approval ·
        1 warm lead handed to you — <b>Johnny chases, you close</b>. 🤝</div>
      <div class="d-chips">
        <span class="d-chip">price_quote</span>
        <span class="d-chip">pipeline_summary</span>
        <span class="d-chip">drafts_queue</span>
        <span class="d-chip">leads_to_follow_up</span>
        <span class="d-chip">tasks_due</span>
        <span class="d-chip">approve_draft</span>
        <span class="d-chip">dispatch_draft</span>
        <span class="d-chip">save_lead_email</span>
        <span class="d-chip lock">🔒 lead_detail — owner</span>
        <span class="d-chip lock">🔒 import_lead_magnet — owner</span>
      </div>
    </div>
  </div>
  <p class="d-cap">Sample week from the demo pipeline — the tools are the real ones Johnny calls. Outbound never auto-sends:
     he drafts, you approve, then it ships. The 🔒 tools are owner-only.</p>
</div></section>

<section id="proof" style="background:rgba(183,156,255,.04); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">The proof is this conversation</h2>
  <p class="sec-sub">You're one message away from watching an AI agent do his job — on you.</p>
  <div class="johnny">
    <img class="johnny-avatar" src="/agent-avatar.png" alt="Johnny avatar" width="62" height="62">
    <div><h3>Hi, I'm Johnny 👋</h3>
      <p>Every button on this page leads to me. Ask about pricing, timelines, what the agents can do —
         selling you this platform is literally my job. Sige, try mo ako.</p></div>
    <div class="johnny-btns">
      <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Chat Johnny</a>
    </div>
  </div>
</div></section>

<section id="tiers"><div class="wrap">
  <h2 class="sec">Three ways to hire him</h2>
  <p class="sec-sub">No mystery pricing — Johnny quotes your exact build after one chat. Setup + monthly, straight talk.</p>
  <div class="p-grid">
    <article class="p-card">
      <div class="pill custom">✦ STARTER</div>
      <div class="p-head"><h3>One agent, one job</h3></div>
      <div class="p-role">Sales or reception</div>
      <p class="p-desc">Your first AI hire — a single agent doing one job brilliantly.</p>
      <ul class="p-specs">
        <li>Johnny or Sofia, trained on your business</li>
        <li>One channel — Telegram or Messenger</li>
        <li>Live in days, replies in minutes</li>
      </ul>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Get your exact quote</a>
    </article>
    <article class="p-card">
      <div class="pill live">● GROWTH</div>
      <div class="p-head"><h3>The family plan</h3></div>
      <div class="p-role">Sales + reception + ops</div>
      <p class="p-desc">A small team of agents covering the jobs that eat your day.</p>
      <ul class="p-specs">
        <li>Multiple agents on multiple channels</li>
        <li>Live dashboard + instant notifications</li>
        <li>Human handoffs for the big deals</li>
      </ul>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Get your exact quote</a>
    </article>
    <article class="p-card">
      <div class="pill soon">✦ CUSTOM</div>
      <div class="p-head"><h3>A worker built for you</h3></div>
      <div class="p-role">Your process, your data</div>
      <p class="p-desc">Have a repetitive job that eats your whole day? We build the agent for it.</p>
      <ul class="p-specs">
        <li>Built on exactly how you work</li>
        <li>Same 24/7 brain as the family</li>
        <li>Scoped with Johnny, built by RM Que</li>
      </ul>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Scope yours with Johnny</a>
    </article>
  </div>
  <p class="p-note">Every quote is one chat away — setup + monthly, no hidden charges, cancel anytime.</p>
</div></section>

<section id="how"><div class="wrap">
  <h2 class="sec">How buying works</h2>
  <p class="sec-sub">The same three steps every agent in the family went through.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Message Johnny</h3>
      <p>Tell him what your business does and which job eats your day. He scopes it in plain talk — no consultant circus.</p></div>
    <div class="step"><span class="n">2</span><h3>Get a straight quote</h3>
      <p>Setup + monthly, matched to what you actually need. If a build doesn't make sense for you, he'll say so.</p></div>
    <div class="step"><span class="n">3</span><h3>Your agent goes live</h3>
      <p>Trained on your business, live in days, working day and night. You watch it all from your phone.</p></div>
  </div>
</div></section>

<section id="faq"><div class="wrap">
  <h2 class="sec">FAQ</h2>
  <p class="sec-sub">Quick answers before you even ask.</p>
  <details><summary>How much does it cost?</summary><p>Every business needs a different job done, so there's no one
    price — and no mystery pricing either. Tell Johnny what you need and he gives you a straight quote: setup +
    monthly, no hidden charges.</p></details>
  <details><summary>How long until my agent is live?</summary><p>Days, not months. The more it needs to know about
    your business, the more training time — Johnny gives you an honest timeline, not a sales fantasy.</p></details>
  <details><summary>Will my customers know they're talking to AI?</summary><p>The agents introduce themselves as AI
    assistants of your business — honesty is the policy, and it works: customers care that someone answers, not
    whether that someone is human.</p></details>
  <details><summary>Which channels can he work on?</summary><p>Telegram and Messenger today — both doors, same brain, same memory. Your team can also stay reachable on WhatsApp. Ask
    Johnny which mix fits your customers best.</p></details>
  <details><summary>Can he speak Taglish?</summary><p>Naturally — plain Taglish is home turf, English when needed.
    Your customers will feel at home.</p></details>
  <details><summary>What do you need from me?</summary><p>Your products, prices and the way you talk to customers —
    a short onboarding chat is enough to start. The agent learns your business before day one.</p></details>
</div></section>

<section><div class="wrap"><div class="final">
  <h2 class="sec">Your next customer is already messaging</h2>
  <p class="sec-sub">Question is — who answers? One chat with Johnny and your business gets its own closer.</p>
  <div class="hero-btns" style="margin-top:22px">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Telegram — chat Johnny now</a>
    <a class="btn ghost" href="/sofia/">📞 Or meet Sofia, the receptionist</a>
    <a class="btn ghost" href="/tandem/">🤝 Or hire the Sofia + Johnny Tandem</a>
  </div>
  <p class="p-note" style="margin-top:20px">Telegram and Messenger are open today — and our team answers on <a href="{WHATSAPP_URL}" target="_blank" rel="noopener">WhatsApp</a> too. Want to see the whole family first? <a href="/#agents">Meet all the agents →</a></p>
</div></div></section>
"""
    return page_shell(
        path="/johnny/",
        title="Johnny — The AI Sales Agent That Never Sleeps | RM Que AI AutoBots",
        desc="Johnny qualifies leads, answers questions, follows up until YES and hands you warm buyers — on Telegram and Messenger, 24/7. Chat him for an exact quote; the agent selling you this page is one of them.",
        og_title="Johnny — the AI Salesman That Never Sleeps",
        og_desc="Qualifies, pitches, follows up and closes on Telegram & Messenger, 24/7. The agent selling you this platform is one of them.",
        nav_links='<a href="/">Home</a><a href="#job">The Job</a><a href="#console">Console</a><a href="#tiers">Ways to Hire</a><a href="/sofia/">Sofia</a><a href="/tandem/">The Tandem</a>',
        body=body)


def build_tandem() -> str:
    """The Sofia + Johnny 'Front Office Tandem' sales page — the pair sold as
    one product: she answers every call, he works every buying lead to a close.
    Sofia's PH tier prices print as-is; the tandem total is quote-via-Johnny
    (never invent a bundle discount)."""
    body = f"""
<header class="hero" id="top"><div class="wrap">
  <div class="eyebrow">The Front Office Tandem — live today</div>
  <h1>Sofia answers. <span class="glow">Johnny closes.</span></h1>
  <p>Two AI agents working as one front office: Sofia picks up every call 24/7,
     and the moment a caller is a buying lead she hands it straight to Johnny —
     who follows up, qualifies and closes while you run the shop.</p>
  <div class="hero-btns">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Chat Johnny — hire the tandem</a>
    <a class="btn ghost" href="{MESSENGER_URL}" target="_blank" rel="noopener">📞 Hear Sofia — Messenger</a>
  </div>
</div>
  <div class="hero-floor" aria-hidden="true"></div>
</header>

<div class="wrap"><div class="strip">
  <div><b>24/7</b>phone + follow-up</div>
  <div><b>0</b>missed calls left dying</div>
  <div><b>2</b>agents, 1 front office</div>
  <div><b>🇵🇭</b>Taglish-ready, PH-built</div>
</div></div>

<section id="flow"><div class="wrap">
  <h2 class="sec">How the tandem works</h2>
  <p class="sec-sub">The customer only ever does one thing: call the number they already know.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Customer calls your shop</h3>
      <p>Same number on your flyers and Facebook page. Sofia picks up in your shop's name — 2am, Sundays, holidays.</p></div>
    <div class="step"><span class="n">2</span><h3>Sofia does the front desk</h3>
      <p>Greets, qualifies, books the appointment or takes the message — Taglish or English, never a hold tone.</p></div>
    <div class="step"><span class="n">3</span><h3>Buying lead? Instant handoff</h3>
      <p>The moment a caller sounds like a buyer, Sofia hands the lead off — it lands in the sales pipeline and Johnny's chat in seconds.</p></div>
    <div class="step"><span class="n">4</span><h3>Johnny works the lead</h3>
      <p>He follows up — demo, quote, questions answered — until YES or a clear no. No lead waits until Monday.</p></div>
    <div class="step"><span class="n">5</span><h3>You watch it happen</h3>
      <p>Every call, lead and draft sits in one dashboard. You step in only for the approvals that matter.</p></div>
  </div>
</div></section>

<section id="team" style="background:rgba(63,217,246,.03); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Two agents, one front office</h2>
  <p class="sec-sub">Not a chatbot with a phone number — a receptionist and a closer who actually work together.</p>
  <div class="why">
    <div class="step"><div class="ico">🛡️</div><h3>Nothing rings into nothing</h3>
      <p>A missed call is a customer at the next shop. Sofia covers the ~128 hours your staff can't — the tandem covers the rest.</p></div>
    <div class="step"><div class="ico">🤝</div><h3>They hand off like a real team</h3>
      <p>Sofia isn't a voicemail bot: warm buyers get passed with name, business and what they need — Johnny opens knowing the call.</p></div>
    <div class="step"><div class="ico">😎</div><h3>It sells itself</h3>
      <p>This exact tandem sells this platform. You are hiring the same toolbox the salesman uses — the proof is this page.</p></div>
  </div>
</div></section>

<section id="bundle" style="background:rgba(183,156,255,.04); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Hire the tandem</h2>
  <p class="sec-sub">Start with Sofia's phone desk, add the closer, or take the whole front office — one managed setup either way.</p>
  <div class="p-grid" style="max-width:980px;margin:0 auto">
    <article class="p-card">
      <div class="pill custom">✦ PHONE HALF</div>
      <div class="p-head"><h3>₱2,500/mo</h3></div>
      <div class="p-role">Sofia alone — Basic</div>
      <p class="p-desc">Every call answered 24/7 on your own number — bookings, messages, instant alerts.</p>
      <ul class="p-specs">
        <li>Sofia on a PC you already own</li>
        <li>Setup, training &amp; updates included</li>
        <li>Keep your own shop number</li>
      </ul>
      <a class="p-cta" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 DM &ldquo;SOFIA&rdquo; — Basic</a>
    </article>
    <article class="p-card">
      <div class="pill live">● RECOMMENDED</div>
      <div class="p-head"><h3>₱3,000/mo</h3></div>
      <div class="p-role">Sofia alone — Cloud included</div>
      <p class="p-desc">Everything in Basic, plus a cloud safety net so rush-hour calls never wait in line.</p>
      <ul class="p-specs">
        <li>Everything in Basic</li>
        <li>Cloud overflow on busy hours</li>
        <li>Instant owner alerts, kahit brownout</li>
      </ul>
      <a class="p-cta" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 DM &ldquo;SOFIA&rdquo; — Cloud</a>
    </article>
    <article class="p-card">
      <div class="pill custom">✦ THE FULL TANDEM</div>
      <div class="p-head"><h3>Sofia + Johnny</h3></div>
      <div class="p-role">Phone answered + leads closed</div>
      <p class="p-desc">The complete front office — Sofia's call desk plus Johnny working every buying lead to a close. One team, one invoice.</p>
      <ul class="p-specs">
        <li>Everything Sofia's plan includes</li>
        <li>Johnny on Telegram &amp; Messenger, 24/7</li>
        <li>Leads, tasks &amp; drafts in your dashboard</li>
      </ul>
      <a class="p-cta" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Chat Johnny — your exact tandem quote</a>
    </article>
  </div>
  <p class="p-note">Final quote confirmed by RM Que after one short chat — every shop is a little different,
     and we price honestly. Never a made-up bundle number.</p>
</div></section>

<section id="proof"><div class="wrap">
  <h2 class="sec">Why trust the tandem?</h2>
  <p class="sec-sub">Fair question. Here's the honest answer.</p>
  <div class="why">
    <div class="step"><div class="ico">🤖</div><h3>The proof is this conversation</h3>
      <p>Johnny — the AI that sold you this page — is one half of the tandem. Sofía hands him leads every single day.</p></div>
    <div class="step"><div class="ico">🔍</div><h3>Open source</h3>
      <p>Both agents' brains are public (MIT). Nothing hidden, no lock-in — the software runs on hardware you own.</p></div>
    <div class="step"><div class="ico">🎧</div><h3>Hear it yourself</h3>
      <p>A real recorded demo call exists — ask Johnny or DM &ldquo;SOFIA&rdquo; and listen before you decide anything.</p></div>
  </div>
</div></section>

<section id="faq"><div class="wrap">
  <h2 class="sec">FAQ</h2>
  <p class="sec-sub">Quick answers before you even ask.</p>
  <details><summary>Do I need both agents?</summary><p>No — Sofia alone answers your phone from ₱2,500/mo,
    Johnny alone sells on Telegram and Messenger. The tandem is for businesses that lose real money in the
    missed-call pile: the call gets answered <em>and</em> the lead gets worked.</p></details>
  <details><summary>Will my customers know they're AI?</summary><p>Yes — both agents introduce themselves honestly.
    Customers care that someone answers at 2&nbsp;am and someone follows up — not whether that someone is human.</p></details>
  <details><summary>What does the handoff look like?</summary><p>Sofia logs the caller's name, business and what
    they need, and the lead lands instantly in the sales pipeline and Johnny's chat. He opens the conversation
    already knowing the call — the customer never repeats themselves.</p></details>
  <details><summary>Do I keep my own number?</summary><p>Yes — Sofia answers your existing shop number through
    network call forwarding. One dial code to turn on, one to turn off. Your number stays yours.</p></details>
  <details><summary>What does the tandem cost?</summary><p>Sofia's plans print above (₱2,500 Basic / ₱3,000 Cloud);
    the full tandem is one managed invoice — chat Johnny and he scopes your shop and quotes it straight. No
    invented discounts, no hidden fees.</p></details>
  <details><summary>How fast can it start?</summary><p>Days, not months. We train Sofia on your services, connect
    the handoff to Johnny, test the flow with you, then flip the forwarding on together.</p></details>
</div></section>

<section><div class="wrap"><div class="final">
  <h2 class="sec">The front desk answers. The closer closes.</h2>
  <p class="sec-sub">Chat Johnny — the agent selling you this page is one half of the tandem you'd be hiring.</p>
  <div class="hero-btns" style="margin-top:22px">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Telegram — chat Johnny now</a>
    <a class="btn ghost" href="{MESSENGER_URL}" target="_blank" rel="noopener">📞 Messenger — DM &ldquo;SOFIA&rdquo;</a>
  </div>
</div></div></section>
"""
    return page_shell(
        path="/tandem/",
        title="Sofia + Johnny — The Front Office Tandem | RM Que AI AutoBots",
        desc="Sofia answers every call 24/7 and hands buying leads straight to Johnny, the AI closer — one managed front office for your shop. Sofia from ₱2,500/mo; chat Johnny for your exact tandem quote.",
        og_title="The Front Office Tandem — Sofia answers, Johnny closes",
        og_desc="Every call answered 24/7, every buying lead worked to a close. The tandem that sells this platform — hire it for yours.",
        nav_links='<a href="/">Home</a><a href="#flow">The Flow</a><a href="#bundle">The Bundle</a><a href="/sofia/">Sofia</a><a href="/johnny/">Johnny</a>',
        body=body)


def build_backoffice() -> str:
    """The Mila + Kargo 'Back Office Tandem' sales page — the pair sold as one
    product: Kargo tracks stock, purchases and deliveries, Mila turns it all
    into clean books. No printed tiers exist for this pair yet — every quote
    goes through Johnny (never invent a bundle price)."""
    body = f"""
<header class="hero" id="top"><div class="wrap">
  <div class="eyebrow">The Back Office Tandem — live today</div>
  <h1>Kargo counts it. <span class="glow">Mila books it.</span></h1>
  <p>Two AI agents working as one back office: Kargo watches your stock, purchases
     and deliveries as they happen, and Mila turns every movement into clean,
     up-to-date books — so you always know what you really earned this week.</p>
  <div class="hero-btns">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Chat Johnny — hire the tandem</a>
    <a class="btn ghost" href="{JOHNNY_URL}" target="_blank" rel="noopener">📦 Get a quote for your shop</a>
  </div>
</div>
  <div class="hero-floor" aria-hidden="true"></div>
</header>

<div class="wrap"><div class="strip">
  <div><b>1</b>place for stock + books</div>
  <div><b>0</b>lost receipts &amp; mystery losses</div>
  <div><b>2</b>agents, 1 back office</div>
  <div><b>🇵🇭</b>Taglish-ready, PH-built</div>
</div></div>

<section id="flow"><div class="wrap">
  <h2 class="sec">How the tandem works</h2>
  <p class="sec-sub">You only ever do one thing: run the shop. The paper trail runs itself.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Kargo logs the movement</h3>
      <p>Stock in, stock out, purchases, deliveries — every movement captured the moment it happens, in plain chat or a simple sheet.</p></div>
    <div class="step"><span class="n">2</span><h3>Mila turns it into books</h3>
      <p>Sales, costs and COGS recorded automatically — income meets expense, so your profit number is real, not a guess.</p></div>
    <div class="step"><span class="n">3</span><h3>Mismatches get flagged</h3>
      <p>Delivered but not billed? Paid but not delivered? Stock that doesn't add up? Mila catches it and tells you before it becomes a loss.</p></div>
    <div class="step"><span class="n">4</span><h3>You get the picture, weekly</h3>
      <p>A clean summary: what sold, what it cost, what's left, what you earned. Taglish or English, on your phone.</p></div>
    <div class="step"><span class="n">5</span><h3>Records-ready, always</h3>
      <p>Come tax time or loan time, your books are already in order — no shoebox of receipts, no weekend of catching up.</p></div>
  </div>
</div></section>

<section id="team" style="background:rgba(96,165,250,.04); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Two agents, one back office</h2>
  <div class="p-grid" style="max-width:980px;margin:0 auto">
    <article class="p-card">
      <div class="pill live">● IN THE FAMILY</div>
      <div class="p-head"><h3 style="color:#60a5fa">Kargo</h3></div>
      <div class="p-role">Stock &amp; Deliveries Agent</div>
      <p class="p-desc">Keeps count of what you own and what moves through your shop.</p>
      <ul class="p-specs">
        <li>Stock levels, always current</li>
        <li>Purchases &amp; deliveries logged</li>
        <li>Low-stock heads-up before you run out</li>
      </ul>
    </article>
    <article class="p-card">
      <div class="pill custom">✦ IN THE FAMILY</div>
      <div class="p-head"><h3 style="color:#4ade80">Mila</h3></div>
      <div class="p-role">Bookkeeping Agent</div>
      <p class="p-desc">Turns every movement into clean books — income, cost, profit.</p>
      <ul class="p-specs">
        <li>Sales &amp; expenses recorded daily</li>
        <li>Mismatch &amp; loss flags</li>
        <li>Weekly profit summary in Taglish</li>
      </ul>
    </article>
  </div>
  <p class="sec-sub" style="margin-top:18px">Together they close the loop the front office can't: <b style="color:var(--gold,#ffd166)">the money side.</b></p>
</div></section>

<section id="who"><div class="wrap">
  <h2 class="sec">Built for shops that sell things</h2>
  <p class="sec-sub">If goods move through your business, this tandem was built for you.</p>
  <div class="steps">
    <div class="step"><span class="n">🛒</span><h3>Online sellers</h3><p>Shopee, Lazada, TikTok, FB Marketplace — COD, returns and restocks all reconciled.</p></div>
    <div class="step"><span class="n">🏪</span><h3>Sari-sari &amp; retail</h3><p>Know your real daily profit, spot the leaks, and never get surprised by an empty shelf.</p></div>
    <div class="step"><span class="n">📦</span><h3>Distributors &amp; suppliers</h3><p>Deliveries, consignment and receivables tracked from truck to book entry.</p></div>
  </div>
</div></section>

<section id="faq"><div class="wrap">
  <h2 class="sec">Questions, answered</h2>
  <details><summary>Do I need to change how I record things now?</summary><p>No — the tandem adapts to
    what you already do. Chat updates, photos of receipts, a simple sheet — Kargo and Mila work with
    your current habit and take over the organizing.</p></details>
  <details><summary>Will my customers know they're AI?</summary><p>Yes — both agents introduce themselves honestly.
    And this tandem mostly works <em>for you</em>, behind the counter — your customers keep dealing with you.</p></details>
  <details><summary>Can it work with my Front Office tandem?</summary><p>Beautifully. Sofia and Johnny win the sale on the
    front side; Kargo and Mila record it and keep the books true on the back side. One family, full loop.</p></details>
  <details><summary>What does the tandem cost?</summary><p>Every shop's flow is different, so this pair is quoted —
    chat Johnny, he scopes your operation and quotes it straight. No invented discounts, no hidden fees.</p></details>
  <details><summary>How fast can it start?</summary><p>Days, not months. We map your stock flow, connect Mila's books,
    test one week with you, then go live.</p></details>
  <details><summary>Is my financial data safe?</summary><p>Your books stay yours — approval-gated by design:
    nothing is recorded or sent without the workflow you set, and you can export everything anytime.</p></details>
</div></section>

<section><div class="wrap"><div class="final">
  <h2 class="sec">The shelf counts itself. The books balance themselves.</h2>
  <p class="sec-sub">Chat Johnny — the agent selling you this page scopes your shop and quotes the tandem straight.</p>
  <div class="hero-btns" style="margin-top:22px">
    <a class="btn" href="{JOHNNY_URL}" target="_blank" rel="noopener">💬 Telegram — chat Johnny now</a>
    <a class="btn ghost" href="/tandem/">See the Front Office Tandem →</a>
  </div>
</div></div></section>
"""
    return page_shell(
        path="/backoffice/",
        title="Mila + Kargo — The Back Office Tandem | RM Que AI AutoBots",
        desc="Kargo tracks your stock, purchases and deliveries; Mila turns it all into clean, up-to-date books — one back office for shops that sell things. Chat Johnny for your quote.",
        og_title="The Back Office Tandem — Kargo counts it, Mila books it",
        og_desc="Stock, deliveries and clean books in one place — the AI back office for PH shops that sell physical goods.",
        nav_links='<a href="/">Home</a><a href="#flow">The Flow</a><a href="#team">The Pair</a><a href="/tandem/">Front Office</a><a href="/anna/">Anna</a>',
        body=body)


def build_privacy() -> str:
    """Privacy policy — required by Meta before an app can switch to Live mode."""
    body = f"""
<header class="hero hero-sub"><div class="wrap">
  <p class="eyebrow">Legal</p>
  <h1>Privacy Policy</h1>
  <p class="sec-sub">{BRAND_NAME} · Effective December 18, 2026</p>
</div></header>

<section><div class="wrap"><div class="cards" style="grid-template-columns:1fr">
  <div class="card">
    <h3>What we collect</h3>
    <p>When you message our AI agents (Sofia, Johnny, Rico) on WhatsApp, Messenger, Instagram or Telegram, we receive the details you choose to share in that conversation: your name, profile identifier, phone number, and the content of your messages. We also keep a short transcript so the agents remember your quotes, demos and requests.</p>
  </div>
  <div class="card">
    <h3>How we use it</h3>
    <p>Only to answer you, prepare quotes and demos, and follow up on the services you asked about. We never sell your information, and we don't use it for advertising.</p>
  </div>
  <div class="card">
    <h3>Third-party services</h3>
    <p>Our agents run on the Meta platforms (WhatsApp, Messenger, Instagram), Telegram, and AI language services (Groq, Inc.) that process message text to generate replies. Each provider handles data under its own policy.</p>
  </div>
  <div class="card">
    <h3>Retention &amp; your choices</h3>
    <p>Chat transcripts are kept only as long as needed to serve you. You can ask us to view or delete your data at any time — message the same agent you talked to, or contact us on Messenger and say &ldquo;delete my data&rdquo;.</p>
  </div>
  <div class="card">
    <h3>Contact</h3>
    <p>RM Que — International Business Platform · Messenger: <a href="{MESSENGER_URL}" target="_blank" rel="noopener">{MESSENGER_URL}</a> · Telegram: <a href="{JOHNNY_URL}" target="_blank" rel="noopener">@{JOHNNY_HANDLE}</a></p>
  </div>
</div></div></section>
"""
    return page_shell(
        path="/privacy/",
        title="Privacy Policy | RM Que AI AutoBots",
        desc="How RM Que AI AutoBots collects, uses and protects the details you share with our AI agents on WhatsApp, Messenger, Instagram and Telegram.",
        og_title="Privacy Policy — RM Que AI AutoBots",
        og_desc="What we collect, how we use it, and how to have your data deleted.",
        nav_links='<a href="/">Home</a><a href="/sofia/">Sofia</a><a href="/johnny/">Johnny</a>',
        body=body)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build())
    print("built public/index.html")
    for sub, fn in (("sofia", build_sofia), ("johnny", build_johnny), ("anna", build_anna), ("tandem", build_tandem), ("backoffice", build_backoffice), ("privacy", build_privacy)):
        d = OUT.parent / sub
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(fn())
        print(f"built public/{sub}/index.html")
    for name in ("logo.jpg", "hero.mp4", "hero-poster.jpg", "og.jpg", AVATAR):
        src = here / name
        if src.exists():
            (OUT.parent / name).write_bytes(src.read_bytes())
            print(f"copied {name} → public/")
        else:
            print(f"⚠ missing asset: {name}")
    fdir = here / "fonts"
    if fdir.is_dir():
        fdir_out = OUT.parent / "fonts"
        fdir_out.mkdir(exist_ok=True)
        for f in sorted(fdir.glob("*.woff2")):
            (fdir_out / f.name).write_bytes(f.read_bytes())
        print(f"copied {len(list(fdir.glob('*.woff2')))} woff2 fonts → public/fonts/")
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes)")
