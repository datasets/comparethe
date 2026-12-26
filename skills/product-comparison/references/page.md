# The page

One folder per comparison in `datasets/comparethe`, with a `README.md`. DataHub shows it at `datahub.io/compare/<folder>`.

## Frontmatter

```yaml
---
title: "Tool A vs Tool B vs Tool C: widget polishers for a small workshop"
description: "Our pick for a workshop of up to five people: Tool B, $12 a user a month. Tool A, Tool C and five more compared on price, noise and upkeep. Prices checked 26 December 2026."
date: 2026-12-26
created: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/widget-polishers
hero_image: assets/hero.jpg
hero_image_alt: "What the picture shows, for someone who cannot see it"
hero_image_credit: "Author, licence"
hero_image_credit_url: "https://commons.wikimedia.org/wiki/File:…"
---
```

- **title:** the names people search ("A vs B vs C: …") or the category with what the page answers ("…: prices and limits compared"). Not "What is the best…": nobody tested anything. Short: 60 characters at most. No "ultimate guide", no year unless the year is the point. Do not start the body with a `# heading`: DataHub prints the title.
- **description:** about 200 characters, a little more if renamed products need both names. Search results cut at about 155, so put the pick and the reader first and the list of names after ("Our pick for a team of five: Tool B, $12 a user. Tool A, Tool C and five more compared…"). The names people search for, who it is for, the pick, the date checked. This is the text search engines and link previews show.
- **date:** the day the facts were checked, not the day the page was first made. `created` is the day the page was first made: keep an old page's, and for a stub use the date of the file's first commit (`git log --follow`, in case the folder was renamed). If the work runs past midnight, print the day the facts were read. Drop `updated`.
- **source:** the folder's address on GitHub.

## Shape

```markdown
One or two sentences: what these tools are and who this page is for.

*How this page was made: AI agents compared these products from the makers' own published pages on 26 December 2026, and a second agent checked the prices and product claims against those pages; what could not be confirmed is listed below. Nobody tested the products. The name in the byline is the account the page is published from; they did not write it.*

## Our pick

**[Name](https://maker.example)**, plan, price. One or two sentences of why, for the named reader, and what it does not give you. (Or, where two are level: both names, plans and prices, then the one question that tips it: "Choose A if…, B if…".)

- **If you want it free:** …
- **If you want open source / to self-host:** …
- **If you are on Windows / a bigger team / …:** …

What would change the pick, in a sentence.

## What we compared on

1. **Price** for [the reader's scale]. Mark the criterion that decides "(the key one)"; often it is this one.
2. **[Criterion]:** what it means and why it matters here, in a sentence.
3. …

## [Pick] vs [its closest or best-known rival]

| | Pick | Other |
|---|---|---|
| **Price, 5 people** | … | … |

**Deciding factor: …** one or two sentences.

## All options

✅ meets the need · 🟡 meets it, with the limit named · ❌ does not · ❓ not confirmed on a maker's page. Prices are for [scale], billed monthly, in US dollars, before tax; the price column carries no marks.

| Tool | Price | [Key criterion] | … | Platforms |
|---|---|---|---|---|
| **[Pick](https://maker.example/pricing)** | $0 to 5 users; $12/user/mo Team | … | … | … |

Left out: one line on famous names not compared, and on products that have closed.

### Fine print

- **Name:** only what qualifies a cell above or the pick, with its link. One or two sentences a product.

## What we did not check

- … (five lines at most)

## Checked 26 Dec 2026

Every figure comes from the makers' own pages linked on this page, read on this date.
```

Notes on the shape:

- The pick comes before anything else a reader has to scroll past. A reader who stops after "Our pick" should leave with an answer.
- **The made-by line** is written before the check has happened. It becomes true only when step 9 is done, so the page must not be merged until then.
- **Length.** About 1,500 words in all, frontmatter and tables included. The usual excess: a third head-to-head, fine print that lists every plan, a closing list of sources that repeats the links above. Each maker's page is linked once in the table (its pricing page) and where a fine-print fact needs another page.
- A head-to-head heading is a search phrase ("Cursor vs Windsurf"). One, or two if the famous default and the closest rival are different products, or one three-column table for both; each ends on a deciding factor. If the pick is the famous default, compare it with the most-searched rival.
- In the big table every cell that says better or worse is a mark plus a few words, never a mark alone. Columns that only describe (platforms, what kind of thing it is) can be plain text. Bold the pick's row. Sort by how well each fits the reader, best first: the pick (or both, where the answer is a choice of two), the alternatives named under it, then the other rows that meet the need, cheapest first, then the rest.
- Say once above the table what the prices are ("one person, billed monthly, US dollars, before tax"). A bare "$" on a maker's page is taken as US dollars unless the page says otherwise.
- A one-off price is written as such ("$25 once"), a tool that comes with the operating system as "Included with macOS"; a maker that sells only in another currency keeps it ("€59 once").
- A product sold only per person (no team plan) is priced as one plan each: multiply, and say so in the fine print.
- A first-hand note on an old page stays only if it bears on the choice, in the fine print under its product, as a dated quote marked as not ours. Never add new ones. Everything else stays in git history.
- **Marks.** ✅ means it meets the named reader's need on that criterion, 🟡 that it does with a limit the cell names, ❌ that it does not or that the maker offers none (a hosted-only service is ❌ on self-hosting), ❓ that we could not confirm it on a maker's page. Say in the legend what ✅ means for each marked column if one meaning does not fit them all. Either every cell in a column carries a mark or none does: columns that only describe (platforms, speakers) carry none. Leave the price column unmarked and sorted; if you do mark it, state the bands above the table ("✅ under $60 a month, 🟡 up to $90"). A row whose price is ❓ can never be called dearer or cheaper, and sorts after the priced rows of its group. A qualification that still meets the need ("the next day, or a week with a new account" against a two-week need) is ✅; a limit is something short of the need. Where a column does not apply to a row, write "n/a" with no mark.
- A product from the old page that has shut down gets a short paragraph after the picks, with the date and a link to the maker's own notice; it does not go in the table.
- "See also" links to other comparisons go in one line just above the `Checked` heading.
- A cell holds the fact; the fine print holds the qualifications. Keep rows to one line where possible.
- Old pages often carry screenshots of the makers' sites. Drop them: they date fast and are not ours. The old text stays in git history.
- Link to another comparison with its full address: `https://datahub.io/compare/<folder>`.

## What breaks a page

Pages are compiled as MDX.

- A bare `<` in text ("&lt;10 users"): write `&lt;`, or reword ("under 10").
- Curly braces `{ }` in text: reword or put them in backticks.
- `<style>` blocks and `style="…"` attributes: do not use them.
- A `# heading` at the top: duplicates the title.
- Bare `<img>` tags without a closing slash: use Markdown images.

## Publishing

- Commit to a branch; merge to `main` only when the checker has said ready. A push to `main` republishes a registered folder within about a minute. A few minutes later run `scripts/check-live.py <folder>`: it reports a page error, a wrong title or a broken link.
- If the title or description changed, change them in `items.csv` too.
- A folder with no row in `items.csv` is not on the site. Registering one (`scripts/publish.sh <folder>`) is for a person to decide: it also fixes the page's byline for good.
- Do not rename a folder (old addresses redirect to it). Do not rewrite the pages listed in the repo's `AGENTS.md` as worked by a person, beyond clear faults.

## Hero image

A picture at the top right gives the page some life and becomes its link-preview picture. (If the site does not yet show them, the fields are ignored, so adding them does no harm.)

- **What:** a good photograph or drawing of the thing or the activity (a film camera for screen recorders, a telephone switchboard for workflow automation), not a logo, a screenshot or a product shot of one of the options. It should not favour any option. For software, where the thing itself is a screenshot, a historical photograph of the activity is the usual answer (programmers at an early computer for code editors).
- **Where:** [Wikimedia Commons](https://commons.wikimedia.org) first; also museum and library open collections (the Met, Rijksmuseum, Library of Congress, Smithsonian Open Access), NASA, and Unsplash-style sites only where the licence is clearly stated on the image's page.
- **Licence:** public domain or CC0 first. CC BY or CC BY-SA is allowed with the credit. Nothing "non-commercial", "no derivatives", "all rights reserved" or unclear. Read the licence on the image's own page; do not trust a search result.
- **File:** save as `assets/hero.jpg` in the folder, about 1280 pixels wide, under 300 KB, landscape. DataHub crops it to 3:2 from the centre, so choose a picture whose subject survives that, or crop it yourself. If it will not fit in 300 KB, lower the quality before the width. A still photo or drawing, not an SVG or an animation.
- **Credit:** `hero_image_credit` is "Author, licence" (plus the year or place if it helps); `hero_image_credit_url` is the image's own page. `hero_image_alt` says what the picture shows.

Commons keyword search is often busy or empty; listing a category (below) works better. To fetch from Commons, ask its API for a 1280-pixel version and identify yourself as `DataHub (datahub.io)` only:

```bash
curl -s -A "DataHub (datahub.io)" --get "https://commons.wikimedia.org/w/api.php" --data-urlencode "titles=File:NAME.jpg" -d "action=query&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1280&format=json"
```

If Commons search says it is busy, list a category instead (`generator=categorymembers&gcmtitle=Category:NAME&gcmtype=file`). The answer gives `thumburl` (download that; it may carry `?utm_…` parameters, which is fine for a download but never paste it into the page), and `LicenseShortName`, `Artist` and `UsageTerms` for the credit. If the file is over 300 KB, shrink it: `sips -s format jpeg -s formatOptions 70 --resampleWidth 1280 in.jpg --out assets/hero.jpg` (a grainy old photograph may need 50 to 55; add `--cropToHeightWidth 853 1280` to crop to 3:2).
