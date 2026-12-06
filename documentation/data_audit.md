# Data audit (raw data before cleaning)

Written by scripts/11_audit.py (course Prompt 5.1). File: data/raw/TWO_CENTURIES_OF_UM_RACES.csv; 7,461,195 rows; 13 columns. Report only: nothing was fixed, dropped or saved.

Example rows leave out Athlete club, because that column sometimes holds a person's name.

## Summary of problems

| # | Group | Problem | Rows | Share |
|---|---|---|---|---|
| 1 | Duplicated identifiers | Rows whose key (Athlete ID + Event name + Event dates + Event distance/length) appears more than once | 34,683 | 0.46% |
| 2 | Duplicated identifiers | Rows that are exact copies of another row (all 13 columns) | 96 | 0.00% |
| 3 | Impossible or implausible values | Age at the event (Year of event - Athlete year of birth) under 10 | 271 | 0.00% |
| 4 | Impossible or implausible values | Age at the event over 90 | 55 | 0.00% |
| 5 | Impossible or implausible values | Average speed is 0 or below | 4,134 | 0.06% |
| 6 | Impossible or implausible values | Average speed above 20 km/h | 640,405 | 8.58% |
| 7 | Impossible or implausible values | Performance is a time followed by 'km' (neither a time nor a distance) | 1,161 | 0.02% |
| 8 | Impossible or implausible values | Performance of zero (0:00:00 h, 0 km or 0:00:00 km) | 263 | 0.00% |
| 9 | Impossible or implausible values | Race has more rows than its stated 'Event number of finishers' | 10,316 | 0.14% |
| 10 | Impossible or implausible values | Race has fewer rows than its stated 'Event number of finishers' | 601 | 0.01% |
| 11 | Categories spelled more than one way | Event distance/length: rows using a less common spelling of the same value | 4,223 | 0.06% |
| 12 | Categories spelled more than one way | Athlete gender: rows using a less common spelling of the same value | 0 | 0.00% |
| 13 | Categories spelled more than one way | Athlete age category: rows using a less common spelling of the same value | 0 | 0.00% |
| 14 | Categories spelled more than one way | Athlete country: rows using a less common spelling of the same value | 6 | 0.00% |
| 15 | Categories spelled more than one way | Athlete gender is not M or F | 46 | 0.00% |
| 16 | Categories spelled more than one way | Athlete country is not a 3-letter code | 6 | 0.00% |
| 17 | Categories spelled more than one way | Event distance/length is not one of the publisher's types (50km, 100km, 50mi, 100mi, 6h, 12h, 24h, 48h, 72h, 6d, 10d) | 4,007,996 | 53.72% |
| 18 | Dates outside the stated period | Year of event before 1798 or after 2022 | 0 | 0.00% |
| 19 | Dates outside the stated period | Last four digits of Event dates are not a year | 0 | 0.00% |
| 20 | Dates outside the stated period | Year in Event dates differs from Year of event | 9,180 | 0.12% |
| 21 | Dates outside the stated period | Athlete year of birth after the Year of event | 24 | 0.00% |
| 22 | Columns stored as the wrong type | Athlete average speed is text; values that are not numbers | 7,676 | 0.10% |
| 23 | Columns stored as the wrong type | Athlete year of birth is a decimal number (float); values with a fraction | 0 | 0.00% |

## 1. Column profile

| Column | Type | Missing (%) | Distinct values | Min / median / mean / max | Most common values (count) |
|---|---|---|---|---|---|
| Year of event | int64 | 0.00% (0) | 146 | 1,798 / 2,015.0 / 2,011.98 / 2,022 | (numeric) |
| Event dates | str | 0.00% (0) | 14,425 | (text) | 20.04.2019 (29,176); 09.06.2019 (26,299); 15.04.2017 (23,385); 04.06.2017 (21,525); 10.06.2018 (21,406) |
| Event name | str | 0.00% (0) | 26,907 | (text) | Two Oceans Marathon (RSA) (263,574); Comrades Marathon - Down Run (RSA) (224,491); Comrades Marathon - Up Run (RSA) (221,162); 100 km Lauf Biel (SUI) (100,657); Two Oceans Marathon - 50km Split (RSA) (84,737) |
| Event distance/length | str | 0.01% (1,053) | 2,159 | (text) | 50km (1,522,609); 100km (951,742); 50mi (352,181); 56km (333,253); 87km (212,062) |
| Event number of finishers | int64 | 0.00% (0) | 1,453 | 0 / 235.0 / 1,451.97 / 20,027 | (numeric) |
| Athlete performance | str | 0.00% (2) | 318,200 | (text) | 50.000 km (5,713); 49.889 km (3,494); 80.467 km (3,391); 46.942 km (2,679); 51.499 km (2,653) |
| Athlete club | str | 37.88% (2,826,524) | 552,188 | (text) | not shown (may hold personal names) |
| Athlete country | str | 0.00% (3) | 208 | (text) | USA (1,389,960); FRA (1,170,884); RSA (877,630); JPN (603,132); GER (442,056) |
| Athlete year of birth | float64 | 7.88% (588,161) | 193 | 1,193.0 / 1,971.0 / 1,969.76 / 2,021.0 | (numeric) |
| Athlete gender | str | 0.00% (7) | 3 | (text) | M (6,035,358); F (1,425,784); X (46) |
| Athlete age category | str | 7.84% (584,938) | 37 | (text) | M23 (1,228,209); M40 (1,054,195); M35 (989,217); M45 (908,337); M50 (626,637) |
| Athlete average speed | str | 0.00% (224) | 32,318 | (text) | 4.167 (4,476); 6.706 (3,331); 7 (3,253); 8 (3,136); 7.5 (2,984) |
| Athlete ID | int64 | 0.00% (0) | 1,641,168 | 0 / 394,468.0 / 553,626.13 / 1,641,167 | (numeric) |

## 2. Problems found

Each problem shows its count and three example rows.

### 1. Rows whose key (Athlete ID + Event name + Event dates + Event distance/length) appears more than once

Group: Duplicated identifiers. Rows: 34,683 (0.46%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1765 | 2018 | 23.03.2018 | Balaton Szupermaraton Stage 2 Fonyód - Szigllget (HUN) | 52.9km | 266 | 5:46:30 h | HUN | 1968.0 | M | M45 | 9.16 | 1652 |
| 1814 | 2018 | 23.03.2018 | Balaton Szupermaraton Stage 2 Fonyód - Szigllget (HUN) | 52.9km | 266 | 6:14:00 h | HUN | 1958.0 | M | M55 | 8.487 | 1652 |
| 2101 | 2018 | 22.-25.03.2018 | Balaton Szupermaraton (HUN) | 196km/4Etappen | 244 | 21:52:59 h | HUN | 1968.0 | M | M45 | 8.957 | 1652 |

### 2. Rows that are exact copies of another row (all 13 columns)

Group: Duplicated identifiers. Rows: 96 (0.00%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 209113 | 2018 | 10.06.2018 | Ultramaratona Volta do Lago Caixa 60km (BRA) | 60km | 66 | 8:55:00 h | XXX | nan | M | M35 | 6.729 | 4033 |
| 209114 | 2018 | 10.06.2018 | Ultramaratona Volta do Lago Caixa 60km (BRA) | 60km | 66 | 8:55:00 h | XXX | nan | M | M35 | 6.729 | 4033 |
| 577693 | 2018 | 31.12.2018-01.01.2019 | Across the Years, 24h (USA) | 24h | 173 | 50.684 km | USA | 1958.0 | F | W60 | 2.112 | 340660 |

### 3. Age at the event (Year of event - Athlete year of birth) under 10

Group: Impossible or implausible values. Rows: 271 (0.00%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 61795 | 2018 | 03.02.2018 | 8 Hour Adventure Trail Run (USA) | 8h | 70 | 51.499 km | USA | 2010.0 | M | MU23 | 6.437 | 54418 |
| 87064 | 2018 | 05.-06.05.2018 | O24 - Outrun 24h Trail Run (USA) | 24h | 144 | 51.627 km | USA | 2011.0 | M | MU23 | 2.151 | 72279 |
| 254984 | 2018 | 02.06.2018 | Golden Gate Dirty 30 (USA) | 50km | 355 | 8:13:18 h | USA | 2016.0 | M | MU23 | 6.081 | 179917 |

### 4. Age at the event over 90

Group: Impossible or implausible values. Rows: 55 (0.00%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 262852 | 2018 | 26.-27.05.2018 | 100 km del Passatore, Firenze-Faenza (ITA) | 100km | 2426 | 18:15:34 h | ITA | 1924.0 | M | M90 | 5.477 | 184147 |
| 300258 | 2018 | 12.05.2018 | Self-Transcendence 12h Lauf Basel (SUI) | 12h | 38 | 52.987 km | SUI | 1923.0 | M | M90 | 4.416 | 206814 |
| 416470 | 2018 | 15.-16.09.2018 | Les 24 heures de St Maixent l'Ecole - 24h (FRA) | 24h | 40 | 54.356 km | FRA | 1922.0 | M | M95 | 2.265 | 269221 |

### 5. Average speed is 0 or below

Group: Impossible or implausible values. Rows: 4,134 (0.06%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 274893 | 2018 | 25.-26.05.2018 | NUTS Karhunkierros 160km Trail Ultra (FIN) | 160k | 64 | 20:12:40 h | FIN | 1983.0 | M | M35 | 0.0 | 192074 |
| 274894 | 2018 | 25.-26.05.2018 | NUTS Karhunkierros 160km Trail Ultra (FIN) | 160k | 64 | 20:36:56 h | FIN | 1986.0 | M | M23 | 0.0 | 192075 |
| 274895 | 2018 | 25.-26.05.2018 | NUTS Karhunkierros 160km Trail Ultra (FIN) | 160k | 64 | 21:53:47 h | FIN | 1981.0 | M | M35 | 0.0 | 43063 |

### 6. Average speed above 20 km/h

Group: Impossible or implausible values. Rows: 640,405 (8.58%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 49438 | 2018 | 17.02.2018 | Last One Standing Castleward (GBR) | 35h | 88 | 234.710 km | GBR | 1972.0 | M | M45 | 35.0 | 45482 |
| 49439 | 2018 | 17.02.2018 | Last One Standing Castleward (GBR) | 35h | 88 | 228.004 km | IRL | 1963.0 | M | M50 | 34.0 | 45483 |
| 49440 | 2018 | 17.02.2018 | Last One Standing Castleward (GBR) | 35h | 88 | 207.886 km | GBR | 1979.0 | M | M35 | 31.0 | 45484 |

### 7. Performance is a time followed by 'km' (neither a time nor a distance)

Group: Impossible or implausible values. Rows: 1,161 (0.02%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 317705 | 2018 | 02.-04.08.2018 | Bad Beaver Ultra (CAN) | 150km/3Etappen | 26 | 18:51:00 km | CAN | 1981.0 | M | M35 | 0.0 | 175231 |
| 317706 | 2018 | 02.-04.08.2018 | Bad Beaver Ultra (CAN) | 150km/3Etappen | 26 | 19:10:00 km | CAN | 1960.0 | M | M55 | 0.0 | 216928 |
| 317707 | 2018 | 02.-04.08.2018 | Bad Beaver Ultra (CAN) | 150km/3Etappen | 26 | 20:45:00 km | CAN | 1988.0 | F | W23 | 0.0 | 216929 |

### 8. Performance of zero (0:00:00 h, 0 km or 0:00:00 km)

Group: Impossible or implausible values. Rows: 263 (0.00%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4928 | 2018 | 18.03.2018 | Dalian-Bohai Trail 50km (CHN) | 50km | 83 | 0:00:00 h | CHN | 1972.0 | F | W45 | 7.426 | 4300 |
| 4929 | 2018 | 18.03.2018 | Dalian-Bohai Trail 50km (CHN) | 50km | 83 | 0:00:00 h | CHN | 1989.0 | F | W23 | 7.426 | 4301 |
| 4930 | 2018 | 18.03.2018 | Dalian-Bohai Trail 50km (CHN) | 50km | 83 | 0:00:00 h | CHN | 1996.0 | F | WU23 | 7.426 | 4302 |

### 9. Race has more rows than its stated 'Event number of finishers'

Group: Impossible or implausible values. Rows: 10,316 (0.14%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 73062 | 2018 | 21.01.2018 | Zhenxibao (Cinsbu) 54 km Ultramarathon (TPE) | 54km | 926 | 4:25:47 h | TPE | 1985.0 | M | M23 | 12.19 | 62793 |
| 73063 | 2018 | 21.01.2018 | Zhenxibao (Cinsbu) 54 km Ultramarathon (TPE) | 54km | 926 | 4:52:10 h | TPE | 1979.0 | M | M35 | 11.09 | 62794 |
| 73064 | 2018 | 21.01.2018 | Zhenxibao (Cinsbu) 54 km Ultramarathon (TPE) | 54km | 926 | 4:57:56 h | TPE | nan | M | nan | 10.875 | 62795 |

### 10. Race has fewer rows than its stated 'Event number of finishers'

Group: Impossible or implausible values. Rows: 601 (0.01%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1676935 | 2017 | 07.-08.10.2017 | 24 Heures du Quai du Cher  (FRA) | 24h | 175 | 248.747 km | FRA | 1968.0 | M | M45 | 10.364 | 28706 |
| 1676936 | 2017 | 07.-08.10.2017 | 24 Heures du Quai du Cher  (FRA) | 24h | 175 | 243.162 km | FRA | 1969.0 | M | M45 | 10.132 | 39163 |
| 1676937 | 2017 | 07.-08.10.2017 | 24 Heures du Quai du Cher  (FRA) | 24h | 175 | 241.073 km | FRA | 1966.0 | M | M50 | 10.045 | 102366 |

### 11. Event distance/length: rows using a less common spelling of the same value

Group: Categories spelled more than one way. Rows: 4,223 (0.06%).

30 groups. Each group lists its spellings with row counts, main spelling first (largest 15 groups by rows shown): 50km (1,522,609) / 50km  (263) / 50Km (124) / 50K (52); 100km (951,742) / 100Km (168); 56km (333,253) / 56km  (50); 45km (157,799) / 45Km (555) / 45km  (105); 55km (131,047) / 55Km (28); 6h (125,875) / 6h  (14); 12h (114,342) / 12h  (10); 80km (97,962) / 80Km (108); 53km (71,828) / 53Km (17); 48km (61,596) / 48km  (136) / 48Km (126); 47km (41,177) / 47Km (67); 110km (30,366) / 110Km (13); 88km (27,587) / 88km  (278); 105km (24,036) / 105Km (122) / 105k (36); 49km (24,109) / 49km  (66)

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5242943 | 2011 | 01.-02.10.2011 | Cavalls del Vent 84 kms (ESP) | 84.5km  | 460 | 8:57:32 h | ESP | 1975.0 | M | M35 | 9.432 | 238042 |
| 2618689 | 2020 | 16.02.2020 | Brunello Crossing (ITA) | 45Km | 280 | 3:31:16 h | ITA | 1992.0 | M | M23 | 0 | 142128 |
| 406842 | 2018 | 17.06.2018 | Trail Oasi Zegna (ITA) | 59Km | 101 | 6:21:03 h | ITA | 1977.0 | M | M40 | 0 | 69141 |

### 12. Athlete gender: rows using a less common spelling of the same value

Group: Categories spelled more than one way. Rows: 0 (0.00%).

0 groups. Each group lists its spellings with row counts, main spelling first (largest 15 groups by rows shown): 

No rows.

### 13. Athlete age category: rows using a less common spelling of the same value

Group: Categories spelled more than one way. Rows: 0 (0.00%).

0 groups. Each group lists its spellings with row counts, main spelling first (largest 15 groups by rows shown): 

No rows.

### 14. Athlete country: rows using a less common spelling of the same value

Group: Categories spelled more than one way. Rows: 6 (0.00%).

2 groups. Each group lists its spellings with row counts, main spelling first (largest 15 groups by rows shown): SWE (71,258) / swe (4); NED (57,558) / Ned (2)

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2156462 | 2019 | 15.06.2019 | EcoTrail of Stockholm 45 km (SWE) | 45km | 156 | 4:22:32 h | swe | 1984.0 | M | M35 | 10.284 | 724505 |
| 7342140 | 1993 | 16.10.1993 | Nacht van AV'23 (NED) | 70km | 8 | 5:58:50 h | Ned | nan | M | nan | 11705.0 | 1631855 |

### 15. Athlete gender is not M or F

Group: Categories spelled more than one way. Rows: 46 (0.00%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 73627 | 2018 | 21.01.2018 | Zhenxibao (Cinsbu) 54 km Ultramarathon (TPE) | 54km | 926 | 8:48:43 h | TPE | 1988.0 | X | nan | 6.128 | 63250 |
| 151581 | 2018 | 08.04.2018 | Cape Cod 50K Trail Race (USA) | 50km | 50 | 6:26:26 h | USA | 1999.0 | X | nan | 7.763 | 120517 |
| 291422 | 2018 | 19.05.2018 | Silver State 50 Mile (USA) | 50mi | 79 | 12:22:41 h | USA | 1975.0 | X | nan | 6.501 | 201998 |

### 16. Athlete country is not a 3-letter code

Group: Categories spelled more than one way. Rows: 6 (0.00%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2156462 | 2019 | 15.06.2019 | EcoTrail of Stockholm 45 km (SWE) | 45km | 156 | 4:22:32 h | swe | 1984.0 | M | M35 | 10.284 | 724505 |
| 2217191 | 2019 | 17.08.2019 | Ultravasan90 (SWE) | 90km | 1118 | 9:18:37 h | swe | 1984.0 | M | M35 | 9.667 | 724505 |
| 2459236 | 2019 | 28.09.2019 | Värmdö Ultra (SWE) | 60km | 83 | 5:56:00 h | swe | 1984.0 | M | M35 | 10.112 | 724505 |

### 17. Event distance/length is not one of the publisher's types (50km, 100km, 50mi, 100mi, 6h, 12h, 24h, 48h, 72h, 6d, 10d)

Group: Categories spelled more than one way. Rows: 4,007,996 (53.72%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 31 | 2018 | 06.01.2018 | Knap Trail - Forhajerska (SLO) | 63.9km | 24 | 6:19:32 h | SLO | 1985.0 | M | M23 | 10.102 | 31 |
| 32 | 2018 | 06.01.2018 | Knap Trail - Forhajerska (SLO) | 63.9km | 24 | 7:17:29 h | SLO | 1971.0 | M | M45 | 8.764 | 32 |
| 33 | 2018 | 06.01.2018 | Knap Trail - Forhajerska (SLO) | 63.9km | 24 | 7:37:12 h | SLO | 1980.0 | M | M35 | 8.386 | 33 |

### 18. Year of event before 1798 or after 2022

Group: Dates outside the stated period. Rows: 0 (0.00%).

No rows.

### 19. Last four digits of Event dates are not a year

Group: Dates outside the stated period. Rows: 0 (0.00%).

No rows.

### 20. Year in Event dates differs from Year of event

Group: Dates outside the stated period. Rows: 9,180 (0.12%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 577510 | 2018 | 31.12.2018-01.01.2019 | 24 Stunden Self-Transcendence Sri Chinmoy Smolensk (RUS) | 24h | 13 | 196.250 km | RUS | 1986.0 | M | M23 | 8.177 | 206729 |
| 577511 | 2018 | 31.12.2018-01.01.2019 | 24 Stunden Self-Transcendence Sri Chinmoy Smolensk (RUS) | 24h | 13 | 181.375 km | RUS | 1983.0 | F | W35 | 7.557 | 340584 |
| 577512 | 2018 | 31.12.2018-01.01.2019 | 24 Stunden Self-Transcendence Sri Chinmoy Smolensk (RUS) | 24h | 13 | 179.000 km | RUS | 1981.0 | M | M35 | 7.458 | 151680 |

### 21. Athlete year of birth after the Year of event

Group: Dates outside the stated period. Rows: 24 (0.00%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5036854 | 2010 | 01.08.2010 | Trail Du Tour Des Fiz (FRA) | 63km | 81 | 11:11:06 h | FRA | 2021.0 | M | nan | 5.633 | 1307694 |
| 5036908 | 2010 | 01.08.2010 | Trail Du Tour Des Fiz (FRA) | 63km | 81 | 14:19:56 h | FRA | 2021.0 | M | nan | 4.396 | 1307697 |
| 6826372 | 1950 | 09.09.1950 | South London Harriers 30 Mile (GBR) | 30mi | 1 | 3:08:50 h | GBR | 1980.0 | M | nan | 15341.0 | 892761 |

### 22. Athlete average speed is text; values that are not numbers

Group: Columns stored as the wrong type. Rows: 7,676 (0.10%).

| Row | Year of event | Event dates | Event name | Event distance/length | Event number of finishers | Athlete performance | Athlete country | Athlete year of birth | Athlete gender | Athlete age category | Athlete average speed | Athlete ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9494 | 2018 | 17.-18.03.2018 | Le Dernier Homme Debout - Andenne (BEL) | 24h | 73 | 131.400 km | BEL | 1970.0 | M | M45 | 18:00:00 | 8832 |
| 9495 | 2018 | 17.-18.03.2018 | Le Dernier Homme Debout - Andenne (BEL) | 24h | 73 | 124.100 km | BEL | 1991.0 | M | M23 | 17:00:00 | 8833 |
| 9496 | 2018 | 17.-18.03.2018 | Le Dernier Homme Debout - Andenne (BEL) | 24h | 73 | 116.800 km | FRA | 1990.0 | M | M23 | 16:00:00 | 8834 |

### 23. Athlete year of birth is a decimal number (float); values with a fraction

Group: Columns stored as the wrong type. Rows: 0 (0.00%).

No rows.

### Columns the data dictionary does not explain

The publisher (dataset-metadata_aiaiaidavid.json) lists all 13 column names with a storage type, and explains in words only: Event name (holds the country), Event dates (season can be derived), Event distance/length (the race types), Athlete ID (one number per runner) and speed (km/h). Not explained by the publisher: Year of event, Event number of finishers, Athlete performance, Athlete club, Athlete country, Athlete year of birth, Athlete gender, Athlete age category. Explanations for those come only from the re-upload by fatihyavuzz (a secondary source). Neither source explains the gender value X, or that timed races (6h, 24h, ...) record the distance covered instead of a time.

