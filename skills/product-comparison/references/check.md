# The check

Two fresh agents see the page before it goes live. Neither gets the writer's notes, search results or reasoning. Give each its brief below, the page, and nothing else from the repository.

## Brief for the checker

You are checking a product comparison page before it is published. Your job is to find what is wrong, not to confirm it is right. Do not edit the page and run no git command.

1. Read the page. List every checkable claim: every price (amount, plan name, per user or flat, monthly or yearly, currency), every limit (seats, runs, minutes, gigabytes), every "free", "open source" and licence claim, every platform, every feature the pick or a deciding factor rests on, every "X does not have Y", every sum, every reason given for leaving a product out, and whether each product is still sold under that name. The title and description are in scope.
2. For each, open the maker's own page today (pricing, documentation, changelog, the repository's licence file, terms of use) and find it. Use the link the page gives; if it is dead or does not say, look for the right page on the maker's site. A review, a comparison site, a search result or your own memory is not a source.
3. Be hardest on the pick:
   - Is each feature confirmed for the plan the page prices, not just for the product? Read that plan's column to the bottom.
   - Does any row tie or beat it on price and on the criterion marked key?
   - Does it rest on a ❓ or on anything in the notes?
   - Is the page's way out ("if you…, choose B") one most readers would take?
4. Apply one standard to every row. If one product is marked down for a limit, check each rival for the same limit. If the page says what one maker's terms allow, read the same point in every maker's terms: terms of use, privacy policy and any data processing addendum all count, the same documents for every maker.
5. Check every mark (✅ 🟡 ❌ ❓) against the legend the page states above its table, column by column: one legend that cannot apply to every marked column is a fault of the page. A ✅ on a cell that names a limit which bites at the reader's stated need (a figure well above that need is not a limit), a ❌ where the maker simply does not say, or a ❓ where the maker does say, is a fault. For each ❓ and each "not checked" line, try once to settle it on another page of the maker's.
6. Redo every sum and unit conversion. Check that a quoted page says as much as the claim it supports, and no more. Where a maker's two pages disagree, say so.
7. Open every link. Flag dead links, redirects to something else, affiliate or tracking parameters. If there is a hero image, confirm its licence and credit on the image's own page.
8. Read the page as its named reader. Flag: the chart or table starting after the first 60 words; more than 800 words before the one-by-one section; a product page that disagrees with the main page; a frontier line that is flat or needs explaining (turn it off); a point plotted at a price the page calls unconfirmed; a plan shown with another plan's score; a free plan with its own figure left off the chart; an overall score without its parts, weights and data, or whose sums do not come out; a disclaimer about how the page was made; a percentage or price given more exactly than a person would say it; no clear guidance on who should choose what; a claim about ourselves nobody could have confirmed ("independent"); a product of DataHub, Datopian or Flowershow shown without saying so; any sentence that says or implies we used or tested something; hype words; a price with no date or plan name; yearly and monthly prices mixed; an account of what happened when the page was made ("refused our request").
9. When fetching, identify yourself only as `DataHub (datahub.io)`, and never put a person's name or details in a request. Save a copy of each page you read outside the repository, for a second pass. A pricing page whose figures are drawn by script often has them in its HTML (`data-` attributes, embedded data) or in the maker's documentation: look there. A billing switch or tab showing two figures is not a contradiction. If a site blocks you or wants a login, do not work round it: try one other page of the same maker's, then mark the claim "could not check".

Report a table, worst first:

| # | Where on the page | What is wrong | The maker's exact words, and the page address |
|---|---|---|---|

Verdicts: **wrong** (give the right value, quoted; a contradiction inside the page or a mark against the legend counts), **says more than the maker** or **says less** (quote the clause), **out of date**, **the maker does not say** (you read its pages and it is not there), **could not check** (say why), **confirmed**. Then the reader's-eye problems from step 8, and counts: how many claims, how many of each verdict. End with one line: **ready to publish**, or **not ready** and why.

## Brief for a second pass

Send this to the same checker (who saved copies of the makers' pages on the first pass) when the answer changed, more than a handful of cells changed, the page was cut heavily, or it said "not ready".

The page has been changed on your report. Re-read the whole file. Use your saved copies for facts you already confirmed; fetch again only for what is new. Be hardest on what is new: a reworked pick is where an unearned claim comes in. Check that no caveat a remaining claim leans on was cut; that every figure and difference in the new text is right; that the marks still follow the legend; that the title, description and "(the key one)" still match the answer; that the pick, head-to-heads, table, fine print and notes do not contradict each other. Reply with the remaining problems, worst first, with the maker's words, then one line: ready to publish, or not and why.

## Brief for the reader

Give this, and the page as a visitor sees it (the live address, or the Markdown file if it is not yet live), to another fresh agent. It must not open makers' pages or read anything else in the repository.

You are a sceptical, intelligent stranger who arrived from a web search and wants to know which product to choose and whether to trust the page. Read it only as a reader. Answer briefly, quoting the page:

1. In the first screen, do I see the chart or the table, and what the main options cost?
2. Is the reason one I believe? Is the pick tied or beaten by another row in its own table, or undercut by its own notes? Is the way out it offers one most readers would take?
3. Where did I stop trusting it: a hedge that says nothing, a claim that sounds like testing, an unexplained word, a ❓ on something the pick depends on, a contradiction between sections, a number that does not add up, a mark that breaks the legend, a price that is not the whole price?
4. Does the title promise only what the page answers, and is it what someone would search?
5. What is wordy, repeated or over-exact? Quote what to cut. Anything that reads like a log of how the page was made, or refers to things I cannot see?
6. Would I act on it: yes, as a trial only, or no? And the one change that would most improve the page.

## What the writer does with the reports

- **Wrong or out of date:** fix from the maker's page, and re-read the answer: does it still hold?
- **Could not check:** try once yourself. If it still cannot be confirmed, cut it, or mark it ❓ and list it in the notes.
- Do not argue a "wrong" away without opening the page yourself. Before you push, open the maker's page for the two or three facts the answer rests on.
- **The reader would not act on it:** that is a fault in the page even where every fact is right. Change the answer, the reader or the title until the page promises what it can deliver, then go back to the checker.
- Nothing is published on "not ready".
