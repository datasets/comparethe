# Lifecycle email platforms: facts for the remake

Read on 1 January 2027 from the makers' own pages, fetched with curl unless a line says "from search". ❓ means not confirmed on a maker's page today. Working notes, not page text.

**Reader:** a small company with an online product and 5,000 contacts who wants welcome and onboarding emails that react to what each person does in the product, plus the occasional newsletter. About 25,000 emails a month. Price is the cheapest plan that meets that need, in US dollars.

## What stands out

- **Likely pick: Loops Growth, $49, by the score as fixed.** It is the cheapest single plan with a confirmed price that scores 100.
- **Bento is the decision to make.** Its marketing plan ($29) scores 85, because app email is a separate product. Add that product ($5) and one Bento account does all six things for $34. The fixed wording is "on that same plan", so the strict score is 85; if the page counts two products from one maker, Bento at $34 is the pick and beats Loops on price.
- **Many options score 100, so the score does not separate the best tools.** Price, and how each maker counts people, do.
- **Dittofeed has closed its hosted service** (31 October 2026) and its company is winding down. Its pricing page still shows $75 a month. Drop it.
- **Present page's Brevo price is far too low for this reader:** $18 a month buys 5,000 emails and 500 contacts. At 25,000 emails it is $79, or $71 paid yearly.
- Kit, Klaviyo and ActiveCampaign prices at 5,000 contacts are drawn by script and could not be confirmed. Encharge's site refused the request.

## Scores

| Option | US$ a month, paid yearly ÷ 12 | Paid monthly | Event 20 | Branch 20 | Newsletter 15 | App email 15 | A/B 15 | Goal 15 | **Score 40/30/30** | 34/33/33 | 60/20/20 | Note |
|---|---|---|---|---|---|---|---|---|---:|---:|---:|---|
| Bento, Marketing Platform + Transactional Email | $34 ($29 + $5) | $34 | yes | yes | yes | yes | yes | yes | **100** | 100 | 100 | Two products; beyond the fixed wording |
| Loops Growth | $49 | $49 | yes | yes | yes | yes | yes | yes | **100** | 100 | 100 | No yearly price shown |
| Customer.io Flex | $139 at most | $139 at most | yes | yes | yes | yes | yes | yes | **100** | 100 | 100 | By use; about $79 if 2,000 of the 5,000 are active |
| Userlist Professional | $279 | $349 | yes | yes | yes | yes | yes | yes | **100** | 100 | 100 |  |
| Drip | $89 | $89 | yes | yes | yes | yes | yes | yes | **100** | 100 | 100 | No yearly price shown; app email rests on a 2024 release note |
| Klaviyo Email | ❓ | ❓ | yes | yes | yes | yes | yes | yes | **100** | 100 | 100 | Price at 5,000 not in the page; each app email needs approval |
| Encharge Premium | could not read | could not read | yes | yes | yes | yes | yes | yes | **100** | 100 | 100 | Help pages only |
| Bento, Marketing Platform alone | $29 | $29 | yes | yes | yes | no | yes | yes | **85** | 84 | 90 | No yearly price shown; app email is a separate product |
| Brevo Standard, 30,000 emails | $71 | $79 | yes | yes | yes | yes | yes | no | **85** | 84 | 90 | 100 if its conversion reports are on this plan ❓ |
| ActiveCampaign Plus | $145 ❓ | ❓ | yes | yes | yes | no | yes | yes | **85** | 84 | 90 | Price from a February 2026 page; app email is an add-on |
| Mailchimp Standard + Transactional block | $120 ($100 + $20) | $120 | yes | yes | yes | yes | yes | no | **85** | 84 | 90 | Two products; 100 if store-only conversions counted |
| Encharge Growth | could not read | could not read | yes | yes | yes | no | yes | yes | **85** | 84 | 90 | Help pages only |
| Userlist Basic | $119 | $149 | yes | yes | yes | yes | no | no | **70** | 67 | 80 | Branching not listed plan by plan ❓ |
| Resend, Marketing Pro + free Transactional | $40 | $40 | yes | yes | yes | yes | no | no | **70** | 67 | 80 | Two products; $60 if automation emails use the transactional allowance ❓ |
| Plunk (hosted) | €25 | €25 | yes | yes | yes | yes | no | no | **70** | 67 | 80 | Euros only; not ranked against dollars |
| Mailchimp Standard | $100 | $100 | yes | yes | yes | no | yes | no | **70** | 67 | 80 |  |
| ActiveCampaign Starter | $79 ❓ | ❓ | no | yes | yes | no | yes | yes | **65** | 67 | 60 | No custom event tracking; 5 actions an automation |
| Mautic (own server) | free software | free software | no | yes | yes | yes | yes | no | **65** | 67 | 60 | 85 if an API call that adds a person to a campaign counts as an event |
| Resend, Marketing Pro alone | $40 | $40 | yes | yes | yes | no | no | no | **55** | 51 | 70 | App email is a separate plan |
| Mailchimp Essentials | $75 | $75 | yes | no | yes | no | yes | no | **50** | 50 | 50 | Conditional split needs Standard |
| Kit Creator | ❓ | ❓ | no | yes | yes | no | yes | no | **50** | 50 | 50 | 70 if a tag added by the API counts as an event |
| Kit Free | $0 | $0 | no | no | yes | no | yes | no | **30** | 33 | 20 | Up to 10,000 subscribers; no sequences |

Sums: each part is all or nothing. In the other two weightings the two halves of each heading keep equal shares (34/33/33 is 17+17, 16.5+16.5, 16.5+16.5). Halves round up.

**The leaders do not change under any weighting.** The full-mark options stay level on 100, and Loops stays the cheapest single plan among them. Those missing only one of the four 15-point parts move between 84 and 90.

**On the frontier, confirmed dollar prices only:** strictly, Kit Free (30, $0), Bento marketing alone (85, $29), Loops (100, $49). If two products from one maker count, Bento with app email (100, $34) replaces Loops. Everything else with a confirmed dollar price is beaten. Plunk (70, €25) is priced only in euros, so it cannot be placed without a conversion.

### How the parts were read

- **Event:** the app sends a named event and that starts the sequence. Kit and Mautic start one when the app changes a tag or adds the person by API, which is not quite the same; they are scored no, with the other total in the note. This is the one place where the definition needs a decision.
- **Branch:** the path divides on a person's details or behaviour.
- **App email on the same plan:** an add-on billed separately is no for the plan. Where the same maker sells app email separately at a clear price, a second row marked "two products" includes it; those rows go beyond the fixed wording. Bento, Resend and Mailchimp are treated alike.
- **A/B:** any test of email versions on that plan, subject line alone included (Kit).
- **Goal:** counts an outcome, not only opens and clicks. Conversions that exist only for a connected online shop are no, because this reader has no shop (Mailchimp).
- **All six parts can be filled for most tools; no replacement is needed.** The weak spot is that "goal" and "A/B" are all or nothing and so hide real differences: Loops puts goals on newsletters and tests in sequences, never both together.

## Each tool

### Bento

Less well known. Homepage for the screenshot: https://bentonow.com

- **Price:** Marketing Platform "$29/month for up to 5,000 Active Users" ([pricing.md](https://bentonow.com/pricing.md), [pricing](https://bentonow.com/pricing)). Transactional Email: "First 100 emails free each month, then $5/mo through 12,500 emails", then $0.09 per 1,000. Both together, $34. Yearly billing is by request: "Annual plans are available. Start a trial, then contact support to set up annual billing" ([billing](https://bentonow.com/docs/account/billing.md)). No yearly price is shown.
- **Limits:** "Unlimited marketing sends on paid plans, subject to fair use and anti-abuse review". Daily limits rise during warm-up. An active user is "Subscribed users or people with an event in the last 30 days", so unsubscribed people who still use the product count. Each further person is $0.01.
- **Event, yes:** "Event received: A specific event is tracked" is a trigger ([workflows](https://bentonow.com/docs/concepts/workflows.md)). Apps send events through the [Events API](https://bentonow.com/docs/events_api.md).
- **Branch, yes:** "Conditions branch the Workflow based on criteria" (same page).
- **Newsletter, yes:** "Broadcasts and Flows" ticked for Marketing Platform (pricing grid).
- **App email:** no on the marketing plan; "Emails API sending" and "SMTP relay support" are marked not included there and included in Transactional Email. Yes with both: "Send receipts, alerts, and password resets by API or SMTP."
- **A/B, yes:** Marketing Platform includes "Broadcasts, Flows, segmentation, CRM, forms, popups, A/B testing, attribution and analytics" ([billing](https://bentonow.com/docs/account/billing.md)). No how-to page for tests was found.
- **Goal, yes:** "Select a flow to see how many people reached its goal"; "For a trial, track who finishes setup" ([marketing automation](https://bentonow.com/marketing-automation)).
- **Free plan or trial:** no free plan; 30-day trial, card required.
- **Best at:** price for the whole job. **Worst at:** app email is a second product with its own bill, and the docs on testing are thin.

### Loops

Well known among software start-ups. Homepage: https://loops.so

- **Price:** Growth "Up to 5,000 contacts | $49 a month" ([pricing](https://loops.so/pricing)). No yearly price on the pricing page, [pricing.md](https://loops.so/pricing.md) or the [billing page](https://loops.so/docs/account/billing.md). The next step is $99 at 10,000.
- **Limits:** unlimited marketing and transactional sends; "Unsubscribed contacts never count toward your price"; no seat fees.
- **Event and branch, yes:** "A workflow starts when a contact is added, an event arrives, a contact property changes or the contact joins a list. Timers wait, branches split the path" ([pricing](https://loops.so/pricing), "on every plan").
- **Newsletter and app email, yes:** "One price for marketing, product, and transactional email."
- **A/B, yes, inside sequences:** "A/B tests in Loops run inside workflows with an Experiment node" ([A/B testing](https://loops.so/resources/email-ab-testing)). The same page says its metrics "show sends, opens, and clicks".
- **Goal, yes, on newsletters:** "Conversion goals for campaigns, split tests for workflows" ([goals](https://loops.so/goals)). The [goals docs](https://loops.so/docs/goals/overview.md) describe campaigns only.
- **Free plan:** 1,000 subscribed contacts and 4,000 emails in 30 days, so it cannot carry 5,000.
- **Best at:** everything in one plan with no extra meters. **Worst at:** no goal on a sequence, which is what this reader would most want to measure.

### Customer.io

Well known. Homepage: https://customer.io

- **Price:** Flex, by use ([pricing](https://customer.io/pricing)): "$0.55 per 1,000 sends"; "250 included, then $0.02 per profile" for active profiles; stored profiles "250 included, then packs start at 5,000 for $30". Worked out: 25 × $0.55 = $13.75; 4,750 × $0.02 = $95; storage $30. **Total $138.75 if all 5,000 are active.** If 2,000 are active: $13.75 + $35 + $30 = $78.75. No yearly discount; credits are bought as needed.
- **Who is active:** anyone who "Triggered a tracked event", opened or clicked a message, and so on; merely being sent an email does not count ([Flex plan](https://docs.customer.io/accounts/billing/flex-plan/)).
- **Next plan:** Premium "Starts at $1,000 per month / billed yearly". It adds nothing to this score.
- **Event, yes:** "An event-triggered automation" is one of the trigger types ([automations](https://docs.customer.io/messaging/send/automations/overview.md)).
- **Branch, yes:** "A true/false branch sends your audience down different paths based on conditions" ([branches](https://docs.customer.io/messaging/send/workflows/branches/true-false/)).
- **Newsletter and app email, yes:** "Campaigns and broadcasts | Unlimited"; email "Includes transactional and marketing email" (pricing grid, Flex).
- **A/B and goal, yes:** "A/B and multivariate testing" and "Conversion tracking" both "Included" on Flex.
- **Free plan or trial:** free to start, 250 profiles; email is paid. Companies that have "Raised less than $10M" can apply for a first year funded.
- **Best at:** depth; experiments can test whole paths against a goal. **Worst at:** a bill that moves with use.

### Userlist

Less well known; made for software companies. Homepage: https://userlist.com

- **Price** (figures in the page's own HTML, [pricing](https://userlist.com/pricing/)): Basic $119 a month paid yearly, $149 monthly. Professional $279 yearly, $349 monthly. Both include 10,000 users, so this reader pays for twice what they need.
- **Limits:** messages "5× your tracked user count, with a minimum floor of 500,000 messages" a period ([billing](https://userlist.com/docs/getting-started/billing/)). Basic: 20 custom events, 20 custom properties. All users count, active or not.
- **Event, yes:** "User performs an event" ([triggers](https://userlist.com/docs/workflows/triggers/)).
- **Branch, yes:** "This node allows you to split the workflow in two paths based on a certain condition" ([nodes](https://userlist.com/docs/workflows/nodes/)). The plan grid leaves "Advanced logic controllers" off Basic without saying which nodes those are, so Basic's mark is ❓.
- **Newsletter and app email, yes on both:** "Broadcasts" and "Transactional email" ticked.
- **A/B and goal:** "A/B split testing" and "Conversion goals" are marked off on Basic, on for Professional.
- **Trial:** 14 days, card required. New companies with under $500,000 raised can ask for 50% off for 12 months.
- **Best at:** company accounts with several users each. **Worst at:** price for a small list.

### Drip

Well known, built for online shops. Homepage: https://www.drip.com

- **Price:** $89 a month at 5,000 people, from the price steps in the page's own HTML: $39 to 2,500, then $10 for each further 500 ([pricing](https://www.drip.com/pricing)). Unlimited emails. No yearly price shown.
- **Event, yes:** "use them to start workflows. That turns an event into a trigger" ([custom events](https://www.drip.com/features/custom-events-event-tracking)).
- **Branch, yes:** "Split people into two paths based on your criteria" ([decisions](https://www.drip.com/features/workflow-decisions-if-else)).
- **Newsletter, yes:** "Send one-time broadcasts" ([llms.txt](https://www.drip.com/llms.txt), single email campaign).
- **App email, yes:** "Deliver time-sensitive emails like order confirmations, lead magnets, and password resets in under 2 minutes with our new Quick Send Workflow template" ([release notes, 30 July 2024](https://www.drip.com/release-notes/june-july-release-notes)). Old; its help centre refused the request.
- **A/B, yes:** "You can test subject lines or email content in Drip, up to four variations" ([A/B testing](https://www.drip.com/features/a-b-testing)).
- **Goal, yes:** "Measure order conversion and revenue per person, not just opens" ([split testing](https://www.drip.com/features/workflow-split-testing)); workflows also have goals, and the [API](https://developer.drip.com/) records conversions, so it is not limited to a connected shop.
- **Trial:** 14 days, no card.
- **Best at:** shops. **Worst at:** fit; it says "we are built specifically for ecommerce".

### Brevo

Well known. Homepage: https://www.brevo.com

- **Price:** Standard with 20,001 to 30,000 emails. Base $18 a month or $194 a year, plus email credits $61 a month or $659 a year: **$79 monthly; $853 a year, $71.08 a month** ([pricing.md](https://www.brevo.com/pricing.md), the maker's own file, generated 29 September 2026; its base prices match the [live page](https://www.brevo.com/pricing/)). The sum is ours. At 20,000 emails it is $69.
- **Limits:** contact limit 500 at 5,000 emails, 1,500 at 10,000, 2,500 at 15,000, then 500,000 from 20,000 up. So 5,000 contacts need at least the 20,000 tier. One seat.
- **Event, yes:** events are used to "Trigger automation workflows" ([Events API](https://developers.brevo.com/docs/events.md)); Standard lists "Track on-site behavior and custom events to trigger messages".
- **Branch, yes:** "Set up automations using powerful if/else/then workflows" ([Brevo blog](https://www.brevo.com/blog/constant-contact-alternatives/)). No plan limit is stated; its help centre refused the request.
- **Newsletter and app email, yes:** "All Brevo plans give you access to transactional email features" (pricing FAQ).
- **A/B, yes:** Standard, "Test subject lines or content variants".
- **Goal, ❓, scored no:** the product page offers "ROI and conversion reporting tied to custom events" ([marketing platform](https://www.brevo.com/products/marketing-platform/)) but names no plan, and the Standard column lists none.
- **Starter** ($35 paid yearly, $39 monthly, at 30,000 emails) lists no marketing automation, so it does not meet the need.
- **Free plan:** 300 emails a day, about 9,000 a month: too few.
- **Best at:** large lists mailed rarely. **Worst at:** price climbs with emails, and the headline price fits almost nobody.

### Resend

Well known among developers. Homepage: https://resend.com. It does now have automations, on every plan.

- **Price:** Marketing Pro "$40/mo | 5,000" contacts, plus the free Transactional plan ([pricing.md](https://resend.com/pricing.md)). Transactional Pro for more app email is $20, making $60. "Self-serve plans are billed monthly only."
- **Limits:** unlimited broadcasts; 10,000 automation runs a month, then $0.0015 each; free app email is 3,000 a month and 100 a day.
- **❓ Which allowance automation emails use.** The pricing page says "Only emails sent through the /emails API count towards your transactional email limits", which suggests automations do not. No page says so outright.
- **Event, yes:** "Define your own custom events to trigger automations" ([automations](https://resend.com/docs/dashboard/automations/introduction.md)).
- **Branch, yes:** "A branch step evaluates a condition against event or contact data" ([condition](https://resend.com/docs/dashboard/automations/condition.md)).
- **Newsletter, yes:** Broadcasts. **App email, no on Marketing Pro strictly:** it comes from the separate Transactional plan, which has a free level.
- **A/B, not stated, scored no:** not in the docs index, changelog page or pricing file.
- **Goal, scored no:** "The insights you can view are emails delivered, unsubscribed, click rate, and open rate" ([performance](https://resend.com/docs/dashboard/broadcasts/performance-tracking.md)).
- **Free plan:** 1,000 marketing contacts, so it cannot carry 5,000.
- **Best at:** app email set up by developers. **Worst at:** showing what works.

### Plunk

Less well known. Open source, AGPL-3.0 ([licence](https://github.com/useplunk/plunk/blob/HEAD/LICENSE)). Homepage: https://www.useplunk.com

- **Price:** "€0.001 / email. No base fee" ([pricing.md](https://www.useplunk.com/pricing.md)). 25,000 emails is €25 a month. No dollar price shown.
- **Limits:** unlimited contacts, no monthly limit.
- **Event, yes:** a workflow starts "Any time a matching event is tracked on a contact" ([workflows](https://docs.useplunk.com/workflows.md)).
- **Branch, yes:** "Branches the execution based on contact data or event data" (same page).
- **Newsletter and app email, yes:** "Transactional email", "Campaigns and newsletters" on every plan.
- **A/B, scored no:** its own comparison says choose Mailjet if "You test campaigns with inbox previews or built-in A/B testing" ([vs Mailjet](https://www.useplunk.com/vs/mailjet)).
- **Goal, not stated, scored no:** campaign statistics list opens, clicks and bounces ([campaigns](https://docs.useplunk.com/campaigns.md)).
- **Free plan:** 1,000 emails a month: too few.
- **Self-hosted:** free; "You pay for the server and for Amazon SES". Amazon lists $0.10 per 1,000 emails ([SES](https://aws.amazon.com/ses/pricing/)), so $2.50 for 25,000, plus a server.
- **Best at:** a low bill with no list limit. **Worst at:** tests and goals.

### Mailchimp

The best-known name. Homepage: https://mailchimp.com

- **Price at 5,000 contacts** (offers data in the page's HTML, [pricing](https://mailchimp.com/pricing/marketing/)): Essentials $75, Standard $100, monthly. Yearly plans exist only for "Premium and Standard 10,000+ contact plans".
- **Limits:** Essentials 10 emails a contact (50,000), Standard 12 (60,000).
- **Event, yes on both:** "Paid marketing plans have access to the Event API trigger for automation flows" ([events](https://mailchimp.com/help/use-events-behavioral-targeting/)).
- **Branch:** conditional split "is included with the Standard plan or higher"; Essentials allows "up to 4 steps" ([flows](https://mailchimp.com/help/about-customer-journeys/)).
- **Newsletter, yes.**
- **App email, no on the plan:** "available as an add-on to Mailchimp's Standard and Premium plans", "$20/block" of 25,000 emails ([transactional pricing](https://mailchimp.com/pricing/transactional-email/)). Standard plus one block is $120.
- **A/B, yes on both** ([plans](https://mailchimp.com/help/about-mailchimp-pricing-plans/)).
- **Goal, scored no:** its conversion dashboard reports on "your connected store" ([conversion dashboard](https://mailchimp.com/help/about-conversion-insights-dashboard/)).
- **Free plan:** 250 contacts. Trial: 14 days.
- **Best at:** familiarity and newsletters. **Worst at:** app email costs extra and it suits shops more than software.

### ActiveCampaign

Well known. Homepage: https://www.activecampaign.com

- **Price ❓:** the pricing page draws prices by script, and its [markdown copy](https://www.activecampaign.com/pricing.md) says they are loaded live. Its [Constant Contact comparison](https://www.activecampaign.com/compare/constant-contact), "accurate as of February 2026", gives at 5,000 contacts Starter $79, Plus $145, Pro $205. That table does not name the billing period; its 1,000-contact Starter price ($15) is the one another ActiveCampaign page calls "with annual billing", so these look like yearly rates (our reading). More than three months old. No monthly rate found at 5,000.
- **Limits:** 10 emails a contact on Starter and Plus (50,000); one seat.
- **Plan needed:** Plus. "Custom event tracking" is not included in Starter, and Starter has "5 actions per automation".
- **Event, yes on Plus:** triggers include "page visits, custom events, purchases, tags" ([automation](https://www.activecampaign.com/platform/marketing-automation)).
- **Branch, yes:** "If/Else splits" (same page).
- **Newsletter, yes. App email, no:** "Transactional email" is an "Available add-on". It is Postmark, from $15 a month for 10,000 emails ([Postmark](https://postmarkapp.com/pricing)).
- **A/B, yes:** "Email only" on Starter and Plus.
- **Goal, yes:** "Goals inside each automation count the contacts who reached the outcome you set"; Plus has "25 active business goals". "Conversion tracking" itself starts on Pro.
- **Trial:** 14 days, no card.
- **Best at:** many triggers and ready-made automations. **Worst at:** price, and app email sold apart.

### Klaviyo

Well known, for shops. Homepage: https://www.klaviyo.com

- **Price ❓:** Email plan from $20 a month at 500 profiles; 5,000 profiles comes with 50,000 emails, but its price is not in the page's HTML or on any maker's page found ([pricing](https://www.klaviyo.com/pricing)). A $1 first-month offer is on the Marketing plan only, and its terms end 31 December 2026 although the page still showed it today.
- **Event, yes:** "Creating custom events that can be used to trigger flows" ([Events API](https://developers.klaviyo.com/en/reference/events_api_overview)).
- **Branch, yes:** "the conditional split and the trigger split" now sit in one split step ([splits](https://help.klaviyo.com/hc/en-us/articles/52369094030235)).
- **Newsletter, yes. App email, yes with a catch:** transactional emails are "only available for paid accounts" and "Must be approved by Klaviyo, which can take up to 24 hours" ([transactional](https://help.klaviyo.com/hc/en-us/articles/360003165732)).
- **A/B, yes:** paid plans; the grid shows a dash for Free.
- **Goal, yes:** the conversion metric in reports can be changed ([how](https://help.klaviyo.com/hc/en-us/articles/115005199947)).
- **Free plan:** 250 profiles.
- **Best at:** online shops. **Worst at:** fit for software, and approval for each app email.

### Kit

Well known, for writers and course makers. Homepage: https://kit.com

- **Price ❓:** Creator is $33 a month paid yearly ($390) or $39 monthly for 1,000 subscribers ([pricing](https://kit.com/pricing), [plans](https://help.kit.com/en/articles/4494683-creator-vs-pro-choose-the-right-plan)). The 5,000 price is not in the page's HTML or help pages.
- **Event, scored no:** automations start when a tag is added, a form is joined, a field changes or something is bought ([events](https://help.kit.com/en/articles/18929995-visual-automations-2-0-events)). An app can add a tag through the API, but no named event from your own app is listed.
- **Branch, yes on Creator:** "direct your subscribers down different paths" ([conditions](https://help.kit.com/en/articles/2502665-visual-automations-conditions)).
- **Newsletter, yes. App email, not stated, scored no:** nothing in the help index offers it.
- **A/B, yes:** "2 subject lines" on Free and Creator; email content only on Pro.
- **Goal, not stated for Creator, scored no:** the plans page points those who want "full acquisition and sales analytics" to Pro.
- **Free plan:** up to 10,000 subscribers and unlimited broadcasts, but no automations or sequences. The only free plan that carries 5,000 contacts; it does not do the main job.
- **Best at:** newsletters and selling courses. **Worst at:** reacting to a software product.

### Encharge

Less well known. Homepage: https://encharge.io (**could not read**: the site answered with a bot check). Its help centre is open.

- **Price: could not read.**
- **From the help centre:** the event trigger starts a flow "when an event is triggered in your product" ([event](https://help.encharge.io/en/article/trigger-event-mw6suf/)); filters "put people into different paths" ([steps](https://help.encharge.io/en/category/flow-steps-1yjnoye/)); broadcasts are "one-off newsletter email campaigns"; "Transactional emails are only available on the Premium plan" ([transactional](https://help.encharge.io/en/article/send-transactional-emails-lyd19i/)); an A/B step "randomly splits people into two or more paths"; a goal step lets you "track how many people have reached that goal" ([goal](https://help.encharge.io/en/article/action-goal-1smy5dk/)). Plan limits on tests and goals are not stated there ❓.
- Leave it off the chart and name it as not priced.

### Mautic

Well known among open source tools. GPL, version 3 or later ([licence](https://github.com/mautic/mautic/blob/HEAD/LICENSE.txt)). Homepage: https://mautic.org

- **Price:** free software on your own server; the server and a sending service cost extra (Amazon SES $2.50 for 25,000 emails). Hosted by its partner from "€247.50/mo when billed annually, €275/mo when billed quarterly", up to 50,000 contacts ([managed](https://mautic.org/start-using-mautic/managed-mautic/)).
- **Event, scored no:** a campaign starts from "a Contact Segment or a Form" ([campaigns](https://docs.mautic.org/en/latest/campaigns/creating_campaigns.html)). An app can also add a person to a campaign by [API](https://devdocs.mautic.org/en/latest/rest_api/campaigns.html).
- **Branch, yes:** "conditions, decisions, and actions" ([builder](https://docs.mautic.org/en/latest/campaigns/campaign_builder.html)).
- **Newsletter, yes:** segment emails. **App email, yes:** "Template Emails are transactional by default" ([emails](https://docs.mautic.org/en/latest/channels/emails.html)), and the API can send an email to one contact.
- **A/B, yes:** "A/B testing lets you split test a Segment Email" (same page). Winners are judged on measures such as read rate or click rate.
- **Goal, not stated, scored no.**
- **Best at:** features for no licence fee. **Worst at:** you run it, scheduled jobs included.

## Left out

- **Dittofeed:** "Dittofeed Cloud closed on October 31, 2026, as we wind down the company." The code stays available (MIT) "without ongoing support" ([homepage](https://www.dittofeed.com/)).
- **listmonk** (AGPL-3.0, free, https://listmonk.app): calls itself a "newsletter and mailing list manager". It sends newsletters and single app emails, but its docs and recent release notes list no sequences or event triggers. It does not do the main job.
- **Encharge:** keep as a name only, price not readable.
- **Kit, Klaviyo and ActiveCampaign:** keep in the table with ❓, off the frontier.

## Weakest facts, worst first

1. Kit and Klaviyo prices at 5,000 contacts: unknown. Klaviyo scores 100, so its price could matter.
2. ActiveCampaign's $145: from February 2026, billing period inferred.
3. Encharge: no price, and plan levels unclear.
4. Bento's A/B testing: one line in its billing docs, no how-to page. Without it Bento scores 70 alone, or 85 with app email, and could not challenge Loops.
5. Resend: whether automation emails use the app-email allowance ($40 or $60).
6. Brevo's conversion reports: plan not stated (85 or 100). It would not become the pick either way.
7. Drip's app email: a 2024 release note.
8. Userlist Basic: which branching nodes it includes.
9. Customer.io: depends on how many people are active; $139 is the top of the range.
10. Every "scored no" marked "not stated" (Resend A/B, Plunk goals, Kit app email and goals, Mautic goals) is silence after a look through docs, not a maker's no.

## What the present page gets wrong today

- **Brevo "$18/mo":** true only for 5,000 emails and 500 contacts. This reader pays $79 monthly or $71 paid yearly. "The value option when budget matters" no longer holds: Bento, Resend and Loops all cost less at this size.
- **Customer.io "$163/mo at 5,000 profiles":** that estimate is for 60,000 sends and 20 inbox previews. At 25,000 emails it is $139 or less.
- **Kit "$33/mo":** for 1,000 subscribers, in a table beside 5,000-contact prices.
- **Userlist:** the yearly price ($119) is missing, and its app email is rated "low" although transactional email is on every plan. Its goals and A/B tests need the $279 plan, which the page does not say.
- **Loops:** app email is called "moderate"; it is included and unlimited on the paid plan.
- **Resend** is filed as a sending service only. It now has event-triggered, branching automations on every plan. The Loops, Resend and Brevo page says so in a note but still judges it the old way.
- **Bento, Drip, ActiveCampaign, Klaviyo, Plunk and the self-hosted tools are missing,** among them Bento, the cheapest tool that scores 85 or more.
- **The quality scores (3.5 to 5.0) and the text map have no source.** Both date from April 2026.
- The repo's `AGENTS.md` files Resend, Kit, Mailchimp and ActiveCampaign under other categories; the remake would cross those lines.
- Still right: Loops $49 and its free plan, Userlist $149, Customer.io's rates, Brevo's and Kit's starting prices, Resend's $40.

## How the facts were read

- **Refused, so could not read:** encharge.io, help.brevo.com, help.drip.com and help.activecampaign.com each answered 403.
- **A slip to know about:** after those refusals, searches limited to encharge.io, brevo.com and drip.com were run, and their results showed snippets of refused pages. That went beyond the brief, which allowed search only for pages that need scripts. No price or score here rests on those snippets; the Brevo and Drip marks cite pages that could be read.
- Each quotation here was checked by script against the saved pages before they were deleted.

## Published independent tests

**None can be used for the score.**

- **EmailTooltester** is the best-known tester of whether emails reach the inbox. Its [statistics page](https://www.emailtooltester.com/en/blog/email-deliverability-statistics/) now gives star ratings; that it has stopped publishing inbox placement rankings is from search only. It earns money from partner links. Its [terms](https://www.emailtooltester.com/en/legal/): "Duplication, processing, distribution or any form of commercialization of such material beyond the scope of the copyright law shall require the prior written consent of its respective author or creator." That gives no permission beyond ordinary quotation.
- **[Email Detective](https://detective.emailtooltester.com/about)**, from the same people, reports where real emails landed by sending service, from volunteers' inboxes. It is not a controlled test, and no reuse terms were found.
- A search for 2026 tests otherwise found makers writing about rivals and one person's unexplained test. Say on the page that the score does not cover whether emails reach the inbox.
