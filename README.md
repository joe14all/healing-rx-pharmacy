# Healing Rx Pharmacy — website

Static website (HTML + CSS + a little JS). No server or database needed.
Open `index.html` in a browser to preview.

## Pages
| File | Purpose |
|---|---|
| index.html | Home: hero, live "Open now" badge, quick actions, services, map, FAQ |
| services.html | All services (anchors: #prescriptions #transfers #minor-ailments #vaccines #medscheck #packaging #chronic #otc) |
| refill.html | Online refill request form |
| transfer.html | Prescription transfer form |
| faq.html | FAQ (with Google FAQ structured data) |
| contact.html | Hours, map, contact form |
| 404.html, sitemap.xml, robots.txt | Housekeeping / SEO |

## Before launch — checklist
0. **Preview mode is ON** (pages tell Google not to index them). At launch set `PREVIEW = False`
   in `_build/build.py` and run `python3 _build/build.py`.
1. **Business details** come from the pharmacy's flyer: 2412 N Ponderosa Dr, Suite B106,
   Camarillo CA 93010 · (805) 914-5157 · Mon–Fri 9:30–5.
   Online directories still show old numbers (805-861-3696, 805-484-8208). Update them via the
   Google Business Profile, Yelp, Apple Maps and Bing Places so they match.
2. **Services** match the flyer: immunizations, free consultation, easy transfer, delivery, curbside
   pickup, medication reviews, free blood pressure check; most insurance, Medi-Cal, Medicare, cash discount.
3. **Buy a domain** and replace `https://www.healingrxcamarillo.com` everywhere (it's a placeholder):
   `grep -rl healingrxcamarillo.com . | xargs sed -i '' 's#https://www.healingrxcamarillo.com#https://YOURDOMAIN#g'`
4. **Turn on the forms.** Create a free form at https://formspree.io (sign up with the pharmacy email),
   paste the endpoint into `formEndpoint` at the top of `assets/main.js`.
   Until then, forms politely ask visitors to call.
   ⚠️ Refill/transfer forms send personal health information (PHI). Under HIPAA the pharmacy should use
   a form service that will sign a Business Associate Agreement (BAA) (e.g. Jotform's HIPAA-compliant plan; check
   that any service you pick signs a BAA), deliver to an inbox the pharmacy controls, and enable 2FA.
   If that's too much, delete the refill/transfer forms and keep the "call us" buttons.
5. **Fix the map pin.** In `index.html` JSON-LD, adjust `geo` latitude/longitude to the exact spot
   (right-click the pharmacy in Google Maps → copy coordinates).
6. **Add social links** (Facebook/Instagram) to `"sameAs": []` in the JSON-LD on index.html.
7. **Logo:** the mortar-and-pestle mark is an SVG recreation of the flyer logo (in `_build/build.py`,
   `LOGO_SVG`). If the designer has the original logo file (SVG/PNG), drop it in `assets/` and swap it in.
   Brand fonts: PT Serif Bold ("HealingRx"), Oswald ("PHARMACY", headlines). Colors: blue #1f3f99, red #d71920.
8. Optional: add real store photos.

## Changing hours or phone
- `_build/build.py` → constants at the top (PHONE, TEL, STREET…), then run `python3 _build/build.py`
- `assets/main.js` → the `PHARMACY` block (drives the open/closed badge and hours tables)
- `index.html` → JSON-LD `openingHoursSpecification` (what Google reads)
- FAQ answer "What are your hours?" in faq.html / index.html

`_build/build.py` is the generator that produced the HTML pages (shared header/footer).
Editing the HTML directly is fine too.

## Deploy (free)
- **Netlify:** drag this folder onto https://app.netlify.com/drop, then connect the domain.
- or **GitHub Pages / Cloudflare Pages.**

## After launch — SEO
1. **Google Business Profile** (most important for a local pharmacy): claim/verify it under the new
   owners, set the website URL, hours, photos, and services. Ask happy customers for reviews.
2. **Google Search Console:** add the domain and submit `sitemap.xml`.
3. Keep name/address/phone **identical** everywhere (website, Google, Facebook, directories).
4. Test structured data: https://search.google.com/test/rich-results
