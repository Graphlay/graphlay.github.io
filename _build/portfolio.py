"""Builds the homepage portfolio (index.html).
Edit the data below, then run:  python3 _build/portfolio.py
Images live in assets/g/ (<slug>.webp full, <slug>-t.webp thumbnail); reels in assets/reels/.
"""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
E = html.escape
ITEMS = {i["slug"]: i for i in json.load(open(os.path.join(ROOT, "_build", "portfolio_items.json")))}
WA = "https://wa.me/916378884929"

CONCEPT = "Self-initiated concept · AI-assisted"

# ---------- A-tier case studies (order = the viewer's journey) ----------
CASES = [
 dict(slug="design-next", no="01", title="Design / Next", cat="Exhibition identity", label=CONCEPT,
      hero="dn-poster", imgs=["dn-social", "dn-stage", "dn-signage", "dn-tickets", "dn-brochure"],
      brief="An identity for an international design exhibition that has to work everywhere: a ticket, a lanyard, a brochure, a sign and a ten-metre stage.",
      idea="One modular kit of geometric blocks on a strict grid, two loud accent colours and one bold grotesk. Every touchpoint is a new arrangement of the same parts.",
      palette=[("#171717", "Ink"), ("#F4F0E8", "Paper"), ("#E75B42", "Signal red"), ("#C7D84C", "Acid lime")],
      type="Bold grotesk, all caps",
      deliver=["Key poster", "Social system", "Stage backdrop", "Wayfinding", "Tickets & lanyards", "Brochure"],
      why="Opens the portfolio: it proves one idea can scale across print, digital and space."),
 dict(slug="vitalis", no="02", title="Vitalis Hospital", cat="Healthcare brand system", label=CONCEPT,
      hero="vitalis-case", imgs=["vitalis-1", "vitalis-2"],
      brief="A multi-speciality hospital needs patients to trust it at first glance, on the building, in the corridor, on a prescription pad and on Instagram.",
      idea="A V-and-cross mark, calm navy and teal, and plain-spoken lines like “Care for a healthier tomorrow”. Wayfinding first, decoration last.",
      palette=[("#0B1F44", "Navy"), ("#1E6FE8", "Blue"), ("#38B3A5", "Teal"), ("#F4F7FA", "Soft grey")],
      type="Montserrat (headings) · Inter (body)",
      deliver=["Logo & variations", "Signage & wayfinding", "Doctor stationery", "Patient brochure", "Social creatives", "Website", "Billboard"],
      why="Healthcare is the sector I serve most, so this shows how I would build a complete system for a real hospital."),
 dict(slug="offgrid", no="03", title="Offgrid", cat="Streetwear ad campaign", label=CONCEPT,
      hero="offgrid", imgs=[],
      brief="Launch a streetwear label to young buyers who ignore polished, corporate ads.",
      idea="“Identity outside convention.” Black-and-white street photography, one acid-lime accent and condensed type that shouts. The same line runs from billboard to a 15-second storyboard.",
      palette=[("#0E0E0E", "Black"), ("#F2F2F2", "Concrete"), ("#C6F432", "Acid lime")],
      type="Heavy italic grotesk · condensed headlines",
      deliver=["Key visual", "3 posters", "Billboard", "Product ad", "Lookbook", "Instagram assets", "15-sec storyboard"],
      why="Shows campaign thinking: one message, many formats, ready to shoot."),
 dict(slug="pulse", no="04", title="Pulse", cat="Social media campaign system", label=CONCEPT,
      hero="pulse", imgs=[],
      brief="A lifestyle-tech brand wants one message, “Live smarter. Create better.”, carried across every Instagram format for a month.",
      idea="A dark navy base, electric blue and warm orange, product cut-outs and a fixed headline lock-up so 30+ assets still feel like one brand.",
      palette=[("#0B1020", "Night"), ("#4C6FFF", "Electric blue"), ("#F39A4B", "Warm orange"), ("#FFFFFF", "White")],
      type="Geometric sans, tight headline lock-up",
      deliver=["9 feed posts", "3 carousels", "6 stories", "Sale & launch ads", "Paid ad variations", "Grid preview", "12-day content calendar"],
      why="This is the day-to-day job of a social media designer, done as a system."),
 dict(slug="brew-theory", no="05", title="Brew Theory", cat="Cafe identity & packaging", label=CONCEPT,
      hero="brew-theory", imgs=[],
      brief="A specialty coffee cafe wants to feel warm and modern: “Coffee · Culture · Community”.",
      idea="A B-shaped cup with steam, espresso brown with a burnt-orange curve, and a curve motif that wraps bags, cups and posts.",
      palette=[("#33241C", "Espresso"), ("#D46B43", "Burnt orange"), ("#E6D5BC", "Latte"), ("#F4EEE5", "Foam")],
      type="Space Grotesk (headings) · DM Sans (body)",
      deliver=["Logo", "Coffee bags", "Cups", "Menu", "Loyalty card", "Storefront", "Social posts"],
      why="Packaging and print in one system, the kind of work local cafes and food brands ask for."),
 dict(slug="noire", no="06", title="Noiré", cat="Luxury fragrance identity", label=CONCEPT,
      hero="noire", imgs=[],
      brief="A fragrance house wants quiet luxury: “Scent of elegance”.",
      idea="A ligature N monogram, black with gold foil, a high-contrast serif and lots of space. The product does the talking.",
      palette=[("#0B0B0B", "Black"), ("#F3EDE4", "Ivory"), ("#B8976A", "Gold"), ("#FFFFFF", "White")],
      type="Bodoni Moda (headlines) · Helvetica Neue (body)",
      deliver=["Monogram & wordmark", "Bottle label", "Box", "Gift wrap", "Shopping bag", "Campaign posts"],
      why="Shows I can switch register completely, from loud street to restrained luxury."),
 dict(slug="culture-grid", no="07", title="Culture Grid", cat="Editorial / magazine design", label=CONCEPT,
      hero="culture-grid", imgs=[],
      brief="A culture magazine for curious readers: art, design, film and travel in one issue.",
      idea="A classic serif against generous margins, full-bleed photography and pull quotes as pages of their own.",
      palette=[("#111111", "Black"), ("#EFE7DC", "Paper"), ("#C9A98A", "Sand"), ("#C4602F", "Rust")],
      type="Playfair Display (headlines) · Inter (body)",
      deliver=["Cover", "Contents", "Feature spread", "Interview", "Quote pages", "Typography system", "Tablet edition"],
      why="Editorial layout and type hierarchy, the fundamentals hiring managers look for."),
 dict(slug="nova", no="08", title="Nova Finance", cat="App, website & design system", label=CONCEPT,
      hero="nova", imgs=["s1-mobile", "s1-kit"],
      brief="A personal-finance app that has to feel simple and safe to first-time users.",
      idea="Calm deep navy and teal, rounded cards and one primary action per screen. A small component library keeps app and website consistent.",
      palette=[("#101B2D", "Midnight navy"), ("#4B8B75", "Teal green"), ("#DCE9E4", "Soft mint"), ("#F6F8FA", "Light grey")],
      type="Inter",
      deliver=["Onboarding", "Dashboard", "Transactions", "Savings & cards", "Landing page", "Components"],
      why="Digital product design, with a second UI kit (System / One) for range."),
 dict(slug="type-dimension", no="09", title="Type Dimension", cat="Experimental 3D typography", label=CONCEPT,
      hero="td-space", imgs=["td-depth", "td-form", "td-type", "td-dimension"],
      brief="A poster series that treats letters as architecture.",
      idea="Each word (Space, Depth, Form, Type, Dimension) gets a material and a camera angle that acts out its meaning; one violet accent ties the series together.",
      palette=[("#111111", "Graphite"), ("#E9E7E3", "Stone"), ("#766AFF", "Violet")],
      type="Neo-grotesk headers · 3D letterforms",
      deliver=["5-poster series"],
      why="Closes the selected work with pure craft and experimentation."),
]

# ---------- Concept lab: the 4 strongest AI-assisted concepts, shown small and labelled ----------
LAB = [
 ("vitalis", "vitalis-case", "Vitalis Hospital", "Healthcare brand system", "Logo, signage, stationery and social posts for a multi-speciality hospital."),
 ("pulse", "pulse", "Pulse", "Social media campaign", "One message carried across feed posts, carousels, stories and ads for a month."),
 ("brew-theory", "brew-theory", "Brew Theory", "Café identity & packaging", "Logo, cups, coffee bags, menu and storefront for a specialty café."),
 ("design-next", "dn-poster", "Design / Next", "Exhibition identity", "A modular grid system for posters, tickets, signage and a stage."),
]

# ---------- Client & spec work (anonymised) ----------
REELS = [
 ("shivay-dental-hospital", "Dental hospital", "Ad reel · before/after hook", "Client"),
 ("ortho-women-health", "Orthopaedic hospital", "Awareness reel · 3D motion", "Client"),
 ("psychiatry-awareness-series", "Psychiatrist", "Personal-branding reel", "Client"),
 ("hospital-opening", "New hospital", "Opening film · AI aerial", "Client"),
 ("akira-living-real-estate", "Real-estate consultant", "Project explainer · Jaipur", "Client"),
 ("wedding-e-invite", "Wedding", "Animated e-invitation", "Client"),
 ("wedding-family-film", "Wedding", "Family film · Hinglish captions", "Client"),
 ("mothers-cafe-launch", "Cafe launch", "Reveal reel · AI VFX", "Spec"),
 ("psychiatry-clinic", "Clinic", "Walkthrough reel", "Client"),
 ("atoz-reel", "Graphlay", "Instagram A–Z explainer", "Own brand"),
]
CLIENT_STILLS = [
 ("shivay-carousel", "Dental hospital", "Seamless carousel"), ("graphlay-carousel-1", "Graphlay", "Seamless carousel"),
 ("graphlay-carousel-3", "Graphlay", "Seamless carousel"), ("makeup-classes", "Makeup academy", "Admission poster"),
 ("kaam-bolta-hai", "Graphlay", "Own-brand poster"), ("kamal-1", "Edible-oil brand", "Spec ad poster"),
 ("kamal-3", "Edible-oil brand", "Spec ad poster"), ("kamal-5", "Edible-oil brand", "Spec ad poster"),
]

# ---------- B-tier archive ----------
ARCHIVE = [
 ("Identity", ["aurelle", "kineta", "nexus", "verdant", "aerogrid", "solstice", "atelier", "framework"]),
 ("Apparel", ["os-hoodie", "os-tee", "os-tee-black", "os-tote", "os-pack"]),
 ("Editorial", ["he-tech", "he-identity", "he-work", "he-creativity", "he-relations", "form01", "datawise", "datawise-info"]),
 ("Illustration", ["vv-arch", "vv-neural", "vv-coai", "vv-modular", "byte", "byte-usage"]),
 ("3D", ["fo-stack", "fo-knot", "fo-arches", "fo-studio"]),
 ("Digital", ["iconforge", "cart-theory"]),
 ("Print", ["printcraft", "pc-poster"]),
]

def meta(slug):
    i = ITEMS.get(slug)
    if i: return i["title"], i["sub"], i["w"], i["h"]
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "assets", "g", slug + ".webp"))
    return slug, "", im.width, im.height

def thumb(slug):
    p = os.path.join(ROOT, "assets", "g", slug + "-t.webp")
    return f"/assets/g/{slug}-t.webp" if os.path.exists(p) else f"/assets/g/{slug}.webp"

def fig(slug, cap, sub="", cls="", group="", eager=False):
    _, _, w, h = meta(slug)
    lazy = "eager" if eager else "lazy"
    return (f'<figure class="shot {cls}"><button class="zoom" type="button" data-full="/assets/g/{slug}.webp" data-cap="{E(cap)}{(" · " + E(sub)) if sub else ""}" data-group="{group}" aria-label="Open {E(cap)} full size">'
            f'<img src="{thumb(slug)}" width="{w}" height="{h}" alt="{E(cap)}{(" — " + E(sub)) if sub else ""}" loading="{lazy}" decoding="async"></button></figure>')

def case_html(c):
    sw = "".join(f'<li><span class="sw sw-{k}"></span><b>{E(n)}</b><code>{hx}</code></li>' for k, (hx, n) in enumerate(c["palette"]))
    css_sw = "".join(f'#{c["slug"]} .sw-{k}{{background:{hx}}}' for k, (hx, n) in enumerate(c["palette"]))
    imgs = "".join(fig(s, c["title"], meta(s)[1], group=c["slug"]) for s in c["imgs"])
    dl = "".join(f"<li>{E(d)}</li>" for d in c["deliver"])
    return css_sw, f'''
<article class="case" id="{c["slug"]}">
  <header class="case-head">
    <span class="case-no">{c["no"]}</span>
    <div><h3>{E(c["title"])}</h3><p class="case-cat">{E(c["cat"])}</p></div>
    <span class="badge">{E(c["label"])}</span>
  </header>
  <div class="case-body">
    <div class="case-hero">{fig(c["hero"], c["title"], c["cat"], "hero-shot", c["slug"])}</div>
    <aside class="case-info">
      <dl>
        <div><dt>Brief</dt><dd>{E(c["brief"])}</dd></div>
        <div><dt>Idea</dt><dd>{E(c["idea"])}</dd></div>
        <div><dt>Type</dt><dd>{E(c["type"])}</dd></div>
      </dl>
      <ul class="palette" aria-label="Colour palette">{sw}</ul>
      <ul class="deliver" aria-label="Deliverables">{dl}</ul>
      <p class="why"><span>Why it’s here</span>{E(c["why"])}</p>
    </aside>
  </div>
  {f'<div class="case-more">{imgs}</div>' if imgs else ''}
</article>'''

def build():
    css_extra, cases = [], []
    for c in CASES:
        a, b = case_html(c); css_extra.append(a); cases.append(b)  # kept for reference; not on the page
    reels = "".join(f'''<figure class="reel"><div class="phone"><video src="/assets/reels/{s}.mp4" poster="/assets/reels/{s}.jpg" preload="none" playsinline loop muted></video><button class="play" type="button" aria-label="Play {E(t)} reel"><span></span></button></div><figcaption><b>{E(t)}</b><span>{E(d)}</span><i class="tag-{k.lower().replace(" ", "-")}">{E(k)}</i></figcaption></figure>''' for s, t, d, k in REELS)
    stills = "".join(fig(s, t, d, group="client") for s, t, d in CLIENT_STILLS)
    lab = "".join(f'<article class="lab-card">{fig(h, t, c, group="lab")}<div class="lab-t"><span class="badge">AI concept</span><h3>{E(t)}</h3><p class="case-cat">{E(c)}</p><p>{E(d)}</p></div></article>' for _, h, t, c, d in LAB)
    chips = '<button class="chip on" data-f="all" type="button">All</button>' + "".join(f'<button class="chip" data-f="{E(g.lower())}" type="button">{E(g)}</button>' for g, _ in ARCHIVE)
    arch = "".join(f'<div class="m-item" data-cat="{E(g.lower())}">{fig(s, meta(s)[0], meta(s)[1], group="archive")}<p><b>{E(meta(s)[0])}</b> {E(meta(s)[1])}</p></div>' for g, ss in ARCHIVE for s in ss)
    n_arch = sum(len(ss) for _, ss in ARCHIVE)

    page = TEMPLATE.replace("{{CASES}}", "".join(cases)).replace("{{REELS}}", reels).replace("{{STILLS}}", stills) \
        .replace("{{LAB}}", lab).replace("{{CHIPS}}", chips).replace("{{ARCHIVE}}", arch).replace("{{NARCH}}", str(n_arch)).replace("{{NCASE}}", str(len(CASES)))
    import chrome as C
    faqs = [("What does Graphlay do?", "Graphlay is a digital marketing and creative agency in Deoli, Rajasthan. We make social media content, Instagram reels and ad films, motion graphics, logos and brand identities, and websites for businesses."),
            ("Do you work with doctors and hospitals?", "Yes. Healthcare is our main area: doctor personal branding, awareness reels, hospital launch content and appointment websites."),
            ("Do you make content in Hindi?", "Yes. Scripts, captions and voice-overs in Hindi, Hinglish or English."),
            ("Is Govind available for a full-time or remote job?", "Yes, for graphic design, video editing and social media design roles. Message on WhatsApp or email graphlay@gmail.com.")]
    ld = [{"@type": "Person", "@id": C.SITE + "/#govind", "name": "Govind Singh Bairwa", "jobTitle": "Graphic Designer & Video Editor",
           "worksFor": {"@id": C.SITE + "/#business"}, "url": C.SITE + "/", "image": C.SITE + "/assets/govind-navy.webp",
           "address": {"@type": "PostalAddress", "addressLocality": "Deoli", "addressRegion": "Rajasthan", "addressCountry": "IN"},
           "alumniOf": "Adarsh Teacher Training College, Deoli", "sameAs": ["https://www.instagram.com/graphlay/"]},
          {"@type": "WebSite", "name": "Graphlay", "url": C.SITE + "/"}, C.faq_ld(faqs)]
    headh = C.head("/", "Graphlay | Digital Marketing Agency, Graphic Designer & Video Editor in Deoli, Tonk & Kota",
                   "Govind Singh Bairwa (Graphlay) is a graphic designer, video editor and digital marketing agency in Deoli, Rajasthan. Social media marketing, Instagram reels, branding, logo design and websites for businesses in Deoli, Tonk, Kota, Jaipur, Bundi and across India.",
                   "digital marketing agency in Deoli, social media marketing agency Tonk, graphic designer Deoli, video editor Kota, reels editor Jaipur, branding agency Rajasthan, logo design Bundi, website designer Bhilwara, creative agency Ajmer, doctor marketing agency, Instagram marketing, Graphlay, Govind Singh Bairwa",
                   ld, extra_css='<link rel="stylesheet" href="/assets/portfolio-sw.css?v=' + C.VER + '">\n')
    page = page.replace("{{HEAD}}", headh).replace("{{NAV}}", C.nav(home=True)).replace("{{FOOTER}}", C.footer())
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
    open(os.path.join(ROOT, "assets", "portfolio-sw.css"), "w").write("".join(css_extra))
    print("index.html written:", len(LAB), "lab concepts,", len(REELS), "reels,", len(CLIENT_STILLS), "stills")

TEMPLATE = open(os.path.join(ROOT, "_build", "portfolio_template.html"), encoding="utf-8").read()
if __name__ == "__main__":
    build()
