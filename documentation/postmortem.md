# Postmortem: the AI assistant as a partner

|Task|Rating|Evidence|What I had to supply or catch|
|-|-|-|-|
|Brainstorming research questions|Strong partner|Entry 13: The AI provided 8 potential ideas and helped me with the viability portion|I selected a topic that interested me and thought of the practicality to the runner.|
|Refining the problem statements|Useful with supervision|Entry 16: The AI evaluated many rough drafts of the Descriptive, Prescriptive, and Predictive problem statements.|I verified that the statements reflect the decision-maker (runner).|
|Searching for data|Strong partner|Entry 18: The AI identified 6 sources.|I opened the sources to verify them.|
|Checking data viability|Useful with supervision|Entry 6-8: The under 24HR target failed viability check, but then we tested top half as the target and it passed.|I reconsidered the original target even though it was of interest to me. Finding a replacement that was still useful was important.|
|Collecting data and recording provenance|Left more to be desired|Entry 26 The download script crashed|Identified the script didn't work and used AI to troubleshoot.|
|Cleaning and preprocessing|Useful with supervision|Entries 54-59 and 64: The codebook step showed split rows and impossible finish times, so we went back and added cleaning steps 28 and 29. After that, the dataset passed all 26 validation tests.|I had to think about which decisions were reasonable and what I wanted to take out.|
|Building the codebook|Useful with supervision|Entry 48-60: The codebook values outside of the range, which we had to further clean.|I had to question whether finish times were realistic for 100-milers based on the world record currently.|
|Exploratory analysis|Useful with supervision|Entry 76:Calculations performed in excel matched the AIs result, verified by me.|Verified calculations and ensured that the interpretations were based on data and speculating and presuming.|
|Prototyping the visualizations|Useful with supervision|Entry 104,111,129, \& 140: Figures required additional corrections after development, requesting recommendations, etc.|Reviewed figures, identify what wasn't consistent or what wasn't aesthetically pleasing to the eye, what did and didn't flow.|
|The interactive HTML report|Strong partner|Entry 250: Webpage audit found no mismatch numbers, interactive visuals worked.|Had to specify interactions with the chart and then we did a side by side as a final check before commiting and pushing.|
|Regression models|Useful with supervision|Entry 170: Calculations matched results of regression.|Selected predictors that were meaningful and interpret the model.|
|Version control and GitHub|Left more to be desired|Entry 25: The AI attempted to make changes, and there was failure, so I pushed them myself.|Verified repo contained correct and recent files.|
|The replication package|Strong partner|Entry 188: Master script successfully completed all 28 steps.|Reviewed replication package and verified that files reproduced what they were supposed to.|
|The static report in LaTeX|Useful with supervision|Entry 226: The number audit did identify 2 discrepancies with numbers in the report.|Reviewed the report for accuracy and critique the findings for consistency.|
|Presentation|N/A|N/A|N/A|



**1:**
When it came to automation, coding and producing the HTML report, the AI was a very strong partner. The tasks had clear instructions and findings that could be verified. Entry 188: All 28 steps in script ran successfully. Entry 250: The HTML passed the audit with no external dependencies. When I gave AI specific guideline the stay in, and limitation, it worked very well. Having the results solid results made it simple to verify if the AI executed based off my intention.

###### 2:

When it came to provenance, and data cleaning, the AI fell short. The download script crashed in Entry 26, and I had to troubleshoot the issue. Later we ran into data issues that made me revisit cleaning. I went back and reviewed supposedly finished work which took unexpected amounts of time. I learned I cannot move on until everything is quality checked, or else you'll have to go back and start the follow on steps again.

###### 3:

I noticed that there was an error in the HTML report figure 4, this was Entry 242. The title on the webpage compared zero prior ultras with 50+ prior ultras instead of the age groups in my static report, and the figure itself had not been built yet. The missing observation count of 169,262 in the table 5 caption was one error that I almost overlooked. This was discovered in the audit, which is why it is so important to verify information.



###### 4:

**EARLY PROMPT**
ENTRY 108 - December 13, 2026 - Part 7: Prompt 7.2, the figure for sub-question 5

My prompt (course Prompt 7.2, word for word): Context: Sub-question \[5]: \[Two at a time (numeric by numeric): do runners with a lower (faster) average past placement finish in fewer hours?]. The finding, in my words: \[Median finish time rose from 22.16 h for the best tenth of past placement (n = 8,858) to 29.60 h for the worst (n = 2,620). It climbed steeply up to the 0.4–0.5 tenth (28.14 h) and then flattened.]. The comparison the reader should see first is \[the best tenth (0.0–0.1) against the worst tenth (0.9–1.0)].

Ask: Make a figure that shows \[median finish\_hours for each tenth of avg\_past\_pct] as a \[bar chart]. Add it to the figures script and save it in output/figures as both PNG and PDF, 6.5 inches wide, numbered to match the sub-question.

Constraints: Use my finding sentence as the title. Take axis labels and units from the codebook. Add a caption with the source and the number of rows. Load the project style. Draw from the processed data only.

Verify: Print the summary table behind the figure so I can check the picture against the numbers. List which variable is mapped to each axis, color, size, shape and panel, and the type of each variable.



What the AI did:
\* There was no figures script yet, so the AI wrote scripts/23\_figures.py. It loads the project style (scripts/project\_style.py), reads only data/processed/hundred\_mile\_finishes.csv, takes the labels and units from documentation/codebook.md, and cuts avg\_past\_pct into the same tenths as scripts/18\_explore.py.
\* Figure 5: bar chart of median finish\_hours for each tenth of avg\_past\_pct, bars in the fixed placement colors (blue for 0.0-0.5, red for 0.5-1.0), the y axis starting at 0. Only the best and worst tenths carry a value label (median and n), so the reader sees that comparison first. Title: my finding sentence. Caption: data source and the number of rows shown. Saved as output/figures/fig05\_finish\_by\_avg\_past\_placement.png and .pdf, 6.5 inches wide.
\* The script prints the summary table behind the figure and saves it as output/tables/fig05\_summary.csv.
\* Tested on the made-up file in the scratch folder. The AI did not run it on the real data.
Files changed: scripts/23\_figures.py (new), documentation/prompt\_log.md
Notes:



**LATE PROMPT:**

ENTRY 238 - December 19, 2026 - Part 11: Prompt 11.3, Figure 3 rebuilt in the page



My prompt (word for word):

Context: Figure \[3] of my report shows \[share of finishers in the top half by number of prior ultras]; the prototype is in output/figures. In the page it will be \[NTERACTIVE: the runners can explore the relationship between experience and performance the reader can hover over each bar to see the number of prior ultras, percentage of top half and number of observations in that group]. Its data are already in the page's data block.



Ask: Rebuild this figure in its placeholder using the page's own CSS and JavaScript, so that it shows the same data in the same form as the prototype, and add the interaction if one is planned. Give it a title that states my finding: \[Top-half finish rates peak at 10-24 prior ultras before declining], with labeled axes, units, a legend and a caption with the source and the number of rows. x axis: # of prior ultras completed, y-axis: share of finishers in the top half (%), legend: dark green will be highest share, and a dashed line represents overall top share half of 49.47%

Caption: Source: The Big Dataset of Ultra-Marathon Running (Kaggle, aiaiaidavid), processed file hundred\_mile\_finishes.csv, based on 183,540 race finishes with a known top-half value



Constraints: No charting library and no image file. Any text shown on hover uses the codebook labels and units with sensibly rounded numbers, never raw variable names. Same colors as the prototype. Change nothing else on the page.



Verify: Show the prototype and the page version side by side. Tell me three values to read off the page version and what each should be, taken from the processed data and not from the page.



What the AI did: replaced the Figure 3 placeholder in docs/index.html with a bar chart drawn as SVG by the page's own JavaScript from the data block (fig08): same form and colors as the prototype (light olive bars, the highest share in dark olive, values on the bars, dashed all-finishers line, the +14.52 and -6.57 point brackets, finishers under each group, bars from 0). Added Justin's title, axis titles, a legend (share, highest share, dashed all-finishers line at 49.47%) and caption (with the figure name in front and the rows filled from the data block). Hover, tap or keyboard focus on a bar shows a box with the codebook label and unit for prior ultras, the share in the top half to 2 decimals and the finishers in the top half of the group's total. At phone width the in-chart all-finishers label is left to the legend and the axis note wraps. Checked in the browser pane: no console errors, no sideways scrolling at 375 px. Made a side-by-side image of the prototype and the page version (scratch/fig3\_side\_by\_side.png, not on GitHub). Gave three values to check, from output/tables/fig08\_summary.csv (written from the processed data by scripts/23\_figures.py).



Files changed: docs/index.html, documentation/prompt\_log.md



Notes:

\-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

###### 4(cont.):

My prompts became more and more specific and organized as I navigated through the project. I depended more on the AI in the beginning of the project until I was more sure of myself to finish a task. Afterward, I started to give precise guidelines and limitations, and finally verification. For example, I provided the axes, units, captions and colors when making a figure for the HTML. I ensured the AI wasn't doing needless tasks so I restricted tasks and provided handwritten constraints on top of the instructor provided prompts.



###### 5:



I think I could independently formulate problem statement, recognize important variables, make good exploratory questions, and describe the results and limitations of multiple regression models. Excel is another tool I am familiar with that I could use to aid in these skills listed. Writing Python, automating many processes, and creating HTML, CSS and JavaScript visuals would require the AI assistant to do the heavy lifting. I would need to learn these procedures step by step and it would higher the barrier to entry significantly for data analysis personally. I understand the distinction between writing code for analytical purposes and interpretation (what to look at, ensuring to include numbers in interpretations, etc.) of the analytical commands thanks to this project.



###### 6:

Do not assume that AI is right all of the time because it delivers prompt, confident answers. The clearer your instructions are, the more effective the LLM will execute. Independently verify results and ensure your interpretations provide numbers from the data to ensure you aren't improvising your interpretation based off presumption. Use AI as a tool to help you understand what you're doing. Give yourself plenty of time with these projects as they are time consuming and as you dedicate that time, you will truly learn more than someone who is rushing.

