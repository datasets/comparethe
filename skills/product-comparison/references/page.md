# The page

One folder per comparison in `datasets/comparethe`, with a `README.md`. DataHub shows it at `datahub.io/compare/<folder>`.

## Frontmatter

```yaml
---
title: "Widget polishers compared: Tool A, Tool B, Tool C and more"
description: "Widget polishers on one chart, price against quality: Tool A, Tool B, Tool C, Tool D, Tool E and more. December 2026."
date: 2026-12-26
created: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/widget-polishers
hero: compact
hero_image: assets/hero.jpg
hero_image_alt: "What the picture shows, for someone who cannot see it"
hero_image_source: "https://commons.wikimedia.org/wiki/File:…"
---
```

- **title:** one form for every page: "[Category as people search it] compared: A, B, C and more", with the two or three names most searched first. About 65 characters. No pick, no "best", no year.
- **description:** the category, the names people search and what the page shows, in about 180 characters, ending with the month. No pick: it goes out of date first. This is the text search engines and link previews show.
- **date:** the day the facts were checked, not the day the page was first made. `created` is the day the page was first made: keep an old page's, and for a stub use the date of the file's first commit (`git log --follow`, in case the folder was renamed). If the work runs past midnight, print the day the facts were read. Remove any `updated` field: `date` does that job.
- **source:** the folder's address on GitHub.

## Shape

```markdown
What these tools do, what the best-known ones cost, and the one thing worth knowing. Two or three short sentences.

<Iframe … the price-against-quality chart …>   (no number to plot: go straight to the table)

One line on how to read it, and which gaps are too small to matter.

| Tool | Price | [Quality or key criterion] | … | Runs on |
|---|---|---|---|---|
| … best first, five columns at most, a few words a cell … |

## Which one?

- **To pay nothing:** Name. Why, and the catch.
- **If you already use [famous name]:** …
- **If [privacy / self-hosting / a team] decides it:** …

## About the scores   (or "Good to know" where there are none)

Who measured it, how, and what that leaves out, in a short paragraph. Then up to five short notes that change a choice.

Prices are for [whom, which plan], from the makers' own pages on 26 December 2026. Links to the data files.

## The [tools], one by one

Best first. For each: a homepage screenshot, two or three sentences, the main thing to watch out for, a link to its own page.
```

Notes on the shape:

- The chart and table come before any explanation. A page need not name one pick: "Which one?" says who should choose what, three to five lines.
- Bold the row or rows on the frontier that most readers should start with.
- A limit that would change the choice goes in "Which one?"; other limits go in the notes or are cut. What was not checked is a sentence, not a section.
- **Length.** Under 800 words above the one-by-one section. The usual excess: explaining the method before showing the result, fine print on every plan, saying a caveat twice. In the table each name links to the product's own page here, which links to the maker.
- No head-to-head table by default. If two famous names are what people search ("Cursor vs Windsurf"), give them one line in "Which one?".
- In the big table every cell that says better or worse is a mark plus a few words, never a mark alone. Bold the pick's row. Sort by how well each fits the reader, best first: the pick (or both, where the answer is a choice of two), the alternatives named under it, then the other rows that meet the need, cheapest first, then the rest.
- A one-off price is written as such ("$25 once"), a tool that comes with the operating system as "Included with macOS"; a maker that sells only in another currency keeps it ("€59 once").
- A product sold only per person (no team plan) is priced as one plan each: multiply, and say so in the notes.
- A first-hand note on an old page stays only if it bears on the choice, in the notes, quoted with its date, and only if the product still has the same name and owner. Never add new ones. Everything else stays in git history.
- **Marks.** ✅ means it meets the named reader's need on that criterion, 🟡 that it does with a limit the cell names, ❌ that it does not or that the maker offers none (a hosted-only service is ❌ on self-hosting), ❓ that we could not confirm it on a maker's page. Say in the legend what ✅ means for each marked column if one meaning does not fit them all. A column is either marked or descriptive: columns that only describe (platforms, what kind of thing it is) carry no marks, and in a marked column every cell carries one, except "n/a" where the question makes no sense for that row (a seat limit for software you host yourself). The price column carries no ✅ 🟡 ❌; a price that is not confirmed, or is a prepaid term and not a monthly price, carries ❓ or a few words saying so. A row whose price is ❓ can never be called dearer or cheaper, and sorts after the priced rows of its group. A stated figure that is above the reader's need (15 jobs for a reader with three) is ✅; a limit is something short of the need. If a column would be mostly ❓, drop it.
- A product from the old page that has shut down gets a short paragraph in the notes, with the date and a link to the maker's own notice; it does not go in the table.
- "See also" links to other comparisons go in one line at the end.
- A cell holds the fact; the notes hold the qualifications. Keep rows to one line where possible. Look at the live table: if a product name splits mid-word, wrap its link in `<span style={{ whiteSpace: "nowrap" }}>…</span>`.
- Screenshots of the makers' homepages belong in the one-by-one section and on each product's page, taken fresh with [`scripts/homepage-shot.mjs`](../scripts/homepage-shot.mjs). Replace old ones.
- Link to another comparison with its full address: `https://datahub.io/compare/<folder>`.

## What breaks a page

Pages are compiled as MDX.

- A bare `<` in text ("&lt;10 users"): write `&lt;`, or reword ("under 10").
- Curly braces `{ }` in text: reword or put them in backticks.
- `<style>` blocks and `style="…"` attributes: do not use them.
- A `# heading` at the top: duplicates the title.
- Bare `<img>` tags without a closing slash: use Markdown images.

## Publishing

- Commit to a branch; merge to `main` only when the checker has said ready and a reader would act. A push to `main` republishes a registered folder within about a minute. A few minutes later run `scripts/check-live.py <folder>`: it reports a page error, a wrong title or a broken link.
- If the title or description changed, change them in `items.csv` too.
- A folder with no row in `items.csv` is not on the site. Registering one (`scripts/publish.sh <folder>`) is for a person to decide: it also sets the page's byline, which cannot be changed afterwards.
- Do not rename a folder (old addresses redirect to it).

## Hero image

A picture at the top right gives the page some life and becomes its link-preview picture.

- **What:** a good photograph or drawing of the thing or the activity (a film camera for screen recorders, a telephone switchboard for workflow automation), not a logo, a screenshot or a product shot of one of the options. It should not favour any option. For software, where the thing itself is a screenshot, a historical photograph of the activity is the usual answer (programmers at an early computer for code editors).
- **Where:** [Wikimedia Commons](https://commons.wikimedia.org) first; also museum and library open collections (the Met, Rijksmuseum, Library of Congress, Smithsonian Open Access), NASA, and Unsplash-style sites only where the licence is clearly stated on the image's page.
- **Licence:** public domain or CC0 first. CC BY or CC BY-SA is allowed with the credit. Nothing "non-commercial", "no derivatives", "all rights reserved" or unclear. Read the licence on the image's own page; do not trust a search result.
- **File:** save as `assets/hero.jpg` in the folder, about 1280 pixels wide, under 300 KB, landscape. DataHub crops it to 3:2 from the centre, so choose a picture whose subject survives that, or crop it yourself. If it will not fit in 300 KB, lower the quality before the width. A still photo or drawing, not an SVG or an animation.
- **Credit:** none for public domain or CC0; keep the picture's own page in `hero_image_source`, which is not shown. A CC BY or CC BY-SA picture must carry `hero_image_credit` ("Author, licence") and `hero_image_credit_url`. `hero_image_alt` says what the picture shows.

Commons keyword search is often busy or empty; listing a category (below) works better. To fetch from Commons, ask its API for a 1280-pixel version and identify yourself as `DataHub (datahub.io)` only:

```bash
curl -s -A "DataHub (datahub.io)" --get "https://commons.wikimedia.org/w/api.php" --data-urlencode "titles=File:NAME.jpg" -d "action=query&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1280&format=json"
```

To list a category: `generator=categorymembers&gcmtitle=Category:NAME&gcmtype=file`. The answer gives `thumburl` (download that; it may carry `?utm_…` parameters, which is fine for a download but never paste it into the page), and `LicenseShortName`, `Artist` and `UsageTerms` for the credit. If the file is over 300 KB, shrink it: `sips -s format jpeg -s formatOptions 70 --resampleWidth 1280 in.jpg --out assets/hero.jpg` (a grainy old photograph may need 50 to 55; add `--cropToHeightWidth 853 1280` to crop to 3:2).
