#!/usr/bin/env python3
"""Builds the static pages of ariop.co.uk from the content below.

Run from the repository root:  python3 tools/build_site.py
It rewrites index.html, 404.html, about/, contact/, privacy/, the five
division folders and sitemap.xml. Shared styles live in styles.css.
"""
import hashlib
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Version on the stylesheet link, so browsers fetch new styles together with new pages.
CSS_V = hashlib.sha1((ROOT / "styles.css").read_bytes()).hexdigest()[:8]
SITE = "https://ariop.co.uk"
UPDATED = "2026-11-29"
LINKEDIN = "https://www.linkedin.com/company/ariopgroup"

DIVISIONS = [
    dict(
        slug="data-ai", name="Ariop Data & AI", short="Data & AI", logo="ariop-data-ai.svg",
        menu="Intelligence and consulting", band="Services",
        line="Intelligence that drives decisions.",
        summary="Power BI dashboards, data engineering, data quality and AI for businesses and organisations of every kind.",
        email="data@ariop.co.uk",
        h1="Intelligence that <em>drives decisions.</em>",
        lead="Ariop Data & AI helps organisations turn their data into clear reporting, better decisions and practical automation, from a one-hour clinic to a longer data partnership.",
        cta=("Book a consultation", "Ariop Data & AI consultation"), cta2=("See our services", "#services"),
        panel_title="At a glance",
        panel=[("Who we help", "Businesses and organisations of any size and sector, charities included"),
               ("How we work", "Fixed-scope packages or fixed-term data partnerships"),
               ("Where", "Remote, worldwide, with a focus on the UK, US and Canada")],
        what_title="Services", what_intro="Specialist data and AI work, scoped clearly before it starts.",
        what=[("Analytics and BI", "Power BI dashboards and reports that show what is happening and why."),
              ("Data engineering", "Pipelines, SQL, data warehousing and Microsoft Fabric, built to be reliable."),
              ("Reporting automation", "Replace manual spreadsheets with reports that refresh themselves."),
              ("Data science and AI", "Forecasting, machine learning and AI-driven analytics with a clear business purpose."),
              ("Architecture and governance", "Data models, quality checks and governance that keep your numbers trustworthy."),
              ("Strategy and training", "Data strategy, roadmaps and training so your team can carry the work forward.")],
        ways_title="Ways to work with us",
        ways=[("Data Clinic", "A focused session to unblock a report, a model or a question."),
              ("Data Health Check", "A short review of your data, reporting and tools, with a prioritised plan."),
              ("Power BI Dashboard", "A dashboard designed, built and handed over."),
              ("Automated Reporting", "Your recurring reports, automated end to end."),
              ("Data Partner", "Ongoing specialist support on a fixed-term contract.")],
        ways_note="Every engagement has a scope agreed in writing before work starts. Book a call and we will talk it through.",
    ),
    dict(
        slug="labs", name="Ariop Labs", short="Labs", logo="ariop-labs.svg",
        menu="Software and innovation", band="Software",
        line="Technology that solves problems.",
        summary="SaaS products, AI-powered tools and workflow automation that save people time.",
        email="labs@ariop.co.uk",
        h1="Technology that <em>solves problems.</em>",
        lead="Ariop Labs builds software products, AI-powered tools and automations that make everyday work simpler for businesses, organisations and professionals everywhere.",
        cta=("Get updates", "Ariop Labs updates"), cta2=("What we build", "#services"),
        panel_title="At a glance",
        panel=[("Who it is for", "Businesses, organisations and professionals of every kind"),
               ("What we make", "Subscription software and AI tools"),
               ("First product", "A reporting tool, in development")],
        what_title="What we build", what_intro="Products that start from real problems we see in the work of the wider group.",
        what=[("SaaS products", "Subscription software for business and productivity tasks."),
              ("AI-powered tools", "Practical AI that handles repetitive work, safely and transparently."),
              ("Workflow automation", "Integrations that connect the tools a business already uses."),
              ("Web and mobile apps", "Simple, focused apps that do one job well."),
              ("Internal tools", "Software that powers the other Ariop divisions."),
              ("Software licensing", "Our tools, licensed for teams and organisations.")],
        ways_title="How our products come to life",
        ways=[("Spot the problem", "Many ideas start as repeat requests from Data & AI clients or Digital customers."),
              ("Build and test", "We build a focused first version and test it with early users."),
              ("Release and improve", "Products are offered on subscription and improve with feedback.")],
        ways_note="Want to hear about our first product? Email us and we will keep you updated.",
        steps=True,
    ),
    dict(
        slug="digital", name="Ariop Digital", short="Digital", logo="ariop-digital.svg",
        menu="Digital products", band="Products",
        line="Products for everyday life.",
        summary="Templates, planners, printables and digital downloads for work, home and learning.",
        email="digital@ariop.co.uk",
        h1="Products for <em>everyday life.</em>",
        lead="Ariop Digital creates well-designed templates, planners, printables and guides that help people organise their work, home and learning.",
        cta=("Get updates", "Ariop Digital updates"), cta2=("Shop the products", "#shop"),
        panel_title="At a glance",
        panel=[("Who it is for", "Individuals, professionals, small businesses and educators"),
               ("Formats", "Instant downloads in A4 and US Letter"),
               ("Where to buy", "Our Payhip shop and our Etsy shop")],
        what_title="The range", what_intro="Instant downloads, ready to use straight away.",
        what=[("Planners and journals", "Daily, weekly and goal planners to stay organised."),
              ("Excel and business templates", "Budgets, trackers and business documents that do the maths for you."),
              ("Canva templates", "Editable designs for social posts, presentations and documents."),
              ("Printable worksheets", "Learning activities for home and the classroom."),
              ("Colouring and activity books", "Printable fun for children, including original characters."),
              ("Ebooks and guides", "Practical how-to guides on productivity and business.")],
        ways_title="Custom work",
        ways=[("Bespoke templates", "Need a template made for your business? We also take custom Excel and Canva work.")],
        ways_note="Email us to discuss a custom template.",
        single_way=True,
    ),
    dict(
        slug="studios", name="Ariop Studios", short="Studios", logo="ariop-studios.svg",
        menu="Media and entertainment", band="Media",
        line="Stories that inspire.",
        summary="Animated series and films for different ages, from young children to adults, plus books and YouTube channels.",
        email="studios@ariop.co.uk",
        h1="Stories that <em>inspire.</em>",
        lead="Ariop Studios is an animation studio with several series and channels, each made for its own audience: young children, teens and adults. We tell original stories through animation, books and online video.",
        cta=("Partnerships and licensing", "Ariop Studios partnerships"), cta2=("What we create", "#services"),
        panel_title="At a glance",
        panel=[("Who it is for", "Young children, teens and adults"),
               ("First series", "Puddle Meadow, a 3D animated series for under-7s"),
               ("Coming next", "Nexus Drifters, an adventure series for teens, and Light to Keep Bible stories for adults"),
               ("Where to watch and read", "YouTube and Amazon")],
        what_title="What we create", what_intro="Several series and channels, each with its own audience. All stories and characters are original and owned by Ariop.",
        what=[("Puddle Meadow (under 7)", "Our 3D animated series for young children, with Pip and friends."),
              ("Nexus Drifters (13+)", "A blocky-style animated adventure series for teens. The Chapter One trailer is on YouTube now."),
              ("Light to Keep", "Animated Bible stories for adults, each meeting a real worry with a little light. Coming soon."),
              ("Short animated dramas", "Short stories and animated drama for online audiences, in development."),
              ("Books and publishing", "Children’s books, ebooks and colouring books."),
              ("YouTube channels", "A separate channel for each series, so every audience finds the right content.")],
        ways_title="Working with Ariop Studios",
        ways=[("Licensing and merchandise", "Bring our characters to your products."),
              ("Sponsorship", "Family-friendly brand partnerships that respect young audiences."),
              ("Education", "Resources for schools, nurseries and educators.")],
        ways_note="Email us about partnerships, licensing or education.",
    ),
    dict(
        slug="store", name="Ariop Store", short="Store", logo="ariop-store.svg",
        menu="Retail and ecommerce", band="Ecommerce",
        line="Products designed for living.",
        summary="Home organisation and lifestyle products, sold through leading online marketplaces.",
        email="store@ariop.co.uk",
        h1="Products designed <em>for living.</em>",
        lead="Ariop Store brings practical, good-looking products for the home and office to customers through leading online marketplaces, starting in the UK.",
        cta=("Get updates", "Ariop Store updates"), cta2=("What we sell", "#services"),
        panel_title="At a glance",
        panel=[("First range", "Home organisation"),
               ("Where to buy", "Amazon UK first, then our own store"),
               ("Trade", "Wholesale enquiries welcome")],
        what_title="What we sell", what_intro="A focused range that grows carefully, one well-chosen product at a time.",
        what=[("Home organisation", "Practical storage and organisers for every room."),
              ("Lifestyle products", "Everyday items chosen for quality and value."),
              ("Stationery and office", "Branded stationery and office supplies."),
              ("Own-brand products", "Products designed and sold under our own brands."),
              ("Character merchandise", "Products featuring Ariop Studios characters, in future."),
              ("Wholesale", "Supply for retailers and businesses.")],
        ways_title="Work with Ariop Store",
        ways=[("Retailers and wholesale", "Stock our products in your shop."),
              ("Suppliers", "Manufacturers and suppliers can introduce their products to us."),
              ("Customers", "Questions about an order? Email us and we will help.")],
        ways_note="Email us about wholesale, supply or an order.",
    ),
]

# Ariop Digital products on sale now (links from the Digital records, 31 Dec 2026; Christmas products taken down). Same GBP price on Payhip and Etsy.
# Pictures are the Payhip listing covers, saved in assets/img/products/ so the page makes no third-party requests.
# Leave etsy="" for a product that is not on Etsy yet: only the Payhip button shows.
PRODUCTS = [
    dict(name="2027 Goals & Budget Planner", img="goals-budget-planner-2027", kind="Printable PDF",
         line="Set goals, plan 90 days at a time and build habits and budget every month. 11 pages, A4 and US Letter.",
         price="£4.99", payhip="https://payhip.com/b/UQy19", etsy="https://ariopdigital.etsy.com/uk/listing/4645836340/2027-goals-and-budget-planner-printable"),
    dict(name="Tax Season Prep Organizer 2027", img="tax-season-prep-organizer-2027", kind="Printable PDF",
         line="Get ready for the 31 January Self Assessment deadline with key dates, an income summary and checklists. UK edition.",
         price="£5.99", payhip="https://payhip.com/b/be3wU", etsy="https://ariopdigital.etsy.com/uk/listing/4645837351/tax-return-organizer-2027-uk-self"),
    dict(name="Personal Budget Tracker 2027", img="personal-budget-tracker-2027", kind="Excel + Google Sheets",
         line="Plan every month, track every pound and watch your savings grow. 10 tabs, monthly and yearly views.",
         price="£6.99", payhip="https://payhip.com/b/vUuxV", etsy="https://ariopdigital.etsy.com/listing/4642166055"),
    dict(name="January Money Reset 2027", img="january-money-reset-2027", kind="Printable PDF",
         line="Recover from Christmas, cut what you don’t need, clear debt and start saving. 17 pages.",
         price="£3.99", payhip="https://payhip.com/b/i3sG6", etsy="https://ariopdigital.etsy.com/listing/4642144051"),
    dict(name="30-Day Money Reset", img="30-day-money-reset", kind="Printable PDF",
         line="Cut what you don’t need, clear debt and start saving. 17 pages, start any day of the year.",
         price="£4.99", payhip="https://payhip.com/b/IbMhj", etsy="https://ariopdigital.etsy.com/listing/4642143416"),
    dict(name="Small Business Finance Tracker 2027", img="small-business-finance-tracker-2027", kind="Excel + Google Sheets",
         line="Income, expenses, cash flow and VAT-ready totals on one dashboard. UK edition for sole traders and small companies.",
         price="£8.99", payhip="https://payhip.com/b/tHdbe", etsy="https://ariopdigital.etsy.com/uk/listing/4645807668/small-business-finance-tracker-2027"),
    dict(name="Freelancer & Side Hustle Income Tracker 2027", img="freelancer-income-tracker-2027", kind="Excel + Google Sheets",
         line="Track income, unpaid invoices, hours and mileage, and see your tax set-aside. Built for the 2027/28 rules.",
         price="£7.99", payhip="https://payhip.com/b/0ZFAu", etsy="https://ariopdigital.etsy.com/uk/listing/4645832781/freelancer-income-tracker-2027-side"),
    dict(name="Driver Income Planner & Mileage Tracker 2027", img="driver-income-planner-mileage-tracker-2027", kind="Excel + Google Sheets",
         line="For delivery, courier, gig and private hire drivers. Set a daily target and log hours, miles and tax year totals.",
         price="£9.99", payhip="https://payhip.com/b/RmQoN", etsy="https://ariopdigital.etsy.com/uk/listing/4646572323/driver-income-planner-mileage-tracker"),
    dict(name="Driving Instructor Income Planner 2027", img="driving-instructor-income-planner-2027", kind="Excel + Google Sheets",
         line="For self-employed instructors. Know what to earn each day and see your real pay per lesson hour.",
         price="£9.99", payhip="https://payhip.com/b/5LWA1", etsy="https://ariopdigital.etsy.com/uk/listing/4646581551/driving-instructor-income-planner-2027"),
    dict(name="UK Landlord Income Tracker 2027/28", img="uk-landlord-income-tracker-2027-28", kind="Excel + Google Sheets",
         line="Quarterly totals ready for Making Tax Digital, with SA105 boxes, joint ownership and reminders.",
         price="£8.99", payhip="https://payhip.com/b/OhmQN", etsy="https://ariopdigital.etsy.com/uk/listing/4646595563/uk-landlord-income-tracker-202728-mtd"),
    dict(name="UK Online Seller Profit Tracker 2027/28", img="uk-online-seller-profit-tracker-2027-28", kind="Excel + Google Sheets",
         line="For resellers and crafters. See profit per item, track the £1,000 and trading allowance, and check HMRC reporting.",
         price="£5.99", payhip="https://payhip.com/b/jMduZ", etsy="https://ariopdigital.etsy.com/uk/listing/4646598746/uk-online-seller-profit-tracker-hmrc"),
    dict(name="Data Analyst Job Hunt Kit 2027", img="data-analyst-job-hunt-kit-2027", kind="Excel + Google Sheets + PDF",
         line="A job tracker, SQL cheat sheet and interview checklist in one download. UK edition.",
         price="£12.99", payhip="https://payhip.com/b/XOrW0", etsy=""),
    dict(name="Puddle Meadow Winter Activity Pack", img="puddle-meadow-winter-activity-pack", kind="Printable PDF",
         line="23 pages of winter colouring scenes, mazes and puzzles for ages 3 to 7, with Pip and friends.",
         price="£3.49", payhip="https://payhip.com/b/84TOY", etsy="https://ariopdigital.etsy.com/uk/listing/4646602830/puddle-meadow-winter-activity-pack"),
]


def products_section():
    cards = []
    for p in PRODUCTS:
        name = escape(p["name"])
        etsy = (f'<a class="btn ghost" href="{p["etsy"]}" rel="noopener" aria-label="Buy {name} on Etsy">Buy on Etsy</a>'
                if p["etsy"] else "")
        cards.append(f'''        <article class="product" data-tilt>
          <a class="product-pic" href="{p["payhip"]}" rel="noopener" tabindex="-1" aria-hidden="true"><img src="/assets/img/products/{p["img"]}.jpg" alt="" width="960" height="720" loading="lazy" decoding="async"><span class="glare"></span></a>
          <div class="product-body">
            <span class="tag">{escape(p["kind"])}</span>
            <h3>{name}</h3>
            <p>{escape(p["line"])}</p>
            <p class="price">{p["price"]}</p>
            <div class="btns"><a class="btn" href="{p["payhip"]}" rel="noopener" aria-label="Buy {name} on Payhip">Buy on Payhip</a>{etsy}</div>
          </div>
        </article>''')
    cards = "\n".join(cards)
    return f'''  <section class="shop" id="shop" aria-labelledby="shop-title">
    <div class="wrap">
      <div class="head">
        <h2 id="shop-title">Shop the <em>products</em></h2>
        <p>Instant downloads in UK and US versions, ready to use in minutes. Pay securely on Payhip or Etsy, which handle checkout and delivery.</p>
      </div>
      <div class="products">
{cards}
      </div>
      <p class="shop-note">Prices in GBP.</p>
    </div>
  </section>

'''


def studios_band(current="home"):
    # Real 3D characters from Ariop Studios on every page: right under the hero (home: under the logo strip,
    # privacy: above the footer), each page with its own scene.
    return f'''  <section class="studio-band" aria-labelledby="band-title">
    <div class="wrap">
      <div>
        <p class="eyebrow">From Ariop Studios</p>
        <h2 id="band-title">Our own characters, <em>in 3D.</em></h2>
        <p>Pip, Fizz and Bobo star in Puddle Meadow, our animated series for under-7s. Every character and story is original and owned by Ariop.</p>
        <div class="btns"><a class="btn" href="/studios/">Meet Puddle Meadow</a></div>
      </div>
      <figure class="media">{clip(BAND_CLIP[current])}<figcaption>Puddle Meadow by Ariop Studios. Animation made with AI.</figcaption></figure>
    </div>
  </section>
'''


def meadow_section():
    cards = "\n".join(f'        <figure class="reel">{clip(n)}<figcaption>{escape(t)}</figcaption></figure>' for n, t in [
        ("pip-and-ducklings", "Pip and the five little ducklings"),
        ("pip-puddle", "Pip, the duckling with red rain booties"),
        ("bobo", "Bobo, the bunny who lost a booty"),
    ])
    return f'''  <section class="meadow" aria-labelledby="meadow-title">
    <div class="wrap">
      <div class="head">
        <h2 id="meadow-title">Meet <em>Puddle Meadow</em></h2>
        <p>Short scenes from our 3D series for under-7s, with Pip, Fizz, Bobo and friends. Animation made with AI.</p>
      </div>
      <div class="reels">
{cards}
      </div>
    </div>
  </section>

'''


# Nexus Drifters (teens 13+) and Light to Keep (adults) clips, cut from their finished trailer and promo by Studios (31 Dec 2026).
# Light to Keep's file is only added when SHOW_LTK is True: its promo goes public Fri 1 Jan 2027, 6 pm.
SHOW_LTK = True


def _reel(f, alt, title):
    return (f'        <figure class="reel"><video class="pic" data-clip muted loop playsinline preload="none" poster="/assets/clips/{f}.jpg" '
            f'width="960" height="540" aria-label="{escape(alt)}"><source src="/assets/clips/{f}.mp4" type="video/mp4"></video>'
            f'<figcaption>{escape(title)}</figcaption></figure>')


def _series_block(sid, title_html, intro, reels):
    return f'''  <section class="meadow" aria-labelledby="{sid}-title">
    <div class="wrap">
      <div class="head">
        <h2 id="{sid}-title">{title_html}</h2>
        <p>{intro}</p>
      </div>
      <div class="reels">
{chr(10).join(reels)}
      </div>
    </div>
  </section>

'''


def other_series_section():
    out = _series_block("nexus", "Meet <em>Nexus Drifters</em>",
        "Short scenes from the Chapter One trailer of our animated adventure series for teens 13+. Animation made with AI.",
        [_reel("nexus-drifters-trailer", "Rov and Compass, her owl, looking over the floating islands", "Rov and Compass, her owl"),
         _reel("nexus-drifters-kez", "Kez and Bolt, his robot, in the workshop", "Kez and Bolt, his robot"),
         _reel("nexus-drifters-zip", "Zip and Squeak, his round companion, at the arena", "Zip and Squeak at the arena")])
    if SHOW_LTK:
        out += _series_block("ltk", "<em>Light to Keep</em>", "Animated Bible stories for adults, each meeting a real worry with a little light. Animation made with AI.",
            [_reel("light-to-keep-promo", "A family watches the sunrise", "A real worry meets a Bible story")])
    return out


NAV_PAGES = {"home": "/", "about": "/about/", "contact": "/contact/"}


# Set to the booking page link (e.g. Google Calendar appointment schedule) to send every Data & AI call button there.
DATA_AI_BOOKING_URL = "https://calendar.app.google/hnoPTaATjh7PFX6u7"

def mailto(email, subject):
    return f"mailto:{email}?subject={escape(subject.replace(' ', '%20').replace('&', '%26'))}"


def header(current):
    def cur(key):
        return ' aria-current="page"' if current == key else ""
    items = "\n".join(
        f'          <li><a href="/{d["slug"]}/"{cur(d["slug"])}><b>{escape(d["name"])}</b><span>{escape(d["menu"])}</span></a></li>'
        for d in DIVISIONS)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="utility">
    <div class="wrap">
      <a href="/about/">Company</a>
      <a href="{LINKEDIN}" rel="noopener">LinkedIn</a>
      <a href="mailto:hello@ariop.co.uk">hello@ariop.co.uk</a>
      <a href="/contact/">Contact us</a>
    </div>
  </div>
  <div class="wrap bar">
    <a class="logo" href="/" aria-label="Ariop Group home"><img src="/assets/ariop-logo.svg" alt="" width="96" height="32"><span class="logo-group" aria-hidden="true">Group</span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <ul class="nav" id="site-nav">
      <li><a href="/"{cur("home")}>Home</a></li>
      <li><a href="/about/"{cur("about")}>About us</a></li>
      <li class="has-menu">
        <button type="button" aria-expanded="false" aria-haspopup="true">Our businesses</button>
        <ul class="menu">
{items}
        </ul>
      </li>
      <li><a href="/contact/"{cur("contact")}>Contact</a></li>
      <li><a class="cta" href="/contact/">Work with us</a></li>
    </ul>
  </div>
</header>'''


# Division pictures (AI illustrations made in Higgsfield, 9 Dec 2026) and the 3D object drawn beside each.
PICTURES = {
    "data-ai": ("An AI robot surrounded by glowing numbers", "bars"),
    "labs": ("Floating software screens: a dashboard, an automation flow, a task list and an assistant chat", "knot"),
    "digital": ("Planners, trackers and a tablet planner app", "sheets"),
    "studios": ("A duckling, a frog and a bear cub walking through a meadow at sunset", "play"),
    "store": ("Bamboo storage boxes, a desk organiser, a plant pot and a fabric basket", "parcel"),
}


# Short silent loops cut from Puddle Meadow, Ariop Studios' own 3D series (shots from Season 1, made with AI in Higgsfield).
# Saved in assets/clips/ (H.264, 960x540, no sound). Each has a .jpg still of the same name: phones and "reduce motion"
# only ever get the still; site.js plays the loop on wider screens while it is on screen.
CLIPS = {
    "friends": "Pip the duckling, Bobo the bunny and Fizz the frog splashing in a puddle",
    "pip-and-ducklings": "Pip with the five little ducklings at the pond",
    "pip-puddle": "Pip standing in a rippling puddle",
    "bobo": "Bobo the bunny sitting by the puddles with one blue booty",
    "dance": "Pip, Bobo and Fizz dancing in the meadow under an umbrella",
    "rainbow": "Pip, Bobo and Fizz under a rainbow after the rain",
    "search": "Bobo, Pip and Fizz searching the meadow, peeking behind a flower",
    "idea": "Fizz the frog hopping in with an umbrella and a clever idea",
    "ladybird": "Bobo the bunny sitting by the pond with Dot the ladybird",
    "booty-boat": "Dot the ladybird sailing across the pond in Bobo's blue booty",
    "together": "Pip, Bobo, Fizz and the five little ducklings together",
    "meadow": "Puddle Meadow after the rain: the nest, the stepping stones and a rainbow",
}

# Each page gets its own scene in the "From Ariop Studios" band.
BAND_CLIP = {"home": "dance"}


def clip(name, cls="pic"):
    return (f'<video class="{cls}" data-clip muted loop playsinline preload="none" poster="/assets/clips/puddle-meadow-{name}.jpg" '
            f'width="960" height="540" aria-label="{escape(CLIPS[name])}"><source src="/assets/clips/puddle-meadow-{name}.mp4" type="video/mp4"></video>')


def media(d, caption=False):
    if d["slug"] == "studios":
        cap = '<figcaption>Puddle Meadow by Ariop Studios. Animation made with AI.</figcaption>' if caption else ""
        return f'<figure class="media">{clip("friends")}{cap}</figure>'
    alt, obj = PICTURES[d["slug"]]
    cap = '<figcaption>Illustration made with AI.</figcaption>' if caption else ""
    return (f'<figure class="media"><img class="pic" src="/assets/img/{d["slug"]}.jpg" alt="Illustration: {escape(alt)}" '
            f'width="800" height="603" loading="lazy" decoding="async">'
            f'<div class="badge" data-fx="obj" data-obj="{obj}" aria-hidden="true"></div>{cap}</figure>')


def dark_logo(d):
    # The light look uses the plain official division logos (the -on-dark files are for dark backgrounds).
    return d["logo"]


# Width of an official division logo at a given height, from its SVG viewBox (avoids layout shift).
LOGO_RATIO = {"ariop-data-ai.svg": 862.3, "ariop-labs.svg": 625.7, "ariop-digital.svg": 762.3,
              "ariop-studios.svg": 812.7, "ariop-store.svg": 701.9}


def logo_w(d, h):
    return round(LOGO_RATIO[d["logo"]] / 110.8 * h)


def footer():
    divs = "\n".join(f'          <li><a href="/{d["slug"]}/">{escape(d["name"])}</a></li>' for d in DIVISIONS)
    mails = "\n".join(f'          <li><a href="mailto:{d["email"]}">{d["email"]}</a></li>' for d in DIVISIONS)
    return f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div class="brand">
        <div class="logo footer-logo"><img src="/assets/ariop-logo-white.svg" alt="Ariop Group" width="84" height="28"><span class="logo-group" aria-hidden="true">Group</span></div>
        <p><strong>Ariop Group Limited</strong></p>
        <p>Build. Innovate. Create. Scale.</p>
        <p class="legal-line">Registered in England and Wales. Company number 17598005.</p>
        <p>Registered office: 71-75 Shelton Street, Covent Garden, London WC2H 9JQ, United Kingdom.</p>
      </div>
      <div>
        <h2>Our businesses</h2>
        <ul>
{divs}
        </ul>
      </div>
      <div>
        <h2>Company</h2>
        <ul>
          <li><a href="/">Home</a></li>
          <li><a href="/about/">About us</a></li>
          <li><a href="/contact/">Contact</a></li>
          <li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li>
          <li><a href="/privacy/">Privacy notice</a></li>
        </ul>
      </div>
      <div>
        <h2>Get in touch</h2>
        <ul>
          <li><a href="mailto:hello@ariop.co.uk">hello@ariop.co.uk</a></li>
{mails}
        </ul>
      </div>
    </div>
    <div class="base">
      <p>&copy; <span id="yr">2026</span> Ariop Group Limited. All rights reserved.</p>
      <p><a href="/privacy/">Privacy notice</a></p>
    </div>
  </div>
</footer>
<script src="/site.js" defer></script>
<script type="module" src="/assets/fx/ariop-fx.js"></script>'''


def page(path, title, description, current, body, og_title=None, raw_title=False):
    url = SITE + path
    # Every page opens with a hero over the moving Glow background (a CSS gradient until the effects load).
    start = '  <div class="wrap">\n'
    if body.startswith(start):
        zone = '<div class="hero-zone">\n  <div class="fx-bg" aria-hidden="true"></div>\n'
        hero_end = body.index('\n    </div>', len(start)) + len('\n    </div>')
        if body.startswith('\n  </div>', hero_end):  # the hero is the only thing in its wrap
            end = hero_end + len('\n  </div>')
            body = zone + body[:end] + '\n</div>\n<!--band-->' + body[end:]
        else:  # more content shares the wrap (privacy page): close it after the hero and reopen
            body = zone + body[:hero_end] + '\n  </div>\n</div>\n  <div class="wrap">' + body[hero_end:]
    band = ""  # the Studios band shows on the home page only (Bea, 31 Dec 2026)
    body = body.replace("<!--band-->", band) if "<!--band-->" in body else body + "\n" + band
    full_title = title if (raw_title or title.startswith("Ariop Group")) else f"{title} · Ariop Group"
    html = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ariop Group">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(og_title or full_title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{SITE}/apple-touch-icon.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#FFFFFF">
<meta name="color-scheme" content="light">
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={CSS_V}">
</head>
<body>
{header(current)}

<main id="main">
{body}
</main>

{footer()}
</body>
</html>
'''
    out = ROOT / path.lstrip("/")
    if path.endswith("/"):
        out = out / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def callout(title, text, primary, secondary=None):
    sec = f'<a class="btn ghost" href="{secondary[1]}">{escape(secondary[0])}</a>' if secondary else ""
    return f'''  <section class="tight">
    <div class="wrap">
      <div class="callout">
        <div><h2>{title}</h2><p>{escape(text)}</p></div>
        <div class="btns"><a class="btn" href="{primary[1]}">{escape(primary[0])}</a>{sec}</div>
      </div>
    </div>
  </section>'''


# ---------------------------------------------------------------- Home
def build_home():
    strip = "\n".join(f'        <li><a href="/{d["slug"]}/"><img src="/assets/{d["logo"]}" alt="{escape(d["name"])}" width="{logo_w(d, 30)}" height="30"></a></li>'
                      for d in DIVISIONS)
    launches = "\n".join(f'          <li>{escape(d["name"])}</li>'
                         for d in DIVISIONS)
    features = "\n".join(f'''      <div class="feature{" flip" if i % 2 else ""}">
        {media(d)}
        <div>
          <img class="brandmark" src="/assets/{d["logo"]}" alt="{escape(d["name"])}" width="{logo_w(d, 32)}" height="32">
          <h3>{escape(d["line"])}</h3>
          <p>{escape(d["summary"])}</p>
          <div class="btns"><a class="btn" href="/{d["slug"]}/">Explore {escape(d["short"])}</a></div>
        </div>
      </div>''' for i, d in enumerate(DIVISIONS))
    body = f'''  <div class="wrap">
    <div class="hero">
      <div>
        <p class="eyebrow">Build. Innovate. Create. Scale.</p>
        <h1>Turning ideas into <em>lasting value.</em></h1>
        <p class="lead">Five specialist divisions. One shared vision. Ariop Group is a technology-led group building innovative businesses across data, software, digital products, media and commerce.</p>
        <div class="btns"><a class="btn" href="#businesses">Explore our businesses</a><a class="btn ghost" href="/contact/">Work with us</a></div>
      </div>
      <div class="hero-visual">
        <div class="hero-art" data-fx="ascent" aria-hidden="true"><img class="flat-a" src="/assets/ariop-icon.svg" alt="" width="280" height="280"></div>
        <div class="hero-card">
          <div class="hc-head"><b>Ariop Group</b><span>5 divisions</span></div>
          <ul>
{launches}
          </ul>
          <div class="hc-foot">Build. Innovate. Create. Scale.</div>
        </div>
      </div>
    </div>
  </div>

  <div class="logo-strip" aria-label="Our businesses">
    <div class="wrap">
      <p>Five businesses, one group</p>
      <ul>
{strip}
      </ul>
    </div>
  </div>

{studios_band()}
  <section aria-labelledby="proof-title">
    <div class="wrap proof">
      <div>
        <h2 id="proof-title">A technology-led group, <em>built to scale.</em></h2>
        <p>Each division is a focused brand with its own customers. Together they share one standard of quality, one set of tools and one way of working.</p>
      </div>
      <div class="tiles">
        <div class="tile"><img src="/assets/img/labs.jpg" alt="" width="800" height="603" loading="lazy" decoding="async"><b data-count="5">5</b><span>Specialist divisions under one group</span></div>
        <div class="tile"><img src="/assets/img/data-ai.jpg" alt="" width="800" height="603" loading="lazy" decoding="async"><b>Global</b><span>Customers worldwide, with a focus on the UK, the US and Canada</span></div>
        <div class="tile"><img src="/assets/img/digital.jpg" alt="" width="800" height="603" loading="lazy" decoding="async"><b>2026</b><span>Founded in England and Wales</span></div>
      </div>
    </div>
  </section>

  <section class="paper" aria-labelledby="group-title">
    <div class="wrap">
      <div class="center-head">
        <p class="eyebrow">About the group</p>
        <h2 id="group-title">Independent businesses. <em>Connected by purpose.</em></h2>
        <p>Ariop Group (pronounced AR-ee-op) is a diversified, technology-led holding and operating group registered in England and Wales.</p>
        <div class="btns"><a class="btn" href="/about/">About Ariop</a><a class="btn ghost" href="#businesses">Our businesses</a></div>
      </div>
      <div class="showcase">
        <div class="metal" data-fx="metal" aria-hidden="true"></div>
        <div class="prose">
          <p>Our divisions are built to strengthen each other. Problems we solve for Data &amp; AI clients become Digital templates and Labs software. Characters from Studios become books, printables and products.</p>
          <p>Every division shares the same brand, technology and standards, so ideas and customers move easily between them.</p>
          <p><a class="link" href="/about/">Our mission, vision and values →</a></p>
        </div>
      </div>
    </div>
  </section>

  <section id="businesses" aria-labelledby="businesses-title">
    <div class="wrap">
      <div class="center-head">
        <p class="eyebrow">Our businesses</p>
        <h2 id="businesses-title">Five divisions. <em>One shared vision.</em></h2>
      </div>
      <div class="features">
{features}
      </div>
      <p class="ai-note">Division pictures are illustrations made with AI.</p>
    </div>
  </section>

  <section class="paper" aria-labelledby="markets-title">
    <div class="wrap">
      <div class="center-head">
        <h2 id="markets-title">Built with a <em>global perspective.</em></h2>
        <p>We are based in the United Kingdom and work with customers anywhere in the world. Three markets get special focus from day one, with local currencies and working hours that suit each one.</p>
      </div>
      <div class="grid tints">
        <div class="card market"><span class="code">UK</span><h3>United Kingdom</h3><p>Our home market and registered base.</p></div>
        <div class="card market"><span class="code">US</span><h3>United States</h3><p>Services, software, digital products and media.</p></div>
        <div class="card market"><span class="code">CA</span><h3>Canada</h3><p>Services, software, digital products and media.</p></div>
      </div>
    </div>
  </section>

  <section aria-labelledby="mission-title">
    <div class="wrap">
      <div class="quote-card">
        <div class="q">
          <p class="eyebrow" id="mission-title">Our mission</p>
          <blockquote>To create accessible, intelligent and innovative solutions that improve how people work, live, learn and connect.</blockquote>
          <p class="who">Ariop Group Limited</p>
          <p><a class="link" href="/about/">Read our values →</a></p>
        </div>
        <div class="collage" aria-hidden="true">
          <img src="/assets/img/studios.jpg" alt="" width="800" height="603" loading="lazy" decoding="async">
          <img src="/assets/img/store.jpg" alt="" width="800" height="603" loading="lazy" decoding="async">
          <img src="/assets/img/data-ai.jpg" alt="" width="800" height="603" loading="lazy" decoding="async">
        </div>
      </div>
    </div>
  </section>

{cta_band()}'''
    page("/", "Ariop Group Limited · Turning ideas into lasting value",
         "Ariop Group is a technology-led group of five divisions: Data & AI, Labs, Digital, Studios and Store, building for customers worldwide, with a focus on the UK, US and Canada.",
         "home", body, og_title="Ariop Group · Turning ideas into lasting value")


def cta_band():
    return f'''  <div class="cta-band" id="contact">
    <div class="wrap">
      <div class="inner">
        <div class="float icon" aria-hidden="true"><img src="/assets/ariop-icon.svg" alt="" width="76" height="76"></div>
        <p class="eyebrow">Business enquiries, partnerships and customer support</p>
        <h2>Let’s build something <em>meaningful.</em></h2>
        <p>Email the team and we will reply as soon as we can.</p>
        <div class="btns"><a class="btn" href="mailto:hello@ariop.co.uk">Email hello@ariop.co.uk</a><a class="btn ghost" href="/contact/">All contact options</a></div>
      </div>
    </div>
  </div>'''


# ---------------------------------------------------------------- About
def build_about():
    values = [("Innovation", "Continuously exploring better solutions."),
              ("Integrity", "Operating with honesty and accountability."),
              ("Excellence", "Maintaining high standards across our businesses."),
              ("Global thinking", "Building beyond geographical boundaries."),
              ("Creativity", "Turning imagination into meaningful experiences."),
              ("Growth", "Creating sustainable, long-term value.")]
    vals = "\n".join(f'        <div class="value"><span class="n">0{i}</span><h3>{v}</h3><p>{t}</p></div>'
                     for i, (v, t) in enumerate(values, 1))
    cards = "\n".join(f'''        <a class="card" href="/{d["slug"]}/" style="text-decoration:none">
          <span class="tag">{escape(d["band"])}</span>
          <h3>{escape(d["name"])}</h3>
          <p>{escape(d["summary"])}</p>
        </a>''' for d in DIVISIONS)
    body = f'''  <div class="wrap">
    <div class="page-hero">
      <p class="eyebrow">About us</p>
      <h1>One group, built to <em>turn ideas into lasting value.</em></h1>
      <p class="lead">ARIOP Group is a diversified, technology-led business group operating across data, software, digital products, media and commerce. Through five specialist divisions, we turn ideas into innovative products, services and experiences for a global market.</p>
    </div>
  </div>

  <section class="paper" aria-labelledby="purpose-title">
    <div class="wrap">
      <div class="head"><h2 id="purpose-title">Our <em>purpose</em></h2><p>What we are here to do, and where we are heading.</p></div>
      <div class="grid two">
        <div class="card"><span class="tag">Mission</span><h3>Why we exist</h3><p>To create accessible, intelligent and innovative solutions that improve how people work, live, learn and connect.</p></div>
        <div class="card accent"><span class="tag">Vision</span><h3>Where we are going</h3><p>To become a globally recognised multi-sector group that turns ideas into valuable businesses through technology, creativity and entrepreneurship.</p></div>
      </div>
    </div>
  </section>

  <section aria-labelledby="values-title">
    <div class="wrap">
      <div class="head">
        <h2 id="values-title">Our <em>values</em></h2>
        <p>Six principles guide how every Ariop business works with customers, partners and each other.</p>
      </div>
      <div class="values">
{vals}
      </div>
    </div>
  </section>

  <section class="paper" aria-labelledby="model-title">
    <div class="wrap">
      <div class="head">
        <h2 id="model-title">How the group <em>works</em></h2>
        <p>Ariop Group Limited is one company with five divisions. Each division is a focused brand with its own customers, while the group provides shared brand, technology, finance and standards.</p>
      </div>
      <ol class="steps">
        <li><b>Shared foundations</b><span>One brand, one set of tools and one standard of quality across every division.</span></li>
        <li><b>Connected ideas</b><span>Client problems become products, and characters become books and merchandise.</span></li>
        <li><b>Built to scale</b><span>Divisions can grow into their own businesses as each one proves itself.</span></li>
      </ol>
    </div>
  </section>

  <section aria-labelledby="divs-title">
    <div class="wrap">
      <div class="head">
        <h2 id="divs-title">Our <em>businesses</em></h2>
      </div>
      <div class="grid">
{cards}
        <div class="card accent"><h3>Work with us</h3><p style="margin-bottom:16px">Enquiries, partnerships and support.</p><a class="link" style="color:#fff" href="/contact/">Contact us →</a></div>
      </div>
    </div>
  </section>

  <section class="paper" aria-labelledby="facts-title">
    <div class="wrap split">
      <div>
        <h2 id="facts-title">Company <em>information</em></h2>
        <p class="muted" style="margin-top:14px">Ariop Group Limited is a private limited company registered with Companies House.</p>
      </div>
      <table class="facts">
        <tr><th scope="row">Company name</th><td>Ariop Group Limited</td></tr>
        <tr><th scope="row">Company number</th><td>17598005</td></tr>
        <tr><th scope="row">Registered in</th><td>England and Wales</td></tr>
        <tr><th scope="row">Incorporated</th><td>24 November 2026</td></tr>
        <tr><th scope="row">Registered office</th><td>71-75 Shelton Street, Covent Garden, London WC2H 9JQ, United Kingdom</td></tr>
        <tr><th scope="row">Markets</th><td>Worldwide, with a focus on the United Kingdom, United States and Canada</td></tr>
        <tr><th scope="row">Contact</th><td><a class="link" href="mailto:hello@ariop.co.uk">hello@ariop.co.uk</a></td></tr>
      </table>
    </div>
  </section>

{callout("Let’s build something <em style='color:#fff'>together.</em>", "Tell us what you are working on and the right division will get back to you.", ("Contact us", "/contact/"), ("Explore our businesses", "/#businesses"))}'''
    body = body.replace("<em style='color:#fff'>", '<em style="color:#FFB3A3">')
    page("/about/", "About us", "Ariop Group’s mission, vision, values and how the group works.", "about", body)


# ---------------------------------------------------------------- Divisions
def build_division(d):
    panel = "\n".join(f'          <li><b>{escape(a)}</b><span>{escape(b)}</span></li>' for a, b in d["panel"])
    what = "\n".join(f'        <div class="card"><h3>{escape(a)}</h3><p>{escape(b)}</p></div>' for a, b in d["what"])
    if d.get("steps"):
        ways = '<ol class="steps">\n' + "\n".join(
            f'        <li><b>{escape(a)}</b><span>{escape(b)}</span></li>' for a, b in d["ways"]) + "\n      </ol>"
    else:
        cls = "grid two" if d.get("single_way") else "grid"
        ways = f'<div class="{cls}">\n' + "\n".join(
            f'        <div class="card"><h3>{escape(a)}</h3><p>{escape(b)}</p></div>' for a, b in d["ways"]) + "\n      </div>"
    others = [o for o in DIVISIONS if o is not d]
    other_rows = "\n".join(f'''        <a class="card" href="/{o["slug"]}/" style="text-decoration:none">
          <span class="tag">{escape(o["band"])}</span><h3>{escape(o["name"])}</h3><p>{escape(o["line"])}</p>
        </a>''' for o in others)
    cta_href = mailto(d["email"], d["cta"][1])
    body = f'''  <div class="wrap">
    <div class="div-hero">
      <div>
        <img class="brandmark" src="/assets/{dark_logo(d)}" alt="{escape(d["name"])}" width="{logo_w(d, 38)}" height="38">
        <h1>{d["h1"]}</h1>
        <p class="lead" style="margin-top:22px">{escape(d["lead"])}</p>
        <div class="btns"><a class="btn" href="{cta_href}">{escape(d["cta"][0])}</a><a class="btn ghost" href="{d["cta2"][1]}">{escape(d["cta2"][0])}</a></div>
      </div>
      <div class="hero-side">
        {media(d, caption=True)}
        <div class="panel">
          <h2>{escape(d["panel_title"])}</h2>
          <ul>
{panel}
          </ul>
        </div>
      </div>
    </div>
  </div>

{products_section() if d["slug"] == "digital" else ""}{meadow_section() + other_series_section() if d["slug"] == "studios" else ""}  <section class="paper" id="services" aria-labelledby="what-title">
    <div class="wrap">
      <div class="head">
        <h2 id="what-title">{escape(d["what_title"])}</h2>
        <p>{escape(d["what_intro"])}</p>
      </div>
      <div class="grid">
{what}
      </div>
    </div>
  </section>

  <section aria-labelledby="ways-title">
    <div class="wrap">
      <div class="head">
        <h2 id="ways-title">{escape(d["ways_title"])}</h2>
        <p>{escape(d["ways_note"])}</p>
      </div>
      {ways}
    </div>
  </section>

{callout(escape(d["cta"][0]), f'Email {d["email"]} and we will reply as soon as we can.', (d["cta"][0], cta_href), ("All contact options", "/contact/"))}

  <section aria-labelledby="group-title">
    <div class="wrap">
      <div class="head">
        <h2 id="group-title">Part of <em>Ariop Group</em></h2>
        <p>{escape(d["name"])} is one of five divisions of Ariop Group Limited, sharing one brand, one set of tools and one standard of quality.</p>
      </div>
      <div class="grid tints" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">
{other_rows}
      </div>
    </div>
  </section>'''
    page(f'/{d["slug"]}/', d["name"], f'{d["name"]}: {d["summary"]} Part of Ariop Group.', d["slug"], body,
         og_title=f'{d["name"]} · {d["line"]}')


# ---------------------------------------------------------------- Data & AI (Bea’s own copy, 29 Nov 2026; layout after stratumdatasolution.com, 18 Dec 2026)
ICONS = {
    "sheet": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 10h16M4 15h16M10 4v16"/>',
    "clock": '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    "compass": '<circle cx="12" cy="12" r="8"/><path d="M15 9l-2 5-4 1 2-5z"/>',
}


def icon(name):
    return (f'<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg></span>')


def build_data_ai(d):
    call = DATA_AI_BOOKING_URL or mailto(d["email"], "Free 20-minute call")
    services = [
        ("Analytics and BI", "Power BI dashboards and reports for finance, fundraising, sales, HR and operations."),
        ("Data engineering", "Pipelines, warehouses and Microsoft Fabric, built in SQL and documented."),
        ("Data science and AI", "Forecasting, segmentation and AI that reads, sorts and summarises your text data."),
        ("Data quality and governance", "Clean, de-duplicated data with rules that keep it that way, and UK GDPR in mind."),
        ("Strategy and training", "A clear data roadmap, and live training so your team can carry on without us."),
    ]
    pains = [
        ("problem-spreadsheets", "Your data is stuck in spreadsheets", "Numbers live in different files and systems, so every report starts with copying and pasting."),
        ("problem-reports", "Reports take days to build", "Someone rebuilds the same monthly report by hand, and it is out of date by the time it is sent."),
        ("problem-trust", "Nobody trusts the numbers", "Two reports give two different answers, so meetings are spent checking figures instead of deciding."),
        ("problem-plan", "There is no clear plan", "You know data and AI could help, but not where to start or what it should cost."),
    ]
    steps = [
        ("A free 20-minute call", "You don’t need to share any data."),
        ("A written proposal", "Setting out scope and cost, after the call."),
        ("Delivery in agreed stages", "With a short check-in each week."),
        ("Handover with documentation", "So you own and understand what we built."),
    ]
    stats = [("20", " min", "Free first call, no data needed"),
             ("Global", "", "Worldwide, with a focus on the UK, the US and Canada")]
    plans = [
        ("Data Clinic", "", "", "A focused session on one data question.",
         ["A live session on a report, a model or a question", "Practical next steps you can act on"], "Book a call"),
        ("Data Health Check", "", "", "A short review of your data, reporting and tools.",
         ["Review of your data, reports and tools", "A prioritised plan for what to fix first"], "Book a call"),
        ("Power BI Dashboard", "", "", "A dashboard designed, built and handed over.",
         ["Designed around the questions you ask", "Built in Power BI and handed over", "Documentation included"], "Book a call"),
        ("Automated Reporting", "", "", "Your recurring reports, automated end to end.",
         ["Manual spreadsheets replaced", "Reports that refresh themselves", "Handover with documentation"], "Book a call"),
    ]
    faqs = [
        ("Should I start with the free call or the Data Clinic?",
         "Start with the free 20-minute call to talk through a project. If you have one specific question, ask for a Data Clinic on the call and we will set it up."),
        ("Do I need to share any data on the first call?",
         "No. The first call is a conversation about what you want to improve and whether we are the right fit."),
        ("How are prices set?",
         "Every job has a scope agreed in writing before work starts. We go through scope, timing and cost with you on a call, and the written proposal confirms them."),
        ("Do you work with organisations outside the UK?",
         "Yes. We work remotely with organisations anywhere in the world. Our main focus is the UK, the US and Canada,."),
        ("Can you work alongside our own team?",
         "Yes. Strategy and training is one of our services, and every project ends with a handover and documentation so your team can carry the work forward."),
        ("What about larger projects?",
         "Larger work, such as a data platform, is delivered in phases you can stop after, or as a Data Partner contract. Both are discussed on a call."),
    ]

    svc = "\n".join(f'          <li><b>{escape(a)}</b><span>{escape(b)}</span></li>' for a, b in services)
    pain_alt = {
        "problem-spreadsheets": "A laptop and loose printed spreadsheets spread across a desk beside several folders",
        "problem-reports": "Tall stacks of printed reports on a desk beside a clock and a half-finished checklist",
        "problem-trust": "Two tablets side by side, one showing a rising chart and the other a falling chart, with a warning sign between them",
        "problem-plan": "A compass on a paper map with several routes leading away, surrounded by cards showing a database, a chip, a chart and a target",
    }
    pain = "\n".join(f'        <div class="card has-pic"><img class="pic" src="/assets/img/{i}.jpg" alt="{pain_alt[i]}" width="720" height="480" loading="lazy" decoding="async"><h3>{escape(t)}</h3><p>{escape(x)}</p></div>' for i, t, x in pains)
    step_pics = [
        ("step-call", "A phone showing an incoming call, with a headset, a clock and a notebook on a desk"),
        ("step-proposal", "An open purple folder with a written proposal and a checklist with the first box ticked"),
        ("step-delivery", "Three upright cards in a row, two already ticked, beside a desk calendar"),
        ("step-handover", "A purple binder and a stack of bound documents with a coral tick on the top one"),
    ]
    stp = "\n".join(f'        <li><img class="step-pic" src="/assets/img/{n}.jpg" alt="{al}" width="600" height="400" loading="lazy" decoding="async"><b>{escape(a)}</b><span>{escape(b)}</span></li>' for (a, b), (n, al) in zip(steps, step_pics))
    sts = "\n".join(f'      <div><b>' + (f'<span data-count="{n}">{n}</span>' if n.isdigit() else n) + f'{u}</b><span>{escape(t)}</span></div>' for n, u, t in stats)

    def plan(p, featured):
        name, _price, _time, desc, items, btn = p
        lis = "".join(f'<li>{escape(x)}</li>' for x in items)
        return (f'        <div class="plan{" featured" if featured else ""}">\n'
                f'          <div class="plan-head"><h3>{escape(name)}</h3></div>\n'
                f'          <div class="plan-body"><p>{escape(desc)}</p><ul class="checks">{lis}</ul></div>\n'
                f'          <a class="btn" href="{DATA_AI_BOOKING_URL or mailto(d["email"], name)}">{escape(btn)}</a>\n'
                f'        </div>')
    pls = "\n".join(plan(p, i == len(plans) - 1) for i, p in enumerate(plans))
    faq = "\n".join(f'        <details{" open" if i == 0 else ""}><summary>{escape(q)}</summary><p>{escape(a)}</p></details>'
                    for i, (q, a) in enumerate(faqs))
    others = [o for o in DIVISIONS if o is not d]
    other_rows = "\n".join(f"""        <a class="card" href="/{o["slug"]}/" style="text-decoration:none">
          <span class="tag">{escape(o["band"])}</span><h3>{escape(o["name"])}</h3><p>{escape(o["line"])}</p>
        </a>""" for o in others)

    body = f"""<div class="dai-hero">
  <img class="bg" src="/assets/img/{d["slug"]}.jpg" alt="" width="800" height="603" decoding="async">
  <div class="wrap">
    <div class="dai-hero-grid">
      <div>
        <img class="brandmark" src="/assets/ariop-data-ai-on-dark.svg" alt="{escape(d["name"])}" width="{logo_w(d, 36)}" height="36">
        <h1>Data and AI services for <em>every kind of business.</em></h1>
        <span class="rule" aria-hidden="true"></span>
        <p class="lead">We clean your data, automate your reporting and build dashboards and AI tools your team will use. Scope agreed in writing before we start.</p>
      </div>
      <div class="dai-card">
        <p class="eyebrow">Free 20-minute call</p>
        <h2>Talk through your data</h2>
        <p>Tell us what you want to improve. You don’t need to share any data, and afterwards you get a written proposal.</p>
        <a class="btn" href="{call}">Book a free call</a>
        <a class="link" href="#prices">See how we work</a>
      </div>
    </div>
  </div>
  <p class="ai-cap">Background: illustration made with AI.</p>
</div>
<!--band-->

  <section class="dai-band" aria-labelledby="stack-title">
    <div class="wrap">
      <span class="rule" aria-hidden="true"></span>
      <h2 id="stack-title">Built on the tools your team already uses.</h2>
      <p>We work in <b>Power BI</b>, <b>Microsoft Fabric</b> and <b>SQL</b>.</p>
      <p class="small">Remote, for businesses and organisations worldwide, with a focus on the UK, the US and Canada.</p>
    </div>
  </section>

  <section id="services" aria-labelledby="what-title">
    <div class="wrap dai-split">
      <div>
        <h2 id="what-title" class="dai-big">From spreadsheets to <em>clear decisions.</em></h2>
        <span class="rule" aria-hidden="true"></span>
        <div class="btns"><a class="btn" href="{call}">Book a free call</a></div>
      </div>
      <div class="prose">
        <p class="dai-intro">We work with any business or organisation, from start-ups and companies to charities, that has outgrown spreadsheets but doesn’t need a full-time data team. We work worldwide, with a focus on the UK, US and Canada.</p>
        <ul class="dai-list">
{svc}
        </ul>
      </div>
    </div>
  </section>

  <section class="dai-dark" aria-labelledby="why-title">
    <div class="wrap">
      <div class="center-head">
        <h2 id="why-title">Why your data isn’t <em>working for you</em> yet.</h2>
        <p>If any of these sound familiar, we can help.</p>
      </div>
      <div class="grid four">
{pain}
      </div>
    </div>
  </section>

  <section aria-labelledby="how-title">
    <div class="wrap">
      <div class="center-head">
        <h2 id="how-title">Four steps from first call to <em>handover.</em></h2>
        <p>Simple, clear steps, with the scope agreed before we start.</p>
      </div>
      <ol class="dai-steps">
{stp}
      </ol>
    </div>
  </section>

  <div class="dai-stats">
    <div class="wrap">
{sts}
    </div>
  </div>

  <section id="prices" aria-labelledby="start-title">
    <div class="wrap">
      <div class="center-head">
        <h2 id="start-title">Choose the support that fits your <em>next step.</em></h2>
        <p>Every job starts with a call, and the scope is agreed in writing before we start.</p>
      </div>
      <div class="dai-unsure"><p>Not sure where to start? Talk it through on a free 20-minute call.</p><a class="btn" href="{call}">Book a free call</a></div>
      <div class="plans">
{pls}
      </div>
      <p class="dai-note">Larger work, such as a data platform, is delivered in phases you can stop after, or as a Data Partner contract. Both are discussed on a call.</p>
    </div>
  </section>

  <section class="paper" aria-labelledby="faq-title">
    <div class="wrap">
      <div class="center-head">
        <p class="eyebrow">FAQ</p>
        <h2 id="faq-title">Questions people ask <em>before we start.</em></h2>
      </div>
      <div class="faq">
{faq}
      </div>
    </div>
  </section>

  <section aria-labelledby="group-title">
    <div class="wrap">
      <div class="head">
        <h2 id="group-title">Part of <em>Ariop Group</em></h2>
        <p>Ariop Data &amp; AI is one of five divisions of Ariop Group Limited, a UK technology group, sharing one brand, one set of tools and one standard of quality.</p>
      </div>
      <div class="grid tints" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">
{other_rows}
      </div>
    </div>
  </section>

  <section class="dai-cta" aria-labelledby="cta-title">
    <div class="wrap">
      <h2 id="cta-title">Let’s talk about your data.</h2>
      <p>In a free 20-minute call we’ll talk about what you want to improve and whether we are the right fit. No data needed.</p>
      <div class="btns"><a class="btn" href="{call}">Book a free call</a><a class="btn ghost" href="/contact/">All contact options</a></div>
      <p class="small">Or email <a href="mailto:data@ariop.co.uk">data@ariop.co.uk</a> and we will reply as soon as we can.</p>
    </div>
  </section>"""
    page("/data-ai/", "Ariop Data & AI | Power BI, data engineering and AI services",
         "Data and AI services for every kind of business, charities included: Power BI dashboards, data engineering, data quality and AI automation. Scope agreed before we start.",
         d["slug"], body, raw_title=True)


# ---------------------------------------------------------------- Contact
def build_contact():
    rows = [("General enquiries", "hello@ariop.co.uk")] + [(d["name"], d["email"]) for d in DIVISIONS] + [
        ("Customer support", "support@ariop.co.uk"), ("Invoices and accounts", "accounts@ariop.co.uk"),
        ("Legal and data protection", "legal@ariop.co.uk")]
    emails = "\n".join(f'        <div><span>{escape(a)}</span><a href="mailto:{b}">{b}</a></div>' for a, b in rows)
    body = f'''  <div class="wrap">
    <div class="page-hero">
      <p class="eyebrow">Contact</p>
      <h1>Let’s build something <em>meaningful.</em></h1>
      <p class="lead">For enquiries, partnerships or customer support, email the team that fits best and we will reply as soon as we can. We work with customers worldwide, with a focus on the UK, US and Canada.</p>
      <a class="mail" href="mailto:hello@ariop.co.uk">hello@ariop.co.uk</a>
    </div>
  </div>

  <section class="paper" aria-labelledby="emails-title">
    <div class="wrap">
      <div class="head">
        <h2 id="emails-title">Find the <em>right team</em></h2>
        <p>Every address reaches the Ariop team. Choosing the right one helps us reply faster.</p>
      </div>
      <div class="emails">
{emails}
      </div>
    </div>
  </section>

  <section aria-labelledby="company-title">
    <div class="wrap split">
      <div>
        <h2 id="company-title">Company <em>details</em></h2>
      </div>
      <div class="prose">
        <p><strong style="color:var(--ink)">Ariop Group Limited</strong><br>Registered in England and Wales. Company number 17598005.</p>
        <p>Registered office: 71-75 Shelton Street, Covent Garden, London WC2H 9JQ, United Kingdom. This is a postal address; we do not receive visitors.</p>
        <p>Follow us on <a class="link" href="{LINKEDIN}" rel="noopener">LinkedIn</a>.</p>
      </div>
    </div>
  </section>'''
    page("/contact/", "Contact", "Contact Ariop Group and its divisions: Data & AI, Labs, Digital, Studios and Store.", "contact", body)


# ---------------------------------------------------------------- Privacy
def build_privacy():
    body = '''  <div class="wrap">
    <div class="page-hero">
      <p class="eyebrow">Privacy notice</p>
      <h1>How we handle <em>your information</em></h1>
      <p class="lead">Last updated: 2 January 2027.</p>
    </div>
    <div class="legal" style="padding-bottom:100px">
      <h2>Who we are</h2>
      <p>Ariop Group Limited (company number 17598005, registered office 71-75 Shelton Street, Covent Garden, London WC2H 9JQ) is the data controller for personal information you send us through this website or by email. This notice covers all Ariop divisions: Data &amp; AI, Labs, Digital, Studios and Store.</p>
      <h2>What we collect</h2>
      <p>This website does not use cookies, analytics, third-party fonts or contact forms of its own. If you email us, we receive your name, email address and anything you choose to include.</p>
      <p>If you book a call, you are taken to a booking page run by Google Calendar, which asks for your name, your email address and what you would like to talk about. Google handles that information under its own privacy policy, and we use it only to arrange and hold the call. You can also email us instead.</p>
      <h2>Why we use it</h2>
      <p>To reply to your enquiry and, if you become a customer, to provide our products and services. Our lawful basis is legitimate interests or the performance of a contract.</p>
      <h2>Who we share it with</h2>
      <p>Only service providers who help us run the business (for example our email provider), and only as needed. We never sell personal information. Some providers may store data outside the UK, in which case appropriate safeguards apply.</p>
      <h2>How long we keep it</h2>
      <p>Enquiry emails for up to 2 years; customer records for as long as the law requires (normally 6 years for financial records).</p>
      <h2>Your rights</h2>
      <p>You can ask to see, correct or delete your information, or object to how we use it, by emailing <a href="mailto:legal@ariop.co.uk">legal@ariop.co.uk</a>. You can also complain to the Information Commissioner’s Office at <a href="https://ico.org.uk" rel="noopener">ico.org.uk</a>.</p>
      <h2>Hosting</h2>
      <p>This website is hosted by GitHub Pages, which may log visitors’ IP addresses for security purposes.</p>
      <h2>Changes</h2>
      <p>We will update this notice when our services change, for example when shops or sign-up forms go live, and change the date above.</p>
    </div>
  </div>'''
    page("/privacy/", "Privacy notice", "How Ariop Group Limited handles personal information.", "privacy", body)


def build_404():
    body = '''  <div class="wrap">
    <div class="page-hero" style="padding-bottom:120px">
      <p class="eyebrow">Page not found</p>
      <h1>This page <em>doesn’t exist.</em></h1>
      <p class="lead">The link may be old or mistyped.</p>
      <div class="btns"><a class="btn" href="/">Go to the homepage</a><a class="btn ghost" href="/contact/">Contact us</a></div>
    </div>
  </div>'''
    page("/404.html", "Page not found", "This page could not be found.", "", body)


def build_sitemap():
    paths = ["/", "/about/"] + [f'/{d["slug"]}/' for d in DIVISIONS] + ["/contact/", "/privacy/"]
    urls = "\n".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod></url>" for p in paths)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8")


if __name__ == "__main__":
    build_home()
    build_about()
    for d in DIVISIONS:
        if d["slug"] == "data-ai":
            build_data_ai(d)
        else:
            build_division(d)
    build_contact()
    build_privacy()
    build_404()
    build_sitemap()
    print("Built", len(DIVISIONS) + 6, "pages")
