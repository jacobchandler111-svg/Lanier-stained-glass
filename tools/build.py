"""Build the Lanier Stained Glass site into public/.

    python tools/build.py

Steps: generate location, service and church pages from the data files in tools/, wrap every page in the shared head/header/footer,
turn photos into resized WebP + JPEG with <picture> markup, compile Tailwind (inlined into each page),
then write sitemap.xml, robots.txt, _headers, _redirects and 404.html.

Page sources live in src/pages/<route>/index.html:
    <!--meta {json: title, description, og_title, og_description, noindex, draft, scripts} -->
    <script type="application/ld+json">...</script>   (page-specific schema, optional)
    <!--/head-->
    <main id="main">...</main>
"""
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import quote

from PIL import Image, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "public"
sys.path.insert(0, str(ROOT / "tools"))
from churches import GUIDES, HUB_FAQS  # noqa: E402
from counties import COUNTIES  # noqa: E402
from galleries import GALLERIES  # noqa: E402
from home_guides import HOME_GUIDES  # noqa: E402
from locations import STATES, TOWNS  # noqa: E402
from projects import PROJECTS  # noqa: E402
from reviews import CHECKED, FAQS as REVIEW_FAQS, JOBS, RATINGS  # noqa: E402
from services import PAGES as SERVICE_PAGES  # noqa: E402

SITE = "https://lanierstainedglass.com"  # change here only; page sources are rewritten to match
SOURCE_SITE = "https://lanierstainedglass.com"  # the address written in src/pages
WORKER = "lanier-stained-glass"  # must match "name" in wrangler.jsonc

# Web3Forms access key for Ricky's inbox (public by design: it can only send to that inbox).
# While this is empty the contact page shows call and email buttons instead of a form that goes nowhere.
FORM_KEY = ""

BIZ = {
    "name": "Lanier Stained Glass",
    "owner": "Ricky Dorsey",
    "phone": "(678) 776-1325",
    "tel": "+16787761325",
    "email": "LanierStainedGlass@gmail.com",
    "street": "5221 Palmero Ct",
    "city": "Buford",
    "state": "GA",
    "zip": "30518",
    "lat": 34.1348974,
    "lng": -83.9618229,
    "maps": "https://maps.google.com/?cid=11288703061900469673",
    "facebook": "https://www.facebook.com/LanierStainedGlass/",
    "homeadvisor": "https://www.homeadvisor.com/rated.LanierStainedGlass.43308696.html",
    "google_review": "https://g.page/r/Caklceufh6mcEBM/review",
}

SERVICES = [
    ("church-restoration", "Church Restoration", "Repair and restoration of church windows across Georgia and the Southeast."),
    ("new-church-windows", "New Church Windows", "New stained glass for sanctuaries and chapels, from design to installation."),
    ("historic-window-restoration", "Historic Window Restoration", "Rebuilding old stained and leaded windows that have started to fail."),
    ("custom-design", "Custom Design", "New windows and panels, worked out with you from design to installation."),
    ("stained-leaded-glass", "Stained Glass Doors and Leaded Glass", "Leaded panels for front doors, sidelights, transoms and windows, in color or clear beveled glass."),
    ("residential-repair", "Stained Glass Repair", "Cracked glass, sagging lead and broken solder in stained and leaded windows."),
    ("door-glass-repair", "Front Door Glass Repair", "Leaded, beveled and stained glass in doors, sidelights and transoms."),
    ("beveled-glass", "Beveled Glass Repair", "Broken bevels replaced, and new beveled panels for doors, sidelights and windows."),
    ("lamp-repair", "Lamp Repair", "Cracked pieces and loose solder in stained glass and Tiffany-style shades."),
    ("bathroom-windows", "Bathroom Windows", "Stained and leaded glass that lets in daylight and blurs the view."),
    ("colored-textured-glass", "Colored and Textured Glass", "Color, light and privacy for entries, stairways and other rooms."),
]
SERVICE_BY_SLUG = {s[0]: s for s in SERVICES}

NAV = [("/about/", "About"), ("/churches/", "Churches"), ("/services/", "Services"), ("/locations/", "Service Area"),
       ("/gallery/", "Gallery"), ("/contact/", "Contact")]

PHOTO_WIDTHS = (600, 1000, 1600)
PHOTO_SETTINGS = "max1600 jpg80 webp76m6 " + repr(PHOTO_WIDTHS)  # change this text if the encoding below changes


def esc(s):
    return html.escape(s, quote=True)


def fmt_minutes(m):
    if m < 55:
        return f"about {int(round(m / 5.0) * 5)} minutes"
    if m < 75:
        return "about an hour"
    half_hours = round(m / 30.0)
    h, half = divmod(half_hours, 2)
    if half_hours == 3:
        return "about an hour and a half"
    word = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
    if half:
        return f"about {word[h]} and a half hours"
    return f"about {word[h]} hour{'s' if h != 1 else ''}"


def short_hours(m):
    """Compact form for tables: 45 min, 1 hr, 2.5 hrs."""
    if m < 55:
        return f"{int(round(m / 5.0) * 5)} min"
    if m < 75:
        return "1 hr"
    hh = round(m / 30.0) / 2
    return f"{hh:g} hrs"


# ---------------------------------------------------------------- schema

def town_state(t):
    """The state a town page belongs to. Towns are in Georgia unless they say otherwise."""
    return next(x for x in STATES if x["slug"] == t.get("state", "georgia"))


def place(t):
    return f"{t['name']}, {town_state(t)['abbr']}"


def business_schema():
    area = [{"@type": "State", "name": s["name"]} for s in STATES]
    area += [{"@type": "City", "name": place(t)} for t in TOWNS]
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": f"{SITE}/#business",
        "name": BIZ["name"],
        "url": f"{SITE}/",
        "image": f"{SITE}/assets/og-default.jpg",
        "logo": f"{SITE}/assets/favicon.svg",
        "telephone": BIZ["tel"],
        "email": BIZ["email"],
        "address": {"@type": "PostalAddress", "streetAddress": BIZ["street"], "addressLocality": BIZ["city"],
                    "addressRegion": BIZ["state"], "postalCode": BIZ["zip"], "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": BIZ["lat"], "longitude": BIZ["lng"]},
        "hasMap": BIZ["maps"],
        "areaServed": area,
        "sameAs": [BIZ["facebook"], BIZ["homeadvisor"]],
        "founder": {"@type": "Person", "name": BIZ["owner"]},
        "slogan": "Stained glass, made and restored by hand",
        "knowsAbout": ["Stained glass design", "Stained glass repair", "Church stained glass restoration",
                       "Historic window restoration", "Leaded glass", "Stained glass lamp repair", "Leaded glass door repair", "Church windows"],
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "description": d,
                                                    "url": f"{SITE}/services/{slug}/"}}
                for slug, n, d in SERVICES
            ],
        },
    }


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def breadcrumb(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": SITE + path} for i, (name, path) in enumerate(items)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for q, a in faqs]}


# ---------------------------------------------------------------- layout

def header(route):
    def link(href, label, mobile=False):
        active = route == href or (href != "/" and route.startswith(href))
        cur = ' aria-current="page"' if route == href else (' aria-current="true"' if active else "")
        if mobile:
            return f'<a href="{href}"{cur} class="px-2 py-3 rounded hover:bg-navy-900/5">{label}</a>'
        return f'<a href="{href}"{cur} class="py-2 hover:text-navy-700{" text-navy-700 underline underline-offset-4" if active else ""}">{label}</a>'

    desktop = "\n          ".join(link(h, l) for h, l in NAV)
    mobile = "\n            ".join(link(h, l, True) for h, l in NAV)
    return f"""<a href="#main" class="lsg-skip sr-only">Skip to content</a>
  <header class="border-b border-brass-600/30 bg-parchment-50/95 backdrop-blur sticky top-0 z-40">
    <div class="mx-auto max-w-6xl px-4 py-3">
      <div class="flex items-center justify-between gap-4">
        <a href="/" class="font-display text-xl md:text-2xl text-navy-900 leading-none tracking-wide py-2">
          LANIER <span class="text-navy-700">STAINED GLASS</span>
        </a>
        <nav aria-label="Primary" class="hidden lg:flex gap-6 text-sm font-medium">
          {desktop}
        </nav>
        <a href="tel:{BIZ['tel']}" class="hidden lg:inline-block whitespace-nowrap bg-navy-700 text-white text-sm font-semibold px-4 py-2 rounded hover:bg-cobalt-500 transition">{BIZ['phone']}</a>
        <details class="lg:hidden relative">
          <summary class="list-none cursor-pointer p-3 -m-2" aria-label="Open menu">
            <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="text-navy-900" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
          </summary>
          <nav aria-label="Mobile" class="absolute right-0 mt-3 w-60 bg-parchment-50 border border-brass-600/40 rounded shadow-lg p-3 text-base font-medium flex flex-col gap-1">
            {mobile}
            <a href="tel:{BIZ['tel']}" class="mt-2 bg-navy-700 text-white text-center px-3 py-3 rounded hover:bg-cobalt-500">{BIZ['phone']}</a>
          </nav>
        </details>
      </div>
    </div>
  </header>"""


def footer():
    towns = "\n".join(f'<li><a href="/locations/{t["slug"]}/" class="inline-block py-1 hover:text-white">{place(t)}</a></li>' for t in TOWNS)
    states = "\n".join(f'<li><a href="/locations/{s["slug"]}/" class="inline-block py-1 hover:text-white">{s["name"]}</a></li>' for s in STATES)
    services = "\n".join(f'<li><a href="/services/{slug}/" class="inline-block py-1 hover:text-white">{n}</a></li>' for slug, n, _ in SERVICES)
    guides = "\n".join(f'<li><a href="/churches/{slug}/" class="inline-block py-1 hover:text-white">{g["card"][0]}</a></li>' for slug, g in GUIDES.items())
    help_links = "\n".join(f'<li><a href="/guides/{slug}/" class="inline-block py-1 hover:text-white">{g["card"][0]}</a></li>' for slug, g in HOME_GUIDES.items())
    return f"""<footer class="bg-navy-900 text-ice-300 border-t border-white/10">
    <div class="mx-auto max-w-6xl grid sm:grid-cols-2 lg:grid-cols-4 gap-8 px-4 py-12 text-sm">
      <div>
        <p class="font-display text-xl text-white tracking-wide">LANIER STAINED GLASS</p>
        <p class="mt-2 italic font-script text-base">"Trust in the Lord with all thine heart..." Proverbs 3:5-6</p>
        <p class="mt-3">{BIZ['street']}<br/>{BIZ['city']}, {BIZ['state']} {BIZ['zip']}</p>
        <p class="mt-3"><a href="tel:{BIZ['tel']}" class="inline-block py-1 hover:text-white">{BIZ['phone']}</a><br/>
        <a href="mailto:{BIZ['email']}" class="inline-block py-1 hover:text-white break-all">{BIZ['email']}</a></p>
      </div>
      <div>
        <p class="text-white font-semibold mb-2">Services</p>
        <ul>{services}</ul>
        <p class="text-white font-semibold mt-5 mb-2">For Churches</p>
        <ul>{guides}</ul>
      </div>
      <div>
        <p class="text-white font-semibold mb-2">Near the Studio</p>
        <ul>{towns}</ul>
        <p class="text-white font-semibold mt-5 mb-2"><a href="/guides/" class="hover:underline">Stained Glass Help</a></p>
        <ul>{help_links}</ul>
      </div>
      <div>
        <p class="text-white font-semibold mb-2">States We Cover</p>
        <ul>{states}</ul>
        <p class="mt-3">Every county in all six states. <a href="/locations/" class="underline hover:text-white">Service area</a></p>
      </div>
    </div>
    <div class="border-t border-white/10 pt-4 pb-20 lg:pb-4 px-4 text-center text-xs flex flex-wrap justify-center gap-x-6 gap-y-2">
      <span class="inline-block py-1">&copy; Lanier Stained Glass</span>
      <a href="/about/" class="inline-block py-1 hover:text-white">About</a>
      <a href="/gallery/" class="inline-block py-1 hover:text-white">Gallery</a>
      <a href="/reviews/" class="inline-block py-1 hover:text-white">Reviews</a>
      <a href="/contact/" class="inline-block py-1 hover:text-white">Contact</a>
    </div>
  </footer>"""


def mail_link(title):
    """A mailto address with the subject and the questions we always ask already filled in."""
    subject = "Photo for an estimate: " + html.unescape(title.split(" | ")[0])
    body = "Name:\nPhone:\nTown:\nWhat happened, or what you would like:\nRough size:\n\n(Attach a photo of the whole piece and a close-up.)"
    return f"mailto:{BIZ['email']}?subject={quote(subject)}&amp;body={quote(body)}"


def mobile_bar():
    return f"""<nav aria-label="Quick contact" class="lg:hidden fixed bottom-0 inset-x-0 z-30 grid grid-cols-2 bg-navy-900 border-t border-white/20 text-center text-sm font-semibold">
    <a href="tel:{BIZ['tel']}" class="py-4 text-white">Call</a>
    <a href="{{{{MAIL}}}}" class="py-4 bg-amber-500 text-navy-900">Email a Photo</a>
  </nav>"""


def page_html(route, meta, head_extra, main, css, scripts, photo=None):
    title = meta["title"]
    desc = meta["description"]
    og_t = meta.get("og_title") or title
    og_d = meta.get("og_description") or desc
    robots = '\n  <meta name="robots" content="noindex" />' if meta.get("noindex") else ""
    og_image = f"{SITE}/assets/og/{photo}.jpg" if photo else f"{SITE}/assets/og-default.jpg"
    script_tags = "".join(f'\n  <script src="{s}" defer></script>' for s in scripts)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{SITE}{route}" />{robots}
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg" />
  <link rel="icon" type="image/png" sizes="96x96" href="/assets/favicon-96.png" />
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" />
  <meta name="theme-color" content="#0F2A4A" />
  <meta property="og:title" content="{og_t}" />
  <meta property="og:description" content="{og_d}" />
  <meta property="og:image" content="{og_image}" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:url" content="{SITE}{route}" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preload" href="/assets/fonts/cinzel-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <style>{css}</style>
  {ld(business_schema())}
  {head_extra}
</head>
<body class="bg-parchment-50 text-lead-900 font-body antialiased">
  {header(route)}

  {main}

  {footer()}
  {mobile_bar()}{script_tags}
</body>
</html>
""".replace("{{MAIL}}", mail_link(title))


# ---------------------------------------------------------------- generated pages

def cta_band(heading, text, button="Send a Message" if FORM_KEY else "Contact Us"):
    return f"""<section class="bg-navy-900 text-white">
      <div class="mx-auto max-w-3xl px-4 py-16 text-center">
        <h2 class="font-display text-3xl tracking-wide">{heading}</h2>
        <p class="mt-4 text-ice-300">{text}</p>
        <div class="mt-6 flex flex-wrap justify-center gap-4">
          <a href="tel:{BIZ['tel']}" class="bg-amber-500 text-navy-900 font-semibold px-6 py-3 rounded hover:bg-marigold-400 transition">Call {BIZ['phone']}</a>
          <a href="/contact/" class="border border-ice-300 text-white px-6 py-3 rounded hover:bg-white/10 transition">{button}</a>
          <a href="{{{{MAIL}}}}" class="border border-ice-300 text-white px-6 py-3 rounded hover:bg-white/10 transition">Email a Photo</a>
        </div>
      </div>
    </section>"""


def faq_block(faqs):
    items = "\n".join(
        f"""<details class="border border-brass-600/30 bg-white rounded p-4">
          <summary class="font-semibold text-navy-900 cursor-pointer">{esc(q)}</summary>
          <p class="mt-3 text-sm">{a}</p>
        </details>""" for q, a in faqs)
    return f"""<section class="mx-auto max-w-4xl px-4 py-14">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">COMMON QUESTIONS</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 space-y-3">{items}</div>
    </section>"""


def service_cards(order):
    rest = [s for s in SERVICES if s[0] not in order]
    first = [SERVICE_BY_SLUG[s] for s in order]
    big = "\n".join(f"""<a href="/services/{slug}/" class="group border border-brass-600/30 bg-white p-5 rounded hover:border-navy-700 hover:shadow-md transition">
          <h3 class="font-display text-lg text-navy-900 tracking-wide">{n.upper()}</h3>
          <p class="mt-2 text-sm">{d}</p>
          <span class="mt-3 inline-block text-navy-700 text-sm font-semibold group-hover:underline">Learn more</span>
        </a>""" for slug, n, d in first)
    small = " · ".join(f'<a href="/services/{slug}/" class="text-navy-700 font-semibold hover:underline">{n}</a>' for slug, n, _ in rest)
    return f"""<div class="mt-8 grid md:grid-cols-3 gap-5">{big}</div>
      <p class="mt-5 text-sm">Also: {small}</p>
      <p class="mt-3 text-sm">Looking after a church? Start with <a href="/churches/" class="text-navy-700 font-semibold hover:underline">stained glass for churches</a>. Photos: <a href="/gallery/church-windows/" class="text-navy-700 font-semibold hover:underline">church windows</a> and <a href="/gallery/doors-and-windows/" class="text-navy-700 font-semibold hover:underline">doors and home windows</a>. <a href="/reviews/" class="text-navy-700 font-semibold hover:underline">What customers have said</a>.</p>"""


TOWN_PHOTOS = {
    "buford-ga": ("residential-double-door-entry", "Leaded glass double entry doors"),
    "flowery-branch-ga": ("residential-bathroom-arched-tub", "Arched leaded glass window over a bathtub"),
    "sugar-hill-ga": ("leaded-clear-arched-diamond", "Clear leaded glass arched window with a diamond pattern"),
    "suwanee-ga": ("custom-geometric-circles", "Custom stained glass panel with a geometric circle design"),
    "gainesville-ga": ("church-sanctuary-arched-pair", "Pair of arched stained glass windows in a church sanctuary"),
    "lawrenceville-ga": ("residential-arched-diamond-entry", "Arched leaded glass entry window with a diamond pattern"),
    "atlanta-ga": ("church-gothic-sanctuary-finished", "Finished gothic stained glass windows in a sanctuary"),
    "cumming-ga": ("leaded-moorish-geometric", "Clear leaded glass window in a repeating Moorish pattern"),
    "marietta-ga": ("residential-arched-diamond-entry", "Arched front door with leaded glass in the door, sidelights and transom"),
    "athens-ga": ("church-paired-rose-medallion", "Pair of stained glass windows with round cross medallions"),
    "greenville-sc": ("residential-double-door-entry", "White double front doors with arched stained glass panels"),
    "asheville-nc": ("church-messiah-murphy", "Pointed-arch stained glass window in pink, blue, green and gold, set in a dark wood wall", "Episcopal Church of the Messiah, Murphy, North Carolina"),
    "chattanooga-tn": ("church-installation-six-windows", "Row of blue arched stained glass windows along a church wall"),
}


def paragraphs(items):
    return "".join(f'<p class="mt-4">{x}</p>' for x in items)


def focus_section(item):
    return f"""<section class="mx-auto max-w-4xl px-4 py-12">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">{item['focus_title']}</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="max-w-prose">{paragraphs(item['focus'])}</div>
    </section>"""


def photo_sections(items, width="max-w-5xl", pad="pt-14", caption=""):
    """Text on the left, one photo on the right. Used by service pages and the bigger town pages."""
    return "\n".join(f"""<section class="mx-auto {width} px-4 {pad} grid md:grid-cols-12 gap-8 items-center">
      <div class="md:col-span-7"><h2 class="font-display text-2xl text-navy-900 tracking-wide">{h}</h2>
        <div class="lsg-leading mt-3"></div>{paragraphs(paras)}</div>
      <figure class="md:col-span-5"><img src="/assets/photos/{ph}.jpg" alt="{a}" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:4/5;object-fit:cover;" loading="lazy" data-sizes="(min-width: 768px) 400px, 100vw" />{f'<figcaption class="mt-2 text-xs text-lead-900/70">{caption}</figcaption>' if caption else ""}</figure>
    </section>""" for h, ph, a, paras in items)


TOWN_COUNTY = {
    "buford-ga": "Buford is mostly in Gwinnett County, and part of it is in Hall County.",
    "flowery-branch-ga": "Flowery Branch is in Hall County.",
    "sugar-hill-ga": "Sugar Hill is in Gwinnett County.",
    "suwanee-ga": "Suwanee is in Gwinnett County.",
    "gainesville-ga": "Gainesville is the county seat of Hall County.",
    "lawrenceville-ga": "Lawrenceville is the county seat of Gwinnett County.",
    "atlanta-ga": "Atlanta is mostly in Fulton County, and part of it is in DeKalb County.",
    "cumming-ga": "Cumming is the county seat of Forsyth County.",
    "marietta-ga": "Marietta is the county seat of Cobb County. Roswell and Alpharetta are in Fulton County.",
    "athens-ga": "Athens is the county seat of Clarke County.",
    "greenville-sc": "Greenville is the county seat of Greenville County.",
    "asheville-nc": "Asheville is the county seat of Buncombe County.",
    "chattanooga-tn": "Chattanooga is the county seat of Hamilton County.",
}


def town_page(t):
    name, route = t["name"], f"/locations/{t['slug']}/"
    state = town_state(t)
    away = state["slug"] != "georgia"
    others = [x for x in TOWNS if x["slug"] != t["slug"] and (town_state(x)["slug"] != "georgia") == away]
    if t.get("home"):
        trip = "Our studio is here"
        trip_detail = f"{BIZ['street']}, {BIZ['city']}, GA {BIZ['zip']}."
    else:
        trip = fmt_minutes(t["minutes"]).capitalize() + " from the studio"
        trip_detail = f"{t['miles']:g} miles via {t['route']}, from {BIZ['street']} in Buford."
    faqs = t["faqs"]
    photo, alt, *where = TOWN_PHOTOS[t["slug"]]
    nearby = " · ".join(f'<a href="/locations/{x["slug"]}/" class="text-navy-700 hover:underline">{x["name"]}</a>' for x in others)
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-4xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <a href="/locations/" class="inline-block py-1.5 hover:underline">Service Area</a> · <span>{place(t)}</span>
    </nav>
    <section class="mx-auto max-w-4xl px-4 py-10 grid md:grid-cols-5 gap-10 items-start">
      <div class="md:col-span-3">
        <p class="text-brass-600 uppercase tracking-wider text-xs font-semibold">Service Area</p>
        <h1 class="font-display text-4xl md:text-5xl text-navy-900 mt-2 tracking-wide">{t['h1']}<br/><span class="text-navy-700 text-3xl md:text-4xl">in {name}, {state["name"]}</span></h1>
        <p class="mt-6 text-lg">{t['note']}</p>
        <div class="mt-6 border border-brass-600/40 bg-white p-5 rounded">
          <p class="text-brass-600 uppercase tracking-wider text-xs font-semibold">{trip}</p>
          <p class="mt-1 text-sm">{trip_detail}</p>
          <p class="mt-1 text-sm">{TOWN_COUNTY[t["slug"]]} <a href="/locations/{state["slug"]}/#counties" class="text-navy-700 underline">See every county we cover</a>.</p>
          <p class="mt-2 text-sm"><a href="{BIZ['maps']}" class="text-navy-700 font-semibold hover:underline">Open in Google Maps</a></p>
        </div>
      </div>
      <figure class="md:col-span-2">
        <img src="/assets/photos/{photo}.jpg" alt="{alt}" class="w-full rounded shadow-xl" style="aspect-ratio:4/5;object-fit:cover;" data-sizes="(min-width: 768px) 320px, 100vw" />
        <figcaption class="mt-2 text-xs text-lead-900/70">{where[0] if where else "Work by Lanier Stained Glass"}</figcaption>
      </figure>
    </section>
    {photo_sections(t.get("sections", []), "max-w-4xl", "py-7", "From our gallery")}
    {focus_section(t)}
    <section class="bg-white border-y border-brass-600/30">
      <div class="mx-auto max-w-4xl px-4 py-12">
        <h2 class="font-display text-2xl text-navy-900 tracking-wide">WHAT WE DO</h2>
        <div class="lsg-leading mt-3"></div>
        {service_cards(t['feature'])}
      </div>
    </section>
    {faq_block(faqs)}
    <section class="mx-auto max-w-4xl px-4 pb-14 text-sm">
      <h2 class="font-display text-lg text-navy-900 tracking-wide">{"OTHER CITIES" if away else "NEARBY"}</h2>
      <p class="mt-2">{nearby} · <a href="/locations/{state["slug"]}/" class="text-navy-700 hover:underline">All of {state["name"]}</a></p>
    </section>
    {cta_band("START WITH A PHOTO", f"Tell us about the window in {name}. A photo and a rough size are a good start.")}
  </main>"""
    meta = {
        "title": t["title"],
        "description": f"{t['summary']} " + (f"Call {BIZ['phone']}." if t.get("home") else f"Studio {fmt_minutes(t['minutes'])} away in Buford. Call {BIZ['phone']}."),
    }
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": f"Stained glass services in {place(t)}",
                  "provider": {"@id": f"{SITE}/#business"}, "areaServed": {"@type": "City", "name": f"{place(t)}"},
                  "url": SITE + route}
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), ("Service Area", "/locations/"), (f"{place(t)}", route)])),
                        ld(service_ld), ld(faq_schema(faqs))])
    if t.get("sections"):
        meta["scripts"] = ["/js/gallery.js"]
    return route, meta, head, main


COUNTY_BANDS = [(0, 50), (50, 100), (100, 150), (150, 200), (200, 300), (300, 450), (450, 700)]  # straight-line miles


def county_section(s):
    """Every county we cover in a state, grouped by distance so people can look theirs up."""
    near = COUNTIES[s["slug"]]
    intro = f"All {len(near)} counties in {s['name']} are in our service area."
    if max(m for _, m in near) > 450:
        intro += " The farthest ones are a long day's drive, so send photos of everything at the start."
    groups = []
    for low, high in COUNTY_BANDS:
        rows = [(n, m) for n, m in near if (low < m or low == 0) and m <= high]
        if not rows:
            continue
        label = f"Within {high} miles" if low == 0 else f"More than {low} miles" if high == 700 else f"{low} to {high} miles"
        items = "".join(f'<li class="flex justify-between gap-2 border-b border-brass-600/20 py-1.5"><span>{n} County</span><span class="whitespace-nowrap text-lead-900/70">{m} mi</span></li>' for n, m in rows)
        groups.append(f"""<details class="border border-brass-600/30 bg-white rounded p-4"{"" if groups else " open"}>
          <summary class="font-semibold text-navy-900 cursor-pointer">{label} ({len(rows)})</summary>
          <ul class="mt-3 grid sm:grid-cols-2 lg:grid-cols-3 gap-x-8 text-sm">{items}</ul>
        </details>""")
    return f"""<section id="counties" class="scroll-mt-24 mx-auto max-w-4xl px-4 pb-12">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">{s['name'].upper()} COUNTIES WE COVER</h2>
      <div class="lsg-leading mt-3"></div>
      <p class="mt-4 max-w-prose">{intro}</p>
      <div class="mt-5 space-y-3">{"".join(groups)}</div>
      <p class="mt-3 text-xs text-lead-900/70">Miles are a straight line from our studio to the middle of the county. The drive is longer.</p>
    </section>"""


STATE_PHOTOS = {
    "georgia": ("church-paired-rose-medallion", "Pair of stained glass windows with round cross medallions"),
    "tennessee": ("church-cross-sunrise-closeup", "Stained glass window of a white cross with sun rays in red, gold and green"),
    "south-carolina": ("church-arched-cross-crown", "Arched stained glass window with a crown medallion"),
    "north-carolina": ("church-messiah-murphy", "Pointed-arch stained glass window in pink, blue, green and gold, set in a dark wood wall", "Episcopal Church of the Messiah, Murphy"),
    "alabama": ("church-paired-arched-red", "Pair of arched church windows with red and blue borders"),
    "florida": ("church-gothic-cathedral-cross", "Blue gothic-arched stained glass window with a white cross"),
}


def state_page(s):
    name, route = s["name"], f"/locations/{s['slug']}/"
    cities = s["cities"]
    photo, alt, *where = STATE_PHOTOS[s["slug"]]
    pages = {t["name"]: f'<a href="/locations/{t["slug"]}/" class="text-navy-700 underline">{t["name"]}</a>' for t in TOWNS if town_state(t) is s}
    rows = "\n".join(f"""<tr class="border-t border-brass-600/20"><td class="py-2 pr-4">{pages.get(c, c)}, {s['abbr']}</td><td class="py-2 pr-4 text-right">{mi}</td><td class="py-2 text-right">{short_hours(m)}</td></tr>"""
                     for c, mi, m in cities)
    projects = ""
    if s.get("projects"):
        projects = f"""<section class="bg-white border-y border-brass-600/30">
      <div class="mx-auto max-w-4xl px-4 py-12 grid md:grid-cols-2 gap-10 items-center">
        <figure><img src="/assets/photos/historic-arched-julia-brown.jpg" alt="Arched stained glass window with a round medallion and a memorial inscription" class="w-full rounded shadow-xl" style="aspect-ratio:4/5;object-fit:cover;" loading="lazy" data-sizes="(min-width: 768px) 420px, 100vw" /><figcaption class="mt-2 text-xs text-lead-900/70">A church window from our gallery</figcaption></figure>
        <div>
          <p class="text-brass-600 uppercase tracking-wider text-xs font-semibold">Georgia Work</p>
          <h2 class="font-display text-2xl text-navy-900 tracking-wide mt-2">ROCK SPRINGS CHURCH, ELBERTON</h2>
          <p class="mt-4">In 2024 we restored the historic stained glass windows of Rock Springs Church in Elberton, a sanctuary built in the early 1900s.</p>
          <a href="/gallery/rock-springs-church/" class="mt-4 inline-block text-navy-700 font-semibold hover:underline">See the Rock Springs project</a>
          <p class="mt-4 text-sm">Also in Georgia: <a href="/gallery/shiloh-baptist-church/" class="text-navy-700 font-semibold hover:underline">Shiloh Baptist Church in Carlton</a>, with before and after photos.</p>
          <p class="mt-6 text-sm">Near the studio: {" · ".join(f'<a href="/locations/{t["slug"]}/" class="text-navy-700 hover:underline">{t["name"]}</a>' for t in TOWNS if town_state(t) is s)}</p>
        </div>
      </div>
    </section>"""
    others = " · ".join(f'<a href="/locations/{x["slug"]}/" class="text-navy-700 hover:underline">{x["name"]}</a>' for x in STATES if x["slug"] != s["slug"])
    faqs = s["faqs"]
    home_links = " · ".join(f'<a href="/services/{x}/" class="text-navy-700 font-semibold hover:underline">{SERVICE_BY_SLUG[x][1]}</a>'
                            for x in ("residential-repair", "door-glass-repair", "stained-leaded-glass", "lamp-repair"))
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-4xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <a href="/locations/" class="inline-block py-1.5 hover:underline">Service Area</a> · <span>{name}</span>
    </nav>
    <section class="mx-auto max-w-4xl px-4 py-10 grid md:grid-cols-5 gap-10 items-start">
      <div class="md:col-span-3">
      <p class="text-brass-600 uppercase tracking-wider text-xs font-semibold">Service Area</p>
      <h1 class="font-display text-4xl md:text-5xl text-navy-900 mt-2 tracking-wide">STAINED GLASS IN {name.upper()}<br/><span class="text-navy-700 text-2xl md:text-3xl">church windows, repair, restoration and leaded glass</span></h1>
      <p class="mt-6 text-lg max-w-prose">{s['lead']}</p>
      <p class="mt-4 max-w-prose">{s['second']}</p>
      </div>
      <figure class="md:col-span-2">
        <img src="/assets/photos/{photo}.jpg" alt="{alt}" class="w-full rounded shadow-xl" style="aspect-ratio:4/5;object-fit:cover;" data-sizes="(min-width: 768px) 340px, 100vw" />
        <figcaption class="mt-2 text-xs text-lead-900/70">{where[0] if where else "Work by Lanier Stained Glass"}</figcaption>
      </figure>
    </section>
    {projects}
    {focus_section(s)}
    <section class="bg-white border-y border-brass-600/30 mb-12">
      <div class="mx-auto max-w-4xl px-4 py-12">
        <h2 class="font-display text-2xl text-navy-900 tracking-wide">{s['home_title']}</h2>
        <div class="lsg-leading mt-3"></div>
        <div class="max-w-prose">{paragraphs(s['home'])}</div>
        <p class="mt-5 text-sm">{home_links}</p>
      </div>
    </section>
    <section class="mx-auto max-w-4xl px-4 pb-12 grid md:grid-cols-2 gap-10">
      <div>
        <h2 class="font-display text-2xl text-navy-900 tracking-wide">DISTANCE FROM BUFORD</h2>
        <div class="lsg-leading mt-3"></div>
        <table class="mt-4 w-full text-sm">
          <caption class="sr-only">Approximate road distance and drive time from our Buford studio to cities in {name}</caption>
          <thead><tr class="text-left text-xs uppercase tracking-wider text-brass-600"><th scope="col" class="pb-2">City</th><th scope="col" class="pb-2 text-right pr-4">Miles</th><th scope="col" class="pb-2 text-right">Drive</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        <p class="mt-3 text-xs text-lead-900/70">Approximate road miles and drive times without heavy traffic.</p>
      </div>
      <div>
        <h2 class="font-display text-2xl text-navy-900 tracking-wide">FOR CHURCHES</h2>
        <div class="lsg-leading mt-3"></div>
        <ul class="mt-4 space-y-4">
          {"".join(f'<li><a href="/services/{slug}/" class="font-semibold text-navy-700 hover:underline">{n}</a><br/><span class="text-sm">{d}</span></li>' for slug, n, d in [SERVICE_BY_SLUG[x] for x in ("church-restoration", "new-church-windows", "historic-window-restoration")])}
        </ul>
        <p class="mt-5 text-sm"><a href="/churches/" class="text-navy-700 font-semibold hover:underline">Stained glass for churches</a> · <a href="/gallery/church-windows/" class="text-navy-700 font-semibold hover:underline">Church window photos</a> · <a href="/reviews/" class="text-navy-700 font-semibold hover:underline">Customer reviews</a></p>
      </div>
    </section>
    {county_section(s)}
    {faq_block(faqs)}
    <section class="mx-auto max-w-4xl px-4 pb-14 text-sm">
      <h2 class="font-display text-lg text-navy-900 tracking-wide">OTHER STATES WE COVER</h2>
      <p class="mt-2">{others}</p>
    </section>
    {cta_band(f"A PROJECT IN {name.upper()}?", "Send photos of the windows and where they are, and we will talk it through.")}
  </main>"""
    meta = {
        "title": f"Church Stained Glass Repair and Restoration in {name}",
        "description": (f"Church window restoration, stained glass repair and new windows in {name}. "
                        f"We travel from Buford, GA. Free estimates: {BIZ['phone']}."),
    }
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": f"Stained glass repair and church windows in {name}",
                  "provider": {"@id": f"{SITE}/#business"}, "areaServed": {"@type": "State", "name": name}, "url": SITE + route}
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), ("Service Area", "/locations/"), (name, route)])),
                        ld(service_ld), ld(faq_schema(faqs))])
    return route, meta, head, main


def service_page(slug):
    p = SERVICE_PAGES[slug]
    name = SERVICE_BY_SLUG[slug][1]
    route = f"/services/{slug}/"
    photo, alt = p["photo"]
    bullets = lambda items: "".join(f'<li class="flex gap-3"><span class="text-brass-600" aria-hidden="true">&#9670;</span><span>{i}</span></li>' for i in items)
    strip = "\n".join(f'''<img src="/assets/photos/{ph}.jpg" alt="{a}" class="lsg-zoomable w-full rounded shadow-md" style="aspect-ratio:4/5;object-fit:cover;" loading="lazy" data-sizes="(min-width: 640px) 300px, 100vw" />''' for ph, a in p["gallery"])
    featured = ""
    if p.get("featured"):
        featured = """<section class="mx-auto max-w-4xl px-4 pt-14">
      <a href="/gallery/rock-springs-church/" class="block border border-brass-600/30 bg-white p-6 rounded hover:border-navy-700 transition">
        <p class="text-brass-600 uppercase tracking-wider text-xs font-semibold">Featured Restoration</p>
        <h2 class="font-display text-xl text-navy-900 tracking-wide mt-2">ROCK SPRINGS CHURCH, ELBERTON, GA (2024)</h2>
        <p class="mt-2 text-sm">We restored the stained glass windows of this early-1900s Georgia church.</p>
        <span class="mt-3 inline-block text-navy-700 text-sm font-semibold">See the project</span>
      </a>
    </section>"""
    sections = photo_sections(p.get("sections", []))
    if p.get("note"):
        sections += focus_section({"focus_title": p["note"][0], "focus": p["note"][1]})
    churchy = "church" in slug or "historic" in slug
    photo_link = {"lamp-repair": "", "custom-design": ""}.get(slug, f'<a href="/gallery/church-windows/" class="text-navy-700 font-semibold hover:underline">More church window photos</a> · ' if churchy
                  else f'<a href="/gallery/doors-and-windows/" class="text-navy-700 font-semibold hover:underline">More door and home window photos</a> · ')
    if slug == "custom-design":
        photo_link = ('<a href="/gallery/church-windows/" class="text-navy-700 font-semibold hover:underline">Church windows</a> · '
                      '<a href="/gallery/doors-and-windows/" class="text-navy-700 font-semibold hover:underline">Doors and home windows</a> · ')
    hub_line = ('<p class="mb-3"><strong class="text-navy-900">For churches:</strong> repair, new windows and help with planning are on '
                '<a href="/churches/" class="text-navy-700 font-semibold hover:underline">stained glass for churches</a>.</p>') if churchy else (
                '<p class="mb-3"><strong class="text-navy-900">More questions?</strong> See our <a href="/guides/" class="text-navy-700 font-semibold hover:underline">stained glass repair and care guides</a>.</p>')
    related = " · ".join(f'<a href="/services/{x}/" class="text-navy-700 font-semibold hover:underline">{n}</a>' for x, n, _ in SERVICES if x != slug)
    area = " · ".join(f'<a href="/locations/{s["slug"]}/" class="text-navy-700 hover:underline">{s["name"]}</a>' for s in [{"slug": "atlanta-ga", "name": "Atlanta"}, *STATES])
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-5xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <a href="/services/" class="inline-block py-1.5 hover:underline">Services</a> · <span>{name}</span>
    </nav>
    <section class="mx-auto max-w-5xl px-4 py-10 grid md:grid-cols-12 gap-10 items-center">
      <div class="md:col-span-7">
        <h1 class="font-display text-4xl md:text-5xl text-navy-900 tracking-wide">{p["h1"][0]}<br/><span class="text-navy-700 text-2xl">{p["h1"][1]}</span></h1>
        <p class="mt-6 text-lg">{p["intro"][0]}</p>
        <p class="mt-4">{p["intro"][1]}</p>
        <div class="mt-8 flex flex-wrap gap-3">
          <a href="/contact/" class="bg-navy-700 text-white font-semibold px-6 py-3 rounded hover:bg-cobalt-500 transition">Get a Free Estimate</a>
          <a href="tel:{BIZ["tel"]}" class="border border-navy-700 text-navy-700 font-semibold px-6 py-3 rounded hover:bg-navy-900/5 transition">{BIZ["phone"]}</a>
          <a href="{{{{MAIL}}}}" class="border border-navy-700 text-navy-700 font-semibold px-6 py-3 rounded hover:bg-navy-900/5 transition">Email a Photo</a>
        </div>
      </div>
      <div class="md:col-span-5">
        <img src="/assets/photos/{photo}.jpg" alt="{alt}" class="lsg-zoomable w-full rounded shadow-xl" style="aspect-ratio:4/5;object-fit:cover;" data-sizes="(min-width: 768px) 400px, 100vw" />
      </div>
    </section>
    <section class="bg-white border-y border-brass-600/30">
      <div class="mx-auto max-w-5xl px-4 py-12 grid md:grid-cols-2 gap-10">
        <div><h2 class="font-display text-2xl text-navy-900 tracking-wide">{p["list_title"]}</h2><ul class="mt-4 space-y-2">{bullets(p["list"])}</ul></div>
        <div><h2 class="font-display text-2xl text-navy-900 tracking-wide">{p["side_title"]}</h2><ul class="mt-4 space-y-2">{bullets(p["side"])}</ul></div>
      </div>
    </section>
    {featured}
    {sections}
    <section class="mx-auto max-w-5xl px-4 pt-14">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">FROM OUR GALLERY</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid sm:grid-cols-3 gap-5">{strip}</div>
      <p class="mt-4 text-sm">{photo_link}<a href="/gallery/" class="text-navy-700 font-semibold hover:underline">See all photos</a></p>
    </section>
    {faq_block(p["faqs"])}
    {guide_strip() if "church" in slug or "historic" in slug else help_strip()}
    <section class="mx-auto max-w-4xl px-4 pb-14 text-sm">
      {hub_line}
      <p><strong class="text-navy-900">Other services:</strong> {related} · <a href="/services/" class="text-navy-700 font-semibold hover:underline">All services</a></p>
      <p class="mt-3"><strong class="text-navy-900">Where we work:</strong> {area} · <a href="/locations/" class="text-navy-700 hover:underline">Full service area</a></p>
      <p class="mt-3"><strong class="text-navy-900">Who does the work:</strong> <a href="/about/" class="text-navy-700 font-semibold hover:underline">Ricky Dorsey, stained glass artist</a> · <a href="/reviews/" class="text-navy-700 font-semibold hover:underline">Customer reviews</a></p>
    </section>
    {cta_band(*p["cta"])}
  </main>"""
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": name, "description": SERVICE_BY_SLUG[slug][2],
                  "provider": {"@id": f"{SITE}/#business"},
                  "areaServed": [{"@type": "State", "name": s["name"]} for s in STATES], "url": SITE + route}
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), ("Services", "/services/"), (name, route)])), ld(service_ld), ld(faq_schema(p["faqs"]))])
    return route, {"title": p["title"], "description": p["description"], "scripts": ["/js/gallery.js"]}, head, main


def guide_cards(skip=None):
    return "\n".join(f"""<a href="/churches/{slug}/" class="group block border border-brass-600/30 bg-white p-5 rounded hover:border-navy-700 hover:shadow-md transition">
          <h3 class="font-display text-lg text-navy-900 tracking-wide">{g['card'][0].upper()}</h3>
          <p class="mt-2 text-sm">{g['card'][1]}</p>
          <span class="mt-3 inline-block text-navy-700 text-sm font-semibold group-hover:underline">Read this</span>
        </a>""" for slug, g in GUIDES.items() if slug != skip)


def help_cards(skip=None):
    return "\n".join(f"""<a href="/guides/{slug}/" class="group block border border-brass-600/30 bg-white p-5 rounded hover:border-navy-700 hover:shadow-md transition">
          <h3 class="font-display text-lg text-navy-900 tracking-wide">{g['card'][0].upper()}</h3>
          <p class="mt-2 text-sm">{g['card'][1]}</p>
          <span class="mt-3 inline-block text-navy-700 text-sm font-semibold group-hover:underline">Read this</span>
        </a>""" for slug, g in HOME_GUIDES.items() if slug != skip)


def help_strip():
    return f"""<section class="mx-auto max-w-4xl px-4 pb-12">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">STAINED GLASS HELP</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid sm:grid-cols-2 gap-5">{help_cards()}</div>
    </section>"""


def guide_strip():
    return f"""<section class="mx-auto max-w-4xl px-4 pb-12">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">HELP FOR CHURCHES</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid md:grid-cols-3 gap-5">{guide_cards()}</div>
    </section>"""


def churches_page():
    route = "/churches/"
    work = "\n".join(f"""<a href="/services/{slug}/" class="group block border border-brass-600/30 bg-white rounded overflow-hidden hover:border-navy-700 hover:shadow-md transition">
          <img src="/assets/photos/{ph}.jpg" alt="{alt}" class="w-full" style="aspect-ratio:4/3;object-fit:cover;" loading="lazy" data-sizes="(min-width: 768px) 320px, 100vw" />
          <div class="p-5"><h3 class="font-display text-lg text-navy-900 tracking-wide">{title}</h3>
          <p class="mt-2 text-sm">{text}</p>
          <span class="mt-3 inline-block text-navy-700 text-sm font-semibold group-hover:underline">Learn more</span></div>
        </a>""" for slug, title, text, ph, alt in [
        ("church-restoration", "REPAIR AND RESTORATION", "Cracked glass, bowed panels, worn lead and leaks.", "church-paired-arched-red", "Pair of arched church windows with red and blue borders"),
        ("new-church-windows", "NEW WINDOWS", "Crosses, symbols, memorial windows and simple color.", "church-cross-sunrise-closeup", "Stained glass window of a white cross with sun rays"),
        ("historic-window-restoration", "HISTORIC WINDOWS", "Old windows that need to be taken apart and rebuilt.", "church-arched-medallion", "Tall arched stained glass window with a round scene of Christ")])
    states = " · ".join(f'<a href="/locations/{s["slug"]}/" class="text-navy-700 hover:underline">{s["name"]}</a>' for s in STATES)
    main = f"""<main id="main">
    <section class="relative bg-navy-900 text-white overflow-hidden">
      <div class="absolute inset-0 lsg-glasslight opacity-90"></div>
      <div class="relative mx-auto max-w-6xl px-4 py-14 md:py-20 grid md:grid-cols-12 gap-10 items-center">
        <div class="md:col-span-7">
          <h1 class="font-display text-4xl md:text-5xl leading-tight tracking-wide">STAINED GLASS<br/><span class="text-marigold-400">FOR CHURCHES</span></h1>
          <p class="mt-6 max-w-xl text-lg text-ice-300">Church windows are a big part of what we do. Ricky Dorsey repairs and restores old ones and makes new ones, for congregations in Georgia and five nearby states.</p>
          <div class="mt-8 flex flex-wrap gap-3">
            <a href="/contact/" class="bg-amber-500 text-navy-900 font-semibold px-6 py-3 rounded hover:bg-marigold-400 transition">Get a Free Estimate</a>
            <a href="/gallery/church-windows/" class="border border-ice-300 text-white px-6 py-3 rounded hover:bg-white/10 transition">See Church Windows</a>
          </div>
        </div>
        <div class="md:col-span-5">
          <img src="/assets/photos/church-gothic-sanctuary-finished.jpg" alt="Gothic-arched stained glass cross window in a sanctuary" class="w-full rounded shadow-2xl" style="aspect-ratio:4/5;object-fit:cover;" data-sizes="(min-width: 768px) 440px, 100vw" />
        </div>
      </div>
    </section>
    <section class="mx-auto max-w-5xl px-4 py-14">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">WHAT WE DO FOR CHURCHES</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid md:grid-cols-3 gap-5">{work}</div>
    </section>
    <section class="bg-white border-y border-brass-600/30">
      <div class="mx-auto max-w-4xl px-4 py-14">
        <h2 class="font-display text-2xl text-navy-900 tracking-wide">ROCK SPRINGS CHURCH, ELBERTON, GEORGIA</h2>
        <p class="mt-4 max-w-prose">We restored the stained glass at Rock Springs Church in 2024. The sanctuary was built in the early 1900s. The church wrote:</p>
        <blockquote class="lsg-quote mt-6">"A very special thank you to Lanier Stained Glass for their hard work and dedication to their craft. Our windows are beautiful and provide a whole new feel to the sanctuary."</blockquote>
        <a href="/gallery/rock-springs-church/" class="mt-6 inline-block text-navy-700 font-semibold hover:underline">See the project</a>
      </div>
    </section>
    <section class="mx-auto max-w-5xl px-4 pt-14">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">BEFORE AND AFTER: SHILOH BAPTIST CHURCH, CARLTON, GEORGIA</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid sm:grid-cols-2 gap-5">{"".join(f'<figure><img src="/assets/photos/{ph}.jpg" alt="{alt}" class="w-full rounded" style="aspect-ratio:4/3;object-fit:cover;" loading="lazy" data-sizes="(min-width: 640px) 480px, 100vw" /><figcaption class="mt-2 text-sm"><strong class="text-navy-900">{label.capitalize()}.</strong> {text}</figcaption></figure>' for ph, label, alt, text in PROJECTS[0]["photos"])}</div>
      <a href="/gallery/shiloh-baptist-church/" class="mt-5 inline-block text-navy-700 font-semibold hover:underline">See the Shiloh windows</a>
    </section>
    <div class="pt-14">{guide_strip()}</div>
    {faq_block(HUB_FAQS)}
    <section class="mx-auto max-w-4xl px-4 pb-14 text-sm"><p><strong class="text-navy-900">Where we work:</strong> {states}</p>
      <p class="mt-3"><strong class="text-navy-900">Who does the work:</strong> <a href="/about/" class="text-navy-700 font-semibold hover:underline">Ricky Dorsey, stained glass artist</a> · <a href="/reviews/" class="text-navy-700 font-semibold hover:underline">Customer reviews</a></p></section>
    {cta_band("TELL US ABOUT YOUR CHURCH", "Send photos of the windows and the town the church is in. Estimates are free.")}
  </main>"""
    meta = {"title": "Stained Glass Windows for Churches | Lanier Stained Glass",
            "description": "Stained glass for churches: repair, restoration and new windows in Georgia, Tennessee, the Carolinas, Alabama and Florida. Free estimates. (678) 776-1325."}
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), ("Churches", route)])), ld(faq_schema(HUB_FAQS))])
    return route, meta, head, main


def guide_page(slug):
    church = slug in GUIDES
    g = GUIDES[slug] if church else HOME_GUIDES[slug]
    parent, parent_name = ("/churches/", "Churches") if church else ("/guides/", "Stained Glass Help")
    route = f"{parent}{slug}/"
    links = [("church-restoration", "Church repair and restoration"), ("new-church-windows", "New church windows"), ("historic-window-restoration", "Historic window restoration")] if church else g["links"]
    tail = [("/churches/", "Stained glass for churches"), ("/gallery/church-windows/", "Church window photos")] if church else [("/services/", "All services"), ("/gallery/doors-and-windows/", "Door and home window photos")]
    more = " · ".join(f'<a href="{u}" class="text-navy-700 font-semibold hover:underline">{n}</a>' for u, n in [(f"/services/{x}/", n) for x, n in links] + tail)
    sections = "\n".join(f"""<section class="mt-10"><h2 class="font-display text-xl md:text-2xl text-navy-900 tracking-wide">{h}</h2>
      <div class="mt-3">{body}</div></section>""" for h, body in g["sections"])
    sources = "".join(f'<li><a class="text-navy-700 underline" href="{u}" rel="noopener">{esc(n)}</a></li>' for n, u in g["sources"])
    checked = f'<p class="mt-2">{g["checked"]}</p>' if g.get("checked") else ""
    article = {"@context": "https://schema.org", "@type": "Article", "headline": html.unescape(g["title"].split(" | ")[0]), "description": html.unescape(g["description"]),
               "url": SITE + route, "mainEntityOfPage": SITE + route, "datePublished": g.get("published", "2026-12-23"),
               "author": {"@id": f"{SITE}/#business"}, "publisher": {"@id": f"{SITE}/#business"}}
    if g.get("photo"):
        article["image"] = f"{SITE}/assets/photos/{g['photo'][0]}.jpg"
    source_box = (f'<div class="mt-12 border-t border-brass-600/30 pt-5 text-sm"><p class="font-semibold text-navy-900">Sources</p>'
                  f'<ul class="mt-2 list-disc pl-5 space-y-1">{sources}</ul>{checked}</div>') if sources else ""
    lead = f'\n      <p class="mt-4">{g["lead"]}</p>' if g.get("lead") else ""
    figure = ""
    if g.get("photo"):
        ph, alt = g["photo"]
        figure = (f'<figure class="mt-8"><img src="/assets/photos/{ph}.jpg" alt="{alt}" class="w-full rounded shadow-md" style="aspect-ratio:16/9;object-fit:cover;" '
                  f'data-sizes="(min-width: 768px) 736px, 100vw" /><figcaption class="mt-2 text-xs text-lead-900/70">From our gallery</figcaption></figure>')
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-3xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <a href="{parent}" class="inline-block py-1.5 hover:underline">{parent_name}</a> · <span>{g["card"][0]}</span>
    </nav>
    <article class="mx-auto max-w-3xl px-4 py-10">
      <h1 class="font-display text-4xl md:text-5xl text-navy-900 tracking-wide">{g["h1"][0]}<br/><span class="text-navy-700 text-2xl">{g["h1"][1]}</span></h1>
      <p class="mt-6 text-lg">{g["intro"]}</p>{lead}
      {figure}
      {sections}
      {source_box}
    </article>
    {faq_block(g["faqs"])}
    <section class="mx-auto max-w-4xl px-4 pb-14">
      <h2 class="font-display text-xl text-navy-900 tracking-wide">{"MORE FOR CHURCHES" if church else "MORE HELP"}</h2>
      <div class="mt-5 grid md:grid-cols-2 gap-5">{guide_cards(skip=slug) if church else help_cards(skip=slug)}</div>
      <p class="mt-5 text-sm">{more}</p>
    </section>
    {cta_band(*g["cta"])}
  </main>"""
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), (parent_name, parent), (g["card"][0], route)])), ld(faq_schema(g["faqs"])), ld(article)])
    return route, {"title": g["title"], "description": g["description"], "scripts": ["/js/gallery.js"] if g.get("scripts") else []}, head, main


def gallery_page(slug):
    g, route = GALLERIES[slug], f"/gallery/{slug}/"
    figures = "\n".join(f"""<figure class="border border-brass-600/30 bg-white rounded overflow-hidden">
          <img src="/assets/photos/{ph}.jpg" alt="{alt}" class="lsg-zoomable w-full" style="aspect-ratio:4/5;object-fit:cover;"{' loading="lazy"' if i else ''} data-sizes="(min-width: 1024px) 330px, (min-width: 640px) 50vw, 100vw" />
          <figcaption class="p-4 text-sm"><strong class="font-display text-navy-900 block tracking-wide">{name}</strong>{text}</figcaption>
        </figure>""" for i, (ph, name, alt, text) in enumerate(g["photos"]))
    links = " · ".join(f'<a href="{u}" class="text-navy-700 font-semibold hover:underline">{n}</a>' for u, n in g["links"])
    other = " · ".join(f'<a href="/gallery/{s}/" class="text-navy-700 font-semibold hover:underline">{x["name"]}</a>' for s, x in GALLERIES.items() if s != slug)
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-6xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <a href="/gallery/" class="inline-block py-1.5 hover:underline">Gallery</a> · <span>{g["name"]}</span>
    </nav>
    <section class="mx-auto max-w-6xl px-4 py-10">
      <h1 class="font-display text-4xl md:text-5xl text-navy-900 tracking-wide">{g["h1"][0]}<br/><span class="text-navy-700 text-2xl">{g["h1"][1]}</span></h1>
      <p class="mt-6 text-lg max-w-prose">{g["intro"]}</p>
      <div class="mt-10 grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{figures}</div>
      <p class="mt-10 text-sm"><strong class="text-navy-900">Related:</strong> {links}</p>
      <p class="mt-3 text-sm"><strong class="text-navy-900">More photos:</strong> {other} · <a href="/gallery/" class="text-navy-700 font-semibold hover:underline">Full gallery</a></p>
      <p class="mt-3 text-sm"><strong class="text-navy-900">The studio:</strong> <a href="/about/" class="text-navy-700 font-semibold hover:underline">About Ricky Dorsey</a> · <a href="/reviews/" class="text-navy-700 font-semibold hover:underline">Customer reviews</a></p>
    </section>
    {cta_band(*g["cta"])}
  </main>"""
    gallery_ld = {"@context": "https://schema.org", "@type": "ImageGallery", "name": g["title"].split(" | ")[0], "url": SITE + route,
                  "publisher": {"@id": f"{SITE}/#business"},
                  "image": [{"@type": "ImageObject", "contentUrl": f"{SITE}/assets/photos/{ph}.jpg", "caption": re.sub(r"<[^>]+>", "", text)} for ph, _, _, text in g["photos"]]}
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), ("Gallery", "/gallery/"), (g["name"], route)])), ld(gallery_ld)])
    return route, {"title": g["title"], "description": g["description"], "scripts": ["/js/gallery.js"]}, head, main


def project_page(p):
    route = f"/gallery/{p['slug']}/"
    figures = "\n".join(f"""<figure class="border border-brass-600/30 bg-white rounded overflow-hidden">
          <img src="/assets/photos/{ph}.jpg" alt="{alt}" class="lsg-zoomable w-full" style="aspect-ratio:4/3;object-fit:cover;"{' loading="lazy"' if i > 1 else ''} data-sizes="(min-width: 768px) 480px, 100vw" />
          <figcaption class="p-4 text-sm"><strong class="font-display text-navy-900 block tracking-wide">{label}</strong>{text}</figcaption>
        </figure>""" for i, (ph, label, alt, text) in enumerate(p["photos"]))
    sections = "\n".join(f"""<h2 class="font-display text-2xl text-navy-900 tracking-wide mt-12">{t}</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="max-w-prose">{paragraphs(items)}</div>""" for t, items in p["sections"])
    links = " · ".join(f'<a href="{u}" class="text-navy-700 font-semibold hover:underline">{n}</a>' for u, n in p["links"])
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-5xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <a href="/gallery/" class="inline-block py-1.5 hover:underline">Gallery</a> · <span>{p["name"]}</span>
    </nav>
    <article class="mx-auto max-w-5xl px-4 py-10">
      <h1 class="font-display text-4xl md:text-5xl text-navy-900 tracking-wide">{p["name"].upper()}<br/><span class="text-navy-700 text-2xl">stained glass windows in {p["place"]}</span></h1>
      <p class="mt-6 text-lg max-w-prose">{p["intro"]}</p>
      <div class="mt-8 grid md:grid-cols-2 gap-6">{figures}</div>
      {sections}
      <p class="mt-12 border-t border-brass-600/30 pt-8 text-sm"><strong class="text-navy-900">Related:</strong> {links}</p>
    </article>
    {cta_band(*p["cta"])}
  </main>"""
    page_ld = {"@context": "https://schema.org", "@type": "ImageGallery", "name": f"{p['name']}, {p['place']}", "url": SITE + route,
               "publisher": {"@id": f"{SITE}/#business"}, "about": {"@type": "Place", "name": f"{p['name']}, {p['place']}"},
               "image": [{"@type": "ImageObject", "contentUrl": f"{SITE}/assets/photos/{ph}.jpg", "caption": text} for ph, _, _, text in p["photos"]]}
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), ("Gallery", "/gallery/"), (p["name"], route)])), ld(page_ld)])
    return route, {"title": p["title"], "description": p["description"], "scripts": ["/js/gallery.js"]}, head, main


def project_cards():
    """Cards for the gallery page. The last photo of each job is the finished one."""
    return "\n".join(f"""<a href="/gallery/{p['slug']}/" class="group mt-6 block border border-brass-600/30 bg-white rounded overflow-hidden hover:border-navy-700 hover:shadow-md transition">
        <div class="grid md:grid-cols-2 gap-0">
          <img src="/assets/photos/{p['photos'][-1][0]}.jpg" alt="{p['photos'][-1][2]}" class="w-full h-full object-cover" style="aspect-ratio:4/3;" loading="lazy" />
          <div class="p-6 flex flex-col justify-center">
            <p class="text-brass-600 uppercase tracking-wider text-xs font-semibold">Featured Project</p>
            <h2 class="font-display text-2xl text-navy-900 tracking-wide mt-2">{p['name'].upper()}</h2>
            <p class="text-sm text-navy-700 mt-1">{p['place']}</p>
            <p class="mt-4 text-sm">{p['card']}</p>
            <span class="mt-4 text-navy-700 text-sm font-semibold group-hover:underline">See the project</span>
          </div>
        </div>
      </a>""" for p in PROJECTS)


def help_page():
    route = "/guides/"
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-4xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <span>Stained Glass Help</span>
    </nav>
    <section class="mx-auto max-w-4xl px-4 py-10">
      <h1 class="font-display text-4xl md:text-5xl text-navy-900 tracking-wide">STAINED GLASS HELP</h1>
      <p class="mt-6 text-lg max-w-prose">Short answers to the questions people ask before they call: whether it can be fixed, what changes the price, how to clean it and what the words mean.</p>
      <h2 class="font-display text-2xl text-navy-900 tracking-wide mt-10">WINDOWS, DOORS AND LAMPS</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid sm:grid-cols-2 gap-5">{help_cards()}</div>
    </section>
    {guide_strip()}
    {cta_band("STILL HAVE A QUESTION?", "Send a photo and tell us what you are looking at.")}
  </main>"""
    meta = {"title": "Stained Glass Repair and Care Guides | Lanier Stained Glass",
            "description": "Plain answers about stained and leaded glass: repairing cracks, what changes the cost, how to clean it, and help for churches with old windows."}
    return route, meta, ld(breadcrumb([("Home", "/"), ("Stained Glass Help", route)])), main


def reviews_page():
    route = "/reviews/"
    boxes = "\n".join(f"""<a href="{BIZ[key]}" rel="noopener" class="border border-brass-600/30 bg-white p-6 rounded text-center hover:border-navy-700 transition"><span class="font-display text-4xl text-navy-700">{score}</span><span class="block mt-1 text-sm">out of 5 from {count} reviews on {where}</span><span class="block mt-3 text-navy-700 text-sm font-semibold">Read them on {where}</span></a>"""
                      for key, where, score, count in RATINGS)
    jobs = "\n".join(f"""<section class="mt-10"><h2 class="font-display text-xl md:text-2xl text-navy-900 tracking-wide">{title}</h2>
        <ul class="mt-4 space-y-4">{"".join(f'<li class="border border-brass-600/30 bg-white rounded p-4"><p>{text}</p><p class="mt-2 text-xs text-lead-900/70">{source}</p></li>' for text, source in items)}</ul>
        <p class="mt-4 text-sm">{" · ".join(f'<a href="{u}" class="text-navy-700 font-semibold hover:underline">{n}</a>' for u, n in links)}</p></section>""" for title, items, links in JOBS)
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-4xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <span>Reviews</span>
    </nav>
    <section class="mx-auto max-w-4xl px-4 py-10">
      <h1 class="font-display text-4xl md:text-5xl text-navy-900 tracking-wide">CUSTOMER REVIEWS<br/><span class="text-navy-700 text-2xl">windows, doors, lamps and churches</span></h1>
      <p class="mt-6 text-lg max-w-prose">People have reviewed Ricky Dorsey's work on HomeAdvisor and Google. Here are the ratings, and some of the jobs customers have told people about, in our words. The full reviews are on those sites.</p>
      <div class="mt-8 grid sm:grid-cols-2 gap-5">{boxes}</div>
      <p class="mt-3 text-xs text-lead-900/70">{CHECKED}</p>
      {jobs}
    </section>
    <section class="bg-white border-y border-brass-600/30">
      <div class="mx-auto max-w-4xl px-4 py-12">
        <h2 class="font-display text-2xl text-navy-900 tracking-wide">HAVE WE DONE WORK FOR YOU?</h2>
        <p class="mt-4 max-w-prose">If we repaired or made something for your home or your church, we would like to hear how it turned out. It helps to say what the job was.</p>
        <a href="{BIZ['google_review']}" rel="noopener" class="mt-6 inline-block bg-navy-700 text-white font-semibold px-6 py-3 rounded hover:bg-cobalt-500 transition">Leave a Google Review</a>
      </div>
    </section>
    {faq_block(REVIEW_FAQS)}
    {cta_band("HAVE SOMETHING LIKE THIS?", "Send a photo of the whole piece and a close-up. Estimates are free.")}
  </main>"""
    meta = {"title": "Customer Reviews | Lanier Stained Glass, Buford GA",
            "description": f"Reviews of Lanier Stained Glass in Buford, GA: {RATINGS[0][2]} from {RATINGS[0][3]} reviews on HomeAdvisor, plus jobs customers described: doors, windows, lamps and churches."}
    head = "\n  ".join([ld(breadcrumb([("Home", "/"), ("Reviews", route)])), ld(faq_schema(REVIEW_FAQS))])
    return route, meta, head, main


def hub_page():
    route = "/locations/"
    def cards(items):
        return "\n".join(f"""<a href="/locations/{t['slug']}/" class="block border border-brass-600/30 bg-white p-4 rounded hover:border-navy-700 hover:shadow-md transition">
          <span class="font-display text-navy-900 tracking-wide">{place(t).upper()}</span>
          <span class="block mt-1 text-sm">{'Home studio' if t.get('home') else f"{short_hours(t['minutes'])} · {t['miles']:g} miles"}</span>
        </a>""" for t in items)

    towns = cards([t for t in TOWNS if town_state(t)["slug"] == "georgia"])
    cities = cards([t for t in TOWNS if town_state(t)["slug"] != "georgia"])
    states = "\n".join(f"""<a href="/locations/{s['slug']}/" class="block border border-brass-600/30 bg-white p-5 rounded hover:border-navy-700 hover:shadow-md transition">
          <span class="font-display text-lg text-navy-900 tracking-wide">{s['name'].upper()}</span>
          <span class="block mt-1 text-sm">{", ".join(c[0] for c in s['cities'][:4])} and more</span>
          <span class="block mt-1 text-xs text-lead-900/70">Shortest drive: {s['cities'][0][0]}, about {short_hours(s['cities'][0][2])}</span>
        </a>""" for s in STATES)
    main = f"""<main id="main">
    <nav aria-label="Breadcrumb" class="mx-auto max-w-5xl px-4 pt-6 text-xs text-navy-700">
      <a href="/" class="inline-block py-1.5 hover:underline">Home</a> · <span>Service Area</span>
    </nav>
    <section class="mx-auto max-w-5xl px-4 py-10">
      <p class="text-brass-600 uppercase tracking-wider text-xs font-semibold">Where We Work</p>
      <h1 class="font-display text-4xl md:text-5xl text-navy-900 mt-2 tracking-wide">SERVICE AREA</h1>
      <p class="mt-6 text-lg max-w-prose">Our studio is in Buford, Georgia. From here we take on stained glass work in every county of six states: Georgia, Tennessee, South Carolina, North Carolina, Alabama and Florida. Pick a state below to find your county.</p>
      <p class="mt-4 max-w-prose">Church and historic window restoration, custom design, leaded glass and repairs. Send a photo and the town, and we will talk through the job.</p>
    </section>
    <section class="mx-auto max-w-5xl px-4 pb-12">
      <h2 class="font-display text-2xl text-navy-900 tracking-wide">NEAR THE STUDIO</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid sm:grid-cols-2 lg:grid-cols-4 gap-4">{towns}</div>
      <h2 class="mt-10 font-display text-2xl text-navy-900 tracking-wide">CITIES IN OTHER STATES</h2>
      <div class="lsg-leading mt-3"></div>
      <div class="mt-6 grid sm:grid-cols-2 lg:grid-cols-4 gap-4">{cities}</div>
      <p class="mt-3 text-xs text-lead-900/70">Drive times from Google Maps, from {BIZ['street']}, Buford.</p>
    </section>
    <section class="bg-white border-y border-brass-600/30">
      <div class="mx-auto max-w-5xl px-4 py-12">
        <h2 class="font-display text-2xl text-navy-900 tracking-wide">STATES WE COVER</h2>
        <div class="lsg-leading mt-3"></div>
        <div class="mt-6 grid sm:grid-cols-2 lg:grid-cols-3 gap-4">{states}</div>
      </div>
    </section>
    {cta_band("NOT SURE IF WE COVER YOU?", "Call or send a message with the town and a photo of the window.")}
  </main>"""
    meta = {
        "title": "Service Area | Lanier Stained Glass, Buford GA",
        "description": "Stained glass repair, custom windows and church restoration in every county of Georgia, Tennessee, the Carolinas, Alabama and Florida, from Buford, GA.",
    }
    head = ld(breadcrumb([("Home", "/"), ("Service Area", route)]))
    return route, meta, head, main


def not_found_page():
    main = """<main id="main" class="mx-auto max-w-3xl px-4 py-24 text-center">
    <h1 class="font-display text-4xl text-navy-900 tracking-wide">PAGE NOT FOUND</h1>
    <p class="mt-4">That page isn't here. Try the <a href="/" class="text-navy-700 underline">home page</a>, our <a href="/services/" class="text-navy-700 underline">services</a>, or <a href="/contact/" class="text-navy-700 underline">get in touch</a>.</p>
  </main>"""
    return "/404.html", {"title": "Page Not Found | Lanier Stained Glass", "description": "Page not found.", "noindex": True}, "", main


# ---------------------------------------------------------------- sources, images, css

def contact_form(body):
    """Keep the form when there is a key, otherwise keep the call/email block (both are in the page source)."""
    drop = "no-form" if FORM_KEY else "form"
    body = re.sub(rf"\s*<!--{drop}-->.*?<!--/{drop}-->", "", body, flags=re.S)
    return re.sub(r"\s*<!--/?(?:no-)?form-->", "", body).replace("{{FORM_KEY}}", FORM_KEY)


def read_source(path):
    text = path.read_text(encoding="utf-8").replace(SOURCE_SITE, SITE)
    m = re.match(r"<!--meta\s*(\{.*?\})\s*-->\s*(.*?)<!--/head-->\s*(.*)", text, re.S)
    if not m:
        raise SystemExit(f"bad source: {path}")
    return json.loads(m.group(1)), m.group(2).strip(), m.group(3).strip()


def route_for(path):
    rel = path.parent.relative_to(SRC / "pages").as_posix()
    return "/" if rel == "." else f"/{rel}/"


def process_photos(written):
    """Encode photos, skipping any whose source bytes and settings match the last build (.cache/photos.json)."""
    cache_file = ROOT / ".cache" / "photos.json"
    cache = json.loads(cache_file.read_text(encoding="utf-8")) if cache_file.exists() else {}
    keys = {}
    src_dir, out_dir = SRC / "assets" / "photos", OUT / "assets" / "photos"
    out_dir.mkdir(parents=True, exist_ok=True)

    def one(p):
        stem = p.stem
        keys[stem] = hashlib.sha256(p.read_bytes() + PHOTO_SETTINGS.encode()).hexdigest()
        fresh = cache.get(stem) == keys[stem]
        im = Image.open(p)
        im = im.convert("RGB")
        if max(im.size) > 1600:
            im.thumbnail((1600, 1600), Image.LANCZOS)
        jpg = out_dir / f"{stem}.jpg"
        written.add(jpg)
        if not (fresh and jpg.exists()):
            im.save(jpg, "JPEG", quality=80, optimize=True, progressive=True)  # no EXIF carried over
        widths = []
        for w in PHOTO_WIDTHS:
            if w > im.width and w != PHOTO_WIDTHS[0]:
                continue
            tw = min(w, im.width)
            webp = out_dir / f"{stem}-{w}.webp"
            written.add(webp)
            if not (fresh and webp.exists()):
                r = im if tw == im.width else im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS)
                r.save(webp, "WEBP", quality=76, method=6)
            widths.append((w, tw))
        # 1200x630 picture for link previews: the whole photo over a blurred copy of itself.
        og = OUT / "assets" / "og" / f"{stem}.jpg"
        written.add(og)
        if not (fresh and og.exists()):
            og.parent.mkdir(parents=True, exist_ok=True)
            card = ImageOps.fit(im, (1200, 630), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.55))
            front = ImageOps.contain(im, (1200, 630), Image.LANCZOS)
            card.paste(front, ((1200 - front.width) // 2, (630 - front.height) // 2))
            card.save(og, "JPEG", quality=80, optimize=True, progressive=True)
        return stem, (im.width, im.height, widths)

    with ThreadPoolExecutor(max_workers=4) as pool:
        dims = dict(pool.map(one, sorted(src_dir.glob("*.jpg"))))
    cache_file.parent.mkdir(exist_ok=True)
    cache_file.write_text(json.dumps(keys, indent=1, sort_keys=True), encoding="utf-8")
    return dims


def content_key(doc):
    """Fingerprint of what a reader sees in <main>: the words, the links and the photos. Menus and styling do not count."""
    main = re.search(r"<main.*?</main>", doc, re.S)
    main = main.group(0) if main else doc
    words = " ".join(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", " ", main, flags=re.S)).split())
    links = sorted(set(re.findall(r'<a\b[^>]*href="([^"]+)"', main)))
    photos = sorted(set(re.findall(r'<img\b[^>]*alt="([^"]*)"', main)))
    return hashlib.sha256(json.dumps([words, links, photos]).encode()).hexdigest()[:16]


def last_changed(docs):
    """Date each page's own content last changed, for the sitemap. Kept in tools/page_dates.json."""
    store = ROOT / "tools" / "page_dates.json"
    old = json.loads(store.read_text(encoding="utf-8")) if store.exists() else {}
    today = date.today().isoformat()
    new = {}
    for route, doc in docs.items():
        key = content_key(doc)
        new[route] = old[route] if old.get(route, {}).get("key") == key else {"date": today, "key": key}
    store.write_text(json.dumps(new, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return {r: v["date"] for r, v in new.items()}


IMG_RE = re.compile(r'<img\b([^>]*?)\bsrc="/assets/photos/([\w-]+)\.jpg"([^>]*?)/?>', re.S)


def pictures(body, dims, first_eager):
    state = {"first": first_eager}

    def rep(m):
        before, stem, after = m.group(1), m.group(2), m.group(3)
        attrs = (before + " " + after).strip()
        if stem not in dims:
            raise SystemExit(f"missing photo {stem}")
        w, h, widths = dims[stem]
        sizes = "(min-width: 1024px) 50vw, 100vw"
        sm = re.search(r'\sdata-sizes="([^"]+)"', " " + attrs)
        if sm:
            sizes = sm.group(1)
            attrs = re.sub(r'\s*data-sizes="[^"]+"', "", attrs)
        extra = ""
        if "loading=" not in attrs:
            if state["first"]:
                extra = ' fetchpriority="high"'
                state["first"] = False
            else:
                extra = ' loading="lazy"'
        else:
            state["first"] = False
        srcset = ", ".join(f"/assets/photos/{stem}-{wname}.webp {tw}w" for wname, tw in widths)
        return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}" />'
                f'<img src="/assets/photos/{stem}.jpg" {attrs} width="{w}" height="{h}" decoding="async"{extra} /></picture>')

    return IMG_RE.sub(rep, body)


def compile_css():
    tmp = OUT / "_site.css"
    npx = shutil.which("npx") or shutil.which("npx.cmd")
    subprocess.run([npx, "tailwindcss", "-c", str(ROOT / "tailwind.config.js"), "-i", str(SRC / "css" / "input.css"),
                    "-o", str(tmp), "--minify"], check=True, cwd=ROOT, capture_output=True)
    css = tmp.read_text(encoding="utf-8")
    tmp.unlink()
    return css


def hashed_copy(src, out_dir, written):
    data = src.read_bytes()
    h = hashlib.sha256(data).hexdigest()[:10]
    out_dir.mkdir(parents=True, exist_ok=True)
    name = f"{src.stem}.{h}{src.suffix}"
    (out_dir / name).write_bytes(data)
    written.add(out_dir / name)
    return f"/{out_dir.relative_to(OUT).as_posix()}/{name}"


# ---------------------------------------------------------------- main

def main():
    # Never delete folders: OneDrive locks them. Write in place, then remove files this build did not write.
    written = set()

    def put(path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        written.add(path)

    OUT.mkdir(exist_ok=True)
    for item in (SRC / "assets").rglob("*"):
        if item.is_file() and "photos" not in item.relative_to(SRC / "assets").parts:
            dest = OUT / "assets" / item.relative_to(SRC / "assets")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(item, dest)
            written.add(dest)
    # src/root/ is copied to the top of the site as is (search-engine verification files and the like).
    for item in (SRC / "root").glob("*"):
        if item.is_file():
            shutil.copyfile(item, OUT / item.name)
            written.add(OUT / item.name)

    dims = process_photos(written)
    css = compile_css().replace("</style", "<\\/style")
    js_map = {f"/js/{p.name}": hashed_copy(p, OUT / "js", written) for p in (SRC / "js").glob("*.js")}

    pages = []
    for path in sorted((SRC / "pages").rglob("index.html")):
        meta, head, body = read_source(path)
        if meta.get("draft"):
            continue
        if route_for(path) == "/contact/":
            body = contact_form(body)
            meta["scripts"] = ["/js/contact.js"] if FORM_KEY else []
        body = body.replace("<!--PROJECT-CARDS-->", project_cards())
        pages.append((route_for(path), meta, head, body))
    generated = [hub_page(), churches_page(), help_page(), reviews_page()] + [guide_page(s) for s in (*GUIDES, *HOME_GUIDES)] + [gallery_page(s) for s in GALLERIES] + [project_page(p) for p in PROJECTS] + [service_page(s[0]) for s in SERVICES] + [town_page(t) for t in TOWNS] + [state_page(s) for s in STATES] + [not_found_page()]
    gen_routes = {g[0] for g in generated}
    pages = [p for p in pages if p[0] not in gen_routes] + generated

    sitemap = []
    docs = {}
    page_photos = {}
    for route, meta, head, body in pages:
        scripts = [js_map[s] for s in ["/js/site.js", *meta.get("scripts", [])]]
        photos = list(dict.fromkeys(m.group(2) for m in IMG_RE.finditer(body)))
        body = pictures(body, dims, first_eager=True)
        doc = page_html(route, meta, head, body, css, scripts, photos[0] if photos else None)
        page_photos[route] = photos
        dest = OUT / "404.html" if route == "/404.html" else OUT / route.strip("/") / "index.html"
        put(dest, doc)
        if not meta.get("noindex"):
            sitemap.append(route)
            docs[route] = doc

    sitemap.sort(key=lambda r: (r != "/", r))
    changed = last_changed(docs)
    put(OUT / "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + "".join(f"  <url><loc>{SITE}{r}</loc><lastmod>{changed[r]}</lastmod>"
                  + "".join(f"<image:image><image:loc>{SITE}/assets/photos/{p}.jpg</image:loc></image:image>" for p in page_photos[r])
                  + "</url>\n" for r in sitemap)
        + "</urlset>\n")
    put(OUT / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    put(OUT / "_headers", f"""# Keep the workers.dev test address out of search engines. The real domain is not affected.
https://{WORKER}.:sub.workers.dev/*
  X-Robots-Tag: noindex, nofollow

/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/js/*
  Cache-Control: public, max-age=31536000, immutable

/assets/photos/*
  Cache-Control: public, max-age=2592000, must-revalidate
""")
    redirect_routes = sorted(r for r in sitemap if r != "/") + ["/contact/thanks/"]
    put(OUT / "_redirects", "".join(f"{r.rstrip('/')} {r} 301\n" for r in redirect_routes))
    for f in OUT.rglob("*"):
        if f.is_file() and f not in written:
            f.unlink()
    print(f"built {len(pages)} pages, {len(sitemap)} in sitemap, css {len(css) // 1024} KB inline")


if __name__ == "__main__":
    main()
