# A page for each product

The comparison's `README.md` is the index. Each product in its table also gets a page beside it, `<product>.md`, shown at `datahub.io/compare/<folder>/<product>`. All of them have the same frontmatter and the same layout, so they can be read side by side and by a script. Working example: `voice-to-text-apps/`.

## Frontmatter

```yaml
---
title: "Tool A: widget polisher price, noise and free plan"
description: "Tool A for polishing widgets: one line on who it suits. Price, free plan, score and what to watch out for."
date: 2026-12-29
app: Tool A
category: widget-polishers
hero: compact
website: https://tool-a.example/
price_plan: "Pro"           # the plan the prices and score are for
price_usd_month: 15        # empty if not confirmed
price_usd_year: 144
free_plan: "2,000 widgets a week"
score_…: 84.5              # exact figure, named for what it measures; leave out where there is none
score_source: https://…
runs_on: "Mac, Windows"
open_source: false
screenshot: assets/screens/tool-a.jpg
---
```

Add the fields that decide this category (`voice_goes_to`, `brightness_lumens`), the same ones on every page.

## Layout

1. One or two sentences: what it is, who it suits, how it stands against the best-known rival.
2. The homepage screenshot.
3. A two-column table of the same facts in the same order on every page, then links to the maker's site and prices.
4. **Good for:** two or three points.
5. **Watch out for:** two to four points, the most important first.
6. **How it scored:** the detail that would crowd the main page, such as scores by kind of use beside the best in the group.
7. A link back to the comparison with its full address, and the date the prices were read.

Rounding, "no disclaimers" and "every deciding fact links to the maker" apply here too. Do not pad: a page that only repeats the table is not worth having.

## Screenshots

`node scripts/homepage-shot.mjs <folder>/assets/screens tool-a=https://tool-a.example/ tool-b=https://…` (Mac, Chrome, Node 22 or later) saves 1280 by 800 JPEGs of about 100 KB, and turns down optional cookies. Use the page about the product being compared if the maker sells several. **Look at every picture:** retake any with a cookie box, a blank or a half-finished animation.
