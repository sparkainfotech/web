"""Generates the GitHub Pages site in the repository root. Edit content here, then run: python src/build.py"""
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
NAME = "SPARKA INFOTECH"
EMAIL = "sparkainfotech@gmail.com"
PHONES = [("+91 72768 07797", "+917276807797"), ("+91 76665 86770", "+917666586770")]
WA = "https://wa.me/918007607797?text=Hello%20SPARKA%20INFOTECH%2C%20I%20would%20like%20to%20enquire%20about%20your%20software."
HOURS = "Monday – Saturday, 9:00 AM – 6:00 PM IST"
NAV = [("index.html", "Home"), ("solutions.html", "Solutions"), ("services.html", "Services"),
       ("about.html", "About"), ("contact.html", "Contact")]

def icon(paths):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'

ICONS = {
    "bed": icon('<path d="M3 18V6M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="10.5" r="1.8"/>'),
    "bill": icon('<path d="M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6"/>'),
    "cart": icon('<path d="M3 4h2l2.5 12h11L21 8H6"/><circle cx="9" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/>'),
    "code": icon('<path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>'),
    "globe": icon('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'),
    "desk": icon('<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>'),
    "flow": icon('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.500h7.500V14"/>'),
    "pen": icon('<path d="M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3"/>'),
    "up": icon('<path d="M4 12a8 8 0 0 1 14-5l2 2M20 4v5h-5M20 12a8 8 0 0 1-14 5l-2-2M4 20v-5h5"/>'),
}

PRODUCTS = [
  dict(key="lodge", id="lodge", icon="bed", name="Lodge Management System",
       who="Lodges, hotels, guest houses and accommodation businesses",
       purpose="Bring rooms, guests, bookings and bills into one place, so daily lodge and hotel work is easier to follow.",
       benefits=["See the day's operations from one dashboard", "Keep guest details and stay history together", "Follow payments and expenses without separate notebooks"],
       platform="Planned as a desktop application, with Android support in the future.",
       features=["Room and category management", "Guest check-in and check-out", "Reservations and booking management", "Guest records and stay history", "Restaurant menu and order management", "Invoice and payment management", "Expense tracking and business reports", "Dashboard for daily operations", "Desktop application", "Android support (future)"]),
  dict(key="hotel", id="hotel", icon="bill", name="Hotel Billing Software",
       who="Hotels, restaurants, cafés and food businesses",
       purpose="Straightforward billing for busy counters: pick the items, take the payment and print the bill.",
       benefits=["Designed to keep billing at the counter quick", "Manage your menu and prices yourself", "Look up earlier invoices and review sales"],
       platform="Planned for Windows desktop. GST calculation is designed for businesses in India.",
       features=["Fast billing interface", "Menu and category management", "Item quantity and price management", "GST-inclusive pricing and automatic GST calculation", "Cash, UPI and card payment options", "Invoice generation", "A4 and thermal printer support", "Previous invoice history", "Sales reports and settings", "Windows desktop application"]),
  dict(key="grocery", id="grocery", icon="cart", name="Grocery Billing Software",
       who="Grocery shops, supermarkets and retail stores",
       purpose="Simple offline billing and product management for the daily rhythm of a grocery counter.",
       benefits=["Designed to keep billing without an internet connection", "Add items by scanning their barcode", "Keep products, prices and sales records organised"],
       platform="Planned as an offline-first Windows application. GST pricing is designed for businesses in India.",
       features=["Fast product billing", "Product and category management", "Barcode scanning", "Quantity and price management", "GST-inclusive selling prices", "Cash, UPI, card and other payment methods", "Invoice generation and printing", "Sales records and reports", "Offline-first Windows desktop application"]),
]

SERVICES = [
  ("code", "Custom Software Development", "Software designed around how your business actually works: your steps, your terms and your approvals."),
  ("globe", "Website Development", "Clear, mobile-friendly websites that explain what you do and make it easy for customers to reach you."),
  ("desk", "Desktop Application Development", "Desktop software for counters and offices, planned around everyday tasks and the equipment you use."),
  ("flow", "Business Process Automation", "Connect steps such as billing, stock and reporting so your team enters the same information less often."),
  ("pen", "UI/UX Design", "Screens that are easy to read and learn, designed so staff can find what they need."),
  ("up", "Software Modernization", "Move from ageing tools and spreadsheets to software that is easier to maintain and use."),
]
STEPS = [("Understand", "We learn how you work, where time is lost and who will use the software."),
         ("Design", "We plan the screens and data, and review them with you."),
         ("Build and test", "We build in stages and test as we go."),
         ("Deliver and support", "We set it up and help you start. Support and maintenance terms are agreed separately.")]

def head_block(eyebrow, title, text=""):
    p = f'<p class="lead">{text}</p>' if text else ""
    return f'<div class="head reveal"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{p}</div>'

def hero(eyebrow, title, text, extra=""):
    return f'''<section class="dark hero"><div class="blob a"></div><div class="blob b"></div>
<div class="wrap" style="position:relative"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1><p class="lead" style="margin-top:20px">{text}</p>{extra}</div></section>'''

def steps(cls="aquabg"):
    cards = "".join(f'<article class="card reveal"><div class="num">0{i}</div><h3>{t}</h3><p>{d}</p></article>' for i, (t, d) in enumerate(STEPS, 1))
    return f'<section class="{cls}"><div class="wrap">{head_block("How we work", "From first conversation to handover")}<div class="grid four timeline">{cards}</div></div></section>'

def cta():
    return f'''<section class="dark"><div class="blob a"></div><div class="wrap reveal" style="position:relative"><h2>Tell us how your business works.</h2>
<p class="lead">Register interest in one of our products, or discuss software built for you. We welcome enquiries from India and abroad.</p>
<div class="btns"><a class="btn aqua" href="contact.html">Send an enquiry</a><a class="btn ghost" href="{WA}" target="_blank" rel="noopener">Chat on WhatsApp</a></div></div></section>'''

def product_cards():
    cards = "".join(f'''<article class="card reveal">{ICONS[p["icon"]]}<span class="badge">In Development</span><h3>{p["name"]}</h3><p>{p["purpose"]}</p>
<a class="more" href="solutions.html#{p["id"]}">See planned features →</a><div class="btns"><a class="btn" href="contact.html?interest={p["key"]}">Register Interest</a></div></article>''' for p in PRODUCTS)
    return f'<div class="grid swipe">{cards}</div>'

def service_cards():
    return '<div class="grid rows">' + "".join(f'<article class="card reveal">{ICONS[i]}<h3>{t}</h3><p>{d}</p></article>' for i, t, d in SERVICES) + '</div>'

def art(p):
    """Abstract concept drawings. Deliberately free of numbers and real interface text."""
    r = lambda x, y, w, h, c, rx=8: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>'
    s = r(0, 0, 400, 270, "#F0EFE0", 16) + r(0, 0, 400, 38, "#304B8E", 16) + "".join(f'<circle cx="{22+i*18}" cy="19" r="5" fill="#83D7EA"/>' for i in range(3))
    if p["key"] == "lodge":
        for row in range(3):
            for col in range(4):
                c = ["#83D7EA", "#fff", "#4688BD", "#fff"][(row*3+col) % 4]
                s += r(20+col*92, 58+row*68, 80, 56, c, 10) + r(32+col*92, 90+row*68, 40, 8, "#304B8E", 4)
    elif p["key"] == "hotel":
        for row in range(3):
            for col in range(2):
                s += r(20+col*112, 58+row*68, 100, 56, "#fff") + f'<circle cx="{48+col*112}" cy="{86+row*68}" r="16" fill="{"#83D7EA" if (row+col)%2 else "#4688BD"}"/>' + r(72+col*112, 82+row*68, 36, 8, "#304B8E", 4)
        s += r(250, 56, 132, 196, "#fff", 10) + "".join(r(266, 76+i*26, 100-(i%3)*18, 9, "#4688BD", 4) for i in range(5)) + r(266, 212, 100, 26, "#304B8E", 13)
    else:
        s += r(20, 56, 150, 110, "#fff", 10) + "".join(r(40+x, 76, w, 70, "#0C1429", 1) for x, w in [(0,6),(12,3),(21,9),(37,3),(46,6),(60,12),(79,3),(89,8),(104,5)]) + r(30, 110, 130, 4, "#4688BD", 2)
        for i in range(5):
            s += r(186, 56+i*40, 196, 30, "#fff") + r(198, 67+i*40, 90-(i%2)*25, 8, "#304B8E", 4) + r(336, 67+i*40, 32, 8, "#4688BD", 4)
        s += r(20, 182, 150, 70, "#83D7EA", 10) + r(40, 206, 110, 22, "#304B8E", 11)
    return f'<div class="art"><svg viewBox="0 0 400 270" role="img" aria-label="Concept illustration for {p["name"]}">{s}</svg></div><p class="caption">Concept illustration, not a product screenshot.</p>'

def product_sections():
    out = ""
    for n, p in enumerate(PRODUCTS):
        cls = ["tint", "aquabg", "cream"][n]
        out += f'''<section id="{p["id"]}" class="product {cls}"><div class="wrap split">
<div class="reveal"><span class="badge" style="background:#304B8E;color:#fff">In Development</span><h2>{p["name"]}</h2><p class="lead">{p["purpose"]}</p>
<p><strong>For:</strong> {p["who"]}.</p>
<h3>What it is designed to help with</h3><ul class="benefits">{"".join(f"<li>{b}</li>" for b in p["benefits"])}</ul>
<h3>Planned features</h3><ul class="features">{"".join(f"<li>{f}</li>" for f in p["features"])}</ul>
<p style="margin-top:16px" class="small">{p["platform"]}</p>
<div class="btns"><a class="btn" href="contact.html?interest={p["key"]}">Register Interest</a></div></div>
<div class="visual reveal">{art(p)}<div class="shot"><strong>Screenshot placeholder</strong><br>Real screens of the {p["name"]} will be added here.</div></div></div></section>'''
    return out

def home():
    chips = "".join(f'<a class="chip" href="solutions.html#{p["id"]}">{ICONS[p["icon"]]}<span><strong>{p["name"]}</strong><span class="small">In Development</span></span></a>' for p in PRODUCTS)
    words = "".join(f"<span>{w} ✦</span>" for w in ["Custom software", "Billing", "Lodge management", "Automation", "Desktop applications", "Websites", "UI/UX design", "Modernization"])
    return f'''<section class="dark hero"><div class="blob a"></div><div class="blob b"></div><div class="wrap split" style="position:relative">
<div><span class="eyebrow">Software for small and medium businesses</span><h1>Software That Works <em>The Way Your Business Does.</em></h1>
<p class="lead" style="margin-top:20px">SPARKA INFOTECH is building its own management and billing products, and develops custom software for businesses in India and around the world.</p>
<div class="btns"><a class="btn aqua" href="solutions.html">Explore our products</a><a class="btn ghost" href="contact.html">Start a project</a></div></div>
<div class="stack">{chips}</div></div></section>
<div class="ticker" aria-hidden="true"><div>{words*4}</div></div>
<section class="cream"><div class="wrap">{head_block("Two ways to work with us", "Our own products, or software made for you")}<div class="grid two">
<article class="card reveal">{ICONS["bill"]}<h3>Ready-made software</h3><p>Products for lodges, hotels, food businesses and grocery stores. All three are currently in development, and you can register your interest today.</p><a class="more" href="solutions.html">View products →</a></article>
<article class="card reveal">{ICONS["code"]}<h3>Custom development</h3><p>When your work does not fit a standard product, we design software around your processes. Scope and pricing are discussed clearly for each project.</p><a class="more" href="services.html">View services →</a></article></div></div></section>
<section class="tint"><div class="wrap">{head_block("Our products", "Built for everyday business", "Planned features are listed for each. None of these products is on sale yet.")}{product_cards()}</div></section>
<section class="dark"><div class="wrap">{head_block("Services", "What we can build with you")}{service_cards()}</div></section>
{steps()}{cta()}'''

def solutions():
    tabs = "".join(f'<a class="btn ghost" href="#{p["id"]}">{p["name"]}</a>' for p in PRODUCTS)
    return hero("Solutions", "Three products, made for daily work.", "Each product below is <strong>In Development</strong>. The features listed are planned and may change before release.", f'<div class="tabs">{tabs}</div>') + product_sections() + cta()

def services():
    return (hero("Services", "Software, websites and design.", "Six services for businesses that want their tools to match the way they work.", '<div class="btns"><a class="btn aqua" href="contact.html?interest=custom">Discuss your requirements</a></div>')
            + f'<section class="tint"><div class="wrap">{head_block("What we do", "Our services")}{service_cards()}</div></section>' + steps("dark")
            + f'''<section class="aquabg"><div class="wrap reveal">{head_block("Pricing", "Clear terms before work begins", "Custom work is priced according to its scope. Product pricing and maintenance terms are being finalised and will be shared for each product. Ask us what is included before you decide.")}<a class="btn" href="contact.html">Ask about pricing</a></div></section>''' + cta())

def about():
    values = [("flow", "Start with the workflow", "We look at how work is done before deciding what the software should do."),
              ("pen", "Keep it understandable", "Plain language and clear screens, for people who are not technical."),
              ("bill", "Be open about status", "We say what is planned and what is available, and agree pricing and support terms clearly.")]
    cards = "".join(f'<article class="card reveal">{ICONS[i]}<h3>{t}</h3><p>{d}</p></article>' for i, t, d in values)
    return (hero("About us", "Practical software for real businesses.", "SPARKA INFOTECH focuses on software that helps small and medium businesses run their daily work more simply.")
            + f'<section class="tint"><div class="wrap">{head_block("Our approach", "What guides our work")}<div class="grid">{cards}</div></div></section>'
            + '''<section class="aquabg"><div class="wrap split"><div class="reveal"><span class="eyebrow">Founder</span><h2>Surya Anand</h2><h3>Founder &amp; CEO</h3>
<p class="lead">Surya Anand leads SPARKA INFOTECH with a focus on building practical software solutions for businesses: tools that are easy to understand and fit the way people already work.</p></div>
<div class="reveal" style="text-align:center"><div class="avatar" role="img" aria-label="Photo of Surya Anand to be added">SA</div><p class="small" style="margin-top:10px">Photo coming soon</p></div></div></section>'''
            + steps("cream") + cta())

def contact():
    options = [("lodge", PRODUCTS[0]["name"]), ("hotel", PRODUCTS[1]["name"]), ("grocery", PRODUCTS[2]["name"]), ("custom", "Custom software development"),
               ("web", "Website development"), ("other", "Something else")]
    opts = '<option value="">Please choose</option>' + "".join(f'<option data-key="{k}">{v}</option>' for k, v in options)
    def field(name, label, control):
        return f'<div><label for="{name}">{label}</label>{control}<span class="err" id="{name}-err" aria-live="polite"></span></div>'
    phones = "".join(f'<p><a href="tel:{t}">{d}</a></p>' for d, t in PHONES)
    form = f'''<form id="enquiry" action="https://formsubmit.co/{EMAIL}" method="POST" class="reveal">
<h2 style="font-size:1.6rem;margin:0">Send an enquiry</h2>
<input type="hidden" name="_subject" value="Website enquiry">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
{field("name", "Your name", '<input id="name" name="name" autocomplete="name" required maxlength="80">')}
{field("email", "Email", '<input id="email" name="email" type="email" autocomplete="email" required maxlength="120">')}
{field("phone", "Phone (optional)", '<input id="phone" name="phone" type="tel" autocomplete="tel" maxlength="24">')}
{field("interest", "I am interested in", f'<select id="interest" name="interest" required>{opts}</select>')}
{field("message", "Your requirements", '<textarea id="message" name="message" rows="5" required maxlength="2000"></textarea>')}
<div class="status" id="status" role="status"></div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><button class="btn" type="submit">Send enquiry</button><button class="btn ghost" type="button" id="send-wa">Send on WhatsApp</button></div>
<p class="small">Your details are used to respond to your enquiry. The email form is processed by FormSubmit, a third-party service. WhatsApp opens with your message filled in; you press Send there.</p></form>'''
    info = f'''<div class="reveal"><span class="eyebrow">Direct contact</span><h2>Talk to us</h2>
<div class="grid" style="grid-template-columns:1fr;margin-top:18px">
<article class="card"><h3>Call</h3>{phones}</article>
<article class="card"><h3>WhatsApp</h3><p><a href="{WA}" target="_blank" rel="noopener">+91 80076 07797</a></p></article>
<article class="card"><h3>Email</h3><p><a href="mailto:{EMAIL}" style="overflow-wrap:anywhere">{EMAIL}</a></p></article>
<article class="card"><h3>Working hours</h3><p>{HOURS}</p></article></div></div>'''
    return (hero("Contact", "Let's talk about your business.", "Register interest in a product or tell us about the software you need.")
            + f'<section class="tint"><div class="wrap split" style="align-items:start">{form}{info}</div></section>')

PAGES = {
  "index.html": (f"{NAME} | Custom Software & Business Management Solutions", "SPARKA INFOTECH develops custom software and is building lodge management, hotel billing and grocery billing products for businesses in India and abroad.", home),
  "solutions.html": (f"Lodge, Hotel & Grocery Billing Software | {NAME}", "Planned features of our Lodge Management System, Hotel Billing Software and Grocery Billing Software, all currently in development.", solutions),
  "services.html": (f"Software Development Services | {NAME}", "Custom software, websites, desktop applications, automation, UI/UX design and software modernization for small and medium businesses.", services),
  "about.html": (f"About Us | {NAME}", "About SPARKA INFOTECH and Founder & CEO Surya Anand: practical software for small and medium businesses.", about),
  "contact.html": (f"Contact Us | {NAME}", "Contact SPARKA INFOTECH by form, phone, email or WhatsApp. Monday to Saturday, 9 AM to 6 PM IST.", contact),
}

# Which stylesheet a device gets. The two queries are exact opposites.
PHONE_MQ = "screen and (max-width: 767px), screen and (max-height: 500px) and (pointer: coarse)"
DESKTOP_MQ = "screen and (min-width: 767.02px) and (min-height: 500.02px), screen and (min-width: 767.02px) and (pointer: fine), screen and (min-width: 767.02px) and (pointer: none), print"

TAB_ICONS = {
    "index.html": icon('<path d="M3 11l9-8 9 8M5 10v10h14V10"/>'),
    "solutions.html": icon('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>'),
    "services.html": ICONS["code"],
    "about.html": icon('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.500-6 8-6s8 2 8 6"/>'),
    "contact.html": icon('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
}

def layout(file, title, desc, body):
    tabbar = "".join(f'<a href="{h}"{" aria-current=page" if h == file else ""}>{TAB_ICONS[h]}<span>{t}</span></a>' for h, t in NAV)
    links = "".join(f'<li><a href="{h}"{" aria-current=page" if h == file else ""}>{t}</a></li>' for h, t in NAV)
    foot_nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    logo = f'<a class="logo" href="index.html" aria-label="{NAME} home"><img src="assets/logo.jpeg" width="1000" height="640" alt="{NAME}, Smart Management Software"></a>'
    schema = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": NAME, "email": EMAIL,
        "founder": {"@type": "Person", "name": "Surya Anand"},
        "contactPoint": [{"@type": "ContactPoint", "telephone": t, "contactType": "sales"} for _, t in PHONES]})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title.replace("&", "&amp;")}</title>
<meta name="description" content="{desc.replace("&", "&amp;")}">
<meta name="theme-color" content="#0C1429">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title.replace("&", "&amp;")}">
<meta property="og:description" content="{desc.replace("&", "&amp;")}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="assets/desktop.css" media="{DESKTOP_MQ}">
<link rel="stylesheet" href="assets/phone.css" media="{PHONE_MQ}">
<script>document.documentElement.classList.add('js')</script>
<script src="assets/main.js" defer></script>
<script type="application/ld+json">{schema}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap bar">{logo}
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{links}</ul></nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div class="cols">
<div>{logo}<p style="margin-top:14px">Software That Works The Way Your Business Does.</p></div>
<div><h2>Pages</h2><ul>{foot_nav}</ul></div>
<div><h2>Products</h2><ul>{"".join(f'<li><a href="solutions.html#{p["id"]}">{p["name"]}</a></li>' for p in PRODUCTS)}</ul></div>
<div><h2>Contact</h2><ul>{"".join(f'<li><a href="tel:{t}">{d}</a></li>' for d, t in PHONES)}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li>{HOURS}</li></ul></div>
</div><p class="copy">© 2026 {NAME}. All rights reserved.</p></div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Enquire on WhatsApp">WhatsApp us</a>
<nav class="tabbar" aria-label="Phone">{tabbar}</nav>
</body>
</html>
'''

for file, (title, desc, render) in PAGES.items():
    (SITE / file).write_text(layout(file, title, desc, render()), encoding="utf-8")
print("Built", len(PAGES), "pages")
