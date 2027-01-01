# The charts: a frontier and ranked bars

The chart Comparethe is known for. Each option is a point, price across, quality up. An option is **on the frontier** when nothing cheaper, or at the same price, scores higher. Everything else is beaten: something at the same price or less scores higher.

## When to draw one

Draw it when quality can be put as a number for at least five options, the best-known names among them. The number is, in this order:

1. **Our overall score:** the two to four things that matter most to the buyer, combined into one figure out of 100. This is the normal case, because quality is rarely one thing. How: next section.
2. **One published test or measured spec on its own,** when it already covers most of what a buyer means by "good" (how often dictated text is ready to send), or when nothing else is sourced for every option.

The figures behind either come from, best first: a published test by somebody who is not one of the makers, with its method and date (read the method, not just the ranking); a spec the makers publish in the same unit, such as range or included gigabytes; a yes/no fact from the makers' pages; a recorded trial of our own ([trial.md](trial.md)), only if a person asked for one.

Price against one narrow spec is often a dull chart. Never give a product a number with nothing behind it, and never average star ratings. Nothing sourced, no chart: the table does the job.

## Our overall score

It is our judgement and the page says so. A reader must be able to see how it was made.

1. Pick the two to four things that matter most to the named reader. Each needs a sourced figure or fact for every product on the chart.
2. Turn each into 0 to 100 with a stated rule: what counts as 0 and as 100 for a buyer. A yes/no fact is 0 or 100.
3. Give each a weight in round numbers that add to 100. Fix the weights before looking at who wins. Price is never a part: it is the other axis.
4. Multiply, add, round. Call it "Our score" on the chart.
5. Say how in one or two sentences under the table: the parts, the weights, why. Put parts, weights and result in `data/`.
6. Try two other sensible sets of weights. If the leader changes, say so on the page.

Worked example, invented figures, with weights of 60 for accuracy, 25 for ease of fixing and 15 for working offline:

| | Accuracy (60) | Easy to fix (25) | Works offline (15) | Our score |
|---|---|---|---|---|
| Tool A | 85 | 70 | 0 | 51 + 17.5 + 0 = **69** |
| Tool B | 75 | 60 | 100 | 45 + 15 + 15 = **75** |

Rules learned from scoring ten pages, each of which a checker caught us breaking:

- **Silence is not a no.** Where a maker does not say, look in its help pages and changelog first; then use the lowest step above zero or leave the product out, and write "not stated".
- **One definition for every product,** and read at the level of the plan that was scored: limits on paid add-ons, on single networks or on one phone system often undo a full mark.
- **Half marks for half a feature,** by one stated rule (only on newsletters, plan not stated). When many products tie at the top, look first for marks given too freely.
- **Before naming the cheapest, search for a cheaper newcomer.** Research from a list of known names missed the tool that became the pick.
- **How much use you get** (credits, posts, number of devices) is a column in the table, not a part of the score.
- **Include every plan one person can buy.** A dearer plan from a maker already on the page may beat the big name for less.
- **Score a figure on a straight line, not in bands.** With bands, whoever draws the edge picks the winner: a projector 50 lumens short lost 20 points. Where two units nearly match (ISO and ANSI lumens), say how far apart they are, what that is worth in points, and call smaller gaps level.
- **The pick must win its own test:** if something cheaper scores the same, that is the pick. Beside the pick, name its nearest cheaper rival and say what the extra money buys.
- **Say beside the chart what the score leaves out** when a reader would assume it is in there (an AI builder's designs, a projector's picture).

A product missing a part is left off the chart and named below it, not guessed. A bonus, not needed: the open data lets readers put in their own weights. Do not build controls for that on the page.

## Both charts, frontier first

The page opens with the frontier and, one sentence later, the ranked bars. They answer different questions: the frontier shows what paying more buys, the bars rank every product by name and can be sorted.

- **Frontier:** [../assets/frontier.html](../assets/frontier.html). Plot the points and draw no line: readers see which are high and to the left. Turn the line on (`line: true`) only when it climbs in three or more clear steps and a reader would get it without help. A flat picture is still a finding, "paying more buys little"; say so in the sentence under it. Colour by free or paid, the same colours as the bars.
- **Ranked bars:** [../assets/ranked.html](../assets/ranked.html). Score as length, price in its own column, free ones in the highlight colour. Readers click a heading to sort by name, score or price; a Markdown table cannot do that.
- **Bars only** if every option costs the same, or most are free and the rest give no clear price (habit trackers).

**Prices by the month for anything sold as a subscription:** the yearly plan divided by 12, labelled "a month, paid yearly", with the by-the-month price in the text or on the product's page. Months are how people think about these prices.

## Get the figures right

- **Price is the whole price for the named reader, for the plan that was scored.** A test of a paid cloud model says nothing about the same product's free plan: call the point by its plan ("Spokenly Pro") and say the free one was not tested.
- **One measure, one scale.** Never mix two tests, or two versions of one test, as if they were the same measure; combining different measures is our overall score, with its parts and weights shown. Where a test reports several sets, use its overall figure throughout.
- **Name who ran it and what they sell,** the sample, the settings and the limits, in a short paragraph below the table, never above the chart. Read its limitations section and repeat what matters to the named reader (scripted speech, one run, one platform).
- **The scores belong to whoever ran the test.** Quote the ones you need with a link, check its terms, and say in `datapackage.json` that this repository's CC0 covers our prices and features, not their scores.
- **Respect the margin.** If the test gives one, two options inside it are tied, and the page says "level", not "better". If it gives none for an option, say so.
- **An option with an unconfirmed price is left off the frontier,** and the page says so. In the bars it stays, striped, with both prices given.
- An option with no price or no score goes in the table or a line below it, not on the chart.

## One product, several prices

A product is often two or three offers: free, first paid plan, top plan. AI model charts show this well, with several versions or effort levels from one maker on the same chart. Do it when the versions differ in what the chart measures.

- **The step that matters most is free to first paid.** That is the choice most readers face, so show both wherever both have a figure. Add a third only if people really weigh it up. Never every plan.
- **Make the family visible:** same colour or symbol for one product, a thin line joining its points, labels such as "Tool A Free" and "Tool A Pro". In bars, put a product's plans in neighbouring rows. With many products, colour only the ones with two or more points.
- **Each point needs its own figure.** Never give the free plan the paid plan's score. If only one was tested, plot that one and say the other was not.
- **If the quality is the same and only limits or features differ,** use one point, and put what paying adds in the table.

## Draw it

Easiest: build the charts, table and data together with [../scripts/pagelib.py](../scripts/pagelib.py), so a corrected fact changes everywhere at once. By hand: copy both assets into the page's folder (`price-vs-quality.html` for the frontier, `scores-and-prices.html` for the bars) and change only the `CONFIG` block. They sort the bars and work out the frontier from the exact figures and show them rounded. The frontier draws itself at whatever width it is given.

**The charts go at the top, straight after the opening two or three sentences, and the table straight under them.** All are always in view: no switch, because readers miss it.

Put the figures in `data/benchmark.csv` (option, setting tested, score, margin, price, plan, both sources, date) and keep file, chart and page in step. In the page:

```
<Iframe data={{ url: "price-vs-quality.html" }} style={{ width: "max(100%, min(100% + 300px, 100% + 21vw, 100% + (100vw - 1023px) * 999))", maxWidth: "none", height: "max(550px, min(614px, (1250px - 100vw) * 999))", border: "1px solid #dde1e4", borderRadius: "10px" }} />
```

That width lets a chart spread past the text into the empty space on the right on a computer (up to 300px more), and fills the column on a phone or tablet. Only charts get it, not tables or text. Use the same width for the bars, with a plain height of about 200px plus 28px a row (540px for twelve); check there is no empty strip below and nothing cut off on a phone.

Follow the frontier with one or two sentences: what the chart shows about paying more, and which gaps are too small to matter.

Keep charts light: DataHub pages are always white, so a chart that follows the reader's dark mode looks like a black slab.

A table of five or more columns pushes the whole page wider than a phone. Wrap it, with a blank line either side of the table, so that only the table scrolls: `<div style={{ overflowX: "auto", maxWidth: "calc(100vw - 40px)" }}>` … `</div>`.

Look at it before handing over, at 350, 494, 621 and 960 pixels wide: no label over another or over the line (`side` moves one, `phone` moves it on narrow screens only, `nudge` parts two points that hide each other), and the famous names easy to find.

The chart is also the picture for announcements: take a screenshot of it.
