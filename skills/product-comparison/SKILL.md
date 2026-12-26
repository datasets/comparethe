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

1. **Name the reader and the need** in one sentence, hard limits included: "a team of up to five who send screen-and-camera videos by link, on Mac or Windows". Take the need most people searching the category have. If the answer depends on the platform, narrow the reader or give a pick for each. Where the bill depends on size (people, emails, gigabytes), give the reader a number, chosen where the makers' free and cheapest plans divide. Write 1 to 3 job stories for yourself.
2. **Name the category as people search it** ("AI code editor", "Zapier alternatives") and search it with "best", "vs" and "alternatives", for names and questions only: prices there are stale. Use those words in the title and headings, and promise only what the page can answer. Where quality decides and nobody tested it, title the page "A vs B vs C" or "…: prices and limits compared", not "What is the best…".
3. **List candidates widely, then cut** to 5 to 8 for the table, with the pick compared head to head against its one or two closest rivals. Include the well-known default, the cheapest or free one and the open-source one. Give one line to each famous name left out ("not looked at" is an honest reason) and to each that has shut down. A renamed product stays: "Old (now New)" in the title and headings.
4. **Set 3 to 5 criteria from the job stories** and mark one as key. Price is always one, for the reader's scale ("5 people, billed monthly"); where price depends on use, fix a workload too ("300 runs a month of a four-step workflow"). Generic rows (features, support, integrations) mean the reader is not yet clear.
5. **Collect every fact from the maker's own pages, opened today,** and keep the link: [references/facts.md](references/facts.md). Never from memory, a review or a search result. One named plan per product, the cheapest that meets the need, read to the bottom of its column: what it leaves out matters as much as its price.
6. **Decide.** One pick for the named reader, with the reason in a sentence, what it does not give you, up to three "if you…" alternatives and what would change the pick. Test the reason against every row. The pick may not tie or lose to a same-price rival on the key criterion unless you name what else decides it, and that must be a criterion with its own column. It may not rest on anything under "What we did not check". If nothing you can read separates two, name both and say what tips it: a near-tie dressed as a pick is the fault readers catch first.
7. **Write the page** over the old one, to the shape in [references/page.md](references/page.md): who it is for and how it was made, the pick, criteria, one or two head-to-heads, one table of every option, short fine print, what we did not check, the date checked. Keep it to a six-minute read: about 1,300 words in all, tables included. What does not bear on the pick or an alternative stays out. Read it once as a stranger from a search: no unexplained word, and no account of our fetching in the body.
8. **Choose a hero image,** public domain or CC0 first, always credited: [references/page.md](references/page.md#hero-image).
9. **Get it checked by a fresh agent** that has the page and not your notes: [references/check.md](references/check.md). It opens the maker's page for every price and claim. Fix what it finds and re-read the pick; if the pick or many cells change, send it back. Then have another fresh agent read it as a visitor would, without the makers' pages, and say whether it would act on the pick. Nothing is published unchecked.
10. **Publish.** Commit to a branch; merge to `main` only once checked (a push republishes within a minute); run `scripts/check-live.py <folder>` a few minutes later. If the title or description changed, change them in `items.csv` too. A new folder also needs a row there and `scripts/publish.sh <folder>`.

## Rules

- **Say how the page was made,** in the standard line near the top: AI agents compared the products from the makers' published pages, a second agent checked it, nobody tested anything, and the byline is the publishing account, not an author. Never write or imply that we installed, used, tested or timed anything. A first-hand note on an old page stays only as the earlier author's dated quote, and only if it bears on the choice. Do not tell the reader about "the earlier version of this page": they cannot see it.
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
- A pick whose stated reason another row also meets, or one pick for a reader on two platforms where a different product wins on one.
- A price from memory or a review; a price with no date; a yearly rate shown as monthly.
- "We tested", "in our experience", "feels fast": claims we did not earn.
- Leaving out the famous default, so the reader cannot place the pick.
- A page twice as long as it needs to be; or one cut for length that lost a caveat a claim still leans on.
- A pick with a way out that most readers will take ("if you would never run a server, choose B"): then the answer is a fork, so write it as one, in the pick line and the description.
- A criterion marked key that is not what decides. If price decides, price is the key one.
- A price that is not the whole price: a domain, a licence or a host product the plan needs.
- A marking rule stated above the table and broken in the cells below it.
- Skipping the check because the page "looks right", or the reader's read because the check passed. On the first nine pages the check found one to six faults each, and a fresh reader then would not act on four of the picks; repairing those, three picks changed.
