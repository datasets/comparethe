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
- **The product is priced by use, not by plan** (storage, API calls, email sent). Give the named reader a concrete amount of use a month and work out each product's bill for it. Show the sum on the page (rate times amount), apply a free allowance only as the maker states it, and say which region and tier each rate is for and what the sum leaves out. Do not mix units: GB, GiB and TB are different, so convert and say so.
- **The maker publishes its prices in a file** (a price list, a `.md` or JSON version of the pricing page). A documented file on the maker's own site counts as the maker's page: link it and give its date. A private API that the page calls does not.
- **The maker's page shows today's rate and an announced new one.** Put in the table the rate a reader signing up from the page's date would pay, and give the other, with its date, in the fine print.
- **A rival is priced in another currency.** Show it in its own currency and do not rank it against the pick on price: say "the cheapest in dollars", not "the cheapest".
- **The pricing page serves another country's prices and no dollar figure is in its HTML.** Look for the maker's own guide or blog post that states its prices (search the maker's site only), fetch it, and link it beside the figure. If the guide gives a range and you infer which plan a figure belongs to, mark it ❓.
- **The maker sells only a prepaid term** ("$2.99 a month" meaning 48 months paid at once). Give the amount charged and the term, and mark the price 🟡 at best: it is not a monthly price.
- **A bare "$" that is not a US price.** A page served for another country can show dollars with tax included. Look for "includes GST", "includes VAT" or "prices vary by location" before trusting it, and use the maker's own guide if you find them.
- **Most makers lead with the yearly rate.** Show both in the cell ("$9/mo billed monthly; $4/mo billed yearly"), rank on one of them throughout, and say which.
- **Figures in the page's own HTML** (a `data-` attribute behind a billing switch, embedded JSON) count as the maker's page: say in the fine print where the figure was read. A separate script file or API the page calls does not.
- **The thing readers care about most cannot be read from a maker's page** (ease of use, how good the templates look). Choose criteria you can check, and say in the first lines of "What we did not check" that the page does not cover it.
- **A figure you worked out, not one you read** (a monthly price from a struck-through yearly total, "one editor" from a sentence about team members). It may go on the page only with ❓ and the words "our reading of", and the pick may not rest on it.
- **The famous default never prints its own price** (a free product everyone knows is free). Write what the maker's page does say, mark the price ❓, and do not give the cell a ✅.
