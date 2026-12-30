---
name: product-comparison
description: Writing or refreshing a public product comparison page for datahub.io/compare (the datasets/comparethe repo) — "X vs Y", "alternatives to X", "X prices compared" for readers in general, that opens on a price-against-quality chart wherever there is a number to plot and a table of every option, then says who should choose what, with open data, dated prices and sources, then an independent check against the makers' own pages and a reader's read. Use when asked to write, remake, refresh or fact-check a comparison page. Not for one person's own buying decision in chat (use tool-evaluation).
license: CC0-1.0
metadata:
  status: draft
  builds-on: https://github.com/rufuspollock/skills/tree/main/skills/tool-evaluation
---

# Product comparison

Turn a topic ("screen recorders") into a page a stranger can act on and check: who it is for, what to choose, why, every option in one table, each price with a date and a link to the maker's page. A list of names, or a feature table with no answer, is not a comparison.

**What makes these pages different is the data and the frontier.** Every figure is dated, linked and published as a file anyone can reuse. Wherever quality can be put as a number, the page opens on a chart of it beside price: the frontier (the options that nothing else beats for the same money or less), then ranked bars a reader can sort. A reader should see in ten seconds what paying more buys.

## Before you start

- **Nobody tests anything** unless a person asks for a trial ([references/trial.md](references/trial.md)), and then only once the page has passed its checks. Every fact is read from a maker's own page today. So the page can answer "which costs least and what does the plan include". It can say which works best only where somebody has published a test ([references/frontier.md](references/frontier.md)), and its title and criteria must fit that.
- **Three agents, not one.** You write. A fresh agent checks every claim against the makers' pages. Another fresh agent reads the page as a visitor and says whether it would act on it. The third is the real test: pages that passed the check have still failed it.
- **Length:** a powerful, concise top, then depth. Everything down to the notes on the scores stays under 800 words, with the chart or table starting within the first 60. Below it goes one short section per product with a picture of its homepage, linked to a page of its own ([references/product-pages.md](references/product-pages.md)). Longer text is welcome there: it helps readers who want more, and search.
- **A page on a new topic is not published by an agent.** Give it a folder named for the category in lower case with hyphens, leave it on `main` unregistered and say so; a person decides.
- **Do not rewrite the pages the repo's `AGENTS.md` lists as worked by a person.** For those, report clear faults of fact and add at most a dated note.

## Steps

1. **Name the reader and the need** in one sentence, hard limits included: "a team of up to five who send screen-and-camera videos by link, on Mac or Windows". Take the need most people searching the category have. Where the bill depends on size (people, emails, gigabytes), give the reader a number, chosen where the makers' free and cheapest plans divide; where it depends on something else (a deadline, a budget), give that.
2. **Name the category as people search it** and search it with "vs" and "alternatives", for names and questions only: prices in search results are stale. Name products in the title only if the page can price them; if the famous names publish no price and none is the answer, use the category form.
3. **List candidates widely, then cut** to 5 to 8 for the table. Include the well-known default, the cheapest or free one and an open-source one if there is one. Give one line to each famous name left out, with the honest reason ("not looked at", "its pages could not be read"). If the two or three names most people would search for cannot be read at all, stop and say so: a comparison without them is not worth publishing.
4. **Set 3 to 5 criteria** that a maker's page can answer, and mark the one that decides as key. Price is always one, for the reader's scale ("5 people, a month, paid yearly"), and is often the key one; where every option costs the same (all free), say so in a line and drop the column. If what readers care about most cannot be read anywhere (picture quality, ease of use), say so first in the notes.
5. **Look for the number to plot,** before settling the answer: published tests, measurable specs and yes/no facts that cover most of the table. [references/frontier.md](references/frontier.md) says where to look, what counts and how to draw it. Search for "<category> benchmark" as well as the makers' pages. The normal case is our overall score: the two to four things that matter most, each sourced, weighted into one figure out of 100, with the parts and weights shown. Use one test on its own only if it covers most of what "good" means. Where a product has a free and a paid version that differ, plot both. If there is nothing sourced to plot, the page has no chart and says nothing about it.
6. **Write the outline first,** from the names your searches gave and one pass over the makers' pricing pages, about a page long, in `docs/plans/<date>-<folder>.md`: the reader's question; the criteria pool, sorted into "makers' pages answer it", "only trying answers it" and "left out, and why"; the 3 to 5 chosen; the table of the 5 to 8 options with ❓ where you have not read far enough; the number to plot, or "none found" and where you looked; where the answer is heading; what an old page gets wrong. Download, install and run nothing at this stage. Show it to whoever asked and carry on, unless they asked to approve it.
7. **Collect every fact from the maker's own pages, opened today,** and keep the link: [references/facts.md](references/facts.md). One named plan per product, the cheapest that meets the need, read to the bottom of its column. Confirm each feature for that plan, not for the product.
8. **Decide.** Give one answer for the named reader: a pick, or a choice of two or three with the question that tips it. Then test it:
   - No row may tie or beat it on price and on the key criterion. If one does, name what else decides it and make that a criterion with a column, or change the answer. The extra criterion must be something the reader in step 1 would ask for, checkable on every maker's page; if the only one you can find is drawn around the pick, the honest answer is a choice of two or three and what tips it.
   - If the page has a chart, the pick is on the frontier, or the page says in one line what the chart leaves out that decides it (privacy, a phone app). A gap smaller than the test's own margin is a tie: say so and let price decide.
   - It may not rest on a ❓ or on anything in the notes. If a rival's price is ❓, the pick cannot claim to be the cheapest; "the cheapest we could confirm" names the cheaper rows it could not confirm. A pick moved to a new product needs that product read as closely as the one it replaced.
   - The criterion marked "(the key one)" is the one that decided. If the answer changes, move the mark.
   - The price in the pick is the whole price for the named reader: if something they need (a domain, a second seat, an add-on) costs extra, say what.
   - If the way out you offer ("if you would never run a server, choose B") is one most readers would take, B is the answer or the page is a choice of two: write it that way in the pick line and the description.
   - Where a reader may use several options at once (places to launch, places to post), answer "which first" and say so.
   - Say what the pick does not give you, up to three "if you…" alternatives, and what would change it.
9. **Write the page,** short, to the shape in [references/page.md](references/page.md), with a credited, openly licensed hero image if one is quick to find.
10. **Check your own page before handing it over:** each mark against the legend above the table; every sum and unit; the word count; every ❓ and every "not checked" line tried once more on another page of the maker's.
11. **Get it checked by a fresh agent** given only the page and the checker's brief in [references/check.md](references/check.md). Fix what it finds. If the answer or more than a handful of cells change, or it said "not ready", send it back to the same checker with the second-pass brief (a fresh checker with the full brief, if the first cannot be resumed).
12. **Get it read by another fresh agent** as a visitor, with the reader's brief in the same file. A reader who would act "as a trial only" or "no" has not passed: make the one change it asks for, or say on the page why you cannot. Whatever you change after either report, the answer, a fact, a mark, the title or the description, goes back to the checker for a second pass, and a changed answer goes to a fresh reader too: a repair is where a new unearned claim comes in. Stop after two rounds. If the checker still says "not ready" or the second reader still would not act, do not merge; report what is missing.
13. **Publish** only when the checker says ready and a reader would act: [references/page.md](references/page.md#publishing).

## Rules on every page

- **No disclaimers.** No "how this page was made", no "AI agents", no note about the byline. Say in one short line where the scores and prices come from and when. Never write or imply that we installed, used, tested or timed anything, except results from a recorded trial, labelled as such.
- **Round like a person.** 85%, not 84.8%; $85, not $84.99; "about 2,000 words". Exact values go in the data file. Then check the rounding does not turn a tie into a win: say which gaps are too small to matter.
- **Claim nothing about ourselves that nobody has confirmed** ("independent", "we take no money from makers"). If DataHub, Datopian, Flowershow or anything else its people have a hand in appears on a page, say so beside its name.
- **Every price has a plan name, a currency, a billing period and the date checked.** US dollars a month. For a subscription the main figure is the yearly plan divided by 12, labelled "paid yearly"; give the pay-by-the-month price too.
- **Give the figures as open data:** `data/<name>.csv` in the page's folder, one row per product with its source links and date checked, plus `data/datapackage.json` (in `data/`, not beside `README.md`: there DataHub shows its title and description in place of the page's). Page and file must agree.
- **Every fact that decides something links to the maker's page** it came from. No affiliate links or tracking parameters.
- **❓ means "not confirmed on a maker's page".** Never ✅ on a guess, and never a ❓ where the maker does say somewhere.
- **Say where a figure is, never what happened to us.** "From its comparison page" is a source. "Refused our request", "shown to us in yen" and "drawn by script" are a log: the reader cannot see any of it. One plain clause in the notes is enough.
- **Write as "we", plainly.** Lead with the answer. Round numbers. No hype words or makers' slogans. They/them for people.

## Refreshing a page

Prices go stale in months; a page with sale prices or an announced price change, in days.

1. Give the live page to a fresh checker with the checker's brief: it re-reads every maker's page and reports what is wrong or out of date, and retries each "not checked" line once.
2. If nothing a maker's page contradicts was found, change nothing, dates included: the page still says when it was last read in full.
3. Otherwise fix only what the report found, from the maker's page, without rewriting. Set `date`, the date in the prices line, and the month in the description to the day of the check; keep `created`. Keep the description in step in `items.csv`, and any file in the page's `data/` folder in step with the figures.
4. If the pick, an alternative or the pick's price changed, say so in one dated line under the pick ("Updated 3 March 2027: …") and send the page to the same checker for a second pass; a changed pick also goes to a fresh reader. A refresh of a registered page may then be merged by an agent.
5. If the answer no longer holds and cannot be repaired in a few cells, remake the page from step 1, keeping the folder, `created` and the hero image.

[test-log.md](test-log.md) records what went wrong on each page made so far and what changed here because of it.
