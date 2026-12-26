# The page

One folder per comparison in `datasets/comparethe`, with a `README.md`. DataHub shows it at `datahub.io/compare/<folder>`. The shape comes from [web-analytics/README.md](../../../web-analytics/README.md) (which predates this skill: it calls its head-to-heads "bake-offs" and scores features 1 to 5; follow the shape below where they differ).

## Frontmatter

```yaml
---
title: "What is the best widget polisher for a small workshop?"
description: "Tool A, Tool B, Tool C and five more compared on price, noise and upkeep for a workshop of up to five people. Our pick: Tool B. Prices checked 26 December 2026."
date: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/widget-polishers
hero_image: assets/hero.jpg
hero_image_alt: "What the picture shows, for someone who cannot see it"
hero_image_credit: "Author, licence"
hero_image_credit_url: "https://commons.wikimedia.org/wiki/File:…"
---
```

- **title:** the question people type, or "A vs B vs C" for a head-to-head. Short: 60 characters at most. No "ultimate guide", no year unless the year is the point. Do not start the body with a `# heading`: DataHub prints the title.
- **description:** about 200 characters, a little more if renamed products need both names. Search results cut at about 155, so put the pick and the reader first and the list of names after ("Our pick for a team of five: Tool B, $12 a user. Tool A, Tool C and five more compared…"). The names people search for, who it is for, the pick, the date checked. This is the text search engines and link previews show.
- **date:** the day the facts were checked, not the day the page was first made. Keep an old page's `created` date; drop `updated`.
- **source:** the folder's address on GitHub.

## Shape

```markdown
One or two sentences: what these tools are and who this page is for.

*How this page was made: AI agents compared these products from the makers' own published pages on 26 December 2026, and a second agent checked the prices and product claims against those pages; what could not be confirmed is listed below. Nobody tested the products. The name in the byline is the account the page is published from; they did not write it.*

## Our pick

**[Name](https://maker.example)**, plan, price. One or two sentences of why, for the named reader, and what it does not give you.

- **If you want it free:** …
- **If you want open source / to self-host:** …
- **If you are on Windows / a bigger team / …:** …

What would change the pick, in a sentence.

## What we compared on

1. **Price** for [the reader's scale].
2. **[Key criterion]** (the key one): what it means and why it matters here, in a sentence.
3. …

## [Pick] vs [its closest or best-known rival]

| | Pick | Other |
|---|---|---|
| **Price, 5 people** | … | … |

**Deciding factor: …** one or two sentences.

## All options

✅ meets the need · 🟡 meets it, with the limit named · ❌ does not · ❓ the maker does not say. Prices are for [scale], billed monthly, in US dollars, before tax.

| Tool | Price | [Key criterion] | … | Platforms |
|---|---|---|---|---|
| **[Pick](https://maker.example/pricing)** | ✅ $0 to 5 users; $12/user/mo Team | … | … | … |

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
- **Length.** About 1,300 words in all. The usual excess: a third head-to-head, fine print that lists every plan, a closing list of sources that repeats the links above. Each maker's page is linked once in the table (its pricing page) and where a fine-print fact needs another page.
- A head-to-head heading is a search phrase ("Cursor vs Windsurf"). One, or two if the famous default and the closest rival are different products; each ends on a deciding factor. If the pick is the famous default, compare it with the most-searched rival.
- In the big table every cell that says better or worse is a mark plus a few words, never a mark alone. Columns that only describe (platforms, what kind of thing it is) can be plain text. Bold the pick's row. Sort by how well each fits the reader, best first: the pick, then by the key criterion, then by price.
- Say once above the table what the prices are ("one person, billed monthly, US dollars, before tax"). A bare "$" on a maker's page is taken as US dollars unless the page says otherwise.
- A one-off price is written as such ("$25 once"), a tool that comes with the operating system as "Included with macOS"; a maker that sells only in another currency keeps it ("€59 once").
- A product sold only per person (no team plan) is priced as one plan each: multiply, and say so in the fine print.
- A first-hand note kept from the old page (only one that bears on the choice) goes in the fine print under its product, as a dated quote from "an earlier note on this page, not ours". No section of its own.
- **Marks.** ✅ means it meets the named reader's need on that criterion, 🟡 that it does with a limit the cell names, ❌ that it does not. Use ❓ only where the maker does not say; a hosted-only service is ❌ on self-hosting, not ❓. Either every cell in a column carries a mark or none does. On price, state the bands above the table ("✅ is $60 a month or less, 🟡 up to $90") or leave the price column unmarked. A row whose price is ❓ sorts last and can never be called dearer or cheaper.
- A product from the old page that has shut down gets a short paragraph after the picks, with the date and a link to the maker's own notice; it does not go in the table.
- If the pick differs from the old page's, say so in a sentence under "Our pick".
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

After a push, `scripts/check-live.py <folder>` reports a page error, a wrong title or a broken link.

## Hero image

A picture at the top right gives the page some life and becomes its link-preview picture. (The fields are read by DataHub once datahub-next #1070 is live; before that they are ignored, so adding them does no harm.)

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
