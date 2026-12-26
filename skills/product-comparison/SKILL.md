---
name: product-comparison
description: Writing or refreshing a public product comparison page for datahub.io/compare (the datasets/comparethe repo) — "best X", "X vs Y", "alternatives to X" for readers in general, with one clear pick, a table of every option, dated prices and sources, then an independent check against the makers' own pages. Use when asked to write, remake, refresh or fact-check a comparison page. Not for one person's own buying decision in chat (use tool-evaluation).
license: CC0-1.0
metadata:
  status: draft
  builds-on: https://github.com/rufuspollock/skills/tree/main/skills/tool-evaluation
---

# Product comparison

Turn a topic ("screen recorders") into a page a stranger can act on and check: who it is for, one pick, why, every option in one table, each price with a date and a link to the maker's page. A list of names, or a feature table with no pick, is not a comparison.

The method is `tool-evaluation` (job stories, 3 to 5 criteria, a pick and a backup, prices from the maker's page) changed for a public page: the reader is a kind of person, not one person; the result is a file in a repo; a second agent checks it before it goes live. Read `tool-evaluation` too if it is installed; this skill stands without it.

## Steps

1. **Name the reader and the need.** One sentence: "for a small team that wants to send short screen-and-camera videos to colleagues". Choose the need most people searching this category have; if the old page had a clear need, keep it; if you cannot tell, take one person or a small team on the cheapest paid plan. Write 1 to 3 job stories for yourself ("When…, I want…, so I can…"). Hard limits (platform, budget, team size) go in that sentence.
2. **Name the category as people search it** ("AI code editor", "Zapier alternatives"). Search that phrase and "best", "vs" and "alternatives" forms to see which names and questions come up. The title and the head-to-head headings use those words. Search results, most of them makers' own "best alternatives" posts, are for names and questions only: their prices are stale.
3. **List candidates widely, then cut.** 6 to 10 in the table, the 2 to 4 that matter most compared head to head. Include the well-known default, the cheapest or free one, and the open-source one where they exist. One line on any famous name left out; "not looked at" is an honest reason. Drop products that have shut down; say so if readers will look for them. A product that has been renamed or bought stays, under its new name with the old one beside it wherever people will search for it: "Old (now New)" in the title, description and headings, "New (was Old)" in the table.
4. **Set 3 to 5 criteria from the job stories,** and mark one as the key criterion. Price is always one, stated for the reader's scale ("5 people, monthly billing"). Where price depends on use (runs, credits, minutes), fix a workload too ("300 runs a month of a four-step workflow") and work each maker's price out for it. Generic rows (features, support, integrations) are a sign the reader is not yet clear.
5. **Collect the facts from the maker's own pages:** pricing page, docs, changelog, licence file, app store listing. Check whether a free plan may be used at work (the pricing page or the terms); for the pick and the free alternative; if neither says, list it as not checked. For each fact keep the link. Compare one named plan per product, the cheapest that meets the need (the free plan, if it does; then give the first paid plan beside it), and read its column in the maker's plan grid to the bottom: what that plan leaves out (top models, team seats, sharing) matters as much as its price. Never write a price or feature from memory: open the page today. Read the figure in the page's own words: if your web tool gives a summary, ask it for exact quotes, or fetch the page and search the text. Follow redirects and link the final address; a redirect to another product's site usually means a rename. Independent reviews may inform what to look at; they are not the source for a fact. What to do when a page is blocked, silent or contradicts itself: [references/page.md](references/page.md#hard-cases).
6. **Decide.** One pick for the named reader, with the reason in a sentence. Test the reason against every row: if the pick wins on price, does another option cost the same? If it wins on the key criterion, does its own cell show ✅? If another row ties or beats it on both, name what else decides it, or change the pick. Say what the pick does not give you. Then up to three "if you…" alternatives (free, open source, a different platform, a bigger team). Say what would change the pick. If two are close, say so and say what separates them.
7. **Write the page** over the old one (it stays in git history; if the pick differs from the old page's, say so in a sentence under "Our pick") to the shape in [references/page.md](references/page.md): pick first, criteria, head-to-heads, one table of every option, fine print, checked date and sources. 600 to 1,500 words of prose, not counting tables and fine print.
8. **Choose a hero image** (public domain or CC0 preferred, CC BY allowed, always credited). How: [references/page.md](references/page.md#hero-image).
9. **Get it checked by a fresh agent** that has the page and not your notes, using [references/check.md](references/check.md). It opens the maker's page for every price and claim. Fix what it finds; cut or mark "not confirmed" what cannot be confirmed. Nothing is published unchecked.
10. **Publish:** commit to a branch, merge to `main` only once checked, then run `scripts/check-live.py <folder>` a few minutes later. If the title or description changed, change them in `items.csv` too. A new folder also needs a row in `items.csv` and `scripts/publish.sh <folder>`.

## Rules

- **Say how we know.** We compare from published information and say so on the page. Never write or imply that we installed, used, tested or timed anything. First-hand notes already on an old page may be kept as a dated quote ("A note from the earlier version of this page, January 2025: …"); never add new ones.
- **Every price has a plan name, a currency, a billing period and the date checked.** Prices are in US dollars, billed monthly. Where a maker shows only the yearly rate, give it and write "billed yearly" in the cell; never show a yearly rate as if it were the monthly one. The date goes in the `Checked` heading and the frontmatter `date`.
- **Every fact that decides something links to the maker's page** it came from, in the cell or in the fine print.
- **No affiliate links, no tracking parameters** (`?ref=`, `?utm_…`, `?via=`). Link to the plain address. We take nothing from the makers, and the page says so.
- **Write as "we", plainly.** Lead with the answer. Round numbers as people say them. No hype words ("powerful", "robust", "seamless", "game-changing"), no maker's slogans. They/them for people.
- **Say what was not checked,** in one short list near the end.
- **Do not change a folder's name** (old addresses redirect to it) and do not rewrite the four pages Rufus worked himself (electric car guide, Web Analytics, E-book Readers, ChatGPT Atlas) beyond clear faults.

## Refreshing a page

Prices go stale in months. To refresh: run step 9's check on the live page, fix what changed, update `date` and the `Checked` heading, and note anything that changed the pick at the top ("Updated March 2027: …").

## Common mistakes

- A table and no pick, or a pick with no named reader.
- Prices from memory or from a review site; prices with no date; a "from $X" that is the annual rate shown as monthly.
- "We tested", "in our experience", "feels fast": claims nobody can check and we did not earn.
- Twelve criteria, so nothing stands out; or criteria copied from the makers' feature grids.
- Leaving out the famous default, so the reader cannot place the pick.
- A ❓ where the maker does say: the monthly price is often on the home page FAQ or the checkout page, not the pricing page.
- A difference claimed between two products from one maker's page alone (one says an empty check is free; so, it turned out, does the other).
- A paid plan's row marked down for the free plan's limits, or two tabs of one page (individuals, organisations) read as a contradiction.
- Skipping the second agent because the page "looks right". On the first pages the check found five or six faults on each, some of which changed the reason for the pick.
- A bare `<` or `{` in the text, which breaks the page (see the page reference).
