# Report draft (my words; typeset in Prompt 10.1)

Notes in \[square brackets] are reminders from the course; delete them as you write.
To place a figure or table, name it where you mention it, e.g. "(Figure 5)" or "(Table: model 1 estimates)".
Figures available: fig05 finish by avg past placement; fig07 age by top half and gender; fig08 top half by prior ultras; fig09 finish by prior ultras and age; fig11 missing vs not; fig12 correlations with targets (dot chart) and fig12 correlation heat map; model1 predicted vs actual; model1 errors vs predicted; model2 predicted probability.

Title page
Justin Panther · BUAN 314-370 · University of San Diego · Fall 2026
Repository: https://github.com/justinpanther11/buan314\_370\_381\_project\_Panther
Interactive report: \[to come]



## Executive summary

This project is for a runner that just signed up for a 100mile race. They may want to know what their finish time could be, or if they are going to finish in the top half of the race. Those are exactly the two targets; finish time being the numeric target and top-half being the yes-or-no target. We created columns based on broader data with smaller r value. For example I created 'avg\_past\_pct', 'finish\_hours', 'race\_pct', 'top\_half', 'prior\_ultras', 'prior\_100s', 'age', 'female', 'race\_size', 'distance\_mi' and 'race\_kind'. When regressing on data, Rows missing any value a model needed were left out of the model fits, not removed from the data: 14,282 of 183,544 rows, leaving 169,262 for both models. The values that could be missing were finish time or top half (the targets), average past placement, and age. Finding 1 was avg past placement associating the strongest with top-half, r=-0.51 (n=170,627). Avg\_past\_pct and finish time were r=0.31 (n=170,627). Finding 2 was the age gap with top half finishes. The median top half age was 41 (n=89,821) and non top half median age was 44 (n=91,142), a 3 year gap. Finding 3 was the top half share associated with prior ultras, r value was almost exactly zero being at -0.002, but interestingly, in groups, 0 prior ultras(n=11,985) went from 38.8% to 53.3% in the 10-24 prior ultras group(n=51,141), back down to 46.7% in the 50+ prior ultras group(n=14,085). The weakest association top half and prior ultras at r=-0.002(n=183,540). My model can predict what is in its data range, but cannot predict first-timers, because they have no avg past pct. Model 1 explain only 10.5% of variation in finish time.  we narrowed our scope to 100mile races from the wider lens of all ultramarathons totaling 7.5 million raw observations, narrowing to 183,544 observations between 1870-2022. Model 1 R² = 0.105 with RMSE ≈ 6.55 h. Model 2 is 72.7% accurate vs. a 50.3% baseline, when guessing yes every time, judged on the same rows it was fit to.





## 1\. Business problem



These are my three problem statements relating descriptive, prescriptive, and predictive analytics:

Descriptive: The runner that wants to perform a 100 mile race will be able to see how runners finishing in the top half (as a share % of finishers) and finish time (In hours) differed in age, avg of past placement (percentile, 0=fastest, 1=slowest, fast being smaller due to faster finish times being less time), # of prior ultras, one row being an athlete\_id+race\_id (2 variables-composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide. When the runner sees the difference they will learn which runners were the fastest finishers and in the top half, it would let them plan how many ultras they should do and what their avg prior placement should be in order to have the lowest finish time in the 100 mile and/or being in the top half of the placers of the race

Predictive: When a runner signs up for a 100 mile race, they can use only their own history from earlier calendar years (# of prior ultras, # of prior 100 milers, avg prior placing, age) to run a regression to predict finish time in hours and to predict the yes/no target of finishing in the top half. Why this is valuable to a runner is because they can be strategic on when to tell their crew to be at specific aid stations, how to pace themselves and when to pack their light going into the night, how long until they need to charge their light on the run or swap light batteries. Why it's valuable for the yes/no target of top half is because they can choose to compete or just finish strong. One row is an athlete\_id + race\_id (2 variables, a composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.



Predictive: When a runner signs up for a 100 mile race, they can use only their own history from earlier calendar years (# of prior ultras, # of prior 100 milers, avg prior placing, age) to run a regression to predict finish time in hours and to predict the yes/no target of finishing in the top half. Why this is valuable to a runner is because they can be strategic on when to tell their crew to be at specific aid stations, how to pace themselves and when to pack their light going into the night, how long until they need to charge their light on the run or swap light batteries. Why it's valuable for the yes/no target of top half is because they can choose to compete or just finish strong. One row is an athlete\_id + race\_id (2 variables, a composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.



Prescriptive: The runner can determine the number of ultras that should be performed before going into any 100 miler, this will minimize finish time (in hours), the limit is 5 ultras per year to avoid injury. This is valuable for a runner so they can plan accordingly and sign up for the # of ultras that the data states will bring down finish time prior to attending a 100 miler to minimize finish time. one row being an athlete\_id+race\_id (2 variables-composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.

## 2\. Data

We found the data on Kaggle, labeled "The big dataset of ultra-marathon running". One row is an ultra-marathon race record from 1,641,168 unique athletes, athlete are "named" by their athlete\_id. If someone participated in 5 races over different years, then the corresponding record will have his unique athlete\_id to preserve vital information.

## 3\. Preparing the data

I started with the raw file, from there i removed 50 exact duplicate rows, bringing our raw count from 7,461,195 to 7,461,145. Next, I removed 190,327 "split" rows, which are times taken partway through longer timed races (i.e.. 6,12,24,48 HR races); bringing the row count from 7,461,145 to 7,270,818. This is important because if we kept these rows, we would be double-counting, these aren't races on their own. Third, kept only 100-mile race, minus 97 rows where one ID appeared twice in a race, bringing our row count from 7,270,818 to 183,544. Every runner's history (prior ultras,avg past, pct, etc) was built from the cleaned 7,270,818 rows. I counted 100-mile races between 99 and 101 miles. This is a strict parameter and I could've been more lenient, but I decided I had enough observations to be particular on what I constituted as a 100-miler. I dropped avg speed because data leakage would occur and finish time would be available. Bad values I marked as missing, 228 had zero finish times. 4 finished under 11 HRs, faster than the fastest 100 miler ever run. 322 had impossible birth years. I remarked all these as missing. Runners in 24HR races cannot be analyzed for this due to having the ability to stop racing anytime you like and still finishing the race and having a finish time. First timers have no avg past pct and it wasn't filled in. So 12,914 rows are missing.

## 4\. Exploratory analysis

Sub-question 1. 100-mile finish times have a median of 27.91 hours and a mean of 28.72 hours (n = 183,540), ranging from 11.2 to 82.4 hours with a long right tail: 9,337 finishes are unusually slow. 49.47% of finishers (90,791 of 183,540) are in the top half of their race.

Sub-question 2. Finishers have a median age of 43 and a mean of 42.88 (n = 180,967; 2,577 missing, 1.40%). Ages range from 10 to 90, the middle half is 36 to 49, and 698 finishers are unusually old (above 68.5).

Sub-question 3. Finishers bring a median of 9 prior ultras and a mean of 17.67 (n = 183,544; none missing). The middle half is 3 to 21 and the maximum is 1,454. 11,986 finishers (6.53%) have 0 prior ultras; the 99th percentile is 130, and 14,546 are unusually high (above 48).

Sub-question 4. Average past placement has a median of 0.4386 and a mean of 0.4444 (n = 170,630; 12,914 missing, 7.04%). It ranges from 0.0018 to 1, the middle half is 0.27 to 0.61, and there are no unusual values.

Sub-question 5. Runners with a lower (better) average past placement finished faster (Figure 5): r = 0.31 (n = 170,627), and the median finish time rises from 22.16 hours in the best tenth (n = 8,858) to 29.60 hours in the worst (n = 2,620). Since avg past pct doesn't know how many prior ultras someone has done, just to record the average, depending on the amount of prior ultras that this statistic is based off of will determine how solid or shaky this can be. With r=0.31 this is a moderately strong association with finish time.



Sub-question 6. Finish time barely moves with the number of prior ultras overall: r = −0.05 (n = 183,540). My interpretation is that this is due to prior ultras not being associated with how you place; you can be a "back of the pack" runner that has completed 10-24 ultras. 10-24 prior ultras has more association with finishing in the top-half than it does your finish time.



Sub-question 7. Top-half finishers were younger (Figure 7): median age 41 (n = 89,821) against 44 for the rest (n = 91,142). The gap holds for men (41 against 45) and for women (40 against 43). Checking whether experience explains it, "it does not explain the age gap"; checking by gender, the difference between men and women is "very similar to where it does not explain the age gap". My take is that younger racers may just have a physical acuity that dominates the 3 year age gap.



Sub-question 8. The share in the top half rises with prior ultras and then falls (Figure 8): 38.79% at 0 prior ultras (n = 11,985), a peak of 53.31% at 10–24 (n = 51,141), and 46.74% at 50 or more (n = 14,085). My take is that experience is gained to where racers naturally fall in the top half more often, but due to not placing, on avg, closer to 1st place, purely prior ultras cannot associate strongly with top-half at all #'s of prior ultras.



Sub-question 9. The drop in median finish time with more prior ultras is largest for younger runners and nearly gone for the oldest (Figure 9): under 30, from 28.38 hours at 0 prior ultras to 25.11 hours at 25–49 (a 3.27-hour drop); 30–39, 28.28 to 25.63 hours (2.65); 40–49, 28.62 to 26.84 hours (1.78); 50–59, 28.85 to 28.17 hours (0.68); 60 and over, 28.99 to 28.85 hours (0.14).



Sub-question 10. The median finish time rose from 23.30 hours in the 1980s to 28.78 hours in the 2020s. "everyone got slower even same races", and "the field didn't just widen". My take is that races developed over time to require safer routes, safer culture was standardized. This median finish time has lengthened across older races over time as well as newer races that have came out since, this is not a new race phenomenon.



Sub-question 11. Finishers missing an average past placement were less often in the top half (Figure 11): 38.88% (n = 12,913) against 50.27% (n = 170,627). Finishers missing an age: 37.64% (n = 2,577) against 49.64% (n = 180,963). With avg past pct explaining a strong association with finish time and top half placement, I understand why there's a correlation with missing values in avg past pct and top half finishing.



Sub-question 12. Of the variables that are not built from each other, average past placement and top half move together most strongly, r = −0.51 (n = 170,627) (Figure 12, the correlation matrix).



## 5\. Predictive models

\[From documentation/predictor\_reasons.md:] Prediction is made: when the runner signs up for the race, before it starts.

\[The regression problem and the classification problem. For each model: the target, the predictors and why you chose them, the fitted equation, what each slope means, how well it fits, and its predictions for the cases the decision-maker cares about. For the yes-or-no model: the classification table and the share of predictions outside 0 to 1.]

### Model 1: finish time

1. Average past placement (0 = first, 1 = last)

   * Why I believe this predictor will matter is because taking the average on how you've done over all past races will average out the reliability of that placement and grow to be stronger as the number of races increase.
   * Direction (higher average past placement → finish time goes up / down): lower avg past placement means lower finish time.
2. Age (years, in the race year)

   * Why I believe this predictor will matter is because as we have seen the median age for top half was 3 years was 43 this will provide significant information
   * Direction (older → finish time goes up / down): older you get i believe finish time went up
3. Prior ultras (count from earlier calendar years)

   * Why I believe this predictor will matter is because as you increase your # of prior ultras, your experience will increase, thus contributing to your finish time but as we've seen before it is not 100% a cause for a faster time, avg past placement is more of a correlation but prior ultras will provide us some statistical significance.
   * Direction (more prior ultras → finish time goes up / down): more prior ultras=finish time goes down

4\. Gender: Women's mean finish is 28.94 h (n = 34,770), men's is 28.67 h (n = 148,770). I added gender to the finish-time model for two reasons: to keep both models using the same predictors, and to separate what gender accounts for from what average past placement accounts for when comparing to finish times, since the two move together (r = 0.20, n = 170,630). Even though gender's own association with finish time is small (r = 0.015, n = 183,540), holding it fixed changed the picture: women's raw mean finish time was 0.27 hours slower than men's, but with the other predictors held fixed, the model puts women 0.72 hours faster.



1. Holding the other predictors fixed, a runner with a past average placement 0.1 higher (worse) is predicted to finish about 0.97 hours longer.
2. Holding the other predictors fixed, each additional year of age correlates with a predicted finish time increase of approximately 0.05 hours (3 minutes).
3. Holding the other predictors fixed, each prior ultra run is associated with a predicted finish time about 0.01 hours shorter, so 10 more prior ultras are associated with a predicted finish about 8 minutes faster.
4. Holding the other predictors fixed, women are predicted to finish approximately 0.72 hours faster than men.
5. The model accounts for about 10.5% of the variation in finish times (R² = 0.105) across 169,262 instances, with a typical prediction error (RMSE) of around 6.55 hours.

### 

### Model 2: top half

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



6. Holding other predictors constant, an average past placement 0.1 higher correlates with an 11.2 percentage point decrease in predicted probability for the top half.
7. Holding the other predictors fixed, each additional year of age is associated with a 0.5 percentage point lower probability.
8. Holding the other predictors fixed, each extra prior ultra is associated with a minimally higher probability, about 0.02 percentage points.
9. Holding the other predictors fixed, women have a 2 percentage point lower predicted probability of finishing in the top half compared to men. The model achieved a 72.72% classification accuracy on 169,262 rows at the 0.5 cutoff, outperforming a baseline of 50.33% from always guessing the top half, though its performance on new runners may vary.

Model 2's predicted probabilities ranged from −0.27 to 1.11; 4,195 predictions (2.48%) fell below 0 and 1,706 (1.01%) above 1, out of 169,262. They were reported as the model gave them, not capped

### Scenario predictions

All four cases are inside the range of the data (Table: scenario predictions). Case 1, a newer ultrarunner (average past placement 0.15, age 28, 1 prior ultra, male): 25.32 hours, 0.91 chance of the top half. Case 2, an experienced runner (0.30, 40, 15, female): 26.44 hours, 0.66. Case 3, a veteran (0.45, 55, 60, male): 28.73 hours, 0.45. Case 4, a repeat 100-mile winner (0.23, 44, 7, female): 26.11 hours, 0.72.

My take is:

Case I:

Despite having only one ultra under their belt, the runner has the fastest predicted time for finishing. This is also not surprising due to younger age,  and strong avg prior placement.



Case II:

The runner has more experience than Case I but slower predicted finish time and lower top half probability.



Case III:

Most ultras but slowest predicted finish time and lowest top half probability, experience is not translating to best performer.



Case IV:

Repeat 100-mile winner, second fast predicted finish and second highest top half probability. 



## 6\. Findings and recommendations

Findings:(Descriptive)

Average prior pct was the strongest association of performance. Runners with better historical placement generally had faster finish times and they had a better chance of finishing in the top half. Runners in the best tenth of avg past pct had a median finish time of 22.16 hours, compared to 29.60 hrs for the worst tenth. That is a difference of 7.44 hrs. Ag ehad a weaker relationship with performance. Top half finishers had a median age of 41, compared to 44 for non top half. The number of prior ultras had almost no linear correlation with top half placing, the relationship was non-linear. The relationship was by group: 0 prior ultras(38.79% top half), 10-24 prior ultras(53.31% top half), and 50+ prior ultras(46.74% top half).

Findings (Predictive):

Average prior placement and finish time: 0.97 hours slower

Avg prior pct and top half:              11.2 percentage points lower



Age and finish time:                     0.05 hours slower

Age and top half:           	         0.5 percentage points lower

Number of prior ultras:                  Association with top half and finish time negligible



Model 1 R^2=0.105, RMSE 6.55 hours, model explained 10.5% of the variation in finish times. There is a high prediction error, which could limit how useful it is to the end user.

Model 2 accuracy is 72.7%, with a baseline accuracy of 50.3%, that is a 22.4 percentage point increase, or a 44.53% growth of accuracy! Model 2 shows a significant imporvement and could help runners establish goals (i.e. whether they should compete or more so participate in the race).

Both models have limitations when predicting finish times and top half for runners with zero prior ultras.



Recommendations:

Runners should focus on their avg past pct, rather than focusing on the number of ultras they complete. With an RMSE of 6.55 hrs, it provides limited accuracy on finish time, and on when you will arrive to aid stations. Runners should use predicted finish times for general planning and also look at historical split times for aid stations, this should give helpful insight to crews that must be at different aid stations support the runner while also providing the right gear at the right station (i.e. headlamp, rain jacket, warming layers).



## 7\. Limitations

* Age gap (sub-question 7): top-half finishers were about 3 years younger, and the data cannot say why. Checking experience, "it does not explain the age gap"; checking gender, it is "very similar to where it does not explain the age gap". Top half finishers were three years younger than bottom half finishers. After examining prior ultras and gender, neither appears to explain the age gap. The data I have available cannot establish why younger runner performed better than older runners. 
* Finish times over time (sub-question 10): the median rose from 23.30 hours in the 1980s to 28.78 hours in the 2020s, and the data cannot say why: "everyone got slower even same races" and "the field didn't just widen". 

Coverage: The dataset covers 183,544 recorded 100-mile finishes from 1870-2022 in the world. 

Missing: Runners who did not finish their races are not included in the dataset. Although the dataset contains 11,986 finishers with zero prior ultras, these observations were excluded from the predictive models because they did not have an average prior placement.

Measurement: A single athlete\_id may be associated with 2 different individuals, which would affect the accuracy of prior race experience.

Causation: We have identified relationship in this project, not cause and effect.

Both predictive models were evaluated on the same 169,262 observations they were fitted on, meaning their performance may be worse when predicting outcomes for new runners.

## 8\. Next steps

The enxt step would be to do a prescriptive analysis to see how many ultramarathons a runner should complete before participating in a 100-mile race to minimize their finish time. The analysis would see how prior ultras , age, avg past pct, and prior 100's affect their finish time. We would have to include the number of ultras to complete before the race, with minimizing (optimizing) predicted finish time, with completing no more than 5 ultras per year. Even though descriptive analytics found that 10-24 prior ultras had the highest top half pct, it doesn't explain everything and it is not proof that completing this many will lead to a lower finish time. There are a lot more factors to consider.

Ultimately we could try to test this model on a separate dataset and see how good it does at predicting future 100-milers.





## References

\[The data citation is added automatically; list anything else you relied on.]

## Appendix A: Codebook

\[Built from documentation/codebook.md; nothing to write.]

## Appendix B: Wrangling log

\[Built from documentation/wrangling\_log.md; nothing to write.]

## Appendix C: AI-use statement

I utilized Claude Code assistant for the project. I used it for prompts, drafting rough interpretations, mainly to provide visualizations on the data, the values we were comparing and interpreting, and guidance on how to properly use vocabulary to explain: the prediction for the step to come, the step results, and why I believed a variable, step, or verification step was important. I mainly used verify portions of prompt cards and reading the results of code run after the prompt card. Once I witnessed the verification step was executed, and witnessed no errors or hidden steps the AI assistant might've taken, only then would I proceed to the next step.

