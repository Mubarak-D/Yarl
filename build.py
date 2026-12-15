"""Writes index, menu, visit and privacy. Run: python3 build.py"""
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
SITE = "https://mubarak-d.github.io/Yarl/"
PHONE = "074 147 4451"
TEL = "tel:+94741474451"
WA = "https://wa.me/94741474451"
INSTAGRAM = "https://www.instagram.com/yarleathouse/"
MAPS = "https://www.google.com/maps/search/?api=1&query=Yarl+Eat+House+46%2F1+Wellawatta+Station+Rd+Colombo"
V = "39"

# id: name, Tamil, line, price. Prices are samples until the owner supplies the menu.
DISHES = {
    "kottu": ("Chicken kottu", "கோழிக் கொத்து", "Roti chopped on the hot plate with chicken, carrot and green chilli.", 1200),
    "egg-roti": ("Egg roti", "முட்டை ரொட்டி", "Egg and onion fried onto the roti, with carrot and raw onion.", 350),
    "paratha": ("Paratha", "பரோட்டா", "Flaky, layered and best torn by hand. One piece.", 120),
    "crab-curry": ("Crab curry", "நண்டுக் கறி", "Whole crab in a red Jaffna gravy. Use your hands.", 1800),
    "prawns": ("Prawn curry", "இறால் கறி", "Prawns cooked down with onion and chilli.", 1600),
    "fish-curry": ("Fish curry", "மீன் கறி", "A thick fish steak in its own gravy.", 1100),
    "fried-fish": ("Fried fish", "பொரித்த மீன்", "A whole fish, scored, spiced and fried.", 1400),
    "rice-white": ("White rice and curry", "சோறும் கறியும்", "White rice, curry, sides, papadam and fried fish.", 950),
    "rice-red": ("Red rice and curry", "சிவப்பு அரிசிச் சோறு", "Red rice, curry, sides, papadam and fried fish.", 1000),
    "crab-rice": ("Crab and red rice", "நண்டுச் சோறு", "Crab over red rice, with sides.", 2400),
    "biryani": ("Chicken dum biryani", "கோழி பிரியாணி", "Rice and chicken steamed in layers, with gravy and sambol.", 1300),
}

# anchor, title, Tamil, dishes, the plate shown on the home page
GROUPS = [
    ("kottu-roti", "Kottu & roti", "கொத்து, ரொட்டி", ["kottu", "egg-roti", "paratha"], "egg-roti"),
    ("seafood", "Crab & fish", "நண்டு, மீன்", ["crab-curry", "prawns", "fish-curry", "fried-fish"], "fish-curry"),
    ("rice", "Rice & biryani", "சோறு, பிரியாணி", ["rice-white", "rice-red", "crab-rice", "biryani"], "rice-red"),
]

# dish, the big word in the hero, colour tone
HERO = [
    ("kottu", "Kottu", "amber"),
    ("crab-curry", "Crab", "leaf"),
    ("egg-roti", "Egg roti", "lime"),
    ("fried-fish", "Fish", "cream"),
    ("paratha", "Paratha", "amber"),
]

# Lucide paths (ISC)
ICONS = {
    "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
    "menu": '<path d="M3 2v7a3 3 0 0 0 6 0V2M6 2v20M21 15V2a5 5 0 0 0-5 5v6a2 2 0 0 0 2 2zm0 0v7"/>',
    "pin": '<path d="M20 10c0 5-5.54 10.19-7.4 11.8a1 1 0 0 1-1.2 0C9.54 20.19 4 15 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "bag": '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4zM3 6h18M16 10a4 4 0 0 1-8 0"/>',
    "instagram": '<rect width="20" height="20" x="2" y="2" rx="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37zM17.5 6.5h.01"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "minus": '<path d="M5 12h14"/>',
    "close": '<path d="M18 6 6 18M6 6l12 12"/>',
}


def icon(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def lkr(n):
    return f"LKR {n:,}"


def plate(dish, alt="", lazy=True):
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<span class="plate" data-plate="{dish}"><img src="img/plate-{dish}.webp" width="900" height="900" '
            f'alt="{escape(alt)}"{load}></span>')


def stepper(dish):
    name = escape(DISHES[dish][0])
    return (f'<div class="stepper"><button class="minus" type="button" aria-label="Remove one {name}" hidden>{icon("minus")}</button>'
            f'<span class="qty" aria-live="polite" hidden>0</span>'
            f'<button class="plus" type="button" aria-label="Add one {name}">{icon("plus")}</button></div>')


def dish_attrs(dish):
    name, _, _, price = DISHES[dish]
    return f'data-id="{dish}" data-name="{escape(name)}" data-price="{price}"'


def shell(page, title, desc, main):
    def tab(href, key, label):
        here = ' aria-current="page"' if page == key else ""
        return f'<a href="{href}"{here}>{label}</a>'

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#3c1518">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/anybody-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css?v={V}">
<script src="js/reveal.js?v={V}"></script>
</head>
<body class="page-{page}">
<a class="skip" href="#main">Skip to content</a>
<nav class="rail" aria-label="Main">
  <a class="rail__brand" href="index.html" {' aria-current="page"' if page == "home" else ""}><span class="rail__short">Yarl</span><span class="rail__full">Yarl Eat House</span></a>
  <div class="rail__links">
    {tab("menu.html", "menu", "Menu")}
    {tab("visit.html", "visit", "Find us")}
    <a class="rail__insta" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
  </div>
  <button class="rail__order" type="button" data-ticket-open aria-haspopup="dialog">{icon("bag")}<span data-ticket-label>Order</span></button>
</nav>
<main id="main">
{main}
</main>
<footer class="foot">
  <div class="foot__call">
    <p class="foot__ask">Hungry? Send your order on WhatsApp or call the shop.</p>
    <div class="foot__actions">
      <a class="btn btn--forest" href="{WA}" target="_blank" rel="noopener">{icon("chat")}WhatsApp</a>
      <a class="btn btn--maroon-line" href="{TEL}">{icon("phone")}{PHONE}</a>
    </div>
  </div>
  <div class="foot__grid">
    <div class="foot__brand">
      <img src="img/logo-mark.jpg" width="130" height="92" alt="Yarl Eat House logo" loading="lazy">
      <p>Jaffna food on Station Road since 1989.</p>
    </div>
    <div>
      <h2 class="foot__h">Visit</h2>
      <p>46/1 Wellawatta Station Road<br>Colombo 06</p>
      <p>Every day, 11am to 11pm</p>
      <a class="foot__dir" href="{MAPS}" target="_blank" rel="noopener">{icon("pin")}Directions</a>
    </div>
    <nav aria-label="Footer">
      <h2 class="foot__h">Pages</h2>
      <a href="index.html">Home</a><a href="menu.html">Menu</a><a href="visit.html">Find us</a><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a><a href="privacy.html">Privacy and credits</a>
    </nav>
  </div>
  <p class="foot__word" aria-hidden="true">Yarl Eat House</p>
  <p class="foot__fine">Concept made by Mubarak for Yarl Eat House. Not the official website. Photos are from the restaurant's own Instagram and Facebook. Prices are samples until the owner supplies the menu.</p>
</footer>
<div class="sheet" data-ticket-sheet hidden>
  <div class="ticket" role="dialog" aria-modal="true" aria-labelledby="ticket-title">
    <div class="ticket__top">
      <h2 id="ticket-title">Your order</h2>
      <button class="ticket__close" type="button" data-sheet-close aria-label="Close order">{icon("close")}</button>
    </div>
    <ul class="ticket__lines" data-ticket-lines></ul>
    <label for="ticket-note">Note for the kitchen (optional)</label>
    <textarea id="ticket-note" maxlength="300" rows="2" placeholder="Less chilli, pickup at 7:30"></textarea>
    <p class="ticket__total"><span>Total</span><span data-sheet-total>LKR 0</span></p>
    <a class="btn btn--red" data-sheet-send href="{WA}" target="_blank" rel="noopener">{icon("chat")}Send on WhatsApp</a>
    <p class="ticket__fine">WhatsApp opens with your order typed out. Nothing is sent until you press send there. The kitchen confirms the price and time. <a href="privacy.html">What happens to this message</a></p>
  </div>
</div>
<script src="vendor/gsap.min.js" defer></script>
<script src="vendor/ScrollTrigger.min.js" defer></script>
<script src="js/site.js?v={V}" defer></script>
</body>
</html>
"""
    (HERE / f"{'index' if page == 'home' else page}.html").write_text(html)


def home():
    plates = "".join(
        f'<div class="serve{" is-on" if i == 0 else ""}" data-serve="{d}">{plate(d, DISHES[d][0] + " served on a banana leaf", lazy=i > 0)}</div>'
        for i, (d, _, _) in enumerate(HERO))
    picks = "".join(
        f'<button type="button" data-pick="{d}" data-word="{word}" data-ta="{DISHES[d][1]}" data-line="{escape(DISHES[d][2])}" data-tone="{tone}" '
        f'aria-pressed="{"true" if i == 0 else "false"}" aria-label="Show {DISHES[d][0]}"><img src="img/plate-{d}.webp" width="900" height="900" alt=""></button>'
        for i, (d, word, tone) in enumerate(HERO))
    first, word, tone = HERO[0]

    # label, x/y on the square phone photo, x/y on the wide desktop photo (percent)
    labels = [("Dhal", 12, 36, 21, 36), ("Greens", 65, 10, 80, 39), ("Gravy", 14, 67, 17, 75),
              ("Papadam", 45, 89, 36, 84), ("Fried fish", 86, 70, 73, 79), ("Curry", 52, 47, 52, 58)]
    tags = "".join(f'<li style="--mx:{mx}%;--my:{my}%;--wx:{wx}%;--wy:{wy}%">{t}</li>' for t, mx, my, wx, wy in labels)

    bands = ""
    for anchor, title, ta, dishes, pic in GROUPS:
        low = min(DISHES[d][3] for d in dishes)
        bands += f"""
  <a class="band band--{anchor}" href="menu.html#{anchor}">
    <h3>{escape(title)}</h3>
    <p class="band__ta" lang="ta">{ta}</p>
    <p class="band__list">{", ".join(DISHES[d][0] for d in dishes)}. From {lkr(low)}.</p>
    <span class="band__go">See these dishes {icon("arrow")}</span>
    {plate(pic)}
  </a>"""

    quick = "".join(f"""
      <li class="quick dish" {dish_attrs(d)}>{plate(d)}<p>{DISHES[d][0]}<br><span>{lkr(DISHES[d][3])}</span></p>{stepper(d)}</li>"""
                    for d in ("kottu", "crab-curry", "paratha"))
    strip = "".join(f'<img src="img/{f}.webp" width="640" height="640" alt="{a}" loading="lazy">' for f, a in
                    (("ig-crab", "Crab on red rice"), ("ig-prawns", "Prawn curry on a banana leaf"), ("ig-fried-fish", "Whole fried fish"),
                     ("ig-fish", "Fish curry"), ("ig-roti", "Egg roti with onion")))

    shell("home", "Yarl Eat House, Jaffna food in Wellawatte",
          "Jaffna kottu, crab curry and rice on Station Road, Wellawatte, since 1989. Build your order and send it on WhatsApp.", f"""
<section class="hero tone-{tone}" data-hero aria-labelledby="hero-title">
  <h1 id="hero-title">Yarl Eat House<span>Jaffna food on Station Road since 1989</span></h1>
  <div class="hero__table" data-table>{plates}</div>
  <div class="hero__dish">
    <p class="hero__ta" lang="ta" data-hero-ta>{DISHES[first][1]}</p>
    <p class="hero__word" data-hero-word>{word}</p>
    <p class="hero__line" data-hero-line aria-live="polite">{DISHES[first][2]}</p>
    <a class="btn btn--ink" data-hero-go href="menu.html#dish-{first}">Order this {icon("arrow")}</a>
  </div>
  <div class="hero__picks" role="group" aria-label="Choose a dish">{picks}</div>
</section>

<section class="leaf" data-leaf aria-labelledby="leaf-title">
  <div class="leaf__frame">
    <h2 id="leaf-title">Rice and curry comes on one leaf.</h2>
    <div class="leaf__photo" data-leaf-photo>
      <picture><source media="(min-width: 900px)" srcset="img/leaf-wide.webp" width="1440" height="960"><img src="img/leaf-square.webp" width="1100" height="1100" alt="Rice and curry on a banana leaf, seen from above, with small clay bowls of sides around it" loading="lazy"></picture>
      <ul data-leaf-tags>{tags}</ul>
    </div>
    <div class="leaf__note">
      <p>White or red rice with curry, dhal, greens, gravy, papadam and fried fish. From {lkr(DISHES["rice-white"][3])}.</p>
      <a class="btn btn--amber" href="menu.html#rice">See rice and curry {icon("arrow")}</a>
    </div>
  </div>
</section>

<section class="bands" aria-label="What they cook">{bands}
</section>

<section class="text" aria-labelledby="text-title">
  <div class="text__pick">
    <h2 id="text-title">Pick here. It writes the WhatsApp message.</h2>
    <ul>{quick}
    </ul>
  </div>
  <div class="text__msg">
    <div class="chat__head"><img src="img/logo-mark.jpg" width="130" height="92" alt=""><p><strong>Yarl Eat House</strong><span>074 147 4451 on WhatsApp</span></p></div>
    <div class="chat__body">
      <p data-live-message>Hi Yarl Eat House, I'd like to order:</p>
    </div>
    <button class="btn btn--red" type="button" data-ticket-open>{icon("chat")}Check and send</button>
  </div>
</section>

<section class="insta" aria-labelledby="insta-title">
  <h2 id="insta-title"><a href="{INSTAGRAM}" target="_blank" rel="noopener">@yarleathouse</a></h2>
  <p>The photos on this site are theirs. There are more on Instagram.</p>
  <a class="insta__strip" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Open Yarl Eat House on Instagram">{strip}</a>
</section>
""")


def menu():
    sections = ""
    for anchor, title, ta, dishes, _ in GROUPS:
        items = ""
        for d in dishes:
            name, dta, line, price = DISHES[d]
            items += f"""
      <li class="dish" id="dish-{d}" {dish_attrs(d)}>
        {plate(d, name)}
        <div class="dish__text"><h3>{name}</h3><p class="dish__ta" lang="ta">{dta}</p><p>{line}</p></div>
        <div class="dish__buy"><p class="dish__price">{lkr(price)}</p>{stepper(d)}</div>
      </li>"""
        sections += f"""
  <section class="course course--{anchor}" id="{anchor}" aria-labelledby="{anchor}-h">
    <div class="course__head"><h2 id="{anchor}-h">{escape(title)}</h2><p lang="ta">{ta}</p></div>
    <ul class="dishes">{items}
    </ul>
  </section>"""
    jumps = "".join(f'<a href="#{a}">{escape(t)}</a>' for a, t, *_ in GROUPS)
    shell("menu", "Menu and order, Yarl Eat House",
          "Kottu, roti, crab, fish, rice and biryani. Tap to add, then send your order on WhatsApp.", f"""
<header class="menu-head"><h1>Menu</h1><p>Tap plus on a plate, then send the order on WhatsApp. Prices are samples for this concept.</p></header>
<nav class="jumps" aria-label="Menu sections">{jumps}</nav>{sections}
""")


def visit():
    shell("visit", "Find us, Yarl Eat House",
          "46/1 Wellawatta Station Road, Colombo 06. Open every day from 11am to 11pm.", f"""
<section class="find">
  <img class="find__photo" src="img/shopfront.webp" width="1080" height="1080" alt="The Yarl Eat House shopfront on Station Road, with its red sign above the door" fetchpriority="high">
  <div class="find__copy">
    <h1>Find us on Station Road</h1>
    <p class="find__open" data-open>Open every day, 11am to 11pm</p>
    <dl class="find__facts">
      <div><dt>Address</dt><dd>46/1 Wellawatta Station Road, Wellawatte, Colombo 06</dd></div>
      <div><dt>Hours</dt><dd>Every day, 11am to 11pm, as listed on their Instagram</dd></div>
      <div><dt>Phone</dt><dd><a href="{TEL}">{PHONE}</a></dd></div>
      <div><dt>Delivery</dt><dd>Uber Eats and PickMe Food</dd></div>
    </dl>
    <div class="find__actions">
      <a class="btn btn--amber" href="{MAPS}" target="_blank" rel="noopener">{icon("pin")}Directions</a>
      <a class="btn btn--line" href="{WA}" target="_blank" rel="noopener">{icon("chat")}WhatsApp</a>
    </div>
  </div>
</section>
<section class="sign">
  <p class="sign__big">Look for the red sign with the fork, spoon and knife.</p>
  <p>The sign says since 1989.</p>
  <a class="sign__link" href="{INSTAGRAM}" target="_blank" rel="noopener">{icon("instagram")}More photos on Instagram</a>
</section>
""")


def privacy():
    shell("privacy", "Privacy and credits, Yarl Eat House", "What this site keeps about you (nothing), and who made the photos.", f"""
<article class="prose">
  <h1>Privacy</h1>
  <p>This site keeps nothing about you.</p>
  <h2>Your order</h2>
  <p>The dishes you add stay in your own browser so the order follows you between pages. They are deleted when you close the tab. Nothing is sent to a server.</p>
  <h2>When you press send</h2>
  <p>WhatsApp opens with your order typed out. If you send it, Yarl Eat House receives the message, your WhatsApp name and your number, and uses them to prepare that order. WhatsApp handles the message under its own terms.</p>
  <h2>Deleting your data</h2>
  <p>To clear your order, remove the dishes or close the tab. To have an order chat deleted, ask the restaurant on WhatsApp or call <a href="{TEL}">{PHONE}</a>.</p>
  <h2>Cookies and tracking</h2>
  <p>None. Fonts, photos and scripts are served from this site. The Instagram, WhatsApp and map links only open when you tap them.</p>
  <h2>Prices and payment</h2>
  <p>No payment is taken here. The kitchen confirms the price, time and any delivery charge on WhatsApp. Menu items and prices shown here are samples for a concept.</p>
  <h2 id="photos">Photo and type credits</h2>
  <p>Food photos: Yarl Eat House, from <a href="{INSTAGRAM}" target="_blank" rel="noopener">their Instagram</a>. Shopfront and logo: Yarl Eat House, from their Facebook page. They belong to the restaurant.</p>
  <p>Type: Anybody, Arima and Hind Madurai, under the SIL Open Font License. Icons: Lucide, ISC License.</p>
</article>
""")


if __name__ == "__main__":
    for group in GROUPS:
        for d in (*group[3], group[4]):
            assert (HERE / f"img/plate-{d}.webp").exists(), f"no plate photo for {d}"
    home()
    menu()
    visit()
    privacy()
