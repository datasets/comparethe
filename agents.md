# Agent Notes

## What Comparethe is for

Data-driven product comparison. Say so wherever we introduce it, and show the data behind each page. Its signature is the **frontier**: price against quality, with the options that nothing else beats for the same money or less marked on a line. Wherever quality can be put as a sourced number, the page opens on that chart, near the top, with the table straight under it. How: [`skills/product-comparison/references/frontier.md`](./skills/product-comparison/references/frontier.md).

## Writing or refreshing a comparison

Follow the `product-comparison` skill: [`skills/product-comparison/SKILL.md`](./skills/product-comparison/SKILL.md). A push to `main` republishes a page within about a minute, so merge only work a second agent has checked. Do not rewrite the pages Rufus worked himself (electric car guide, Web Analytics, E-book Readers, ChatGPT Atlas) beyond clear faults.

## Lifecycle Email Platforms

Primary category for this comparison:

- `Lifecycle email / customer engagement platforms`: tools built for welcome emails, onboarding sequences, follow-ups, event-triggered messaging, and light broadcast email.

Adjacent categories to keep separate:

- `Transactional email APIs`: SES, Postmark, Resend, Mailgun.
- `Newsletter / creator email platforms`: Beehiiv, Substack, Mailchimp, Kit.
- `CRM / marketing suites`: HubSpot, ActiveCampaign.

Current focus lives in [`lifecycle-email-platforms/README.md`](./lifecycle-email-platforms/README.md).

## Short Description

Lifecycle email platforms sit between raw delivery infrastructure and newsletter-first tools. They connect signup events, user behavior, segments, and scheduled automations so teams can send welcome emails, follow-up sequences, and event-driven messages without building everything on top of a low-level email API.

Examples: Loops, Customer.io, Userlist, Kit, Brevo.

## Future Work

- Write separate comparisons for `Transactional Email APIs`.
- Write separate comparisons for `Newsletter / Creator Email Platforms`.
- Consider a reusable comparison template skill for category map, scorecard, provider front matter, and ASCII chart generation.

