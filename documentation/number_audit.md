# Number audit of the static report (course Prompt 10.2)

Every number in the report text (report/static/sections), with the file and cell it comes from. Nothing in the report was changed. Tables and equations are not listed: scripts/27_report_tables.py builds them from output/tables, so they match by construction. Rounding is shown as (rounded: x). Sentences are cut to the part around the number.

## Executive summary

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 1 | ...This project is for a runner that just signed up for a 100mile race.... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 2 | ...14,282 of 183,544 rows, leaving... | 14,282 | matches | model1_fit.csv [Model 1] [Rows left out] = 14282; same in model2_fit.csv |
| 3 | ...14,282 of 183,544 rows, leaving 169,262 fo... | 183,544 | matches | documentation/wrangling_log.md step 27 [Rows after] = 183,544 |
| 4 | ...14,282 of 183,544 rows, leaving 169,262 for both models.... | 169,262 | matches | model1_fit.csv [Model 1] [Rows used] = 169262; same in model2_fit.csv |
| 5 | ...Finding 1 was avg past placement a... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 6 | ...g past placement associating the strongest with top-half, r=-0.51 (n=170,627).... | -0.51 | matches | fig12_summary.csv [top half x avg past placement] [Correlation] = -0.5147 (rounded: -0.51) |
| 7 | ...acement associating the strongest with top-half, r=-0.51 (n=170,627).... | 170,627 | matches | fig12_summary.csv same row [Rows] = 170627 |
| 8 | ...Avg_past_pct and finish time were r=0.31 (n=170,627).... | 0.31 | matches | fig12_summary.csv [finish time x avg past placement] [Correlation] = 0.3132 (rounded: 0.31) |
| 9 | ...Avg_past_pct and finish time were r=0.31 (n=170,627).... | 170,627 | matches | fig12_summary.csv same row [Rows] = 170627 |
| 10 | ...Finding 2 was the age gap with top... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 11 | ...The median top half age was 41 (n=89,821) and non top h... | 41 | matches | q07_age_by_top_half.csv [1 (top half)] [Median] = 41.0 |
| 12 | ...The median top half age was 41 (n=89,821) and non top half median... | 89,821 | matches | q07_age_by_top_half.csv [1 (top half)] [Rows with an age] = 89821 |
| 13 | ... half age was 41 (n=89,821) and non top half median age was 44 (n=91,142), a 3 year gap... | 44 | matches | q07_age_by_top_half.csv [0 (not top half)] [Median] = 44.0 |
| 14 | ...age was 41 (n=89,821) and non top half median age was 44 (n=91,142), a 3 year gap.... | 91,142 | matches | q07_age_by_top_half.csv [0 (not top half)] [Rows with an age] = 91142 |
| 15 | ...(n=89,821) and non top half median age was 44 (n=91,142), a 3 year gap.... | 3 | matches | q07_age_by_top_half.csv [Difference (top half minus not)] [Median] = -3.0 |
| 16 | ...Finding 3 was the top half share a... | 3 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 17 | ...with prior ultras, r value was almost exactly zero being at -0.002, but interestingly, in g... | -0.002 | matches | fig12_summary.csv [top half x prior ultras] [Correlation] = -0.0019 (rounded: -0.002) |
| 18 | ...as almost exactly zero being at -0.002, but interestingly, ... | 0 | not a data value | Group name, the row label of the table it describes |
| 19 | ...g at -0.002, but interestingly, in groups, 0 prior ultras(n=11,985) went from 38.8% to 53.... | 11,985 | matches | q08_top_half_by_prior_ultras.csv [0] [Rows (top half known)] = 11985 |
| 20 | ...nterestingly, in groups, 0 prior ultras(n=11,985) went from 38.8% to 53.3% in the 10-24... | 38.8 | matches | q08_top_half_by_prior_ultras.csv [0] [Share in the top half (%)] = 38.7902 (rounded: 38.8) |
| 21 | ...ly, in groups, 0 prior ultras(n=11,985) went from 38.8% to 53.3% in the 10-24 prior ult... | 53.3 | matches | q08_top_half_by_prior_ultras.csv [10-24] [Share in the top half (%)] = 53.3134 (rounded: 53.3) |
| 22 | ... 0 prior ultras(n=11,985) went from 38.8% to 53.3% in the 10-24 prior ultras group(n=... | 10 | not a data value | Group name, the row label of the table it describes |
| 23 | ...prior ultras(n=11,985) went from 38.8% to 53.3% in the 10-24 prior ultras group(n=51,... | 24 | not a data value | Group name, the row label of the table it describes |
| 24 | ...ent from 38.8% to 53.3% in the 10-24 prior ultras group(n=51,141), back down to 46.7% in... | 51,141 | matches | q08_top_half_by_prior_ultras.csv [10-24] [Rows (top half known)] = 51141 |
| 25 | ...3% in the 10-24 prior ultras group(n=51,141), back down to 46.7% in the 50+ prior ultra... | 46.7 | matches | q08_top_half_by_prior_ultras.csv [50+] [Share in the top half (%)] = 46.7448 (rounded: 46.7) |
| 26 | ...24 prior ultras group(n=51,141), back down to 46.7% in the 50+ prior ultras group(n=14... | 50 | not a data value | Group name, the row label of the table it describes |
| 27 | ...1,141), back down to 46.7% in the 50+ prior ultras group(n=14,085).... | 14,085 | matches | q08_top_half_by_prior_ultras.csv [50+] [Rows (top half known)] = 14085 |
| 28 | ...The weakest association top half and prior ultras at r=-0.002(n=183,540).... | -0.002 | matches | fig12_summary.csv [top half x prior ultras] [Correlation] = -0.0019 (rounded: -0.002) |
| 29 | ...weakest association top half and prior ultras at r=-0.002(n=183,540).... | 183,540 | matches | fig12_summary.csv same row [Rows] = 183540 |
| 30 | ...Model 1 explain only 10.5% of v... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 31 | ...Model 1 explain only 10.5% of variation in finish... | 10.5 | matches | model1_fit.csv [Model 1] [R-squared] = 0.105, as a percent |
| 32 | ...0.5% of variation in finish time. we narrowed our scope to 100mile races from the wider... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 33 | ...le races from the wider lens of all ultramarathons totaling 7.5 million raw observations... | 7.5 | matches | documentation/wrangling_log.md step 15 [Rows before] = 7,461,195 (rounded: 7.5 million) |
| 34 | ...rathons totaling 7.5 million raw observations, narrowing to 183,544 observations between 187... | 183,544 | matches | documentation/wrangling_log.md step 27 [Rows after] = 183,544 |
| 35 | ...raw observations, narrowing to 183,544 observations between 1870-2022.... | 1870 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 36 | ...bservations, narrowing to 183,544 observations between 1870-2022.... | 2022 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 37 | ...Model 1 R² = 0.105 with RMSE ≈ 6... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 38 | ...Model 1 R² = 0.105 with RMSE ≈ 6.55 h.... | 0.105 | matches | model1_fit.csv [Model 1] [R-squared] = 0.105 |
| 39 | ...Model 1 R² = 0.105 with RMSE ≈ 6.55 h.... | 6.55 | matches | model1_fit.csv [Model 1] [RMSE (hours)] = 6.5498 (rounded: 6.55) |
| 40 | ...Model 2 is 72.7% accurate vs. a... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 41 | ...Model 2 is 72.7% accurate vs. a 50.3% ... | 72.7 | matches | model2_fit.csv [Model 2] [Share correct at 0.5 (%)] = 72.7169 (rounded: 72.7) |
| 42 | ...Model 2 is 72.7% accurate vs. a 50.3% baseline, when guessin... | 50.3 | matches | model2_fit.csv [Model 2] [Always guessing the more common category (%)] = 50.335 (rounded: 50.3) |

## 1. Business problem

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 43 | ...\paragraph{Descriptive.} The runner that wants to perform a 100 mile race will be able t... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 44 | ... hours) differed in age, avg of past placement (percentile, 0=fastest, 1=slowest, fast... | 0 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 45 | ...fered in age, avg of past placement (percentile, 0=fastest, 1=slowest, fast being smal... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 46 | ... \# of prior ultras, one row being an athlete_id+race_id (2 variables-composite key)... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 47 | ...riables-composite key) and the population is race finishes (183,544) in 100 mile races from ... | 183,544 | matches | documentation/wrangling_log.md step 27 [Rows after] = 183,544 |
| 48 | ...osite key) and the population is race finishes (183,544) in 100 mile races from 1870 to ... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 49 | ...opulation is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.... | 1870 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 50 | ...n is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.... | 2022 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 51 | ...nt should be in order to have the lowest finish time in the 100 mile and/or being in the... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 52 | ...\paragraph{Predictive.} When a runner signs up for a 100 mile race, they can use ... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 53 | ...rom earlier calendar years (\# of prior ultras, \# of prior 100 milers, avg prior placin... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 54 | ...One row is an athlete_id + race_id (2 variables, a composite k... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 55 | ...bles, a composite key) and the population is race finishes (183,544) in 100 mile races from ... | 183,544 | matches | documentation/wrangling_log.md step 27 [Rows after] = 183,544 |
| 56 | ...osite key) and the population is race finishes (183,544) in 100 mile races from 1870 to ... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 57 | ...opulation is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.... | 1870 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 58 | ...n is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.... | 2022 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 59 | ...er of ultras that should be performed before going into any 100 miler, this will minimiz... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 60 | ...er, this will minimize finish time (in hours), the limit is 5 ultras per year to avoid... | 5 | NO SOURCE | Your constraint (no more than 5 ultras a year), a choice, not a data value |
| 61 | ...ata states will bring down finish time prior to attending a 100 miler to minimize finish... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 62 | ...inimize finish time. one row being an athlete_id+race_id (2 variables-composite key)... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 63 | ...riables-composite key) and the population is race finishes (183,544) in 100 mile races from ... | 183,544 | matches | documentation/wrangling_log.md step 27 [Rows after] = 183,544 |
| 64 | ...osite key) and the population is race finishes (183,544) in 100 mile races from 1870 to ... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 65 | ...opulation is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.... | 1870 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 66 | ...n is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.... | 2022 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |

## 2. Data

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 67 | ...One row is an ultra-marathon race record from 1,641,168 unique athletes, athlete... | 1,641,168 | NO SOURCE | No source in output/tables or the wrangling log; it is the Kaggle page's figure, recorded in documentation/data_provenance.md (What one row is) |
| 68 | ...If someone participated in 5 races over different yea... | 5 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |

## 3. Preparing the data

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 69 | ...I started with the raw file, from there i removed 50 exact duplicate rows, br... | 50 | matches | documentation/wrangling_log.md step 15 [What changed] (50 exact copies) |
| 70 | ...emoved 50 exact duplicate rows, bringing our raw count from 7,461,195 to 7,461,145.... | 7,461,195 | matches | documentation/wrangling_log.md step 15 [Rows before] = 7,461,195 |
| 71 | ...ct duplicate rows, bringing our raw count from 7,461,195 to 7,461,145.... | 7,461,145 | matches | documentation/wrangling_log.md step 15 [Rows after] = 7,461,145 |
| 72 | ...Next, I removed 190,327 ``split'' rows, which ar... | 190,327 | matches | documentation/wrangling_log.md step 28 [What changed] (190,327 split rows) |
| 73 | ...6,12,24,48 HR races); bringing the ... | 6,12,24,48 | NO SOURCE | Examples of timed-race lengths; the wrangling log does not list them |
| 74 | ...6,12,24,48 HR races); bringing the row count from 7,461,145 to 7,270,818.... | 7,461,145 | matches | documentation/wrangling_log.md step 28 [Rows before] = 7,461,145 |
| 75 | ...2,24,48 HR races); bringing the row count from 7,461,145 to 7,270,818.... | 7,270,818 | matches | documentation/wrangling_log.md step 28 [Rows after] = 7,270,818 |
| 76 | ...Third, kept only 100-mile race, minus 97 rows... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 77 | ...Third, kept only 100-mile race, minus 97 rows where one ID appear... | 97 | matches | documentation/wrangling_log.md step 27 [What changed] (minus the 97 shared-ID rows); also step 16 |
| 78 | ...ne ID appeared twice in a race, bringing our row count from 7,270,818 to 183,544.... | 7,270,818 | matches | documentation/wrangling_log.md step 27 [Rows before] = 7,270,818 |
| 79 | ...d twice in a race, bringing our row count from 7,270,818 to 183,544.... | 183,544 | matches | documentation/wrangling_log.md step 27 [Rows after] = 183,544 |
| 80 | ...prior ultras,avg past, pct, etc) was built from the cleaned 7,270,818 rows.... | 7,270,818 | matches | documentation/wrangling_log.md step 27 [Why] (drivers were built from all rows first) and [Rows before] = 7,270,818 |
| 81 | ...I counted 100-mile races between 99 an... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 82 | ...I counted 100-mile races between 99 and 101 miles.... | 99 | matches | documentation/wrangling_log.md step 7 [What changed] (99 to 101 miles) |
| 83 | ...I counted 100-mile races between 99 and 101 miles.... | 101 | matches | documentation/wrangling_log.md step 7 [What changed] (99 to 101 miles) |
| 84 | ...gh observations to be particular on what I constituted as a 100-miler.... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 85 | ...Bad values I marked as missing, 228 had zero finish times.... | 228 | matches | documentation/wrangling_log.md step 9 [What changed] (228 zero finish times) |
| 86 | ...4 finished under 11 HRs, f... | 4 | matches | documentation/wrangling_log.md step 29 [What changed] (4 finish times) |
| 87 | ...4 finished under 11 HRs, faster than the fas... | 11 | matches | documentation/wrangling_log.md step 29 [What changed] (under 11 hours) |
| 88 | ...4 finished under 11 HRs, faster than the fastest 100 miler ever run.... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 89 | ...322 had impossible birth yea... | 322 | matches | documentation/wrangling_log.md step 14 [What changed] (322 birth years) |
| 90 | ...Runners in 24HR races cannot be analyz... | 24 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 91 | ...So 12,914 rows are missing.... | 12,914 | matches | q04_avg_past_placement.csv [Rows missing] = 12914 |

## 4. Exploratory analysis

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 92 | ...\paragraph{Sub-question 1.} 100-mile finish times ... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 93 | ...\paragraph{Sub-question 1.} 100-mile finish times have a... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 94 | ...aph{Sub-question 1.} 100-mile finish times have a median of 27.91 hours and a mean of 28.7... | 27.91 | matches | q01a_finish_hours.csv [Median] = 27.9068 (rounded: 27.91) |
| 95 | ...ile finish times have a median of 27.91 hours and a mean of 28.72 hours (n = 183,540), ran... | 28.72 | matches | q01a_finish_hours.csv [Mean] = 28.7229 (rounded: 28.72) |
| 96 | ...have a median of 27.91 hours and a mean of 28.72 hours (n = 183,540), ranging from 11.2 to 8... | 183,540 | matches | q01a_finish_hours.csv [Rows with a value] = 183540 |
| 97 | ...hours and a mean of 28.72 hours (n = 183,540), ranging from 11.2 to 82.4 hours with a lon... | 11.2 | matches | q01a_finish_hours.csv [Minimum] = 11.2333 (rounded: 11.2) |
| 98 | ...d a mean of 28.72 hours (n = 183,540), ranging from 11.2 to 82.4 hours with a long right ... | 82.4 | matches | q01a_finish_hours.csv [Maximum] = 82.4333 (rounded: 82.4) |
| 99 | ...9,337 finishes are unusually s... | 9,337 | matches | q01a_finish_hours.csv [Unusual values above the upper fence] = 9337 |
| 100 | ...49.47% of finishers (90,791 o... | 49.47 | matches | q01b_top_half.csv [1 (top half)] [Share (%)] = 49.4666 (rounded: 49.47) |
| 101 | ...49.47% of finishers (90,791 of 183,540) are in the t... | 90,791 | matches | q01b_top_half.csv [1 (top half)] [Rows] = 90791 |
| 102 | ...49.47% of finishers (90,791 of 183,540) are in the top half of ... | 183,540 | matches | q01a_finish_hours.csv [Rows with a value] = 183540 |
| 103 | ...\paragraph{Sub-question 2.} Finishers have a media... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 104 | ...\paragraph{Sub-question 2.} Finishers have a median age of 43 and a mean of 42.88 (n =... | 43 | matches | q02a_age.csv [Median] = 43 |
| 105 | ...uestion 2.} Finishers have a median age of 43 and a mean of 42.88 (n = 180,967;... | 42.88 | matches | q02a_age.csv [Mean] = 42.8798 (rounded: 42.88) |
| 106 | ... Finishers have a median age of 43 and a mean of 42.88 (n = 180,967;... | 180,967 | matches | q02a_age.csv [Rows with a value] = 180967 |
| 107 | ...2,577 missing, 1.40%).... | 2,577 | matches | q02a_age.csv [Rows missing] = 2577 |
| 108 | ...2,577 missing, 1.40%).... | 1.40 | matches | q02a_age.csv [Share missing (%)] = 1.404 (rounded: 1.40) |
| 109 | ...Ages range from 10 to 90, the middle half i... | 10 | matches | q02a_age.csv [Minimum] = 10 |
| 110 | ...Ages range from 10 to 90, the middle half is 36 t... | 90 | matches | q02a_age.csv [Maximum] = 90 |
| 111 | ...Ages range from 10 to 90, the middle half is 36 to 49, and 698 finishers... | 36 | matches | q02a_age.csv [First quartile (25%)] = 36 |
| 112 | ...Ages range from 10 to 90, the middle half is 36 to 49, and 698 finishers are u... | 49 | matches | q02a_age.csv [Third quartile (75%)] = 49 |
| 113 | ...Ages range from 10 to 90, the middle half is 36 to 49, and 698 finishers are unusually ... | 698 | matches | q02a_age.csv [Unusual values above the upper fence] = 698 |
| 114 | ...alf is 36 to 49, and 698 finishers are unusually old (above 68.5).... | 68.5 | matches | q02a_age.csv [Upper fence] = 68.5 |
| 115 | ...\paragraph{Sub-question 3.} Finishers bring a medi... | 3 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 116 | ...\paragraph{Sub-question 3.} Finishers bring a median of 9 prior ultras and a mean ... | 9 | matches | q03a_prior_ultras.csv [Median] = 9 |
| 117 | ....} Finishers bring a median of 9 prior ultras and a mean of 17.67 (n = 183,544; none missi... | 17.67 | matches | q03a_prior_ultras.csv [Mean] = 17.6686 (rounded: 17.67) |
| 118 | ...s bring a median of 9 prior ultras and a mean of 17.67 (n = 183,544; none missing).... | 183,544 | matches | q03a_prior_ultras.csv [Rows with a value] = 183544 |
| 119 | ...The middle half is 3 to 21 and the maximum is... | 3 | matches | q03a_prior_ultras.csv [First quartile (25%)] = 3 |
| 120 | ...The middle half is 3 to 21 and the maximum is 1,454... | 21 | matches | q03a_prior_ultras.csv [Third quartile (75%)] = 21 |
| 121 | ...The middle half is 3 to 21 and the maximum is 1,454.... | 1,454 | matches | q03a_prior_ultras.csv [Maximum] = 1454 |
| 122 | ...11,986 finishers (6.53%) have ... | 11,986 | matches | q03a_prior_ultras.csv [Rows with 0 prior ultras] = 11986 |
| 123 | ...11,986 finishers (6.53%) have 0 prior ultras; ... | 6.53 | matches | q03a_prior_ultras.csv [Share with 0 prior ultras (%)] (rounded: 6.53) |
| 124 | ...11,986 finishers (6.53%) have 0 prior ultras; the 99th p... | 0 | not a data value | Group name, the row label of the table it describes |
| 125 | ...11,986 finishers (6.53%) have 0 prior ultras; the 99th percentile is 130, and... | 99 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 126 | ...ishers (6.53%) have 0 prior ultras; the 99th percentile is 130, and 14,546 are unusuall... | 130 | matches | q03a_prior_ultras.csv [99th percentile] = 130 |
| 127 | ....53%) have 0 prior ultras; the 99th percentile is 130, and 14,546 are unusually high (abov... | 14,546 | matches | q03a_prior_ultras.csv [Unusual values above the upper fence] = 14546 |
| 128 | ...9th percentile is 130, and 14,546 are unusually high (above 48).... | 48 | matches | q03a_prior_ultras.csv [Upper fence] = 48 |
| 129 | ...\paragraph{Sub-question 4.} Average past placement... | 4 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 130 | ...aph{Sub-question 4.} Average past placement has a median of 0.4386 and a mean of 0.4444 (n ... | 0.4386 | matches | q04_avg_past_placement.csv [Median] (rounded: 0.4386) |
| 131 | ...Average past placement has a median of 0.4386 and a mean of 0.4444 (n = 170,630;... | 0.4444 | matches | q04_avg_past_placement.csv [Mean] (rounded: 0.4444) |
| 132 | ... placement has a median of 0.4386 and a mean of 0.4444 (n = 170,630;... | 170,630 | matches | q04_avg_past_placement.csv [Rows with a value] = 170630 |
| 133 | ...12,914 missing, 7.04%).... | 12,914 | matches | q04_avg_past_placement.csv [Rows missing] = 12914 |
| 134 | ...12,914 missing, 7.04%).... | 7.04 | matches | q04_avg_past_placement.csv [Share missing (%)] (rounded: 7.04) |
| 135 | ...It ranges from 0.0018 to 1, the middle half is... | 0.0018 | matches | q04_avg_past_placement.csv [Minimum] (rounded: 0.0018) |
| 136 | ...It ranges from 0.0018 to 1, the middle half i... | 1 | matches | q04_avg_past_placement.csv [Maximum] = 1 |
| 137 | ...It ranges from 0.0018 to 1, the middle half is 0.27 to 0.61, and there are n... | 0.27 | matches | q04_avg_past_placement.csv [First quartile (25%)] (rounded: 0.27) |
| 138 | ...It ranges from 0.0018 to 1, the middle half is 0.27 to 0.61, and there are no unusua... | 0.61 | matches | q04_avg_past_placement.csv [Third quartile (75%)] (rounded: 0.61) |
| 139 | ...\paragraph{Sub-question 5.} Runners with a lower (... | 5 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 140 | ...tter) average past placement finished faster (Figure): r = 0.31 (n = 170,627), and the m... | 0.31 | matches | q05a_correlation.csv [Pearson correlation] [Value] = 0.3132 (rounded: 0.31) |
| 141 | ...age past placement finished faster (Figure): r = 0.31 (n = 170,627), and the median finish ... | 170,627 | matches | q05a_correlation.csv [Pearson correlation] [Rows behind it] = 170627 |
| 142 | ...= 0.31 (n = 170,627), and the median finish time rises from 22.16 hours in the best tenth ... | 22.16 | matches | q05b_finish_by_avg_past_tenth.csv [0.0-0.1] [Median finish] = 22.1649 (rounded: 22.16) |
| 143 | ...n finish time rises from 22.16 hours in the best tenth (n = 8,858) to 29.60 hours in the w... | 8,858 | matches | q05b_finish_by_avg_past_tenth.csv [0.0-0.1] [Rows with finish time] = 8858 |
| 144 | ...ime rises from 22.16 hours in the best tenth (n = 8,858) to 29.60 hours in the worst (n = ... | 29.60 | matches | q05b_finish_by_avg_past_tenth.csv [0.9-1.0] [Median finish] = 29.6035 (rounded: 29.60) |
| 145 | ...the best tenth (n = 8,858) to 29.60 hours in the worst (n = 2,620).... | 2,620 | matches | q05b_finish_by_avg_past_tenth.csv [0.9-1.0] [Rows with finish time] = 2620 |
| 146 | ...With r=0.31 this is a moderately str... | 0.31 | matches | q05a_correlation.csv [Pearson correlation] [Value] = 0.3132 (rounded: 0.31) |
| 147 | ...\paragraph{Sub-question 6.} Finish time barely mov... | 6 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 148 | ...e barely moves with the number of prior ultras overall: r = −0.05 (n = 183,540).... | −0.05 | matches | q06a_correlation.csv [Pearson correlation] [Value] = -0.0525 (rounded: -0.05) |
| 149 | ...ves with the number of prior ultras overall: r = −0.05 (n = 183,540).... | 183,540 | matches | q06a_correlation.csv [Pearson correlation] [Rows behind it] = 183540 |
| 150 | ...you can be a ``back of the pack'' runner that has completed 10-24 ultras.... | 10 | not a data value | Group name, the row label of the table it describes |
| 151 | ... can be a ``back of the pack'' runner that has completed 10-24 ultras.... | 24 | not a data value | Group name, the row label of the table it describes |
| 152 | ...10-24 prior ultras has more... | 10 | not a data value | Group name, the row label of the table it describes |
| 153 | ...10-24 prior ultras has more as... | 24 | not a data value | Group name, the row label of the table it describes |
| 154 | ...\paragraph{Sub-question 7.} Top-half finishers wer... | 7 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 155 | ...n 7.} Top-half finishers were younger (Figure): median age 41 (n = 89,821) against 44 ... | 41 | matches | q07_age_by_top_half.csv [1 (top half)] [Median] = 41.0 |
| 156 | ...p-half finishers were younger (Figure): median age 41 (n = 89,821) against 44 for the rest... | 89,821 | matches | q07_age_by_top_half.csv [1 (top half)] [Rows with an age] = 89821 |
| 157 | ... were younger (Figure): median age 41 (n = 89,821) against 44 for the rest (n = 91,142... | 44 | matches | q07_age_by_top_half.csv [0 (not top half)] [Median] = 44.0 |
| 158 | ...): median age 41 (n = 89,821) against 44 for the rest (n = 91,142).... | 91,142 | matches | q07_age_by_top_half.csv [0 (not top half)] [Rows with an age] = 91142 |
| 159 | ...The gap holds for men (41 against 45) and for wome... | 41 | matches | q07_check2b_age_gap_by_gender.csv [M] [Median age, top half] = 41.0 |
| 160 | ...The gap holds for men (41 against 45) and for women (40 again... | 45 | matches | q07_check2b_age_gap_by_gender.csv [M] [Median age, not top half] = 45.0 |
| 161 | ...The gap holds for men (41 against 45) and for women (40 against 43).... | 40 | matches | q07_check2b_age_gap_by_gender.csv [F] [Median age, top half] = 40.0 |
| 162 | ...gap holds for men (41 against 45) and for women (40 against 43).... | 43 | matches | q07_check2b_age_gap_by_gender.csv [F] [Median age, not top half] = 43.0 |
| 163 | ...r racers may just have a physical acuity that dominates the 3 year age gap.... | 3 | matches | q07_age_by_top_half.csv [Difference (top half minus not)] [Median] = -3.0 |
| 164 | ...\paragraph{Sub-question 8.} The share in the top h... | 8 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 165 | ...38.79% at 0 prior ultras (n =... | 38.79 | matches | q08_top_half_by_prior_ultras.csv [0] [Share in the top half (%)] = 38.7902 (rounded: 38.79) |
| 166 | ...38.79% at 0 prior ultras (n = 11,985... | 0 | not a data value | Group name, the row label of the table it describes |
| 167 | ...38.79% at 0 prior ultras (n = 11,985), a peak of 53.31% at 1... | 11,985 | matches | q08_top_half_by_prior_ultras.csv [0] [Rows (top half known)] = 11985 |
| 168 | ...38.79% at 0 prior ultras (n = 11,985), a peak of 53.31% at 10–24 (n = 51,141),... | 53.31 | matches | q08_top_half_by_prior_ultras.csv [10-24] [Share in the top half (%)] = 53.3134 (rounded: 53.31) |
| 169 | ...8.79% at 0 prior ultras (n = 11,985), a peak of 53.31% at 10–24 (n = 51,141), and 46.... | 10 | not a data value | Group name, the row label of the table it describes |
| 170 | ...9% at 0 prior ultras (n = 11,985), a peak of 53.31% at 10–24 (n = 51,141), and 46.74\... | 24 | not a data value | Group name, the row label of the table it describes |
| 171 | ... prior ultras (n = 11,985), a peak of 53.31% at 10–24 (n = 51,141), and 46.74% at 50 or m... | 51,141 | matches | q08_top_half_by_prior_ultras.csv [10-24] [Rows (top half known)] = 51141 |
| 172 | ... (n = 11,985), a peak of 53.31% at 10–24 (n = 51,141), and 46.74% at 50 or more (n = 14,... | 46.74 | matches | q08_top_half_by_prior_ultras.csv [50+] [Share in the top half (%)] = 46.7448 (rounded: 46.74) |
| 173 | ...5), a peak of 53.31% at 10–24 (n = 51,141), and 46.74% at 50 or more (n = 14,085).... | 50 | not a data value | Group name, the row label of the table it describes |
| 174 | ....31% at 10–24 (n = 51,141), and 46.74% at 50 or more (n = 14,085).... | 14,085 | matches | q08_top_half_by_prior_ultras.csv [50+] [Rows (top half known)] = 14085 |
| 175 | ... half more often, but due to not placing, on avg, closer to 1st place, purely prior ul... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 176 | ...\paragraph{Sub-question 9.} The drop in median fin... | 9 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 177 | ...ger runners and nearly gone for the oldest (Figure): under 30, from 28.38 hours at 0 p... | 30 | not a data value | Group name, the row label of the table it describes |
| 178 | ...rs and nearly gone for the oldest (Figure): under 30, from 28.38 hours at 0 prior ultras ... | 28.38 | matches | q09_finish_by_age_and_prior_ultras.csv [under 30, 0] [Median finish] = 28.3824 (rounded: 28.38) |
| 179 | ...d nearly gone for the oldest (Figure): under 30, from 28.38 hours at 0 p... | 0 | not a data value | Group name, the row label of the table it describes |
| 180 | ... (Figure): under 30, from 28.38 hours at 0 prior ultras to 25.11 hours at 25–49 (a 3.27-h... | 25.11 | matches | q09_finish_by_age_and_prior_ultras.csv [under 30, 25-49] [Median finish] = 25.1149 (rounded: 25.11) |
| 181 | ...ure): under 30, from 28.38 hours at 0 prior ultras to 25.11 hours at 25–49 (a 3.2... | 25 | not a data value | Group name, the row label of the table it describes |
| 182 | ...30, from 28.38 hours at 0 prior ultras to 25.11 hours at 25–49 (a 3.27-hour drop);... | 49 | not a data value | Group name, the row label of the table it describes |
| 183 | ...om 28.38 hours at 0 prior ultras to 25.11 hours at 25–49 (a 3.27-hour drop);... | 3.27 | matches (worked out from cells) | q09_finish_by_age_and_prior_ultras.csv under 30: 28.3824 minus 25.1149 = 3.2675 (rounded: 3.27) |
| 184 | ...30–39, 28.28 to 25.63 hours... | 30 | not a data value | Group name, the row label of the table it describes |
| 185 | ...30–39, 28.28 to 25.63 hours (2... | 39 | not a data value | Group name, the row label of the table it describes |
| 186 | ...30–39, 28.28 to 25.63 hours (2.65);... | 28.28 | matches | q09_finish_by_age_and_prior_ultras.csv [30-39, 0] [Median finish] = 28.2839 (rounded: 28.28) |
| 187 | ...30–39, 28.28 to 25.63 hours (2.65);... | 25.63 | matches | q09_finish_by_age_and_prior_ultras.csv [30-39, 50+] [Median finish] = 25.6342 (rounded: 25.63). Note: this is the 50+ group, not 25-49; see the notes |
| 188 | ...30–39, 28.28 to 25.63 hours (2.65);... | 2.65 | matches (worked out from cells) | q09_finish_by_age_and_prior_ultras.csv 30-39: 28.2839 minus 25.6342 = 2.6497 (rounded: 2.65) |
| 189 | ...40–49, 28.62 to 26.84 hours... | 40 | not a data value | Group name, the row label of the table it describes |
| 190 | ...40–49, 28.62 to 26.84 hours (1... | 49 | not a data value | Group name, the row label of the table it describes |
| 191 | ...40–49, 28.62 to 26.84 hours (1.78);... | 28.62 | matches | q09_finish_by_age_and_prior_ultras.csv [40-49, 0] [Median finish] = 28.6222 (rounded: 28.62) |
| 192 | ...40–49, 28.62 to 26.84 hours (1.78);... | 26.84 | matches | q09_finish_by_age_and_prior_ultras.csv [40-49, 50+] [Median finish] = 26.8378 (rounded: 26.84). Note: the 50+ group |
| 193 | ...40–49, 28.62 to 26.84 hours (1.78);... | 1.78 | matches (worked out from cells) | q09_finish_by_age_and_prior_ultras.csv 40-49: 28.6222 minus 26.8378 = 1.7844 (rounded: 1.78) |
| 194 | ...50–59, 28.85 to 28.17 hours... | 50 | not a data value | Group name, the row label of the table it describes |
| 195 | ...50–59, 28.85 to 28.17 hours (0... | 59 | not a data value | Group name, the row label of the table it describes |
| 196 | ...50–59, 28.85 to 28.17 hours (0.68);... | 28.85 | matches | q09_finish_by_age_and_prior_ultras.csv [50-59, 0] [Median finish] = 28.8468 (rounded: 28.85) |
| 197 | ...50–59, 28.85 to 28.17 hours (0.68);... | 28.17 | matches | q09_finish_by_age_and_prior_ultras.csv [50-59, 25-49] [Median finish] = 28.1699 (rounded: 28.17) |
| 198 | ...50–59, 28.85 to 28.17 hours (0.68);... | 0.68 | matches (worked out from cells) | q09_finish_by_age_and_prior_ultras.csv 50-59: 28.8468 minus 28.1699 = 0.6769 (rounded: 0.68) |
| 199 | ...60 and over, 28.99 to 28.85... | 60 | not a data value | Group name, the row label of the table it describes |
| 200 | ...60 and over, 28.99 to 28.85 hours (0.14).... | 28.99 | matches | q09_finish_by_age_and_prior_ultras.csv [60+, 0] [Median finish] = 28.9889 (rounded: 28.99) |
| 201 | ...60 and over, 28.99 to 28.85 hours (0.14).... | 28.85 | matches | q09_finish_by_age_and_prior_ultras.csv [60+, 50+] [Median finish] = 28.8535 (rounded: 28.85). Note: the 50+ group |
| 202 | ...60 and over, 28.99 to 28.85 hours (0.14).... | 0.14 | matches (worked out from cells) | q09_finish_by_age_and_prior_ultras.csv 60+: 28.9889 minus 28.8535 = 0.1354 (rounded: 0.14) |
| 203 | ...\paragraph{Sub-question 10.} The median finish time... | 10 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 204 | ...aragraph{Sub-question 10.} The median finish time rose from 23.30 hours in the 1980s to 28... | 23.30 | matches | q10a_by_decade.csv [1980s] [Median finish] = 23.2978 (rounded: 23.30) |
| 205 | ...on 10.} The median finish time rose from 23.30 hours in the 1980s to 28.78 hours in the 2... | 1980 | not a data value | Group name, the row label of the table it describes |
| 206 | ...he median finish time rose from 23.30 hours in the 1980s to 28.78 hours in the 2020s.... | 28.78 | matches | q10a_by_decade.csv [2020s] [Median finish] = 28.7818 (rounded: 28.78) |
| 207 | ...me rose from 23.30 hours in the 1980s to 28.78 hours in the 2020s.... | 2020 | not a data value | Group name, the row label of the table it describes |
| 208 | ...\paragraph{Sub-question 11.} Finishers missing an a... | 11 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 209 | ...38.88% (n = 12,913) against 5... | 38.88 | matches | q11a_missing_vs_not.csv [avg past placement, missing] [Share in the top half (%)] = 38.8833 (rounded: 38.88) |
| 210 | ...38.88% (n = 12,913) against 50.27% (n = 17... | 12,913 | matches | q11a_missing_vs_not.csv [avg past placement, missing] [Rows (top half known)] = 12913 |
| 211 | ...38.88% (n = 12,913) against 50.27% (n = 170,627).... | 50.27 | matches | q11a_missing_vs_not.csv [avg past placement, not missing] [Share in the top half (%)] = 50.2675 (rounded: 50.27) |
| 212 | ...38.88% (n = 12,913) against 50.27% (n = 170,627).... | 170,627 | matches | q11a_missing_vs_not.csv [avg past placement, not missing] [Rows (top half known)] = 170627 |
| 213 | ...37.64% (n = 2,577) against 49... | 37.64 | matches | q11a_missing_vs_not.csv [age, missing] [Share in the top half (%)] = 37.6407 (rounded: 37.64) |
| 214 | ...37.64% (n = 2,577) against 49.64% (n = 18... | 2,577 | matches | q11a_missing_vs_not.csv [age, missing] [Rows (top half known)] = 2577 |
| 215 | ...37.64% (n = 2,577) against 49.64% (n = 180,963).... | 49.64 | matches | q11a_missing_vs_not.csv [age, not missing] [Share in the top half (%)] = 49.635 (rounded: 49.64) |
| 216 | ...37.64% (n = 2,577) against 49.64% (n = 180,963).... | 180,963 | matches | q11a_missing_vs_not.csv [age, not missing] [Rows (top half known)] = 180963 |
| 217 | ...\paragraph{Sub-question 12.} Of the variables that ... | 12 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 218 | ...ast placement and top half move together most strongly, r = −0.51 (n = 170,627) (Figure, ... | −0.51 | matches | fig12_summary.csv [top half x avg past placement] [Correlation] = -0.5147 (rounded: -0.51) |
| 219 | ...nt and top half move together most strongly, r = −0.51 (n = 170,627) (Figure, the correlati... | 170,627 | matches | fig12_summary.csv same row [Rows] = 170627 |

## 5. Predictive models

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 220 | ...\subsection{Model 1: finish time}... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 221 | ...Average past placement (0 = first, 1 = last)... | 0 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 222 | ...Average past placement (0 = first, 1 = last)... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 223 | ... is because as we have seen the median age for top half was 3 years was 43 this will p... | 3 | matches | q07_age_by_top_half.csv [Difference (top half minus not)] [Median] = -3.0 |
| 224 | ...as we have seen the median age for top half was 3 years was 43 this will provide signif... | 43 | DOES NOT MATCH | q07_age_by_top_half.csv gives the top-half median age as 41.0, not 43. 43 is the median of all finishers (q02a_age.csv [Median]) |
| 225 | ...ting to your finish time but as we've seen before it is not 100% a cause for a faster t... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 226 | ...Women's mean finish is 28.94 h (n = 34,770), men's is... | 28.94 | matches | p8_1b_categorical_candidates.csv [F] [Mean finish hours] = 28.94 |
| 227 | ...Women's mean finish is 28.94 h (n = 34,770), men's is 28.67 h (n = ... | 34,770 | matches | p8_1b_categorical_candidates.csv [F] [Rows with finish time] = 34770 |
| 228 | ...Women's mean finish is 28.94 h (n = 34,770), men's is 28.67 h (n = 148,770).... | 28.67 | matches | p8_1b_categorical_candidates.csv [M] [Mean finish hours] = 28.67 |
| 229 | ... mean finish is 28.94 h (n = 34,770), men's is 28.67 h (n = 148,770).... | 148,770 | matches | p8_1b_categorical_candidates.csv [M] [Rows with finish time] = 148770 |
| 230 | ...comparing to finish times, since the two move together (r = 0.20, n = 170,630).... | 0.20 | matches | q12c_full_correlation_matrix.csv [avg past placement] [female] = 0.1968 (rounded: 0.20) |
| 231 | ...to finish times, since the two move together (r = 0.20, n = 170,630).... | 170,630 | matches | q12d_full_correlation_counts.csv [avg past placement] [female] = 170630 |
| 232 | ...ugh gender's own association with finish time is small (r = 0.015, n = 183,540), holding i... | 0.015 | matches | q12c_full_correlation_matrix.csv [finish time] [female] = 0.0147 (rounded: 0.015) |
| 233 | ...s own association with finish time is small (r = 0.015, n = 183,540), holding it fixed chang... | 183,540 | matches | q12d_full_correlation_counts.csv [finish time] [female] = 183540 |
| 234 | ...fixed changed the picture: women's raw mean finish time was 0.27 hours slower than men's,... | 0.27 | matches | p8_1b_categorical_candidates.csv [F] [Mean finish gap (h)] = 0.27 |
| 235 | ... with the other predictors held fixed, the model puts women 0.72 hours faster.... | 0.72 | matches | model1_finish_time_estimates.csv [female] [Estimate] = -0.7218 (rounded: 0.72) |
| 236 | ...er predictors fixed, a runner with a past average placement 0.1 higher (worse) is predic... | 0.1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 237 | ...e placement 0.1 higher (worse) is predicted to finish about 0.97 hours longer.... | 0.97 | matches (worked out from cells) | model1_finish_time_estimates.csv [avg_past_pct] [Estimate] 9.6844 x 0.1 = 0.968 (rounded: 0.97) |
| 238 | ...ates with a predicted finish time increase of approximately 0.05 hours (3 minutes).... | 0.05 | matches | model1_finish_time_estimates.csv [age] [Estimate] = 0.0488 (rounded: 0.05) |
| 239 | ...predicted finish time increase of approximately 0.05 hours (3 minutes).... | 3 | matches (worked out from cells) | model1_finish_time_estimates.csv [age] [Estimate] 0.0488 hours x 60 = 2.9 minutes (rounded: 3) |
| 240 | ... ultra run is associated with a predicted finish time about 0.01 hours shorter, so 10 mor... | 0.01 | matches | model1_finish_time_estimates.csv [prior_ultras] [Estimate] = -0.0136 (rounded: 0.01) |
| 241 | ...d with a predicted finish time about 0.01 hours shorter, so 10 more prior ultras are as... | 10 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 242 | ...e prior ultras are associated with a predicted finish about 8 minutes faster.... | 8 | matches (worked out from cells) | model1_finish_time_estimates.csv [prior_ultras] [Estimate] 0.0136 x 10 x 60 = 8.2 minutes (rounded: 8) |
| 243 | ...edictors fixed, women are predicted to finish approximately 0.72 hours faster than men.... | 0.72 | matches | model1_finish_time_estimates.csv [female] [Estimate] = -0.7218 (rounded: 0.72) |
| 244 | ...The model accounts for about 10.5% of the variation in fi... | 10.5 | matches | model1_fit.csv [Model 1] [R-squared] = 0.105, as a percent |
| 245 | ...nts for about 10.5% of the variation in finish times (R² = 0.105) across 169,262 instance... | 0.105 | matches | model1_fit.csv [Model 1] [R-squared] = 0.105 |
| 246 | ...10.5% of the variation in finish times (R² = 0.105) across 169,262 instances, with a typica... | 169,262 | matches | model1_fit.csv [Model 1] [Rows used] = 169262 |
| 247 | ...instances, with a typical prediction error (RMSE) of around 6.55 hours.... | 6.55 | matches | model1_fit.csv [Model 1] [RMSE (hours)] = 6.5498 (rounded: 6.55) |
| 248 | ...\subsection{Model 2: top half}... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 249 | ...Average past placement (0 = first, 1 = last)... | 0 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 250 | ...Average past placement (0 = first, 1 = last)... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 251 | ...e as it goes up has caused finish times to go up, with an R=0.10 for finish time and =-0.... | 0.10 | matches | fig12_summary.csv [finish time x age] [Correlation] = 0.0991 (rounded: 0.10) |
| 252 | ... finish times to go up, with an R=0.10 for finish time and =-0.17 for age and top-half.... | -0.17 | matches | fig12_summary.csv [top half x age] [Correlation] = -0.1704 (rounded: -0.17) |
| 253 | ...believe this predictor will matter is because besides the R=-0.05 with prior ultras and fi... | -0.05 | matches | fig12_summary.csv [finish time x prior ultras] [Correlation] = -0.0525 (rounded: -0.05) |
| 254 | ... besides the R=-0.05 with prior ultras and finish time and =-0.002 with top-half and prior ... | -0.002 | matches | fig12_summary.csv [top half x prior ultras] [Correlation] = -0.0019 (rounded: -0.002) |
| 255 | ... see that there is a relationship. top-half share went from 38.79% at 0 prior ultras (n =... | 38.79 | matches | q08_top_half_by_prior_ultras.csv [0] [Share in the top half (%)] = 38.7902 (rounded: 38.79) |
| 256 | ...here is a relationship. top-half share went from 38.79% at 0 prior ultras (n = 11,985... | 0 | not a data value | Group name, the row label of the table it describes |
| 257 | ...ip. top-half share went from 38.79% at 0 prior ultras (n = 11,985) up to 53.31% at 10–24 ... | 11,985 | matches | q08_top_half_by_prior_ultras.csv [0] [Rows (top half known)] = 11985 |
| 258 | ...hare went from 38.79% at 0 prior ultras (n = 11,985) up to 53.31% at 10–24 (n = 51,141),... | 53.31 | matches | q08_top_half_by_prior_ultras.csv [10-24] [Share in the top half (%)] = 53.3134 (rounded: 53.31) |
| 259 | ...rom 38.79% at 0 prior ultras (n = 11,985) up to 53.31% at 10–24 (n = 51,141), then do... | 10 | not a data value | Group name, the row label of the table it describes |
| 260 | ... 38.79% at 0 prior ultras (n = 11,985) up to 53.31% at 10–24 (n = 51,141), then down ... | 24 | not a data value | Group name, the row label of the table it describes |
| 261 | ... at 0 prior ultras (n = 11,985) up to 53.31% at 10–24 (n = 51,141), then down to 46.74% a... | 51,141 | matches | q08_top_half_by_prior_ultras.csv [10-24] [Rows (top half known)] = 51141 |
| 262 | ...= 11,985) up to 53.31% at 10–24 (n = 51,141), then down to 46.74% at 50+ (n = 14,085) so... | 46.74 | matches | q08_top_half_by_prior_ultras.csv [50+] [Share in the top half (%)] = 46.7448 (rounded: 46.74) |
| 263 | ...p to 53.31% at 10–24 (n = 51,141), then down to 46.74% at 50+ (n = 14,085) so this ex... | 50 | not a data value | Group name, the row label of the table it describes |
| 264 | ...1% at 10–24 (n = 51,141), then down to 46.74% at 50+ (n = 14,085) so this explains the al... | 14,085 | matches | q08_top_half_by_prior_ultras.csv [50+] [Rows (top half known)] = 14085 |
| 265 | ...go up, the finish time and chances of top half go up in the 10-24 prior ultras range mo... | 10 | not a data value | Group name, the row label of the table it describes |
| 266 | ...up, the finish time and chances of top half go up in the 10-24 prior ultras range mostl... | 24 | not a data value | Group name, the row label of the table it describes |
| 267 | ...0-24 prior ultras range mostly but then lower when reaching 50+, so it is a curve.... | 50 | not a data value | Group name, the row label of the table it describes |
| 268 | ...hy I believe this predictor will matter is because men held 148,770 racers and females held ... | 148,770 | matches | p8_1b_categorical_candidates.csv [M] [Rows with finish time] = 148770 |
| 269 | ... matter is because men held 148,770 racers and females held 34,770 racers for 100 milers.... | 34,770 | matches | p8_1b_categorical_candidates.csv [F] [Rows with finish time] = 34770 |
| 270 | ... men held 148,770 racers and females held 34,770 racers for 100 milers.... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 271 | ...aller sample size, r shrinks even though men's top-half was 52.03% , females top-half was... | 52.03 | matches | p8_1b_categorical_candidates.csv [M] [Share in the top half (%)] = 52.03 |
| 272 | ...en though men's top-half was 52.03% , females top-half was 38.49%, a −13.55 point differ... | 38.49 | matches | p8_1b_categorical_candidates.csv [F] [Share in the top half (%)] = 38.49 |
| 273 | ...en's top-half was 52.03% , females top-half was 38.49%, a −13.55 point difference.... | −13.55 | matches | p8_1b_categorical_candidates.csv [F] [Top-half gap (points)] = -13.55 |
| 274 | ... important because gender moves with avg past placement r = 0.20, n = 170,630.... | 0.20 | matches | q12c_full_correlation_matrix.csv [avg past placement] [female] = 0.1968 (rounded: 0.20) |
| 275 | ... because gender moves with avg past placement r = 0.20, n = 170,630.... | 170,630 | matches | q12d_full_correlation_counts.csv [avg past placement] [female] = 170630 |
| 276 | ...Coded 1 = female, 0 = male. with... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 277 | ...Coded 1 = female, 0 = male. with finish time... | 0 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 278 | ...Coded 1 = female, 0 = male. with finish time: r = 0.015 (n = 183,540), with top ... | 0.015 | matches | q12c_full_correlation_matrix.csv [finish time] [female] = 0.0147 (rounded: 0.015) |
| 279 | ...oded 1 = female, 0 = male. with finish time: r = 0.015 (n = 183,540), with top half: r = −0.... | 183,540 | matches | q12d_full_correlation_counts.csv [finish time] [female] = 183540 |
| 280 | ...th finish time: r = 0.015 (n = 183,540), with top half: r = −0.11 (n = 183,540) It's only ... | −0.11 | matches | q12c_full_correlation_matrix.csv [top half] [female] = -0.1062 (rounded: -0.11) |
| 281 | ...h finish time: r = 0.015 (n = 183,540), with top half: r = −0.... | 183,540 | matches | q12d_full_correlation_counts.csv [top half] [female] = 183540 |
| 282 | ...top half females because females and non-top-half was coded 1.... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 283 | ...olding other predictors constant, an average past placement 0.1 higher correlates with a... | 0.1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 284 | ...nt, an average past placement 0.1 higher correlates with an 11.2 percentage point decreas... | 11.2 | matches (worked out from cells) | model2_top_half_estimates.csv [avg_past_pct] [Estimate] -1.1240 x 0.1 = -0.1124, 11.24 points (rounded: 11.2) |
| 285 | ...ors fixed, each additional year of age is associated with a 0.5 percentage point lower p... | 0.5 | matches (worked out from cells) | model2_top_half_estimates.csv [age] [Estimate] -0.004867, 0.49 points (rounded: 0.5) |
| 286 | ...ra is associated with a minimally higher probability, about 0.02 percentage points.... | 0.02 | matches (worked out from cells) | model2_top_half_estimates.csv [prior_ultras] [Estimate] 0.000167, 0.017 points (rounded: 0.02) |
| 287 | ...Holding the other predictors fixed, women have a 2 percentage point lower p... | 2 | matches (worked out from cells) | model2_top_half_estimates.csv [female] [Estimate] -0.019957, 2.0 points (rounded: 2) |
| 288 | ...The model achieved a 72.72% classification accurac... | 72.72 | matches | model2_fit.csv [Model 2] [Share correct at 0.5 (%)] = 72.7169 (rounded: 72.72) |
| 289 | ...The model achieved a 72.72% classification accuracy on 169,262 rows at the 0.5 cutoff, ... | 169,262 | matches | model2_fit.csv [Model 2] [Rows used] = 169262 |
| 290 | ...ed a 72.72% classification accuracy on 169,262 rows at the 0.5 cutoff, outperforming a ... | 0.5 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 291 | ...169,262 rows at the 0.5 cutoff, outperforming a baseline of 50.33% from always guessing t... | 50.33 | matches | model2_fit.csv [Model 2] [Always guessing the more common category (%)] = 50.335 (rounded: 50.33) |
| 292 | ...Model 2's predicted probabilitie... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 293 | ...Model 2's predicted probabilities ranged from −0.27 to 1.11;... | −0.27 | matches | model2_fit.csv [Model 2] [Smallest prediction] = -0.26962 (rounded: -0.27) |
| 294 | ...Model 2's predicted probabilities ranged from −0.27 to 1.11;... | 1.11 | matches | model2_fit.csv [Model 2] [Largest prediction] = 1.111124 (rounded: 1.11) |
| 295 | ...4,195 predictions (2.48%) fel... | 4,195 | matches | model2_fit.csv [Model 2] [Below 0] = 4195 |
| 296 | ...4,195 predictions (2.48%) fell below 0 and 1,70... | 2.48 | matches (worked out from cells) | model2_fit.csv [Model 2] [Below 0] 4195 / [Rows used] 169262 = 2.478% (rounded: 2.48) |
| 297 | ...4,195 predictions (2.48%) fell below 0 and 1,706 (1.01%) above... | 0 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 298 | ...4,195 predictions (2.48%) fell below 0 and 1,706 (1.01%) above 1, out of... | 1,706 | matches | model2_fit.csv [Model 2] [Above 1] = 1706 |
| 299 | ...4,195 predictions (2.48%) fell below 0 and 1,706 (1.01%) above 1, out of 169,2... | 1.01 | matches (worked out from cells) | model2_fit.csv [Model 2] [Above 1] 1706 / [Rows used] 169262 = 1.008% (rounded: 1.01) |
| 300 | ...4,195 predictions (2.48%) f... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 301 | ...ns (2.48%) fell below 0 and 1,706 (1.01%) above 1, out of 169,262.... | 169,262 | matches | model2_fit.csv [Model 2] [Rows used] = 169262 |
| 302 | ...Case 1, a newer ultrarunner (av... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 303 | ...Case 1, a newer ultrarunner (average past placement 0.15, age 28, 1 prior ultra, ... | 0.15 | matches | scenario_predictions.csv [case 1] [avg_past_pct] = 0.1506 (rounded: 0.15) |
| 304 | ...se 1, a newer ultrarunner (average past placement 0.15, age 28, 1 prior ultra, male):... | 28 | matches | scenario_predictions.csv [case 1] [age] = 28 |
| 305 | ...Case 1, a newer ultrarunner (av... | 1 | matches | scenario_predictions.csv [case 1] [prior_ultras] = 1 |
| 306 | ...25.32 hours, 0.91 chance of th... | 25.32 | matches | scenario_predictions.csv [case 1] [Model 1 prediction] = 25.3177 (rounded: 25.32) |
| 307 | ...25.32 hours, 0.91 chance of the top half.... | 0.91 | matches | scenario_predictions.csv [case 1] [Model 2 prediction] = 0.9082 (rounded: 0.91) |
| 308 | ...Case 2, an experienced runner (... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 309 | ...Case 2, an experienced runner (0.30, 40, 15, female):... | 0.30 | matches | scenario_predictions.csv [case 2] [avg_past_pct] = 0.3 |
| 310 | ...Case 2, an experienced runner (0.30, 40, 15, female):... | 40 | matches | scenario_predictions.csv [case 2] [age] = 40 |
| 311 | ...Case 2, an experienced runner (0.30, 40, 15, female):... | 15 | matches | scenario_predictions.csv [case 2] [prior_ultras] = 15 |
| 312 | ...26.44 hours, 0.66.... | 26.44 | matches | scenario_predictions.csv [case 2] [Model 1 prediction] = 26.4385 (rounded: 26.44) |
| 313 | ...26.44 hours, 0.66.... | 0.66 | matches | scenario_predictions.csv [case 2] [Model 2 prediction] = 0.6642 (rounded: 0.66) |
| 314 | ...Case 3, a veteran (0.45, 55, 60... | 3 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 315 | ...Case 3, a veteran (0.45, 55, 60, male):... | 0.45 | matches | scenario_predictions.csv [case 3] [avg_past_pct] = 0.45 |
| 316 | ...Case 3, a veteran (0.45, 55, 60, male):... | 55 | matches | scenario_predictions.csv [case 3] [age] = 55 |
| 317 | ...Case 3, a veteran (0.45, 55, 60, male):... | 60 | matches | scenario_predictions.csv [case 3] [prior_ultras] = 60 |
| 318 | ...28.73 hours, 0.45.... | 28.73 | matches | scenario_predictions.csv [case 3] [Model 1 prediction] = 28.7344 (rounded: 28.73) |
| 319 | ...28.73 hours, 0.45.... | 0.45 | matches | scenario_predictions.csv [case 3] [Model 2 prediction] = 0.4501 (rounded: 0.45) |
| 320 | ...Case 4, a repeat 100-mile winne... | 4 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 321 | ...Case 4, a repeat 100-mile winner (0.23, 44, 7... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 322 | ...Case 4, a repeat 100-mile winner (0.23, 44, 7, female):... | 0.23 | matches | scenario_predictions.csv [case 4] [avg_past_pct] = 0.2342 (rounded: 0.23) |
| 323 | ...Case 4, a repeat 100-mile winner (0.23, 44, 7, female):... | 44 | matches | scenario_predictions.csv [case 4] [age] = 44 |
| 324 | ...Case 4, a repeat 100-mile winner (0.23, 44, 7, female):... | 7 | matches | scenario_predictions.csv [case 4] [prior_ultras] = 7 |
| 325 | ...26.11 hours, 0.72.... | 26.11 | matches | scenario_predictions.csv [case 4] [Model 1 prediction] = 26.1052 (rounded: 26.11) |
| 326 | ...26.11 hours, 0.72.... | 0.72 | matches | scenario_predictions.csv [case 4] [Model 2 prediction] = 0.7174 (rounded: 0.72) |
| 327 | ...Repeat 100-mile winner, second fast... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |

## 6. Findings and recommendations

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 328 | ... the best tenth of avg past pct had a median finish time of 22.16 hours, compared to 29.60... | 22.16 | matches | q05b_finish_by_avg_past_tenth.csv [0.0-0.1] [Median finish] = 22.1649 (rounded: 22.16) |
| 329 | ...st pct had a median finish time of 22.16 hours, compared to 29.60 hrs for the worst tenth.... | 29.60 | matches | q05b_finish_by_avg_past_tenth.csv [0.9-1.0] [Median finish] = 29.6035 (rounded: 29.60) |
| 330 | ...That is a difference of 7.44 hrs.... | 7.44 | matches (worked out from cells) | q05b_finish_by_avg_past_tenth.csv 29.6035 minus 22.1649 = 7.4386 (rounded: 7.44) |
| 331 | ...Top half finishers had a median age of 41, compared to 44 for non ... | 41 | matches | q07_age_by_top_half.csv [1 (top half)] [Median] = 41.0 |
| 332 | ...Top half finishers had a median age of 41, compared to 44 for non top half.... | 44 | matches | q07_age_by_top_half.csv [0 (not top half)] [Median] = 44.0 |
| 333 | ...0 prior ultras(38.79% top... | 0 | not a data value | Group name, the row label of the table it describes |
| 334 | ...0 prior ultras(38.79% top half), 10-24 prior... | 38.79 | matches | q08_top_half_by_prior_ultras.csv [0] [Share in the top half (%)] = 38.7902 (rounded: 38.79) |
| 335 | ...0 prior ultras(38.79% top half), 10-24 prior ultras(53.31% ... | 10 | not a data value | Group name, the row label of the table it describes |
| 336 | ...0 prior ultras(38.79% top half), 10-24 prior ultras(53.31% top... | 24 | not a data value | Group name, the row label of the table it describes |
| 337 | ...0 prior ultras(38.79% top half), 10-24 prior ultras(53.31% top half), and 50+ pri... | 53.31 | matches | q08_top_half_by_prior_ultras.csv [10-24] [Share in the top half (%)] = 53.3134 (rounded: 53.31) |
| 338 | ...8.79% top half), 10-24 prior ultras(53.31% top half), and 50+ prior ultras(46.74% to... | 50 | not a data value | Group name, the row label of the table it describes |
| 339 | ... 10-24 prior ultras(53.31% top half), and 50+ prior ultras(46.74% top half).... | 46.74 | matches | q08_top_half_by_prior_ultras.csv [50+] [Share in the top half (%)] = 46.7448 (rounded: 46.74) |
| 340 | ...{ll} Average prior placement and finish time & 0.97 hours slower \\ Avg prio... | 0.97 | matches (worked out from cells) | model1_finish_time_estimates.csv [avg_past_pct] [Estimate] 9.6844 x 0.1 = 0.968 (rounded: 0.97) |
| 341 | ...sh time & 0.97 hours slower \\ Avg prior pct and top half & 11.2 percentage points lower ... | 11.2 | matches (worked out from cells) | model2_top_half_estimates.csv [avg_past_pct] [Estimate] -1.1240 x 0.1, 11.24 points (rounded: 11.2) |
| 342 | ...alf & 11.2 percentage points lower \\ Age and finish time & 0.05 hours slower \\ Age and ... | 0.05 | matches | model1_finish_time_estimates.csv [age] [Estimate] = 0.0488 (rounded: 0.05) |
| 343 | ...e and finish time & 0.05 hours slower \\ Age and top half & 0.5 percentage points lower ... | 0.5 | matches (worked out from cells) | model2_top_half_estimates.csv [age] [Estimate] -0.004867, 0.49 points (rounded: 0.5) |
| 344 | ...Model 1 R\textsuperscript{2}=0.1... | 1 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 345 | ...Model 1 R\textsuperscript{2}=0.105, RMSE 6.55 hours,... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 346 | ...Model 1 R\textsuperscript{2}=0.105, RMSE 6.55 hours, model ... | 0.105 | matches | model1_fit.csv [Model 1] [R-squared] = 0.105 |
| 347 | ...Model 1 R\textsuperscript{2}=0.105, RMSE 6.55 hours, model explained 1... | 6.55 | matches | model1_fit.csv [Model 1] [RMSE (hours)] = 6.5498 (rounded: 6.55) |
| 348 | ...\textsuperscript{2}=0.105, RMSE 6.55 hours, model explained 10.5% of the variation in fi... | 10.5 | matches | model1_fit.csv [Model 1] [R-squared] = 0.105, as a percent |
| 349 | ...Model 2 accuracy is 72.7%, with... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 350 | ...Model 2 accuracy is 72.7%, with a baseline accur... | 72.7 | matches | model2_fit.csv [Model 2] [Share correct at 0.5 (%)] = 72.7169 (rounded: 72.7) |
| 351 | ...Model 2 accuracy is 72.7%, with a baseline accuracy of 50.3%, that is a 22.4 percen... | 50.3 | matches | model2_fit.csv [Model 2] [Always guessing the more common category (%)] = 50.335 (rounded: 50.3) |
| 352 | ...cy is 72.7%, with a baseline accuracy of 50.3%, that is a 22.4 percentage point increas... | 22.4 | matches (worked out from cells) | model2_fit.csv [Model 2] 72.7169 minus 50.3350 = 22.3819 (rounded: 22.4) |
| 353 | ...y of 50.3%, that is a 22.4 percentage point increase, or a 44.53% growth of accuracy!... | 44.53 | DOES NOT MATCH | model2_fit.csv [Model 2] 22.3819 / 50.3350 = 44.47%, not 44.53%. 44.53 comes from dividing the rounded 22.4 by the rounded 50.3 |
| 354 | ...Model 2 shows a significant impo... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 355 | ...With an RMSE of 6.55 hrs, it provides limited... | 6.55 | matches | model1_fit.csv [Model 1] [RMSE (hours)] = 6.5498 (rounded: 6.55) |

## 7. Limitations

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 356 | ...Age gap (sub-question 7): top-half finishers wer... | 7 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 357 | ...Age gap (sub-question 7): top-half finishers were about 3 years younger, and the d... | 3 | matches | q07_age_by_top_half.csv [Difference (top half minus not)] [Median] = -3.0 |
| 358 | ...Finish times over time (sub-question 10): the median rose from 2... | 10 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 359 | ...ish times over time (sub-question 10): the median rose from 23.30 hours in the 1980s to 28... | 23.30 | matches | q10a_by_decade.csv [1980s] [Median finish] = 23.2978 (rounded: 23.30) |
| 360 | ... (sub-question 10): the median rose from 23.30 hours in the 1980s to 28.78 hours in the 2... | 1980 | not a data value | Group name, the row label of the table it describes |
| 361 | ...stion 10): the median rose from 23.30 hours in the 1980s to 28.78 hours in the 2020s, and ... | 28.78 | matches | q10a_by_decade.csv [2020s] [Median finish] = 28.7818 (rounded: 28.78) |
| 362 | ...an rose from 23.30 hours in the 1980s to 28.78 hours in the 2020s, and the data cannot sa... | 2020 | not a data value | Group name, the row label of the table it describes |
| 363 | ...\paragraph{Coverage.} The dataset covers 183,544 recorded 100-mile finish... | 183,544 | matches | documentation/wrangling_log.md step 27 [Rows after] = 183,544 |
| 364 | ...\paragraph{Coverage.} The dataset covers 183,544 recorded 100-mile finishes from 1870-... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 365 | ... The dataset covers 183,544 recorded 100-mile finishes from 1870-2022 in the world.... | 1870 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 366 | ...dataset covers 183,544 recorded 100-mile finishes from 1870-2022 in the world.... | 2022 | NO SOURCE | No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed) |
| 367 | ...Although the dataset contains 11,986 finishers with zero prio... | 11,986 | matches | q03a_prior_ultras.csv [Rows with 0 prior ultras] = 11986 |
| 368 | ...h{Measurement.} A single athlete_id may be associated with 2 different individuals, w... | 2 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 369 | ...Both predictive models were evaluated on the same 169,262 observations they were f... | 169,262 | matches | model1_fit.csv [Model 1] [Rows used] = 169262; same in model2_fit.csv |

## 8. Next steps

| # | Text around the number | Number | Result | Source |
|---|---|---|---|---|
| 370 | ...arathons a runner should complete before participating in a 100-mile race to minimize th... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 371 | ...s would see how prior ultras , age, avg past pct, and prior 100's affect their finish ti... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |
| 372 | ...mizing) predicted finish time, with completing no more than 5 ultras per year.... | 5 | NO SOURCE | Your constraint (no more than 5 ultras a year), a choice, not a data value |
| 373 | ...Even though descriptive analytics found that 10-24 prior ultras had the ... | 10 | not a data value | Group name, the row label of the table it describes |
| 374 | ...Even though descriptive analytics found that 10-24 prior ultras had the hig... | 24 | not a data value | Group name, the row label of the table it describes |
| 375 | ...arate dataset and see how good it does at predicting future 100-milers.... | 100 | not a data value | Not a data value (a section, case, model or list number, a unit such as 100-mile, a coding such as 0 = first, or a step size you chose) |

## Totals

- not a data value: 119
- matches: 221
- NO SOURCE: 14
- matches (worked out from cells): 19
- DOES NOT MATCH: 2
- all numbers: 375

## Numbers that do not match their source

- #224, 5. Predictive models, 43: q07_age_by_top_half.csv gives the top-half median age as 41.0, not 43. 43 is the median of all finishers (q02a_age.csv [Median])
- #353, 6. Findings and recommendations, 44.53: model2_fit.csv [Model 2] 22.3819 / 50.3350 = 44.47%, not 44.53%. 44.53 comes from dividing the rounded 22.4 by the rounded 50.3

## Numbers with no source in output/tables or the wrangling log

- #35, Executive summary, 1870: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #36, Executive summary, 2022: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #49, 1. Business problem, 1870: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #50, 1. Business problem, 2022: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #57, 1. Business problem, 1870: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #58, 1. Business problem, 2022: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #60, 1. Business problem, 5: Your constraint (no more than 5 ultras a year), a choice, not a data value
- #65, 1. Business problem, 1870: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #66, 1. Business problem, 2022: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #67, 2. Data, 1,641,168: No source in output/tables or the wrangling log; it is the Kaggle page's figure, recorded in documentation/data_provenance.md (What one row is)
- #73, 3. Preparing the data, 6,12,24,48: Examples of timed-race lengths; the wrangling log does not list them
- #365, 7. Limitations, 1870: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #366, 7. Limitations, 2022: No source in output/tables or the wrangling log; the year range 1870 to 2022 is in documentation/codebook.md (year, Observed)
- #372, 8. Next steps, 5: Your constraint (no more than 5 ultras a year), a choice, not a data value

## Notes

- Sub-question 9: every number matches its cell, but only the first age group names its end point (25-49). For 30-39, 40-49 and 60 and over, the lower number is the 50+ group; for 50-59 it is 25-49. Read as 'to 25-49' throughout, the 30-39 value would be 26.25, not 25.63.
- 0 prior ultras: 11,986 finishers in all (q03a), 11,985 with a known top half (q08). The report uses each where it fits.
