"""Builds every page of the Vicky Jacques concepts. Run: python3 tools/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from parts import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def write(path, s):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s)

JS = lambda r: f'<script src="{r}assets/js/site.js"></script>'
B = BIZ

# ---------------- LINK PAGE ----------------
link_css = '''<style>
body{background:radial-gradient(120% 80% at 50% 0%,#244070 0%,#13233f 55%,#0b1527 100%);color:#fff;min-height:100vh}
.lp{max-width:460px;margin:0 auto;padding:36px 18px 10px;text-align:center}
.lp .portrait{width:150px;margin:0 auto 18px;border:3px solid var(--gold);aspect-ratio:1;border-radius:50%}.lp .portrait figcaption{display:none}
.lp h1{font-size:44px}.lp .role{color:var(--gold);font:600 11px var(--sans);letter-spacing:.3em;text-transform:uppercase;margin-top:8px}
.lp .tag{color:#c7cfdd;margin:14px auto 22px;max-width:330px}
.lp .stats{justify-content:center;gap:22px;margin-bottom:26px}.lp .stats b{color:#fff;font-size:28px}.lp .stats span{color:#9fabc0}
.links{display:grid;gap:12px}.links .btn{width:100%;padding:17px;font-size:16px;justify-content:space-between}
.links .btn::after{content:"→";opacity:.6}
.links .btn.light{border-color:rgba(200,164,92,.45)}
.sold h2{font-size:26px;margin:30px 0 12px}.sold .row{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px;text-align:left}
.sold .listing{flex:0 0 220px;scroll-snap-align:start;color:var(--ink)}.sold .listing .pr{font-size:22px}
.icons{display:flex;justify-content:center;gap:14px;margin:26px 0 10px}.icons a{width:50px;height:50px;border-radius:50%;display:grid;place-items:center;border:1.5px solid rgba(200,164,92,.6);color:var(--gold)}
.lp .legal{justify-content:center;text-align:left;color:#9fabc0;margin-top:20px}.credit{color:#7d8aa3}
dialog{color:var(--ink)}
</style>'''
link = head("Vicky Jacques | REALTOR® Links", "../", extra=link_css) + concept_bar("../") + f'''
<main class="lp">
{portrait()}
<h1>Vicky Jacques</h1><p class="role">REALTOR® · {esc(B['brokerage'])}</p>
<p class="tag">{esc(B['tagline'])}</p>
{stats_html()}
<nav class="links">
<a class="btn gold" href="#" data-open="value">What's my home worth?</a>
<a class="btn light" href="#" data-open="search">Homes for sale</a>
<a class="btn light" href="#" data-open="buyer">First-time buyer? Start here</a>
<a class="btn light" href="#" data-open="talk">Book a free consult</a>
<a class="btn light" href="sms:{B['tel']}">Text Vicky</a>
</nav>
<section class="sold"><h2>Recently sold</h2><div class="row">{listings_html(only=["Sold"], prefix="s")}</div></section>
<div class="icons"><a href="{B['ig']}" target="_blank" rel="noopener" aria-label="Instagram">{IG_ICON}</a><a href="tel:{B['tel']}" aria-label="Call">{PHONE_ICON}</a><a href="mailto:{B['email']}" aria-label="Email">{MAIL_ICON}</a></div>
{legal()}
</main>
<dialog id="value"><button class="x" aria-label="Close">×</button><div class="in"><h3>What's your home worth?</h3><p class="lead" style="font-size:15px;margin-bottom:16px">A real market analysis from Vicky, not an online guess. Free, no pressure.</p>{value_form()}</div></dialog>
<dialog id="search"><button class="x" aria-label="Close">×</button><div class="in"><h3>Featured homes</h3><p class="lead" style="font-size:15px;margin-bottom:16px">Ask about any home in the Triangle, even if it's not listed here.</p><div class="listings">{listings_html(only=["For sale","Pending"], prefix="d")}</div></div></dialog>
<dialog id="buyer"><button class="x" aria-label="Close">×</button><div class="in"><h3>Your first home, step by step</h3><p class="lead" style="font-size:15px;margin-bottom:18px">Here's how buying with Vicky works.</p>{steps_html(BUY_STEPS)}<p style="margin-top:20px"><a class="btn" href="#" onclick="this.closest('dialog').close();document.getElementById('talk').showModal();return false">Book a free strategy call</a></p></div></dialog>
<dialog id="talk"><button class="x" aria-label="Close">×</button><div class="in"><h3>Let's talk</h3><p class="lead" style="font-size:15px;margin-bottom:16px">Tell Vicky a little about your plans.</p>{contact_form()}</div></dialog>
{CREDIT}{JS("../")}</body></html>'''
write("link/index.html", link)

# ---------------- ONE-PAGER ----------------
op_css = '''<style>
.top{position:sticky;top:0;z-index:20;background:rgba(250,247,242,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:76px}
.top nav{display:flex;gap:26px;align-items:center}.top nav a{text-decoration:none;font-size:14px;font-weight:500}.top nav a:hover{color:var(--gold-d)}
.top .btn{padding:10px 18px;font-size:14px}
section{padding:90px 0}.sec-h{max-width:640px;margin-bottom:40px}.sec-h h2{font-size:clamp(36px,4.5vw,54px);color:var(--navy);margin-top:10px}.sec-h .lead{margin-top:12px}
.hero{padding:60px 0 80px}.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:60px;align-items:center}
.hero h1{font-size:clamp(46px,6.4vw,84px);color:var(--navy);margin:14px 0 18px}.hero h1 em{color:var(--gold-d)}
.hero .cta{display:flex;gap:12px;margin:28px 0 36px;flex-wrap:wrap}
.split{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.split .card{border-radius:22px;padding:40px;background:#fff;border:1px solid var(--line)}
.split .card.dark{background:var(--navy);color:#fff;border:0}.split .card.dark h3{color:#fff}.split .card.dark .step h4{color:var(--gold)}.split .card.dark .step p{color:#c7cfdd}
.split h3{font-size:40px;color:var(--navy);margin:8px 0 22px}
.split .btn{margin-top:26px}
.value{background:var(--navy);color:#fff}.value .wrap{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:center}
.value h2{font-size:clamp(38px,4.6vw,58px)}.value .lead{color:#c7cfdd;margin-top:16px}.value .form{background:#fff;padding:30px;border-radius:20px}
.about .wrap{display:grid;grid-template-columns:.8fr 1.2fr;gap:70px;align-items:center}.about p+p{margin-top:14px}.about blockquote{font:500 30px/1.25 var(--serif);color:var(--navy);margin:0 0 22px;border-left:3px solid var(--gold);padding-left:20px}
.money .wrap{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.contact{background:var(--sand)}.contact .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:60px}
.contact .ways a{display:flex;gap:12px;align-items:center;text-decoration:none;font-size:18px;margin:14px 0;color:var(--navy)}
.foot{background:#0b1527;color:#c7cfdd;padding:40px 0}.foot .wrap{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center}
@media(max-width:900px){.hero .wrap,.split,.value .wrap,.about .wrap,.money .wrap,.contact .wrap{grid-template-columns:1fr}.top nav a:not(.btn){display:none}.hero .portrait{max-width:340px}}
</style>'''
one = head("Vicky Jacques | REALTOR® · Raleigh-Durham", "../", extra=op_css) + concept_bar("../") + f'''
<header class="top"><div class="wrap">{brand("#")}<nav><a href="#buy-sell">Buy &amp; Sell</a><a href="#homes">Homes</a><a href="#areas">Areas</a><a href="#about">About</a><a class="btn" href="#contact">Let's talk</a></nav></div></header>
<section class="hero"><div class="wrap"><div>
<span class="eyebrow">Raleigh · Durham · Clayton · Goldsboro</span>
<h1>Your next move, <em>made with intention.</em></h1>
<p class="lead">I'm Vicky, a REALTOR® and investor helping Triangle families buy, sell and build wealth through real estate, one honest conversation at a time.</p>
<div class="cta"><a class="btn" href="#contact">Book a free consult</a><a class="btn ghost" href="#value">What's my home worth?</a></div>
{stats_html()}</div>{portrait()}</div></section>

<section id="buy-sell" style="padding-top:20px"><div class="wrap"><div class="split">
<div class="card"><span class="eyebrow">Buying</span><h3>Find the one</h3>{steps_html(BUY_STEPS[:4])}<a class="btn" href="#contact">Start my home search</a></div>
<div class="card dark"><span class="eyebrow">Selling</span><h3>Sell for more</h3>{steps_html(SELL_STEPS[:4])}<a class="btn gold" href="#value">Get my home value</a></div>
</div></div></section>

<section id="homes" style="padding-top:20px"><div class="wrap"><div class="sec-h"><span class="eyebrow">Featured homes</span><h2>On the market and recently sold</h2></div>
<div class="listings">{listings_html(prefix="o")}</div></div></section>

<section class="value" id="value"><div class="wrap"><div><span class="eyebrow" style="color:var(--gold)">Thinking of selling?</span><h2>Find out what your home is really worth.</h2>
<p class="lead">Online estimates miss upgrades, location and what buyers are paying right now. Vicky will send a real comparative market analysis within 24 hours. Free, and no pressure.</p></div>{value_form()}</div></section>

<section id="areas"><div class="wrap"><div class="sec-h"><span class="eyebrow">Where I work</span><h2>Neighborhoods I know by heart</h2></div><div class="areas">{areas_html()}</div></div></section>

<section class="about" id="about" style="background:#fff"><div class="wrap">{portrait("Second photo: Vicky at a showing")}<div>
<span class="eyebrow">Meet Vicky</span><h2 style="font-size:clamp(38px,4.6vw,56px);color:var(--navy);margin:10px 0 24px">Why I do this</h2>
<blockquote>“I watched my parents lose their home in 2008. Now I make sure my clients never feel that helpless.”</blockquote>
{"".join(f"<p>{esc(p)}</p>" for p in STORY)}</div></div></section>

<section><div class="wrap"><div class="sec-h"><span class="eyebrow">Client love</span><h2>5.0 stars from 16 reviews</h2></div><div class="reviews">{reviews_html()}</div></div></section>

<section class="money" style="padding-top:0"><div class="wrap"><div class="sec-h" style="margin:0"><span class="eyebrow">Plan your budget</span><h2>What could your monthly payment be?</h2><p class="lead">Play with the numbers, then let's talk about programs for first-time buyers that can lower your down payment.</p></div>{calc()}</div></section>

<section class="contact" id="contact"><div class="wrap"><div><span class="eyebrow">Let's talk</span><h2 style="font-size:clamp(38px,4.6vw,56px);color:var(--navy);margin:10px 0 18px">Ready when you are.</h2>
<p class="lead">Buying, selling or just curious about the market, reach out. Vicky answers every message personally.</p>
<div class="ways"><a href="tel:{B['tel']}">{PHONE_ICON}{esc(B['phone'])}</a><a href="mailto:{B['email']}">{MAIL_ICON}{esc(B['email'])} <span class="sample">placeholder</span></a><a href="{B['ig']}" target="_blank" rel="noopener">{IG_ICON}{esc(B['ig_handle'])}</a></div></div>
<div style="background:#fff;padding:30px;border-radius:20px">{contact_form()}</div></div></section>
<footer class="foot"><div class="wrap">{brand("#", "#fff")}{legal()}</div></footer>
{CREDIT}{JS("../")}</body></html>'''
write("one-page/index.html", one)

# ---------------- FULL SITE ----------------
full_css = '''<style>
body{background:#fff}
.hdr{background:var(--navy);color:#fff;position:sticky;top:0;z-index:30}
.hdr .wrap{display:flex;align-items:center;justify-content:space-between;height:80px}
.hdr nav{display:flex;gap:4px;align-items:center}.hdr nav a{color:#dfe5ef;text-decoration:none;font-size:14px;font-weight:500;padding:8px 14px;border-radius:999px}
.hdr nav a:hover,.hdr nav a.on{color:var(--gold)}.hdr nav .btn{margin-left:10px;padding:10px 20px;color:var(--navy)}
.menu-btn{display:none;background:none;border:1px solid rgba(255,255,255,.4);color:#fff;border-radius:8px;padding:8px 12px;font:600 14px var(--sans)}
.phero{background:linear-gradient(180deg,var(--navy),var(--navy2));color:#fff;padding:80px 0 90px;position:relative;overflow:hidden}
.phero::after{content:"";position:absolute;right:-120px;bottom:-200px;width:520px;height:520px;border:1px solid rgba(200,164,92,.35);border-radius:50%}
.phero h1{font-size:clamp(44px,6vw,78px);max-width:760px;margin-top:12px}.phero .lead{color:#c7cfdd;max-width:600px;margin-top:16px}
.home-hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:60px;align-items:center;position:relative;z-index:1}
.home-hero .stats b{color:#fff}.home-hero .stats span{color:#9fabc0}.home-hero .cta{display:flex;gap:12px;margin:30px 0 40px;flex-wrap:wrap}
.home-hero .portrait{max-width:400px;justify-self:end;width:100%}
.quick{margin-top:-46px;position:relative;z-index:2}.quick .wrap{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.quick a{background:#fff;border-radius:18px;padding:26px;text-decoration:none;box-shadow:0 24px 50px -28px rgba(19,35,63,.45);border:1px solid var(--line);transition:.2s}
.quick a:hover{transform:translateY(-3px)}.quick h3{font-size:28px;color:var(--navy);margin:6px 0}.quick p{font-size:14px;color:var(--muted)}
sec,.sec{display:block;padding:90px 0}.sec.alt{background:var(--cream)}
.sec-h{display:flex;justify-content:space-between;align-items:end;gap:20px;margin-bottom:36px;flex-wrap:wrap}.sec-h h2{font-size:clamp(36px,4.4vw,52px);color:var(--navy);margin-top:8px}
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:start}
.panel{background:var(--cream);border-radius:22px;padding:34px;border:1px solid var(--line)}
.banner{background:var(--navy);color:#fff;border-radius:26px;padding:56px;display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}
.banner h2{font-size:clamp(34px,4vw,48px)}.banner .lead{color:#c7cfdd;margin-top:12px}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:26px}.filters button{border:1px solid var(--line);background:#fff;border-radius:999px;padding:9px 16px;font:500 14px var(--sans);cursor:pointer}
.filters button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.note-box{background:#fff8e8;border:1px dashed #e0c98f;border-radius:14px;padding:16px 18px;font-size:14px;color:#6b5420;margin-top:26px}
.area-big{display:grid;grid-template-columns:240px 1fr auto;gap:30px;align-items:center;padding:30px 0;border-bottom:1px solid var(--line)}
.area-big h3{font-size:38px;color:var(--navy)}.area-big ul{margin:0;padding-left:18px;color:var(--muted);font-size:15px}
.ftr{background:#0b1527;color:#c7cfdd;padding:60px 0 30px}.ftr .wrap{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:40px}
.ftr a.brand{display:flex;margin:0}
.ftr h4{font:600 12px var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--gold);margin-bottom:14px}.ftr a{display:block;text-decoration:none;margin:6px 0;color:#dfe5ef}
.ftr .legal{grid-column:1/-1;border-top:1px solid #22304a;padding-top:24px;margin-top:10px}
@media(max-width:900px){.menu-btn{display:block}.hdr nav{display:none;position:absolute;top:80px;left:0;right:0;background:var(--navy);flex-direction:column;padding:16px}
.nav-open .hdr nav{display:flex}.home-hero .wrap,.two-col,.banner,.ftr .wrap{grid-template-columns:1fr}.quick .wrap{grid-template-columns:1fr}.area-big{grid-template-columns:1fr}.home-hero .portrait{justify-self:start;max-width:300px}.banner{padding:32px}}
</style>'''
PAGES = [("", "Home"), ("buy/", "Buy"), ("sell/", "Sell"), ("listings/", "Homes"), ("areas/", "Areas"), ("about/", "About")]

def fpage(slug, title, body):
    depth = slug.count("/")
    r = "../" * (depth + 1)          # to repo root
    f = "../" * depth                # to /full/
    nav = "".join(f'<a href="{f}{s}" class="{"on" if s == slug else ""}">{n}</a>' for s, n in PAGES if s)
    hdr = f'''<header class="hdr"><div class="wrap">{brand(f or "./", "#fff")}<button class="menu-btn">Menu</button><nav>{nav}<a class="btn gold" href="{f}about/#contact">Let's talk</a></nav></div></header>'''
    ftr = f'''<footer class="ftr"><div class="wrap"><div>{brand(f or "./", "#fff")}<p style="margin-top:16px;max-width:320px">{esc(B['tagline'])}</p></div>
<div><h4>Explore</h4>{"".join(f'<a href="{f}{s}">{n}</a>' for s, n in PAGES)}</div>
<div><h4>Contact</h4><a href="tel:{B['tel']}">{esc(B['phone'])}</a><a href="mailto:{B['email']}">{esc(B['email'])}</a><a href="{B['ig']}" target="_blank" rel="noopener">Instagram {esc(B['ig_handle'])}</a><a href="{f}sell/#value">Free home value</a></div>
{legal()}</div></footer>'''
    html_ = head(f"{title} | Vicky Jacques, REALTOR®", r, extra=full_css) + concept_bar(r) + hdr + body.replace("{F}", f) + ftr + CREDIT + JS(r) + "</body></html>"
    write(f"full/{slug}index.html", html_)

def phero(eyebrow, h1, lead):
    return f'<section class="phero"><div class="wrap" style="position:relative;z-index:1"><span class="eyebrow" style="color:var(--gold)">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

home = f'''<section class="phero home-hero"><div class="wrap"><div><span class="eyebrow" style="color:var(--gold)">REALTOR® · {esc(B['brokerage'])}</span>
<h1>Real estate with heart, and a plan.</h1><p class="lead">Buying your first home, selling for top dollar, or growing an investment portfolio across Raleigh, Durham and beyond. Vicky Jacques is in your corner.</p>
<div class="cta"><a class="btn gold" href="{{F}}listings/">Browse homes</a><a class="btn light" href="{{F}}sell/#value">What's my home worth?</a></div>{stats_html()}</div>{portrait()}</div></section>
<div class="quick"><div class="wrap">
<a href="{{F}}buy/"><span class="eyebrow">Buy</span><h3>Find your home</h3><p>A clear path from pre-approval to keys, with first-time buyer programs explained.</p></a>
<a href="{{F}}sell/"><span class="eyebrow">Sell</span><h3>Sell for more</h3><p>Pricing, staging and marketing built to get you the best offer.</p></a>
<a href="{{F}}about/#invest"><span class="eyebrow">Invest</span><h3>Build wealth</h3><p>Rentals, multifamily and land, from an agent who invests too.</p></a>
</div></div>
<section class="sec"><div class="wrap"><div class="sec-h"><div><span class="eyebrow">Featured homes</span><h2>Fresh on the market</h2></div><a class="btn ghost" href="{{F}}listings/">See all homes</a></div>
<div class="listings">{listings_html(only=["For sale","Pending"], prefix="h")}</div></div></section>
<section class="sec alt"><div class="wrap two-col"><div><span class="eyebrow">Meet Vicky</span><h2 style="font-size:clamp(36px,4.4vw,52px);color:var(--navy);margin:8px 0 20px">Why I do this</h2>
<p class="lead">{esc(STORY[0])}</p><p style="margin-top:22px"><a class="btn" href="{{F}}about/">Read my story</a></p></div>
<div class="reviews" style="grid-template-columns:1fr">{reviews_html()}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-h"><div><span class="eyebrow">Where I work</span><h2>Areas I serve</h2></div><a class="btn ghost" href="{{F}}areas/">Area guides</a></div><div class="areas">{areas_html()}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="banner"><div><span class="eyebrow" style="color:var(--gold)">Free, no pressure</span><h2>Curious what your home is worth?</h2><p class="lead">Get a real market analysis from Vicky within 24 hours.</p></div><div><a class="btn gold" href="{{F}}sell/#value" style="width:100%">Get my home value</a></div></div></div></section>'''
fpage("", "Home", home.replace("{F}", "{F}"))

buy = phero("Buying a home", "From “just looking” to keys in hand.", "Whether it's your first home or your fifth, you'll get a clear plan, honest advice and someone who picks up the phone.") + f'''
<section class="sec"><div class="wrap two-col"><div><span class="eyebrow">How it works</span><h2 style="font-size:44px;color:var(--navy);margin:8px 0 28px">Five steps to home</h2>{steps_html(BUY_STEPS)}</div>
<div class="panel"><h3 style="font-size:34px;color:var(--navy);margin-bottom:6px">Start your search</h3><p class="lead" style="font-size:15px;margin-bottom:18px">Tell Vicky what you're looking for and get new listings the moment they hit.</p>{contact_form("buyer")}</div></div></section>
<section class="sec alt"><div class="wrap two-col" style="align-items:center"><div><span class="eyebrow">First-time buyers</span><h2 style="font-size:44px;color:var(--navy);margin:8px 0 16px">You may need less down than you think.</h2>
<p class="lead">FHA, VA, USDA and North Carolina down payment assistance programs can make buying possible sooner. Vicky will walk you through what you qualify for.</p>
<div class="note-box">Free download idea: “First-Time Buyer Guide to the Triangle” PDF in exchange for an email. Great for collecting leads from Instagram.</div></div>{calc()}</div></section>'''
fpage("buy/", "Buy", buy)

sell = phero("Selling your home", "Sell with a strategy, not a sign.", "Smart pricing, polished presentation and marketing that reaches buyers where they scroll.") + f'''
<section class="sec"><div class="wrap two-col"><div><span class="eyebrow">The plan</span><h2 style="font-size:44px;color:var(--navy);margin:8px 0 28px">How Vicky sells your home</h2>{steps_html(SELL_STEPS)}</div>
<div class="panel" id="value"><h3 style="font-size:34px;color:var(--navy);margin-bottom:6px">Free home value</h3><p class="lead" style="font-size:15px;margin-bottom:18px">A real comparative market analysis within 24 hours.</p>{value_form()}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sec-h"><div><span class="eyebrow">Proof</span><h2>Recently sold by Vicky</h2></div></div><div class="listings">{listings_html(only=["Sold"], prefix="x")}</div></div></section>'''
fpage("sell/", "Sell", sell)

filters = '<button class="on" data-v="all">All</button><button data-v="For sale">For sale</button><button data-v="Pending">Pending</button><button data-v="Sold">Sold</button>' + "".join(f'<button data-v="{esc(n)}">{esc(n)}</button>' for n, _ in AREAS)
homes = phero("Homes", "Featured &amp; recently sold", "A hand-picked look at Vicky's listings. Want to see everything on the market? Ask for a custom MLS search.") + f'''
<section class="sec"><div class="wrap"><div class="filters" data-filter="#all-homes">{filters}</div><div class="listings" id="all-homes">{listings_html(prefix="a")}</div>
<div class="note-box">All listings here are samples. At launch Vicky can post her own listings here, or we can connect a live MLS search through her brokerage's IDX feed.</div></div></section>'''
fpage("listings/", "Homes", homes)

AREA_FACTS = {
    "Southeast Raleigh": ["Minutes to downtown Raleigh", "Mix of starter homes and new townhomes", "Strong rental demand"],
    "South Durham": ["Quick commute to RTP", "Near Southpoint and American Tobacco Trail", "Townhomes and new construction"],
    "Clayton": ["Johnston County value", "Fast-growing new communities", "Easy US-70 and I-40 access"],
    "Crabtree": ["Central Raleigh location", "Close to Crabtree Valley and greenways", "Condos to classic ranches"],
    "Goldsboro": ["Lower price points", "Near Seymour Johnson AFB", "Great for investors and VA buyers"],
}
areas = phero("Area guides", "Know the neighborhood before you move.", "Vicky works across the Triangle and eastern NC. Here's a quick feel for each area.") + '<section class="sec"><div class="wrap">' + "".join(
    f'<div class="area-big"><h3>{esc(n)}</h3><div><p style="margin-bottom:8px">{esc(d)}</p><ul>{"".join(f"<li>{esc(x)}</li>" for x in AREA_FACTS[n])}</ul></div><a class="btn ghost" href="{{F}}about/#contact">Homes in {esc(n)}</a></div>' for n, d in AREAS) + "</div></section>"
fpage("areas/", "Areas", areas)

about = f'''<section class="phero home-hero"><div class="wrap"><div><span class="eyebrow" style="color:var(--gold)">About Vicky</span><h1>Why I do this.</h1>
<p class="lead">“I watched my parents lose their home in 2008. Now I make sure my clients never feel that helpless.”</p><div style="margin-top:30px">{stats_html()}</div></div>{portrait()}</div></section>
<section class="sec"><div class="wrap two-col"><div><span class="eyebrow">My story</span><h2 style="font-size:44px;color:var(--navy);margin:8px 0 20px">Florida roots, Haitian heart, Triangle home.</h2>{"".join(f'<p class="lead" style="margin-bottom:14px">{esc(p)}</p>' for p in STORY)}</div>
<div class="panel" id="invest"><span class="eyebrow">For investors</span><h3 style="font-size:34px;color:var(--navy);margin:6px 0 14px">An agent who invests too</h3><p class="lead" style="font-size:15px">Townhomes, single-family rentals, multifamily and land. Vicky runs the numbers on cash flow, rehab and resale before you make an offer.</p>
<ul style="color:var(--muted);margin-top:14px"><li>Rental and cap rate analysis</li><li>Off-market and value-add opportunities</li><li>1031 exchange coordination with your CPA</li></ul></div></div></section>
<section class="sec alt"><div class="wrap"><div class="sec-h"><div><span class="eyebrow">Client love</span><h2>5.0 stars from 16 reviews</h2></div></div><div class="reviews">{reviews_html()}</div></div></section>
<section class="sec" id="contact"><div class="wrap two-col"><div><span class="eyebrow">Let's talk</span><h2 style="font-size:44px;color:var(--navy);margin:8px 0 16px">Ready when you are.</h2><p class="lead">Call, text, DM or send a note. Vicky answers personally.</p>
<p style="margin-top:22px;display:grid;gap:12px"><a class="btn ghost" href="tel:{B['tel']}">{PHONE_ICON} {esc(B['phone'])}</a><a class="btn ghost" href="{B['ig']}" target="_blank" rel="noopener">{IG_ICON} {esc(B['ig_handle'])}</a></p></div>
<div class="panel">{contact_form()}</div></div></section>'''
fpage("about/", "About", about)

# ---------------- CHOOSER ----------------
ch_css = '''<style>
.hero{text-align:center;padding:60px 0 36px}.hero .mk{width:84px;height:84px;margin:0 auto 14px}
.hero h1{font-size:clamp(40px,6vw,68px);color:var(--navy)}.hero h1 em{color:var(--gold-d)}.hero .lead{max-width:640px;margin:16px auto 0}
.grid{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));padding-bottom:30px}
.opt{display:flex;flex-direction:column;gap:10px;padding:22px;background:#fff;border-radius:22px;text-decoration:none;border:1px solid var(--line);transition:.2s}
.opt:hover{transform:translateY(-4px);box-shadow:0 30px 60px -30px rgba(19,35,63,.45)}
.opt .pv{height:160px;border-radius:14px;background:var(--c);position:relative;overflow:hidden}.pv i{position:absolute;background:rgba(255,255,255,.9);border-radius:6px}.pv i.g{background:var(--gold)}
.opt h2{font-size:34px;color:var(--navy)}.opt .tag{font:600 12px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold-d)}
.opt ul{margin:0;padding-left:20px;color:var(--muted);font-size:15px}.opt .go{margin-top:auto;font-weight:600;color:var(--navy)}.opt .go::after{content:" →"}
.note{max-width:820px;margin:16px auto 30px;padding:20px 24px;border:1px dashed #d9caa6;border-radius:16px;color:var(--muted);font-size:15px;background:#fff}.note b{color:var(--ink)}.note p+p{margin-top:8px}
</style>'''
chooser = head("Vicky Jacques | Website concepts", "", desc="Website concepts for Vicky Jacques, REALTOR®.", extra=ch_css) + concept_bar("", "Website concepts") + f'''
<main class="wrap"><header class="hero">{mark(size=84)}<span class="eyebrow">Vicky Jacques · REALTOR® · Raleigh-Durham</span>
<h1>Three ways to <em>own your online home</em></h1>
<p class="lead">Instagram gets you seen. A website turns followers into clients. Each option has a free home value form, featured homes and your story, all with your brokerage and license info built in.</p></header>
<section class="grid">
<a class="opt" href="link/" style="--c:linear-gradient(160deg,#244070,#0b1527)"><div class="pv"><i style="left:43%;top:14px;width:14%;height:36px;border-radius:50%" class="g"></i><i style="left:25%;top:62px;width:50%;height:14px" class="g"></i><i style="left:25%;top:84px;width:50%;height:14px;opacity:.5"></i><i style="left:25%;top:106px;width:50%;height:14px;opacity:.5"></i><i style="left:25%;top:128px;width:50%;height:14px;opacity:.5"></i></div>
<span class="tag">Link page · from $120</span><h2>Link page</h2><ul><li>Made for your Instagram bio link</li><li>Home value, homes for sale, buyer guide and booking in pop-ups</li><li>Recently sold carousel shows your wins</li></ul><span class="go">Open the link page</span></a>
<a class="opt" href="one-page/" style="--c:linear-gradient(160deg,#f1ebe1,#e2d6c1)"><div class="pv"><i style="left:12px;top:12px;right:12px;height:12px;background:#13233f;opacity:.15"></i><i style="left:12px;top:36px;width:50%;height:46px;background:#13233f;opacity:.85"></i><i style="right:14px;top:30px;width:30%;height:116px;border-radius:60px 60px 8px 8px;background:#13233f"></i><i style="left:12px;top:96px;width:24%;height:20px;background:#13233f"></i><i style="left:30%;top:96px;width:24%;height:20px" class="g"></i></div>
<span class="tag">One-page site · from $220</span><h2>One-page site</h2><ul><li>Buy, sell, homes, areas, story, reviews and contact on one scroll</li><li>Payment calculator for first-time buyers</li><li>Warm, editorial look</li></ul><span class="go">Open the one-pager</span></a>
<a class="opt" href="full/" style="--c:linear-gradient(160deg,#13233f,#1d3358)"><div class="pv"><i style="left:12px;top:12px;right:12px;height:12px;opacity:.25"></i><i style="left:12px;top:34px;width:55%;height:40px;opacity:.9"></i><i style="left:12px;top:84px;width:20%;height:14px" class="g"></i><i style="left:12px;top:112px;width:29%;height:36px"></i><i style="left:35%;top:112px;width:29%;height:36px"></i><i style="left:68%;top:112px;width:28%;height:36px"></i></div>
<span class="tag">Full website · from $320</span><h2>Full website</h2><ul><li>Home, Buy, Sell, Homes, Areas and About pages</li><li>Filterable listings and area guides for SEO</li><li>Investor section and first-time buyer tools</li></ul><span class="go">Open the full site</span></a>
</section>
<div class="note"><p><b>What's real:</b> Vicky's name, phone, NC license number, brokerage, Instagram, the areas she serves, her story, and her 38 closings, $12.6M in sales and 5.0 rating from her public Homes.com profile.</p>
<p><b>Placeholders to swap:</b> headshot, email address, listings, review quotes and area descriptions. Every option includes domain setup. Add the dashboard (+$150) so Vicky can post new listings and “Just sold” homes herself, and a logo is half off with any site.</p></div>
</main>{CREDIT}</body></html>'''
write("index.html", chooser)
print("built")
