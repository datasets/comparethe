---
title: "AI code editors compared: Cursor, VS Code, Windsurf and more"
description: "AI code editors on one chart, by our score and price: Cursor (now Grok Build), VS Code with Copilot, Windsurf (now Devin Desktop), Zed, Kiro, Trae, Google Antigravity and JetBrains AI. January 2027."
date: 2027-01-01
created: 2025-01-08
source: https://github.com/datasets/comparethe/tree/main/ai-code-editors
hero_image: assets/hero.jpg
hero_image_alt: "Two programmers in 1946 standing at the ENIAC computer, setting switches and cables on its panels"
hero_image_source: "https://commons.wikimedia.org/wiki/File:Two_women_operating_ENIAC_(full_resolution).jpg"
---

AI code editors finish your lines and can change whole projects when asked. Most charge $10 or $20 a month. VS Code with Copilot Pro, $10, scores level with its $39 plan. We score the AI models you get, not the editor.

<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "max(550px, min(614px, (1250px - 100vw) * 999))", border: "1px solid #dde1e4", borderRadius: "10px" }} />

Paying more buys little better AI here. With Copilot it buys more use: the $39 plan comes with $70 of use, the $10 plan with $15. Gaps of three or four points are too small to matter.

<Iframe data={{ url: "scores-and-prices.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "470px", border: "1px solid #dde1e4", borderRadius: "10px" }} />

<div style={{ overflowX: "auto", maxWidth: "calc(100vw - 40px)" }}>

| Editor and plan | Price a month | Our score | Best model included, and its test result | Use included |
|---|---|---|---|---|
| <span style={{ whiteSpace: "nowrap" }}>[VS Code + Copilot Pro+](vs-code-copilot.md)</span> | $39 | 100 | Copilot Fusion (GitHub's mix of models), 71% | $70 of credits a month |
| **<span style={{ whiteSpace: "nowrap" }}>[VS Code + Copilot Pro](vs-code-copilot.md)</span>** | **$10** | **98** | Claude Sonnet 5.6, 69% | $15 of credits a month |
| <span style={{ whiteSpace: "nowrap" }}>[Zed Pro](zed.md)</span> | $10 | 95 | Claude Opus 5.5, 66% | $5 a month |
| <span style={{ whiteSpace: "nowrap" }}>[Devin Desktop Pro](devin-desktop.md)</span> (was Windsurf) | $20 | 95 | Claude Opus 5.5, 66% | Not stated; its own model is free |
| <span style={{ whiteSpace: "nowrap" }}>[JetBrains AI Pro](jetbrains-ai.md)</span> | $10 | 85 | Claude Opus 5.5, 66% | $10 of credits every 30 days |
| <span style={{ whiteSpace: "nowrap" }}>[Google Antigravity](antigravity.md)</span>, AI Pro | $20 | 85 | Claude Opus 5.5, 66% | Not stated |
| <span style={{ whiteSpace: "nowrap" }}>[Kiro Pro](kiro.md)</span> | $20 | 78 | Claude Sonnet 5.6 (experimental), 69% | 1,000 Kiro credits a month |
| <span style={{ whiteSpace: "nowrap" }}>[Trae Pro](trae.md)</span> (US models) | $20 | 70 | GPT-6.1 Sol, 61% | $20 a month |
| **<span style={{ whiteSpace: "nowrap" }}>[Google Antigravity](antigravity.md)</span>, free** | **$0** | **70** | Gemini Helium, 61% | Not stated |
| <span style={{ whiteSpace: "nowrap" }}>[Grok Build Plus](grok-build.md)</span> (was Cursor) | $8 | None | Grok 4.7, not tested as sold | Not stated |

</div>

## Which one?

- **For most people:** VS Code with Copilot Pro, $10. Its best model, Claude Sonnet 5.6, beat the dearer Opus 5.5 on the test, and GPT-6.1 Terra and Gemini Helium come with it. Its $15 of use covers about three long, hard jobs a month. Claude Opus and Fable, GPT Astra and Sol, and the top Gemini models [need Pro+ at $39](https://docs.github.com/en/copilot/reference/ai-models/supported-models).
- **If you already pay for Claude or ChatGPT:** try Zed's free plan first. It can [use your subscription](https://zed.dev/docs/ai/use-an-existing-subscription). VS Code [takes ChatGPT](https://code.visualstudio.com/docs/agents/run/agent-harnesses) too.
- **To pay nothing:** Google Antigravity. Its free model, [Gemini Helium](https://antigravity.google/docs/models), solved 61% of the test. The weekly limit has no number on it.
- **If you use Cursor:** it is [now called Grok Build](https://cursor.com/). Keep your old plan if you have one: it [carries on](https://docs.grok.com/build/agents-window/models-and-pricing). New customers get only its own models for $8, and pay extra for others from $30.
- **If agents work for you most of the day:** no $10 plan will last. Devin Desktop Pro, $20, lets you use its own SWE-2.1 model [free, with no end date](https://docs.devin.ai/desktop/models). We found no test of it.
- **If you live in IntelliJ or PyCharm:** JetBrains AI Pro, $10, used through [JetBrains Air](https://www.jetbrains.com/air/ides/). Air replaces the old AI Assistant, whose support ends on 8 January 2027.
- **If your code is private:** [Zed](https://zed.dev/terms) and [JetBrains](https://www.jetbrains.com/legal/docs/terms/jetbrains-ai-platform/) don't train AI on your work unless you agree. Copilot, Kiro, Trae and Antigravity do unless you switch it off, and Devin Desktop lets only paying users do that. Grok Build does [if Privacy Mode is off](https://cursor.com/data-use).

## About the scores

The score is our judgement, from two things:

- **The best model included (70 points).** Each plan's best model, by its result on [Terminal-Bench 4.1](https://www.tbench.ai/?version=4.1), 66 hard tasks. The top result, 71%, gets all 70.
- **Choice of strong models (30).** Ten points each if the plan has an Anthropic, OpenAI or Google model that solved at least half the test.

With other sensible weights the top four stay the same. Trae has [more models outside the US](https://docs.trae.ai/ide/models), and would score 81 there.

Not in the score:

- **How much you can use it.** Some makers don't say. Claude Sonnet 5.6 cost about $5 for each attempt at a test task, and Opus 5.5 about $14. So Zed's $5 covers under half of one with Opus.
- **The editor itself.** We did not test these products. Nearly every model was run in its own lab's tool, at its highest setting.
- **Grok Build Plus, and Copilot Free,** which [picks the model for you](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing). Grok Build Plus [runs its models at medium effort](https://docs.grok.com/build/agents-window/models-and-pricing), and we found no result for that. At a higher setting Grok 4.7 got 39%.

Left out: [Cline](https://cline.bot), closed to new sign-ups, and [Firebase Studio](https://firebase.studio/), which closes on 22 March 2027.

Prices are for one developer, before tax, from makers' own pages on 1 January 2027. Download the [scores, parts and sources](https://github.com/datasets/comparethe/blob/main/ai-code-editors/data/scores.csv).

## The editors, one by one

### VS Code with Copilot

[![VS Code with GitHub Copilot's website, January 2027](assets/screens/vs-code-copilot.jpg)](vs-code-copilot.md)

Visual Studio Code is Microsoft's free editor, and GitHub Copilot is the AI inside it. At $10 a month it has the best score of any plan under $39. **Watch out:** $5 of the $15 is an extra that ["may change over time"](https://github.com/features/copilot/plans).

[More on VS Code with GitHub Copilot: prices, models and score](vs-code-copilot.md)

### Zed

[![Zed's website, January 2027](assets/screens/zed.jpg)](zed.md)

Zed is an open-source editor written for speed. Its $10 plan includes the top models that Copilot keeps for its $39 plan, but very little use of them. **Watch out:** $5 of use a month goes fast with top models. Zed charges the lab's price [plus 10%](https://zed.dev/pricing).

[More on Zed: prices, models and score](zed.md)

### Devin Desktop (was Windsurf)

[![Devin Desktop's website, January 2027](assets/screens/devin-desktop.jpg)](devin-desktop.md)

Devin Desktop is [the new name for Windsurf](https://devin.ai/desktop). It is the one to look at if agents do much of your work, because its own model does not use up your quota. **Watch out:** It does not say how big the quota for other labs' models is.

[More on Devin Desktop: prices, models and score](devin-desktop.md)

### JetBrains AI

[![JetBrains AI's website, January 2027](assets/screens/jetbrains-ai.jpg)](jetbrains-ai.md)

JetBrains AI works inside IntelliJ IDEA, PyCharm and the other JetBrains editors, now through a plugin called JetBrains Air. It is the natural choice if you already work in one. **Watch out:** Air is [still a preview](https://plugins.jetbrains.com/plugin/33314-air), and AI Assistant, which it replaces, loses support [on 8 January 2027](https://www.jetbrains.com/air/ides/).

[More on JetBrains AI: prices, models and score](jetbrains-ai.md)

### Google Antigravity

[![Google Antigravity's website, January 2027](assets/screens/antigravity.jpg)](antigravity.md)

Antigravity is Google's tool for building software with agents. Its free plan includes a strong model, Gemini Helium. **Watch out:** Google does not say how much use any plan includes.

[More on Google Antigravity: prices, models and score](antigravity.md)

### Kiro

[![Kiro's website, January 2027](assets/screens/kiro.jpg)](kiro.md)

Kiro is Amazon's AI code editor. It can write a feature up as a spec first, then build from it. **Watch out:** No Google models, and the newest GPT models are [for enterprise customers only](https://kiro.dev/docs/models/).

[More on Kiro: prices, models and score](kiro.md)

### Trae

[![Trae's website, January 2027](assets/screens/trae.jpg)](trae.md)

Trae is an AI code editor from ByteDance, the company behind TikTok. The $20 plan comes with $20 of use. **Watch out:** No Claude models unless you bring your own key.

[More on Trae: prices, models and score](trae.md)

### Grok Build (was Cursor)

[![Grok Build's website, January 2027](assets/screens/grok-build.jpg)](grok-build.md)

[Cursor is now Grok Build](https://cursor.com/), sold as part of a subscription that also covers Grok and X. The $8 plan is the cheapest here, and includes only its own models. **Watch out:** Claude, GPT and Gemini need the $30 plan, and even there [each use is billed on top](https://docs.grok.com/build/agents-window/models-and-pricing).

[More on Grok Build: prices, models and score](grok-build.md)

See also: [AI website builders](https://datahub.io/compare/ai-website-builders).
