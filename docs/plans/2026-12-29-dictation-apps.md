# Dictation apps: comparison, data and a small test

29 December 2026. Branch `voice-dictation`. This remakes [`voice-to-text-apps`](../../voice-to-text-apps/README.md) instead of adding a page: it answers the same question, and two pages would compete and drift apart.

## Who it is for

One person who works on a Mac (Windows noted) and wants to talk instead of type, all day, into any app: emails, notes, prompts to AI tools. Hard limits: it types into whatever app is in front, works in English, and costs nothing or up to about $15 a month.

**The question to settle:** is a free app that runs on your own Mac (Spokenly) good enough, or is Wispr Flow worth paying for?

## Criteria and weights

| Criterion | Weight | Why | How we know |
|---|---|---|---|
| Gets the words right | 30 | A wrong word costs more than the time it saved | Test: word error rate |
| Little left to fix (punctuation, capitals, "um", restarts) | 25 | This is what the paid apps sell | Test: fixes per 100 words |
| Cost, and what is free | 20 | Free and unlimited is the challenge to a subscription | Makers' pages |
| Where your voice goes | 15 | The app hears everything you dictate | Makers' pages |
| Speed: end of speech to text on screen | 10 | Slow text breaks the flow; past about a second people notice *(assumed)* | Test: seconds |

The weights are our judgment, printed on the page so a reader can change them. No total is given until the test cells are filled.

## Pool (12), and the cut to 4

Spokenly, Wispr Flow, Superwhisper, Apple Dictation, Handy, VoiceInk, FluidVoice, MacWhisper, Aqua Voice, Willow, Typeless, Windows voice typing.

To test, in order:

1. **Spokenly**, free version with an on-device model: asked for.
2. **Wispr Flow**: asked for; the best-known cloud app.
3. **Apple Dictation**: already on the Mac, so the baseline any app has to beat.
4. **Superwhisper**, free version: the current page's pick.

The first two answer the question; 3 and 4 are extra if there is time. The free open-source apps (Handy, VoiceInk, FluidVoice) run the same open models as Spokenly, so the model test says something about them too. Aqua Voice, Willow and Typeless are cloud subscriptions like Wispr Flow: facts only.

## Test method

- **Clips:** 10 openly licensed recordings of real people, 5 to 25 seconds each: 2 plain, 2 names and jargon, 2 numbers and punctuation, 2 with hesitations and restarts, 2 with background noise added to a clean clip at a known level.
- **Reference text:** for each clip, the text a person would want on the page (fillers and false starts removed), written by hand before any app is run.
- **Measures:** word error rate (capitals, punctuation and fillers ignored; "20" equals "twenty"); fixes per 100 words (the same count with capitals and punctuation included); seconds from the end of the clip to the text.
- **Part A, models:** the open models the apps offer (Parakeet, Whisper) run on this Mac straight from the files. Labelled as the model's result, never an app's.
- **Part B, apps:** a person plays the same clips aloud from one web page on their Mac, with the app typing into that page. The page times each clip and saves a CSV. About 20 minutes.
- **Limits:** ten clips show large differences, not small ones; a clip played through a loudspeaker is harder than a person at the microphone; the models may have met public recordings in training. The page says all three.

## Data

`voice-to-text-apps/data/`: `apps.csv` (facts, each with a link and date), `clips.csv`, `results.csv` (one row per clip and system), `summary.csv`, and a `datapackage.json`. Scripts and the kit in `voice-to-text-apps/test/`.

## Done when

The plan, checked facts, model results with a script that repeats them, the kit and the draft page are pushed on the branch. App cells say "not tested yet" until a person runs the kit. Merging, and so publishing, waits for a yes.
