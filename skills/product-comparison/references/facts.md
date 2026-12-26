# Collecting the facts

Every price, limit, licence and feature on the page comes from the maker's own site, opened on the day: pricing page, docs or help centre, changelog, the repository's licence file, the app store listing, the terms. A review, a comparison site, a search result or your own memory may tell you what to look for; none of them is a source.

## How to read a maker's page

- **Read the figure in the page's own words.** If your web tool returns a summary, ask it for exact quotes; for anything that matters, fetch the page itself (`curl -sL -A "DataHub (datahub.io)"`) and search its text and embedded data. Where the fetched page and the tool's summary disagree, the fetched page wins.
- **Read the chosen plan's column to the bottom, and any per-channel or per-device table too.** The cheapest plan that meets the need is the one to compare (the free plan, if it does, with the first paid plan beside it). What it leaves out (the top models, team seats, sharing, commercial use) belongs on the page.
- **Look beyond the pricing page** before writing ❓. Where a price is drawn by a script and is not in the page's HTML, try the home page FAQ, the help centre, the checkout page, the maker's own "X vs Y" posts, or `/pricing.md`. Limits are often in a docs article on plans. Do not call a maker's private API.
- **Follow redirects** and link the final address. A redirect to another product's site usually means a rename or a sale.
- **Check both sides of any difference you claim.** "A says an empty check is free" is a difference only if B's pages say otherwise.
- **For tools a team would use, check whether a free plan may be used at work,** on the pricing page or in the terms, for the pick and the free alternative. If they do not say, list it as not checked.
- **Tabs are not contradictions.** "Individuals" and "organisations" tabs give two prices for two buyers.
- If a site blocks you, wants a login or shows a CAPTCHA, do not work round it. Use another page on the maker's site, or mark the fact ❓.

## Hard cases

- **The pricing page shows a local currency, or hides the other billing period behind a switch.** Fetch the page itself (`curl -sL -A "DataHub (datahub.io)"`) and search its text and embedded data for the dollar and monthly figures. Say in the fine print where the figure came from. If you cannot find it, ❓.
- **You cannot tell which billing period a figure is for,** or the only figure is in another currency. Give what the page shows, in its own currency, with ❓ and a few words ("€24, billed monthly, as shown to us"). Do not convert.
- **Your web tool and the fetched page disagree.** The fetched page wins. A figure only the tool's summary gives is ❓.
- **Ticks in a plan grid are icons,** so the page text does not show which plan has which feature. Use the maker's help or docs article on plans, and look for prices in the page's embedded `offers` data.
- **The pricing page is blocked, but the maker's documentation gives the price.** Any page on the maker's own site counts. Use it, link it, and say under "What we did not check" that the pricing page itself could not be opened.
- **An app store listing shows several prices under one name,** with no billing period. Prefer the price the maker states in words (its site, or the app's description); otherwise give the range as listed, with ❓.
- **No maker page gives it.** Write "not shown" with ❓. Do not fill the gap from a review. If a rival's price is ❓, the pick cannot claim to be the cheapest: rest it on something else, or say so.
- **The maker's pages disagree** (two price tables, a feature list against a comparison grid). Give both figures with ❓, link both, and list it under "What we did not check".
- **A negative** ("no free plan", "not open source"). Makers rarely say what they lack. A maker's positive statement that rules it out is enough for ❌ ("Transcription always happens in the cloud" means not on the device). Otherwise write "Not stated" with ❓ unless a maker page says it (a licence file, a plan grid with the row unticked, a docs page). Where the maker plainly sells only one thing (a hosted service, with no download or licence anywhere on its site), "Hosted only" needs no ❓. If a column would be mostly ❓, or the same answer all the way down, drop the column and put the two or three real answers in the fine print.
- **A product on the old page has shut down, or dropped the product in question.** Say so in a short paragraph after the picks, with the date and a link to the maker's own notice. It does not go in the table.
- **A first-hand note on the old page.** Keep it as a dated quote only if the product still has the same name and owner and the note is clearly the page author's. Otherwise leave it in git history.
