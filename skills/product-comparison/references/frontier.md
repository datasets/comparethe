# The chart: a frontier or ranked bars

The chart Comparethe is known for. Each option is a point, price across, quality up. An option is **on the frontier** when nothing cheaper, or at the same price, scores higher. Everything below the line is beaten on both.

## When to draw one

Draw it when one number stands for what the reader cares about, and you can source it for at least five options, the pick and the best-known name among them. Use the first of these that exists:

1. **A published test** by somebody who is not one of the makers, with its method, date and settings on the page: a benchmark, a lab, a consumer body. Read the method, not just the ranking.
2. **A measurable spec** the makers publish in the same unit: range in km, included gigabytes, minutes, resolution.
3. **A recorded trial of our own** ([trial.md](trial.md)), only if a person asked for one.

Never make up a score, average star ratings, or turn a feature list into points. No number, no chart: the table does the job. Scores weighted by each reader are a later idea; do not build them.

## Which of the two charts

Sketch the frontier first, then ask whether its shape says something.

| What the figures look like | Chart |
|---|---|
| Prices spread out, and the line climbs in three or more steps, each bigger than the test's margin (cars by range, storage by price) | **Frontier:** [../assets/frontier.html](../assets/frontier.html) |
| Prices bunch at one or two values, or the line is nearly flat, or most labels crowd one column (dictation apps: $0 or $144, top five within three points) | **Ranked bars,** score as length, price in its own column, free ones in the highlight colour: [../assets/ranked.html](../assets/ranked.html) |

If a reader would need the line explained, it is the wrong chart. With bars, say what paying more buys in the one sentence under the chart.

## Get the figures right

- **Price is the whole price for the named reader, for the plan that was scored.** A test of a paid cloud model says nothing about the same product's free plan: call the point by its plan ("Spokenly Pro") and say the free one was not tested.
- **One measure, one scale.** Never blend two tests or two versions of one test. Where a test reports several sets, use its overall figure throughout.
- **Name who ran it and what they sell,** the sample, the settings and the limits, in a short paragraph below the table, never above the chart. Read its limitations section and repeat what matters to the named reader (scripted speech, one run, one platform).
- **The scores belong to whoever ran the test.** Quote the ones you need with a link, check its terms, and say in `datapackage.json` that this repository's CC0 covers our prices and features, not their scores.
- **Respect the margin.** If the test gives one, two options inside it are tied, and the page says "level", not "better". If it gives none for an option, say so.
- **An unconfirmed price** is drawn hollow (striped, in bars) and does not count towards the line.
- An option with no price or no score goes in the table or a line below it, not on the chart.

## Draw it

Copy the asset into the page's folder (`price-vs-quality.html` for a frontier, `scores-and-prices.html` for bars) and change only the `CONFIG` block. It sorts the bars, or works out the frontier, from the exact figures and shows them rounded. It is drawn to fit the page's column.

**The chart goes at the top, straight after the opening two or three sentences, and the table straight under it.** Both are always in view: no switch, because readers miss it.

Put the figures in `data/benchmark.csv` (option, setting tested, score, margin, price, plan, both sources, date) and keep file, chart and page in step. In the page:

```
<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "100%", height: "530px", border: "1px solid #dde1e4", borderRadius: "10px" }} />
```

For bars, the height is about 170px plus 28px a row (510px for twelve); check there is no empty strip below and nothing cut off on a phone.

Follow it with one line: what the chart shows about paying more, and which gaps are too small to matter.

Look at it before handing over, at 546 pixels (the page's column) and at phone width: no label over another or over the line (`side` moves one), and the famous names easy to find.

The chart is also the picture for announcements: take a screenshot of it.
