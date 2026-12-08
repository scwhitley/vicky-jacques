"""Shared content and HTML pieces for the Vicky Jacques concepts."""
import html

BIZ = dict(
    name="Vicky Jacques", title="REALTOR®", region="Raleigh-Durham, NC",
    brokerage="The Ocean Group", license="NC Broker #308324",
    phone="(984) 538-4912", tel="+19845384912",
    email="hello@vickyjacques.com",  # placeholder
    ig="https://www.instagram.com/vicky.realtornc/", ig_handle="@vicky.realtornc",
    tagline="Helping families buy, sell and invest across the Triangle.",
)
STATS = [("38", "homes closed"), ("$12.6M", "in sales"), ("5.0★", "from 16 reviews")]

AREAS = [
    ("Southeast Raleigh", "Close to downtown with room to grow. Great for first homes and long-term value."),
    ("South Durham", "Easy access to RTP, I-40 and Southpoint. Townhomes, new builds and established streets."),
    ("Clayton", "Small-town feel with fast-growing neighborhoods and more house for the money."),
    ("Crabtree", "Central Raleigh living near shopping, greenways and the Beltline."),
    ("Goldsboro", "Affordable homes, investor opportunities and military families near Seymour Johnson."),
]

LISTINGS = [  # all sample data
    dict(price="$415,000", addr="Sample listing · Clayton", area="Clayton", bd=4, ba=3, sf="2,240", st="For sale", sky=("#bcd3ea","#f3e6cf"), body="#e9e2d6", roof="#2b3c5c", door="#c8a45c"),
    dict(price="$339,900", addr="Sample listing · South Durham", area="South Durham", bd=3, ba=2.5, sf="1,780", st="For sale", sky=("#c9dbe9","#f6efe2"), body="#d7dfe6", roof="#13233f", door="#a8853f"),
    dict(price="$289,000", addr="Sample listing · Southeast Raleigh", area="Southeast Raleigh", bd=3, ba=2, sf="1,420", st="Pending", sky=("#d6c9b8","#f8efe0"), body="#f4efe6", roof="#4a3f35", door="#13233f"),
    dict(price="$525,000", addr="Sample listing · Crabtree", area="Crabtree", bd=4, ba=3.5, sf="2,860", st="Sold", sky=("#b5c7dd","#efe5d3"), body="#ffffff", roof="#1d3358", door="#c8a45c"),
    dict(price="$214,500", addr="Sample listing · Goldsboro", area="Goldsboro", bd=3, ba=2, sf="1,350", st="Sold", sky=("#cbd8e2","#f5ead8"), body="#e8d9c4", roof="#3d4b5e", door="#7a2e2e"),
    dict(price="$372,000", addr="Sample listing · Southeast Raleigh", area="Southeast Raleigh", bd=3, ba=2.5, sf="1,960", st="Sold", sky=("#c2d4e6","#f1e7d6"), body="#dfe6ea", roof="#13233f", door="#c8a45c"),
]

REVIEWS = [  # placeholders until her real Google reviews are pasted in
    ("Vicky answered every call and text, even late at night. She made our first home feel possible.", "First-time buyers"),
    ("Professional, honest and fast. Our house was under contract in a week.", "Sellers"),
    ("She thinks like an investor, so she spotted things we never would have.", "Investor client"),
]

def esc(s): return html.escape(str(s))

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap">')

def head(title, root, desc="Vicky Jacques, REALTOR® serving Raleigh-Durham, NC.", extra=""):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex">
<meta name="theme-color" content="#13233f"><link rel="icon" href="{root}assets/img/favicon.svg">
{FONTS}<link rel="stylesheet" href="{root}assets/css/site.css">{extra}</head><body>'''

def concept_bar(root, label="Website concept"):
    back = f'<a class="back" href="{root}">← All concepts</a>' if root else ""
    return f'<div class="concept-bar">{back}{label} for Vicky Jacques, made by <a href="https://distortedbrands.com/web/">Distorted Web</a></div>'

CREDIT = '<footer class="credit">Designed by <a href="https://distortedbrands.com/web/">Distorted Web</a> · Websites that cut through.</footer>'

def mark(fg="#13233f", accent="#c8a45c", size=44):
    return f'''<svg class="mk" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true"><path d="M8 28 L32 9 L56 28" fill="none" stroke="{accent}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
<text x="32" y="53" text-anchor="middle" font-family="Cormorant Garamond,Georgia,serif" font-weight="700" font-size="30" fill="{fg}" letter-spacing="-1">VJ</text></svg>'''

def brand(href, fg="#13233f", accent="#c8a45c"):
    return f'<a class="brand" href="{href}" style="color:{fg}">{mark(fg, accent)}<span><b>Vicky Jacques</b><small>REALTOR® · Raleigh-Durham</small></span></a>'

def portrait(caption="Vicky's headshot goes here"):
    return f'''<figure class="portrait"><svg viewBox="0 0 400 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e7d3a8"/><stop offset="1" stop-color="#c8a45c"/></linearGradient></defs>
<circle cx="200" cy="205" r="78" fill="url(#pg)" opacity=".9"/><path d="M70 520 C80 380 140 318 200 318 C260 318 320 380 330 520 Z" fill="url(#pg)" opacity=".9"/>
<path d="M120 150 L200 88 L280 150" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/></svg>
<figcaption>{esc(caption)}</figcaption></figure>'''

def house(l, i):
    s1, s2 = l["sky"]
    return f'''<svg viewBox="0 0 320 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="sk{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{s1}"/><stop offset="1" stop-color="{s2}"/></linearGradient></defs>
<rect width="320" height="200" fill="url(#sk{i})"/><circle cx="262" cy="46" r="18" fill="#fff" opacity=".6"/>
<ellipse cx="40" cy="168" rx="46" ry="30" fill="#7e9a7a"/><ellipse cx="290" cy="170" rx="52" ry="32" fill="#8aa585"/>
<rect x="0" y="172" width="320" height="28" fill="#9db497"/>
<rect x="86" y="96" width="150" height="80" fill="{l['body']}"/><path d="M74 100 L161 46 L248 100 Z" fill="{l['roof']}"/>
<rect x="196" y="56" width="16" height="30" fill="{l['roof']}"/>
<rect x="148" y="128" width="26" height="48" rx="2" fill="{l['door']}"/>
<g fill="#f7f1e3" stroke="{l['roof']}" stroke-width="2"><rect x="102" y="114" width="30" height="26"/><rect x="190" y="114" width="30" height="26"/><circle cx="161" cy="82" r="9"/></g>
<rect x="138" y="176" width="46" height="24" fill="#d9cdb8"/></svg>'''

def listing_card(l, i):
    stc = {"Sold": "sold", "Pending": "pending"}.get(l["st"], "")
    return f'''<article class="listing" data-status="{esc(l['st'])}" data-area="{esc(l['area'])}"><div class="ph">{house(l, i)}<span class="st {stc}">{esc(l['st'])}</span></div>
<div class="bd"><div class="pr">{esc(l['price'])}</div><div class="ad">{esc(l['addr'])}</div><div class="sp"><span><b>{l['bd']}</b> bd</span><span><b>{l['ba']}</b> ba</span><span><b>{l['sf']}</b> sq ft</span></div></div></article>'''

def listings_html(only=None, prefix="l"):
    items = LISTINGS if only is None else [l for l in LISTINGS if l["st"] in only]
    return "".join(listing_card(l, f"{prefix}{i}") for i, l in enumerate(items))

def areas_html():
    return "".join(f'<div class="area"><h3>{esc(n)}</h3><p>{esc(d)}</p></div>' for n, d in AREAS)

def reviews_html():
    return "".join(f'<div class="review"><div class="stars">★★★★★</div><q>{esc(t)}</q><small>{esc(w)} · <span class="sample">Sample, swap for a Google review</span></small></div>' for t, w in REVIEWS)

def stats_html():
    return '<div class="stats">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in STATS) + "</div>"

AREA_OPTS = "".join(f"<option>{esc(n)}</option>" for n, _ in AREAS) + "<option>Somewhere else</option>"

def hidden(name):
    return f'<input type="hidden" name="form-name" value="{name}"><p hidden><label>Leave blank <input name="company"></label></p>'

def value_form():
    return f'''<form class="form" name="home-value" method="POST" data-netlify="true" netlify-honeypot="company">{hidden("home-value")}
<label>Property address<input name="address" required placeholder="123 Main St, Clayton NC" autocomplete="street-address"></label>
<div class="two"><label>Beds<select name="beds"><option>2</option><option selected>3</option><option>4</option><option>5+</option></select></label><label>Baths<select name="baths"><option>1</option><option selected>2</option><option>2.5</option><option>3+</option></select></label></div>
<div class="two"><label>Your name<input name="name" required autocomplete="name"></label><label>Phone or email<input name="contact" required></label></div>
<label>When are you thinking of selling?<select name="timeline"><option>Just curious</option><option>Within 3 months</option><option>3 to 6 months</option><option>6 to 12 months</option></select></label>
<button class="btn gold" type="submit">Get my free home value</button>
<div class="thanks">Thank you! Vicky will send your home value report within 24 hours.</div></form>'''

def contact_form(name="contact"):
    return f'''<form class="form" name="{name}" method="POST" data-netlify="true" netlify-honeypot="company">{hidden(name)}
<div class="two"><label>Name<input name="name" required autocomplete="name"></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label></div>
<label>Email<input name="email" type="email" required autocomplete="email"></label>
<div class="two"><label>I'm looking to<select name="goal"><option>Buy a home</option><option>Sell my home</option><option>Buy and sell</option><option>Invest</option><option>Just have questions</option></select></label>
<label>Area<select name="area">{AREA_OPTS}</select></label></div>
<label>Anything else?<textarea name="message" rows="3" placeholder="Timeline, budget, must-haves..."></textarea></label>
<button class="btn" type="submit">Send to Vicky</button>
<div class="thanks">Got it! Vicky will reach out within one business day.</div></form>'''

def calc():
    return '''<div class="calc"><div><span class="eyebrow">Monthly payment estimate</span><output>$0</output><p class="fine">Principal &amp; interest <b data-pi></b> plus est. taxes and insurance. For planning only. Get pre-approved for real numbers.</p></div>
<div class="form"><div class="two"><label>Home price<input name="price" type="number" value="350000" step="5000"></label><label>Down payment %<input name="down" type="number" value="5" min="0" max="100"></label></div>
<div class="two"><label>Interest rate %<input name="rate" type="number" value="6.5" step="0.125"></label><label>Loan term<select name="term"><option value="30">30 years</option><option value="15">15 years</option></select></label></div></div></div>'''

EHO = '''<svg viewBox="0 0 40 40" aria-label="Equal Housing Opportunity"><path d="M4 18 L20 5 L36 18 V35 H4 Z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/><rect x="12" y="19" width="16" height="3.4" fill="currentColor"/><rect x="12" y="25.5" width="16" height="3.4" fill="currentColor"/></svg>'''

def legal():
    return f'<div class="legal">{EHO}<span>{esc(BIZ["name"])}, {esc(BIZ["license"])} · {esc(BIZ["brokerage"])} · Equal Housing Opportunity. Listings shown are samples.</span></div>'

IG_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
PHONE_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>'
MAIL_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'

STORY = [
    "I was born and raised in Florida, and I'm proud to be Haitian American. In 2008 I watched my parents lose their home to foreclosure. I never forgot how helpless that felt, and it's the reason I got into real estate.",
    "Today I help families across the Triangle buy, sell and invest with a plan, so nobody has to feel the way my parents did. I'm an investor myself, so I look at every home with an eye for long-term value, not just this year's market.",
    "When I'm not showing homes, I'm with my husband, our daughter and our two pets.",
]

BUY_STEPS = [
    ("Free strategy call", "We talk budget, must-haves, timeline and the neighborhoods that fit."),
    ("Get pre-approved", "I connect you with trusted local lenders so your offer is taken seriously."),
    ("Tour homes", "New listings sent the moment they hit, and showings that work with your schedule."),
    ("Win the offer", "Smart pricing and terms based on real comps, not guesswork."),
    ("Close with confidence", "I stay on top of inspection, appraisal and every deadline until you have your keys."),
]
SELL_STEPS = [
    ("Free home value", "A real comparative market analysis, not an online guess."),
    ("Prep and stage", "A room-by-room plan to get the most money for the least work."),
    ("Launch", "Professional photos, video for Instagram and full MLS exposure."),
    ("Negotiate", "I review every offer with you and fight for your bottom line."),
    ("Close", "I manage the details from contract to closing day."),
]

def steps_html(steps):
    return '<div class="steps">' + "".join(f'<div class="step"><div><h4>{esc(a)}</h4><p>{esc(b)}</p></div></div>' for a, b in steps) + "</div>"
