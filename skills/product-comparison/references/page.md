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

- **title:** the question people type, or "A vs B vs C" for a head-to-head. Short. No "ultimate guide", no year unless the year is the point. Do not start the body with a `# heading`: DataHub prints the title.
- **description:** about 200 characters, a little more if renamed products need both names. The names people search for, who it is for, the pick, the date checked. This is the text search engines and link previews show.
- **date:** the day the facts were checked, not the day the page was first made.
- **source:** the folder's address on GitHub.

## Shape

```markdown
One or two sentences: what these tools are and who this page is for.

## Our pick

**[Name](https://maker.example)**, plan, price. One or two sentences of why, for the named reader.

- **If you want it free:** …
- **If you want open source / to self-host:** …
- **If you are on Windows / a bigger team / …:** …

What would change the pick, in a sentence.

## What we compared on

1. **Price** for [the reader's scale].
2. **[Key criterion]** (the key one): what it means and why it matters here.
3. …

How we know: we compared these from the makers' pricing pages and documentation on [date]. We have not tested them. We take no money or links from any maker.

## [Pick] vs [the famous default, or the most-searched rival if the pick is the default]

| | Pick | Other |
|---|---|---|
| **Price, 5 people** | … | … |

**Deciding factor: …** one or two sentences.

## [Pick] vs [the next rival]

…

## All options

✅ good · 🟡 OK · ❌ poor · ❓ not confirmed

| Tool | Price | [Key criterion] | … | Platforms |
|---|---|---|---|---|
| **[Pick](https://…)** | ✅ $0 to 5 users; $12/user/mo Team | … | … | … |

### Fine print

- **Name:** plan details, limits, licence, anything that qualifies a cell, each with its link.

## What we did not check

- …

## Checked 26 Dec 2026

Sources: [Maker A pricing](https://…), [Maker A docs](https://…), … one link per maker page used.
```

Notes on the shape:

- The pick comes before anything else a reader has to scroll past. A reader who stops after "Our pick" should leave with an answer.
- A head-to-head heading is a search phrase ("Cursor vs Windsurf"). Two or three of them; each ends on a deciding factor.
- In the big table every cell that says better or worse is a mark plus a few words, never a mark alone. Columns that only describe (platforms, what kind of thing it is) can be plain text. Bold the pick's row. Sort by how well each fits the reader, best first: the pick, then by the key criterion, then by price.
- Say once above the table what the prices are ("one person, billed monthly, US dollars, before tax"). A bare "$" on a maker's page is taken as US dollars unless the page says otherwise.
- A one-off price is written as such ("$25 once"), a tool that comes with the operating system as "Included with macOS"; a maker that sells only in another currency keeps it ("€59 once").
- A product sold only per person (no team plan) is priced as one plan each: multiply, and say so in the fine print.
- First-hand notes kept from the old page go in their own short section, "Notes from the earlier version of this page", just before "What we did not check", introduced as the earlier author's notes and not ours.
- "See also" links to other comparisons go in one line just above the `Checked` heading.
- A cell holds the fact; the fine print holds the qualifications. Keep rows to one line where possible.
- Old pages often carry screenshots of the makers' sites. Drop them: they date fast and are not ours. The old text stays in git history.
- Link to another comparison with its full address: `https://datahub.io/compare/<folder>`.

## Hard cases

- **The pricing page shows a local currency, or hides the other billing period behind a switch.** Fetch the page itself (`curl -sL -A "DataHub (datahub.io)"`) and search its text and embedded data for the dollar and monthly figures. Say in the fine print where the figure came from. If you cannot find it, ❓.
- **You cannot tell which billing period a figure is for,** or the only figure is in another currency. Give what the page shows, in its own currency, with ❓ and a few words ("€24, billed monthly, as shown to us"). Do not convert.
- **Your web tool and the fetched page disagree.** The fetched page wins. A figure only the tool's summary gives is ❓.
- **Ticks in a plan grid are icons,** so the page text does not show which plan has which feature. Use the maker's help or docs article on plans, and look for prices in the page's embedded `offers` data.
- **The pricing page is blocked, but the maker's documentation gives the price.** Any page on the maker's own site counts. Use it, link it, and say under "What we did not check" that the pricing page itself could not be opened.
- **No maker page gives it.** Write "not shown" with ❓. Do not fill the gap from a review.
- **The maker's pages disagree** (two price tables, a feature list against a comparison grid). Give both figures with ❓, link both, and list it under "What we did not check".
- **A negative** ("no free plan", "not open source"). Makers rarely say what they lack. A maker's positive statement that rules it out is enough for ❌ ("Transcription always happens in the cloud" means not on the device). Otherwise write "Not stated" with ❓ unless a maker page says it (a licence file, a plan grid with the row unticked, a docs page). Where the maker plainly sells only one thing (a hosted service, with no download or licence anywhere on its site), "Hosted only" needs no ❓. If a column would be mostly ❓, drop the column and put the two or three real answers in the fine print.
- **A product on the old page has shut down, or dropped the product in question.** Say so in a short paragraph after the picks, with the date and a link to the maker's own notice. It does not go in the table.
- **A first-hand note on the old page.** Keep it as a dated quote only if the product still has the same name and owner and the note is clearly the page author's. Otherwise leave it in git history.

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

To fetch from Commons, ask its API for a 1280-pixel version and identify yourself as `DataHub (datahub.io)` only:

```bash
curl -s -A "DataHub (datahub.io)" "https://commons.wikimedia.org/w/api.php?action=query&titles=File:NAME.jpg&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1280&format=json"
```

If Commons search says it is busy, list a category instead (`generator=categorymembers&gcmtitle=Category:NAME&gcmtype=file`). The answer gives `thumburl` (download that; it may carry `?utm_…` parameters, which is fine for a download but never paste it into the page), and `LicenseShortName`, `Artist` and `UsageTerms` for the credit. If the file is over 300 KB, shrink it: `sips -s format jpeg -s formatOptions 70 --resampleWidth 1280 in.jpg --out assets/hero.jpg` (a grainy old photograph may need 50 to 55; add `--cropToHeightWidth 853 1280` to crop to 3:2).
