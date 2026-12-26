---
name: sisu-page
description: Builds or changes pages on the SISU Training Academy website in this repo. Use for new pages, layout or style changes, photos, program, price or date updates, forms and redirects on sisutrainingacademy.com. Not for the Grouse Studio site, which has a different look.
---

# SISU pages

`.claude/DESIGN.md` is the design system and `CLAUDE.md` covers the stack. Read both first. The live page beats the doc when they disagree, and a newer dated note beats an older one. Report the stale line.

This is an existing brand. Don't deal a new theme or bring in another skill's palette, fonts or layout.

## Build

1. Open the closest existing page and reuse its markup and classes. Add CSS only when nothing in `assets/sisu.css` does the job.
2. Use the tokens in `:root`. No one-off colours or pixel sizes.
3. Static HTML, CSS and plain JavaScript. No build step or new dependency.
4. Write the words with `grouse-sisu-voice`.

## When something changes, change it everywhere

| Change | Also update |
|---|---|
| Program date, price or age | The program page, homepage programs table, homepage planner, `llms.txt`, `lastmod` in `sitemap.xml` |
| Term pass price | In `term.html`: the `PASSES` list in the script, the Price row in the facts at the top, the Add sibling line and the meta description. Then the homepage programs table and `llms.txt` |
| Term pass Hubfit link | The `PASSES` list in the script in `term.html` |
| Page added | Nav or footer if it belongs there, `sitemap.xml`, `llms.txt`, title, description, canonical, Open Graph tags |
| Page renamed or removed | Redirect stubs in the root, `pages/`, `products/` and `collections/`, plus internal links |

Search the whole repo for the old value before finishing.

## Photos

- Raw colour photos go through `_tools/bw.py`. Photos already edited in black and white are only resized, because the script crushes darker skin.
- Ship each as `name-900.webp` and `name-1800.webp` with `srcset` and `sizes`.
- Confirm parent consent before using a photo of a child. Alt text says what is happening and never names the child.

## Forms

Forms collect details about children. Run `security-check` when adding a form or field.

## Look at it

Take screenshots at 390px and 1440px wide. Check that no heading splits a word, nothing scrolls sideways, every fact a parent needs is pure white, and orange marks one thing. Tab through the page once. Then use `ship-site`.
