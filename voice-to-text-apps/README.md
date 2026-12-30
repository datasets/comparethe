---
title: "Dictation apps compared: Wispr Flow, Granola, Typeless and more"
description: "The best-known dictation (voice to text) apps on one chart, by score and price: Wispr Flow, Granola, Typeless, Speechify, Superwhisper, Aqua Voice, Willow, Spokenly, Apple Dictation and more. December 2026."
date: 2026-12-29
created: 2025-12-28
source: https://github.com/datasets/comparethe/tree/main/voice-to-text-apps
hero_image: assets/hero.jpg
hero_image_alt: "A man in a suit at a desk in 1908, holding a sheet of paper and speaking into the tube of a dictating machine"
hero_image_source: "https://commons.wikimedia.org/wiki/File:Congressional_reporters_using_dictaphones_LCCN2003654917.jpg"
---

Dictation apps, also called voice to text, type what you say in any app you use. The best-known cost about $12 a month if you pay for a year. The free Granola now scores about as well.

<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "max(550px, min(614px, (1250px - 100vw) * 999))", border: "1px solid #dde1e4", borderRadius: "10px" }} />

Paying more buys little here. The line joins the apps that nothing cheaper beats, and it is almost flat: Granola, free, scores 85%, and Typeless, at $12 a month, 86%. Gaps of two or three points are too small to be sure of.

<Iframe data={{ url: "scores-and-prices.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "540px", border: "1px solid #dde1e4", borderRadius: "10px" }} />

<div style={{ overflowX: "auto", maxWidth: "calc(100vw - 40px)" }}>

| App | Price a month, paid yearly | Ready to send | Free plan | Runs on |
|---|---|---|---|---|
| <span style={{ whiteSpace: "nowrap" }}>[Typeless](typeless.md)</span> | $12 | 86% | Weekly word limit | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Earmark](earmark.md)</span> | $20 | 86% | 14-day trial | Mac, Windows |
| <span style={{ whiteSpace: "nowrap" }}>[Speechify](speechify.md)</span> | $0 or $12 ❓ | 86% | Yes, limit unclear | Mac, Windows |
| **<span style={{ whiteSpace: "nowrap" }}>[Granola](granola.md)</span>** | **$0** | **85%** | **Unlimited** | Mac, Windows, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Wispr Flow](wispr-flow.md)</span> | $12 | 84% | About 2,000 words a week | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Superwhisper](superwhisper.md)</span> | $7 | 81% | Unlimited on your device | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Aqua Voice](aqua-voice.md)</span> | $10 | 81% | 2,000 words in all | Mac, Windows, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Willow](willow.md)</span> | $12 | 77% | 2,000 words a week, then a weaker model | Mac, Windows, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Spokenly](spokenly.md) Pro</span> | $12 | 74% | Unlimited on your device | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Monologue](monologue.md)</span> | $12 | 65% | 1,000 words in all | Mac, iPhone, iPad |
| <span style={{ whiteSpace: "nowrap" }}>[FluidVoice](fluidvoice.md)</span> | $0 | 49% | Free | Mac; others in beta |
| <span style={{ whiteSpace: "nowrap" }}>[Apple Dictation](apple-dictation.md)</span> | $0 | 35% | Free | Mac |

</div>

❓ Speechify's [Mac page](https://speechify.com/mac/) says free and unlimited; its [pricing page](https://speechify.com/pricing/) says unlimited costs $139 a year, about $12 a month. So it is hollow on the first chart and striped on the second.

## Which one?

- **To pay nothing:** Granola. It is a meeting-notes app, but its voice typing works in any app, free on every plan with no word limit. What Granola [charges for](https://www.granola.ai/pricing) is the meeting side: the free plan keeps 30 days of meeting history, and the paid one, from $14 a month, keeps it all. That limit is listed for meetings, not dictations: those stay on your computer [until you delete them](https://docs.granola.ai/help-center/voice-typing/dictation-history-and-privacy.md), though a phone keeps them for only [24 hours](https://docs.granola.ai/help-center/voice-typing/intro.md). Voice typing is still in beta, so that could change, and it [trains on anonymized data](https://www.granola.ai/security) unless you opt out (Wispr Flow on a computer also [uses your dictation](https://docs.wisprflow.ai/articles/9609615338-private-cloud-sync-and-data-sharing-preferences-in-wispr-flow) unless you switch that off). On a Mac, try Speechify too.
- **If you already pay for Wispr Flow:** try Granola for a week before you renew. Wispr Flow does have an edge: when it slips, there is less to fix.
- **To keep your voice on your own computer:** Spokenly's free plan, once you switch it to a [local model](https://spokenly.app/docs/models) (it starts on a cloud one), or FluidVoice. Expect more mistakes: FluidVoice and Apple Dictation, both tested on the Mac itself, came last. Spokenly's free set-up was not tested.
- **For the top score on this chart:** Typeless, though its lead over Granola is tiny.

## About the scores

[Voice Arena](https://voicearena.com/dictation-bench) played 757 recordings into each app on a Mac, and five AI models judged whether the text could be sent as it was. The speakers read scripts in US English in a quiet room. Accents, noise, other languages, phones and speed were not tested. Voice Arena licenses speech data to companies that build voice AI.

- **Paid or free?** Some apps give free users a weaker model, and Voice Arena used paid plans for those. It does not say which plan it used for Granola.
- **Long dictations are harder.** Wispr Flow drops to 67% on them. Granola has no figure.
- **Spokenly** was tested with a cloud model that comes with Pro, not with the free local ones. **FluidVoice** was tested without its optional clean-up. **Superwhisper's** score is for its cloud model, and **Willow's** for an early-access one.
- **Not on the chart:** [Blurt](https://www.assemblyai.com/blurt) scored 78%; it is free, but you pay about $0.62 per hour of audio. A FluidVoice early-access cloud model scored 83%; we found no price. Function Voice came top with 88% but, Voice Arena says, has no Mac app. [Handy](https://handy.computer/) (free, open source) and VoiceInk ($25 once) were not tested.

Prices are for one person, before tax, from the makers' own pages on 29 December 2026: the yearly plan divided by 12, rounded to the dollar. You pay the year at once ($144 for Wispr Flow). Paying monthly costs more: $15 a month for Wispr Flow, $30 for Typeless. Download the [scores and prices](https://github.com/datasets/comparethe/blob/main/voice-to-text-apps/data/benchmark.csv) or [more on each app](https://github.com/datasets/comparethe/blob/main/voice-to-text-apps/data/apps.csv).

## The apps, one by one

Best score first.

### Typeless

[![Typeless's website, December 2026](assets/screens/typeless.jpg)](typeless.md)

Typeless turns speech into tidy text in any app, and has the highest score on our chart. It costs the same as Wispr Flow if you pay for a year. **Watch out:** $30 if you pay by the month, twice what Wispr Flow charges.

[More on Typeless: prices, privacy and scores by kind of writing](typeless.md)

### Earmark

[![Earmark's website, December 2026](assets/screens/earmark.jpg)](earmark.md)

Earmark is a meeting assistant for product and engineering teams. Dictation is one part of it, and it scores near the top. **Watch out:** The dearest app here. Pay for it if you want the meeting features too.

[More on Earmark: prices, privacy and scores by kind of writing](earmark.md)

### Speechify

[![Speechify's website, December 2026](assets/screens/speechify.jpg)](speechify.md)

Speechify is best known for reading text aloud. Its voice typing scores level with the leaders and leaves the least to fix of any app here. **Watch out:** The price is unclear. Its [Mac page](https://speechify.com/mac/) says voice typing is free and unlimited; its [pricing page](https://speechify.com/pricing/) puts unlimited voice typing in Premium, $139 a year.

[More on Speechify: prices, privacy and scores by kind of writing](speechify.md)

### Granola

[![Granola's website, December 2026](assets/screens/granola.jpg)](granola.md)

Granola is a meeting-notes app that now lets you dictate into any app. That part is free on every plan with no word limit, and it scores about the same as Wispr Flow. **Watch out:** Voice typing is [in beta](https://docs.granola.ai/help-center/voice-typing/intro.md), so the offer could change.

[More on Granola: prices and privacy](granola.md)

### Wispr Flow

[![Wispr Flow's website, December 2026](assets/screens/wispr-flow.jpg)](wispr-flow.md)

Wispr Flow is one of the best-known dictation apps. It is good, and it leaves little to fix, but it now costs $12 a month, paid yearly, for about the score Granola gives you free. **Watch out:** On a computer it always works in the cloud.

[More on Wispr Flow: prices, privacy and scores by kind of writing](wispr-flow.md)

### Superwhisper

[![Superwhisper's website, December 2026](assets/screens/superwhisper.jpg)](superwhisper.md)

Superwhisper is the cheapest paid app on our chart, and it can also run on your own computer. **Watch out:** The score is for its cloud model on Pro. The free, on-device version was not tested.

[More on Superwhisper: prices, privacy and scores by kind of writing](superwhisper.md)

### Aqua Voice

[![Aqua Voice's website, December 2026](assets/screens/aqua-voice.jpg)](aqua-voice.md)

Aqua Voice scores a little below the leaders and costs a little less. **Watch out:** The free plan is a taster: 2,000 words in total, not per week.

[More on Aqua Voice: prices and privacy](aqua-voice.md)

### Willow

[![Willow's website, December 2026](assets/screens/willow.jpg)](willow.md)

Willow costs the same as Wispr Flow and scores about seven points lower. **Watch out:** The score is for an early-access model, so yours may differ.

[More on Willow: prices, privacy and scores by kind of writing](willow.md)

### Spokenly

[![Spokenly's website, December 2026](assets/screens/spokenly.jpg)](spokenly.md)

Spokenly is free without limit if you run the speech model on your own computer. Pro adds cloud models. **Watch out:** It starts on a cloud model. To keep your voice private, choose a [local model](https://spokenly.app/docs/models) first.

[More on Spokenly: prices, privacy and scores by kind of writing](spokenly.md)

### Monologue

[![Monologue's website, December 2026](assets/screens/monologue.jpg)](monologue.md)

Monologue is a dictation and notes app for Apple users. It costs as much as Wispr Flow but scored about 20 points lower. **Watch out:** One app at the same price scored over 20 points higher, and so did a free one.

[More on Monologue: prices, privacy and scores by kind of writing](monologue.md)

### FluidVoice

[![FluidVoice's website, December 2026](assets/screens/fluidvoice.jpg)](fluidvoice.md)

FluidVoice is free and open source, and keeps your speech on your own computer unless you choose a cloud option. **Watch out:** Only about half its dictations were ready to send. It was tested without its optional tidying, which may help.

[More on FluidVoice: prices, privacy and scores by kind of writing](fluidvoice.md)

### Apple Dictation

[![Apple's help page for Dictation, December 2026](assets/screens/apple-dictation.jpg)](apple-dictation.md)

Apple Dictation is built into every Mac. It is free and already there, but it came last in the test, and even short messages needed fixing about half the time. **Watch out:** Only about a third of its dictations were ready to send.

[More on Apple Dictation: prices, privacy and scores by kind of writing](apple-dictation.md)
