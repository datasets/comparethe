---
title: "What is the best transactional email API for a small app?"
description: "Amazon SES, Resend, Postmark, Mailgun, SendGrid, Brevo and Plunk compared on price and message history for an app sending 50,000 emails a month. Our pick: Amazon SES. Prices checked 26 December 2026."
date: 2026-12-26
source: https://github.com/datasets/comparethe/tree/main/email-api-services
hero_image: assets/hero.jpg
hero_image_alt: "A clerk sorts letters into pigeonholes in a large post office sorting room, with mail carts and tables around him"
hero_image_credit: "National Photo Company, Library of Congress, about 1920, public domain"
hero_image_credit_url: "https://commons.wikimedia.org/wiki/File:Mail_sorting_room,_U.S._Post_Office,_Washington,_D.C.)_-_National_Photo_Co.,_Washington,_D.C_LCCN90709842.jpg"
---

A transactional email API is a service your app calls to send password resets, receipts and notifications, so you do not run a mail server. This page is for a small team whose app sends about 50,000 such emails a month.

*How this page was made: AI agents compared these products from the makers' own published pages on 26 December 2026, and a second agent checked the prices and product claims against those pages; what could not be confirmed is listed below. Nobody tested the products. The name in the byline is the account the page is published from; they did not write it.*

## Our pick

**[Amazon SES](https://aws.amazon.com/ses/)**, Essentials plan, $8 a month for 50,000 emails (50 × $0.16 per 1,000). That is less than half the dollar price of anything else here, and the plan still lets you search the last 30 days of sent messages. It does not give you a free allowance of emails or a quick start: you need an AWS account, new accounts sit in a [sandbox](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html) (verified addresses only, 200 messages a day) until AWS approves a request, and AWS says you must [set up bounce and complaint tracking](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html) yourself.

- **If you want to send on the day you sign up, without AWS:** [Resend](https://resend.com/pricing) Pro, $20 a month for 50,000 emails, with the same 30 days of history and a free plan (3,000 emails a month, 100 a day) to start on.
- **If you want the longest history from a service that only does email:** [Postmark](https://postmarkapp.com/pricing) Basic, $55 a month, keeps 45 days.
- **If you want open source or to self-host:** [Plunk](https://www.useplunk.com/pricing), under AGPL-3.0. Hosted, it is €0.001 an email, so €50 for 50,000.

The old page was a list with no pick. What would change this one: if $12 a month matters less to you than skipping the AWS set-up, take Resend.

## What we compared on

1. **Price** for 50,000 emails a month, on the cheapest plan that covers them, billed monthly.
2. **Message history** (the key one): how many days back you can look up one email and see what happened to it. When a user says the reset email never came, this is what you open.
3. **Starting out:** whether there is a free plan, and whether you can email real customers straight away.
4. **Open source:** whether you can read the code and run it yourself.

## Amazon SES vs Resend

| | Amazon SES | Resend |
|---|---|---|
| **Price, 50,000 a month** | $8.00, Essentials | $20, Pro |
| **The next 10,000** | $1.60 | $9.00 ($0.90 per 1,000), if you turn on pay-as-you-go |
| **Message history** | 30 days | 30 days |
| **Free plan** | None; new AWS customers get up to $200 of credits | 3,000 emails a month, 100 a day |
| **Before you can email customers** | Sandbox until AWS approves your request | [Resend says](https://resend.com/docs/knowledge-base/does-resend-require-production-approval) "no sandbox mode, no approval process" |

**Deciding factor: price.** The two are level on history, and SES costs $12 a month less at this volume and far less above it. Resend's answer is the last two rows: nothing to pay and nothing to wait for while you build.

## All options

✅ good · 🟡 OK · ❌ poor · ❓ not confirmed. Prices are for 50,000 emails a month, billed monthly, in US dollars unless shown, before tax.

| Tool | Price | Message history | Starting out | Kind |
|---|---|---|---|---|
| **[Amazon SES](https://aws.amazon.com/ses/pricing/)** | ✅ $8.00, Essentials: 50 × $0.16 | ✅ 30 days | 🟡 No free allowance; sandbox until AWS approves | Hosted, part of AWS |
| [Resend](https://resend.com/pricing) | ✅ $20, Pro: 50,000 included | ✅ 30 days | ✅ Free: 3,000 a month, 100 a day; no approval | Hosted |
| [Postmark](https://postmarkapp.com/pricing) | ❌ $55, Basic at 50,000 | ✅ 45 days | 🟡 Free: 100 a month; every new account is reviewed by hand before it can send to outside addresses | Hosted |
| [Brevo](https://www.brevo.com/pricing/) | ❌ $56, Starter: $9 + $47 of email credits | ✅ "Unlimited log retention" | 🟡 Free: 300 a day, once Brevo approves the account | Hosted, with marketing tools |
| [Plunk](https://www.useplunk.com/pricing) | €50: 50,000 × €0.001, in euros, not ranked | ✅ Records kept indefinitely; email body 90 days | ✅ Free: 1,000 a month, with a Plunk badge | Hosted or self-hosted; open source |
| [Mailgun](https://www.mailgun.com/pricing/) | 🟡 $35, Foundation: 50,000 included | 🟡 5 days of logs | ✅ Free: 3,000 a month, 100 a day | Hosted |
| [SendGrid](https://www.twilio.com/en-us/products/email-api/pricing) | ✅ $19.95, Essentials 50k | ❌ 3 days; up to 30 as a paid add-on, price not shown | ❌ 60-day trial, 100 a day; some new accounts are held for review | Hosted, part of Twilio |

Left out: Mailtrap, MailerSend, SMTP2GO, useSend and Mailchimp Transactional (formerly Mandrill) were not compared. Loops, on the old page, is a lifecycle email tool. Mailchimp itself is a newsletter tool.

### Fine print

- **Amazon SES:** $0.16 per 1,000 is the first tier (up to 10 million emails) of Essentials, where new accounts have started since 21 July 2026; the page names no region. Add $0.12 per GB of data sent, about 20 cents at 32 KB an email. You can switch to à la carte at $0.10 per 1,000 ($5.00), where the dashboard costs $0.07 per 1,000 more. Message search is in the [Virtual Deliverability Manager dashboard](https://docs.aws.amazon.com/ses/latest/dg/vdm-dashboard.html), which you turn on in the console; the pricing page ticks that feature for Essentials.
- **Resend:** Pro's allowance is exactly this reader's volume, and emails you receive count towards it. The 50,000 tiers at Mailgun, SendGrid, Postmark and Brevo are exact too; only SES bills by the email.
- **Postmark:** the pricing page draws its tiers with a script, so $55 is from Postmark's own [pricing.txt](https://postmarkapp.com/pricing.txt), last changed 11 December 2026. Its [approval article](https://postmarkapp.com/support/article/1084-how-does-the-account-approval-process-work) says "We manually review each new account", usually within 24 hours on weekdays.
- **Brevo:** from Brevo's [pricing.md](https://www.brevo.com/pricing.md), generated 29 September 2026: Starter is $9 with 5,000 emails, and 40,001 to 50,000 adds $47. Starter is a marketing plan that includes transactional sending; removing the Brevo logo is $12 a month more.
- **Plunk:** an email with an attachment counts as two. Self-hosted, Plunk says "you pay for the server and for Amazon SES". [Retention](https://docs.useplunk.com/data-retention) and [licence](https://github.com/useplunk/plunk/blob/main/LICENSE) are on its own pages. Priced in euros, so we do not rank it on price.
- **SendGrid:** now on twilio.com; $19.95 was read from the plan data in the pricing page's HTML. Pro, from $89.95, keeps 7 days.
- **Mailgun:** Foundation also keeps one day of message content. Basic ($15 for 10,000, then $1.80 per 1,000) would come to $87.

## Notes from the earlier version of this page

These are the earlier author's notes from April 2025, not ours:

- Brevo: "while it's OK, UX may not be great."
- SendGrid: "been using it for a while and generally OK."
- Mailchimp: "we used it for sometime but then switched to Brevo, general experience and pricing were the issues."

## What we did not check

- Whether email reaches the inbox, and how fast. It is what matters most, and no maker's page settles it, so this page does not cover it.
- Whether SES charges its small per-query fee for message searches on Essentials, and what SendGrid's extra history costs.
- Whether Mailgun or Plunk review new accounts before they can send: Mailgun's help centre refused our request.
- Whether the free plans may be used for commercial work.
- Taxes, dedicated IP addresses, receiving email, and how good each API and its libraries are.

See also: [lifecycle email platforms](https://datahub.io/compare/lifecycle-email-platforms).

## Checked 26 Dec 2026

Every figure comes from the makers' own pages linked on this page, read on this date.
