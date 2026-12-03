import json, os, sys

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.healingrxcamarillo.com"  # placeholder domain — change when bought
NAME = "Healing Rx Pharmacy"
PREVIEW = True  # True = draft preview (hidden from Google). Set False at real launch, then rebuild.
PHONE = "(805) 914-5157"
TEL = "+18059145157"
STREET = "2412 N Ponderosa Dr, Suite B106"
STREET_SHORT = "2412 N Ponderosa Dr"
CITY = "Camarillo"
REGION = "CA"
POSTAL = "93010"
ADDR = f"{STREET}, {CITY}, {REGION} {POSTAL}"
MAPS_Q = "Healing+Rx,+2412+N+Ponderosa+Dr+B106,+Camarillo,+CA+93010"
MAPS = f"https://www.google.com/maps/search/?api=1&query={MAPS_Q}"
EMBED = f"https://www.google.com/maps?q={MAPS_Q}&output=embed"

LOGO_SVG = """<svg viewBox="0 0 64 52" aria-hidden="true"><line x1="9" y1="6" x2="30" y2="24" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path d="M3 22h48c0 11.5-10 19-24 19S3 33.5 3 22z" fill="currentColor"/><path d="M18 40h18l3.5 7h-25z" fill="currentColor"/><path d="M8 27.5h38" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".55"/><path d="M50 3h6v7h7v6h-7v7h-6v-7h-7v-6h7z" fill="#d71920" stroke="#fff" stroke-width="1.6"/></svg>"""

NAV = [("index.html", "Home"), ("services.html", "Services"), ("bubble-packing.html", "Bubble Packing"), ("transfer.html", "Transfer"), ("faq.html", "FAQ"), ("contact.html", "Contact")]

def header(active):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV
    )
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
  <span><span class="status" data-status>Checking hours…</span></span>
  <span class="hide-sm">📍 {STREET_SHORT}, {CITY} · Delivery &amp; curbside pickup</span>
  <a class="hide-sm" href="tel:{TEL}">📞 {PHONE}</a>
</div></div>
<header class="site-header"><div class="container">
  <a class="logo" href="index.html" aria-label="{NAME} home"><img src="assets/logo.png" alt="Healing Rx Pharmacy" width="1023" height="384"></a>
  <button class="nav-toggle" aria-label="Menu" aria-expanded="false">☰</button>
  <nav class="nav" aria-label="Main">{links}<a class="btn btn-red btn-sm" href="refill.html">Refill a Prescription</a></nav>
</div></header>"""

FOOTER = f"""<footer class="site-footer"><div class="container">
  <div class="cols">
    <div>
      <a class="logo" href="index.html"><img src="assets/logo.png" alt="Healing Rx Pharmacy" width="1023" height="384"></a>
      <p style="margin-top:14px">Your neighborhood pharmacy in Camarillo, CA. Friendly pharmacists, fast prescriptions, local delivery and real advice.</p>
    </div>
    <div><h3>Visit us</h3><p>{STREET}<br>{CITY}, {REGION} {POSTAL}</p><a href="{MAPS}" target="_blank" rel="noopener">Get directions →</a></div>
    <div><h3>Hours</h3><table class="hours-table" style="color:#dfe7f3"><tbody data-hours></tbody></table></div>
    <div><h3>Quick links</h3><ul>
      <li><a href="refill.html">Request a refill</a></li>
      <li><a href="transfer.html">Transfer a prescription</a></li>
      <li><a href="services.html">Pharmacy services</a></li>
      <li><a href="faq.html">FAQ</a></li>
      <li><a href="tel:{TEL}">Call {PHONE}</a></li>
    </ul></div>
  </div>
  <div class="footer-bottom">
    <span>© <span data-year></span> {NAME}. All rights reserved.</span>
    <span>Information on this site is general and not a substitute for advice from your pharmacist or doctor. In an emergency, call 911.</span>
  </div>
</div></footer>
<nav class="mobile-bar" aria-label="Quick actions">
  <a href="tel:{TEL}"><span>📞</span>Call</a>
  <a href="refill.html"><span>💊</span>Refill</a>
  <a href="{MAPS}" target="_blank" rel="noopener"><span>📍</span>Directions</a>
</nav>
<script src="assets/main.js" defer></script>"""

def page(file, title, desc, body, extra_head=""):
    url = SITE + "/" + ("" if file == "index.html" else file)
    html = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1f3f99">
{'<meta name="robots" content="noindex, nofollow">' if PREVIEW else ''}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="US-CA">
<meta name="geo.placename" content="Camarillo">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Oswald:wght@500;600;700&family=PT+Serif:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{extra_head}</head>
<body>
{header(file)}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
"""
    with open(os.path.join(OUT, file), "w") as f:
        f.write(html)

def ld(obj):
    return f'<script type="application/ld+json">\n{json.dumps(obj, indent=2, ensure_ascii=False)}\n</script>\n'

def crumbs(name, file):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{file}"}]})

def page_hero(crumb, h1, sub):
    return f"""<section class="page-hero"><div class="container">
  <div class="breadcrumb"><a href="index.html">Home</a> › {crumb}</div>
  <h1>{h1}</h1><p>{sub}</p>
</div></section>"""

CTA = f"""<section class="section"><div class="container"><div class="cta-band">
  <div><h2>Questions about your medication?</h2><p>Talk to a pharmacist. No appointment needed.</p></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-red" href="tel:{TEL}">📞 Call {PHONE}</a><a class="btn btn-outline" href="contact.html">Send a message</a></div>
</div></div></section>"""

# ---------------- FAQ data (shared by home snippet + faq page + schema) ----------------
FAQS = [
    ("How do I transfer my prescriptions to Healing Rx Pharmacy?",
     "Fill out our online transfer form or call us with your name, date of birth and your current pharmacy's name and phone number. We contact your old pharmacy and handle the rest. You don't need to call them yourself."),
    ("Can I request a refill online?",
     "Yes. Use our refill request form with your prescription (Rx) number from the label. We'll prepare it and contact you if anything needs attention, such as a renewal from your doctor."),
    ("What if I have no refills left?",
     "Submit the refill request anyway or call us. We'll contact your doctor's office to request a new prescription and let you know when it's ready."),
    ("Do you accept my insurance?",
     "We accept most insurance plans, plus Medi-Cal and Medicare. No insurance? Ask about our discounted cash prices. Bring your insurance card on your first visit, or call us to confirm your coverage."),
    ("Do you deliver?",
     "Yes, we offer local prescription delivery in Camarillo and nearby areas. Call us to set it up or to check whether we deliver to your address."),
    ("Do you offer curbside pickup?",
     "Yes. Call us when you arrive and we'll bring your prescription out to your car."),
    ("Is the blood pressure check really free?",
     "Yes. Stop by during business hours and ask at the counter for a free blood pressure check."),
    ("Do you offer flu and COVID-19 vaccines?",
     "Yes, we offer seasonal flu and COVID-19 vaccines, plus other immunizations. Most insurance plans cover recommended vaccines at no cost to you. Call to check availability."),
    ("What is bubble packing?",
     "Bubble packing (also called blister packing) puts your medications into sealed cards, organized by day and time of day. You just pop out the next bubble, so it's easy to see if a dose was taken. It's one of our specialties. Call us to get started."),
    ("Can you fill my pet's prescription?",
     "Yes. We fill prescriptions from your veterinarian for dogs, cats and other pets. Ask your vet to send the prescription to us, or bring it in. Many pet medications are the same medicines people take, and they're often more affordable at a pharmacy."),
    ("Where are you located?",
     f"We're at {ADDR}, with on-site parking and wheelchair-accessible entry."),
    ("What are your hours?",
     "Monday to Friday 9:30am to 5pm. We are closed on Saturdays, Sundays and major holidays."),
]

def faq_html(items):
    return "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

# ================= HOME =================
pharmacy_ld = {
    "@context": "https://schema.org",
    "@type": "Pharmacy",
    "@id": SITE + "/#pharmacy",
    "name": NAME,
    "url": SITE + "/",
    "telephone": "+1-805-914-5157",
    "image": SITE + "/assets/og-image.png",
    "logo": SITE + "/assets/logo.png",
    "priceRange": "$",
    "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY,
                "addressRegion": REGION, "postalCode": POSTAL, "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 34.2275, "longitude": -119.0590},
    "hasMap": MAPS,
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:30", "closes": "17:00"}],
    "areaServed": ["Camarillo", "Oxnard", "Somis", "Moorpark", "Thousand Oaks", "Ventura County"],
    "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "Prescription delivery", "value": True}, {"@type": "LocationFeatureSpecification", "name": "Wheelchair accessible", "value": True}],
    "sameAs": [],
}

home = f"""<section class="hero"><div class="container">
  <div>
    <div class="now-open"><span class="no-tag">Now open</span><span class="no-hours">Mon – Fri 9:30 to 5</span></div>
    <h1>Care that feels <span class="accent">personal.</span><br>Prescriptions done right.</h1>
    <p class="lead">At {NAME} on Ponderosa Dr, our pharmacists take the time to know you. We specialize in bubble packing, fill pet prescriptions, and offer easy transfers, immunizations, delivery and curbside pickup.</p>
    <div class="hero-actions">
      <a class="btn btn-red" href="refill.html">💊 Request a Refill</a>
      <a class="btn btn-outline" href="transfer.html">Transfer Your Prescription</a>
    </div>
    <span class="status" data-status>Checking hours…</span>
  </div>
  <aside class="hero-card" aria-label="Hours and location">
    <h2>Hours</h2>
    <table class="hours-table"><tbody data-hours></tbody></table>
    <p style="margin:14px 0 6px"><strong>📍 {STREET}</strong><br><span style="color:var(--muted)">{CITY}, {REGION} {POSTAL}</span></p>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:14px">
      <a class="btn btn-blue btn-sm" href="tel:{TEL}">📞 {PHONE}</a>
      <a class="btn btn-outline btn-sm" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
    </div>
  </aside>
</div></section>

<section class="quick" aria-label="Quick actions"><div class="container"><div class="quick-grid">
  <a href="refill.html"><span class="ico">💊</span><strong>Refill a prescription</strong><span>Send us your Rx number and we'll get it ready.</span></a>
  <a href="transfer.html"><span class="ico">🔁</span><strong>Easy transfer</strong><span>We contact your old pharmacy for you.</span></a>
  <a href="services.html#delivery"><span class="ico">🚚</span><strong>Delivery</strong><span>Prescriptions brought to your door.</span></a>
  <a href="services.html#curbside"><span class="ico">🚗</span><strong>Curbside pickup</strong><span>Call when you arrive. We'll bring it out.</span></a>
</div></div></section>

<section class="ins-band" aria-label="Insurance and payment"><div class="container"><div class="ins-grid">
  <div>Accept most<br>insurance</div><div>Medi-Cal<br>accepted</div><div>Medicare<br>accepted</div><div>Discount for<br>cash price</div>
</div></div></section>

<section class="section"><div class="container grid-2 specialty">
  <div>
    <span class="eyebrow">Our specialty</span>
    <h2>Bubble packing, done right</h2>
    <p style="color:var(--muted)">Taking several medications? We sort them into easy-to-use bubble packs, organized by day and time. Just pop out the next dose.</p>
    <ul class="checklist">
      <li><strong>Every dose organized</strong> by date and time of day</li>
      <li><strong>See at a glance</strong> whether today's dose was taken</li>
      <li><strong>Ideal for seniors, caregivers</strong> and anyone on several medications</li>
      <li><strong>Prepared on schedule</strong>, ready for pickup or delivery</li>
    </ul>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:10px"><a class="btn btn-red" href="bubble-packing.html">Learn about bubble packing</a><a class="btn btn-outline" href="tel:{TEL}">Call to get started</a></div>
  </div>
  <div class="pack-visual" aria-hidden="true">
    <div class="pack-head"><span>MON</span><span>TUE</span><span>WED</span><span>THU</span><span>FRI</span><span>SAT</span><span>SUN</span></div>
    {''.join('<div class="pack-row"><b>' + t + '</b>' + ''.join('<i class="' + ('done' if (n < 3) else '') + '"></i>' for n in range(7)) + '</div>' for t in ['AM','NOON','PM','BED'])}
  </div>
</div></section>

<section class="section alt"><div class="container">
  <div class="section-head"><span class="eyebrow">Fast and personalized services</span><h2>Pharmacy services in Camarillo</h2>
  <p>For you, your family, and your pets. Our team is here to keep everyone healthy.</p></div>
  <div class="grid-3">
    <div class="card"><div class="ico">🗓️</div><h3>Bubble packing</h3><p>Our specialty. Medications sorted by day and time in easy pop-out packs.</p></div>
    <div class="card"><div class="ico">🐾</div><h3>Pet prescriptions</h3><p>We fill prescriptions from your vet for dogs, cats and other pets.</p></div>
    <div class="card"><div class="ico">💉</div><h3>Immunizations</h3><p>Flu, COVID-19 and other vaccines. Most insurance plans cover recommended vaccines at no cost to you.</p></div>
    <div class="card"><div class="ico">💬</div><h3>Free consultation</h3><p>Questions about a medication, side effects or an over-the-counter product? Talk to our pharmacist for free.</p></div>
    <div class="card"><div class="ico">📋</div><h3>Medication reviews</h3><p>A one-on-one review of all your medications and supplements to make sure they work safely together.</p></div>
    <div class="card"><div class="ico">🚚</div><h3>Delivery</h3><p>Can't make it in? We deliver prescriptions in Camarillo and nearby areas.</p></div>
    <div class="card"><div class="ico">🚗</div><h3>Curbside pickup</h3><p>Stay in your car. Call us when you arrive and we'll bring your order out.</p></div>
    <div class="card"><div class="ico">❤️</div><h3>Free blood pressure check</h3><p>Stop by any time we're open for a quick, free blood pressure reading.</p></div>
    <div class="card"><div class="ico">🔁</div><h3>Easy transfer</h3><p>Switching is simple. We contact your old pharmacy and move everything over.</p></div>
  </div>
  <p style="margin-top:28px"><a class="btn btn-outline" href="services.html">See all services →</a></p>
</div></section>

<section class="section alt"><div class="container grid-2">
  <div>
    <span class="eyebrow">Why Healing Rx</span>
    <h2>A pharmacy that knows your name</h2>
    <p style="color:var(--muted)">We're an independent, locally owned pharmacy. That means shorter waits, a pharmacist who actually has time for your questions, and care that isn't rushed.</p>
    <ul class="checklist">
      <li><strong>Quick switching:</strong> we transfer your prescriptions from any pharmacy</li>
      <li><strong>Most insurance accepted</strong>, including Medicare Part D and Medi-Cal</li>
      <li><strong>Local delivery</strong> for prescriptions</li>
      <li><strong>Pharmacist advice</strong> with no appointment needed</li>
    </ul>
  </div>
  <div class="card">
    <h3>Switching is easy: 3 steps</h3>
    <ol class="steps" style="margin-top:18px">
      <li><strong>Tell us your old pharmacy</strong><span>Use the online form or give us a call.</span></li>
      <li><strong>We do the paperwork</strong><span>We request your prescriptions and history.</span></li>
      <li><strong>Pick up at Healing Rx</strong><span>We'll let you know when they're ready.</span></li>
    </ol>
    <a class="btn btn-red" href="transfer.html">Start a transfer</a>
  </div>
</div></section>

<section class="section"><div class="container grid-2">
  <div>
    <span class="eyebrow">Find us</span>
    <h2>Visit us on Ponderosa Dr</h2>
    <p style="color:var(--muted)">We're in Suite B106 at 2412 N Ponderosa Dr in Camarillo. We're an easy stop from anywhere in Camarillo, Oxnard, Somis and Moorpark.</p>
    <p><strong>{ADDR}</strong><br><a href="tel:{TEL}">{PHONE}</a></p>
    <a class="btn btn-blue" href="{MAPS}" target="_blank" rel="noopener">Get directions</a>
  </div>
  <div class="map-wrap"><iframe src="{EMBED}" title="Map to {NAME}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>

<section class="section alt"><div class="container">
  <div class="section-head"><span class="eyebrow">FAQ</span><h2>Common questions</h2></div>
  <div class="faq">{faq_html(FAQS[:4])}</div>
  <p><a href="faq.html">More questions →</a></p>
</div></section>
{CTA}"""

page("index.html",
     f"{NAME} | Local Pharmacy in Camarillo, CA",
     "Healing Rx Pharmacy in Camarillo, CA (2412 N Ponderosa Dr). Bubble packing specialists, pet prescriptions, refills, transfers, delivery and vaccines. Medicare & Medi-Cal accepted. Call (805) 914-5157.",
     home, ld(pharmacy_ld) + ld({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/"}))

# ================= SERVICES =================
services = [
    ("prescriptions", "💊", "Prescriptions & refills", "Fast, accurate prescription filling. We check every prescription for interactions and explain how to take your medication.",
     ["Refill requests online or by phone", "Most insurance accepted, plus Medi-Cal and Medicare", "Discounted cash prices if you don't have insurance", "We contact your doctor when you need a new prescription"]),
    ("bubble-packing", "🗓️", "Bubble packing (our specialty)", "Your medications sorted into sealed, pop-out bubble packs organized by day and time of day. It makes it easy to take the right dose and see at a glance whether it was taken.",
     ["Ideal for seniors, caregivers and anyone on several medications", "Organized by date and time: morning, noon, evening, bedtime", "Prepared on schedule for pickup or delivery", "<a href=\"bubble-packing.html\">Learn more about bubble packing →</a>"]),
    ("pets", "🐾", "Pet prescriptions", "We fill prescriptions from your veterinarian for dogs, cats and other pets. Many pet medications are the same medicines people take, often at a lower price.",
     ["Ask your vet to send the prescription to us", "Questions about dosing? Our pharmacist can help", "Pickup, curbside or delivery"]),
    ("transfers", "🔁", "Easy transfer", "Switching pharmacies takes about two minutes. We contact your previous pharmacy and move everything over.",
     ["No need to call your old pharmacy", "We transfer your full medication history", "Works for most prescriptions"]),
    ("vaccines", "💉", "Immunizations", "Protect yourself and your family. Most insurance plans cover recommended vaccines at no cost to you.",
     ["Seasonal flu shots", "COVID-19 vaccines", "Other vaccines (ask us)"]),
    ("consultation", "💬", "Free consultation", "Talk to a pharmacist, free of charge, about your medications, side effects, or which over-the-counter product is right for you.",
     ["No appointment needed", "In person or by phone", "Private and personal"]),
    ("med-review", "📋", "Medication reviews", "A private review with a pharmacist covering all your prescriptions, over-the-counter medicines and supplements. We make sure everything works safely together.",
     ["Ideal if you take several medications", "Check for interactions and duplicates", "You leave with an up-to-date medication list"]),
    ("delivery", "🚚", "Delivery", "Busy, unwell or unable to drive? We'll bring your prescriptions to you.",
     ["Delivery in Camarillo and nearby areas", "Great for seniors and caregivers", "Call us to set up delivery"]),
    ("curbside", "🚗", "Curbside pickup", "Skip the line and stay in your car.",
     ["Call us when you arrive", "We bring your prescription out to you", "Great for parents with kids in the car"]),
    ("bp", "❤️", "Free blood pressure check", "Keep an eye on your heart health with a quick, free blood pressure reading.",
     ["Free during business hours", "Ask our pharmacist about your results"]),
]
svc_cards = "\n".join(
    f'<div class="card" id="{i}"><div class="ico">{ic}</div><h2 style="font-size:1.25rem">{t}</h2><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>'
    for i, ic, t, d, li in services)
svc_ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
    {"@type": "ListItem", "position": n + 1, "item": {"@type": "Service", "name": t, "description": d,
     "provider": {"@id": SITE + "/#pharmacy"}, "areaServed": "Camarillo, CA"}} for n, (_, _, t, d, _) in enumerate(services)]}
page("services.html",
     f"Pharmacy Services in Camarillo, CA | Bubble Packing, Pet Meds, Vaccines | {NAME}",
     "Services at Healing Rx Pharmacy, Camarillo: bubble (blister) packing, pet prescriptions, refills and transfers, delivery, curbside pickup, vaccines and medication reviews. Medicare & Medi-Cal accepted.",
     page_hero("Services", "Our pharmacy services", "Everything you'd expect from your pharmacy, plus the extra time and care you get from an independent one.")
     + f'<section class="section"><div class="container"><div class="grid-2">{svc_cards}</div>'
     + '<p class="notice" style="margin-top:28px">Not sure if we can help? Call us. If we can\'t treat it, we\'ll point you to the right place.</p></div></section>'
     + CTA,
     ld(svc_ld) + crumbs("Services", "services.html"))

# ================= REFILL =================
refill = page_hero("Refill a Prescription", "Request a refill", "Send us your prescription number and we'll have it ready. We'll call you if anything needs attention.") + f"""
<section class="section"><div class="container grid-2">
  <form class="form" data-form="Refill request" data-success="Thank you! Your refill request was received. We'll contact you when it's ready or if we need anything." novalidate>
    <div class="notice warn">⚠️ Running out of a critical medication today? Please <a href="tel:{TEL}">call us</a> instead of using this form.</div>
    <div class="form-row">
      <div class="field"><label for="r-name">Full name <span class="req">*</span></label><input id="r-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="r-dob">Date of birth <span class="req">*</span></label><input id="r-dob" name="date_of_birth" type="date" required></div>
    </div>
    <div class="form-row">
      <div class="field"><label for="r-phone">Phone <span class="req">*</span></label><input id="r-phone" name="phone" type="tel" required autocomplete="tel"></div>
      <div class="field"><label for="r-email">Email</label><input id="r-email" name="email" type="email" autocomplete="email"></div>
    </div>
    <div class="field"><label>Prescription (Rx) numbers <span class="req">*</span></label>
      <div class="rx-list"><div class="rx-item"><input name="rx_number_1" inputmode="numeric" placeholder="Rx number" required aria-label="Prescription number 1"></div></div>
      <button type="button" class="link-btn" data-add-rx>+ Add another prescription</button>
      <div class="hint">The Rx number is printed on your medication label.</div>
    </div>
    <div class="form-row">
      <div class="field"><label for="r-pickup">Pickup or delivery?</label>
        <select id="r-pickup" name="pickup_or_delivery"><option>Pickup at the pharmacy</option><option>Delivery (we'll confirm your address)</option><option>Curbside pickup</option></select></div>
      <div class="field"><label for="r-for">Prescription is for</label>
        <select id="r-for" name="prescription_for"><option>Myself</option><option>A family member</option><option>My pet</option></select></div>
    </div>
    <div class="form-row">
      <div class="field"><label for="r-when">When do you need it?</label>
        <select id="r-when" name="needed_by"><option>As soon as possible</option><option>Today</option><option>Tomorrow</option><option>Within the week</option></select></div>
      <div class="field"><label>How should we contact you?</label>
        <div class="radio-group"><label><input type="radio" name="contact_pref" value="Phone call" checked> Call</label><label><input type="radio" name="contact_pref" value="Text"> Text</label><label><input type="radio" name="contact_pref" value="Email"> Email</label></div></div>
    </div>
    <div class="field"><label for="r-notes">Notes for the pharmacist</label><textarea id="r-notes" name="notes" rows="3" placeholder="e.g. no refills left, change in dose, new insurance…"></textarea></div>
    <label class="consent"><input type="checkbox" name="consent" required> I consent to {NAME} contacting me about this request. I understand this form is not for emergencies.</label>
    <button class="btn btn-red" type="submit">Send refill request</button>
    <div class="form-msg" role="status" aria-live="polite"></div>
  </form>
  <div>
    <h2>How it works</h2>
    <ol class="steps">
      <li><strong>Send your request</strong><span>Enter your Rx number(s) from your label.</span></li>
      <li><strong>We prepare it</strong><span>If you have no refills left, we contact your prescriber for you.</span></li>
      <li><strong>We let you know</strong><span>You'll get a call, text or email when it's ready for pickup or delivery.</span></li>
    </ol>
    <div class="card"><h3>Pickup hours</h3><table class="hours-table"><tbody data-hours></tbody></table>
      <p>Please allow a few hours for requests to be processed. Requests sent after closing are handled the next business day.</p></div>
  </div>
</div></section>"""
page("refill.html", f"Refill a Prescription Online | {NAME} Camarillo",
     "Request a prescription refill online at Healing Rx Pharmacy in Camarillo, CA. Enter your Rx number and we'll have it ready for pickup or delivery.",
     refill, crumbs("Refill a Prescription", "refill.html"))

# ================= TRANSFER =================
transfer = page_hero("Transfer", "Transfer your prescriptions to us", "Switching is free and easy. Tell us where your prescriptions are now and we'll do the rest.") + f"""
<section class="section"><div class="container grid-2">
  <form class="form" data-form="Prescription transfer" data-success="Thank you! We received your transfer request. We'll contact your previous pharmacy and let you know when everything is ready." novalidate>
    <h2 style="font-size:1.2rem">Your information</h2>
    <div class="form-row">
      <div class="field"><label for="t-name">Full name <span class="req">*</span></label><input id="t-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="t-dob">Date of birth <span class="req">*</span></label><input id="t-dob" name="date_of_birth" type="date" required></div>
    </div>
    <div class="form-row">
      <div class="field"><label for="t-phone">Phone <span class="req">*</span></label><input id="t-phone" name="phone" type="tel" required autocomplete="tel"></div>
      <div class="field"><label for="t-email">Email</label><input id="t-email" name="email" type="email" autocomplete="email"></div>
    </div>
    <h2 style="font-size:1.2rem;margin-top:10px">Current pharmacy</h2>
    <div class="form-row">
      <div class="field"><label for="t-ph">Pharmacy name <span class="req">*</span></label><input id="t-ph" name="current_pharmacy" required></div>
      <div class="field"><label for="t-php">Pharmacy phone</label><input id="t-php" name="current_pharmacy_phone" type="tel"></div>
    </div>
    <div class="field"><label for="t-what">What should we transfer?</label>
      <select id="t-what" name="transfer_what"><option>All my prescriptions</option><option>Only specific prescriptions (list below)</option></select></div>
    <div class="field"><label for="t-list">Medications or notes</label><textarea id="t-list" name="notes" rows="3" placeholder="Medication names, or anything we should know"></textarea></div>
    <div class="field"><label for="t-ins">Insurance</label><input id="t-ins" name="insurance" placeholder="e.g. Medicare Part D, Medi-Cal, Blue Shield…"></div>
    <label class="consent"><input type="checkbox" name="consent" required> I authorize {NAME} to request the transfer of my prescriptions and medication records from my current pharmacy.</label>
    <button class="btn btn-red" type="submit">Request transfer</button>
    <div class="form-msg" role="status" aria-live="polite"></div>
  </form>
  <div>
    <h2>Why switch to Healing Rx?</h2>
    <ul class="checklist">
      <li>Shorter waits and a pharmacist who knows you</li>
      <li>We handle the transfer. You don't need to call anyone</li>
      <li>Most insurance accepted, including Medicare Part D and Medi-Cal</li>
      <li>Local prescription delivery</li>
    </ul>
    <div class="card" style="margin-top:20px"><h3>Prefer to call?</h3><p>Just give us your name, date of birth and your current pharmacy's name. We'll take it from there.</p><p style="margin-top:12px"><a class="btn btn-blue btn-sm" href="tel:{TEL}">📞 {PHONE}</a></p></div>
  </div>
</div></section>"""
page("transfer.html", f"Transfer Your Prescription to {NAME} | Camarillo, CA",
     "Switch pharmacies easily. Transfer your prescriptions to Healing Rx Pharmacy in Camarillo, CA. We contact your old pharmacy for you. Free and fast.",
     transfer, crumbs("Transfer", "transfer.html"))

# ================= BUBBLE PACKING =================
bp_faq = [FAQS[i] for i, (q, _) in enumerate(FAQS) if q.startswith("What is bubble packing")]
bp_ld = {"@context": "https://schema.org", "@type": "Service", "name": "Bubble packing (blister packaging) for medications",
         "serviceType": "Medication blister packaging", "provider": {"@id": SITE + "/#pharmacy"}, "areaServed": "Camarillo, CA",
         "description": "Medications organized into sealed bubble packs by day and time of day, for seniors, caregivers and anyone on several medications."}
bubble = page_hero("Bubble Packing", "Bubble packing in Camarillo", "Our specialty: all your medications organized by day and time in easy pop-out packs, so you never have to wonder whether you took your dose.") + f"""
<section class="section"><div class="container grid-2 specialty">
  <div>
    <h2>What is bubble packing?</h2>
    <p style="color:var(--muted)">Bubble packing (also called blister packing) puts each dose of your medications into its own sealed bubble on a card, organized by day and time of day. Instead of opening several bottles, you just pop out the next bubble.</p>
    <ul class="checklist">
      <li><strong>Fewer missed or doubled doses:</strong> an empty bubble means the dose was taken</li>
      <li><strong>No more sorting pills</strong> into weekly organizers</li>
      <li><strong>Peace of mind for caregivers</strong>, who can check at a glance</li>
      <li><strong>Every pack checked by a pharmacist</strong> before it leaves the pharmacy</li>
    </ul>
  </div>
  <div class="pack-visual" aria-hidden="true">
    <div class="pack-head"><span>MON</span><span>TUE</span><span>WED</span><span>THU</span><span>FRI</span><span>SAT</span><span>SUN</span></div>
    {{''.join('<div class="pack-row"><b>' + t + '</b>' + ''.join('<i class="' + ('done' if (n < 3) else '') + '"></i>' for n in range(7)) + '</div>' for t in ['AM','NOON','PM','BED'])}}
  </div>
</div></section>

<section class="section alt"><div class="container grid-2">
  <div>
    <span class="eyebrow">Who it's for</span>
    <h2>Is bubble packing right for you?</h2>
    <ul class="checklist">
      <li>You take <strong>several medications</strong> at different times of day</li>
      <li>You or a loved one <strong>sometimes forget</strong> whether a dose was taken</li>
      <li>You're a <strong>caregiver</strong> managing medications for a parent or family member</li>
      <li>You have trouble <strong>opening bottles</strong> or reading small labels</li>
      <li>You're coming home from the <strong>hospital</strong> with new medications</li>
    </ul>
  </div>
  <div class="card">
    <h3>Getting started is easy</h3>
    <ol class="steps" style="margin-top:18px">
      <li><strong>Call or visit us</strong><span>Tell us you'd like bubble packing. Already at another pharmacy? We'll transfer your prescriptions.</span></li>
      <li><strong>We review your medications</strong><span>Our pharmacist goes over everything you take and sets up your schedule.</span></li>
      <li><strong>Pick up or get it delivered</strong><span>Your packs are prepared on schedule, ready when you need them.</span></li>
    </ol>
    <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-red" href="tel:{TEL}">📞 Call {PHONE}</a><a class="btn btn-outline" href="transfer.html">Transfer prescriptions</a></div>
  </div>
</div></section>
{CTA}"""
page("bubble-packing.html", f"Bubble Packing (Blister Packs) in Camarillo, CA | {NAME}",
     "Healing Rx Pharmacy in Camarillo specializes in bubble packing: medications organized by day and time in easy pop-out blister packs. Ideal for seniors and caregivers. Call (805) 914-5157.",
     bubble, ld(bp_ld) + crumbs("Bubble Packing", "bubble-packing.html"))

# ================= FAQ =================
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
page("faq.html", f"Pharmacy FAQ | Refills, Transfers, Insurance | {NAME} Camarillo",
     "Answers to common questions about Healing Rx Pharmacy in Camarillo, CA: refills, transfers, insurance, Medicare, delivery, vaccines and hours.",
     page_hero("FAQ", "Frequently asked questions", "Can't find your answer? Call us. We're happy to help.")
     + f'<section class="section"><div class="container" style="max-width:820px"><div class="faq">{faq_html(FAQS)}</div></div></section>' + CTA,
     ld(faq_ld) + crumbs("FAQ", "faq.html"))

# ================= CONTACT =================
contact = page_hero("Contact", "Contact &amp; directions", f"Visit us at {ADDR}, call {PHONE}, or send us a message.") + f"""
<section class="section"><div class="container grid-2">
  <div>
    <div class="card" style="margin-bottom:20px">
      <span class="status" data-status>Checking hours…</span>
      <table class="hours-table" style="margin-top:16px"><tbody data-hours></tbody></table>
      <p style="margin-top:10px"><strong>📍 {ADDR}</strong></p>
      <p><strong>📞 <a href="tel:{TEL}">{PHONE}</a></strong></p>
      <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-blue btn-sm" href="tel:{TEL}">Call now</a><a class="btn btn-outline btn-sm" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></div>
    </div>
    <div class="map-wrap"><iframe src="{EMBED}" title="Map to {NAME}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
  <form class="form" data-form="Contact message" novalidate>
    <h2 style="font-size:1.3rem">Send us a message</h2>
    <p style="color:var(--muted)">For general questions, product availability or feedback. Please don't include detailed medical information here.</p>
    <div class="field"><label for="c-name">Name <span class="req">*</span></label><input id="c-name" name="name" required autocomplete="name"></div>
    <div class="form-row">
      <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="c-email">Email <span class="req">*</span></label><input id="c-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field"><label for="c-topic">Topic</label><select id="c-topic" name="topic"><option>General question</option><option>Product availability</option><option>Vaccine appointment</option><option>Bubble packing</option><option>Pet prescription</option><option>Delivery</option><option>Medication review</option><option>Free consultation</option><option>Feedback</option></select></div>
    <div class="field"><label for="c-msg">Message <span class="req">*</span></label><textarea id="c-msg" name="message" rows="5" required></textarea></div>
    <button class="btn btn-red" type="submit">Send message</button>
    <div class="form-msg" role="status" aria-live="polite"></div>
  </form>
</div></section>"""
page("contact.html", f"Contact {NAME} | 2412 N Ponderosa Dr, Camarillo, CA",
     "Contact Healing Rx Pharmacy: 2412 N Ponderosa Dr, Suite B106, Camarillo, CA 93010. Call (805) 914-5157. Hours, directions and an online contact form.",
     contact, crumbs("Contact", "contact.html"))

# ================= 404 =================
page("404.html", f"Page not found | {NAME}", "Page not found.",
     '<section class="section"><div class="container" style="text-align:center;max-width:620px"><h1>Page not found</h1><p style="color:var(--muted)">The page you\'re looking for doesn\'t exist.</p><a class="btn btn-red" href="index.html">Back to home</a></div></section>',
     '<meta name="robots" content="noindex">\n')

# ================= sitemap / robots / favicon =================
pages = ["", "services.html", "bubble-packing.html", "refill.html", "transfer.html", "faq.html", "contact.html"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in pages:
        f.write(f"  <url><loc>{SITE}/{p}</loc><changefreq>monthly</changefreq><priority>{'1.0' if p == '' else '0.8'}</priority></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
# logo.png and favicon.png are cropped from assets/flyer.png (replace with originals when available)
print("built")
