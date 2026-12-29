---
title: "Voice to text apps compared: Wispr Flow, Granola, Typeless and more"
description: "Voice to text (dictation) apps on one chart, price against quality: Wispr Flow, Granola, Typeless, Speechify, Superwhisper, Aqua Voice, Willow, Spokenly, Apple Dictation and more. December 2026."
date: 2026-12-29
created: 2025-12-28
source: https://github.com/datasets/comparethe/tree/main/voice-to-text-apps
hero: compact
hero_image: assets/hero.jpg
hero_image_alt: "A man in a suit at a desk in 1908, holding a sheet of paper and speaking into the tube of a dictating machine"
hero_image_source: "https://commons.wikimedia.org/wiki/File:Congressional_reporters_using_dictaphones_LCCN2003654917.jpg"
---

Voice to text apps type what you say, in any app you use. The best-known ones cost about $144 a year. The free Granola now scores about as well.

<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "100%", height: "530px", border: "1px solid #dde1e4", borderRadius: "10px" }} />

The line is the **frontier**: the best score you can get for the money. Gaps of two or three points are too small to be sure of.

| App | Price a year | Ready to send | Free plan | Runs on |
|---|---|---|---|---|
| <span style={{ whiteSpace: "nowrap" }}>[Typeless](https://www.typeless.com/pricing)</span> | $144 | 86% | Weekly word limit | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Earmark](https://www.tryearmark.com/#pricing)</span> | $240 | 86% | 14-day trial | Mac, Windows |
| <span style={{ whiteSpace: "nowrap" }}>[Speechify](https://speechify.com/mac/)</span> | $0 or $139 ❓ | 86% | Yes, limit unclear | Mac, Windows |
| **<span style={{ whiteSpace: "nowrap" }}>[Granola](https://www.granola.ai/voice-typing)</span>** | **$0** | **85%** | **Unlimited** | Mac, Windows, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Wispr Flow](https://wisprflow.ai/pricing)</span> | $144 | 84% | About 2,000 words a week | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Superwhisper](https://superwhisper.com/docs/billing/plans)</span> | $85 | 81% | Unlimited on your device | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Aqua Voice](https://aquavoice.com/pricing)</span> | $120 | 81% | 2,000 words in all | Mac, Windows, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Willow](https://help.willowvoice.com/en/articles/12854184-willow-pricing-plans-overview)</span> | $144 | 77% | 2,000 words a week, then a weaker model | Mac, Windows, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Spokenly](https://spokenly.app/pricing) Pro</span> | $144 | 74% | Unlimited on your device | Mac, Windows, Linux, phones |
| <span style={{ whiteSpace: "nowrap" }}>[Monologue](https://www.monologue.to/pricing)</span> | $144 | 65% | 1,000 words in all | Mac, iPhone, iPad |
| <span style={{ whiteSpace: "nowrap" }}>[FluidVoice](https://fluidvoice.com/)</span> | $0 | 49% | Free | Mac; others in beta |
| <span style={{ whiteSpace: "nowrap" }}>[Apple Dictation](https://support.apple.com/guide/mac-help/use-dictation-mh40584/mac)</span> | $0 | 35% | Free | Mac |

❓ Speechify's [Mac page](https://speechify.com/mac/) says free and unlimited; its [pricing page](https://speechify.com/pricing/) says unlimited costs $139. So it is a hollow dot, left off the line.

## Which one?

- **To pay nothing:** Granola. It is a meeting-notes app, but its voice typing works in any app. It is still in beta, and it [trains on anonymized data](https://www.granola.ai/security) unless you opt out (Wispr Flow on a computer also [uses your dictation](https://docs.wisprflow.ai/articles/9609615338-private-cloud-sync-and-data-sharing-preferences-in-wispr-flow) unless you switch that off). On a Mac, try Speechify too.
- **If you already pay for Wispr Flow:** try Granola for a week before you renew. Wispr Flow does have an edge: when it slips, there is less to fix.
- **To keep your voice on your own computer:** Spokenly's free plan, once you switch it to a [local model](https://spokenly.app/docs/models) (it starts on a cloud one), or FluidVoice. Expect more mistakes: the two apps tested this way came last.
- **For the top score on this chart:** Typeless, though its lead over Granola is tiny.

## About the scores

[Voice Arena](https://voicearena.com/dictation-bench) played 757 recordings into each app on a Mac, and five AI models judged whether the text could be sent as it was. The speakers read scripts in US English in a quiet room. Accents, noise, other languages, phones and speed were not tested. Voice Arena licenses speech data to companies that build voice AI.

- **Paid or free?** Some apps give free users a weaker model, and Voice Arena used paid plans for those. It does not say which plan it used for Granola.
- **Long dictations are harder.** Wispr Flow drops to 67% on them. Granola has no figure.
- **Spokenly** was tested with a cloud model that comes with Pro, not with the free local ones. **FluidVoice** was tested without its optional clean-up. **Superwhisper's** score is for its cloud model, and **Willow's** for an early-access one.
- **Not on the chart:** [Blurt](https://www.assemblyai.com/blurt) scored 78%; it is free, but you pay about $0.62 per hour of audio. Function Voice came top with 88% but, Voice Arena says, has no Mac app. [Handy](https://handy.computer/) (free, open source) and VoiceInk ($25 once) were not tested.

Prices are for one person on the yearly plan, before tax, from the makers' own pages on 29 December 2026. Paying monthly costs more: $15 a month for Wispr Flow, $30 for Typeless. Download the [scores and prices](https://github.com/datasets/comparethe/blob/main/voice-to-text-apps/data/benchmark.csv) or [more on each app](https://github.com/datasets/comparethe/blob/main/voice-to-text-apps/data/apps.csv).
