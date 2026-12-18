# Why each predictor will matter (course Prompt 8.1, "Do this")

Written by Justin before any model is fitted. One sentence per predictor: why it will matter, and which way it will push the target.

Prediction is made: when the runner signs up for the race, before it starts.

## Model 1: finish time (hours)

1. Average past placement (0 = first, 1 = last)

   * Why I believe this predictor will matter is because taking the average on how you've done over all past races will average out the reliability of that placement and grow to be stronger as the number of races increase.
   * Direction (higher average past placement → finish time goes up / down): lower avg past placement means lower finish time.
2. Age (years, in the race year)

   * Why I believe this predictor will matter is because as we have seen the median age for top half was 3 years was 43 this will provide significant information
   * Direction (older → finish time goes up / down): older you get i believe finish time went up
3. Prior ultras (count from earlier calendar years)

   * Why I believe this predictor will matter is because as you increase your # of prior ultras, your experience will increase, thus contributing to your finsh time but as we've seen before it is not 100% a cause for a faster time, avg past placement is more of a correlation but prior ultras will provide us some statistical significance.
   * Direction (more prior ultras → finish time goes up / down): more prior ultras=finish time goes down

## Model 2: top half (1 = yes, 0 = no)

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

