# CLAUDE.md — SISU Training Academy website

Source of truth for anyone working on this repo, human or Claude. Read it before
you touch anything.

**One business, two brands, two repos.** SISU Training Academy and Grouse Studio
are the same company, same building, same coaching standard, different audience.

| | Repo | Live | Who it's for |
|---|---|---|---|
| **SISU** (this repo) | `grousestudioau/sisutrainingacademy` | sisutrainingacademy.com | Parents first, young athletes 10–18 |
| **Grouse** | `grousestudioau/grousewebsite` | https://grousestudio.au | Adults, members |

The two should feel like two products from the same maker: same discipline,
different face. The voice rules are shared; the look is not. Grouse Studio
appears on SISU pages only as the venue.

---

## Working together on `main` (we both push here)

`main` **is** the live site. No staging, no PR gate, so a bad push is a live bug,
and now more than one person pushes here. Follow this every time.

**Before you start**
1. `git fetch origin && git log --oneline -15 origin/main` — see what changed
   since you last worked. Read the diffs that matter before editing.
2. `git pull --rebase origin main` — get level. Resolve conflicts now, not at
   push time.
3. Re-read this `CLAUDE.md` and `.claude/` — the other person may have moved the
   standard itself.

**Before you push**
4. Commit with a clear message: what changed, and which page(s).
5. `git fetch origin && git rebase origin/main` again — someone may have pushed
   while you worked.
6. `git push origin main`. **Never force-push `main`. Never rewrite pushed
   history.**
7. Verify live: wait 1–2 min, load the live URL, confirm a string that is **new
   in your change** (an old string passes against the stale version still being
   served, so it proves nothing).

**Bigger or riskier changes** — push a branch and tell the other person, rather
than landing a large rebuild straight on the live site. If you change the shared
standard (this file or `.claude/`), say so in the commit message so it's noticed
on the next pull.

**Auth** — each person uses their own GitHub login (`gh auth login`, or a git
credential helper). Don't share tokens, and don't commit them.

---

## How we work

- **Build** → see *This repo* below for the stack and deploy.
- **Design** → `.claude/DESIGN.md` is the system. The page is the source of
  truth; if the doc and the page disagree, the page wins and the doc is stale.
- **What goes on a page** → `.claude/skills/ui-rules/SKILL.md`: what stays, what
  comes off and what to check before shipping. It comes from the list Josh sent on
  26 Dec 2026. The Grouse repo has the same file: change one, copy it to the other.
- **Speak** → `.claude/VOICE.md` governs every public word. Hard bans: no em
  dashes, no antithesis / corrective negation, no rule of three, no negative
  parallelism, no performed enthusiasm. The repair when a line fails is
  **deletion, not a fresh device**. Never invent commitments (times, guarantees,
  offers) — flag the gap instead. **SISU on top of that:** write to the parent,
  let numbers do the persuading, no urgency theatre (no "spots limited",
  countdowns, pulsing dots), no borrowed heroes, and never name a child in full.
- **Keep it lean** — static HTML/CSS, no build step, no animation library, no
  dependency added for what a few lines of native code can do.

## Tools we use (install these for a consistent result)

Both of us should run the same skills so the site comes out the same way. In
Claude Code:

| Tool | For | Install |
|---|---|---|
| **taste-skill** | building / redesigning pages to a professional bar | `/plugin marketplace add Leonxlnx/taste-skill` then `/plugin install taste-skill@taste-skill` |
| **unslop** | fixing UI that looks AI-generated | `/plugin marketplace add heydamir/unslop` then `/plugin install unslop@heydamir` |
| **ui-ux-pro-max** | palettes, type pairings, style tokens | `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` then `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill` |
| **modern-web-guidance** | check FIRST on any HTML/CSS/JS — web APIs move fast | `/plugin marketplace add GoogleChrome/modern-web-guidance` then `/plugin install modern-web-guidance@googlechrome` |
| **playwright-cli** | screenshots / visual checks (prefer over ad-hoc headless Chrome) | `npm install -g @playwright/cli@latest` then `playwright-cli install --skills` |
| **ponytail** | lazy-dev mode: simplest thing that works, no over-building | `/plugin marketplace add https://github.com/DietrichGebert/ponytail.git` then `/plugin install ponytail@ponytail` |
| **claude-mem** | memory / continuity across sessions | `/plugin marketplace add thedotmack/claude-mem` then `/plugin install claude-mem@thedotmack` |

Which design skill for which job: **build new** → taste-skill, **fix AI-looking
UI** → unslop, **pick a look** → ui-ux-pro-max. Don't run all three at a problem.

If you don't have one of these, install it before doing design/build work here,
so both of us produce the same thing.

### Our own skills (added 22 Dec 2026)

These live in `.claude/skills/` and load with the repo, so there's nothing to
install. Where one overlaps a tool above, use ours. They point to `VOICE.md` and
`DESIGN.md` for the rules, so change a rule there and not in the skill.

| Skill | For |
|---|---|
| `grouse-sisu-voice` | Public copy for either brand |
| `ui-rules` | What goes on a page and what comes off it (added 26 Dec 2026) |
| `sisu-page` | Building or changing pages here |
| `design-philosophy` | New work with no brand system yet, and critiques |
| `security-check` | Before installing a tool, adding a form or connecting a service |
| `ship-site` | Checking and publishing, with a script for broken links and leaked keys |

Install third-party tools from the exact repos listed above, never from a
skills.sh search: fake copies of popular skills were found there in December 2026.

---

## This repo (SISU)

- **Stack:** plain static HTML on GitHub Pages — **no Jekyll, no build step**.
  Pages: `index.html`, `term.html`, `holiday.html`, `basketball.html`,
  `blueprint.html`, `about.html`, `contact.html`, `404.html` and the articles in
  `blogs/resources/`. Shared: `assets/sisu.css`, `assets/sisu.js` (fade-ins, the
  header button, the review arrows and every `<form data-endpoint>` → `.form-done`). `sitemap.xml`,
  `robots.txt`, `llms.txt` in root. `_archive/` and `_explore/` are not published
  content — working/holding folders.
- **Deploy:** push to `main`; Pages serves. Verify live as above. Domain target
  is sisutrainingacademy.com (confirm the `CNAME` file is set before relying on
  the custom domain). SEO/root files assume that domain — find-and-replace across
  the root if it changes.
- **Look:** SISU dark premium system (`.claude/DESIGN.md`). Ground `#0b0b0c`,
  pure white type for every fact a parent decides on, Grouse orange `#ff6633` as
  the only accent (the thread linking the two sites), used as emphasis like a bold
  word: the key word in a heading or line (Josh, 15 Dec 2026). Never a whole
  heading, never buttons or backgrounds. The class names `.foil` and `.foil-logo` remain
  but render flat orange, not gold, and nothing animates. Type: Ironstrike 900 italic caps (headings,
  big numbers) / Helvetica Neue (body) / Optician Sans (labels, uppercase). Square
  corners. Hairline rules, no other decoration. Motion: fade up 16px once, nothing
  loops; reduced-motion turns it off.
- **Photos:** black and white, hard contrast. Run new photos through
  `_tools/bw.py`; output to `assets/img/bw/`.
- **Pending — hallmark layout rollout:** the layout Ben approved lives in
  `_explore/hallmark/`. Rolling that treatment onto the real pages
  (index/about/contact/blueprint/term) is waiting on Ben's updated current-site
  HTMLs to pull content from. Not started yet.
- **Redirects (added 16 Dec 2026):** the old Shopify addresses have stub pages
  (meta refresh + canonical), since Pages has no server redirects: the six old
  `.html` names in the root, plus `pages/`, `products/` and `collections/`. If a
  page here is renamed, update the stubs that point at it. The tee and hoodie
  stubs go to the homepage until Ben decides where merch is sold.
- **Domain (16 Dec 2026):** `CNAME` is set to sisutrainingacademy.com and the
  `<base>` in `404.html` is `/`. The DNS is at GoDaddy: four A records on `@`
  (185.199.108.153 to 185.199.111.153) and `www` as a CNAME to
  `grousestudioau.github.io`. Once GitHub issues the certificate, tick Enforce
  HTTPS in the repo's Pages settings (needs repo admin).
