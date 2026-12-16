# Plan for the HTML versions of the report figures

Course Prompt 7.5, December 16, 2026. Plan only: no page is built yet. The explorer's summary table has been made (see "The explorer").

The HTML report redraws every figure in the LaTeX report with its own CSS and JavaScript, with no image files and no libraries from the web. Every view reads a small summary table that is written into the page. None reads the 183,544 rows of `data/processed/hundred_mile_finishes.csv` directly.

"Tested" means the interaction was tried in `scratch/` (Prompt 7.4). "Untested" means it is proposed here and has not been tried.

## Report figures and the explorer

| View | Sub-question it serves | Static or interactive | What the reader can do | What changes on screen | Data it needs (data points) |
|---|---|---|---|---|---|
| Figure 5: median finish time by tenth of average past placement (bars) | 5 | Interactive (untested) | Hover a bar | A box gives the tenth, its median finish hours and n | `output/tables/fig05_summary.csv`: 10 rows (tenth, rows, median finish hours); 10 bars |
| Figure 7: age by top half, for all finishers, men and women (box plots) | 7 | Interactive (untested) | Hover a box | A box appears with the group's n, mean, quartiles, median and whisker ends | `output/tables/fig07_summary.csv`: 6 rows × 9 columns; 6 boxes |
| Figure 8: share in the top half by prior-ultras group (bars) | 8 | Static | Nothing | Nothing | `output/tables/fig08_summary.csv`: 6 rows (group, rows, rows in the top half, share); 6 bars |
| Figure 9: median finish time by prior-ultras group, one line per age band | 9 | Interactive (tested) | Click an age band in the legend to hide or show it; double-click to show only that band; hover a point | Lines appear and disappear (each keeps its color); a box gives age band, prior-ultras group, median hours and n | `output/tables/fig09_summary.csv`: 30 rows (5 age bands × 6 groups); 30 points |
| Figure 11: missing vs not missing, median finish time and top-half share (dot plot) | 11 | Static | Nothing | Nothing | `output/tables/fig11_summary.csv`: 4 rows (2 variables × missing / not missing); 8 dots |
| Figure 12: correlation of each target (finish time, top half) with each predictor (age, prior ultras, average past placement), dot chart in two panels | 12 | Static | Nothing (n is under each predictor) | Nothing | `output/tables/fig12_summary.csv`: the 6 target-with-predictor rows of its 10 pairs; 6 dots |
| Explorer: finish time by average past placement, for the age band and prior-ultras group the reader picks | 5, 7, 8, 9 | Interactive (untested) | Choose an age band and a prior-ultras group from two menus | The bar chart of median finish time by tenth of average past placement redraws; the summary line updates: rows, median finish hours, rows in the top half and share in the top half for the chosen runners | `output/tables/explorer_summary.csv` (from `scripts/24_explorer_table.py`): 588 rows; 11 bars on screen |

## The explorer

- **Control 1, age band:** a menu with All ages, under 30, 30-39, 40-49, 50-59, 60+, Age missing. It starts at All ages.
- **Control 2, prior-ultras group:** a menu with All, 0, 1-4, 5-9, 10-24, 25-49, 50+. It starts at All.
- **Chart that updates:** the median finish time in each tenth of average past placement, plus one bar for "average past placement missing". This is Figure 5 drawn for the chosen runners. With both menus at their starting values, it matches Figure 5.
- **Summary that updates:** one line above the chart: "n runners, median finish time h, k of n (s%) in the top half". It updates whenever either menu changes.
- **Data it needs:** `output/tables/explorer_summary.csv`, made by `scripts/24_explorer_table.py` (run December 16, 2026) from `data/processed/hundred_mile_finishes.csv`. It uses the 183,540 finishes with a finish time and has one row for each combination of age band (7 choices including All) × prior-ultras group (7 choices including All) × tenth of average past placement (10 tenths plus Missing, and All for the summary line): 7 × 7 × 12 = 588 rows. Each row holds the rows, median finish hours, rows with top half known, rows in the top half, share in the top half, and a "Small group" mark.
  - The starting view (both menus at All) matches Figure 5 tenth by tenth (for example, 0.0-0.1: 22.16 h, n = 8,858). The summary line matches all finishers: 27.91 h, 90,791 of 183,540 (49.47%) in the top half. The Missing bar matches Figure 11 (28.50 h, n = 12,913).
  - 101 combinations have no runners. 70 of them are in the 0 prior-ultras group, where every runner's average past placement is missing because they have no past races. With that group chosen, the chart shows only the Missing bar.
  - 67 combinations have between 1 and 29 runners and are marked small.
- **Why "All" rows are stored rather than added up in the page:** a median cannot be built from the medians of smaller groups, so the page cannot compute the "All" rows itself.
- **Small groups:** some cells will be small. Sub-question 9's smallest age × prior-ultras group was 96 rows, and splitting into tenths makes cells smaller still. The page shows n on every bar. Decided December 16, 2026: a bar for a small group is drawn as an outline only (no fill), with its n, so it reads as less trustworthy. The cutoff in the table is fewer than 30 runners, confirmed by Justin on December 16, 2026.

## Data-point limit (about 5,000 per view)

Every view above uses a summary table: the largest is the explorer at 588 rows. Nothing is sampled. What is lost by using summaries instead of rows:
- The page cannot show individual runners or the full spread within a group, beyond what Figure 7's quartiles and whiskers show.
- The explorer cannot offer choices that are not in the table, such as other band edges, gender or year.
- A hover can show only the numbers stored in the table.

## Verify

Reason for each interactive view, one sentence each:
- **Figure 9:** with five crossing lines, the reader can isolate two age bands and compare their drops directly, and hovering shows the n behind each point, so points resting on few runners (as few as 96) can be told apart.
- **Figure 7:** hovering gives each box's exact quartiles, whisker ends and n, which the static figure shows only as shapes plus the tick-label counts.
- **Figure 5:** only the first and last bars are labeled in the static figure, so hovering gives the median and n of the 8 bars in between.
- **Explorer:** the reader can see how finish time by average past placement looks for runners of their own age band and number of prior ultras, a breakdown no single static figure shows.

Views that could be shown as well without the interaction:
- **Figure 7 (flagged):** the static figure already prints n under each box and the mean gaps above each pair. Hover only adds the exact quartiles and whisker ends, which could also go in a small table beside it.
- **Figure 5 (flagged):** the 8 unlabeled medians and counts could also go in a small table beside the figure.
- Figure 9 and the explorer are not flagged.

Decided December 16, 2026: every candidate for the third and fourth interactive views is weak, so Justin asked for the best of the weak ones. The interactive figures are 5, 7 and 9, plus the explorer. Figure 5 replaced the Q12 heat map (the AI's view of the ranking): its hover reveals 16 numbers the static figure does not print (8 medians, 8 counts). Figure 7's hover reveals each box's exact quartiles and whisker ends. The heat map's hover would add only the rows per pair, which take just a few values (170,627 to 183,540), so a caption covers them. (Later the same day the report's figure 12 became a dot chart, which prints every value and n, and the heat map moved to Part 8.) Figures 8 and 11 already print every value and n, so a hover there would add nothing new. Two of the three interactive figures (5 and 7) remain flagged.

Coverage: the report figures saved in `output/figures/` are fig05, fig07, fig08, fig09, fig11 and fig12_correlations_with_targets. Each has one row in the table above. No report figure is missing. Not report figures: `style_sample` (a palette check); `fig12_correlation_heatmap` (all 10 pairs, kept for choosing predictors in Part 8; decided December 16, 2026); and `q12_correlation_heatmap` (the Part 6 version).
