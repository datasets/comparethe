# Price against quality: the frontier chart

The chart Comparethe is known for. Each option is a point, price across, quality up. An option is **on the frontier** when nothing cheaper, or at the same price, scores higher. Everything below the line is beaten on both.

## When to draw one

Draw it when one number stands for what the reader cares about, and you can source it for at least five options, the pick and the best-known name among them. Use the first of these that exists:

1. **A published test** by somebody who is not one of the makers, with its method, date and settings on the page: a benchmark, a lab, a consumer body. Read the method, not just the ranking.
2. **A measurable spec** the makers publish in the same unit: range in km, included gigabytes, minutes, resolution.
3. **A recorded trial of our own** ([trial.md](trial.md)), only if a person asked for one.

Never make up a score, average star ratings, or turn a feature list into points. No number, no chart: the table does the job. Scores weighted by each reader are a later idea; do not build them.

## Get the two axes right

- **Price is the whole price for the named reader, for the plan that was scored.** A test of a paid cloud model says nothing about the same product's free plan: call the point by its plan ("Spokenly Pro") and say the free one was not tested.
- **One measure, one scale.** Never blend two tests or two versions of one test. Where a test reports several sets, use its overall figure throughout.
- **Name who ran it and what they sell,** the sample, the settings and the limits, in a few lines under the chart. We did not run it, and the page says so. Read its limitations section and repeat what matters to the named reader (scripted speech, one run, one platform).
- **The scores belong to whoever ran the test.** Quote the ones you need with a link, check its terms, and say in `datapackage.json` that this repository's CC0 covers our prices and features, not their scores.
- **Respect the margin.** If the test gives one, two options inside it are tied, and the page says "level", not "better". If it gives none for an option, say so.
- **An unconfirmed price** is drawn hollow and does not count towards the line.
- An option with no price or no score goes in the table or a line below it, not on the chart.

## Draw it

Copy [../assets/frontier.html](../assets/frontier.html) into the page's folder as `price-vs-quality.html` and change only the `CONFIG` block. It works out the frontier itself. It opens on a **list**, best score first, with a **switch** to the price-against-quality chart; add `#chart` to the address to open on the chart.

Put the figures in `data/benchmark.csv` (option, setting tested, score, margin, price, plan, both sources, date) and keep file, chart and page in step. In the page, under `## Price against quality`:

```
<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "100%", height: "760px", border: "1px solid #dde1e4", borderRadius: "10px" }} />
```

Follow it with a full link to the chart on its own, then what the chart shows in two or three sentences: who is on the line, what the next step up costs and buys, and which famous name falls below it.

Look at both views before handing over, at full width and at phone width: no label over another or over the line (`side` moves one), and the famous names easy to find.

The chart is also the picture for announcements: add `#picture` to the address, which hides the switch, and take a screenshot.
