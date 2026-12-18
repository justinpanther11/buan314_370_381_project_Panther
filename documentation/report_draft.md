# Report draft (my words; typeset in Prompt 10.1)

Notes in [square brackets] are reminders from the course; delete them as you write.
To place a figure or table, name it where you mention it, e.g. "(Figure 5)" or "(Table: model 1 estimates)".
Figures available: fig05 finish by avg past placement; fig07 age by top half and gender; fig08 top half by prior ultras; fig09 finish by prior ultras and age; fig11 missing vs not; fig12 correlations with targets (dot chart) and fig12 correlation heat map; model1 predicted vs actual; model1 errors vs predicted; model2 predicted probability.

## Title page

[Already have:]
Justin Panther · BUAN 314-370 · University of San Diego · Fall 2026
Repository: https://github.com/justinpanther11/buan314_370_381_project_Panther
Interactive report: [to come]  Recording: [to come]

[Title, your name, course, date, and the addresses of your repository, interactive report and recording.]

## Executive summary

[At most 250 words: the problem, the data, your three main findings with numbers, what your models can and cannot predict, and what you recommend.]

## 1. Business problem

[My own words, from documentation/My own words for the descriptive, predic,prescrip.txt:]

Descriptive: The runner that wants to perform a 100 mile race will be able to see how runners finishing in the top half (as a share % of finishers) and finish time (In hours) differed in age, avg of past placement (percentile, 0=fastest, 1=slowest, fast being smaller due to faster finish times being less time), # of prior ultras, one row being an athlete_id+race_id (2 variables-composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide. When the runner sees the difference they will learn which runners were the fastest finishers and in the top half, it would let them plan how many ultras they should do and what their avg prior placement should be in order to have the lowest finish time in the 100 mile and/or being in the top half of the placers of the race

Predictive: When a runner signs up for a 100 mile race, they can use only their own history from earlier calendar years (# of prior ultras, # of prior 100 milers, avg prior placing, age) to run a regression to predict finish time in hours and to predict the yes/no target of finishing in the top half. Why this is valuable to a runner is because they can be strategic on when to tell their crew to be at specific aid stations, how to pace themselves and when to pack their light going into the night, how long until they need to charge their light on the run or swap light batteries. Why it's valuable for the yes/no target of top half is because they can choose to compete or just finish strong. One row is an athlete_id + race_id (2 variables, a composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.

Prescriptive: The runner can determine the number of ultras that should be performed before going into any 100 miler, this will minimize finish time (in hours), the limit is 5 ultras per year to avoid injury. This is valuable for a runner so they can plan accordingly and sign up for the # of ultras that the data states will bring down finish time prior to attending a 100 miler to minimize finish time. one row being an athlete_id+race_id (2 variables-composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.

[Still to write: the setting and the decision-maker; which two statements this report takes up.]

[The setting and the decision-maker; all three problem statements; which two this report takes up.]

## 2. Data

[Source and provenance in a paragraph; what one row is; size and coverage; a short table of the key variables.]

## 3. Preparing the data

[The cleaning decisions that matter, each with its reason and its effect on the row count.]

## 4. Exploratory analysis

[Organized by sub-question, not by chart type. Every figure referred to in the text and followed by what it shows, with numbers. Ends with the correlation matrix.]

## 5. Predictive models

[From documentation/predictor_reasons.md:] Prediction is made: when the runner signs up for the race, before it starts.

[The regression problem and the classification problem. For each model: the target, the predictors and why you chose them, the fitted equation, what each slope means, how well it fits, and its predictions for the cases the decision-maker cares about. For the yes-or-no model: the classification table and the share of predictions outside 0 to 1.]

### Model 1: finish time

[Why I chose each predictor, from documentation/predictor_reasons.md:]

1. Average past placement (0 = first, 1 = last)

   * Why I believe this predictor will matter is because taking the average on how you've done over all past races will average out the reliability of that placement and grow to be stronger as the number of races increase.
   * Direction (higher average past placement → finish time goes up / down): lower avg past placement means lower finish time.
2. Age (years, in the race year)

   * Why I believe this predictor will matter is because as we have seen the median age for top half was 3 years was 43 this will provide significant information
   * Direction (older → finish time goes up / down): older you get i believe finish time went up
3. Prior ultras (count from earlier calendar years)

   * Why I believe this predictor will matter is because as you increase your # of prior ultras, your experience will increase, thus contributing to your finsh time but as we've seen before it is not 100% a cause for a faster time, avg past placement is more of a correlation but prior ultras will provide us some statistical significance.
   * Direction (more prior ultras → finish time goes up / down): more prior ultras=finish time goes down

[My reading of model 1 (Prompt 8.5; cause wording and "holding the other predictors fixed" added at my request, Entries 184-185):]

1. Holding the other predictors fixed, a runner with a past average placement 0.1 higher (worse) is predicted to finish about 0.97 hours longer.
2. Holding the other predictors fixed, each additional year of age correlates with a predicted finish time increase of approximately 0.05 hours (3 minutes).
3. Holding the other predictors fixed, each prior ultra run is associated with a predicted finish time about 0.01 hours shorter, so 10 more prior ultras are associated with a predicted finish about 8 minutes faster.
4. Holding the other predictors fixed, women are predicted to finish approximately 0.72 hours faster than men.
5. The model accounts for about 10.5% of the variation in finish times (R² = 0.105) across 169,262 instances, with a typical prediction error (RMSE) of around 6.55 hours.

[Still to write: why gender is in model 1 (predictor_reasons.md has gender under model 2 only); the fitted equation and fit table are built from output/tables.]

### Model 2: top half

[Why I chose each predictor, from documentation/predictor_reasons.md:]

1. Average past placement (0 = first, 1 = last)

   * Why I believe this predictor will matter is because the average past placement shows how consistent someone ended up in the top half based off of the amount of prior ultras they participated in, the more prior ultras they completed merged with how they did, can paint a picture more and more reliably of the probability of them being in the top-half next race.
   * Direction (higher average past placement → chance of top half goes up / down): lower avg past placement correlates with chance of top half going up.
2. Age (years, in the race year)

   * Why I believe this predictor will matter is because age as it goes up has caused finish times to go up, with an R=0.10 for finish time and =-0.17 for age and top-half.
   * Direction (older → chance of top half goes up / down): the older you are the chances of being in the top half go down, it is a weak negative relationship
3. Prior ultras (count from earlier calendar years)

   * Why I believe this predictor will matter is because besides the R=-0.05 with prior ultras and finish time and =-0.002 with top-half and prior ultras, when you analyze prior ultras by groups, you see that there is a relationship. top-half share went from 38.79% at 0 prior ultras (n = 11,985) up to 53.31% at 10–24 (n = 51,141), then down to 46.74% at 50+ (n = 14,085) so this explains the almost canceled out R value.
   * Direction (more prior ultras → chance of top half goes up / down): as the number of ultras go up, the finish time and chances of top half go up in the 10-24 prior ultras range mostly but then lower when reaching 50+, so it is a curve. 
4. Gender (categorical: women compared with men)

   * Why I believe this predictor will matter is because men held 148,770 racers and females held 34,770 racers for 100 milers. With the smaller sample size, r shrinks even though men's top-half was 52.03%	, females top-half was 38.49%, a −13.55 point difference. Its important because gender moves with avg past placement r = 0.20, n = 170,630.
* Direction (women compared with men → chance of top half goes up / down): Coded 1 = female, 0 = male. with finish time: r = 0.015 (n = 183,540), with top half: r = −0.11 (n = 183,540) It's only negative for females and positive for males because males and negative for top half females because females and non-top-half was coded 1.

[My reading of model 2 (Prompt 8.5, edited the same way):]

6. Holding other predictors constant, an average past placement 0.1 higher correlates with an 11.2 percentage point decrease in predicted probability for the top half.
7. Holding the other predictors fixed, each additional year of age is associated with a 0.5 percentage point lower probability.
8. Holding the other predictors fixed, each extra prior ultra is associated with a minimally higher probability, about 0.02 percentage points.
9. Holding the other predictors fixed, women have a 2 percentage point lower predicted probability of finishing in the top half compared to men. The model achieved a 72.72% classification accuracy on 169,262 rows at the 0.5 cutoff, outperforming a baseline of 50.33% from always guessing the top half, though its performance on new runners may vary.

[Still to write: the share of predictions outside 0 to 1; the classification table is built from output/tables/model2_confusion_table.csv.]

### Scenario predictions

## 6. Findings and recommendations

[The answer to the descriptive statement, what the models add to it, and what the decision-maker should do or look at next.]

## 7. Limitations

[Evidence collected in documentation/limitations.md. My own words recorded there so far: sub-question 7 check 1, "it does not explain the age gap"; check 2, "very similar to where it does not exaplin the age gap"; sub-question 10, "everyone got slower even same races" and "the field didnt just widen".]

[Coverage, who is missing, measurement, what description cannot establish, and the fact that each model was judged on the rows it was fitted to.]

## 8. Next steps

[How the predictions could be tested and improved in BUAN 381. The prescriptive statement again: the decision, the objective, the constraint, and what further data it would need.]

## References

[The data citation is added automatically; list anything else you relied on.]

## Appendix A: Codebook

[Built from documentation/codebook.md; nothing to write.]

## Appendix B: Wrangling log

[Built from documentation/wrangling_log.md; nothing to write.]

## Appendix C: AI-use statement

I utilized Claude Code assistant for the project. I used it for prompts, drafting rough interpretations, mainly to provide visualizations on the data, the values we were comparing and interpreting, and guidance on how to properly use vocabulary to explain: the prediction for the step to come, the step results, and why I believed a variable, step, or verification step was important. I mainly used verify portions of prompt cards and reading the results of code run after the prompt card. Once I witnessed the verification step was executed, and witnessed no errors or hidden steps the AI assistant might've taken, only then would I proceed to the next step.
