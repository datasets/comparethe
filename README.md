# CompareThe

Data-driven product comparisons, published at [datahub.io/compare](https://datahub.io/compare): what paying more buys, with the figures behind each page open to check and reuse. Where quality can be measured, a page plots price against quality and marks the frontier, the options that nothing else beats for the same money or less.

Each folder is one comparison: a `README.md` plus the charts, images and data it uses. DataHub publishes a folder as `datahub.io/compare/<folder>` and updates it when this repo changes.

- The title, description and date DataHub shows come from the frontmatter at the top of each folder's `README.md` (no `# heading`: DataHub prints the title). Other `.md` files in the folder become sub-pages and need a `title` and `date` too.
- `items.csv` lists the folders that are published; its titles and descriptions are only used when a folder is first registered.
- `scripts/publish.sh` registers the listed folders with DataHub (needs the `dh` tool and a DataHub team login).
- `scripts/check-live.py` checks every live page, its links, images and charts. Run it a few minutes after a push.
- Pages are compiled as MDX: write a bare `<` as `&lt;`, avoid `<style>` blocks, and show an HTML chart with `<Iframe data={{ url: "chart.html" }} style={{ width: "100%", height: "900px" }} />`. Link to another comparison, or to a chart file, with its full `https://datahub.io/compare/...` address.
- Folders not in `items.csv` are stubs waiting to be filled in.

## Writing a comparison

Use the [product-comparison](skills/product-comparison/README.md) skill: who the page is for, one pick, a table of every option, a price-against-quality chart where there is a number to plot, each price dated and linked to the maker's own page, then a second agent's check before it goes live. Install it with `npx skills add datasets/comparethe`, or point your agent at `skills/product-comparison/SKILL.md`. We compare from published information and say so; pages carry no affiliate links, and say plainly that AI agents made them.

Moved here from [comparethe/comparethe](https://github.com/comparethe/comparethe) (the comparethe.co site) in December 2026. Content is CC0.
