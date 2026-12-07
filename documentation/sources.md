# Sources consulted

Every outside source looked up during the project, with what it was used for, so the report can cite them. Kept up to date by the AI assistant (Claude) as sources are used. Data set citation: see documentation/data_provenance.md.

## The data and where it comes from (Part 4, provenance)

| Date read | Source | Used for |
|---|---|---|
| 2026-11-30 | [Kaggle: The big dataset of ultra-marathon running](https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running) | The data set, its description, license and column list |
| 2026-12-02 | [Kaggle discussion thread](https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running/discussion/420633) | Creator's replies on missing years, updates and the University of Zurich collaboration |
| 2026-12-02 | [Kaggle version record](https://www.kaggle.com/api/v1/datasets/view/aiaiaidavid/the-big-dataset-of-ultra-marathon-running) | Version 2 date and version note |
| 2026-11-30 | [Kaggle re-upload by fatihyavuzz](https://www.kaggle.com/datasets/fatihyavuzz/two-centuries-of-um-races) | Secondary column explanations (codebook notes) |
| 2026-12-06 | Thuany, Weiss, Valero, Villiger et al. (2025), Frontiers in Sports and Active Living, [doi:10.3389/fspor.2025.1577470](https://doi.org/10.3389/fspor.2025.1577470) | The authors downloaded race data from DUV statistics with a Python script |
| 2026-12-06 | [DUV Ultra Marathon Statistics: Selva Costera 2018 results](https://statistik.d-u-v.org/getresultevent.php?event=54664) | Spot check: the file's rows match the DUV results page |

## Checking race names during cleaning (Part 5, steps 28 and 29)

| Date read | Source | Used for |
|---|---|---|
| 2026-12-06 | [Soochow/Taipei 24h Ultramarathon: top times (ultrarunning.com)](https://ultrarunning.com/calendar/event/soochow-taipei-24h-ultramarathon/course/10150/top-times) | Taipei 24-hour race lists a 100-mile split, so the Taipei "100mi" rows were treated as splits |
| 2026-12-06 | [Soochow/Taipei 24h Ultramarathon: race list (ultrarunning.com)](https://ultrarunning.com/calendar/event/soochow-taipei-24h-ultramarathon/race) | Same |
| 2026-12-06 | [DUV results, Taipei event 5986](https://statistik.d-u-v.org/getresultevent.php?event=5986) | DUV records a Taipei edition as a 100-mile split |
| 2026-12-06 | [36 Hours of Jack (ultrarunning.com)](https://ultrarunning.com/calendar/event/36-hours-of-jack) | A real 100-mile race with a 36-hour limit (kept) |
| 2026-12-06 | [36 Hours of Jack (RunSignup)](https://runsignup.com/Race/MO/Carthage/36HoursofJack) | Same |
| 2026-12-06 | [24 Hours of Utah: top times (ultrarunning.com)](https://ultrarunning.com/calendar/event/24-hours-of-utah/course/194/top-times) | A real 100-mile race with a 30-hour limit (kept) |
| 2026-12-06 | [24 Hours of Utah 2013 (UltraSignup)](https://ultrasignup.com/register.aspx?did=19581) | Same |
| 2026-12-06 | [DUV event detail, 24 Hours of Utah](https://statistik.d-u-v.org/eventdetail.php?event=3045) | Same |
| 2026-12-06 | [UMF Ultramarathon Festival Venice rules 2024 (FIDAL)](https://calendario.fidal.it/files/240413-14_UMF_2024_REGOLAMENTO_ITA_v1.pdf) | Searched for "6 Days UMF"; only a 6/12/24-hour festival found, so it stayed unconfirmed (treated as splits) |
| 2026-12-06 | [Wood Splitter Winter Solstice (ultrarunning.com)](https://ultrarunning.com/calendar/event/wood-splitter-winter-solstice) | A real timed race (4 and 9 hours, Ohio), not a split (kept) |
| 2026-12-06 | [Wood Splitter Winter Solstice results (ultrarunning.com)](https://ultrarunning.com/calendar/event/wood-splitter-winter-solstice/race/28268/results) | Same |
| 2026-12-06 | [Wood Splitter, December 21, 2019 (UltraSignup)](https://ultrasignup.com/register.aspx?did=63964) | Same |

| 2026-12-06 | [Wikipedia: Aleksandr Sorokin](https://en.wikipedia.org/wiki/Aleksandr_Sorokin) (found by Justin) | Fastest 100 miles ever run: 10 hours 51 minutes 39 seconds (10.86 hours), behind the 11-hour minimum of step 29 |

## Notes on sources

- Wikipedia is a secondary source; for the report, its own reference for the 100-mile record may be the better citation.

## AI assistance

- Claude (Anthropic), used through Claude Code to write the scripts and documentation; every prompt is in documentation/prompt_log.md.
