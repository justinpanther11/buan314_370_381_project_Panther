# Limitations

Collected for the report's limitations section. Each item says where it was found. Interpretations in quotation marks are Justin's own words.

| # | Limitation | Evidence | Where recorded |
|---|---|---|---|
| 1 | Finishers only: runners who started and did not finish are not in the data (survivorship). | Every row has a finish time; no DNF records. | documentation/data_provenance.md (Known limit: who or what is missing) |
| 2 | One Athlete ID can cover more than one person; IDs shared within one race were left out (97 rows), but an ID shared across different races cannot be detected. | Cleaning step 16. | documentation/cleaning_talking_points.md; wrangling_log.md step 16 |
| 3 | Changes in definitions over time are not stated by the publisher. | No full data dictionary. | documentation/data_provenance.md |
| 4 | Sub-question 7: top-half finishers were about 3 years younger (mean 41.31, 89,821 rows, vs 44.43, 91,142 rows), and the data cannot say why. The gap stayed negative within every prior-ultras group (-1.40 to -5.07 years; check 1) and within each gender (men -3.37, 76,534 vs 70,024 rows; women -2.69, 13,287 vs 21,118 rows; check 2). Justin's readings: check 1, "it does not explain the age gap"; check 2, the 0.7-year difference between men and women is "very similar to where it does not exaplin the age gap". The data hold no measure of fitness or training, include finishers only (limitation 1), and are observational, so the cause cannot be tested. | output/tables/q07_age_by_top_half.csv, q07_check1_age_gap_by_prior_ultras.csv, q07_check2a_age_and_top_half_by_gender.csv, q07_check2b_age_gap_by_gender.csv | prompt log Entries 77-85 |
