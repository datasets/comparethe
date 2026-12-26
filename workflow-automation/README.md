---
title: "What is the best workflow automation tool for a small team?"
description: "Activepieces, Zapier, Make, n8n, Pabbly Connect, Power Automate and IFTTT compared for a team of up to five that wants its apps to pass work to each other without a developer. Our pick: Activepieces, free for five people. Prices checked 26 December 2026."
date: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/workflow-automation
hero_image: assets/hero.jpg
hero_image_alt: "Six women seen from behind, seated on swivel chairs at a long telephone switchboard with numbered positions, plugging cords into the board, in 1927"
hero_image_credit: "Unknown photographer, 1927, U.S. National Archives, public domain"
hero_image_credit_url: "https://commons.wikimedia.org/wiki/File:Chesapeake_and_Potomac_Telephone_Company._View_of_row_of_operators._View_of_chairs_showing_type_of_chairs_used_by..._-_NARA_-_522875.tif"
---

Workflow automation tools (Zapier and its alternatives) watch one app for an event and then do things in others: a form comes in, a row is added to the tracker, the team is told in chat, the client gets an email. This page is for a team of up to five people, with no developer, that wants a handful of such workflows of three or four steps each, running a few hundred times a month.

*How this page was made: AI agents compared these products from the makers' own pricing pages and documentation on 26 December 2026, and a second agent checked each price and claim against those pages. Nobody tested the products. The name in the byline is the account the page is published from; they did not write it.*

## Our pick

**[Activepieces](https://www.activepieces.com/pricing)**, Free plan, $0 for up to 5 users and 1,000 runs a month; then Plus, $20 a month flat for 10,000 runs. It is the only option here whose free plan covers five people and any number of workflows, and it counts a whole run as one credit, so adding a step does not add to the bill. Activepieces itself describes Free as "meant for exploring the product and building lightweight automations", with community support only, which is about what this reader needs; a sixth person means the Team plan at $200 a month.

- **If an app you use is not on [Activepieces' list](https://www.activepieces.com/pieces):** [Make](https://www.make.com/en/pricing), Core plan, shown at $9 a month for 10,000 credits. About 3,500 apps and no charge per user.
- **If you need the longest list of apps and can pay for it:** [Zapier](https://zapier.com/pricing), Team plan, $103.50 a month for 2,000 tasks and 25 users. Its $29.99 Professional plan has one seat.
- **If you want to run it on your own server:** Activepieces again (its core is under the MIT licence), or [n8n](https://n8n.io/pricing/) Community Edition, which is free but where only a workflow's creator and the instance owner can open it.

What would change the pick: one missing connector. Activepieces lists 770+ integrations against Make's 3,500+ and Zapier's 10,000+. Check its list for every app you use before you start; if one is missing, take Make.

Two products from the earlier version of this page are gone. [Val Town is shutting down](https://blog.val.town/winding-down) on 10 January 2027 and has been read-only since 10 December, and [Pipedream deprecated its Workflows product](https://pipedream.com/docs/workflows) on 17 December 2026 (Pipedream now sells connectors for developers' own apps instead). [Relay.app](https://relay.app/) shut down in September 2026.

## What we compared on

1. **Price** for five people, billed monthly, for a few hundred runs a month of workflows with three or four steps.
2. **How usage is counted** (the key one). Some makers count each run of a workflow, some count each step, one charges per person. A four-step workflow run 300 times is 300 units on a per-run plan and 900 to 1,200 on a per-step plan, and the gap widens every time you add a step.
3. **Ready-made connectors.** With no developer, an app without a connector is an app you cannot use. We give each maker's own count.
4. **Seats.** Whether five people can build and fix workflows on the plan priced, or only one.
5. **Self-hosting,** for teams that must keep data on their own server.

## Activepieces vs Zapier

| | Activepieces | Zapier |
|---|---|---|
| **Price, 5 people** | $0 (Free), then $20 a month (Plus) | $103.50 a month (Team) |
| **Usage included** | 1,000 runs free; 10,000 on Plus | 2,000 tasks |
| **What is counted** | A run, however many steps | Each action that succeeds |
| **Connectors** | 770+ | 10,000+ |
| **Free plan** | 5 users, unlimited flows | 1 seat, 100 tasks, two-step Zaps only |

**Deciding factor: seats and steps.** Zapier's free plan stops at two steps and one person, and its first plan with more than one seat costs $103.50 a month. Activepieces gives five people multi-step workflows for nothing. Zapier wins only if an app you depend on is among the thousands it connects and Activepieces does not.

## Activepieces vs Make

| | Activepieces | Make |
|---|---|---|
| **Price, 5 people** | $0 (Free), then $20 a month (Plus) | $0 (Free), then $9 a month as shown (Core) |
| **Usage included** | 1,000 runs free; 10,000 on Plus | 1,000 credits free; 10,000 on Core |
| **What is counted** | A run, however many steps | Each module that runs; a trigger only when it finds new data |
| **Connectors** | 770+ | 3,500+ |
| **Free plan** | 5 users, unlimited flows | Unlimited users, 2 active scenarios |

**Deciding factor: what is free.** The two are close, and Make is the cheaper paid plan: this reader's 300 runs of four steps are about 1,200 credits, well inside Core's 10,000. Activepieces wins on its free plan, which allows any number of workflows where Make's stops at two active scenarios, and on counting runs, so a longer workflow costs no more. On both, a trigger that checks and finds nothing is free ([Make's help](https://help.make.com/how-features-use-credits): triggers "don't use credits when there's no new data"). Take Make when you need one of its apps.

## Activepieces vs n8n

| | Activepieces | n8n |
|---|---|---|
| **Price, 5 people, hosted** | $0 (Free), then $20 a month (Plus) | €24 a month as shown to us (Starter); the page lists a free trial, no free hosted plan |
| **Usage included** | 1,000 runs free; 10,000 on Plus | 2,500 executions |
| **What is counted** | A run, however many steps | A run, however many steps |
| **Connectors** | 770+ | 2,000+ |
| **Self-hosted, free** | Community Edition, MIT licence; the maker says paying adds control of who has access | Community Edition, n8n's own Sustainable Use License; no sharing of workflows |

**Deciding factor: the free tier.** Both count runs, not steps, and both can be self-hosted. n8n has more connectors, but its hosted plans start with a paid one, and its free self-hosted edition leaves out sharing, which a team of five needs. A team with someone technical who wants n8n's larger library should look at it.

## All options

✅ good · 🟡 OK · ❌ poor · ❓ not confirmed

Prices are for five people, billed monthly, in US dollars, before tax, on the cheapest plan that allows workflows of more than two steps, unless the cell says otherwise.

| Tool | Price, 5 people | How usage is counted | Connectors | Seats | Self-host |
|---|---|---|---|---|---|
| **[Activepieces](https://www.activepieces.com/pricing)** | ✅ $0 Free; $20/mo Plus | ✅ Per run: 1,000 free, 10,000 on Plus | 🟡 770+ | ✅ Up to 5 on Free and Plus | 🟡 Yes, MIT core; paid plans add access control |
| [n8n](https://n8n.io/pricing/) | 🟡 €24/mo Starter ❓ dollar price | ✅ Per run: 2,500 | ✅ 2,000+ | ✅ Unlimited | 🟡 Yes, free, without sharing |
| [Make](https://www.make.com/en/pricing) | ✅ $0 Free; $9/mo Core ❓ billing period | 🟡 Per step: 1,000 credits free, 10,000 on Core | ✅ 3,500+ | ✅ Unlimited | ❓ Not stated |
| [Pabbly Connect](https://www.pabbly.com/connect/) | 🟡 $19/mo Standard, one person | 🟡 Per action, triggers free: 10,000 tasks | ✅ 2,000+ | ❌ No team members on monthly billing | ❓ Not stated |
| [Zapier](https://zapier.com/pricing) | ❌ $103.50/mo Team | 🟡 Per action, triggers free: 2,000 tasks | ✅ 10,000+ | 🟡 25 on Team; 1 on Free and Professional | ❓ Not stated |
| [Power Automate](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing) | ❌ $75/mo: Premium at $15 a user, billed yearly | 🟡 Per user, not per run | ❓ Not counted | 🟡 One licence each | ❓ Not stated |
| [IFTTT](https://ifttt.ai/plans) | 🟡 $0 Free; $7.99/mo Pro, one account | ❓ Credits: 1,000 free, 20,000 on Pro | 🟡 1,000+ | ❌ Team plan "coming soon" | ❓ Not stated |

Not looked at: Zoho Flow (its pricing page showed us plans but no amounts), Workato and Tray (sold to large companies through sales), and the newer AI agent builders such as Gumloop, Lindy and Bardeen.

### Fine print

- **Activepieces:** [pricing page](https://www.activepieces.com/pricing): Free is "1,000 credits a month", "Unlimited flows", "Up to 5 users"; Plus is "$20 flat per month", 10,000 credits, up to 5 users, then $0.007 a credit; Team is $200 a month with 25 users. "A run is one credit however many steps it has"; steps that call an AI model cost more. On Free, runs past the allowance wait for the next month. "A polling trigger that finds nothing is free" is from its [workflow builder page](https://www.activepieces.com/product/workflow-builder). The count of 770+ integrations is from the pricing page. The [licence file](https://github.com/activepieces/activepieces/blob/main/LICENSE) puts the code under MIT except the enterprise folders; the maker says the self-hosted Community Edition is "the automation core on its own" and that paying adds control of who has access, so do not assume it matches the hosted plans. We did not check how many users it allows.
- **n8n:** the [pricing page](https://n8n.io/pricing/) showed us euros: Starter at €20 a month billed annually, and €24 billed monthly in the page's own plan data, for 2,500 executions; Pro €50 billed annually for 10,000. We could not find a dollar price. "All plans include unlimited users", but Starter has 1 shared project. "An execution is a single run of your entire workflow." The [Community Edition](https://docs.n8n.io/deploy/host-n8n/community-edition-features) is free and leaves out sharing ("Only the instance owner and the user who creates them can access workflows and credentials") and SSO. Its [licence](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) allows use "only for your own internal business purposes or for non-commercial or personal use". Connector count from its [integrations page](https://n8n.io/integrations/).
- **Make:** the [pricing page](https://www.make.com/en/pricing) shows Core at "$9 /mo" at 10,000 credits a month, beside a "Save 15%" label and a monthly or annual switch. We read that as the yearly-billing rate and could not confirm the monthly-billing price, which will be higher. The pricing page refused our second, independent check, so the figures in this paragraph were read once, not twice. Free is 1,000 credits a month, 2 active scenarios and a 15-minute minimum interval between runs. "Unlimited users" is listed on every plan; team roles start on Teams ($29 as shown). "Each module action in your scenario ... counts as one credit." Make's [help on credits](https://help.make.com/how-features-use-credits) gives "1 credit per operation" for apps that are not AI, and says trigger modules "use 1 credit per run only when they return new data".
- **Pabbly Connect:** its [page](https://www.pabbly.com/connect/) gives Standard as 10,000 tasks a month "for $19/month ... billed monthly, or as low as $14/month ... on the 3-year plan". Triggers and internal steps such as filters are not counted. The Free plan is 100 tasks and "up to 2 workflows with up to 2 steps". The plan cards say "Unlimited Team Members", but on the Free and Standard cards the note under it reads "You won't be able to access the team member feature in the monthly plans". So at $19 billed monthly it is for one person.
- **Zapier:** [pricing page](https://zapier.com/pricing): Free is 100 tasks a month, 1 seat and two-step Zaps. Professional starts at 750 tasks for $19.99 a month billed annually or $29.99 billed monthly, 1 seat. Team starts at 2,000 tasks for $69 billed annually or $103.50 billed monthly, 25 users. The page shows the annual rates; the monthly figures are in its plan data. Triggers and Zapier's built-in tools do not count as tasks.
- **Power Automate:** [pricing page](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing): Premium is "$15.00 user/month, paid yearly"; we multiplied by five. There is a 30-day free trial. The page does not show a monthly-billing price.
- **IFTTT:** ifttt.com/plans now redirects to [ifttt.ai/plans](https://ifttt.ai/plans); the product is still called IFTTT. Free is 1,000 credits a month; Starter $4.99, Pro $7.99 and Pro+ $19.99 a month, less if billed annually. "Applet runs, MCP usage, and AI features all use credits"; the page does not say how many credits a run takes. A Team plan is marked "Coming soon".

## What we did not check

- We did not build a workflow in any of them, so nothing here says which is easiest for a non-developer.
- Whether each tool has a connector for the particular apps you use, and how complete that connector is. The counts are the makers' own and they count differently.
- Make's monthly-billing price, and n8n's price in dollars. Make's pricing page was read once: it refused our second check.
- Whether Activepieces' Free plan and the free plans of Make, Zapier and IFTTT may be used for business: the pricing pages do not restrict it, but we did not read the terms of service.
- Whether Make, Pabbly Connect, Zapier, Power Automate or IFTTT can be self-hosted: their pricing pages do not say.
- Power Automate's number of connectors, and whether a Microsoft 365 subscription already includes some of it.
- What becomes of existing Pipedream and Val Town workflows beyond what the two notices say.
- Reliability, support and where data is stored.

## Checked 26 Dec 2026

Sources: [Activepieces pricing](https://www.activepieces.com/pricing), [Activepieces workflow builder](https://www.activepieces.com/product/workflow-builder), [Activepieces integrations](https://www.activepieces.com/pieces), [Activepieces licence](https://github.com/activepieces/activepieces/blob/main/LICENSE), [Zapier pricing](https://zapier.com/pricing), [Make pricing](https://www.make.com/en/pricing), [Make help: operations](https://help.make.com/operations), [Make help: how features use credits](https://help.make.com/how-features-use-credits), [Make help: monthly and annual subscriptions](https://help.make.com/monthly-and-annual-subscriptions), [n8n pricing](https://n8n.io/pricing/), [n8n Community Edition features](https://docs.n8n.io/deploy/host-n8n/community-edition-features), [n8n licence](https://github.com/n8n-io/n8n/blob/master/LICENSE.md), [n8n integrations](https://n8n.io/integrations/), [Pabbly Connect](https://www.pabbly.com/connect/), [Power Automate pricing](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing), [IFTTT plans](https://ifttt.ai/plans), [Val Town: winding down](https://blog.val.town/winding-down), [Pipedream: Workflows are deprecated](https://pipedream.com/docs/workflows), [Pipedream pricing](https://pipedream.com/pricing), [Relay.app](https://relay.app/).
