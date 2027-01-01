# Workflow automation: research for the remade page

Collected 1 January 2027. Every quote marked "1 Jan" was read that day from the linked page. Nothing was signed up for, bought or installed. "?" means not confirmed on a maker's page.

## Reader and search name

A team of up to five with no developer that wants a handful of workflows of three or four steps, running a few hundred times a month. For sums below: 400 runs × 3 actions = 1,200 actions a month. Search name: "workflow automation" / "Zapier alternatives"; title "Zapier alternatives: workflow automation compared".

## Candidates

Scored or priced: Activepieces (free, open source), Zapier (the default), Make, n8n (source-available), Pabbly Connect, Microsoft Power Automate, IFTTT, Zoho Flow, Integrately. Named only: Google Workspace Studio ("generally available with all Business and Enterprise Workspace plans", <https://workspace.google.com/studio/?hl=en>, 1 Jan), which is for teams already paying for Workspace; we did not read its connector list.

The old page missed Integrately and Google Workspace Studio, and left out Zoho Flow for want of prices (some are readable, below). Still left out: Workato and Tray (sales), Gumloop and Lindy (AI agent builders), Node-RED and Windmill (developer tools), Relay.app ("Relay.app shut down in September 2026", <https://relay.app/>, 1 Jan).

## Prices (US$ a month, for one login unless said)

| Product and plan | Monthly | Yearly ÷ 12 | Free plan | Quote | Source (read 1 Jan) |
|---|---|---|---|---|---|
| Activepieces Free | $0 | $0 | 1,000 runs, 5 users, unlimited flows | "1,000 credits a month… One credit runs a whole flow"; "Up to 5 users" | <https://www.activepieces.com/pricing.md> |
| Activepieces Plus | $20 flat | $16 flat | | "$16 flat per month, billed yearly, or $20 flat per month" | same |
| Zapier Professional (1.5K tasks, the smallest that covers 1,200) | $58.50 | $39 | 100 tasks, two-step only, 1 seat | embedded plan data: "Pro 1500", 5850 (month), 46800 (year). Page headline: "$19.99 /month, billed annually" for 750 tasks | <https://zapier.com/pricing> |
| Zapier Team (2K tasks, 25 users) | $103.50 | $69 | | embedded data "Team 2K" 10350 / 82800; "$69 /month, billed annually… 25 users" | same |
| Make Core | ? | ? ($9 read 26 Dec, billing period unconfirmed) | 1,000 credits, 2 active scenarios (26 Dec) | pricing page returned 403 today; not retried or worked round | old page; <https://www.make.com/en/pricing> |
| n8n Starter (2.5K runs) | €24 | €20 | none hosted (trial). Community Edition free, self-hosted | "20€ /mo, billed annually"; "2.5K workflow executions with unlimited steps"; €24 monthly from 26 Dec. No dollar price found | <https://n8n.io/pricing/> |
| Pabbly Connect Standard (10,000 tasks) | $19 | $16 | 100 tasks | `data-standard-price-usd` "19" (monthly), "16" (yearly); "You won't be able to access the team member feature in the monthly plans." | <https://www.pabbly.com/connect/> |
| Integrately Starter (2,000 tasks, 1 user) | ? | $19.99 | 100 tasks, 5 automations, single step, 15 min | "$19.99 per month, billed annually (saves 33%) 2,000 Tasks" | <https://integrately.com/pricing> |
| Integrately Professional (10,000, 1 user) | ? | $39 | | "$39 per month, billed annually (saves 20%)" | same |
| Integrately Growth (30,000, unlimited users) | ? | $99 | | "$99 per month, billed annually (saves 20%)" | same |
| Power Automate Premium | none shown | $15 a user; $75 for five (our sum) | Free licence: standard connectors only; 30-day trial | "$15.00 user/month, paid yearly" | <https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing> |
| IFTTT Pro (20,000 credits) | $7.99 | $5.49 | 1,000 credits, checks hourly | "$7.99 / month $65.88 billed annually"; credits per run ? | <https://ifttt.ai/plans> |
| Zoho Flow Standard (5,000 tasks) | ? | $25 | 100 tasks, 5 flows, 15 min | "The Standard plan starts at $25/month (billed annually) for 5,000 tasks/month, and the Professional plan starts at $41/month" | <https://www.zoho.com/flow/solutions/it-automation.html> (pricing page draws amounts by script) |
| Zoho Flow Professional (10,000) | ? | $41 | | as above | same |

Free plans that cover the reader: only Activepieces (400 runs under 1,000). Zapier's stops at two steps; Make counts steps (400 × 4 = 1,600 over 1,000); Zoho, Integrately and Pabbly stop at 100 tasks; IFTTT's cannot be worked out.

All run in a browser. Also: IFTTT has phone apps; Power Automate has desktop flows (Windows); Activepieces and n8n can be self-hosted.

## Proposed score (parts and weights fixed before totals were added)

| Part | Weight | 0 to 100 rule |
|---|---|---|
| Connects your apps | 50 | share of 25 everyday small-team apps with a ready-made connector in the maker's own directory (list fixed before checking) |
| Retries a failed step by itself | 15 | yes 100, no 0, on the plan scored |
| Emails you when a run fails | 15 | yes 100, no 0 |
| Five people can build and fix | 20 | yes on the plan priced 100, no 0 |

Price is not a part. Two parts were tried and dropped before scoring because they cannot be sourced for every product: **how often it checks for new data** (Make's is on the refused page; none found on a Pabbly page we could read) and **an error path of your own** (not stated for Pabbly or Integrately). Read so far for speed, if someone wants it back: Zapier 15 min free / 2 Pro / 1 Team (pricing page); Zoho 15 / 15 Standard / 5 Professional; Integrately 15 free / 5 Starter / 2 Professional; IFTTT 60 free / 15 Starter / 5 Pro (<https://ifttt.ai/docs/faq>); Activepieces "every 5 minutes" in a developer doc (<https://www.activepieces.com/docs/build-pieces/piece-reference/triggers/polling-trigger.md>).

### Parts per product

| Product, plan | Price (paid yearly) | Apps /25 | Retry | Email | Five | **Score** |
|---|---|---|---|---|---|---|
| Activepieces Free | $0 | 25 | yes | yes | yes | **100** |
| Activepieces Plus | $16 | 25 | yes | yes | yes | **100** |
| Make Core | $9 ? | 25 | yes | yes | yes ? | **100** |
| Pabbly Standard | $16 | 24 | yes | yes | yes | **98** |
| n8n Starter | €20, off the $ chart | 24 | yes | yes (you build it) | yes | **98** |
| Zapier Team | $69 | 25 | yes | yes | yes | **100** |
| Zapier Professional | $39 | 25 | yes | yes | no | **80** |
| Zoho Flow Professional | $41 | 22 | yes | yes | yes ? | **94** |
| Zoho Flow Standard | $25 | 22 | no | yes | yes ? | **79** |
| Power Automate Premium ×5 | $75 | 21 | yes | yes | yes | **92** |
| Integrately Growth | $99 | 25 | yes | yes | yes | **100** |
| Integrately Professional | $39 | 25 | yes | yes | no | **80** |
| Integrately Starter | $19.99 | 25 | no | yes | no | **65** |
| IFTTT | $0 / $5.49 | 23 | ? | ? | no | **left off** |

Tried with apps/retry/email/five at 40/20/20/20 and 60/10/10/20: Activepieces Free stays level at the top with Make and the team plans.

What the chart would say: Activepieces Free, $0, is level with the best; paying more buys nothing on these four things. **Weakness:** the score hardly separates the leaders (98 to 100 is a tie). The 25 apps are popular ones, so nearly everyone has them, and a connector's existence says nothing about how much it can do.

### Sources for the yes/no facts (read 1 Jan)

| Product | Fact and quote | Source |
|---|---|---|
| Zapier | Retry, paid only: "Autoreplay : If your Classic Zap errors, it will automatically retry the action" (listed as an upgrade from Free) | <https://help.zapier.com/hc/en-us/articles/32337438839565> |
| Zapier | Email: "Zapier will send notifications to your Zapier account email address by default" | <https://help.zapier.com/hc/en-us/articles/8496289225229> |
| Zapier | Seats: 1 Free, 1 Professional, 25 Team | <https://zapier.com/pricing> |
| Make | Retry: "Make automatically retries incomplete executions" for rate-limit, connection and timeout errors (storing incomplete executions must be on) | <https://help.make.com/automatic-retry-of-incomplete-executions.md> |
| Make | Email: "Make sends an email immediately when there is a warning or error" | <https://help.make.com/manage-your-email-preferences.md> |
| Make | Five: users can be invited to an organization; below the Teams plan "you can only have one team… and you can't manage roles". No user limit seen (our reading) | <https://help.make.com/organizations.md>, <https://help.make.com/teams.md> |
| n8n | Retry: pricing table "Automatic retries Included"; users "Unlimited" | <https://n8n.io/pricing/> |
| n8n | Email: error workflow, "you can, for example, send email or Slack alerts when a workflow execution errors" | <https://docs.n8n.io/build/flow-logic/handle-errors-gracefully.md> |
| Activepieces | Email: "Everyone in the project gets an email on failure" | <https://www.activepieces.com/product/workflow-builder> |
| Activepieces | Retry: "Auto retry reruns a failed step before giving up" (a per-step setting) | <https://www.activepieces.com/blog/activepieces-error-handling-retries-and-alerts> |
| Pabbly | Retry: "Set-up auto re-executions of failed and skipped steps in workflows." | <https://www.pabbly.com/connect/> |
| Pabbly | Email: errors "are communicated through email notifications sent to your registered address" | <https://www.pabbly.com/how-to-troubleshoot-errors-in-pabbly-connect-a-step-by-step-guide-2/> |
| Integrately | Retry: "Integrately will retry the step up to 5 times"; "You'll get one email about the error" if it still fails | <https://integrately.com/docs> |
| Integrately | AutoRetry is crossed on Starter, ticked from Professional; Starter and Professional "1 user", Growth "Unlimited" (icons read from the page's HTML) | <https://integrately.com/pricing> |
| Power Automate | Retry by default: "sends up to two retries at exponentially increasing intervals" (low-performance profile; more on premium) | <https://learn.microsoft.com/en-us/power-automate/limits-and-config> |
| Power Automate | Email: "Repair tips are sent to flow owners via email whenever a cloud flow fails." | <https://learn.microsoft.com/en-us/power-automate/fix-flow-failures> |
| Zoho Flow | Email: "automatic email notifications for events like execution failures" | <https://www.zoho.com/flow/features/monitor-troubleshoot-workflows.html> |
| Zoho Flow | "Auto rerun" is listed under Professional only; members with Owner, Admin and User roles, plan limit not stated | <https://www.zoho.com/flow/pricing.html>, <https://help.zoho.com/portal/en/kb/flow/user-guide/settings/general/articles/members-settings> (the second seen in search results; fetched page did not show its text) |
| IFTTT | Team plan "Coming soon". Help centre returned 403, so retry and failure email are unconfirmed | <https://ifttt.ai/plans> |

### App check

| App | Activepieces | Zapier | Make | n8n | Pabbly Connect | Integrately | Power Automate | Zoho Flow | IFTTT |
|---|---|---|---|---|---|---|---|---|---|
| Gmail | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Google Sheets | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Google Drive | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Google Calendar | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Google Forms | yes | yes | yes | no | yes | yes | no | no | yes |
| Slack | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Microsoft Teams | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Microsoft Outlook | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Microsoft Excel | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| HubSpot | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Salesforce | yes | yes | yes | yes | yes | yes | yes | no | no |
| Pipedrive | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Mailchimp | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Notion | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Airtable | yes | yes | yes | yes | no | yes | no | yes | yes |
| Trello | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Asana | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Stripe | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| QuickBooks | yes | yes | yes | yes | yes | yes | no | yes | yes |
| Xero | yes | yes | yes | yes | yes | yes | no | yes | yes |
| Shopify | yes | yes | yes | yes | yes | yes | yes | yes | no |
| WordPress | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Typeform | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Calendly | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Zoom | yes | yes | yes | yes | yes | yes | yes | no | yes |
| **Count of 25** | 25 | 25 | 25 | 24 | 24 | 25 | 21 | 22 | 23 |

"No" means not found in the directory under any name tried, not that the app cannot be reached (all offer webhooks or HTTP). Directories: <https://zapier.com/apps>, <https://apps.make.com/llms.txt>, <https://github.com/n8n-io/n8n/tree/master/packages/nodes-base/nodes>, <https://github.com/activepieces/activepieces/tree/main/packages/pieces/community>, <https://connect.pabbly.com/integrations/>, <https://integrately.com/integrations>, <https://learn.microsoft.com/en-us/connectors/connector-reference/>, <https://www.zohoflow.com/apps/>, <https://ifttt.ai/explore/services> (all 1 Jan). Power Automate's HubSpot, Notion and Shopify are "Independent Publisher" connectors and are counted; its only Xero one is a third party's niche connector and is not, nor is "QuickBooks Time". Pabbly's Outlook is its "Microsoft Office 365" entry. Working copy of the matrix with links: scratchpad `workflow-automation/apps.json`, script `scripts/apps.py` (temporary; copy into `data/` when the page is built).

## Published tests

- **BenchTruth** (<https://benchtruth.com/reliability>, updated 28 Dec 2026): run by one person; 21,594 runs in July 2026 and after; median delivery Make 1.01 s, n8n 1.11 s, Zapier 4.29 s, Pabbly 0.81 s (free tier, 72 runs); no silent failures on those. **Terms:** "licensed under Creative Commons Attribution 4.0" including the raw CSV (<https://benchtruth.com/license>), so quoting and a download are allowed with credit and a link; our CC0 would not cover their figures. It has affiliate links to Make. **Not a score part:** it covers none of Activepieces, Power Automate, Zoho, IFTTT or Integrately. Worth one sentence.
- Other 2026 "tests" found by search (thetoolchief, soloclientstack, automationatlas) disagree and give thin methods; nothing extracted.
- Makers' directory pages are used for yes/no facts only. Zapier's robots.txt allows `/apps/<app>/integrations`; no clause about scraping turned up in the text of its terms page we fetched (not a legal reading). Other makers' terms not read.

## What the old page gets wrong today

- Activepieces Plus: yearly rate $16 is missing.
- Zoho Flow "showed us plans but no amounts": $25 and $41 a month paid yearly are stated on a Zoho page.
- Pabbly: $16 a month paid yearly, which includes team members, is missing; $19 monthly with one person is right but puts it out for the wrong billing period.
- IFTTT Pro: $5.49 a month paid yearly is missing.
- Integrately is absent.
- The page is priced monthly; the new standard leads with yearly ÷ 12.
- Not rechecked today: connector counts, Make's figures, n8n's €24, Val Town and Pipedream notes, licences.

## Homepages for screenshots

<https://www.activepieces.com/> · <https://zapier.com/> · <https://www.make.com/> (refused our fetch today; may need to go without) · <https://n8n.io/> · <https://www.pabbly.com/connect/> · <https://integrately.com/> · <https://www.microsoft.com/en-us/power-platform/products/power-automate> · <https://www.zoho.com/flow/> · <https://ifttt.com/>
