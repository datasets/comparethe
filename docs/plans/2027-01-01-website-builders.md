# Website builders: research for the remade page

Collected 1 January 2027. Every quote was read that day from the linked page unless it says otherwise. Nothing was signed up for, bought or installed. "?" means not confirmed on a maker's page.

## Reader and search name

One or two people setting up a small business or project site, a few pages and a blog on their own domain, who want to keep the bill low. Search name: "website builders"; title "Website builders compared: WordPress.com, Wix, Squarespace and more".

## Candidates

Priced: WordPress.com, Wix, Squarespace, Webflow, Framer, Ghost(Pro) (open source), Hostinger, Weebly. Named, not scored: WordPress self-hosted (open source; cost depends on the host), Google Sites (free), Jimdo (prices served in euros), GoDaddy Website Builder (its page returned 403), Carrd (one-page sites; no speed data).

The old page missed Google Sites, Jimdo and GoDaddy; it listed Weebly and Google Sites as "not looked at".

## Prices (US$ a month, one site on your own domain, maker's ads off)

| Product, plan | Monthly | Yearly ÷ 12 | Free plan | Limits and facts | Quote | Source (read 1 Jan) |
|---|---|---|---|---|---|---|
| WordPress.com Personal | $9 | $4 | yes, wordpress.com address | 6 GB; unlimited pages, posts, users | "$9 … $4 per month, billed every 12 months, excl. taxes"; "Unlimited pages, posts, users, and visitors"; "Monthly plans do not include a free domain name" | <https://wordpress.com/pricing/> |
| Wix Light | $24 | $17 | yes, with Wix ads and address | 2 GB; 2 collaborators; no payments | "Light $17 $24 … 2 GB 2" (dated maker article, monthly column headed "Monthly billing") | <https://www.wix.com/blog/wix-premium-plans> (plans page draws prices by script) |
| Squarespace Basic | $25 ? | $19 | none (trial) | 2 contributors; 1,000 pages | "$19 to $99 per month when billed annually, or $25 to $139 per month when billed monthly"; "2 contributors". That $25 is Basic is our reading; pricing page served in NT$ | <https://www.squarespace.com/blog/how-much-does-a-website-cost>, <https://www.squarespace.com/pricing> |
| Webflow Premium (Basic $15 has no CMS) | $39 | $25 | yes, no own domain | 20,000 CMS items; 1 full seat | "$25 /mo billed yearly"; page data `data-monthly-price="39"`; "For simple sites that don't need a CMS" (Basic) | <https://webflow.com/pricing> |
| Framer Basic | ? | $10 | yes, Framer domain | 30 pages, 1,000 CMS items; extra editor $20 | "$10 … per month"; "Additional editors are $20 / month, and viewers are free" | <https://www.framer.com/pricing> |
| Ghost(Pro) Starter | $18 | $15 | none (software is free to self-host) | 1,000 members; 1 staff user | page code `showAnnual ? '15' : '18'`; staff users row "1 3 15 Unlimited" | <https://ghost.org/pricing/> |
| Hostinger Premium | none | $1.99, **only as 48 months paid at once** | none | 20 GB; renews at $10.99 | "Today you pay $95.52 for 48 months. Renews at $10.99/mo for 12 months." | <https://www.hostinger.com/website-builder> |
| Weebly Professional (Personal $13 keeps Square ads) | $20 | $15 | yes, Weebly address | custom domain, ads off | "$15 /mo billed annually or $20 month-to-month"; "Remove Square Ads" ticked from Professional (read from the table's HTML) | <https://www.weebly.com/pricing> |
| Google Sites | $0 | $0 | free | custom domain allowed | "You can use a custom domain for a site published on Google Sites." | <https://support.google.com/sites/answer/9068867?hl=en> |
| Jimdo | ? (euros, VAT included) | ? | yes | | "Every price on this page includes VAT"; domain "€26 a year" after the first term | <https://www.jimdo.com/pricing/> |
| GoDaddy | ? | ? | ? | refused (403); not retried | | <https://www.godaddy.com/websites/website-builder> |

All are edited in a browser; phone editing apps were not checked.

## The number to plot

**Real-visitor speed by platform is published:** the HTTP Archive Technology Report gives, for each platform, the share of sites passing Google's Core Web Vitals (loading, responsiveness, layout stability) as measured from Chrome users. Month read: November 2026, mobile, all countries and ranks.

Source: `https://cdn.httparchive.org/v1/cwv?technology=<name>&geo=ALL&rank=ALL&start=latest` (1 Jan), the public API behind <https://httparchive.org/reports/techreport/landing>; code at <https://github.com/HTTPArchive/tech-report-apis>.

**Terms:** "CrUX datasets by Google are licensed under a Creative Commons Attribution 4.0 International License" (<https://developer.chrome.com/docs/crux/methodology>); the HTTP Archive code repositories are Apache 2.0. Quoting with credit and putting the figures in a download looks allowed, with credit to both and a note that our CC0 does not cover them. We found no separate licence statement for the Technology Report's data itself.

| Platform | Sites passing (mobile) | Passing / tested | Desktop |
|---|---|---|---|
| Jimdo | 93% | 16,600 / 17,763 | 86% |
| Duda | 86% | 32,213 / 37,606 | 88% |
| Wix | 82% | 128,871 / 156,757 | 89% |
| GoDaddy Website Builder | 82% | 875 / 1,067 | 78% |
| Webflow | 75% | 40,463 / 54,108 | 83% |
| Ghost | 75% | 2,106 / 2,827 | 66% |
| WordPress.com | 73% | 35,347 / 48,377 | 66% |
| Squarespace | 73% | 56,965 / 78,301 | 73% |
| Framer | 73% | 7,861 / 10,802 | 88% |
| Google Sites | 55% (too few to use) | 6 / 11 | 33% |
| WordPress (any host) | 51% | 1,213,622 / 2,398,535 | 55% |
| Hostinger Website Builder | 49% | 1,253 / 2,536 | 85% |
| Weebly | 41% | 6,275 / 15,312 | 55% |

Limits to say: it measures sites people built, so their pictures and add-ons count as much as the builder; all plans are mixed, including free ones; platforms are detected by software, which can miss or mislabel; desktop ranks differently.

## Proposed score (weights fixed before the speed figures were fetched)

| Part | Weight | 0 to 100 rule |
|---|---|---|
| Fast for real visitors | 40 | the mobile pass percentage itself |
| Your writing can leave with you | 25 | 100: maker documents exporting all posts to a file; 50: partial, or site files only, or maker pages disagree; 0: none stated or must stay on their servers |
| A second person can edit without paying more | 15 | yes 100, no or unconfirmed 0 |
| Room for a growing blog | 20 | 100: no cap on posts below 1,000; 0: capped |

| Product | Price (paid yearly) | Speed | Export | 2nd editor | Room | **Score** |
|---|---|---|---|---|---|---|
| WordPress.com Personal | $4 | 73 | 100 | 100 | 100 | **89** |
| Squarespace Basic | $19 | 73 | 50 | 100 | 100 | **77** |
| Ghost(Pro) Starter | $15 | 75 | 100 | 0 | 100 ? | **75** |
| Webflow Premium | $25 | 75 | 100 | 0 | 100 | **75** |
| Wix Light | $17 | 82 | 0 | 100 | 100 ? | **68** |
| Weebly Professional | $15 | 41 | 50 ? | 100 ? | 100 ? | **64** |
| Framer Basic | $10 | 73 | 50 | 0 | 100 | **62** |
| Hostinger Premium | $1.99 (48 months) | 49 | 0 | 0 ? | 100 ? | **40** |

Other weights: 25 each gives WordPress.com 93, Squarespace 81; speed 70 and the others 10 gives WordPress.com 81, Wix 77, Squarespace 76. WordPress.com leads both. On speed alone Jimdo, then Wix, lead and WordPress.com is mid-table: say so on the page.

What the chart would show: WordPress.com at $4 scores highest; only Hostinger is cheaper and it scores far lower. Paying more buys nothing here. Scores 75 and 77 are level.

### Sources for the yes/no facts (read 1 Jan)

| Product | Export | Second editor and room | Source |
|---|---|---|---|
| WordPress.com | "export your site's posts, pages, and comments" | "Unlimited pages, posts, users, and visitors" | <https://wordpress.com/support/export/>, <https://wordpress.com/pricing/> |
| Squarespace | "You can export certain content … into an .xml file" | "2 contributors"; "You can add up to 1000 pages" | <https://support.squarespace.com/hc/en-us/articles/206566687-Export-your-site-content>, <https://support.squarespace.com/hc/en-us/articles/206543087-Page-limits>, <https://www.squarespace.com/pricing> |
| Wix | "it needs to be hosted and operated on Wix's servers"; no content export seen | "2 site collaborators"; "up to 100 static pages … only the main pages count toward your quota, not the number of items" (that posts are uncapped is our reading) | <https://support.wix.com/en/article/exporting-or-embedding-your-wix-site-elsewhere>, <https://support.wix.com/en/article/cms-creating-unlimited-site-pages-with-a-dynamic-page>, <https://www.wix.com/plans> |
| Webflow | "Now you can export your CMS Collections as CSVs" (an old update post, about 2018-19); code export needs a paid Workspace and "Dynamic content … can't be exported" | Full seats: "Add more seats for a separate fee"; no free second editor is our reading | <https://webflow.com/updates/export-content-as-a-csv>, <https://webflow.com/pricing> |
| Framer | "You can download these files at any time" against "Framer does not offer HTML export for self-hosting" | extra editor $20; 1,000 CMS items | <https://www.framer.com/help/articles/porting-your-data-from-framer/>, <https://www.framer.com/help/articles/can-i-export-my-website-to-html-and-self-host-it/> |
| Ghost | "JSON and CSV exports available at any time from Ghost Admin" | 1 staff user; no post limit seen ? | <https://ghost.org/help/exports/>, <https://ghost.org/pricing/> |
| Hostinger | "Copy your text content" (by hand) | second editor not found; page limit not seen today | <https://www.hostinger.com/support/11767392-hostinger-ai-builder-manual-mode-moving-your-content/> |
| Weebly | "Download a zip file of your website for backup purposes" | "invite other people to edit your website" (plan not stated); post limit not seen | <https://www.weebly.com/app/help/us/en/topics/site-settings> |

## What the old page gets wrong today

- Hostinger Premium is now $1.99 a month, $95.52 for 48 months (the page says $143.52, which is now the price of the "Unlimited" plan).
- Ghost: $15 yearly and $18 monthly still shown; no change.
- Weebly was left out unread; it has dollar prices. Google Sites, free with your own domain, was not looked at and should at least be named.
- The page says nothing about speed, and a published measure exists.
- Framer: monthly price still not found.
- Not rechecked: WordPress.com domain price, Squarespace's 2% store fee.

## Homepages for screenshots

<https://wordpress.com/> · <https://www.wix.com/> · <https://www.squarespace.com/> · <https://webflow.com/> · <https://www.framer.com/> · <https://ghost.org/> · <https://www.hostinger.com/website-builder> · <https://www.weebly.com/> · <https://sites.google.com/> · <https://www.jimdo.com/>
