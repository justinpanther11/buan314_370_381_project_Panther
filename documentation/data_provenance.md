# Data provenance

The download facts table is written by scripts/01_download.py; rerun the script instead of editing it. The section "Publisher's description and limits" further down is written by hand (Prompt 4.2), and the script keeps it when it rewrites the table.

| Field | Detail | Evidence or how verified |
|---|---|---|
| Data set | The big dataset of ultra-marathon running | Publisher's data card (dataset-metadata_aiaiaidavid.json) |
| Publisher | Kaggle user aiaiaidavid (David); original collector not named | Data card: data obtained from public websites |
| Landing page | https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running | Opened November 30, 2026 |
| File address | https://www.kaggle.com/api/v1/datasets/download/aiaiaidavid/the-big-dataset-of-ultra-marathon-running | Kaggle's public download address used by kagglehub |
| Data dictionary addresses | https://www.kaggle.com/api/v1/datasets/metadata/aiaiaidavid/the-big-dataset-of-ultra-marathon-running; https://www.kaggle.com/api/v1/datasets/metadata/fatihyavuzz/two-centuries-of-um-races | Kaggle public metadata (data card) for the publisher's page and a re-upload with column explanations |
| Version | Kaggle dataset version 2 | From the kagglehub cache folder name |
| License | CC0-1.0 | Data card |
| How obtained | Scripted download: scripts/01_download.py (kagglehub, no sign-in) | This script |
| Script last run | 2026-11-30 14:16:24 | Local time on my computer |
| File: TWO_CENTURIES_OF_UM_RACES | 789,809,512 bytes; SHA-256 d5e58f6eea1cfc7119cbca91e03409b1414dc070f2c1bd7942ff9f82b125d224; saved 2026-11-19 16:02:56; already present with the same checksum; not downloaded again | Computed by this script |
| File: TWO_CENTURIES_OF_UM_RACES.csv | 827,825,781 bytes; SHA-256 4f0ad1a36533db26c08ab1342318198dc731811bd4fafb4069e1f9424cc7a798; saved 2026-11-19 16:03:00; already present with the same checksum; not downloaded again | Computed by this script |
| File: dataset-metadata_aiaiaidavid.json | 6,495 bytes; SHA-256 8346453bd6fa5908347157367e90ee0cf5344b6bbaca53888d8bef433b61fad7; saved 2026-11-30 14:12:35; already present; kept as first saved (not downloaded again) | Computed by this script |
| File: dataset-metadata_fatihyavuzz.json | 5,552 bytes; SHA-256 fcdcf9c40242184dd00c62be1318da792d677ca07466689cb8a01ed7265cd48c; saved 2026-11-30 14:12:35; already present; kept as first saved (not downloaded again) | Computed by this script |
| Rows and columns of TWO_CENTURIES_OF_UM_RACES.csv | 7,461,195 rows; 13 columns | Publisher's page states 7,461,226 records (difference +31) |

## Publisher's description and limits (Prompt 4.2)

Written by hand on 2026-12-02 from the publisher's own pages, read that day. Every entry quotes or points to the publisher's words. UNVERIFIED meant the publisher's pages did not settle it. All eight such fields were resolved on 2026-12-06, by our own checks, outside evidence, or Justin's decision, each marked as such.

Sources used (short names in the table):
- Landing page: https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running ("About Dataset" text; the "Metadata" panel at the bottom; the "About this file" note). The "About Dataset" text is the same as the saved data card data/raw/dataset-metadata_aiaiaidavid.json.
- Discussion: https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running/discussion/420633 (the only thread; posts marked "Dataset Creator" are the publisher's).
- Version record: https://www.kaggle.com/api/v1/datasets/view/aiaiaidavid/the-big-dataset-of-ultra-marathon-running (Kaggle's public record of the version notes).

| Field | What the publisher says | Where it says it |
|---|---|---|
| Name of the data set | The big dataset of ultra-marathon running | Landing page, title |
| Publisher (who put it online) | Kaggle user David (aiaiaidavid) | Landing page, Metadata, Collaborators: "David (Owner)" |
| Authors | Elias Villiger; David Valero | Landing page, Metadata, Authors |
| Organization that collected the data | The publisher names no collecting organization. The creator writes that he got the data "through a collaboration with the University of Zurich". Outside evidence (not the publisher's page): both listed authors, Elias Villiger (Institute of Primary Care, University of Zurich) and David Valero, co-wrote a 2025 study whose methods say race data "was downloaded (https://statistik.d-u-v.org) using a Python script". That site is DUV Ultra Marathon Statistics, run by the Deutsche Ultramarathon-Vereinigung (DUV). Settled: original collector is the DUV results database, gathered by a University of Zurich research group. | Discussion, Dataset Creator reply; Thuany, Weiss, Valero, Villiger et al. (2025), Frontiers in Sports and Active Living, https://doi.org/10.3389/fspor.2025.1577470 |
| How the publisher collected it | "All data was obtained from public websites." Collection Methodology shows "-". Our spot check (2026-12-06): the file's first race, Selva Costera (CHI), 06.01.2018, 50km, has 22 rows; the DUV results page for that race (https://statistik.d-u-v.org/getresultevent.php?event=54664) lists 22 finishers, and all 22 match on finish time, club, nationality, year of birth, gender and age category, including a club name cut off the same way ("Santiago Mountain Runn..."). The file's columns also mirror the DUV page's columns, with the runner's name replaced by Athlete ID. Settled: the rows were copied from the DUV results database. One race was checked, not every race. | Landing page, About Dataset; Metadata, Provenance; DUV results page |
| Release / last updated | Version 2, created 2023-07-12. Version note: "Data Update 2023-07-12 - addition of missing 1987-1995 years". Landing page: "Updated 3 years ago" (the hover date reads Jul 12 2023). | Version record; landing page header |
| Will it be updated? | No. Expected update frequency "Never"; the creator: "no I don´t intend to update it." | Landing page, Metadata; Discussion, reply to Charles S |
| License (quoted) | "CC0: Public Domain" | Landing page, License box and Metadata, License |
| Citation the publisher asks for | None given. DOI shows "-" and Citations shows "—". Decision (Justin, 2026-12-06): use the suggested citation below. | Landing page, Metadata, DOI Citation and Provenance |
| Suggested citation (mine, built only from the page facts above; APA style) | Villiger, E., & Valero, D. (2023). *The big dataset of ultra-marathon running* (Version 2) [Data set]. Kaggle. https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running | Authors, year and version from the rows above |
| What one row is | One "ultra-marathon race record": one athlete's result in one event. The page states 7,461,226 records "from 1,641,168 unique athletes". The page does not say whether non-finishers are included. Our check: in 84,051 of 84,124 races (99.9%) the number of rows equals the race's own "Event number of finishers" (fewer rows in 9 races, more in 64), and no performance value reads DNF or similar. Settled by our check: rows are finishers. | Landing page, About Dataset; scripts/10_check_provenance_gaps.py (prompt log Entry 31) |
| Period covered | Conflicting on the publisher's own page: the description says records "registered between 1798 and 2022"; the Metadata panel says Temporal Coverage 06/16/1900 to 06/16/2023. Our check: Year of event runs from 1798 to 2022; 794 rows are before 1900 and none are in 2023 or later. Settled by our check: 1798 to 2022, as the description says. | Landing page, subtitle and About Dataset; Metadata, Coverage; scripts/10_check_provenance_gaps.py |
| Place covered | "Worldwide" | Landing page, Metadata, Coverage, Geospatial Coverage |
| Population covered | Athletes in ultra-marathon races of these types: distances 50km, 100km, 50mi, 100mi and lengths 6h, 12h, 24h, 48h, 72h, 6d, 10d, "and some other specific modalities (multi-day, etc.)" | Landing page, About Dataset |
| Privacy treatment | Athlete names were removed: "have been anonymized"; each runner is given an Athlete ID instead. | Landing page, About Dataset |
| Known limit: missing years | Version 1 lacked 1988 to 1995. Version 2 added about 400K records "from 1987 partially through to 1995"; the creator wrote "Hopefully it will be complete now." Our check: rows per year rise from 30,692 (1984) to 46,962 (1996) with no gap or dip in 1987-1995 (32,301 to 43,954 rows a year). Settled by our check: those years are present. Whether every race of those years is included cannot be checked from the file. | Discussion, Rizzle's comment and the creator's replies; version record; scripts/10_check_provenance_gaps.py |
| Known limit: which file to use | "Use the second file in the set as the first one is incomplete." The note sits under the file TWO_CENTURIES_OF_UM_RACES (no extension). Our row counts agree that the .csv is the full one (7,461,195 records against 7,117,634; prompt log Entry 19). | Landing page, About this file |
| Known limit: who or what is missing | The publisher states nothing beyond the missing years above. Our check shows the rows are finishers only, so runners who started and did not finish are not in the data. Races not listed in the DUV database are also not in the data. Decision (Justin, 2026-12-06): record this as a limitation. | scripts/10_check_provenance_gaps.py; DUV spot check above |
| Known limit: changes in definitions over time | Not stated by the publisher, and the publisher gives no full data dictionary. Decision (Justin, 2026-12-06): record this as a limitation. | (no publisher sentence found) |
| Column definitions | The publisher lists column names and types only. The longer column explanations come from a re-upload by another Kaggle user (fatihyavuzz), not from the publisher, and that re-upload carries a different license (MIT). Treat those explanations as secondary. | Landing page, About Dataset; data/raw/dataset-metadata_fatihyavuzz.json |
| Found in our own checks (not the publisher's words) | The file has 31 fewer records than the page states (see the table above). One Athlete ID can carry different birth years in the same race, so an ID may cover more than one person (prompt log Entry 20). | Scripts 01, 07 and 08 |
