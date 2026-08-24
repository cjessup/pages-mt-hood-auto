#!/usr/bin/env python3
"""Build the Page's Mt. Hood Auto static brochure."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent

PHONE = "(503) 622-3330"
TEL = "tel:+15036223330"
ADDR_LINE = "68600 E Hwy 26"
CITY = "Welches, OR 97067"
ADDR = f"{ADDR_LINE}, {CITY}"
MAPS = "https://www.google.com/maps/dir/?api=1&destination=68600+E+Hwy+26+Welches+OR+97067"
EMBED = "https://maps.google.com/maps?q=68600+E+Hwy+26+Welches+OR+97067&output=embed"
FB = "https://www.facebook.com/p/Pages-Mt-Hood-Auto-and-Tire-100063549252126/"
YT = "https://www.youtube.com/channel/UCO7UClhLNI9-gQb3_VBFm6w"
CANON = "https://kestrelintegrations.github.io/pages-mt-hood-auto/"

NAV = [
    ("index.html", "Home"),
    ("services.html", "Services"),
    ("tires.html", "Tires"),
    ("30-60-90.html", "30/60/90"),
    ("maintenance.html", "Maintenance"),
    ("roadside.html", "Roadside"),
    ("about.html", "About"),
    ("contact.html", "Contact"),
]


def nav_html(active):
    links = []
    for href, label in NAV:
        cls = ' class="is-active"' if href == active else ""
        links.append(f'        <a href="{href}"{cls}>{label}</a>')
    return "\n".join(links)


def chrome(active, extra_head=""):
    return f"""  <a class="skip-link" href="#main">Skip to content</a>
  <div class="demo-banner">Demo rebuild — not the live shop site. Form does not email the shop.</div>
  <div class="util-bar">
    <div class="wrap">
      <span>Hwy 26 · Welches, OR · independent since 2005</span>
      <span>Mon–Fri 8am–6pm · 1st &amp; 3rd Sat 9am–2pm</span>
      <a href="{TEL}">{PHONE}</a>
    </div>
  </div>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="logo" href="index.html">
        <img src="assets/logo.svg" alt="">
        <span class="logo-text">
          <strong>Page’s</strong>
          <span>Mt. Hood Auto &amp; Tire</span>
        </span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav id="site-nav" class="site-nav" aria-label="Primary">
{nav_html(active)}
      </nav>
      <a class="btn btn-call" href="{TEL}">Call {PHONE}</a>
    </div>
  </header>"""


def footer():
    return f"""  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <h3>Page’s Mt. Hood Auto and Tire</h3>
        <p>{ADDR_LINE}<br>{CITY}</p>
        <p><a href="{TEL}">{PHONE}</a></p>
        <p>Mon–Fri 8:00am–6:00pm<br>1st &amp; 3rd Saturday 9:00am–2:00pm<br>Call to confirm other days.</p>
      </div>
      <div>
        <h3>Visit</h3>
        <ul>
          <li><a href="{TEL}">Call the shop</a></li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">Directions</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="roadside.html">Roadside service</a></li>
          <li><a href="services.html">Services</a></li>
        </ul>
      </div>
      <div>
        <h3>On the corridor</h3>
        <ul>
          <li><a href="about.html">Shop tradition</a></li>
          <li><a href="tires.html">Tires</a></li>
          <li><a href="30-60-90.html">30 / 60 / 90</a></li>
          <li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li>
          <li><a href="{YT}" target="_blank" rel="noopener">YouTube</a></li>
          <li><a href="privacy.html">Privacy</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap">
      <p class="fine">Demo brochure for conversion review. © <span data-year></span> Page’s Mt. Hood Auto and Tire — facts taken from the public live site.</p>
    </div>
  </footer>
  <nav class="mobile-cta" aria-label="Phone actions">
    <a href="{TEL}">Call</a>
    <a class="secondary" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
    <a class="secondary" href="contact.html">Contact</a>
  </nav>
  <script src="js/main.js"></script>"""


def page(title, description, active, body, extra_head="", canonical=None):
    canon = canonical or CANON
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#12241c">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="assets/hero.jpg">
  <link rel="canonical" href="{canon}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&amp;family=Teko:wght@500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
{extra_head}</head>
<body>
{chrome(active)}
  <main id="main">
{body}
  </main>
{footer()}
</body>
</html>
"""


SCHEMA = f"""  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": ["AutoRepair", "TireShop"],
    "name": "Page's Mt. Hood Auto and Tire",
    "alternateName": ["Page's Mt Hood Auto", "Pages Mt. Hood Auto and Tire"],
    "description": "Independent auto repair and tire shop in Welches, Oregon, on Hwy 26 since 2005.",
    "url": "{CANON}",
    "telephone": "+15036223330",
    "image": "assets/hero.jpg",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "68600 E Hwy 26",
      "addressLocality": "Welches",
      "addressRegion": "OR",
      "postalCode": "97067",
      "addressCountry": "US"
    }},
    "geo": {{
      "@type": "GeoCoordinates",
      "latitude": 45.34648,
      "longitude": -121.95921
    }},
    "openingHoursSpecification": [
      {{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
        "opens": "08:00",
        "closes": "18:00"
      }}
    ],
    "areaServed": ["Welches", "Mt. Hood", "Highway 26"]
  }}
  </script>
"""


PAGES = {}

PAGES["index.html"] = page(
    "Page’s Mt. Hood Auto and Tire | Welches, OR",
    "Independent auto repair and tires at 68600 E Hwy 26, Welches. Call (503) 622-3330. Roadside help, 30/60/90, maintenance.",
    "index.html",
    extra_head=SCHEMA,
    canonical=CANON,
    body=f"""    <section class="hero">
      <img class="hero-bg" src="assets/hero.jpg" alt="Independent two-bay shop on a mountain highway with Mount Hood beyond the firs">
      <div class="hero-overlay"></div>
      <div class="wrap hero-copy">
        <p class="kicker">{ADDR_LINE} · Welches</p>
        <h1>Hwy 26 shop. Tap to call.</h1>
        <p>Page’s Mt. Hood Auto and Tire — independent in Welches since 2005. Locals, tourists, and roadside callers: call first.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-ghost" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          <a class="btn btn-ghost" href="contact.html">Contact</a>
        </div>
      </div>
    </section>

    <div class="wrap">
      <ul class="chips" aria-label="Quick facts">
        <li><strong>2005</strong><span>independent</span></li>
        <li><strong>Hwy 26</strong><span>Welches, OR</span></li>
        <li><strong>Mon–Fri</strong><span>8am–6pm</span></li>
        <li><strong>1st &amp; 3rd Sat</strong><span>9am–2pm</span></li>
        <li><strong><a href="{TEL}">{PHONE}</a></strong><span>tap to call</span></li>
      </ul>
    </div>

    <section class="section lava">
      <div class="wrap">
        <p class="eyebrow">Stranded on the mountain?</p>
        <h2>Roadside van. No towing required for temp fixes.</h2>
        <p>Flat tire, jump start, lockout, or gasoline delivery on Mt. Hood and the surrounding area. One call.</p>
        <div class="cta-row">
          <a class="btn btn-ghost" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-ghost" href="roadside.html">Roadside details</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">What we do</p>
          <h2>Cars and trucks. Tires through drivetrain.</h2>
          <p>Printed on the live shop pages: routine maintenance to complex repairs, courtesy inspections with every visit, and name-brand tires.</p>
        </div>
        <div class="svc-grid">
          <a class="svc" href="tires.html">
            <img src="assets/tires.jpg" alt="">
            <div>
              <h3>Tire sales &amp; service</h3>
              <p>Checks, repair, replacement. Name-brand options for cars and trucks.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="maintenance.html">
            <img src="assets/oil.jpg" alt="">
            <div>
              <h3>Preventative maintenance</h3>
              <p>Oil, brakes, fluids, battery, belts, cooling, and more.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="30-60-90.html">
            <img src="assets/hwy.jpg" alt="">
            <div>
              <h3>30 / 60 / 90 services</h3>
              <p>Mountain driving here is “severe” by factory standards.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="roadside.html">
            <img src="assets/roadside.jpg" alt="">
            <div>
              <h3>Roadside service</h3>
              <p>Fully equipped van. Temporary fixes without towing.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="services.html">
            <img src="assets/shop.jpg" alt="">
            <div>
              <h3>Repairs</h3>
              <p>Battery, brakes, engine, transmission, electrical — as printed.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="about.html">
            <img src="assets/office.jpg" alt="">
            <div>
              <h3>Shop tradition</h3>
              <p>Chris Page opened the shop in 2005. Family on the mountain.</p>
            </div>
            <span class="go">Open</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="wrap split">
        <div>
          <p class="eyebrow">The shop</p>
          <h2>Welches shop. Honest communication.</h2>
          <p>Since 2005, Page’s Mt. Hood Auto and Tire has served residents and businesses of Mt. Hood and the surrounding area from Welches. The live site’s own copy: clear explanations, no surprises, and vehicles treated as if they were their own.</p>
          <p>They work on cars and trucks. They do not provide in-depth service for RVs and diesel trucks, but they can help with routine maintenance including tire repair and replacement. Motor homes and recreational vehicles are excepted on the auto-services page.</p>
          <div class="badge-row">
            <span class="badge">Courtesy inspections</span>
            <span class="badge">Cars &amp; trucks</span>
            <span class="badge">Hwy 26</span>
            <span class="badge">Since 2005</span>
          </div>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Tap to call</a>
            <a class="btn btn-outline" href="about.html">Shop tradition</a>
          </div>
        </div>
        <img src="assets/shop.jpg" alt="Two-bay independent shop with a pickup and sedan on lifts and mountain light in the doors">
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">Find us</p>
          <h2>On Highway 26 in Welches.</h2>
          <ul class="nap">
            <li><span>Phone</span><strong><a href="{TEL}">{PHONE}</a></strong></li>
            <li><span>Address</span><strong>{ADDR_LINE}<br>{CITY}</strong></li>
            <li><span>Hours</span><strong>Mon–Fri 8am–6pm<br>1st &amp; 3rd Sat 9am–2pm</strong></li>
          </ul>
          <p class="note">Hours are the text printed in the live site footer. Call <a href="{TEL}">{PHONE}</a> to confirm before you drive up.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          </div>
        </div>
        <div class="map-wrap">
          <iframe title="Map to 68600 E Hwy 26, Welches, OR" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        </div>
      </div>
    </section>
""",
)

PAGES["services.html"] = page(
    "Auto services | Page’s Mt. Hood Auto and Tire",
    "Cars and trucks in Welches: 30/60/90, tires, preventative maintenance, roadside, brakes, battery, engine, transmission, electrical.",
    "services.html",
    canonical=CANON + "services.html",
    body=f"""    <section class="page-hero">
      <img src="assets/shop.jpg" alt="Independent shop bays with vehicles on lifts">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Auto services</p>
        <h1>All makes of car and truck — not motor homes.</h1>
        <p>Live copy: “We’re proud to service all makes and models of car and truck, with the exception of motor homes and recreational vehicles (RVs).”</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Menu</p>
          <h2>Four service desks, plus shop repairs.</h2>
          <p>The live auto-services page points to 30/60/90, tire sales &amp; service, preventative maintenance, and roadside. Homepage copy adds the repair list below.</p>
        </div>
        <div class="svc-grid">
          <a class="svc" href="30-60-90.html">
            <img src="assets/hwy.jpg" alt="">
            <div>
              <h3>30 / 60 / 90</h3>
              <p>Factory-interval inspections for mountain driving.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="tires.html">
            <img src="assets/tires.jpg" alt="">
            <div>
              <h3>Tire sales &amp; service</h3>
              <p>Name-brand options for cars and trucks.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="maintenance.html">
            <img src="assets/oil.jpg" alt="">
            <div>
              <h3>Preventative maintenance</h3>
              <p>Oil, brakes, fluids, battery, belts, cooling.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="roadside.html">
            <img src="assets/roadside.jpg" alt="">
            <div>
              <h3>Roadside service</h3>
              <p>Van on the corridor. Call <a href="{TEL}">{PHONE}</a>.</p>
            </div>
            <span class="go">Open</span>
          </a>
        </div>
      </div>
    </section>
    <section class="section alt">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Printed on the homepage</p>
          <h2>What they list as shop work.</h2>
        </div>
        <div class="service-block">
          <img src="assets/oil.jpg" alt="Oil drain under a car on a lift">
          <div>
            <h3>Routine maintenance</h3>
            <p>Oil changes, tire rotations, brake inspections, and fluid checks. Courtesy inspections with every visit. Quick-turnaround scheduling is on the live homepage.</p>
          </div>
        </div>
        <div class="service-block">
          <img src="assets/brakes.jpg" alt="Brake rotor and caliper in a small shop bay">
          <div>
            <h3>Battery, brakes, tires</h3>
            <p>Flat tire service, battery replacements, and brake repairs — listed for unplanned visits as well as scheduled work.</p>
          </div>
        </div>
        <div class="service-block">
          <img src="assets/shop.jpg" alt="Pickup and sedan on lifts in the shop">
          <div>
            <h3>Engine, transmission, electrical</h3>
            <p>Homepage copy: transmission repair, engine rebuild, and electrical system issues. They stay current with automotive technology and aim for the same care they would want for their own vehicles.</p>
          </div>
        </div>
        <p class="note">RVs and diesel trucks: the homepage says they do not provide in-depth service, but they can help with routine maintenance including tire repair and replacement.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-outline" href="contact.html">Contact</a>
        </div>
      </div>
    </section>
""",
)

PAGES["tires.html"] = page(
    "Tire sales & service | Page’s Mt. Hood Auto",
    "Name-brand tires for cars and trucks in Welches. Repair, replacement, inspections. Call (503) 622-3330.",
    "tires.html",
    canonical=CANON + "tires.html",
    body=f"""    <section class="page-hero">
      <img src="assets/tires.jpg" alt="Passenger and light-truck tires stacked in a small shop">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Tire sales &amp; service</p>
        <h1>Tires that hold on Hwy 26.</h1>
        <p>Live copy: tire quality affects stability, fuel efficiency, and safety — especially in the Mt. Hood area.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">Welches and the corridor</p>
          <h2>Sales and service for cars and trucks.</h2>
          <p>From sales to service, the live tire page says the crew is ready to help every driver in Welches and the surrounding area find the right tires for their car or truck. They print “a bevy of name-brand options.”</p>
          <p>Preventative-maintenance copy also covers tire inspections: know the recommended air, check monthly, and they can help with guidance or replacements. Under-inflated tires cost fuel.</p>
          <p>Roadside page: they specialize in flat tire repairs on Mt. Hood and the surrounding area.</p>
          <div class="badge-row" aria-label="Brands shown as logos on the live tire page">
            <span class="badge">Michelin</span>
            <span class="badge">Goodyear</span>
            <span class="badge">Bridgestone</span>
            <span class="badge">Continental</span>
            <span class="badge">Cooper</span>
            <span class="badge">Yokohama</span>
            <span class="badge">Hankook</span>
            <span class="badge">General</span>
            <span class="badge">Mastercraft</span>
            <span class="badge">Hercules</span>
          </div>
          <p class="note">Brand names above are the logos displayed on the live tire-sales page, not a price list. Call for what they have in stock.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          </div>
        </div>
        <img src="assets/tires.jpg" alt="Stacked tires and steel wheels in a mountain-town shop">
      </div>
    </section>
""",
)

PAGES["30-60-90.html"] = page(
    "30 / 60 / 90 services | Page’s Mt. Hood Auto",
    "30,000 / 60,000 / 90,000-mile inspections for mountain driving in Welches. Call (503) 622-3330.",
    "30-60-90.html",
    canonical=CANON + "30-60-90.html",
    body=f"""    <section class="page-hero">
      <img src="assets/hwy.jpg" alt="Winding two-lane mountain highway toward a snowy peak">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">30 / 60 / 90</p>
        <h1>Mountain miles count as severe.</h1>
        <p>Live copy: driving up and down mountain roads around Welches puts extra stress on brakes. Inspections may be due sooner.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Factory intervals</p>
          <h2>30k, 60k, and 90k — plus severe-duty reality.</h2>
          <p>A properly maintained vehicle is more dependable, safer, and longer lasting. Most manufacturers recommend a thorough inspection at those mile marks. If you live in the Mt. Hood area or visit regularly, a typical day of driving here is “severe” by factory standards.</p>
        </div>
        <div class="mile-grid">
          <div class="mile"><strong>30k</strong><span>inspection</span></div>
          <div class="mile"><strong>60k</strong><span>inspection</span></div>
          <div class="mile"><strong>90k</strong><span>inspection</span></div>
        </div>
      </div>
    </section>
    <section class="section alt">
      <div class="wrap split">
        <div>
          <p class="eyebrow">What they do</p>
          <h2>Inspect, schedule, keep a record.</h2>
          <ul class="tight-list">
            <li>Inspect and evaluate vehicle components and systems</li>
            <li>Adhere to the recommended maintenance schedule of your specific model</li>
            <li>Build a record of recommended technician services</li>
            <li>Maintain factory schedules for normal and severe driving conditions</li>
          </ul>
          <p class="eyebrow">Printed benefits</p>
          <ul class="tight-list">
            <li>Maximized fuel economy</li>
            <li>A smoother, safer ride</li>
            <li>Extended life for parts</li>
            <li>Reduced risk of breakdown</li>
            <li>Reduced likelihood of costly repairs</li>
            <li>Protected vehicle warranty</li>
            <li>Maximized resale value</li>
          </ul>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="contact.html">Contact</a>
          </div>
        </div>
        <img src="assets/hwy.jpg" alt="Wet mountain highway through firs toward Mount Hood">
      </div>
    </section>
""",
)

PAGES["maintenance.html"] = page(
    "Preventative maintenance | Page’s Mt. Hood Auto",
    "Oil, brakes, fluids, battery, tires, cooling, belts, and more in Welches. Call (503) 622-3330.",
    "maintenance.html",
    canonical=CANON + "maintenance.html",
    body=f"""    <section class="page-hero">
      <img src="assets/oil.jpg" alt="Oil change in progress under a car on a lift">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Preventative maintenance</p>
        <h1>Regular checks under the hood.</h1>
        <p>Live copy: keep the car or truck running longer, stronger, and with less expense — and keep the family safer.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <p>The Page’s Mt. Hood Auto and Tire crew lists these preventative services on the live maintenance page. A fouled spark plug or restricted fuel injector can cut fuel efficiency by as much as 30 percent — their example for why small items matter.</p>
        <div class="service-block" id="oil">
          <img src="assets/oil.jpg" alt="">
          <div>
            <h3>Oil change</h3>
            <p>Check oil with a cold engine on level ground. Inspect and change the oil filter. At every other oil change they check the air filtration system. Their rule of thumb: oil and filter every 3,000 miles — confirm against your owner’s manual.</p>
          </div>
        </div>
        <div class="service-block">
          <img src="assets/brakes.jpg" alt="">
          <div>
            <h3>Brake system service</h3>
            <p>Don’t wait for grinding. They flush brake fluid and remove air from the system. Moisture in fluid increases wear on pads and shoes. Goal: stopping power, smoother operation, less corrosion on hydraulic parts.</p>
          </div>
        </div>
        <div class="service-block">
          <img src="assets/tires.jpg" alt="">
          <div>
            <h3>Tire inspections</h3>
            <p>Know the recommended air and check monthly. Cheapest preventative maintenance. They can help with guidance or replacements.</p>
          </div>
        </div>
        <div class="service-block">
          <img src="assets/shop.jpg" alt="">
          <div>
            <h3>Battery, fluids, belts, cooling</h3>
            <p>Battery cables and posts cleaned as needed; fluid checked. Transmission flush (auto and manual). Transfer case on 4WD. Cooling-system flush with hose/clamp inspection and a new vented radiator cap. Power-steering flush. Drive belts and hoses. Front and rear differential. AC service by a trained professional. Suspension chassis lubrication. Windshield wiper checks.</p>
          </div>
        </div>
        <p class="note">This list is the live preventative-maintenance page, condensed. No prices were printed. Call <a href="{TEL}">{PHONE}</a> to ask about your vehicle.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-outline" href="30-60-90.html">30 / 60 / 90</a>
        </div>
      </div>
    </section>
""",
)

PAGES["roadside.html"] = page(
    "Roadside service | Page’s Mt. Hood Auto",
    "Flat tire, jump start, lockout, gasoline delivery on Mt. Hood. Call (503) 622-3330. Temporary fixes without towing.",
    "roadside.html",
    canonical=CANON + "roadside.html",
    body=f"""    <section class="page-hero">
      <img src="assets/roadside.jpg" alt="White service van on the shoulder of a mountain highway in the firs">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Roadside</p>
        <h1>Need help on the mountain? Call.</h1>
        <p>Emergency roadside assistance on Mt. Hood and the surrounding area. Fully equipped service van.</p>
      </div>
    </section>
    <section class="section lava">
      <div class="wrap">
        <p class="eyebrow">One number</p>
        <h2><a href="{TEL}" style="color:#fff;text-decoration:underline">{PHONE}</a></h2>
        <p>Tap to call from the shoulder. If they don’t pick up, the contact page says leave a message — they will get back to you.</p>
        <div class="cta-row">
          <a class="btn btn-ghost" href="{TEL}">Call now</a>
          <a class="btn btn-ghost" href="{MAPS}" target="_blank" rel="noopener">Directions to the shop</a>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">What they print</p>
          <h2>Temp fixes. No towing required for these jobs.</h2>
          <ul class="tight-list">
            <li>Flat tire repairs</li>
            <li>Jump starts</li>
            <li>Lockout service</li>
            <li>Gasoline delivery</li>
            <li>Quick, simple, temporary fixes without the need for towing</li>
          </ul>
          <p>That is the live roadside-service page, in full. They do not print a coverage-radius map or a fee table. Call and tell them where you are.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="contact.html">Contact</a>
          </div>
        </div>
        <img src="assets/roadside.jpg" alt="Service van parked on a wet two-lane Cascades highway">
      </div>
    </section>
""",
)

PAGES["about.html"] = page(
    "Shop tradition | Page’s Mt. Hood Auto",
    "Chris Page opened Page’s Auto and Tire in Welches in 2005. Family, UTI, music, restorations — as printed on the live site.",
    "about.html",
    canonical=CANON + "about.html",
    body=f"""    <section class="page-hero">
      <img src="assets/office.jpg" alt="Wood-paneled shop office with a record player and vinyl on the wall">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Shop tradition</p>
        <h1>Chris Page. Welches. 2005.</h1>
        <p>Copy below is from the live shop-tradition page. No extra bio facts added.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">The mechanic</p>
          <h2>Cars, the mountain, and a shop of his own.</h2>
          <p>Chris Page attended Maupin and Welches Elementary schools and graduated from Sandy Union High School. He studied at UTI in Arizona and earned an associate’s degree in automotive and diesel repair. After nearly 17 years at various auto and tire shops, he opened Page’s Auto and Tire in 2005.</p>
          <p>Visitors are often greeted by records from Chris’s collection. 1960s–80s rock-and-roll vinyl covers the walls in the main office. Music is still a big part of the mechanic’s life.</p>
          <p>Jim and Teresa Page, Chris’s parents, are part of the story the shop tells. Jim taught in Sandy and was scoutmaster of the troop where Chris earned Eagle Scout. Teresa was the secretary at Welches while Chris was in school.</p>
          <p>In 1989 Chris married his high school sweetheart, Lisa. They raised two children, James and Jennifer. Both kids love to help in the shop. Lisa has lived on the mountain since she was 3 and has been a private music teacher for 20 years — vocals, flute, and piano.</p>
          <p>In spare time Chris restores antique cars. The shop-tradition page says he recently finished his 1953 Ford F-350 and is working on a 1969 Dodge Charger and his father’s 1966 Ford Fairlane. He has raced figure eight at Portland Speedway, races in St. Helens, and has competed in dirt track at Sunset Speedway in Banks and tracks in Madras.</p>
          <p>The live line: Page’s Mt. Hood Auto and Tire is a combination of everything Chris holds dear — cars, music, and service.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="contact.html">Come by</a>
          </div>
        </div>
        <img src="assets/office.jpg" alt="Shop office with vinyl albums, a record player, and fir trees outside the window">
      </div>
    </section>
    <section class="section alt">
      <div class="wrap">
        <p class="eyebrow">Reviews</p>
        <h2>We did not invent testimonials.</h2>
        <p>The live testimonials page says customer opinion is paramount and that they feel privileged to have thousands of positive reviews on Google and SureCritic.com from residents and visitors. The “sample of satisfied clients” on that page is not printed as readable review text in the HTML we fetched. This demo does not quote or fabricate reviews.</p>
      </div>
    </section>
""",
)

PAGES["contact.html"] = page(
    "Contact | Page’s Mt. Hood Auto and Tire",
    "Call (503) 622-3330, get directions to 68600 E Hwy 26, Welches, OR 97067, or send a demo request.",
    "contact.html",
    canonical=CANON + "contact.html",
    body=f"""    <section class="page-hero">
      <img src="assets/hero.jpg" alt="Mountain-highway shop with Mount Hood behind the bays">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Call, map, or write</p>
        <h1>On Highway 26. Leave a message if we miss you.</h1>
        <p>Live contact copy: if they don’t pick up, leave a message — they will get back to you.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">Shop</p>
          <h2>Page’s Mt. Hood Auto and Tire</h2>
          <ul class="nap">
            <li><span>Phone</span><strong><a href="{TEL}">{PHONE}</a></strong></li>
            <li><span>Address</span><strong>{ADDR_LINE}<br>{CITY}</strong></li>
            <li><span>Hours</span><strong>Mon–Fri 8am–6pm<br>1st &amp; 3rd Sat 9am–2pm</strong></li>
            <li><span>Email</span><strong>Not printed on the live site</strong></li>
          </ul>
          <p class="note">Hours are footer text from the live pages we fetched. Call to confirm before a long drive.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          </div>
          <div class="map-wrap" style="margin-top:1rem">
            <iframe title="Map to 68600 E Hwy 26" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
          </div>
        </div>
        <div>
          <p class="eyebrow">Request</p>
          <h2>Tell us what you need.</h2>
          <p class="form-note">This demo stores the request in your browser only. It does not email the shop. Call <a href="{TEL}">{PHONE}</a> to actually schedule.</p>
          <div class="form-success" hidden>
            <h3>Got it, <span data-thanks-name>there</span>.</h3>
            <p>This is a demo — nothing was sent. Call <a href="{TEL}">{PHONE}</a> to reach the real shop.</p>
            <pre data-recap></pre>
          </div>
          <form class="lead-form" novalidate>
            <div class="field">
              <label for="name">Name</label>
              <input id="name" name="name" required autocomplete="name">
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="phone">Phone</label>
              <input id="phone" name="phone" type="tel" required autocomplete="tel" inputmode="tel">
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="email">Email</label>
              <input id="email" name="email" type="email" required autocomplete="email">
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="service">Service</label>
              <select id="service" name="service" required>
                <option value="">Choose one</option>
                <option>Roadside (flat / jump / lockout / gas)</option>
                <option>Tires</option>
                <option>Oil / preventative maintenance</option>
                <option>30 / 60 / 90</option>
                <option>Brakes</option>
                <option>Battery</option>
                <option>Engine / transmission / electrical</option>
                <option>Other / not sure</option>
              </select>
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="vehicle">Vehicle (year, make, model)</label>
              <input id="vehicle" name="vehicle" required>
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="message">What’s going on?</label>
              <textarea id="message" name="message" required></textarea>
              <span class="field-error"></span>
            </div>
            <button class="btn btn-primary" type="submit">Send request (demo)</button>
          </form>
        </div>
      </div>
    </section>
""",
)

PAGES["privacy.html"] = page(
    "Privacy | Page’s Mt. Hood Auto demo",
    "Demo site privacy: the form does not email the shop.",
    "contact.html",
    canonical=CANON + "privacy.html",
    body=f"""    <section class="section">
      <div class="wrap" style="max-width:40rem">
        <p class="eyebrow">Demo</p>
        <h1>Privacy</h1>
        <p>This is a static demo brochure. The contact form does not transmit data to Page’s Mt. Hood Auto and Tire or to any server. Submitted fields stay in this browser’s localStorage under a demo key so you can confirm the form works.</p>
        <p>The real shop’s public phone is <a href="{TEL}">{PHONE}</a>. No public email address was printed on the live site we read. Do not send real customer data through this demo.</p>
        <p><a href="index.html">Back home</a></p>
      </div>
    </section>
""",
)

PAGES["404.html"] = page(
    "Page not found | Page’s Mt. Hood Auto",
    "That page is not in this demo. Call (503) 622-3330.",
    "index.html",
    canonical=CANON + "404.html",
    body=f"""    <section class="error-page">
      <div class="wrap">
        <p class="eyebrow">404</p>
        <h1>That page isn’t in this demo.</h1>
        <p>Try home, roadside, or call the shop.</p>
        <div class="cta-row" style="justify-content:center">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-outline" href="index.html">Home</a>
          <a class="btn btn-outline" href="contact.html">Contact</a>
        </div>
      </div>
    </section>
""",
)


def write_support():
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://kestrelintegrations.github.io/pages-mt-hood-auto/sitemap.xml\n",
        encoding="utf-8",
    )
    locs = [
        "",
        "services.html",
        "tires.html",
        "30-60-90.html",
        "maintenance.html",
        "roadside.html",
        "about.html",
        "contact.html",
        "privacy.html",
    ]
    urls = []
    for loc in locs:
        urls.append(
            f"  <url>\n    <loc>{CANON}{loc}</loc>\n    <lastmod>2026-08-24</lastmod>\n  </url>"
        )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )


def main():
    for name, html in PAGES.items():
        (ROOT / name).write_text(html, encoding="utf-8")
        print("wrote", name)
    write_support()
    print("wrote .nojekyll robots.txt sitemap.xml")


if __name__ == "__main__":
    main()
