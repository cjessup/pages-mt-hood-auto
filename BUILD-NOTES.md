# Build notes - Page's Mt. Hood Auto and Tire (Welches) demo

- **Pages:** https://cjessup.github.io/pages-mt-hood-auto/
- **Repo:** https://github.com/cjessup/pages-mt-hood-auto
- **Folder:** D:\GrokBot-SiteBuilder\pages-mt-hood-auto
- **Grok CLI (exact):** `C:\Users\curti\.grok\bin\grok.exe --cwd "D:\GrokBot-SiteBuilder\pages-mt-hood-auto" -m grok-4.6 --reasoning-effort high --always-approve --output-format plain --no-alt-screen --no-plan --max-turns 80 --prompt-file "D:\GrokBot-SiteBuilder\_wsr-47-prompt.md"`
- **Pages check:** HTTP 200 at 12:23 PM PT on 2026-08-24 (`status: built`, source `main` `/`)
- **Grok run:** exit 0, 744675 ms (~12.4 min), 12:08-12:20 PM PT on 2026-08-24

Static HTML/CSS/JS rebuild. Squarespace was not migrated.

Live original: https://www.mthoodautoandtire.com/

The business was not contacted. Sheets and YouTrack were not edited.

## Facts used (confirmed on the live site)

- Name: Page's Mt. Hood Auto and Tire
- Address: 68600 E Hwy 26, Welches, OR 97067
- Phone: (503) 622-3330 - live pages print this as plain text; this demo uses `tel:+15036223330` on every phone display (73 matches)
- Independent since 2005
- Hours from live footer HTML (also an hours image exists): Monday-Friday 8am-6pm; 1st and 3rd Saturday 9am-2pm. Other days omitted; copy says call to confirm. Third-party hour tables were not used.
- Cars and trucks; not motor homes / RVs. Homepage notes they do not provide in-depth RV/diesel service but can help with routine maintenance including tire repair/replacement.
- Services from live pages: 30/60/90, tire sales and service, preventative maintenance, roadside van (flat tire, jump start, lockout, gasoline delivery, temporary fixes without towing), battery, brakes, engine / transmission / electrical, courtesy inspections
- Shop-tradition bio as printed (Chris Page, UTI, family, vinyl, restorations, racing)
- Facebook and YouTube URLs from the live site
- Tire brand names from logos on the live tire page

## Facts omitted / not invented

- Invented reviews, star ratings, prices, awards, extra staff
- Testimonials page "sample clients" (image-only; no readable review quotes in the HTML)
- ASE / Tech-Net / Be Car Care Aware as named certs (logo-only on live)
- Visa/Mastercard and oil-brand logos as payment/product claims
- "We Text" and scraped shop/client photos
- Public email (none printed -- form is localStorage / in-browser only and does not email the shop)
- Third-party hour tables (Google / SureCritic / Roadtrippers conflict)

## Issues fixed

| Live Squarespace brochure | This demo |
| --- | --- |
| Phone is plain text; no `tel:` | Every number is `tel:+15036223330` |
| Brochure / image-heavy Squarespace | Mobile-first independent shop look, compact chips (no fat white bubbles) |
| Weak conversion for corridor / tourist / roadside callers | Working Call + Directions (68600 E Hwy 26, Welches, OR) + Contact; sticky mobile bar |
| Hours mainly in a large image | Hours as readable text from the live footer, plus call-to-confirm |

## Delivered pages

index.html, services.html, tires.html, 30-60-90.html, maintenance.html, roadside.html, about.html, contact.html, privacy.html, 404.html, .nojekyll, robots.txt, sitemap.xml, css/styles.css, js/main.js, original SVG + generated assets.

## Blockers

- YouTrack WSR-47 was login-walled; ranking used as given (High, Squarespace ~10 pages, text-only phone, hours in images).
- Live hours are both an image AND footer HTML text; demo used the footer text only.
- SSH remotes fail on this machine; push used HTTPS (`https://github.com/cjessup/pages-mt-hood-auto.git`).
- Next WSR was not started.
