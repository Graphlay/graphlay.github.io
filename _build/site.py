"""Builds every page of graphlay.github.io in the Graphlay portfolio design.
Run:  python3 _build/site.py      (homepage comes from portfolio.py, inner pages from here)
"""
import os, re, sys, json, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
import chrome as C
import pages_data as P
import portfolio
E = C.E
TODAY = datetime.date.today().isoformat()
strip = lambda s: re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")

# ---------------- client names stay private: show business type only ----------------
NAMES = set()
for d in list(P.CITIES.values()) + list(P.SERVICES.values()):
    for w in d.get("work", []): NAMES.add(w[0])
for g in P.WORK_GROUPS:
    for w in g["items"]: NAMES.add(w[0])
NAMES |= {"Shiv Mahavidyalaya", "Shiv Public School", "Chitwan Makeover", "TFC Café", "Graphlay"}
NAMES.discard("Graphlay")
def anon(text):
    for n in sorted(NAMES, key=len, reverse=True):
        text = text.replace(n.replace("&", "&amp;"), "the client").replace(n, "the client")
    text = text.replace("via Linkify", "Agency project")
    return text.replace("for the client and the client", "for a college and a school").replace("The client", "The client")

HOW_LOCAL_EN = [("Meet in person", P.HOW_LOCAL[0][1]), ("Plan the month", P.HOW_LOCAL[1][1]),
                (P.HOW_LOCAL[2][0], P.HOW_LOCAL[2][1]), (P.HOW_LOCAL[3][0], P.HOW_LOCAL[3][1])]

SVC_SEO = {
    "social-media-marketing": dict(h1="Social media marketing <em>agency.</em>", kw="social media marketing agency, Instagram management, social media manager, Facebook marketing, content calendar, social media agency Deoli, social media marketing Tonk, Instagram marketing Kota, social media agency Jaipur",
        imgs=["pulse", "shivay-carousel", "graphlay-carousel-1"], reels=["atoz-reel"], cta="Let's make your page <em>work.</em>"),
    "reels-video-editing": dict(h1="Reels &amp; video <em>editing.</em>", kw="video editor, Instagram reels editor, reel editing service, ad film maker, motion graphics, video editor Deoli, video editor Kota, reels editor Jaipur, AI video ads",
        reels=["shivay-dental-hospital", "ortho-women-health", "mothers-cafe-launch", "akira-living-real-estate"], cta="Start with <em>one reel.</em>"),
    "branding-logo-design": dict(h1="Logo design &amp; <em>branding.</em>", kw="logo design, branding agency, brand identity design, graphic designer, visiting card design, logo designer Deoli, branding agency Rajasthan, graphic designer Tonk, logo design Bundi",
        imgs=["vitalis-case", "brew-theory", "noire"], cta="New logo. <em>New look.</em>"),
    "website-design": dict(h1="Website <em>design.</em>", kw="website design, website designer, small business website, website developer Rajasthan, website design Deoli, website designer Bhilwara, website for doctors, SEO website",
        imgs=["nova", "cart-theory", "s1-kit"], cta="Need a website? <em>Let's build it.</em>"),
    "doctor-hospital-marketing": dict(h1="Doctor &amp; hospital <em>marketing.</em>", kw="doctor marketing agency, hospital marketing, healthcare marketing, doctor personal branding, clinic social media, dental clinic marketing, hospital marketing Rajasthan, doctor reels",
        reels=["psychiatry-awareness-series", "hospital-opening", "shivay-dental-hospital"], imgs=["vitalis-2"], cta="Build trust <em>before the visit.</em>"),
    "wedding-e-invitations": dict(h1="Wedding video <em>e-invitations.</em>", kw="wedding e-invitation, video invitation maker, wedding invite video, digital wedding card, e-invite Rajasthan, wedding invitation Deoli, animated wedding invitation",
        reels=["wedding-e-invite", "wedding-family-film"], cta="Wedding fixed? <em>Invite in style.</em>"),
}
REEL_META = {s: (t, d, k) for s, t, d, k in portfolio.REELS}

# ---------------- building blocks ----------------
def crumbs(items):
    out = []
    for i, (n, h) in enumerate(items):
        out.append(f'<a href="{h}">{E(n)}</a>' if i < len(items) - 1 else f'<span>{E(n)}</span>')
    first = out[0]; rest = "".join(f'<span>{x}</span>' if not x.startswith("<span") else x for x in out[1:])
    return f'<nav class="crumbs" aria-label="Breadcrumb">{first}{rest}</nav>'

def btns(msg, second=("See selected work", "/#work")):
    return (f'<div class="ph-btns"><a class="btn p" href="{C.wa(msg)}" target="_blank" rel="noopener noreferrer">Get a quote on WhatsApp →</a>'
            f'<a class="btn g" href="{second[1]}">{E(second[0])}</a></div>')

def hero(cr, kicker, h1, lead, chips, visual, msg, second=("See selected work", "/#work")):
    ch = "".join(f"<span>{E(strip(c))}</span>" for c in chips)
    return f'''<header class="ph" id="top"><div class="wrap ph-grid">
  <div>{crumbs(cr)}<span class="kicker">{kicker}</span><h1>{h1}</h1><p class="ph-lead">{lead}</p><div class="ph-chips">{ch}</div>{btns(msg, second)}</div>
  <div class="ph-visual">{visual}</div>
</div></header>'''

def media_stack(imgs=(), reels=()):
    items = []
    for s in reels: items.append(f'<figure><video src="/assets/reels/{s}.mp4" poster="/assets/reels/{s}.jpg" muted loop playsinline autoplay preload="none" aria-label="{E(REEL_META.get(s, (s,))[0])} reel"></video></figure>')
    for s in imgs: items.append(f'<figure{' class="concept"' if is_concept(s) else ''}><img src="{portfolio.thumb(s)}" alt="{E(portfolio.meta(s)[0])} — {E(portfolio.meta(s)[1])}" loading="eager"></figure>')
    return '<div class="stack">' + "".join(items[:3]) + '</div>'

def section(kicker, title, inner, sub="", tint=False, sid=""):
    return f'''<section class="sec{' tint' if tint else ''}"{f' id="{sid}"' if sid else ''}><div class="wrap">
  <div class="head"><div><span class="kicker">{kicker}</span><h2 class="display">{title}</h2></div>{f'<p>{sub}</p>' if sub else '<p></p>'}</div>
  {inner}
</div></section>'''

def cards(items, numbered=True):
    out = []
    for i, it in enumerate(items):
        title, text = it[0], it[1]; tags = it[2] if len(it) > 2 else []
        t = "".join(f'<span class="tag">{E(strip(x))}</span>' for x in tags)
        out.append(f'<div class="card">{f"<span class=no>{i+1:02d}</span>" if numbered else ""}<h3>{title}</h3><p>{text}</p>{f"<div class=\"tags deliver\">{t}</div>" if t else ""}</div>')
    return '<div class="cards">' + "".join(out) + '</div>'

def work_cards(work):
    out = []
    for name, meta, desc, *rest in work:
        tags = rest[0] if rest else []
        t = "".join(f'<span class="tag">{E(strip(x))}</span>' for x in tags)
        title = meta.split("·")[0].strip() if "·" in meta else meta
        place = meta.split("·")[1].strip() if "·" in meta else ""
        out.append(f'<div class="card"><p class="meta">{E(anon(strip(place))).replace("via the client","Agency project") or "Client project"}</p><h3>{E(strip(title))}</h3><p>{anon(desc)}</p>{f"<div class=\"tags deliver\">{t}</div>" if t else ""}</div>')
    return '<div class="cards">' + "".join(out) + '</div>'

def reels_grid(slugs):
    out = []
    for s in slugs:
        t, d, k = REEL_META[s]
        out.append(f'<figure class="reel"><div class="phone"><video src="/assets/reels/{s}.mp4" poster="/assets/reels/{s}.jpg" preload="none" playsinline loop muted></video><button class="play" type="button" aria-label="Play {E(t)} reel"><span></span></button></div><figcaption><b>{E(t)}</b><span>{E(d)}</span><i class="tag-{k.lower().replace(" ", "-")}">{E(k)}</i></figcaption></figure>')
    return '<div class="sec-reels">' + "".join(out) + '</div>'

CONCEPT_PRE = ("dn-", "vitalis", "offgrid", "pulse", "brew-theory", "noire", "culture-grid", "nova", "td-", "s1-", "cart-theory")
def is_concept(s): return s.startswith(CONCEPT_PRE)
def shots(slugs, group):
    return '<div class="stills">' + "".join(portfolio.fig(s, portfolio.meta(s)[0], portfolio.meta(s)[1] + (" · AI concept" if is_concept(s) else ""), cls="concept" if is_concept(s) else "", group=group) for s in slugs) + '</div>'

def steps(items):
    return '<ol class="steps">' + "".join(f'<li><b>{i+1:02d}</b><div><h5>{E(strip(a))}</h5><p>{b}</p></div><span>Step {i+1}</span></li>' for i, (a, b) in enumerate(items)) + '</ol>'

def faq(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def rel(links):
    return '<div class="rel">' + "".join(f'<a href="{h}">{E(t)}</a>' for t, h in links) + '</div>'

def cta(title, text, msg):
    return f'''<section class="cta-band" id="contact"><div class="wrap"><h2>{title}</h2><p>{text}</p>
<div class="btns"><a class="btn p" href="{C.wa(msg)}" target="_blank" rel="noopener noreferrer">WhatsApp {C.PHONE} →</a><a class="btn g" href="mailto:{C.EMAIL}">Email {C.EMAIL}</a></div></div></section>'''

def page(path, title, desc, kw, ld, body):
    html = C.head(path, title, desc, kw, ld) + C.nav() + '<main id="main">' + body + '</main>' + C.footer()
    fp = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(html)
    return path

def svc_name(k): return P.SERVICES[k]["short"]

# ---------------- service pages ----------------
def build_service(k):
    d, s = P.SERVICES[k], SVC_SEO[k]
    path = f"/services/{k}/"
    cr = [("Home", "/"), ("Services", "/services/"), (d["short"], path)]
    vis = media_stack(s.get("imgs", []), s.get("reels", []))
    body = hero(cr, f'({d["code"]}) Service · {strip(d["h1"])}', s["h1"], d["lead"], d["chips"], vis, f"Hi Govind, I need {d['short']}.")
    who = "".join(f"<li><b>{E(strip(a))}</b>{E(strip(b))}</li>" for a, b in d["for"])
    body += section("(01) Why it matters", d["intro_title"], f'<div class="split"><div class="prose">{"".join(f"<p>{p}</p>" for p in d["intro"])}</div><ul class="why">{who}</ul></div>')
    body += section("(02) What you get", d["incl_title"], cards(d["includes"]), tint=True)
    made = (reels_grid(s["reels"]) if s.get("reels") else "") + (shots(s["imgs"], k) if s.get("imgs") else "")
    body += section("(03) Made by Graphlay", "From the <em>studio.</em>".replace("<em>", '<span class="acc">').replace("</em>", "</span>"), made, "A few pieces from the portfolio. Tap a reel to play it with sound.")
    body += section("(04) Client work", d["work_title"].replace("<em>", '<span class="acc">').replace("</em>", "</span>"), work_cards(d["work"]), "Client names are kept private.", tint=True)
    body += section("(05) Process", "How it <span class=\"acc\">works.</span>", steps(d["process"]))
    body += section("(06) FAQ", "Questions people <span class=\"acc\">ask.</span>", faq(d["faqs"]), tint=True)
    links = [(svc_name(x), f"/services/{x}/") for x in P.ORDER_SERVICES if x != k] + [(f"{d['short']} in {P.CITIES[c]['name']}", f"/areas/{c}/") for c in P.ORDER_CITIES]
    body += section("(07) Explore", "Related <span class=\"acc\">pages.</span>", rel(links))
    body += cta(s["cta"], d["teaser"], f"Hi Govind, I need {d['short']}.")
    ld = [C.crumbs_ld(cr), C.faq_ld(d["faqs"]), {"@type": "Service", "name": d["name"], "serviceType": d["short"], "description": strip(d["desc"]),
          "provider": {"@id": C.SITE + "/#business"}, "areaServed": ["Deoli", "Tonk", "Kota", "Jaipur", "Bundi", "Bhilwara", "Ajmer", "Kekri", "India"], "url": C.SITE + path}]
    return page(path, d["title"], strip(d["desc"]), s["kw"], ld, body)

# ---------------- city pages ----------------
def build_city(k):
    d = P.CITIES[k]; n = d["name"]; path = f"/areas/{k}/"
    cr = [("Home", "/"), ("Areas", "/areas/"), (n, path)]
    vis = f'<div class="city-tile"><i>{"Home base" if k == "deoli" else "Served from Deoli"}</i><b>{E(d["code"])}</b><span>Graphlay · {E(n)}</span></div>'
    body = hero(cr, E(d["tag"]), f"Digital marketing agency in <em>{E(n)}.</em>", d["lead"], d["chips"], vis, f"Hi Govind, I have a business in {n}.")
    why = "".join(f"<li><b>{E(strip(a))}</b>{E(strip(b))}</li>" for a, b in d["why"])
    body += section(f"(01) Why Graphlay in {E(n)}", d["why_title"].replace("<em>", '<span class="acc">').replace("</em>", "</span>"), f'<div class="split"><div class="prose">{"".join(f"<p>{p}</p>" for p in d["intro"])}</div><ul class="why">{why}</ul></div>')
    body += section("(02) Industries", d["ind_title"].replace("<em>", '<span class="acc">').replace("</em>", "</span>"), cards(d["industries"]), tint=True)
    svc = "".join(f'<a class="card" href="/services/{sk}/"><span class="no">{P.SERVICES[sk]["code"]}</span><span class="go">→</span><h3>{E(P.SERVICES[sk]["short"])} in {E(n)}</h3><p>{txt}</p></a>' for sk, txt in d["services"])
    body += section("(03) Services", f"What we do in <span class=\"acc\">{E(n)}.</span>", f'<div class="cards">{svc}</div>')
    body += section("(04) Work", d["work_title"].replace("<em>", '<span class="acc">').replace("</em>", "</span>"), work_cards(d["work"]), "Client names are kept private.", tint=True)
    how = HOW_LOCAL_EN if d["how"] is P.HOW_LOCAL else d["how"]
    body += section("(05) Process", "How we <span class=\"acc\">work.</span>", steps(how))
    body += section("(06) FAQ", f"{E(n)} <span class=\"acc\">questions.</span>", faq(d["faqs"]), tint=True)
    links = [(f"Marketing agency in {P.CITIES[c]['name']}", f"/areas/{c}/") for c in P.ORDER_CITIES if c != k] + [(svc_name(x), f"/services/{x}/") for x in P.ORDER_SERVICES]
    body += section("(07) Explore", "Nearby <span class=\"acc\">pages.</span>", rel(links))
    body += cta(f"Growing a business in <em>{E(n)}?</em>", "Tell us what you sell and who you want to reach. We reply on WhatsApp with a plan and a clear quote.", f"Hi Govind, I have a business in {n}.")
    title = f"Digital Marketing Agency in {n} | Social Media, Reels, Graphic Design & Websites | Graphlay"
    kw = (f"digital marketing agency in {n}, best marketing agency in {n}, social media marketing {n}, social media agency {n}, graphic designer in {n}, "
          f"video editor in {n}, reels editor {n}, logo design {n}, branding agency {n}, website designer {n}, creative agency {n}, Graphlay")
    ld = [C.crumbs_ld(cr), C.faq_ld(d["faqs"])]
    return page(path, title, strip(d["desc"]), kw, ld, body)

# ---------------- hubs ----------------
def build_services_hub():
    path = "/services/"; cr = [("Home", "/"), ("Services", path)]
    vis = media_stack(["shivay-carousel", "kamal-1"], ["shivay-dental-hospital"])
    body = hero(cr, "Services", "Digital marketing &amp; creative <em>services.</em>", "Social media marketing, Instagram reels and video editing, logo design and branding, websites, doctor marketing and wedding e-invites. One studio in Deoli, Rajasthan, working with businesses across India.",
                ["6 services", "One point of contact", "Hindi, Hinglish & English", "Full-quality files"], vis, "Hi Govind, I want to discuss a project.")
    imgs = {"social-media-marketing": "graphlay-carousel-1", "reels-video-editing": "/assets/reels/shivay-dental-hospital.jpg", "branding-logo-design": "brew-theory",
            "website-design": "nova", "doctor-hospital-marketing": "shivay-carousel", "wedding-e-invitations": "/assets/reels/wedding-e-invite.jpg"}
    cs = []
    for k in P.ORDER_SERVICES:
        d = P.SERVICES[k]; im = imgs[k]; src = im if im.startswith("/") else portfolio.thumb(im)
        cs.append(f'<a class="card img" href="/services/{k}/"><div class="cimg{' concept' if not im.startswith('/') and is_concept(im) else ''}"><img src="{src}" alt="{E(d["short"])} by Graphlay" loading="lazy"></div><div class="cb"><span class="no">{d["code"]}</span><h3>{E(d["short"])}</h3><p>{d["teaser"]}</p></div></a>')
    body += section("(01) Services", "Pick one. Or <span class=\"acc\">all six.</span>", f'<div class="cards">{"".join(cs)}</div>')
    body += section("(02) Process", "How every project <span class=\"acc\">runs.</span>", steps([("Brief", "What you sell, to whom, and what people should do after seeing it."), ("Plan", "Content plan, scripts or design direction, approved by you."), ("Create", "Design, shoot or generate, record voice, edit."), ("Deliver", "Every size you need, plus captions ready to post.")]), tint=True)
    body += section("(03) Cities", "Where we <span class=\"acc\">work.</span>", rel([(f"Digital marketing agency in {P.CITIES[c]['name']}", f"/areas/{c}/") for c in P.ORDER_CITIES]))
    body += cta("Have a project <em>in mind?</em>", "Message us on WhatsApp with what you need. You will get a plan and a clear quote.", "Hi Govind, I want to discuss a project.")
    return page(path, "Digital Marketing, Social Media, Video Editing & Branding Services | Graphlay, Deoli",
                "All Graphlay services: social media marketing, Instagram reels and video editing, logo design and branding, website design, doctor and hospital marketing, and wedding e-invitations for businesses in Rajasthan and across India.",
                "digital marketing services, social media marketing services, video editing services, branding services, website design services, graphic design services Rajasthan, marketing agency Deoli", [C.crumbs_ld(cr)], body)

def build_areas_hub():
    path = "/areas/"; cr = [("Home", "/"), ("Areas", path)]
    vis = '<div class="city-tile"><i>8 cities</i><b>RJ</b><span>Graphlay · Rajasthan</span></div>'
    body = hero(cr, "Areas we serve", "Marketing agency for <em>Rajasthan.</em>", "In person around Deoli, Tonk and Kekri. On WhatsApp and video calls in Kota, Jaipur, Bundi, Bhilwara, Ajmer and the rest of India.",
                ["Deoli home base", "Shoot visits nearby", "Remote across India"], vis, "Hi Govind, I want to discuss a project.")
    cs = "".join(f'<a class="card" href="/areas/{c}/"><span class="no">{E(P.CITIES[c]["code"])}</span><span class="go">→</span><h3>Digital marketing agency in {E(P.CITIES[c]["name"])}</h3><p>{E(P.CITIES[c]["tag"])}</p></a>' for c in P.ORDER_CITIES)
    body += section("(01) Cities", "Pick your <span class=\"acc\">city.</span>", f'<div class="cards">{cs}</div>')
    body += cta("Not on the list? <em>No problem.</em>", "We work with clients anywhere in India over WhatsApp and video calls.", "Hi Govind, I want to discuss a project.")
    return page(path, "Areas We Serve: Deoli, Tonk, Kota, Jaipur, Bundi, Bhilwara, Ajmer, Kekri | Graphlay",
                "Graphlay works with businesses in Deoli, Tonk, Kekri, Bundi, Kota, Jaipur, Bhilwara and Ajmer: social media marketing, reels, graphic design, branding and websites.",
                "marketing agency Rajasthan, digital marketing agency Deoli, digital marketing agency Kota, social media agency Jaipur, graphic designer Tonk, branding agency Bhilwara", [C.crumbs_ld(cr)], body)

def build_work():
    path = "/work/"; cr = [("Home", "/"), ("Work", path)]
    vis = media_stack(["shivay-carousel", "graphlay-carousel-1"], ["hospital-opening"])
    body = hero(cr, "Work", "All <em>projects.</em>", "Client reels, ads and posts for hospitals, doctors, cafés, salons, shops, schools and agencies.",
                ["200+ projects", "100+ clients", "Since 2024"], vis, "Hi Govind, I saw your work.", ("See client work", "/#work"))
    body += section("(01) Reels", "Client &amp; spec <span class=\"acc\">reels.</span>", reels_grid([s for s, *_ in portfolio.REELS]), "Tap a reel to play it with sound.")
    for i, g in enumerate(P.WORK_GROUPS):
        body += section(f"({i+2:02d}) {E(g['kicker'])}", g["title"].replace("<em>", '<span class="acc">').replace("</em>", "</span>"), work_cards(g["items"]), "Client names are kept private." if i == 0 else "", tint=(i % 2 == 0))
    body += section("(09) More", "Also <span class=\"acc\">see.</span>", rel([("Client work", "/#work"), ("AI concept lab", "/#lab"), ("Free playbook", "/#learn")]))
    body += cta("Want work <em>like this?</em>", "Send a WhatsApp with your business and goal.", "Hi Govind, I saw your work.")
    return page(path, "Portfolio & Client Work: Reels, Branding, Social Media & Websites | Graphlay",
                "Graphlay portfolio: Instagram reels, ad films, branding, social media design and websites for hospitals, cafés, salons, shops and schools in Rajasthan.",
                "graphic design portfolio, video editor portfolio, reels portfolio, branding portfolio, social media design portfolio, Graphlay work", [C.crumbs_ld(cr)], body)

def build_about():
    path = "/about/"; cr = [("Home", "/"), ("About", path)]
    vis = '<div class="portraits"><figure class="portrait"><img src="/assets/govind-orange.webp" alt="Govind Singh Bairwa portrait" width="900" height="1125"></figure><figure class="portrait"><img src="/assets/govind-blazer.webp" alt="Govind Singh Bairwa in a grey blazer" width="800" height="800"></figure></div>'
    body = hero(cr, "About", "Hi, I'm <em>Govind.</em>", "Graphic designer, video editor and founder of Graphlay, a digital marketing and creative agency in Deoli, Rajasthan.",
                ["Graphic designer", "Video editor", "Founder, Graphlay"], vis, "Hi Govind, I'd like to talk.")
    story = ["I studied science and education (B.Sc. B.Ed., PCM) and then taught myself design, video editing and AI tools by doing real work for real businesses.",
             "In June 2024 I started <strong>Graphlay</strong> in Deoli. Since then I have delivered 200+ projects for 100+ clients: doctors, hospitals, cafés, salons, shops, schools and agencies.",
             "I write the script, design the system, generate or shoot the visuals and edit the video myself. Clients talk to the person who makes the work, and every file is checked frame by frame before it leaves the studio."]
    tl = [("Education", "B.Sc. B.Ed. (PCM)", "Adarsh Teacher Training College, Deoli."), ("June 2024", "Started Graphlay", "A creative studio in Deoli for local businesses."),
          ("Today", "200+ projects, 100+ clients", "Branding, social media, AI ad reels and websites across Rajasthan.")]
    tlh = '<ol class="timeline">' + "".join(f"<li><b>{a}</b><h4>{b}</h4><p>{c}</p></li>" for a, b, c in tl) + "</ol>"
    body += section("(01) Story", "My <span class=\"acc\">story.</span>", f'<div class="split"><div class="prose">{"".join(f"<p>{p}</p>" for p in story)}</div>{tlh}</div>')
    tools = "".join(f"<li>{t}</li>" for t in ["Canva", "CapCut", "Google Flow / Veo", "ElevenLabs", "Sarvam AI", "Gemini", "ChatGPT", "Claude", "GitHub Pages"])
    body += section("(02) Tools", "What I <span class=\"acc\">use daily.</span>", f'<ul class="tools">{tools}</ul>', tint=True)
    body += section("(03) Explore", "See the <span class=\"acc\">work.</span>", rel([("Client work", "/#work"), ("All projects", "/work/"), ("Services", "/services/"), ("Areas", "/areas/")]))
    body += cta("Let's work <em>together.</em>", "Client projects, remote and full-time design roles.", "Hi Govind, I'd like to talk.")
    ld = [C.crumbs_ld(cr), {"@type": "AboutPage", "url": C.SITE + path, "mainEntity": {"@type": "Person", "name": "Govind Singh Bairwa", "jobTitle": "Graphic Designer & Video Editor", "worksFor": {"@id": C.SITE + "/#business"}}}]
    return page(path, "About Govind Singh Bairwa | Graphic Designer & Video Editor, Founder of Graphlay",
                "Govind Singh Bairwa is a graphic designer and video editor from Deoli, Rajasthan, and the founder of Graphlay, a digital marketing and creative agency.",
                "Govind Singh Bairwa, graphic designer Deoli, video editor Rajasthan, freelance graphic designer, Graphlay founder", ld, body)

def build_404():
    html = C.head("/404.html", "Page not found | Graphlay", "This page does not exist.", "Graphlay") + C.nav() + \
        '<main id="main"><section class="e404"><div class="wrap"><h1>404</h1><p class="ph-lead" style="margin:10px auto 24px">This page moved or never existed.</p><div class="btns" style="justify-content:center"><a class="btn p" href="/">Back to home →</a><a class="btn g" href="/services/">See services</a></div></div></section></main>' + C.footer()
    html = html.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(html)

def build_sitemap(paths):
    urls = "".join(f"  <url><loc>{C.SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{'1.0' if p == '/' else '0.8'}</priority></url>\n" for p in paths)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')

if __name__ == "__main__":
    portfolio.build()
    paths = ["/"]
    paths.append(build_services_hub()); paths += [build_service(k) for k in P.ORDER_SERVICES]
    paths.append(build_areas_hub()); paths += [build_city(k) for k in P.ORDER_CITIES]
    paths += [build_work(), build_about()]
    build_404(); build_sitemap(paths)
    print(len(paths), "pages + 404 + sitemap")
