#!/usr/bin/env python3
"""Graphlay site generator for the inner SEO pages.

Run from the repo root:  python3 _build/build.py
It writes /services/*, /areas/*, /work/ and sitemap.xml.
The homepage (index.html) is hand-written and not touched by this script.
Folders starting with "_" are ignored by GitHub Pages, so this file is never published.
"""
import json, os, html
from pages_data import CITIES, SERVICES, WORK_GROUPS, ORDER_CITIES, ORDER_SERVICES

SITE = "https://graphlay.github.io"
TODAY = "2026-12-01"
PHONE_DISPLAY = "+91 63788 84929"
PHONE_TEL = "+916378884929"
EMAIL = "graphlay@gmail.com"
IG = "https://www.instagram.com/graphlay/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def wa(msg="Hi Graphlay, I want to discuss a project."):
    from urllib.parse import quote
    return "https://wa.me/916378884929?text=" + quote(msg)


ORG = {
    "@type": "ProfessionalService",
    "@id": SITE + "/#org",
    "name": "Graphlay",
    "url": SITE + "/",
    "logo": SITE + "/favicon.svg",
    "image": SITE + "/assets/og.png",
    "telephone": "+91-6378884929",
    "email": EMAIL,
    "priceRange": "₹₹",
    "foundingDate": "2024-06",
    "address": {"@type": "PostalAddress", "addressLocality": "Deoli", "addressRegion": "Rajasthan",
                "postalCode": "304804", "addressCountry": "IN"},
    "founder": {"@type": "Person", "name": "Govind Singh Bairwa", "alternateName": "Govind Singh"},
    "sameAs": [IG],
}


def esc(s):
    return html.escape(s, quote=True)


def head(path, title, desc, schema):
    url = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False, indent=1)
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data:; connect-src 'none'; manifest-src 'self'; media-src 'none'; frame-src 'none'; worker-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#EFE9DF">
<meta name="color-scheme" content="light">
<meta name="geo.region" content="IN-RJ">
<meta name="geo.placename" content="Deoli, Tonk, Rajasthan">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Graphlay">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="module" src="/assets/ui.js"></script>
<script type="application/ld+json">
{ld}
</script>
</head>
"""


def nav(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    links = [("/work/", "Work", "work"), ("/services/", "Services", "services"), ("/areas/", "Areas", "areas"),
             ("/about/", "About", "founder"), ("#contact", "Contact", "contact")]
    desk = "\n      ".join(a(*l) for l in links)
    mob = "\n    ".join(f'<a href="{h}">{t}</a>' for h, t, _ in [("/", "Home", "")] + links)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>

<header class="nav" id="nav">
  <div class="nav-in wrap">
    <a class="logo" href="/" aria-label="Graphlay home">
      <span class="logo-mark" aria-hidden="true"></span>graphlay
    </a>
    <nav class="nav-links" aria-label="Main">
      {desk}
    </nav>
    <a class="btn btn-sm btn-primary nav-cta" href="{esc(wa())}" target="_blank" rel="noopener noreferrer">WhatsApp us</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu"><span class="menu-lines" aria-hidden="true"></span><span class="menu-label">Menu</span></button>
  </div>
</header>

<div class="mobile-menu" id="mobile-menu" hidden>
  <nav aria-label="Mobile">
    {mob}
  </nav>
  <a class="btn btn-primary" href="{esc(wa())}" target="_blank" rel="noopener noreferrer">WhatsApp us →</a>
</div>
"""


def footer():
    svc = "\n".join(f'<li><a href="/services/{s}/">{SERVICES[s]["short"]}</a></li>' for s in ORDER_SERVICES)
    cty = "\n".join(f'<li><a href="/areas/{c}/">{CITIES[c]["name"]}</a></li>' for c in ORDER_CITIES)
    return f"""<footer class="footer">
  <div class="wrap footer-links">
    <div class="footer-about">
      <a class="logo logo-light" href="/" aria-label="Graphlay home"><span class="logo-mark" aria-hidden="true"></span>graphlay</a>
      <p>Creative studio for social media, reels, branding and websites — based in Deoli, working across Rajasthan.</p>
      <address class="footer-nap">Graphlay · Deoli, Tonk, Rajasthan 304804<br>
        <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></address>
    </div>
    <div><h2>Services</h2><ul>
{svc}
<li><a href="/services/">All services</a></li>
</ul></div>
    <div><h2>Areas</h2><ul>
{cty}
</ul></div>
    <div><h2>Studio</h2><ul>
<li><a href="/work/">Work</a></li>
<li><a href="/about/">About Govind</a></li>
<li><a href="{IG}" target="_blank" rel="noopener noreferrer">Instagram</a></li>
<li><a href="{esc(wa())}" target="_blank" rel="noopener noreferrer">WhatsApp</a></li>
</ul></div>
  </div>
  <div class="wrap footer-in">
    <p>© <span data-year>2026</span> Graphlay · Designed &amp; built in Deoli, Rajasthan</p>
    <a class="to-top" href="#top">Back to top ↑</a>
  </div>
</footer>
</body>
</html>
"""


def crumbs_html(items):
    lis = []
    for i, (name, href) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{esc(name)}</li>')
        else:
            lis.append(f'<li><a href="{href}">{esc(name)}</a></li>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(lis) + "</ol></nav>"


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(items)]}


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs, title="Questions people ask"):
    items = "\n".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f"""<section class="section" aria-labelledby="faq-title">
    <div class="wrap">
      <header class="sec-head reveal"><p class="kicker"><em>(?)</em> FAQ</p><h2 id="faq-title">{title}</h2></header>
      <div class="faq reveal">
{items}
      </div>
    </div>
  </section>"""


def hero(crumbs, kicker, h1, hindi, lead, chips, alt="", cta_msg=None):
    chips_html = "".join(f"<li>{esc(c)}</li>" for c in chips)
    return f"""<section class="page-hero {alt}" id="top" aria-labelledby="page-title">
    <div class="wrap">
      {crumbs_html(crumbs)}
      <p class="kicker">{kicker}</p>
      <h1 class="page-title" id="page-title">{h1}</h1>
      <p class="page-hindi" lang="hi">{hindi}</p>
      <p class="page-lead">{lead}</p>
      <div class="page-cta">
        <a class="btn btn-primary" href="{esc(wa(cta_msg or 'Hi Graphlay, I want to discuss a project.'))}" target="_blank" rel="noopener noreferrer">WhatsApp for a quote <span aria-hidden="true">→</span></a>
        <a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a>
      </div>
      <ul class="chips" aria-label="Highlights">{chips_html}</ul>
    </div>
  </section>"""


def contact_band(title_html, hindi, msg):
    return f"""<section class="contact" id="contact" aria-labelledby="contact-title">
    <div class="wrap">
      <p class="kicker reveal"><em>(→)</em> Contact</p>
      <h2 class="contact-title reveal" id="contact-title">{title_html}</h2>
      <p class="contact-hindi reveal" lang="hi">{hindi}</p>
      <div class="contact-rows" data-stagger>
        <a class="crow reveal" href="{esc(wa(msg))}" target="_blank" rel="noopener noreferrer"><span class="crow-k">WhatsApp</span><span class="crow-v">{PHONE_DISPLAY}</span><span class="crow-a" aria-hidden="true">↗</span></a>
        <a class="crow reveal" href="tel:{PHONE_TEL}"><span class="crow-k">Call</span><span class="crow-v">{PHONE_DISPLAY}</span><span class="crow-a" aria-hidden="true">↗</span></a>
        <a class="crow reveal" href="mailto:{EMAIL}"><span class="crow-k">Email</span><span class="crow-v">{EMAIL}</span><span class="crow-a" aria-hidden="true">↗</span></a>
        <a class="crow reveal" href="{IG}" target="_blank" rel="noopener noreferrer"><span class="crow-k">Instagram</span><span class="crow-v">@graphlay</span><span class="crow-a" aria-hidden="true">↗</span></a>
      </div>
    </div>
  </section>"""


def card(title, text, meta=None, tags=None, href=None):
    title, text = html.unescape(title), html.unescape(text)
    meta = html.unescape(meta) if meta else meta
    m = f'<p class="card-meta">{esc(meta)}</p>' if meta else ""
    t = ('<ul class="tags">' + "".join(f"<li>{esc(x)}</li>" for x in tags) + "</ul>") if tags else ""
    if href:
        return f'<a class="card reveal" href="{href}">{m}<h3>{esc(title)}</h3><p>{esc(text)}</p><span class="go">{esc(title)} →</span></a>'
    return f'<article class="card reveal">{m}<h3>{esc(title)}</h3><p>{esc(text)}</p>{t}</article>'


_SEC = [0]


def section(kicker, title_html, inner, sub=None, tint=False, sid=None):
    s = f'<p class="sec-sub">{sub}</p>' if sub else ""
    cls = "section sec-tint" if tint else "section"
    idattr = f' id="{sid}"' if sid else ""
    _SEC[0] += 1
    hid = (sid or f"s{_SEC[0]}") + "-t"
    return f"""<section class="{cls}"{idattr} aria-labelledby="{hid}">
    <div class="wrap">
      <header class="sec-head reveal"><p class="kicker">{kicker}</p><h2 id="{hid}">{title_html}</h2>{s}</header>
      {inner}
    </div>
  </section>"""


def write(path, content):
    out = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)


def links_block(exclude_city=None, exclude_svc=None):
    c = "".join(f'<a href="/areas/{k}/">{CITIES[k]["name"]}</a>' for k in ORDER_CITIES if k != exclude_city)
    s = "".join(f'<a href="/services/{k}/">{SERVICES[k]["short"]}</a>' for k in ORDER_SERVICES if k != exclude_svc)
    return f"""<section class="section sec-tint" aria-labelledby="more-t">
    <div class="wrap">
      <header class="sec-head reveal"><p class="kicker"><em>(+)</em> Explore</p><h2 id="more-t">More from <em>Graphlay</em></h2></header>
      <p class="linkrow-label">Services</p><div class="linkrow reveal">{s}</div>
      <p class="linkrow-label">Cities we work in</p><div class="linkrow reveal">{c}</div>
    </div>
  </section>"""


# ---------------------------------------------------------------- city pages
def build_city(key):
    c = CITIES[key]
    path = f"/areas/{key}/"
    crumbs = [("Home", "/"), ("Areas", "/areas/"), (c["name"], path)]
    why = "<ul class=\"ticks reveal\">" + "".join(f"<li><strong>{esc(a)}</strong> — {esc(b)}</li>" for a, b in c["why"]) + "</ul>"
    intro = f'<div class="split"><div class="prose reveal">{"".join(f"<p>{p}</p>" for p in c["intro"])}</div>{why}</div>'
    inds = '<div class="cards" data-stagger>' + "".join(card(t, d, tags=tg) for t, d, tg in c["industries"]) + "</div>"
    svcs = '<div class="cards" data-stagger>' + "".join(
        card(SERVICES[s]["short"] + " in " + c["name"], txt, href=f"/services/{s}/") for s, txt in c["services"]) + "</div>"
    work = '<div class="cards" data-stagger>' + "".join(card(t, d, meta=m) for t, m, d in c["work"]) + "</div>"
    steps = '<ol class="numbered" data-stagger>' + "".join(
        f'<li class="reveal"><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for a, b in c["how"]) + "</ol>"

    schema = [ORG, crumbs_ld(crumbs), faq_ld(c["faqs"]), {
        "@type": "Service",
        "@id": SITE + path + "#service",
        "name": f"Social media marketing, video and design services in {c['name']}",
        "serviceType": ["Social media marketing", "Video editing and ad reels", "Graphic design", "Branding", "Website design"],
        "provider": {"@id": SITE + "/#org"},
        "areaServed": {"@type": "City", "name": c["name"], "containedInPlace": {"@type": "State", "name": "Rajasthan"}},
        "url": SITE + path,
    }, {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": c["title"],
        "description": c["desc"], "inLanguage": "en-IN", "dateModified": TODAY, "about": {"@id": SITE + "/#org"}}]

    body = f"""{hero(crumbs, f'<em>({c["code"]})</em> Serving {c["name"]}', c["h1"], c["hindi"], c["lead"], c["chips"], c.get("alt", ""), f'Hi Graphlay, I am from {c["name"]} and want to discuss a project.')}

  {section('<em>(01)</em> Why Graphlay', c["why_title"], intro)}

  {section('<em>(02)</em> Who we work with', c["ind_title"], inds, tint=True)}

  {section('<em>(03)</em> Services', f'What we make for {c["name"]} <em>businesses</em>', svcs)}

  {section('<em>(04)</em> Proof', c["work_title"], work, sub=c.get("work_sub"), tint=True)}

  {section('<em>(05)</em> Process', 'How it <em>works</em>', steps)}

  {faq_html(c["faqs"], f'{c["name"]} — questions people <em>ask</em>')}

  {links_block(exclude_city=key)}

  {contact_band(c["cta_title"], c["cta_hindi"], f'Hi Graphlay, I am from {c["name"]} and want to discuss a project.')}"""

    write(path, head(path, c["title"], c["desc"], schema) + nav("areas") + '\n<main id="main">\n  ' + body + "\n</main>\n\n" + footer())


# ---------------------------------------------------------------- service pages
def build_service(key):
    s = SERVICES[key]
    path = f"/services/{key}/"
    crumbs = [("Home", "/"), ("Services", "/services/"), (s["short"], path)]
    incl = '<div class="cards" data-stagger>' + "".join(card(t, d, tags=tg) for t, d, tg in s["includes"]) + "</div>"
    who = f'<div class="split"><div class="prose reveal">{"".join(f"<p>{p}</p>" for p in s["intro"])}</div><ul class="ticks reveal">' + "".join(
        f"<li><strong>{esc(a)}</strong> — {esc(b)}</li>" for a, b in s["for"]) + "</ul></div>"
    work = '<div class="cards" data-stagger>' + "".join(card(t, d, meta=m) for t, m, d in s["work"]) + "</div>"
    steps = '<ol class="numbered" data-stagger>' + "".join(
        f'<li class="reveal"><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for a, b in s["process"]) + "</ol>"
    cities = '<div class="linkrow reveal">' + "".join(
        f'<a href="/areas/{k}/">{s["short"]} in {CITIES[k]["name"]}</a>' for k in ORDER_CITIES) + "</div>"

    schema = [ORG, crumbs_ld(crumbs), faq_ld(s["faqs"]), {
        "@type": "Service",
        "@id": SITE + path + "#service",
        "name": s["name"],
        "serviceType": s["name"],
        "description": s["desc"],
        "provider": {"@id": SITE + "/#org"},
        "areaServed": [{"@type": "City", "name": CITIES[k]["name"]} for k in ORDER_CITIES] + [{"@type": "State", "name": "Rajasthan"}],
        "url": SITE + path,
    }, {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": s["title"],
        "description": s["desc"], "inLanguage": "en-IN", "dateModified": TODAY}]

    body = f"""{hero(crumbs, f'<em>({s["code"]})</em> Service', s["h1"], s["hindi"], s["lead"], s["chips"], s.get("alt", ""), f'Hi Graphlay, I want to know about {s["short"]}.')}

  {section('<em>(01)</em> The idea', s["intro_title"], who)}

  {section('<em>(02)</em> What you get', s["incl_title"], incl, tint=True)}

  {section('<em>(03)</em> Work', s["work_title"], work)}

  {section('<em>(04)</em> Process', 'From brief to <em>live</em>', steps, tint=True)}

  {faq_html(s["faqs"])}

  {section('<em>(05)</em> Where', f'{s["short"]} across <em>Rajasthan</em>', cities, sub='We are based in Deoli and work with businesses all over the region — in person nearby, on WhatsApp and video calls further away.')}

  {contact_band(s["cta_title"], s["cta_hindi"], f'Hi Graphlay, I want to know about {s["short"]}.')}"""

    write(path, head(path, s["title"], s["desc"], schema) + nav("services") + '\n<main id="main">\n  ' + body + "\n</main>\n\n" + footer())


# ---------------------------------------------------------------- hubs
def build_services_hub():
    path = "/services/"
    crumbs = [("Home", "/"), ("Services", path)]
    title = "Services — Social Media, Reels, Branding & Websites in Rajasthan | Graphlay"
    desc = "Social media marketing, ad reels and video editing, logo and branding, website design, doctor marketing and wedding e-invites — Graphlay, Deoli, Rajasthan."
    cards = '<div class="cards" data-stagger>' + "".join(
        card(SERVICES[k]["name"], SERVICES[k]["teaser"], href=f"/services/{k}/") for k in ORDER_SERVICES) + "</div>"
    faqs = [
        ("Can I take just one service, or do I need a full package?",
         "Either works. Many clients start with one reel or one logo, and move to a monthly social media package once they see the result."),
        ("Do you work outside Deoli?",
         "Yes. We are based in Deoli (Tonk) and work with businesses in Tonk, Kekri, Bundi, Kota, Jaipur, Bhilwara, Ajmer and beyond — on WhatsApp and video calls, with shoot visits where needed."),
        ("How do I get a price?",
         "Send a WhatsApp message to +91 63788 84929 with what you need. We reply with a clear quote and timeline before any work starts."),
    ]
    schema = [ORG, crumbs_ld(crumbs), faq_ld(faqs), {
        "@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": SITE + f"/services/{k}/", "name": SERVICES[k]["name"]}
            for i, k in enumerate(ORDER_SERVICES)]}]
    body = f"""{hero(crumbs, '<em>(S)</em> Services', 'Everything your brand needs to <em>show up.</em>', 'सोशल मीडिया, रील्स, ब्रांडिंग और वेबसाइट — सब एक ही जगह', 'One studio for the full journey — the logo people remember, the reels they stop for, the posts that keep you in their feed and the website that turns all of it into calls.', ['6 services', 'Hindi · English · Hinglish', 'Based in Deoli, Rajasthan'])}

  {section('<em>(01)</em> Pick what you need', 'Six ways we <em>help</em>', cards)}

  {faq_html(faqs)}

  {links_block()}

  {contact_band("Not sure what you need?<br>Let's <em>talk.</em>", "बताइए, आपके बिज़नेस को क्या चाहिए।", "Hi Graphlay, I want to discuss a project.")}"""
    write(path, head(path, title, desc, schema) + nav("services") + '\n<main id="main">\n  ' + body + "\n</main>\n\n" + footer())


def build_areas_hub():
    path = "/areas/"
    crumbs = [("Home", "/"), ("Areas", path)]
    title = "Areas We Serve — Deoli, Tonk, Kekri, Bundi, Kota, Jaipur, Bhilwara, Ajmer | Graphlay"
    desc = "Graphlay makes social media content, reels, branding and websites for businesses in Deoli, Tonk, Kekri, Bundi, Kota, Jaipur, Bhilwara and Ajmer."
    grid = '<div class="area-grid" data-stagger>' + "".join(
        f'<a class="area reveal" href="/areas/{k}/"><span class="area-hi" lang="hi">{CITIES[k]["hi"]}</span><span class="area-name">{CITIES[k]["name"]}</span><span class="area-sub">{esc(CITIES[k]["tag"])}</span><span class="area-go">View →</span></a>'
        for k in ORDER_CITIES) + "</div>"
    faqs = [
        ("Where is Graphlay based?", "Graphlay is based in Deoli, in Tonk district, Rajasthan. We meet clients in person in and around Deoli and work remotely with businesses in other cities."),
        ("My city isn't listed. Can you still work with me?", "Yes. Most of our work is delivered on WhatsApp, so we can work with businesses anywhere in Rajasthan or India. Just message us."),
    ]
    schema = [ORG, crumbs_ld(crumbs), faq_ld(faqs)]
    body = f"""{hero(crumbs, '<em>(A)</em> Areas', 'From Deoli to all of <em>Rajasthan.</em>', 'देवली से पूरे राजस्थान तक', 'We are a Deoli studio, and our clients are spread across the region. Pick your city to see what we do for businesses there.', ['8 cities', 'In-person near Deoli', 'Remote everywhere'], 'alt-mari')}

  {section('<em>(01)</em> Cities', 'Where we <em>work</em>', grid)}

  {faq_html(faqs)}

  {contact_band("Wherever you are,<br>let's make it <em>unmissable.</em>", "आप कहीं भी हों, बात WhatsApp पर शुरू करते हैं।", "Hi Graphlay, I want to discuss a project.")}"""
    write(path, head(path, title, desc, schema) + nav("areas") + '\n<main id="main">\n  ' + body + "\n</main>\n\n" + footer())


def build_work():
    path = "/work/"
    crumbs = [("Home", "/"), ("Work", path)]
    title = "Portfolio — Reels, Social Media, Branding & Websites by Graphlay, Deoli"
    desc = "See Graphlay's work for hospitals, cafés, salons, shops, gyms and brands across Rajasthan — ad reels, content calendars, logos and websites. 200+ projects, 100+ clients."
    sections = []
    for i, g in enumerate(WORK_GROUPS):
        cards = '<div class="cards" data-stagger>' + "".join(card(t, d, meta=m, tags=tg) for t, m, d, tg in g["items"]) + "</div>"
        sections.append(section(f'<em>(0{i+1})</em> {esc(g["kicker"])}', g["title"], cards, tint=(i % 2 == 1)))
    items = [it for g in WORK_GROUPS for it in g["items"]]
    schema = [ORG, crumbs_ld(crumbs), {"@type": "CollectionPage", "@id": SITE + path, "name": title, "url": SITE + path,
              "description": desc, "dateModified": TODAY,
              "hasPart": [{"@type": "CreativeWork", "name": t, "description": d, "creator": {"@id": SITE + "/#org"}} for t, m, d, tg in items]}]
    body = f"""{hero(crumbs, '<em>(W)</em> Portfolio', 'Real businesses. <em>Real</em> work.', 'असली बिज़नेस, असली काम', 'A look at what we have made for hospitals, cafés, salons, shops, gyms and brands — mostly from Deoli, and more and more from across Rajasthan. 200+ projects for 100+ clients over three years.', ['200+ projects', '100+ clients', 'Healthcare · Food · Beauty · Retail'], 'alt-indigo')}

  {"".join(sections)}

  {links_block()}

  {contact_band("Want your business<br>on this <em>page?</em>", "अगला नाम आपका हो सकता है।", "Hi Graphlay, I saw your work and want to discuss a project.")}"""
    write(path, head(path, title, desc, schema) + nav("work") + '\n<main id="main">\n  ' + body + "\n</main>\n\n" + footer())


HOME_FAQS = [
    ("What does Graphlay do?",
     "Graphlay is a creative studio based in Deoli, Rajasthan. We make social media content, Instagram reels and ad films, motion graphics, logos and brand identities, websites and WhatsApp automation for businesses."),
    ("Where is Graphlay located?",
     "We are based in Deoli, Tonk district, Rajasthan. We meet clients in person in and around Deoli and work with businesses in Tonk, Kekri, Bundi, Kota, Jaipur, Bhilwara, Ajmer and beyond on WhatsApp and video calls."),
    ("Do you make content in Hindi?",
     "Yes. Scripts, captions and voice-overs are written in Hindi, Hinglish or English — whichever your customers respond to best."),
    ("Do you work with doctors and hospitals?",
     "Yes. Healthcare is one of our main areas — doctor personal branding, talking-head reels, awareness campaigns, appointment websites and Google Business Profile setup."),
    ("How much does social media management or a reel cost?",
     "It depends on the number of posts and reels and whether a shoot is needed. Send your requirement on WhatsApp to +91 63788 84929 and we will reply with a clear quote."),
    ("How do I start a project?",
     "Message us on WhatsApp or call +91 63788 84929. Tell us about your business and what you need; we reply with a plan, a quote and a timeline before any work starts."),
]


def build_home():
    p = os.path.join(ROOT, "index.html")
    s = open(p, encoding="utf-8").read()

    def fill(tag, content):
        nonlocal s
        if f"<!-- {tag}:START -->" not in s:
            return  # homepage portfolio (built by _build/portfolio.py) has no such block
        a = s.index(f"<!-- {tag}:START -->") + len(f"<!-- {tag}:START -->")
        b = s.index(f"<!-- {tag}:END -->")
        s = s[:a] + content + s[b:]

    org = dict(ORG)
    org["description"] = ("Creative studio in Deoli, Rajasthan for social media marketing, Instagram reels, video editing, "
                          "motion graphics, logo design, branding, websites and WhatsApp automation.")
    org["areaServed"] = [{"@type": "City", "name": CITIES[k]["name"]} for k in ORDER_CITIES] + [{"@type": "State", "name": "Rajasthan"}]
    org["knowsLanguage"] = ["hi", "en"]
    org["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Graphlay services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": SERVICES[k]["name"], "url": SITE + f"/services/{k}/"}}
        for k in ORDER_SERVICES]}
    graph = [org,
             {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Graphlay", "inLanguage": "en-IN",
              "publisher": {"@id": SITE + "/#org"}},
             {"@type": "Person", "@id": SITE + "/#govind", "name": "Govind Singh Bairwa", "alternateName": "Govind Singh",
              "jobTitle": "Founder & Creative Lead", "worksFor": {"@id": SITE + "/#org"}, "image": SITE + "/assets/govind.jpg",
              "sameAs": ["https://www.instagram.com/govind_singh_bairwa/"]},
             faq_ld(HOME_FAQS)]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    fill("LDJSON", f'\n<script type="application/ld+json">\n{ld}\n</script>\n')

    grid = "".join(
        f'<a class="area reveal" href="/areas/{k}/"><span class="area-hi" lang="hi">{CITIES[k]["hi"]}</span><span class="area-name">{CITIES[k]["name"]}</span><span class="area-sub">{esc(CITIES[k]["tag"])}</span><span class="area-go">View →</span></a>'
        for k in ORDER_CITIES)
    fill("AREAS", f"""
  <section class="section areas" id="areas" aria-labelledby="areas-title">
    <div class="wrap">
      <header class="sec-head reveal">
        <p class="kicker"><em>(04)</em> Where we work</p>
        <h2 id="areas-title">From Deoli to all of <em>Rajasthan.</em></h2>
        <p class="sec-sub">In person around Deoli, on WhatsApp everywhere else. Pick your city to see what we do there.</p>
      </header>
      <div class="area-grid" data-stagger>{grid}</div>
    </div>
  </section>
  """)

    items = "\n".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in HOME_FAQS)
    fill("FAQ", f"""
  <section class="section sec-tint" id="faq" aria-labelledby="faq-title">
    <div class="wrap">
      <header class="sec-head reveal"><p class="kicker"><em>(06)</em> FAQ</p><h2 id="faq-title">Questions people <em>ask</em></h2></header>
      <div class="faq reveal">
{items}
      </div>
    </div>
  </section>
  """)

    f = footer()
    fill("FOOTER", "\n" + f[f.index("<footer"):f.index("</footer>") + 9] + "\n")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(s)


IG_SVG = '<svg class="ig-ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.6" cy="6.4" r="1.3" fill="currentColor"/></svg>'


def pic(name, w, h, alt, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture class="{cls}"><source srcset="/assets/{name}.webp" type="image/webp">'
            f'<img src="/assets/{name}.jpg" width="{w}" height="{h}" alt="{esc(alt)}" {load} decoding="async"></picture>')


def build_about():
    path = "/about/"
    crumbs = [("Home", "/"), ("About", path)]
    title = "Govind Singh Bairwa — Founder of Graphlay, Designer & Video Editor in Deoli"
    desc = ("Meet Govind Singh Bairwa, founder of Graphlay in Deoli, Rajasthan — social media marketer, graphic designer, "
            "video editor and UI/UX designer with 3 years of experience, 200+ projects and 100+ clients.")
    faqs = [
        ("Who is the founder of Graphlay?", "Graphlay was founded in June 2024 in Deoli, Rajasthan by Govind Singh Bairwa (Govind Singh), a social media marketer, graphic designer, video editor and UI/UX designer."),
        ("Does Govind take freelance or remote work?", "Yes. Govind is open to freelance projects, collaborations and remote creative roles. Message on WhatsApp at +91 63788 84929 or email graphlay@gmail.com."),
        ("Which languages does Govind work in?", "Hindi, English and Hinglish — for scripts, captions, voice-overs and copy."),
    ]
    person = {"@type": "Person", "@id": SITE + "/#govind", "name": "Govind Singh Bairwa", "alternateName": "Govind Singh",
              "jobTitle": "Founder & Creative Lead", "worksFor": {"@id": SITE + "/#org"},
              "image": SITE + "/assets/govind-poster.jpg", "url": SITE + path,
              "address": {"@type": "PostalAddress", "addressLocality": "Deoli", "addressRegion": "Rajasthan", "addressCountry": "IN"},
              "alumniOf": {"@type": "CollegeOrUniversity", "name": "Adarsh Teacher Training College, Deoli"},
              "knowsAbout": ["Social media marketing", "Graphic design", "Video editing", "Motion graphics", "Branding", "UI/UX design", "Website design"],
              "knowsLanguage": ["hi", "en"],
              "sameAs": ["https://www.instagram.com/govind_singh_bairwa/", IG]}
    schema = [ORG, person, crumbs_ld(crumbs), faq_ld(faqs),
              {"@type": "ProfilePage", "@id": SITE + path, "url": SITE + path, "name": title, "description": desc,
               "mainEntity": {"@id": SITE + "/#govind"}, "dateModified": TODAY, "inLanguage": "en-IN"}]

    skills = ["Social Media Marketing", "Graphic Design", "Video Editing", "Motion Graphics", "Branding", "UI/UX Design",
              "Website Design", "AI Ad Films", "Scriptwriting", "WhatsApp Automation", "Hindi &amp; English copy"]
    skills_html = '<ul class="skills reveal" aria-label="Skills">' + "".join(f"<li>{x}</li>" for x in skills) + "</ul>"

    body = f"""<section class="page-hero no-orb" id="top" aria-labelledby="page-title">
    <div class="wrap about-hero">
      <div>
        {crumbs_html(crumbs)}
        <p class="kicker"><em>(G)</em> The founder</p>
        <h1 class="page-title" id="page-title">Hi, I'm <em>Govind.</em></h1>
        <p class="page-hindi" lang="hi">नमस्ते, मैं गोविंद — देवली से, ग्राफ़ले का फ़ाउंडर।</p>
        <p class="page-lead">Social media marketer, graphic designer, video editor, branding and UI/UX designer. I started Graphlay in Deoli in June 2024 to give local businesses the kind of content big brands get.</p>
        <div class="page-cta">
          <a class="btn btn-primary" href="{esc(wa('Hi Govind, I saw your website and want to discuss a project.'))}" target="_blank" rel="noopener noreferrer">Work with me <span aria-hidden="true">→</span></a>
          <a class="btn btn-ghost" href="/work/">See my work</a>
        </div>
      </div>
      <figure class="about-photo reveal">{pic('govind-poster', 1200, 1200, 'Govind Singh Bairwa, founder of Graphlay, sitting in a leather chair with arms crossed, his name in large letters behind him', eager=True)}</figure>
    </div>
  </section>

  <section class="section" aria-labelledby="story-t">
    <div class="wrap split">
      <div>
        <header class="sec-head reveal"><p class="kicker"><em>(01)</em> My story</p><h2 id="story-t">From Deoli, for <em>real</em> businesses.</h2></header>
        <div class="prose reveal">
          <p>I studied science and education — a <strong>B.Sc. B.Ed. (PCM)</strong> from Adarsh Teacher Training College, Deoli. Somewhere along the way, design and video took over.</p>
          <p>For the last <strong>three years</strong> I have worked as a social media marketer, graphic designer, video editor, branding designer and UI/UX designer — more than <strong>200 projects</strong> for <strong>100+ happy clients</strong>.</p>
          <p>In <strong>June 2024</strong> I started Graphlay. The idea was simple: the hospital, café, salon or shop down the road deserves the same quality of content as a big-city brand. I write the scripts, design the posts, cut the reels and build the websites myself, so nothing gets lost between people.</p>
          <p>Today I work with hospitals and doctors, bridal studios, cafés, gyms and retailers across Deoli, Tonk and the rest of Rajasthan.</p>
        </div>
      </div>
      <figure class="about-side reveal">{pic('govind-desk', 1000, 1078, 'Govind Singh at his desk in a black polo shirt, thinking, with a monitor and plant behind him')}</figure>
    </div>
  </section>

  <section class="section sec-tint" aria-labelledby="skills-t">
    <div class="wrap">
      <header class="sec-head reveal"><p class="kicker"><em>(02)</em> What I do</p><h2 id="skills-t">One person. <em>Every</em> step.</h2></header>
      {skills_html}
      <dl class="facts about-facts reveal">
        <div><dt>Based in</dt><dd>Deoli, Tonk · Rajasthan</dd></div>
        <div><dt>Founded Graphlay</dt><dd>June 2024</dd></div>
        <div><dt>Experience</dt><dd>3 years · 200+ projects · 100+ clients</dd></div>
        <div><dt>Education</dt><dd>B.Sc. B.Ed. (PCM)</dd></div>
        <div><dt>Languages</dt><dd>Hindi · English · Hinglish</dd></div>
        <div><dt>Open to</dt><dd>Freelance projects, collaborations &amp; remote creative roles</dd></div>
      </dl>
    </div>
  </section>

  <section class="section" aria-labelledby="gal-t">
    <div class="wrap">
      <header class="sec-head reveal"><p class="kicker"><em>(03)</em> Say hi</p><h2 id="gal-t">Find me <em>online.</em></h2></header>
      <div class="about-gallery">
        <figure class="reveal">{pic('govind-white', 1000, 1000, 'Govind Singh smiling with arms crossed in a leather office chair')}</figure>
        <figure class="reveal">{pic('govind-chair', 1000, 1328, 'Govind Singh seated in an office chair with hands clasped, looking at the camera')}</figure>
        <div class="ig-cards">
          <a class="ig-card reveal" href="{IG}" target="_blank" rel="noopener noreferrer">{IG_SVG}<span><strong>@graphlay</strong><small>Studio work, reels &amp; client projects</small></span><span aria-hidden="true">↗</span></a>
          <a class="ig-card reveal" href="https://www.instagram.com/govind_singh_bairwa/" target="_blank" rel="noopener noreferrer">{IG_SVG}<span><strong>@govind_singh_bairwa</strong><small>AI tools, life tips &amp; the earning mindset</small></span><span aria-hidden="true">↗</span></a>
        </div>
      </div>
    </div>
  </section>

  {faq_html(faqs)}

  {links_block()}

  {contact_band("Let's build something<br><em>worth</em> sharing.", "चलो, कुछ बड़ा बनाते हैं।", "Hi Govind, I saw your website and want to discuss a project.")}"""
    write(path, head(path, title, desc, schema).replace('content="website"', 'content="profile"').replace(SITE + "/assets/og.png", SITE + "/assets/govind-poster.jpg").replace('content="630"', 'content="1200"')
          + nav("founder") + '\n<main id="main">\n  ' + body + "\n</main>\n\n" + footer())


def build_sitemap():
    urls = [("/", "1.0"), ("/about/", "0.7"), ("/work/", "0.8"), ("/services/", "0.9"), ("/areas/", "0.9")]
    urls += [(f"/services/{k}/", "0.8") for k in ORDER_SERVICES]
    urls += [(f"/areas/{k}/", "0.8") for k in ORDER_CITIES]
    body = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n')


if __name__ == "__main__":
    for k in ORDER_CITIES:
        build_city(k)
    for k in ORDER_SERVICES:
        build_service(k)
    build_services_hub()
    build_areas_hub()
    build_work()
    build_about()
    build_home()
    build_sitemap()
    print("built", len(ORDER_CITIES) + len(ORDER_SERVICES) + 4, "pages")
