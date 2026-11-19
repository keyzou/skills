# Charts

A chart replaces a run of numbers in prose. Use it for a trend, a comparison or a before/after. One chart carries one point, and its title or caption states that point as a sentence: *the 88 °C reading is an 18-second spike*, not *Temperature over time*.

## Where it goes

- **Inline in the chat** (the default): hand-written SVG in a small HTML document, checked with `html_preview` in both `dark` and `light` appearance, then shown with `html_render` at the `contentHeight` the preview reported. Start from a template in `assets/`:
  - `assets/chart-errorbars.html`: scores with uncertainty bands, two conditions per row.
  - `assets/chart-sparse-readings.html`: a few readings over time, with an event marker.
- **On a page, or a chart type the templates don't cover** (Sankey, heatmap, waterfall, slopegraph…): use the `diagram-design` skill.

## Rules that change what the reader concludes

- **Show the uncertainty when you know it**: an error band, a noise floor, a ± in the label. Without it, a 1-point gap reads as a win. When you don't know it, the caption says *uncertainty unknown*.
- **Draw a line only between dense samples.** A line between three readings invents the values in between. Sparse readings are dots.
- **Put the event on the chart**: a dashed vertical line for a config change, a deploy or a profile switch, labelled on both sides.
- **Label values directly** next to the marks. A legend makes the eye travel.
- **Start the axis where the comparison is honest.** Bars start at zero. Dots and ranges can zoom in, as long as the axis labels make the zoom visible.
- **Credit the source of the numbers** in the caption when they come from someone else.

## Template mechanics (html_render)

- Use theme variables only: `--foreground`, `--muted-foreground`, `--border`, `--chart-1` … `--chart-6`, `--destructive`, `--font-sans`. Set no page background, no outer card, no side padding.
- Give the SVG a `viewBox` and a fixed pixel `height`. Never use `vh` or `height: 100%`.
- Keep the scale formula in a comment (`x: 48..64 pts → 150..700 px`). Compute every coordinate from it, then check one by hand.
- A fill below about 0.3 opacity disappears in dark mode. Check both appearances.
