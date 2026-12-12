"""Shared page chrome (head, nav, footer, SEO blocks) for every Graphlay page."""
import json, html
E = html.escape
SITE = "https://graphlay.github.io"
PHONE = "+91 63788 84929"
WA = "https://wa.me/916378884929"
EMAIL = "graphlay@gmail.com"
VER = "20261212b"

CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data:; "
       "media-src 'self'; connect-src 'none'; manifest-src 'self'; frame-src 'none'; worker-src 'none'; "
       "object-src 'none'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests")

def wa(msg="Hi Govind, I saw your website and want to discuss a project."):
    from urllib.parse import quote
    return f"{WA}?text={quote(msg)}"

ORG = {
    "@type": ["ProfessionalService", "LocalBusiness"], "@id": SITE + "/#business",
    "name": "Graphlay", "alternateName": "Graphlay Creative Studio",
    "description": "Digital marketing and creative agency in Deoli, Rajasthan: social media marketing, Instagram reels and video editing, graphic design, branding, logo design, websites and doctor marketing.",
    "url": SITE + "/", "telephone": "+91-6378884929", "email": EMAIL,
    "image": SITE + "/assets/govind-navy.webp", "logo": SITE + "/assets/g-logo.png",
    "founder": {"@type": "Person", "name": "Govind Singh Bairwa"},
    "foundingDate": "2024-06",
    "address": {"@type": "PostalAddress", "addressLocality": "Deoli", "addressRegion": "Rajasthan", "postalCode": "304804", "addressCountry": "IN"},
    "areaServed": ["Deoli", "Tonk", "Kekri", "Bundi", "Kota", "Jaipur", "Bhilwara", "Ajmer", "Rajasthan", "India"],
    "sameAs": ["https://www.instagram.com/graphlay/"],
    "knowsAbout": ["Digital marketing", "Social media marketing", "Graphic design", "Video editing", "Instagram reels",
                   "Branding", "Logo design", "Website design", "Motion graphics", "Doctor marketing"],
}

def head(path, title, desc, keywords, ld=None, og_image="/assets/og-portfolio.jpg", extra_css=""):
    url = SITE + path
    graph = [ORG] + (ld or [])
    ldj = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="keywords" content="{E(keywords)}">
<meta name="author" content="Govind Singh Bairwa, Graphlay">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="geo.region" content="IN-RJ">
<meta name="geo.placename" content="Deoli, Tonk, Rajasthan">
<meta name="theme-color" content="#FFFFFF">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<script src="/assets/boot.js?v={VER}"></script>
<link rel="stylesheet" href="/assets/portfolio.css?v={VER}">
{extra_css}<meta property="og:type" content="website">
<meta property="og:site_name" content="Graphlay">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<script src="/assets/portfolio.js?v={VER}" defer></script>
<script type="application/ld+json">{ldj}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" id="progress"></div>
'''

def nav(home=False):
    p = "" if home else "/"
    return f'''<nav class="nav" aria-label="Main">
  <a href="/" class="logo" aria-label="Graphlay home"><img src="/assets/g-logo.png" alt="" width="40" height="40"></a>
  <a class="l keep" href="{p}#work">Work</a>
  <a class="l" href="{p}#reels">Reels</a>
  <a class="l keep" href="/services/">Services</a>
  <a class="l" href="{p}#learn">Learn</a>
  <a class="l" href="/about/">About</a>
  <button class="snd" id="snd" type="button" aria-pressed="true" title="Sound effects"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span><span class="sr">Sound</span></button>
  <a class="l cta" href="{p}#contact">Hire me</a>
</nav>
'''

SEARCHES = [
    ("Best digital marketing agency in Deoli", "/areas/deoli/"),
    ("Social media marketing agency in Tonk", "/areas/tonk/"),
    ("Digital marketing agency in Kota", "/areas/kota/"),
    ("Creative agency in Jaipur", "/areas/jaipur/"),
    ("Graphic designer in Bundi", "/areas/bundi/"),
    ("Branding agency in Bhilwara", "/areas/bhilwara/"),
    ("Marketing agency in Ajmer", "/areas/ajmer/"),
    ("Reels & video editor in Kekri", "/areas/kekri/"),
    ("Instagram reels video editor", "/services/reels-video-editing/"),
    ("Social media management services", "/services/social-media-marketing/"),
    ("Logo design & branding agency", "/services/branding-logo-design/"),
    ("Website designer for small business", "/services/website-design/"),
    ("Doctor & hospital marketing agency", "/services/doctor-hospital-marketing/"),
    ("Wedding video e-invitation maker", "/services/wedding-e-invitations/"),
    ("Freelance graphic designer Rajasthan", "/about/"),
    ("AI ad reels & motion graphics", "/#reels"),
]

def footer():
    s = "".join(f'<a href="{h}">{E(t)}</a>' for t, h in SEARCHES)
    return f'''<section class="searches" aria-labelledby="ps-h">
  <div class="wrap">
    <h2 id="ps-h" class="kicker">Popular searches</h2>
    <p class="ps-lead">Graphlay is a digital marketing, social media and creative agency in Deoli, Rajasthan, run by graphic designer and video editor Govind Singh Bairwa. We work with businesses in Deoli, Tonk, Kekri, Bundi, Kota, Jaipur, Bhilwara and Ajmer, and with clients across India online.</p>
    <div class="ps-links">{s}</div>
  </div>
</section>
<footer class="foot">
  <div class="wrap">
    <div class="fcols">
      <div><img src="/assets/g-logo.png" alt="" width="34" height="34"><p><b>Graphlay</b> · Govind Singh Bairwa<br>Deoli, Tonk, Rajasthan 304804<br><a href="tel:+916378884929">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      <nav aria-label="Services"><b>Services</b><a href="/services/social-media-marketing/">Social media marketing</a><a href="/services/reels-video-editing/">Reels &amp; video editing</a><a href="/services/branding-logo-design/">Branding &amp; logo design</a><a href="/services/website-design/">Website design</a><a href="/services/doctor-hospital-marketing/">Doctor &amp; hospital marketing</a><a href="/services/wedding-e-invitations/">Wedding e-invitations</a></nav>
      <nav aria-label="Cities"><b>Cities</b><a href="/areas/deoli/">Deoli</a><a href="/areas/tonk/">Tonk</a><a href="/areas/kota/">Kota</a><a href="/areas/jaipur/">Jaipur</a><a href="/areas/bundi/">Bundi</a><a href="/areas/bhilwara/">Bhilwara</a><a href="/areas/ajmer/">Ajmer</a><a href="/areas/kekri/">Kekri</a></nav>
      <nav aria-label="Studio"><b>Studio</b><a href="/#work">Selected work</a><a href="/work/">All projects</a><a href="/about/">About Govind</a><a href="/services/">All services</a><a href="/areas/">Areas we serve</a><a href="https://www.instagram.com/graphlay/" rel="noopener noreferrer" target="_blank">Instagram</a></nav>
    </div>
    <p class="copy">© <span id="yr">2026</span> Graphlay · Designed &amp; built in Deoli, Rajasthan</p>
  </div>
</footer>
<div class="lb" id="lb" hidden>
  <button class="lb-x" type="button" aria-label="Close">×</button>
  <button class="lb-prev" type="button" aria-label="Previous">‹</button>
  <figure><img id="lbImg" alt=""><figcaption id="lbCap"></figcaption></figure>
  <button class="lb-next" type="button" aria-label="Next">›</button>
</div>
<a class="wa" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg></a>
</body>
</html>
'''

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(items)]}

def faq_ld(faqs):
    import re
    strip = lambda s: re.sub("<[^>]+>", "", s)
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}
