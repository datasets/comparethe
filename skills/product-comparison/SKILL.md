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

The method is `tool-evaluation` (job stories, a few criteria, a pick and a backup, prices from the maker's page) changed for a public page: the reader is a kind of person, not one person; the result is a file in a repo; a second agent checks it before it goes live. This skill stands without `tool-evaluation`.

## Steps

1. **Name the reader and the need** in one sentence, hard limits included: "a team of up to five who send screen-and-camera videos by link, on Mac or Windows". If the answer depends on the platform, narrow the reader to one or give a pick for each. Take the need most people searching the category have; keep the old page's if it had a clear one. Where the bill depends on size (people, responses, emails, gigabytes), give the reader a number, and choose it where the makers' free and cheapest plans divide, not where one product happens to win. Write 1 to 3 job stories for yourself.
2. **Name the category as people search it** ("AI code editor", "Zapier alternatives") and search it with "best", "vs" and "alternatives". The results are for names and questions only; their prices are stale. The title and head-to-head headings use those words. Promise in the title only what the page can answer: where quality decides and nobody tested it (AI tools, editors, recorders), title the page "A vs B vs C" or "…: prices and limits compared", not "What is the best…".
3. **List candidates widely, then cut** to 5 to 8 for the table, with the pick compared head to head against its one or two closest rivals. Include the well-known default, the cheapest or free one and the open-source one. Give one line to each famous name left out ("not looked at" is an honest reason) and to each that has shut down. A renamed product stays: "Old (now New)" in the title and headings.
4. **Set 3 to 5 criteria from the job stories** and mark one as key. Price is always one, for the reader's scale ("5 people, billed monthly"); where price depends on use, fix a workload too ("300 runs a month of a four-step workflow"). Generic rows (features, support, integrations) mean the reader is not yet clear.
5. **Collect every fact from the maker's own pages, opened today,** and keep the link: [references/facts.md](references/facts.md). Never from memory, a review or a search result. One named plan per product, the cheapest that meets the need, read to the bottom of its column: what it leaves out matters as much as its price.
6. **Decide.** One pick for the named reader, with the reason in a sentence. Test the reason against every row: if another option ties or beats the pick on price and on the key criterion, name what else decides it or change the pick. Say what the pick does not give you. Add up to three "if you…" alternatives and what would change the pick. If two are close, say so, and if nothing you can read separates them, name both and say what would tip it: a near-tie dressed as a pick is the fault readers catch first. The pick may not score worse than a rival of the same price on the criterion you marked as key; if it does, the key criterion or the pick is wrong. Do not rest the pick on something listed under "What we did not check".
7. **Write the page** over the old one, to the shape in [references/page.md](references/page.md): who it is for and how it was made, the pick, criteria, one or two head-to-heads, one table of every option, short fine print, what we did not check, the date checked. Keep it to a six-minute read: about 1,300 words in all, tables and fine print included. What does not bear on the pick or an alternative stays out. Read it once as a stranger from a search: no word they would not know left unexplained, and no account of our fetching (a refused request, a page in yen, a script-drawn price) in the body; one plain clause in "What we did not check" is enough.
8. **Choose a hero image,** public domain or CC0 first, always credited: [references/page.md](references/page.md#hero-image).
9. **Get it checked by a fresh agent** that has the page and not your notes: [references/check.md](references/check.md). It opens the maker's page for every price and claim. Fix what it finds and re-read the pick. Nothing is published unchecked. Then have another fresh agent read it as a visitor would, without the makers' pages, and say whether it would act on the pick.
10. **Publish.** Commit to a branch; merge to `main` only once checked (a push republishes within a minute); run `scripts/check-live.py <folder>` a few minutes later. If the title or description changed, change them in `items.csv` too. A new folder also needs a row there and `scripts/publish.sh <folder>`.

## Rules

- **Say how the page was made,** in the standard line near the top: AI agents compared the products from the makers' published pages, a second agent checked it, nobody tested anything, and the byline is the publishing account, not an author. Never write or imply that we installed, used, tested or timed anything. A first-hand note on an old page may be kept as the earlier author's dated quote only if it bears on the choice; otherwise leave it in git history. Never add new ones, and do not tell the reader about "the earlier version of this page": they cannot see it.
- **Claim nothing about ourselves that nobody has confirmed** ("we take no money from makers", "independent", "unbiased"). If DataHub, Datopian, Flowershow or anything else Rufus or DataHub has a hand in appears on a page, say so beside its name.
- **Every price has a plan name, a currency, a billing period and the date checked.** US dollars, billed monthly; where a maker shows only the yearly rate, write "billed yearly" beside it. The date goes in the `Checked` heading and the frontmatter `date`.
- **Every fact that decides something links to the maker's page** it came from.
- **No affiliate links, no tracking parameters** (`?ref=`, `?utm_…`, `?via=`).
- **Write as "we", plainly.** Lead with the answer. Round numbers as people say them. No hype words, no makers' slogans. They/them for people.
- **Say what was not checked,** in one short list near the end.
- **Do not rename a folder** (old addresses redirect to it), and do not rewrite the four pages Rufus worked himself (electric car guide, Web Analytics, E-book Readers, ChatGPT Atlas) beyond clear faults.

## Refreshing a page

Prices go stale in months. Run step 9's check on the live page, fix what changed, update `date` and the `Checked` heading, and say at the top if the pick changed ("Updated March 2027: …").

## Common mistakes

- A table and no pick, or a pick with no named reader.
- A page twice as long as it needs to be: three head-to-heads, fine print on every plan of every product, a list of sources already linked above.
- A price from memory or a review; a price with no date; a yearly rate shown as monthly.
- "We tested", "in our experience", "feels fast": claims we did not earn.
- A pick whose stated reason another row also meets.
- Leaving out the famous default, so the reader cannot place the pick.
- One pick for a reader on two platforms when a different product wins on one of them: name both in the pick line and the description.
- Cutting for length and losing a caveat a claim still leans on: why the pick beats its nearest rival, why a product was left out, an unpriced rival that might undercut "cheapest". After a heavy cut, send the page back to its checker.
- A ❓ where the maker does say, somewhere other than the pricing page.
- A fact-checked page nobody read as a reader. The first nine pages passed their checks, and a fresh reader still would not act on four of the picks: each was undercut by its own table or fine print.
- Skipping the second agent because the page "looks right". On the first six pages the check found one to six faults each, and on most of them one changed the argument for the pick.
