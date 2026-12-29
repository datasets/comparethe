# product-comparison

For people browsing the repo. Agents read [SKILL.md](SKILL.md); this file is not loaded.

**What it does:** turns a topic ("screen recorders", "Zapier alternatives") into a comparison page for [datahub.io/compare](https://datahub.io/compare): who it is for, one answer (a pick, or a choice and what tips it), why, a table of every option, each price dated and linked to the maker's own page, and a hero image. A second, fresh agent then checks every price and claim against the makers' pages, and a third reads the page as a visitor and says whether it would act on it, before it is published.

**Install:**

```bash
npx skills add datasets/comparethe
```

Or symlink `skills/product-comparison` into `~/.claude/skills/` and `~/.agents/skills/`. It is meant to be used inside a clone of `datasets/comparethe`.

**Try it:** "Remake the screen-recorder page with the product-comparison skill." or "Write a new comparison of password managers for a family."

**What is in it:**

- [SKILL.md](SKILL.md): the thirteen steps and the rules.
- [references/facts.md](references/facts.md): how to read a maker's page, and what to do when it is blocked, silent, in another currency or contradicts itself.
- [references/page.md](references/page.md): the frontmatter, the shape of a page, what breaks a page on DataHub, and how to choose and credit a hero image.
- [references/check.md](references/check.md): the briefs for the checker, its second pass and the reader, and what to do with their reports.
- [references/frontier.md](references/frontier.md) with [assets/frontier.html](assets/frontier.html) and [assets/ranked.html](assets/ranked.html): which chart to use, and the two to copy.
- [references/product-pages.md](references/product-pages.md) and [scripts/homepage-shot.mjs](scripts/homepage-shot.mjs): a page for each product, in one layout, with a screenshot of its homepage.
- [references/trial.md](references/trial.md): optional, for when a person asks for the products to be tried.

**Where it comes from:** Rufus Pollock's [tool-evaluation](https://github.com/rufuspollock/skills/tree/main/skills/tool-evaluation) skill, which helps one person choose a tool in a chat. This one keeps its method (job stories, a few criteria taken from them, a pick and a backup, prices only from the maker's page with a date) and changes three things for a public page:

- The reader is a kind of person, named in the first line, so there are no personal weights or 1 to 5 totals; a blended quality score, where a chart needs one, shows its parts and weights. The table uses ✅ 🟡 ❌ with a few words each, one criterion is marked as key, and the pick comes with "if you…" alternatives.
- We have not used the products, so there is no trial plan unless a person asks for one. The page says it was compared from published information, and lists what was not checked.
- A second agent checks the page against the makers' pages, and a third reads it as a visitor, before it goes live.

The page shape is taken from [Web analytics tools compared](https://datahub.io/compare/web-analytics).

**Status:** draft, December 2026. First used on 26 December 2026 to remake ten pages (one of them hardware), refresh two (and correct four older pages a person wrote) and write eight from stubs, none of them published; a reader's read sent four of the first nine back for repair, and the skill was then rewritten on a fresh agent's critique; see [test-log.md](test-log.md).
