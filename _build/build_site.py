"""Generate the static Levion Resources website from content.py."""
import os, sys, html, json
from content import *

_MARK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mark.json")))
def mark_svg(cls):
    x0, y0, x1, y1 = _MARK["box"]
    return (f'<svg class="{cls}" viewBox="{x0} {y0} {x1 - x0} {y1 - y0}" aria-hidden="true" focusable="false">'
            f'<path class="mk-a" d="{_MARK["top"]}"/><path class="mk-b" d="{_MARK["top"]}" transform="{_MARK["rot"]}"/></svg>')

OUT = sys.argv[1] if len(sys.argv) > 1 else "site"
E = lambda s: html.escape(str(s), quote=True)
DIV = {d["slug"]: d for d in DIVISIONS}
YEAR = 2026

# ---------------------------------------------------------------- icons
ICONS = {
  "growth":    '<path d="M4 20h16"/><path d="M6 16v4M11 12v8M16 9v11"/><path d="M4 11l5-5 4 3 7-6"/><path d="M15 3h5v5"/>',
  "nodes":     '<rect x="9" y="9" width="6" height="6"/><circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M6.5 6.5L9 9M17.5 6.5L15 9M6.5 17.5L9 15M17.5 17.5L15 15"/>',
  "headset":   '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><path d="M4 14h3v6H4zM17 14h3v6h-3z"/><path d="M20 20c0 1.5-1.5 2-4 2h-3"/>',
  "setsquare": '<path d="M4 3v18h17z"/><path d="M8 11v6h6z"/><path d="M4 7h2M4 11h2M4 15h2"/>',
  "ledger":    '<rect x="5" y="3" width="14" height="18"/><path d="M8 7h8"/><path d="M8 11h2M14 11h2M8 14.5h2M14 14.5h2M8 18h2M14 18h2"/>',
  "people":    '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6"/><path d="M15.5 5.2a3 3 0 0 1 0 5.6"/><path d="M17.5 14.4c2 .8 3.5 2.8 3.5 5.6"/>',
  "nib":       '<path d="M12 2l6 8-6 11-6-11z"/><circle cx="12" cy="11" r="1.6"/><path d="M12 2v7.4"/>',
  "browser":   '<rect x="3" y="4" width="18" height="16"/><path d="M3 8.5h18"/><path d="M6 6.2h.01M8.5 6.2h.01"/><path d="M7 12.5h6M7 16h10"/>',
  "checklist": '<rect x="5" y="4" width="14" height="17"/><path d="M9 4V2.5h6V4"/><path d="M8 10l1.6 1.6L12.5 8.7"/><path d="M14 10.5h2"/><path d="M8 16l1.6 1.6 2.9-2.9"/><path d="M14 16.5h2"/>',
  "chart":     '<path d="M4 4v16h16"/><path d="M8 15l3.5-4 3 2.5L20 7"/><path d="M8 19v-1.5M12 19v-3M16 19v-2"/>',
  "chevron":   '<path d="M7 10l5 5 5-5"/>',
  "arrow":     '<path d="M5 12h14M13 6l6 6-6 6"/>',
  "mail":      '<rect x="3" y="5" width="18" height="14"/><path d="M3 6l9 7 9-7"/>',
}
def icon(name, cls="icon", size=24):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true">{ICONS[name]}</svg>')

# Engagement model glyphs (module grammar: quarter disc, block, bar)
def glyph(key, cls="glyph"):
    if key == "dedicated":
        inner = '<path d="M4 1h2a3 3 0 0 1 3 3v11h11a3 3 0 0 1 3 3v2a3 3 0 0 1-3 3H4a3 3 0 0 1-3-3V4a3 3 0 0 1 3-3z" class="g-team"/><rect x="12" y="1" width="11" height="11" rx="3" class="g-res"/>'
    elif key == "teams":
        inner = '<rect x="1" y="1" width="9" height="22" rx="3" class="g-team"/><rect x="13" y="1" width="10" height="22" rx="3" class="g-res"/>'
    else:
        inner = '<rect x="1" y="1" width="22" height="9" rx="3" class="g-team"/><rect x="1.75" y="14.75" width="20.5" height="7.5" rx="2.5" fill="none" class="g-res-stroke"/><rect x="1" y="14" width="14" height="9" rx="3" class="g-res"/>'
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{inner}</svg>'

# ---------------------------------------------------------------- shell
def head(r, title, desc, page_class="", extra_head="", noindex=False):
    full = f"{title} | Levion Resources" if title != "Levion Resources" else "Levion Resources | Business Outsourcing & Resource Augmentation"
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add('js')</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(desc)}">
{robots}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Levion Resources">
<meta property="og:title" content="{E(full)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{r}og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0E213A">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/styles.css">
{extra_head}
</head>
<body class="{page_class}">
<a class="skip-link" href="#main">Skip to content</a>
'''

NAV = [("about", "About us", "about.html"), ("services", "Services", "services.html"),
       ("industries", "Industries", "industries.html"),
       ("augmentation", "Resource augmentation", "resource-augmentation.html"), ("contact", "Contact", "contact.html")]

def header(r, current):
    def cur(k): return ' aria-current="page"' if k == current else ""
    div_links = "".join(
        f'<li><a class="mega__link pair-{d["pair"]}" href="{r}services/{d["slug"]}.html">'
        f'<span class="tile">{icon(d["icon"])}</span><span><span class="mega__name">{E(d["nav"])}</span>'
        f'<span class="mega__desc">{E(d["short"])}</span></span></a></li>' for d in DIVISIONS)
    model_links = "".join(
        f'<li><a href="{r}resource-augmentation.html#{m["key"]}">{glyph(m["key"])}<span>{E(m["name"])}</span></a></li>' for m in MODELS)
    mob_divs = "".join(f'<li><a href="{r}services/{d["slug"]}.html">{E(d["nav"])}</a></li>' for d in DIVISIONS)
    return f'''<header class="site-header" data-header>
  <div class="container header__inner">
    <a class="brand" href="{r}index.html"><img src="{r}assets/brand/levion-logo.svg" alt="Levion Resources" width="161" height="36"></a>
    <nav class="nav" aria-label="Main">
      <ul class="nav__list">
        <li><a class="nav__link" href="{r}about.html"{cur("about")}>About us</a></li>
        <li class="nav__mega">
          <button class="nav__link nav__trigger" type="button" aria-expanded="false" aria-controls="mega"{' data-current="true"' if current=="services" else ""}>Services{icon("chevron","icon icon--chev",16)}</button>
          <div class="mega" id="mega" data-mega>
            <div class="container mega__inner">
              <div class="mega__main">
                <div class="mega__head"><p class="mega__title">Service divisions</p><a class="link" href="{r}services.html">View all services</a></div>
                <ul class="mega__grid">{div_links}</ul>
              </div>
              <aside class="mega__side pair-navy">
                <p class="mega__side-title">Resource augmentation &amp; outsourcing</p>
                <p class="mega__side-text">Hire one professional, outsource a department, or hand over a defined project.</p>
                <ul class="mega__models">{model_links}</ul>
                <a class="btn btn--accent btn--sm" href="{r}resource-augmentation.html">Find the right resource</a>
              </aside>
            </div>
          </div>
        </li>
        <li><a class="nav__link" href="{r}industries.html"{cur("industries")}>Industries</a></li>
        <li><a class="nav__link" href="{r}resource-augmentation.html"{cur("augmentation")}>Resource augmentation</a></li>
        <li><a class="nav__link" href="{r}contact.html"{cur("contact")}>Contact</a></li>
      </ul>
    </nav>
    <a class="btn btn--primary btn--sm header__cta" href="{r}contact.html">Discuss your requirements</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" data-menu-toggle>
      <span class="sr-only">Open menu</span><span class="menu-toggle__bars" aria-hidden="true"></span>
    </button>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu" data-mobile-menu>
    <nav class="container mobile-menu__inner" aria-label="Mobile">
      <ul class="mobile-menu__list">
        <li><a href="{r}index.html"{cur("home")}>Home</a></li>
        <li><a href="{r}about.html"{cur("about")}>About us</a></li>
        <li>
          <details{" open" if current=="services" else ""}><summary>Services{icon("chevron","icon icon--chev",18)}</summary>
            <ul class="mobile-menu__sub"><li><a href="{r}services.html">All services</a></li>{mob_divs}</ul>
          </details>
        </li>
        <li><a href="{r}industries.html"{cur("industries")}>Industries</a></li>
        <li><a href="{r}resource-augmentation.html"{cur("augmentation")}>Resource augmentation</a></li>
        <li><a href="{r}contact.html"{cur("contact")}>Contact</a></li>
      </ul>
      <a class="btn btn--primary" href="{r}contact.html">Discuss your requirements</a>
    </nav>
</div>
'''

def footer(r, scripts=""):
    svc = "".join(f'<li><a href="{r}services/{d["slug"]}.html">{E(d["nav"])}</a></li>' for d in DIVISIONS)
    models = "".join(f'<li><a href="{r}resource-augmentation.html#{m["key"]}">{E(m["name"])}</a></li>' for m in MODELS)
    return f'''<footer class="site-footer pair-navy">
  <div class="container">
    <div class="footer__top">
      <div class="footer__brand">
        <img src="{r}assets/brand/levion-logo-reverse.svg" alt="Levion Resources" width="190" height="42">
        <p class="footer__tagline">{E(TAGLINE)}</p>
        <a class="btn btn--accent btn--sm" href="{r}contact.html">Discuss your requirements</a>
      </div>
      <div class="footer__col footer__col--wide"><h2 class="footer__heading">Services</h2><ul>{svc}</ul></div>
      <div class="footer__col"><h2 class="footer__heading">Company</h2><ul>
        <li><a href="{r}about.html">About us</a></li><li><a href="{r}services.html">All services</a></li>
        <li><a href="{r}industries.html">Industries</a></li><li><a href="{r}contact.html">Contact</a></li></ul>
        <h2 class="footer__heading">Ways to work</h2><ul>{models}</ul></div>
    </div>
    <div class="footer__bottom">
      <p>&copy; <span data-year>{YEAR}</span> Levion Resources</p>
      <p class="footer__note">{E(PARTNER_NOTE)}</p>
    </div>
  </div>
</footer>
<script src="{r}assets/js/main.js" defer></script>
{scripts}
</body>
</html>
'''

def cta_band(r, pair="navy", title="Tell us what you need covered.",
             text="Share the role, team or project you have in mind. We'll review it and come back with how Levion can support it.",
             query=""):
    return f'''<section class="cta-band pair-{pair}">
  <div class="container cta-band__inner">
    {mark_svg("cta-band__mark")}
    <div class="cta-band__body">
      <h2 class="h2">{E(title)}</h2>
      <p>{E(text)}</p>
    </div>
    <div class="cta-band__actions">
      <a class="btn btn--accent" href="{r}contact.html{query}">Discuss your requirements</a>
      <a class="btn btn--outline" href="{r}resource-augmentation.html">Find the right resource</a>
    </div>
  </div>
</section>
'''

def media(r, d_or_file, pair="navy", icon_name="growth", alt="", ratio="4 / 3", cls=""):
    file = d_or_file
    return f'''<figure class="media pair-{pair} {cls}" style="--ratio:{ratio}">
  <div class="media__fallback" aria-hidden="true">{mark_svg("media__mark")}{icon(icon_name, "media__icon", 24)}</div>
  <img src="{r}assets/img/{file}" alt="{E(alt)}" loading="lazy" decoding="async" onerror="this.remove()">
</figure>'''

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

def tags(items, cls="tags"):
    return f'<ul class="{cls}">' + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"

# ================================================================ HOME
def page_home():
    r = ""
    # hero resource board: N = in-house, O = open, (label, span) = Levion bar
    board = [
        ("Business development", ["N", "N", "N", ("Dedicated", 1), "O", "O"]),
        ("CRM &amp; AI automation", ["N", ("Project", 3), "O", "O"]),
        ("Customer support", [("Outsourced team", 5), "O"]),
        ("Estimating &amp; drafting", ["N", ("Outsourced team", 4), "O"]),
        ("Bookkeeping", ["N", ("Dedicated", 1), "O", "O", "O", "O"]),
        ("Recruitment", ["N", "N", ("Project", 2), "O", "O"]),
    ]
    rows = []
    bar_i = 0
    for label, segs in board:
        col = 1; cells = []
        for s in segs:
            if s == "N":
                cells.append(f'<span class="rb__cell rb__cell--team" style="grid-column:{col}"></span>'); col += 1
            elif s == "O":
                col += 1
            else:
                name, span = s
                cells.append(f'<span class="rb__bar{" rb__bar--s1" if span == 1 else ""}" style="grid-column:{col} / span {span};--i:{bar_i}"><span>{name}</span></span>')
                col += span; bar_i += 1
        base = "".join(f'<span class="rb__cell rb__cell--open" style="grid-column:{c}"></span>' for c in range(1, 7))
        rows.append(f'<div class="rb__row"><span class="rb__label">{label}</span><div class="rb__track">{base}{"".join(cells)}</div></div>')
    board_html = f'''<div class="rb" aria-hidden="true">
        <div class="rb__head"><span class="rb__title">Resource plan</span><span class="rb__weeks">Capacity by function</span></div>
        <div class="rb__rows">{"".join(rows)}</div>
        <div class="rb__legend"><span><i class="lg lg--team"></i>Your in-house team</span><span><i class="lg lg--res"></i>Levion resources</span><span><i class="lg lg--open"></i>Open capacity</span></div>
      </div>'''

    roles = ["Construction Estimators", "CRM Specialists", "AI Automation Specialists", "Business Development Representatives",
             "Bookkeepers", "Recruiters", "CAD Drafters", "Customer Support Agents", "Graphic Designers", "Web Developers",
             "Data Analysts", "Virtual Assistants", "Project Coordinators"]

    # GSAP stage grid
    team = [(1,1),(1,2),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)]
    base_cells = "".join(f'<span class="aug__cell" style="grid-area:{rr} / {cc}"></span>' for rr in range(1,5) for cc in range(1,7))
    team_cells = "".join(f'<span class="aug__team" style="grid-area:{rr} / {cc}"></span>' for rr, cc in team)
    panels = []
    for i, m in enumerate(MODELS):
        panels.append(f'''<article class="model-panel" data-panel="{i}" id="model-{m["key"]}">
          <div class="model-panel__glyph">{glyph(m["key"])}</div>
          <h3 class="h3">{E(m["name"])}</h3>
          <p>{E(m["body"])}</p>
          <p class="model-panel__best"><strong>Best for:</strong> {E(m["best_for"])}</p>
          {tags(m["examples"][:5], "tags tags--on-dark")}
          <a class="link link--on-dark" href="resource-augmentation.html#{m["key"]}">More on {E(m["name"].lower())}</a>
        </article>''')
    progress = "".join(f'<li data-step="{i}"><span class="mp__bar"><span></span></span>{E(m["name"].split(" ")[0] if i else "Dedicated")}</li>' for i, m in enumerate(MODELS))
    progress = "".join(f'<li data-step="{i}"><span class="mp__bar"><span></span></span>{lbl}</li>' for i, lbl in enumerate(["Dedicated professionals", "Departments &amp; teams", "Project-based"]))

    div_rows = "".join(f'''<li><a class="div-row pair-{d["pair"]}" href="services/{d["slug"]}.html">
        <span class="tile">{icon(d["icon"])}</span>
        <span class="div-row__body"><span class="div-row__title">{E(d["name"])}</span><span class="div-row__desc">{E(d["short"])}</span></span>
      </a></li>''' for d in DIVISIONS)

    eng = DIV["engineering-construction"]
    ind_tiles = "".join(f'<li><a href="industries.html#{slugify(n)}"><span>{E(n)}</span>{"<small>Administrative and non-clinical support</small>" if n.startswith("Healthcare") else ""}</a></li>' for n, _, _ in INDUSTRIES)
    steps = "".join(f'<li class="step"><span class="step__num">{i+1}</span><h3 class="h3">{E(t)}</h3><p>{E(x)}</p></li>' for i, (t, x) in enumerate(PROCESS))

    body = f'''{header(r, "home")}
<main id="main">
  <section class="hero">
    <div class="container">
      <p class="kicker hero__kicker">{E(POSITIONING)}</p>
      <h1 class="display hero__title"><span>Skilled people.</span> <span>Complete teams.</span> <span>Delivered projects.</span></h1>
      <div class="hero__grid">
        <div class="hero__copy">
          <p class="lead">Levion Resources helps businesses add capacity without building every function in-house. Bring in one dedicated professional, hand over an entire department, or get a defined project delivered, across sales, technology, engineering, finance, HR, creative and operations.</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="contact.html">Discuss your requirements</a>
            <a class="btn btn--outline" href="services.html">Explore our services</a>
          </div>
        </div>
        <div class="hero__visual">{board_html}</div>
      </div>
    </div>
  </section>

  <section class="section intro">
    <div class="container split">
      <h2 class="h2 split__title" data-reveal>One outsourcing partner across ten business functions.</h2>
      <div class="split__body" data-reveal>
        <p class="lead lead--ink">Levion Resources is a business outsourcing and resource augmentation company. We help businesses access skilled remote professionals, specialized expertise, dedicated resources and outsourced teams.</p>
        <p>Work is delivered through our own delivery resources and a network of qualified partners, so each requirement is matched to someone with the right background for it.</p>
        <p class="roles-label">Roles we provide include</p>
        {tags(roles)}
      </div>
    </div>
  </section>

  <section class="models pair-navy" id="ways-to-work" data-models>
    <div class="container models__inner">
      <div class="models__head">
        <h2 class="h2">Three ways to work with Levion</h2>
        <p>Choose the model that fits the requirement, and change it as your needs develop.</p>
      </div>
      <div class="models__stage">
        <div class="models__panels">{"".join(panels)}</div>
        <div class="models__visual" aria-hidden="true">
          <div class="aug">
            {base_cells}{team_cells}
            <span class="aug__dedicated" data-aug="0"></span>
            <span class="aug__dept" data-aug="1"></span>
            <span class="aug__project" data-aug="2"><span class="aug__project-fill"></span></span>
          </div>
          <div class="aug-legend"><span><i class="lg lg--team-dark"></i>Your team</span><span><i class="lg lg--res"></i>Levion resources</span></div>
        </div>
      </div>
      <ol class="mp" aria-hidden="true">{progress}</ol>
    </div>
  </section>

  <section class="section divisions">
    <div class="container">
      <div class="section-head" data-reveal>
        <h2 class="h2">Ten service divisions</h2>
        <p class="lead">Each division can be engaged through a dedicated professional, an outsourced team or a defined project.</p>
      </div>
      <ul class="div-list">{div_rows}</ul>
      <div class="divisions__foot">
        <a class="btn btn--primary" href="services.html">Explore our services</a>
        <p>Looking for people rather than a single service? <a class="link" href="resource-augmentation.html">See resource augmentation &amp; outsourcing</a></p>
      </div>
    </div>
  </section>

  <section class="section spotlight pair-sand">
    <div class="container spotlight__inner">
      <div class="spotlight__copy" data-reveal>
        <h2 class="h2">Remote estimating and technical drafting for construction and engineering firms</h2>
        <p>Construction estimators, quantity surveyors, CAD drafters and BIM modelers working from Pakistan. They produce takeoffs, BOQs, drawings, models and schedules from the information you supply.</p>
        <p class="spotlight__note">Remote delivery only. No onsite services.</p>
        <a class="btn btn--accent" href="services/{eng["slug"]}.html">Explore engineering services</a>
      </div>
      <div class="spotlight__roles" data-reveal>
        <h3 class="spotlight__label">Specialists for</h3>
        <ul class="spotlight__list">
          <li>Construction, civil and structural estimating</li><li>MEP and HVAC estimating</li>
          <li>Quantity takeoffs, BOQ and material takeoffs</li><li>Bid preparation and tender documentation</li>
          <li>Architectural and CAD drafting</li><li>Revit and BIM modeling</li>
          <li>Piping, P&amp;ID and isometric drafting</li><li>Primavera P6 and Microsoft Project scheduling</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section industries-home">
    <div class="container">
      <div class="section-head section-head--row" data-reveal>
        <h2 class="h2">Industries we support</h2>
        <p>Levion works with businesses across sectors, matching resources to how each industry operates. <a class="link" href="industries.html">See how we support each industry</a></p>
      </div>
      <ul class="ind-grid">{ind_tiles}</ul>
    </div>
  </section>

  <section class="section section--mist process">
    <div class="container">
      <div class="section-head" data-reveal>
        <h2 class="h2">How an engagement starts</h2>
        <p class="lead">A short, clear process from first conversation to work under way.</p>
      </div>
      <ol class="steps">{steps}</ol>
    </div>
  </section>

  {cta_band(r)}
</main>
{footer(r, '<script src="assets/js/vendor/gsap.min.js" defer></script><script src="assets/js/vendor/ScrollTrigger.min.js" defer></script><script src="assets/js/home.js" defer></script>')}'''
    write("index.html", head(r, "Levion Resources",
        "Levion Resources is a business outsourcing and resource augmentation company. Hire dedicated remote professionals, outsource a department, or get a project delivered.",
        "page-home") + body)

def slugify(s):
    import re
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ================================================================ SERVICES OVERVIEW
def page_services():
    r = ""
    blocks = []
    for d in DIVISIONS:
        groups = []
        for g in d["groups"]:
            items = g["items"][:5]
            more = len(g["items"]) - len(items)
            more_html = f'<li class="more">and {more} more</li>' if more > 0 else ""
            groups.append(f'<div class="svc-group"><h3 class="svc-group__title">{E(g["title"])}</h3><ul>' +
                          "".join(f"<li>{E(i)}</li>" for i in items) + more_html + "</ul></div>")
        blocks.append(f'''<article class="svc-block pair-{d["pair"]}" id="{d["slug"]}" data-reveal>
      <div class="svc-block__intro">
        <span class="tile tile--lg">{icon(d["icon"])}</span>
        <h2 class="h3 svc-block__title"><a href="services/{d["slug"]}.html">{E(d["name"])}</a></h2>
        <p>{E(d["short"])}</p>
        <a class="btn btn--outline btn--sm" href="services/{d["slug"]}.html">View all services</a>
      </div>
      <div class="svc-block__groups">{"".join(groups)}</div>
    </article>''')
    jump = "".join(f'<li><a href="#{d["slug"]}">{E(d["nav"])}</a></li>' for d in DIVISIONS)
    models = "".join(f'''<li><a class="model-card" href="resource-augmentation.html#{m["key"]}">{glyph(m["key"])}
        <span class="model-card__name">{E(m["name"])}</span><span class="model-card__text">{E(m["summary"])}</span></a></li>''' for m in MODELS)
    body = f'''{header(r, "services")}
<main id="main">
  <section class="page-hero">
    <div class="container">
      <h1 class="h1">Ten divisions, one outsourcing partner.</h1>
      <p class="lead">Every division can be engaged through a dedicated professional, an outsourced team or a defined project. Choose a division to see its full list of services, platforms and roles.</p>
      <nav class="jump" aria-label="Service divisions"><ul>{jump}</ul></nav>
    </div>
  </section>
  <section class="section section--flush-top">
    <div class="container svc-list">{"".join(blocks)}</div>
  </section>
  <section class="section ra-feature pair-navy">
    <div class="container ra-feature__inner">
      <div class="ra-feature__copy">
        <h2 class="h2">Prefer to start with the people?</h2>
        <p>Resource augmentation &amp; outsourcing is a separate way to work with Levion. Hire a dedicated professional, outsource a department, or hand over a project across any of the divisions above.</p>
        <a class="btn btn--accent" href="resource-augmentation.html">Find the right resource</a>
      </div>
      <ul class="model-cards">{models}</ul>
    </div>
  </section>
  {cta_band(r, "sand")}
</main>
{footer(r)}'''
    write("services.html", head(r, "Services",
        "Ten service divisions: business development, technology, CRM and AI automation, customer support, engineering and construction, finance, HR, creative, websites, operations and data analytics.",
        "page-services") + body)

# ================================================================ DIVISION PAGES
def page_division(i, d):
    r = "../"
    n = len(DIVISIONS)
    prev_d, next_d = DIVISIONS[(i - 1) % n], DIVISIONS[(i + 1) % n]
    featured = d.get("featured_group")
    groups_html = []
    toc = []
    for gi, g in enumerate(d["groups"]):
        gid = slugify(g["title"])
        toc.append(f'<li><a href="#{gid}">{E(g["title"])}</a></li>')
        feat = " svc-section--featured" if featured == gi else ""
        flag = ""
        groups_html.append(f'''<section class="svc-section{feat}" id="{gid}" aria-labelledby="{gid}-t">
          {flag}<h2 class="h3" id="{gid}-t">{E(g["title"])}</h2>
          <p class="svc-section__desc">{E(g["desc"])}</p>
          <ul class="svc-items">{"".join(f"<li>{E(x)}</li>" for x in g["items"])}</ul>
        </section>''')
    plat_html = ""
    if d["platforms"]:
        toc.append('<li><a href="#platforms">Platforms and tools</a></li>')
        plat_html = '<section class="svc-section" id="platforms" aria-labelledby="platforms-t"><h2 class="h3" id="platforms-t">Platforms and tools</h2>' + "".join(
            f'<div class="plat"><h3 class="plat__title">{E(p["title"])}</h3>{tags(p["items"], "tags tags--plain")}</div>' for p in d["platforms"]) + "</section>"
    toc.append('<li><a href="#roles">Typical roles</a></li>')
    toc.append('<li><a href="#engage">Ways to engage</a></li>')
    roles_html = f'<section class="svc-section" id="roles" aria-labelledby="roles-t"><h2 class="h3" id="roles-t">Typical roles</h2>{tags(d["roles"])}</section>'
    note_html = ""
    if d.get("note"):
        note_html = f'<aside class="note pair-{d["pair"]}"><h2 class="note__title">{E(d["note"]["title"])}</h2><p>{E(d["note"]["body"])}</p></aside>'
    see_html = ""
    if d.get("see_also"):
        s_slug, s_text = d["see_also"]
        see_html = f'<p class="see-also">{E(s_text)} <a class="link" href="{s_slug}.html">{E(DIV[s_slug]["name"])}</a>.</p>'
    engage = "".join(f'''<li class="engage-card">
        {glyph(m["key"])}
        <h3 class="h3">{E(m["name"])}</h3>
        <p>{E(m["summary"])}</p>
        <ul class="engage-card__list">{"".join(f"<li>{E(x)}</li>" for x in d["engage"][m["key"]])}</ul>
        <a class="link" href="../resource-augmentation.html#{m["key"]}">How this model works</a>
      </li>''' for m in MODELS)
    img_file, img_alt, _ = d["image"]
    body = f'''{header(r, "services")}
<main id="main">
  <section class="div-hero pair-{d["pair"]}">
    <div class="container div-hero__inner">
      <div class="div-hero__copy">
        <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../services.html">Services</a></li><li aria-current="page">{E(d["nav"])}</li></ol></nav>
        <h1 class="h1">{E(d["name"])}</h1>
        <p class="lead">{E(d["intro"])}</p>
        <div class="btn-row">
          <a class="btn btn--accent" href="../contact.html?division={d["slug"]}">Discuss your requirements</a>
          <a class="btn btn--outline" href="#engage">See ways to engage</a>
        </div>
      </div>
      <div class="div-hero__media">{media(r, img_file, d["pair"], d["icon"], img_alt, "5 / 4")}</div>
    </div>
  </section>

  <div class="section">
    <div class="container svc-layout">
      <aside class="svc-toc" aria-label="On this page">
        <p class="svc-toc__title">On this page</p>
        <ul data-toc>{"".join(toc)}</ul>
      </aside>
      <div class="svc-content pair-{d["pair"]}">
        {"".join(groups_html)}
        {plat_html}
        {roles_html}
        {note_html}
        {see_html}
      </div>
    </div>
  </div>

  <section class="section section--mist engage" id="engage">
    <div class="container">
      <div class="section-head">
        <h2 class="h2">Ways to engage this division</h2>
        <p class="lead">Start with the model that fits the work. You can add resources or change the model later.</p>
      </div>
      <ul class="engage-grid pair-{d["pair"]}">{engage}</ul>
    </div>
  </section>

  <nav class="pager container" aria-label="Other divisions">
    <a class="pager__link" href="{prev_d["slug"]}.html"><span class="pager__dir">Previous division</span><span class="pager__name">{E(prev_d["name"])}</span></a>
    <a class="pager__link pager__link--next" href="{next_d["slug"]}.html"><span class="pager__dir">Next division</span><span class="pager__name">{E(next_d["name"])}</span></a>
  </nav>

  {cta_band(r, d["pair"], title="Discuss your " + d["nav"].split(",")[0].split(" &")[0].lower() + " requirements.", query="?division=" + d["slug"])}
</main>
{footer(r)}'''
    write(f"services/{d['slug']}.html", head(r, d["name"], d["short"] + " Delivered remotely by Levion Resources.", f"page-division") + body)

# ================================================================ INDUSTRIES
def page_industries():
    r = ""
    cards = []
    for n, desc, divs in INDUSTRIES:
        links = "".join(f'<li><a href="services/{s}.html">{E(DIV[s]["nav"])}</a></li>' for s in divs)
        cards.append(f'''<article class="ind-card" id="{slugify(n)}" data-reveal>
        <h2 class="h3">{E(n)}</h2>
        <p>{E(desc)}</p>
        <p class="ind-card__label">Relevant services</p>
        <ul class="ind-card__links">{links}</ul>
      </article>''')
    body = f'''{header(r, "industries")}
<main id="main">
  <section class="page-hero">
    <div class="container">
      <h1 class="h1">Industries we support</h1>
      <p class="lead">Levion works with businesses across sectors, from construction and oil and gas to SaaS, agencies and e-commerce. Each industry draws on a different mix of our ten service divisions.</p>
    </div>
  </section>
  <section class="section section--flush-top">
    <div class="container ind-cards">{"".join(cards)}</div>
  </section>
  {cta_band(r, "sand", title="Working in a sector not listed here?", text="Our service divisions apply across many business types. Tell us what you need and we'll confirm how Levion can support it.")}
</main>
{footer(r)}'''
    write("industries.html", head(r, "Industries",
        "Levion Resources supports construction, engineering, oil and gas, energy, manufacturing, SaaS, IT, professional services, agencies, real estate, HVAC, e-commerce, education, logistics and healthcare businesses.",
        "page-industries") + body)

# ================================================================ RESOURCE AUGMENTATION
def page_augmentation():
    r = ""
    sections = []
    for i, m in enumerate(MODELS):
        sections.append(f'''<section class="model-section" id="{m["key"]}" data-reveal>
      <div class="model-section__copy">
        {glyph(m["key"], "glyph glyph--lg")}
        <h2 class="h2">{E(m["name"])}</h2>
        <p class="lead lead--ink">{E(m["summary"])}</p>
        <p>{E(m["body"])}</p>
        <p class="model-section__best"><strong>Best for:</strong> {E(m["best_for"])}</p>
        <a class="btn btn--primary" href="contact.html?model={m["key"]}">Discuss this model</a>
      </div>
      <div class="model-section__examples">
        <h3 class="model-section__label">Examples</h3>
        <ul class="svc-items svc-items--one">{"".join(f"<li>{E(x)}</li>" for x in m["examples"])}</ul>
      </div>
    </section>''')
    rows = [("Best for", "best_for"), ("Commitment", "commitment"), ("Who directs the work", "direction")]
    thead = "".join(f'<th scope="col">{glyph(m["key"])}<span>{E(m["name"])}</span></th>' for m in MODELS)
    tbody = "".join(f'<tr><th scope="row">{E(lbl)}</th>' + "".join(f"<td>{E(m[k])}</td>" for m in MODELS) + "</tr>" for lbl, k in rows)
    tbody += '<tr><th scope="row">Typical examples</th>' + "".join(f'<td>{E(", ".join(m["examples"][:3]))}</td>' for m in MODELS) + "</tr>"
    steps = "".join(f'<li class="step"><span class="step__num">{i+1}</span><h3 class="h3">{E(t)}</h3><p>{E(x)}</p></li>' for i, (t, x) in enumerate(PROCESS))
    faq = "".join(f'<details class="faq__item"><summary><span>{E(q)}</span>{icon("chevron","icon icon--chev",20)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    jump = "".join(f'<li><a href="#{m["key"]}">{glyph(m["key"])}<span>{E(m["name"])}</span></a></li>' for m in MODELS)
    body = f'''{header(r, "augmentation")}
<main id="main">
  <section class="page-hero page-hero--dark pair-navy">
    <div class="container">
      <h1 class="h1">Resource augmentation &amp; outsourcing</h1>
      <p class="lead">Work with Levion in the way that suits the requirement: a dedicated professional inside your team, an outsourced department that runs a function for you, or a defined project delivered to scope.</p>
      <ul class="model-jump">{jump}</ul>
    </div>
  </section>
  <div class="section models-detail">
    <div class="container">{"".join(sections)}</div>
  </div>
  <section class="section section--mist compare">
    <div class="container">
      <div class="section-head"><h2 class="h2">Compare the three models</h2></div>
      <div class="table-wrap" role="region" aria-label="Engagement model comparison" tabindex="0">
        <table class="compare__table"><thead><tr><td></td>{thead}</tr></thead><tbody>{tbody}</tbody></table>
      </div>
    </div>
  </section>
  <section class="section process">
    <div class="container">
      <div class="section-head"><h2 class="h2">How an engagement starts</h2></div>
      <ol class="steps">{steps}</ol>
    </div>
  </section>
  <section class="section section--mist faq">
    <div class="container faq__inner">
      <h2 class="h2">Common questions</h2>
      <div class="faq__list">{faq}</div>
    </div>
  </section>
  {cta_band(r, title="Find the right resource for your business.")}
</main>
{footer(r)}'''
    write("resource-augmentation.html", head(r, "Resource Augmentation & Outsourcing",
        "Hire dedicated remote professionals, outsource entire departments and teams, or engage Levion Resources for project-based solutions.",
        "page-augmentation") + body)

# ================================================================ ABOUT
def page_about():
    r = ""
    principles = [
        ("Scope before staffing", "We understand the requirement, the tools and the expectations before proposing a resource."),
        ("The right fit for the work", "Matching a specialist to the work matters more than adding headcount."),
        ("Clear about delivery", "You know who is doing the work, how it is managed and how it is reported."),
        ("Built to grow with you", "Start with one person or one project, then add capacity as the work develops."),
    ]
    pr = "".join(f'<li class="principle">{mark_svg("principle__mark")}<h3 class="h3">{E(t)}</h3><p>{E(x)}</p></li>' for t, x in principles)
    div_links = "".join(f'<li><a class="pair-{d["pair"]}" href="services/{d["slug"]}.html"><span class="tile">{icon(d["icon"])}</span>{E(d["nav"])}</a></li>' for d in DIVISIONS)
    body = f'''{header(r, "about")}
<main id="main">
  <section class="page-hero">
    <div class="container about-hero">
      <div>
        <h1 class="h1">About Levion Resources</h1>
        <p class="lead">Levion Resources is a business outsourcing and resource augmentation company. We help businesses access skilled remote professionals, specialized expertise, dedicated resources and outsourced teams across their core business functions.</p>
      </div>
      {media(r, "about.jpg", "navy", "people", "Remote professionals collaborating on a project", "4 / 3")}
    </div>
  </section>

  <section class="section section--flush-top">
    <div class="container split">
      <h2 class="h2 split__title">Why Levion exists</h2>
      <div class="split__body">
        <p class="lead lead--ink">Growing businesses usually need more capability than they can hire for at once: a specialist for one system, a team for one function, a project that needs particular expertise.</p>
        <p>Levion is built to supply that flexibly. A client can hire one dedicated professional, outsource an entire department, or get a specific project completed, and move between those options as their needs change.</p>
      </div>
    </div>
  </section>

  <section class="section section--mist">
    <div class="container split">
      <h2 class="h2 split__title">A broader outsourcing model</h2>
      <div class="split__body">
        <p>Levion is not a single-service agency. Our services span ten divisions, from business development and CRM automation to construction estimating, bookkeeping and HR, so you can work with one partner across different parts of your business.</p>
        <ul class="about-divs">{div_links}</ul>
      </div>
    </div>
  </section>

  <section class="section deliver pair-navy">
    <div class="container split">
      <h2 class="h2 split__title">How we deliver</h2>
      <div class="split__body">
        <p class="lead">Levion delivers through its own delivery resources and a network of qualified partners.</p>
        <p>For each requirement we scope the work, match a suitable professional or team, and stay accountable for how the engagement runs. Specialized, regulated or jurisdiction-specific work is delivered by appropriately qualified professionals. All services are delivered remotely.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head"><h2 class="h2">How we work</h2></div>
      <ul class="principles">{pr}</ul>
    </div>
  </section>

  <section class="statement">
    <div class="container">
      <p class="statement__text">{E(TAGLINE)}</p>
    </div>
  </section>

  {cta_band(r)}
</main>
{footer(r)}'''
    write("about.html", head(r, "About Us",
        "Levion Resources is a business outsourcing and resource augmentation company helping businesses access skilled remote professionals, specialized expertise and outsourced teams.",
        "page-about") + body)

# ================================================================ CONTACT
def page_contact():
    r = ""
    div_opts = "".join(f'<option value="{d["slug"]}">{E(d["name"])}</option>' for d in DIVISIONS)
    models = "".join(f'''<label class="choice"><input type="radio" name="model" value="{m["key"]}"><span class="choice__box">{glyph(m["key"])}<span class="choice__name">{E(m["name"])}</span></span></label>''' for m in MODELS)
    models += '<label class="choice"><input type="radio" name="model" value="unsure"><span class="choice__box"><span class="choice__unsure" aria-hidden="true">?</span><span class="choice__name">Not sure yet</span></span></label>'
    body = f'''{header(r, "contact")}
<main id="main">
  <section class="page-hero page-hero--compact">
    <div class="container">
      <h1 class="h1">Discuss your requirements</h1>
      <p class="lead">Tell us about the role, team or project you have in mind. We'll review it and reply with how Levion can support it.</p>
    </div>
  </section>
  <section class="section section--flush-top">
    <div class="container contact">
      <form class="form" data-contact-form novalidate>
        <div class="form__row form__row--2">
          <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="f-email">Work email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div class="form__row form__row--2">
          <div class="field"><label for="f-company">Company</label><input id="f-company" name="company" type="text" autocomplete="organization" required></div>
          <div class="field"><label for="f-phone">Phone <span class="optional">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="form__row form__row--2">
          <div class="field"><label for="f-country">Country</label><input id="f-country" name="country" type="text" autocomplete="country-name"></div>
          <div class="field"><label for="f-division">Service area</label>
            <select id="f-division" name="division"><option value="">Select a division</option>{div_opts}<option value="unsure">Not sure yet</option></select></div>
        </div>
        <fieldset class="field field--choices">
          <legend>How would you like to work with us?</legend>
          <div class="choices">{models}</div>
        </fieldset>
        <div class="field"><label for="f-message">Your requirements</label>
          <textarea id="f-message" name="message" rows="6" required placeholder="The role, team or project, the tools you use, and when you need support."></textarea></div>
        <div class="form__foot">
          <button class="btn btn--primary" type="submit">Send requirements</button>
          <p class="form__status" role="status" aria-live="polite" data-form-status></p>
        </div>
      </form>
      <aside class="contact__aside">
        <div class="contact__card pair-navy">
          <h2 class="h3">What happens next</h2>
          <ol class="mini-steps">
            <li>We review your requirements.</li>
            <li>We follow up to clarify scope, tools and timing.</li>
            <li>We propose the right resource or project approach.</li>
          </ol>
        </div>
        <div class="contact__direct">
          <h2 class="h3">Prefer email?</h2>
          <p><a class="link" href="mailto:{EMAIL}" data-email>{EMAIL}</a></p>
        </div>
      </aside>
    </div>
  </section>
</main>
{footer(r)}'''
    write("contact.html", head(r, "Contact",
        "Discuss your requirements with Levion Resources: dedicated remote professionals, outsourced teams and project-based solutions.",
        "page-contact") + body)

# ================================================================ 404
def page_404():
    r = ""
    body = f'''{header(r, "")}
<main id="main">
  <section class="page-hero notfound">
    <div class="container">
      {mark_svg("notfound__mark")}
      <h1 class="h1">This page isn't here.</h1>
      <p class="lead">The link may be out of date. Try the services overview, or head back to the homepage.</p>
      <div class="btn-row"><a class="btn btn--primary" href="index.html">Go to the homepage</a><a class="btn btn--outline" href="services.html">Explore our services</a></div>
    </div>
  </section>
</main>
{footer(r)}'''
    write("404.html", head(r, "Page not found", "This page could not be found.", "page-404", noindex=True) + body)

if __name__ == "__main__":
    page_home(); page_services(); page_industries(); page_augmentation(); page_about(); page_contact(); page_404()
    for i, d in enumerate(DIVISIONS):
        page_division(i, d)
    print("built", OUT)

# ================================================================ BRAND SHEET (not linked in nav)
def page_brand():
    r = ""
    sw = [("Navy", "#0E213A", "Primary. Text, headers, dark sections, the L of the logo.", "#0E213A"),
          ("Sand", "#E8DCC5", "Warm neutral. Section backgrounds and alternate page heroes.", "#E8DCC5"),
          ("Tangerine", "#F47B20", "Accent. Buttons on navy, the quarter disc, markers and highlights. Never as small text on white or sand.", "#F47B20")]
    tones = [("Navy hover", "#24426B"), ("Navy deep", "#0A1729"), ("Sand light", "#F6F1E7"), ("Slate", "#4A5765"), ("Line", "#E2D9C9"), ("White", "#FFFFFF")]
    sw_html = "".join(f'<div class="bp-swatch"><div class="bp-swatch__chip" style="background:{c}"></div><div class="bp-swatch__meta"><strong>{n}</strong>{h}<br><span style="color:var(--slate)">{d}</span></div></div>' for n, h, d, c in sw)
    tone_html = "".join(f'<div class="bp-swatch"><div class="bp-swatch__chip" style="background:{h};height:72px"></div><div class="bp-swatch__meta"><strong>{n}</strong>{h}</div></div>' for n, h in tones)
    files = ["levion-logo.svg", "levion-logo-reverse.svg", "levion-logo-full.svg", "levion-logo-full-reverse.svg",
             "levion-logo-stacked.svg", "levion-logo-stacked-reverse.svg", "levion-mark.svg", "levion-mark-reverse.svg",
             "levion-wordmark.svg", "levion-logo-mono-dark.svg", "levion-logo-mono-light.svg", "levion-logo.png", "levion-logo-reverse.png", "levion-mark.png"]
    dl = "".join(f'<li><a class="link" href="assets/brand/{f}" download>{f}</a></li>' for f in files)
    body = f'''{header(r, "")}
<main id="main" class="brand-page">
  <section class="page-hero">
    <div class="container">
      <h1 class="h1">Levion Resources brand</h1>
      <p class="lead">Logo, colour and type for Levion Resources. The mark is two interlocking shapes: navy for the client's business, tangerine for the Levion resource that fits alongside it. They are the same form turned around, locked together with an even gap, the way the right resource fits into a team.</p>
    </div>
  </section>
  <div class="container">
    <section class="bp-section">
      <h2 class="h2">Logo</h2>
      <div class="bp-grid bp-grid--2" style="margin-top:32px">
        <div class="bp-tile" style="background:#fff;border:1px solid var(--line)"><img src="assets/brand/levion-logo.svg" alt="Primary logo"></div>
        <div class="bp-tile" style="background:var(--navy)"><img src="assets/brand/levion-logo-reverse.svg" alt="Reverse logo"></div>
        <div class="bp-tile" style="background:var(--sand)"><img src="assets/brand/levion-logo.svg" alt="Logo on sand"></div>
        <div class="bp-tile" style="background:var(--sand-light)"><img src="assets/brand/levion-logo-stacked.svg" alt="Stacked logo" style="max-height:170px"></div>
        <div class="bp-tile" style="background:#fff;border:1px solid var(--line)"><img src="assets/brand/levion-logo-full.svg" alt="Full-name lockup with Resources" style="max-height:110px"></div>
        <div class="bp-tile" style="background:var(--mist);display:flex;gap:40px;align-items:end;justify-content:center"><img src="assets/brand/levion-mark.svg" alt="Mark" style="max-height:96px"><img src="assets/brand/levion-mark.svg" alt="" style="max-height:40px"><img src="assets/brand/levion-mark.svg" alt="" style="max-height:20px"></div>
      </div>
      <p style="margin-top:24px;color:var(--slate);max-width:70ch">Use the primary logo on white, sand and other light backgrounds, and the reverse logo on navy. Use the full-name lockup with "Resources" on documents, proposals and invoices. Keep clear space around the logo equal to the height of the "o", and keep the mark at 16px or larger.</p>
    </section>
    <section class="bp-section">
      <h2 class="h2">Colour</h2>
      <p style="margin-top:16px;color:var(--slate);max-width:70ch">Three colours. Navy and tangerine sit opposite each other on the colour wheel, so tangerine is the accent wherever navy leads. Sand is the warm neutral that sits between them.</p>
      <div class="bp-grid bp-grid--3" style="margin-top:32px">{sw_html}</div>
      <div class="bp-pairs" style="margin-top:16px">
        <div class="bp-pair" style="background:var(--navy)"><img src="assets/brand/levion-mark-reverse.svg" alt="" width="56" height="56"><div><strong>Navy surface</strong><br><span style="color:#B8C3D2">White text, tangerine accents and buttons</span></div></div>
        <div class="bp-pair" style="background:var(--sand);color:var(--navy)"><img src="assets/brand/levion-mark.svg" alt="" width="56" height="56"><div><strong>Sand surface</strong><br><span style="color:#3F4A58">Navy text, tangerine shapes and buttons</span></div></div>
      </div>
      <h3 class="h3" style="margin-top:40px">Working tones</h3>
      <div class="bp-grid bp-grid--4" style="margin-top:20px;grid-template-columns:repeat(auto-fill,minmax(160px,1fr))">{tone_html}</div>
    </section>
    <section class="bp-section bp-type">
      <h2 class="h2">Typography</h2>
      <p style="margin-top:16px;color:var(--slate);max-width:70ch">The wordmark is custom lettering built on Figtree (SIL Open Font License), with a rounded L and circular dots. The website uses Archivo (SIL Open Font License) across its width axis: headlines expanded (118–125%) and semibold, body text at normal width.</p>
      <div style="margin-top:32px">
        <p class="display">Skilled people.</p>
        <p class="h2">Headline 2, expanded 118%</p>
        <p class="h3">Headline 3, expanded 110%</p>
        <p class="lead lead--ink">Lead paragraph, normal width, 20px.</p>
        <p>Body text, normal width, 17px with 1.6 line height. Levion Resources helps businesses add capacity without building every function in-house.</p>
      </div>
    </section>
    <section class="bp-section">
      <h2 class="h2">Files</h2>
      <ul style="margin-top:20px;columns:2;list-style:none;padding:0;line-height:2">{dl}</ul>
    </section>
  </div>
</main>
{footer(r)}'''
    write("brand.html", head(r, "Brand", "Levion Resources logo, colours and typography.", "page-brand", noindex=True) + body)

if __name__ == "__main__":
    page_brand()
