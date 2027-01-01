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

AI code editors finish your lines and can change whole projects when asked. Paid plans start at about $10 a month. At that price, VS Code with Copilot Pro includes nearly everything the $39 plan does, except as much use.

<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "max(550px, min(614px, (1250px - 100vw) * 999))", border: "1px solid #dde1e4", borderRadius: "10px" }} />

Our score is for what a plan gives you, not how the editor feels to use. Gaps of a few points are too small to matter.

<Iframe data={{ url: "scores-and-prices.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "470px", border: "1px solid #dde1e4", borderRadius: "10px" }} />

<div style={{ overflowX: "auto", maxWidth: "calc(100vw - 40px)" }}>

| Editor and plan | Price a month | Our score | Best model included, and its test result | Use included |
|---|---|---|---|---|
| <span style={{ whiteSpace: "nowrap" }}>[VS Code + Copilot Pro+](vs-code-copilot.md)</span> | $39 | 100 | Copilot Fusion, 71% | $70 of credits a month |
| **<span style={{ whiteSpace: "nowrap" }}>[VS Code + Copilot Pro](vs-code-copilot.md)</span>** | **$10** | **99** | Claude Sonnet 5.6, 69% | $15 of credits a month |
| <span style={{ whiteSpace: "nowrap" }}>[JetBrains AI Pro](jetbrains-ai.md)</span> | $10 | 96 | Claude Opus 5.5, 66% | $10 of credits every 30 days |
| <span style={{ whiteSpace: "nowrap" }}>[Kiro Pro](kiro.md)</span> | $20 | 90 | Claude Sonnet 5.6, 69% | 1,000 Kiro credits a month |
| <span style={{ whiteSpace: "nowrap" }}>[Trae Pro](trae.md)</span> | $20 | 84 | GPT-6.1 Sol, 61% | $20 of use a month |
| <span style={{ whiteSpace: "nowrap" }}>[Zed Pro](zed.md)</span> | $10 | 84 | Claude Opus 5.5, 66% | $5 of use a month |
| <span style={{ whiteSpace: "nowrap" }}>[Devin Desktop Pro](devin-desktop.md)</span> (was Windsurf) | $20 | 84 | Claude Opus 5.5, 66% | Not stated; its own model is free |
| <span style={{ whiteSpace: "nowrap" }}>[Google Antigravity](antigravity.md)</span>, AI Pro | $20 | 63 | Claude Opus 5.5, 66% | Not stated |
| **<span style={{ whiteSpace: "nowrap" }}>[Google Antigravity](antigravity.md)</span>, free** | **$0** | **51** | Gemini Helium, 61% | Not stated |
| <span style={{ whiteSpace: "nowrap" }}>[Grok Build Plus](grok-build.md)</span> (was Cursor) | $8 | 27 | Grok 4.7, 39% | Not stated |

</div>

All of them run on Mac, Windows and Linux.

## Which one?

- **For most people:** VS Code with Copilot Pro, $10. It has models from all three leading labs and the biggest allowance at the price. The very top models (Claude Opus and Fable, GPT Astra and Sol, Gemini Neon and Carbon) [need Pro+ at $39](https://docs.github.com/en/copilot/reference/ai-models/supported-models).
- **To pay nothing:** Google Antigravity. Its free plan includes [Gemini Helium](https://antigravity.google/docs/models), whose 61% is close to the paid plans' best. The catch is a weekly limit that Google does not put a number on.
- **If you use Cursor:** it is [now called Grok Build](https://cursor.com/). Existing customers [keep their old plan](https://docs.grok.com/build/agents-window/models-and-pricing). New ones get only its own models for $8. At $30, Claude, GPT and Gemini are there, but each use is billed on top.
- **If agents work for you most of the day:** no $10 allowance will last. Look at Devin Desktop Pro at $20: its own SWE-2.1 model is [free to use, with no end date](https://docs.devin.ai/desktop/models), though we found no independent test of it.
- **If you live in IntelliJ or PyCharm:** JetBrains AI Pro. It works in the free versions of both.

## About the scores

The score is our judgement, from three things a plan gives you:

- **The best model included (50 points).** Each plan's best model, by its result on [Terminal-Bench 4.1](https://www.tbench.ai/?version=4.1), an open test of 66 hard tasks. The top result, 71%, gets all 50.
- **Choice of labs (25).** A third each for models from Anthropic, OpenAI and Google, because the lead keeps changing hands.
- **Included use (25).** Full marks if the maker states an allowance worth at least the plan's price; half if it is worth less, or if only the maker's own model is free; none if no amount is stated.

With weights of 70, 15 and 15, or a third each, the top three stay the same.

What the score leaves out:

- **The editor itself.** We did not test these products. Nearly every model was run in its own lab's tool, at its highest setting, so the results show what the model can do, not how well each editor uses it. Grok Build Plus is [fixed at medium](https://docs.grok.com/build/agents-window/models-and-pricing).
- **How far the allowance goes.** Claude Sonnet 5.6 used about $5 of model time per attempt on that test. So $15 covers about three long, hard jobs at full power, and Zed's $5 about one.
- **Copilot Free** ($0) gives 2,000 code completions a month and [picks the model for you](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing), so it has no score.

Not here: [Cline](https://cline.bot) closed to new sign-ups in December 2026, and [Firebase Studio](https://firebase.studio/) closes on 22 March 2027. Claude Code and Codex are agents, not editors.

Prices are for one developer, billed by the month, before tax, from the makers' own pages on 1 January 2027. Download the [scores, parts and sources](https://github.com/datasets/comparethe/blob/main/ai-code-editors/data/scores.csv).

## The editors, one by one

### VS Code with Copilot

[![VS Code with GitHub Copilot's website, January 2027](assets/screens/vs-code-copilot.jpg)](vs-code-copilot.md)

Visual Studio Code is Microsoft's free editor, and GitHub Copilot is the AI inside it. At $10 a month it has the best score of any plan under $39. **Watch out:** $5 of the $15 is an extra that ["may change over time"](https://github.com/features/copilot/plans).

[More on VS Code with GitHub Copilot: prices, models and score](vs-code-copilot.md)

### JetBrains AI

[![JetBrains AI's website, January 2027](assets/screens/jetbrains-ai.jpg)](jetbrains-ai.md)

JetBrains AI adds chat, completions and agents to IntelliJ IDEA, PyCharm and the other JetBrains editors. It is the natural choice if you already work in one. **Watch out:** Some JetBrains editors cost extra. IntelliJ IDEA and PyCharm have [free](https://www.jetbrains.com/idea/) [versions](https://www.jetbrains.com/pycharm/).

[More on JetBrains AI: prices, models and score](jetbrains-ai.md)

### Kiro

[![Kiro's website, January 2027](assets/screens/kiro.jpg)](kiro.md)

Kiro is Amazon's AI code editor. It can write a feature up as a spec first, then build from it. **Watch out:** No Google models, and the newest GPT models are [for enterprise customers only](https://kiro.dev/docs/models/).

[More on Kiro: prices, models and score](kiro.md)

### Trae

[![Trae's website, January 2027](assets/screens/trae.jpg)](trae.md)

Trae is an AI code editor from ByteDance, the company behind TikTok. The $20 plan comes with $20 of use, stated plainly. **Watch out:** No Claude models unless you bring your own key.

[More on Trae: prices, models and score](trae.md)

### Zed

[![Zed's website, January 2027](assets/screens/zed.jpg)](zed.md)

Zed is an open-source editor written for speed. Its $10 plan includes the top models that Copilot keeps for its $39 plan, but very little use of them. **Watch out:** $5 of use a month goes fast with top models. After that you pay the lab's price [plus 10%](https://zed.dev/pricing).

[More on Zed: prices, models and score](zed.md)

### Devin Desktop (was Windsurf)

[![Devin Desktop's website, January 2027](assets/screens/devin-desktop.jpg)](devin-desktop.md)

Devin Desktop is [the new name for Windsurf](https://devin.ai/desktop). It is the one to look at if agents do much of your work, because its own model does not use up your quota. **Watch out:** It does not say how big the quota for other labs' models is.

[More on Devin Desktop: prices, models and score](devin-desktop.md)

### Google Antigravity

[![Google Antigravity's website, January 2027](assets/screens/antigravity.jpg)](antigravity.md)

Antigravity is Google's tool for building software with agents. Its free plan is the best free option on our chart. **Watch out:** Google does not say how much use any plan includes.

[More on Google Antigravity: prices, models and score](antigravity.md)

### Grok Build (was Cursor)

[![Grok Build's website, January 2027](assets/screens/grok-build.jpg)](grok-build.md)

[Cursor is now Grok Build](https://cursor.com/), sold as part of a subscription that also covers Grok and X. The $8 plan is the cheapest here, and includes only its own models. **Watch out:** Claude, GPT and Gemini need the $30 plan, and even there [each use is billed on top](https://docs.grok.com/build/agents-window/models-and-pricing).

[More on Grok Build: prices, models and score](grok-build.md)

See also: [AI website builders](https://datahub.io/compare/ai-website-builders).
