# SISU — Brand

Always written in capitals: SISU. All headings are Ironstrike 900 italic in capitals, the closest match to the logo.

*September 2026. Reference implementation: `sisu-site/index.html` + `sisu-site/assets/sisu.css`. If this doc and the page disagree, the page wins.*

## Where SISU sits next to Grouse

One business, two brands, two websites. Ben and Josh work across both. Same building, same coaching standard, different audience. Grouse is adults getting strong for life outside the gym. SISU is young athletes (10 to 18) and the parents paying for it. The two should feel related the way two products from the same maker do: same discipline, different face.

| | Grouse | SISU |
|---|---|---|
| Who reads it | Adults, members | Parents first, athletes second |
| Idea | The route. Get strong for out there | The test sheet. Measured at the start, measured at the end |
| Ground | Light. Paper `#f4f1ea` | Dark. `#0b0b0c`, with pure white type |
| Accent | Orange, for action | Grouse orange, the thread linking the two sites. Used sparingly |
| Type | geom-graphic caps, Barlow, Space Mono | Ironstrike 900 italic caps, Helvetica Neue, Optician Sans |
| Texture | Topo lines, grain, trail | Hairline rules. Nothing else |
| Photos | Full colour | Black and white, hard contrast (also kills the Grouse orange walls in shot) |
| Corners | 3–4px | Square |

Shared on purpose: the voice rules, hairline structure, slow reveals, no decoration for its own sake. Grouse (Grouse Studio) appears on SISU pages only as the venue.

## Position

Premium youth strength and conditioning. Ben Plowman is the face of SISU. The price is high because the groups are small and every athlete is tested. The site doesn't argue for that. It shows the numbers and lets the parent decide.

Sisu (Finnish): the resolve to keep going when it's hard, without making a show of it. The brand behaves the same way. Quiet, certain, no hype.

## Voice

`Grouse_Voice.md` applies in full: hard bans, no em dashes, never invent. On top of that, for SISU:

- **Write to the parent.** They're deciding. Plain facts: ages, days, times, price, what gets measured.
- **Let numbers do the persuading.** A tested result beats any adjective. If there's no number, say less.
- **No urgency theatre.** No "spots are limited", pulsing dots, countdowns or "most popular" badges. State the cap (8 per group) once, as a fact.
- **No borrowed heroes.** No Kobe, no Mamba mentality. SISU's own athletes are the proof.
- **SISU speaks as "we".** Coach bios are first person ("I"), one per coach, with the facts and character of the Grouse bios. Ben is named elsewhere only for his own basketball coaching, his quote, and in parent reviews.
- **Children are never named in full** on public pages. First name and age at most, with parent permission.
- Words that don't fit SISU: elite, beast, grind, unleash, next level, game-changer, "your child could be next".

## Colour

Dark, graded like the photos: pure-white highlights, deep blacks, little grey in between. Chosen over a light "program sheet" version on 27 Sep 2026 because dark reads more serious.

| Token | Value | Use |
|---|---|---|
| `--bg` | `#0b0b0c` | Page ground |
| `--bg-2` | `#161617` | Hover and raised panels |
| `--fg` | `#ffffff` | Headings, and every fact a parent decides on: dates, ages, group sizes, prices, results. Buttons |
| `--text` | `#c8c8c5` | Paragraphs and quotes |
| `--mute` | `#8a8a88` | Labels, table heads, captions. Never facts |
| `--line` | `rgba(255,255,255,.14)` | Rules and dividers. Table heads get a 2px white rule |
| `--accent` / `--foil` | `#ff6633` (Grouse orange) | Accent only. See Accent below |

**Rule:** brightness follows importance. If a parent needs it to decide, it's pure white.

## Type

Three faces, each with one job. Ironstrike leads.

| Face | Job | Source |
|---|---|---|
| **Ironstrike** 900 italic, capitals | Headings, big numbers, the SISU entry, Ben's line | Adobe Fonts kit `ccu5clg` (shared with Grouse). The kit's domain list must include the GitHub Pages domain |
| **Helvetica Neue** | Body (18px / 1.6), buttons, nav | System font on Apple devices, Arial elsewhere. No files ship (desktop licence doesn't cover web use) |
| **Optician Sans** | Labels and table heads of one to three words. Anything longer, captions, review names and the © line are Helvetica in sentence case. No small label sits above a heading. Always uppercase, tracked `.08em`, 18px (its capitals are small, so 18px reads like 13px Helvetica caps) | Free, self-hosted at `assets/brand/Optician-Sans.ttf` |

**Headings are two to four words.** Ironstrike 900 gets tiring once a sentence gets long, so anything longer goes in Helvetica underneath. Libre Baskerville from the old sheet is retired. Headings don't take a full stop.

**Sizes** are four tokens in `sisu.css`, in rem so they follow the visitor's browser text size: label 18px (Optician only), small 16px (nav, buttons, table text, footer), body 18px, lead 19–22px. h3 is 24px. Use a token, never a one-off pixel size. Nothing reads smaller than 16px Helvetica or 18px Optician.

"Earned. Not given." (the tagline logo) breaks the voice rules: it's corrective negation. The file is in `assets/brand/logo-tagline.png`, but it isn't used on the site.

## Logos

In `assets/brand/`, trimmed from the full-size PNGs in the project root: `wordmark.png` (header), `logo-full.png` (footer), `logo-tagline.png`, `isotype.png` (the S) and `favicon.png`.

## Photos

Run new photos through `sisu-site/_tools/bw.py`. It sets levels from the photo's own range, lifts the shadows and pushes the highlights. Then it adds clarity (a wide unsharp mask) and fine grain. The contrast and grit come from local contrast, so midtone detail survives: black hoodies keep their folds. Output goes to `assets/img/bw/`.

## Components

- **Ledger:** results table. Ironstrike numbers, hairline rows, the best result in foil. The hero of the homepage.
- **Program table:** Program | Dates | Ages | Group | Price. Facts in white Helvetica. Stacks into blocks on phones. Each row is one link with an arrow, on phones too; Blueprint's table and the Articles list work the same way.
- **Entry:** the dictionary-style definition, with the SISU logo as the headword. Once per site, on About (moved off the homepage 15 Dec 2026).
- **Button:** snow fill, ink text, square. Secondary is a text link with an arrow. One filled button in view: the header's is an outline while the page head's own button is on screen, and fills once it's gone (`sisu.js` adds `.past`), at the same size. Table rows are links, never a button each.

## Boxes and swipe rows (15 Dec 2026, Josh: "Make both")

- **Boxes:** the options a parent chooses between sit in filled `--bg-2` boxes with a 2px top rule (orange on the booking block). Since 26 Dec 2026 that's Basketball's session types and prices only. Term 1's passes are choices in its form, each with its price; Holidays' two prices are the line above its form. Body copy, FAQs and facts never go in boxes.
- **The facts at the top give one "From" price** (Josh, 26 Dec 2026, on Term 1 listing all four there: "I don't think we needed to have all the prices listed in the small table"). The rest sit where a parent chooses. Basketball has two kinds of session, so it has a row for each.
- **Swipe rows:** reviews (`.quotes.swipe`) scroll sideways at every width on Home and Basketball, with the next one showing at the edge, two arrows for a mouse or the keyboard, and no "swipe" words. Holidays' two reviews sit side by side. The homepage photo strip (`.strip.swipe-ph`) swipes on phones. Prices and booking options never go in a swipe row, because most people don't swipe past the first card.

## Photos and the stripe (15 Dec 2026, Josh)

- Every page carries photos: a full-width shot under the page head, and a second shot or a pair further down. Josh: "no reason why images cant be on every page".
- One thick diagonal orange band per shot (`.shot`), leaning like the shopfront paint, set with `--x` so it never crosses a face. It multiplies into the print, so it shows on light areas and sinks into black. On dark photos use `.lift`. `.pair` runs one band across two photos. The stripe counts as one of the page's orange touches. The closing block's is set once in `sisu.css` (`.close.bg`), clear of the phone number at every width, so it needs no `--x`.
- The colour shot of the orange wall (Contact) is the only colour photo. It carries no stripe.
- Photos as backgrounds (`.bg`, Josh 15 Dec: "use them as backgrounds, with gradients, small/big/hero"): every page head and the closing "call" section have a photo behind them. A dark gradient keeps the text side readable; facts and ledgers over a photo sit in a `.panel`, which has no box on phones. On phones the photo sits on top and fades out before the text.
- The December 2026 shoot (assets/img/bw/*.jpg with plain names, e.g. sprint.jpg) came already edited in black and white. Those are only resized, not run through `_tools/bw.py`: bw.py turned darker skin to solid black. Each photo ships as two WebP files, `name-900.webp` and `name-1800.webp` (quality about 72), used through `srcset` and `sizes` so phones load the 900 one. Do the same for any new photo. Raw colour photos still go through bw.py.
- Parent photo consent for the December shoot: Josh confirmed 15 Dec 2026. Never name a child in alt text.

## Motion

Fade up 16px, 0.8s, once. Nothing loops, except the homepage hero background video (muted, black and white, fades in over the sprint photo once playing; reduced motion keeps the photo; Josh, 21 Dec). No count-ups, shimmer, pulse or word-by-word headline animation. `prefers-reduced-motion` turns it off.

## Basketball

*Updated 15 Dec 2026 (Josh: "the basketball pages can go live"). This replaces the 27 Sep rule that SISU pages don't sell basketball.* Ben's basketball training has its own page, `basketball.html`: holiday open court, skill training and workouts, small-group and private prices, venues and the athlete profile form (Formspree `xojgdvpp`, the old site's endpoint). It's in the nav. The homepage and holiday page link to it in one line each.

## Content decisions (confirmed 27 Sep 2026)

1. **Results:** the homepage shows the best results so far across holiday programs, not only the latest. Cells mix programs: vertical +21 / +3cm, broad +35 / +31.5cm, sprint −0.12 / −0.25s. Program pages can show their own program's numbers.
2. **Children are never named in full.** Molly White comes off the Term 4 page too.
3. **Ben's titles** use the homepage list: Founder, SISU; Co-owner, Grouse Studio; Bachelor of Exercise Science; Certified personal trainer; Head coach, Hawthorn Magic VJBL and Balwyn Blazers. About leaves the two clubs out of his list, because his paragraph and Club partners say them.
4. **Ages 10–18** everywhere.
5. **Venue line:** Grouse Studio, Hawthorn East.
6. **"The SISU Guarantee"** is dropped unless Ben wants to back it with refunds.
7. **Dated items** (Open Day, Rep Ready) are off the nav and the homepage. The pages stay up by direct link.
8. **Blueprint** moves from blue to the house style, and the Kobe section is cut. **Partners** moves to the dark theme. **Cohort** gets the shared header.
9. **Images** are rehosted in `sisu-site/assets/img/` (done).

## Site

`sisu-site/` is the GitHub Pages root. Pages: `index.html`, `term.html`, `holiday.html`, `basketball.html`, `blueprint.html`, `about.html` (includes club partners and the parent FAQ), `contact.html`, `404.html` and the articles in `blogs/resources/`. Shared: `assets/sisu.css`, `assets/sisu.js` (fade-in and every form: `<form data-endpoint>` followed by `.form-done`).

Cut on 27 Sep 2026: holiday program (next one TBC), Open Day, duplicate registration form, basketball (Ben's own). Holiday program (`holiday.html`) and basketball (`basketball.html`) came back on 15 Dec 2026. On file in `_archive/` (not published): Rep Ready, the Cohort, colour photo originals.

**SEO:** each page has a title, description, canonical, Open Graph image (`assets/brand/og.jpg`) and `lang="en-AU"`. The homepage carries LocalBusiness structured data. `sitemap.xml`, `robots.txt` and `llms.txt` sit in the root. All of these assume **sisutrainingacademy.com**. If the domain changes, find and replace it across the root files.

**When a program changes:** update the page, the homepage programs table and planner, `llms.txt` and the `lastmod` dates in `sitemap.xml`. A finished program comes off its page, the planner and `llms.txt`.

## Accent (updated 24 Nov 2026 — supersedes the gold foil)

SISU's accent is **Grouse orange `#ff6633`**, the same orange as Grouse — the thread that links the two sites. It came out of the hallmark layout Ben approved. It replaces the gold foil (confirmed 1 Oct 2026), which had replaced the yellow highlighter. Ben's paper programs can keep the real yellow pen.

The class names `.foil` and `.foil-logo` stay so the markup doesn't churn. The orange is flat, not a metallic gradient, and never animates.

| Class | What it does |
|---|---|
| `.foil` | Orange text |
| `.foil-logo` | The wordmark in white, with orange only on the swoosh under the first S |

**Where it goes.** At most one touch per section, two or three per page:
- The best result in the results table (+35cm)
- The large SISU logo in the definition section (About)
- The "This week" line in the Coming up planner
- The top rule of the block where a parent picks and books (`.accent-top`): Basketball's prices, the Blueprint table, the contact details. One per page, except Term 1's form, where each athlete's card carries the same rule in the page's own styles. Added 15 Dec 2026 after Josh said scattered orange words looked random: "put the orange highlight on words that make sense, or even just the horizontal lines. But it's still mainly black and white."
- **Emphasis (Josh, 15 Dec 2026, replaces the 2 to 3 touch cap):** "Use it like a bold word, emphasis." Orange marks the one word in a heading that carries the point (Tested **twice**, **Five** days, Rated **5.0**) and the key phrase in a lead or line (**10 to 18**, **10% off**, **capped at 8**). Pick the word a parent would underline. One per heading at most, never a whole heading, never buttons, backgrounds or panels. The old site used its gold the same way.

**Never:** buttons, backgrounds or panels, whole headings or whole paragraphs, icons, card borders, animated shimmer, glow, or the header logo. Orange draws the eye to one thing; it never fills a surface.

**Second colour: no (Josh, 15 Dec 2026).** An orange-to-red heat gradient and orange with cobalt blue were mocked on the homepage (branch `claude/colour-mocks`). Josh chose neither. Orange stays the only accent; interest comes from photos and shorter copy.

*Historical:* the retired gold-foil rule (1 Oct 2026) made gold always a foil gradient, never flat, never animated. Kept as a record of the decision this replaced.

## Rules from the 26 December clean-up

What goes on a page and what comes off is in `.claude/skills/ui-rules/SKILL.md`. Two that belong to this site:

- An example in a form box is short enough to fit a phone. Two on Basketball's profile form were cut off.
- Anything a script scrolls to has a `scroll-margin-top`, so its heading clears the header. On Term 1 "Registration received" used to land behind it.

## Coming up

*15 Dec 2026: the planner stays (Josh: "that was the visual thing that was easy to understand at a glance"). The agenda list under it was cut because the programs table carries the same dates. The planner now shows on phones too, with a narrower name column.*

A season planner like a coach's wall chart, on the homepage under the hero.

- **Planner (desktop):** weeks run left to right, with hairline week columns and month labels in Optician. One lane per program: a solid white bar across its weeks, notches cut at the test and re-test weeks, and labels underneath. The orange "This week" line is placed by `sisu.js` from today's date, and hidden outside the planner's range. Its words sit over the lines and slide left in the last fortnight. The programs table under it carries the same dates for screen readers and Google.
- **Now:** two lanes, Holidays (17 to 21 Jan) and Term 1, on a grid starting 14 December 2026 for 15 weeks. Add lanes when the next dates are confirmed.
- **To update:** change `data-start` / `data-weeks`, the lane's `grid-column` spans (column 2 is the first week). Only confirmed dates.
- **No:** month-grid date pickers, coloured pills, countdowns, "spots left", pulsing dots, icons or tooltips.
