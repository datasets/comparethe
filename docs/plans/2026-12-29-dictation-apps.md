# Dictation apps: outline for the comparison page

29 December 2026, branch `voice-dictation`. An outline from the makers' public pages, read today. Nothing has been tested, and the facts have not had their second check. It remakes [`voice-to-text-apps`](../../voice-to-text-apps/README.md), because a second page would answer the same question.

## The question

You work on a Mac and want to talk instead of type, into any app: emails, notes, prompts to AI tools. Is a free app that runs on your own Mac, such as Spokenly, good enough, or is Wispr Flow worth $15 a month?

## Criteria

The pool, sorted by how each can be answered:

| From makers' pages | Only by trying | Left out, and why |
|---|---|---|
| Price; what is free; where your voice goes; whether it is kept or used for training; clean-up of the text; custom words; platforms; languages; choice of speech models | Gets the words right; how much is left to fix; speed; names and jargon; noise | Meeting notes, file transcription, voice commands: other jobs. Team controls: this reader is one person |

The five to use:

1. **Accuracy:** does it get your words right, names included? *(needs trying)*
2. **Clean-up:** does it drop "um", handle "no wait, Thursday" and punctuate, and does that cost extra?
3. **Cost:** what one person pays a month, and what is free.
4. **Privacy:** is speech turned into text on your computer or sent away, and is it kept?
5. **Speed:** how long from the end of speech to the text? *(needs trying)*

Until someone tries the apps, the page can answer 2, 3 and 4 only, and must say so.

## App or model

A speech **model** (Whisper, Parakeet) turns sound into words. An **app** adds the shortcut, the typing into other apps and the clean-up. Spokenly, Handy, VoiceInk and FluidVoice all offer Whisper and Parakeet, so they differ mostly in clean-up, price and polish. Wispr Flow and Aqua Voice run their own models on servers.

## What the public pages say

One person, US dollars, billed monthly, before tax. ❓ means not confirmed on a maker's page.

| App | Price | What is free | Where your voice goes | Clean-up | Runs on |
|---|---|---|---|---|---|
| [Spokenly](https://spokenly.app/pricing) | $0; Local+ $39 once; Pro $15 ($12 if paid yearly) | Unlimited with models on your device, no account | Your device, if you choose a local model; [cloud models are the default](https://spokenly.app/llms-full.txt) | [On your device](https://spokenly.app/docs/local-model-cleanup), off until switched on; not listed as a paid extra ❓ | Mac, Windows, Linux, iPhone, Android |
| [Wispr Flow](https://wisprflow.ai/pricing) | Pro $15 ($12 yearly) | About [2,000 words a week](https://docs.wisprflow.ai/articles/4760791189-free-tier-weekly-word-cap-and-bonus-words-remove-desktop-trial-experiment) on a computer, then slower, stopping at 5,000 | [Always the cloud](https://wisprflow.ai/privacy); on a computer, storage and use for training are [on unless you turn them off](https://docs.wisprflow.ai/articles/9609615338-private-cloud-sync-and-data-sharing-preferences-in-wispr-flow) | Yes; same on Free ❓ | Mac, Windows, Linux, iPhone, iPad, Android |
| [FluidVoice](https://github.com/altic-dev/FluidVoice) | $0 for personal use; Mac app open source | Everything | Your Mac | On your Mac, a "research preview" | Mac; the others are betas |
| [Superwhisper](https://superwhisper.com/docs/billing/plans) | $0; Pro $8.49 | Unlimited with Whisper models; Parakeet is Pro | Your device on Free | Pro only | Mac, Windows, Linux, iPhone, Android |
| [Handy](https://handy.computer/) | $0, open source | Everything | Your computer | [Alpha](https://handy.computer/docs/post-processing); you connect a language model | Mac, Windows, Linux |
| [VoiceInk](https://tryvoiceink.com/) | $25 once, one Mac | 7-day trial | Your Mac, with a local model | Yes; local model or your own key | Mac; separate iPhone and iPad app |
| [MacWhisper](https://www.macwhisper.com/) | €64 once for Pro | System-wide dictation; which parts are Pro ❓ | Local models, cloud optional | Pro ❓ | Mac |
| [Aqua Voice](https://aquavoice.com/pricing) | Pro $12 ($10 yearly) | 2,000 words, once | The cloud; offline varies | ❓ to re-read | Mac, Windows, iPhone, Android |
| [Willow](https://help.willowvoice.com/en/articles/12854184-willow-pricing-plans-overview) | Pro $15 | 2,000 words a week on the better model, then a weaker one | The cloud; offline on Mac with Pro | ❓ to re-read | Mac, Windows, iPhone, Android |
| [Typeless](https://www.typeless.com/pricing) | Pro $30 ($12 yearly) | Limited words | [The cloud](https://www.typeless.com/data-controls) | Yes | ❓ to re-read |
| [Apple Dictation](https://support.apple.com/guide/mac-help/use-dictation-mh40584/mac) | Included with the Mac | Everything | Your Mac or Apple; a setting shows which | Punctuation; more on M3 Macs or later with macOS 27 | Mac |
| [Windows voice typing](https://support.microsoft.com/en-us/accessibility/windows/use-voice-typing-to-talk-instead-of-type-on-your-pc) | Included with Windows | Everything | Microsoft's servers | Punctuation; more on Copilot+ PCs | Windows |

## Where the answer is heading

- **On paper, start with Spokenly Free:** unlimited, no account, on your own computer once you pick a local model, with clean-up available. FluidVoice is the close rival on a Mac: also free, and its Mac app is open source.
- **Wispr Flow has to earn its $15** by being more accurate or leaving less to fix. Its own pages claim that; only a trial can show it.
- **Superwhisper, the live page's pick, looks weaker now:** its free plan has neither clean-up nor Parakeet, and Spokenly's free plan offers both. The live page includes neither Spokenly nor FluidVoice.
- **A line on the live page needs correcting:** it says Wispr Flow deletes audio "unless you turn on cloud storage". Wispr's help page says that switch is on by default on a computer.

## The page, section by section

1. **Opening:** who it is for, and how the page was made.
2. **Our pick:** Spokenly Free or a choice of two with FluidVoice, then "if you want…" lines for Wispr Flow, open source, and what comes with your computer.
3. **What we compared on:** the five criteria, with accuracy and speed marked as tried or not tried.
4. **App or model:** the paragraph above.
5. **Spokenly vs Wispr Flow:** the head-to-head, ending on what decides it.
6. **All options:** the table, cut to eight or so.
7. **Fine print, and what we did not check.**
8. **Data:** the table as a CSV with a link and date for each fact.

About 1,200 words.

## Later, if wanted

A small trial of Spokenly Free against Wispr Flow, with Apple Dictation as the baseline: the same ten short clips for each, counting wrong words, fixes and seconds. It would fill criteria 1 and 5. Parked until this outline is agreed.

## The skill

[`product-comparison`](../../skills/product-comparison/SKILL.md) already makes comparethe pages, and this outline follows it. It has two gaps this page shows up:

- **No outline step.** It goes from facts straight to a full page. Add one: question, criteria pool, public facts, likely answer, sections; show a person before writing a new page.
- **Nothing on trying products.** It says "Nobody tests anything". Add a short optional part: test only after the outline is agreed, only what makers' pages cannot answer, the same inputs for each product, and "not tested yet" where nobody ran it.
