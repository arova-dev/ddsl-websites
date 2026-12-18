#!/usr/bin/env python3
"""Build the two DDSL websites from one source.
Usage: python3 build.py OUT_DIR
  -> OUT_DIR/ddslgroup.co.uk   commercial site (builders, developers, contractors)
  -> OUT_DIR/ddsldevon.co.uk   homeowner site
Each folder is a complete static site: upload it to its own host / domain."""
import html, json, os, shutil, sys
from content import SITE, TRADES, HOME_OFFERS, HOME_CLUB, TRADE_OFFERS, PROBLEMS, NEWSLETTER

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out"))
E = html.escape
S = SITE
K = {}        # the site being built: set by build()
PAGES = []


def tel(n):
    return "tel:+44" + n.replace(" ", "")[1:]


def host(u):
    return u.split("//", 1)[1].replace("www.", "")


def mark_svg(cls="hero-mark"):
    return (f'<svg class="{cls}" viewBox="0 0 102 100" aria-hidden="true" focusable="false">'
            '<rect class="b" x="0" y="0" width="44" height="100"/>'
            '<path d="M52 0 A50 50 0 0 1 52 100 Z" fill="#FF5A2E"/></svg>')


# ---------------------------------------------------------------- frame
def header(r, cur):
    def a(href, label, key):
        c = ' aria-current="page"' if key == cur else ""
        return f'<a href="{r}{href}"{c}>{label}</a>'
    if K["key"] == "group":
        nav = a("offers.html", "Offers", "offers") + a("contact.html", "Contact", "contact") + f'<a href="{S["devon"]}/">Your home ↗</a>'
        sub = "".join(f'<a class="sub" href="{r}offers.html#{o["id"]}">{o["name"]}</a>' for o in TRADE_OFFERS)
        panel = f'<a href="{r}offers.html">Offers</a>{sub}<a href="{r}contact.html">Contact</a><a href="{S["devon"]}/">For your home: {host(S["devon"])} ↗</a>'
    else:
        nav = a("index.html#offers", "Offers", "x") + a("index.html#club", "Home Club", "x") + a("index.html#top-coat", NEWSLETTER["name"], "x") + a("contact.html", "Contact", "contact")
        sub = "".join(f'<a class="sub" href="{r}index.html#{o["id"]}">{o["name"]}</a>' for o in HOME_OFFERS)
        panel = (f'<a href="{r}index.html#offers">Offers</a>{sub}<a href="{r}index.html#club">The Home Club</a>'
                 f'<a href="{r}index.html#top-coat">{NEWSLETTER["name"]} newsletter</a><a href="{r}contact.html">Contact</a>'
                 f'<a href="{S["group"]}/">Builders: {host(S["group"])} ↗</a>')
    panel += (f'<a href="{tel(S["alan_tel"])}">Prices: call Alan {S["alan_tel"]}</a><a href="{tel(S["neil_tel"])}">Surveys: call Neil {S["neil_tel"]}</a>'
              f'<a class="btn" href="{r}contact.html">Get a price →</a>')
    ribbon = ('<div class="preview">PREVIEW · prices and guarantees are proposals until DDSL confirms them</div>') if S["preview"][K["key"]] else ""
    return f'''<a class="skip" href="#main">Skip to content</a>{ribbon}
<header class="hdr"><div class="wrap">
<a class="logo" href="{r}index.html" aria-label="{K["brand"]} home"><img src="{r}assets/img/logo-reversed.svg" alt="DDSL · Decorating &amp; Drylining Solutions" width="147" height="54"></a>
<nav class="nav" aria-label="Main">{nav}<a class="tel" href="{tel(S["alan_tel"])}" title="Call Alan for a price">Prices {S["alan_tel"]}</a><a class="btn sm" href="{r}contact.html">Get a price →</a></nav>
<details class="menu"><summary>Menu</summary><nav class="panel" aria-label="Mobile">{panel}</nav></details>
</div></header>'''


def crosslink():
    if K["key"] == "group":
        return f'''<section class="xsite"><div class="wrap"><p><b>Work on your own home?</b> Rooms, exteriors, bathrooms and kitchens at a fixed price.</p><a class="btn" href="{S["devon"]}/">Visit {host(S["devon"])} →</a></div></section>'''
    return f'''<section class="xsite"><div class="wrap"><p><b>Housebuilder, developer or contractor?</b> Five interior trades, one package, one invoice.</p><a class="btn" href="{S["group"]}/">Visit {host(S["group"])} →</a></div></section>'''


def footer(r):
    boards = "".join(f'<i class="{c}"></i>' for c in ["", "", "s", "", "", "", "", "k", "", "", "", ""])
    ho = "".join(f'<li><a href="{S["devon"]}/#{o["id"]}">{o["name"]}</a></li>' for o in HOME_OFFERS)
    tr = "".join(f'<li><a href="{S["group"]}/offers.html#{o["id"]}">{o["name"]}</a></li>' for o in TRADE_OFFERS)
    addr = ", ".join(S["address"])
    return f'''{crosslink()}<footer class="ftr">
<div class="boards" aria-hidden="true">{boards}</div>
<div class="wrap cols">
<div><img src="{r}assets/img/logo-reversed.svg" alt="DDSL" width="190" height="70" style="margin-left:-12px">
<p class="tag">Straight walls.<br><span>Smooth finish.</span></p>
<p>Interiors done properly, across North Devon and beyond, from Barnstaple.</p></div>
<div><h4>For your home</h4><ul>{ho}<li><a href="{S["devon"]}/#club">The Home Club</a></li><li><a href="{S["devon"]}/#top-coat">{NEWSLETTER["name"]} newsletter</a></li></ul></div>
<div><h4>For builders</h4><ul>{tr}</ul></div>
<div><h4>Talk to us</h4><ul>
<li><b style="color:var(--white);font-weight:600">Alan Christie</b> · prices<br><a class="mono" href="{tel(S["alan_tel"])}">{S["alan_tel"]}</a><br><a href="mailto:{S["alan_email"]}">{S["alan_email"]}</a></li>
<li style="margin-top:14px"><b style="color:var(--white);font-weight:600">Neil Parkin</b> · surveys and sites<br><a class="mono" href="{tel(S["neil_tel"])}">{S["neil_tel"]}</a><br><a href="mailto:{S["email"]}">{S["email"]}</a></li></ul></div>
</div>
<div class="wrap legal">
<p>{S["legal"]} · Registered in England and Wales, company no. {S["company_no"]} · VAT no. {S["vat"]}</p>
<p>Registered office: {addr} · <a href="{r}privacy.html">Privacy</a> · No cookies, no tracking.</p>
</div></footer>'''


def jsonld():
    return json.dumps({
        "@context": "https://schema.org", "@type": "GeneralContractor" if K["key"] == "group" else "HomeAndConstructionBusiness",
        "name": S["legal"], "alternateName": K["brand"], "url": K["url"] + "/",
        "telephone": "+44" + S["alan_tel"].replace(" ", "")[1:], "email": S["alan_email"],
        "logo": K["url"] + "/assets/img/icon-512.png", "image": K["url"] + "/assets/img/og.png",
        "address": {"@type": "PostalAddress", "streetAddress": "Unit 1A, Onyx Business Park, Enterprise Road",
                    "addressLocality": "Barnstaple", "postalCode": "EX31 3ZD", "addressCountry": "GB"},
        "areaServed": ["North Devon", "Torridge", "Devon", "Cornwall"],
        "slogan": "Straight walls. Smooth finish.",
        "sameAs": [S["devon"] + "/" if K["key"] == "group" else S["group"] + "/"],
    })


def page(path, title, desc, body, cur=None, priority="0.7"):
    r = "../" * path.count("/")
    url = K["url"] + "/" + ("" if path == "index.html" else path)
    full_title = title if path == "index.html" else f"{title} · {K['brand']}"
    doc = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#14213D">
<meta property="og:type" content="website"><meta property="og:site_name" content="{K["brand"]}">
<meta property="og:title" content="{E(full_title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{K["url"]}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}assets/img/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/Bricolage-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
{'<script type="application/ld+json">' + jsonld() + '</script>' if path in ("index.html", "contact.html") else ""}
</head>
<body>
{header(r, cur)}
<main id="main">
{body.replace("{R}", r)}
</main>
{footer(r)}
{FS_JS.replace("data-thanks", "data-thanks") if 'data-fs="1"' in body else ""}
</body>
</html>
'''
    doc = doc.replace('data-fs="1"', f'data-fs="1" data-thanks="{r}thanks.html"')
    out = os.path.join(K["out"], path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)
    if path not in ("404.html", "thanks.html"):
        PAGES.append((url, priority))


# ---------------------------------------------------------------- parts
def cta(head="Let's price it.", sub=None):
    sub = sub or f"Call Alan for a price, or send us the details. {S['reply']}"
    return f'''<section class="cta"><div class="wrap">
<div><h2>{head}</h2><p>{sub}</p></div>
<div class="acts"><a class="btn ink" href="{{R}}contact.html">Get a price</a>
<a class="btn ghost" href="{tel(S["alan_tel"])}">Alan {S["alan_tel"]}</a></div>
</div></section>'''


def fs_url(form):
    return (S.get("formspree") or {}).get(K["key"], {}).get(form)


def form_open(form, subject):
    """Opening <form> tag plus anti-spam field. Formspree if an endpoint is set, else Netlify forms."""
    fs = fs_url(form)
    if fs:
        return (f'<form class="form" name="{form}" method="POST" action="{fs}" data-fs="1">'
                f'<input type="hidden" name="_subject" value="{E(subject)}">'
                '<p class="hp" aria-hidden="true"><label>Leave this empty <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>')
    return (f'<form class="form" name="{form}" method="POST" action="{{R}}{S["form_action"]}" data-netlify="true" netlify-honeypot="bot-field">'
            f'<input type="hidden" name="form-name" value="{form}"><p class="hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>')


FS_JS = """<script>document.querySelectorAll('form[data-fs]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button[type=submit]');if(b){b.disabled=true;b.textContent='Sending…';}
fetch(f.action,{method:'POST',body:new FormData(f),headers:{'Accept':'application/json'}}).then(function(r){if(r.ok){location.href=f.getAttribute('data-thanks');}else{throw 0;}}).catch(function(){if(b){b.disabled=false;b.textContent='Try again';}alert('Sorry, that did not send. Please call Alan on """ + S["alan_tel"] + """.');});});});</script>"""


def quote_form(title="Tell us about the job", intro="The more you tell us, the faster the price."):
    def f(name, label, typ="text", req=True, ac="", opt=False, full=False):
        o = ' <span class="opt">(optional)</span>' if opt else ""
        return (f'<div{" class=full" if full else ""}><label for="q-{name}">{label}{o}</label>'
                f'<input id="q-{name}" name="{name}" type="{typ}"{" required" if req else ""}{f" autocomplete={ac}" if ac else ""}></div>')
    opts = "".join(f"<option>{o['name']}</option>" for o in K["offers"])
    company = f('company', 'Company', ac="organization", opt=K["key"] == "devon", req=K["key"] == "group", full=True)
    ph = "Plots, house types, programme. Drawings can follow by email." if K["key"] == "group" else "Which rooms, rough sizes, when you'd like it done. Photos can follow by email."
    fields = (f('name', 'Your name', ac="name") + f('phone', 'Phone', 'tel', ac="tel") +
              f('email', 'Email', 'email', ac="email") + f('postcode', 'Postcode or town') + company +
              f'<div class="full"><label for="q-offer">What are you after?</label><select id="q-offer" name="offer"><option>Not sure yet</option>{opts}<option>Something else</option></select></div>'
              f'<div class="full"><label for="q-msg">Tell us about it <span class="opt">(optional)</span></label><textarea id="q-msg" name="message" placeholder="{ph}"></textarea></div>')
    return form_open("quote", f"New enquiry from {host(K['url'])}") + f'''
<h3>{title}</h3><p class="mb0">{intro}</p>
<div class="fg">{fields}</div>
<div class="submit"><button class="btn" type="submit">Send it to DDSL</button></div>
<p class="small">{S["reply"]} We only use your details to answer you. See our <a href="{{R}}privacy.html">privacy notice</a>.</p>
</form>
<script>(function(){{var m=location.search.match(/[?&]offer=([^&]+)/);if(!m)return;var v=decodeURIComponent(m[1].replace(/\\+/g,' '));var s=document.getElementById('q-offer');for(var i=0;i<s.options.length;i++)if(s.options[i].text===v)s.selectedIndex=i;}})();</script>'''


def newsletter_form():
    return form_open("newsletter", f"New {NEWSLETTER['name']} sign-up") + f'''
<h3>Get {NEWSLETTER["name"]}</h3><p class="mb0">{NEWSLETTER["tagline"]} Short, useful, once a month.</p>
<div class="fg"><div><label for="n-name">Your name</label><input id="n-name" name="name" required autocomplete="name"></div>
<div><label for="n-email">Email</label><input id="n-email" name="email" type="email" required autocomplete="email"></div>
<div class="full"><label for="n-town">Town or postcode <span class="opt">(optional)</span></label><input id="n-town" name="town"></div></div>
<div class="submit"><button class="btn" type="submit">Sign me up</button></div>
<p class="small">One email a month. Unsubscribe in one click. See our <a href="{{R}}privacy.html">privacy notice</a>.</p>
</form>'''


def newsletter_section(bg="on-mist"):
    parts = "".join(f"<li><b>{a}.</b> {b}</li>" for a, b in NEWSLETTER["parts"])
    return f'''<section class="sec {bg}" id="top-coat"><div class="wrap split">
<div><p class="lab">Our homeowner newsletter</p><h2>{NEWSLETTER["name"]}.</h2><p class="lede">{NEWSLETTER["tagline"]}</p>
<ul class="ticks mt2">{parts}</ul></div>
{newsletter_form()}
</div></section>'''


def offer_block(o, i):
    stack = "".join(f"<li>{x}</li>" for x in o["stack"])
    tiers = ""
    if o.get("tiers"):
        tiers = '<div class="tiers mt2">' + "".join(
            f'<div class="tier {c}"><div class="lab">{n}</div><b>{p}</b><span class="mono">a month</span><ul><li>Response within {resp}</li></ul></div>'
            for n, p, resp, c in o["tiers"]) + "</div>"
    bg = "on-white" if i % 2 == 0 else ""
    q = "?offer=" + o["name"].replace(" ", "+").replace(",", "%2C")
    return f'''<section class="sec offer {bg}" id="{o["id"]}"><div class="wrap">
<div class="ohead"><div><p class="lab">{o["kicker"]}</p><h2 class="mb0">{o["name"]}</h2></div><p class="oprice">{o["price"]}</p></div>
<p class="promise-big">{o["promise"]}</p>
<div class="split mt3">
<div><p class="lab">What you get</p><ul class="ticks">{stack}</ul><p class="muted mb0">{o["bonus"]}</p></div>
<div><div class="guarantee"><div class="lab">The guarantee</div><p>{o["guarantee"]}</p><small>{o["small"]}</small></div>
<div class="acts mt2"><a class="btn ink" href="{{R}}contact.html{q}">Price my {"job" if K["key"] == "devon" else "package"}</a>
<a class="btn ghost dk" href="{tel(S["alan_tel"])}">Call Alan {S["alan_tel"]}</a></div></div>
</div>{tiers}</div></section>'''


def offer_cards(offers, target):
    return "".join(f'''<a class="card link{" skim" if i == 0 else ""}" href="{{R}}{target}#{o["id"]}">
<div class="lab">{o["kicker"]}</div><h3>{o["name"]}</h3><p class="promise">{o["promise"]}</p>
<p class="price">{o["price"]}</p><span class="more">See it</span></a>''' for i, o in enumerate(offers))


def people():
    return f'''<div class="g2 mt3" style="gap:14px">
<div class="person"><h4>Alan Christie</h4><div class="role">Director · prices and programme</div><a href="{tel(S["alan_tel"])}">{S["alan_tel"]}</a><br><a href="mailto:{S["alan_email"]}" style="font-size:15px">{S["alan_email"]}</a></div>
<div class="person"><h4>Neil Parkin</h4><div class="role">Director · surveys and sites</div><a href="{tel(S["neil_tel"])}">{S["neil_tel"]}</a><br><a href="mailto:{S["email"]}" style="font-size:15px">{S["email"]}</a></div>
</div>'''


TORCH = '''<section class="sec on-ink"><div class="wrap g2" style="align-items:center">
<div class="torch" role="img" aria-label="A work light raked along a finished wall"><div class="cap"><b>Torch on</b><span>No shadows.</span></div></div>
<div><p class="lab">The torch test</p><h2>We check it with a light before you do.</h2>
<p>Before you see a finished wall, we rake a work light along it. Anything the light finds, we fix first.</p></div>
</div></section>'''


# ---------------------------------------------------------------- ddslgroup.co.uk
def group_home():
    tiles = "".join(f'<div class="trade {c}"><span class="n">{n}</span><div><h3>{name}</h3><p>{s}</p></div></div>' for n, name, s, c in TRADES)
    pp = "".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in PROBLEMS)
    body = f'''
<section class="hero">{mark_svg()}<div class="wrap">
<p class="lab">Interior contractor · Devon and Cornwall</p>
<h1>Five trades.<span class="sk">One invoice.</span></h1>
<p class="lede">Carpentry, metal framing, drylining, plastering and decoration for housebuilders, developers and contractors. One manager, one programme, and promises with money behind them.</p>
<div class="acts"><a class="btn" href="{{R}}offers.html">See the offers</a><a class="btn ghost" href="{tel(S["alan_tel"])}">Prices: Alan {S["alan_tel"]}</a></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="head-row"><div><p class="lab">Three ways to work with us</p><h2 class="mb0">Offers, not rates.</h2></div>
<p style="max-width:46ch">Every one comes with a written guarantee and a cap you can read.</p></div>
<div class="g3">{offer_cards(TRADE_OFFERS, "offers.html")}</div></div></section>

<section class="sec on-white"><div class="wrap">
<div class="head-row"><div><p class="lab">What we do</p><h2 class="mb0">Five trades. Our own people.</h2></div>
<p class="lede" style="max-width:44ch">Our own carpenters, framers, dryliners, plasterers and decorators. Nobody to blame at the joins, because they are all ours.</p></div>
<div class="trades">{tiles}</div>
</div></section>

<section class="sec on-ink"><div class="wrap split">
<div><p class="lab">Why one package</p><h2>Every complaint is a promise we can write down.</h2></div>
<table class="pp"><thead><tr><th>What goes wrong</th><th>What we promise</th></tr></thead><tbody>{pp}</tbody></table>
</div></section>

<section class="sec"><div class="wrap">
<div class="stats">
<div class="stat"><b>5</b><span>trades under one manager</span></div>
<div class="stat"><b>1</b><span>programme and one invoice per site</span></div>
<div class="stat"><b>48h</b><span>to close a snag on our trades</span></div>
<div class="stat"><b>EX31</b><span>Barnstaple based. On site by 7:30.</span></div>
</div>{people()}</div></section>
{cta("Send us the drawings.", "A price in five working days. Call Alan, or send the details. " + S["reply"])}'''
    page("index.html", "DDSL · Interior contractor in Devon and Cornwall · Five trades, one invoice",
         "Carpentry, metal framing, drylining, plastering and decoration for housebuilders, developers and contractors across Devon and Cornwall. One manager, one programme, one invoice.",
         body, priority="1.0")


def group_offers():
    body = f'''
<section class="hero inner">{mark_svg()}<div class="wrap">
<div class="crumbs"><a href="{{R}}index.html">Home</a> / Offers</div>
<h1>The offers.<span class="sk">In writing.</span></h1>
<p class="lede">Three ways to buy from us. Each with what you get, what it costs and what we pay if we let you down.</p>
</div></section>
<section class="sec"><div class="wrap"><div class="g3">{offer_cards(TRADE_OFFERS, "offers.html")}</div></div></section>
{"".join(offer_block(o, i) for i, o in enumerate(TRADE_OFFERS))}
{TORCH}
{cta("Send us the drawings.", "A price in five working days. " + S["reply"])}'''
    page("offers.html", "Offers for housebuilders and contractors", "One Package, the Rescue Crew and Make Good: interior offers with written guarantees for builders in Devon and Cornwall.", body, cur="offers", priority="0.9")


# ---------------------------------------------------------------- ddsldevon.co.uk
def devon_home():
    club = "".join(f'<div class="card"><h4>{a}</h4><p class="mb0">{b}</p></div>' for a, b in HOME_CLUB)
    tiles = "".join(f'<div class="trade {c}"><span class="n">{n}</span><div><h3>{name}</h3><p>{s}</p></div></div>' for n, name, s, c in TRADES)
    body = f'''
<section class="hero">{mark_svg()}<div class="wrap">
<p class="lab">Homes · North Devon</p>
<h1>Your home.<span class="sk">Done properly.</span></h1>
<p class="lede">Rooms, exteriors, bathrooms and kitchens. Fixed prices, finish dates in writing, and something free with every big job. Genuinely free.</p>
<div class="acts"><a class="btn" href="#offers">See the offers</a><a class="btn ghost" href="{tel(S["alan_tel"])}">Prices: Alan {S["alan_tel"]}</a></div>
</div></section>
<section class="sec" id="offers"><div class="wrap">
<div class="head-row"><div><p class="lab">Four offers</p><h2 class="mb0">Pick your job.</h2></div>
<p style="max-width:46ch">Every one with a fixed price at the survey and a guarantee in writing.</p></div>
<div class="g4">{offer_cards(HOME_OFFERS, "index.html")}</div></div></section>
{"".join(offer_block(o, i) for i, o in enumerate(HOME_OFFERS))}
<section class="sec on-white"><div class="wrap">
<div class="head-row"><div><p class="lab">Our own trades</p><h2 class="mb0">One team. No chasing.</h2></div>
<p class="lede" style="max-width:44ch">Our own carpenters, plasterers and decorators, with trusted local plumbers and electricians. One person to call.</p></div>
<div class="trades">{tiles}</div></div></section>
{TORCH}
<section class="sec on-ink" id="club" style="border-top:1px solid #1D2C4F"><div class="wrap">
<div class="head-row"><div><p class="lab">Free for every customer</p><h2 class="mb0">The DDSL Home Club.</h2></div>
<p style="max-width:46ch">Every customer joins free when we hand over. You stay looked after, and we stay your first call.</p></div>
<div class="g4">{club}</div>
</div></section>
{newsletter_section()}
<section class="sec tight"><div class="wrap">{people()}
<p class="small muted mb0 mt2" style="max-width:none">Guide prices include VAT. Your fixed price is agreed at the survey. Free means free: the paid part of each offer is at our normal price. When you agree work in your home, you have 14 days to change your mind.</p></div></section>
{cta("Let's look at your room.", "A free survey and a fixed price. Call Alan, or send the details. " + S["reply"])}'''
    page("index.html", "DDSL Devon · Rooms, exteriors, bathrooms and kitchens in North Devon",
         "A perfect room in five days. A free hall, stairs and landing with your spring exterior. A free cloakroom with your bathroom, a free utility with your kitchen. Fixed prices from DDSL in Barnstaple.",
         body, priority="1.0")


# ---------------------------------------------------------------- shared pages
def contact():
    addr = "<br>".join(S["address"])
    body = f'''
<section class="hero inner">{mark_svg()}<div class="wrap">
<div class="crumbs"><a href="{{R}}index.html">Home</a> / Get a price</div>
<h1>Get a price.</h1>
<p class="lede">For a price, call Alan on <a href="{tel(S["alan_tel"])}" style="color:var(--white)">{S["alan_tel"]}</a>. For a survey or a site question, call Neil. Or send it below. {S["reply"]}</p>
</div></section>
<section class="sec"><div class="wrap split">
<div class="side">
<div class="person"><h4>Alan Christie</h4><div class="role">Prices · call Alan</div><a href="{tel(S["alan_tel"])}">{S["alan_tel"]}</a><br><a href="mailto:{S["alan_email"]}" style="font-size:15px">{S["alan_email"]}</a></div>
<div class="person"><h4>Neil Parkin</h4><div class="role">Surveys and sites · call Neil</div><a href="{tel(S["neil_tel"])}">{S["neil_tel"]}</a><br><a href="mailto:{S["email"]}" style="font-size:15px">{S["email"]}</a></div>
<div class="box"><div class="lab">Base</div><p>{addr}</p></div>
</div>
{quote_form()}
</div></section>'''
    page("contact.html", "Get a price", f"Get a price from DDSL. Call Alan on {S['alan_tel']}. {S['reply']}", body, cur="contact", priority="0.9")


def who_sees():
    hostname = S["host"][K["key"]]
    if fs_url("quote") or fs_url("newsletter"):
        return (f"This site is hosted by {hostname}. Form submissions are sent through Formspree, which emails them to us. "
                "Both may process data outside the UK under the legal safeguards UK law requires.")
    return (f"Form submissions are received by our website host, {S['form_host']}, which may process them outside the UK "
            "under the legal safeguards UK law requires.")


def privacy():
    nl = (f'<li><b>{NEWSLETTER["name"]}:</b> to send you our monthly email. The legal basis is your consent, which you can withdraw at any time with the unsubscribe link.</li>'
          if K["key"] == "devon" else "")
    body = f'''
<section class="hero inner"><div class="wrap"><div class="crumbs"><a href="{{R}}index.html">Home</a> / Privacy</div><h1>Privacy.</h1>
<p class="lede">What we collect through {host(K["url"])}, why, and what you can ask us to do with it.</p></div></section>
<section class="sec"><div class="wrap prose">
<h2>Who we are</h2><p>{S["legal"]} ("DDSL"), company no. {S["company_no"]}, registered office {", ".join(S["address"])}. DDSL runs {host(S["group"])} and {host(S["devon"])}. Contact us about your data at <a href="mailto:{S["alan_email"]}">{S["alan_email"]}</a> or on {S["alan_tel"]}.</p>
<h2>What we collect</h2><p>Only what you type into a form on this site: your name, phone, email, postcode, company and what you tell us about the job.</p>
<h2>Why, and on what basis</h2><ul><li><b>Quotation requests:</b> to reply to you and price your work. The legal basis is taking steps you have asked for before a contract.</li>{nl}</ul>
<h2>How long we keep it</h2><p>Enquiries: up to 2 years from our last contact, unless you become a customer, in which case we keep job records as the law requires.{" Newsletter: until you unsubscribe." if nl else ""}</p>
<h2>Who sees it</h2><p>DDSL's directors and staff. {who_sees()} We never sell your data.</p>
<h2>Cookies</h2><p>This site sets no cookies and runs no tracking or analytics. Fonts and images are served from this site.</p>
<h2>Your rights</h2><p>You can ask for a copy of your data, ask us to correct or delete it, or object to how we use it. Email us. If you are not happy with our answer, you can complain to the Information Commissioner's Office at ico.org.uk.</p>
<p class="muted">Last updated: December 2026</p>
</div></section>'''
    page("privacy.html", "Privacy notice", f"How DDSL uses the details you send through {host(K['url'])}.", body, priority="0.2")


def thanks():
    body = f'''<section class="hero"><div class="wrap"><p class="lab">Received</p><h1>Thank you.<span class="sk">We're on it.</span></h1>
<p class="lede">{S["reply"]} If it's urgent, call Alan on {S["alan_tel"]}.</p>
<div class="acts"><a class="btn" href="{{R}}index.html">Back to the home page</a></div></div></section>'''
    page("thanks.html", "Thank you", "Thanks for getting in touch with DDSL.", body)


def notfound():
    body = f'''<section class="hero">{mark_svg()}<div class="wrap"><p class="lab">404</p><h1>Not straight.<span class="sk">Not here.</span></h1>
<p class="lede">That page doesn't exist. Try the home page or call {S["alan_tel"]}.</p>
<div class="acts"><a class="btn" href="/index.html">Home page</a></div></div></section>'''
    page("404.html", "Page not found", "Page not found.", body)


SITES = {
    "group": dict(url=S["group"], brand="DDSL", offers=TRADE_OFFERS, pages=[group_home, group_offers]),
    "devon": dict(url=S["devon"], brand="DDSL Devon", offers=HOME_OFFERS, pages=[devon_home]),
}


def build(key):
    K.clear(); K.update(SITES[key]); K["key"] = key
    K["out"] = os.path.join(ROOT, host(K["url"]))
    PAGES.clear()
    if os.path.isdir(K["out"]):
        shutil.rmtree(K["out"])
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(K["out"], "assets"))
    shutil.copy(os.path.join(HERE, "site.css"), os.path.join(K["out"], "assets", "site.css"))
    for f in K["pages"] + [contact, privacy, thanks, notfound]:
        f()
    sm = "".join(f"<url><loc>{u}</loc><priority>{p}</priority></url>" for u, p in PAGES)
    open(os.path.join(K["out"], "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    rob = "User-agent: *\nDisallow: /\n" if S["preview"][K["key"]] else f"User-agent: *\nAllow: /\nSitemap: {K['url']}/sitemap.xml\n"
    open(os.path.join(K["out"], "robots.txt"), "w").write(rob)
    print(f"built {len(PAGES) + 2} pages into {K['out']}")


if __name__ == "__main__":
    for k in SITES:
        build(k)
