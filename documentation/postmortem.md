# Postmortem: the AI assistant as a partner

|Task|Rating|Evidence|What I had to supply or catch|
|-|-|-|-|
|Brainstorming research questions|Strong partner|Entry 13: The AI provided 8 potential ideas and helped me with the viability portion|I selected a topic that interested me and thought of the practicality to the runner.|
|Refining the problem statements|Useful with supervision|Entry 16: The AI evaluated many rough drafts of the Descriptive, Prescriptive, and Predictive problem statements.|I verified that the statements reflect the decision-maker (runner).|
|Searching for data|Strong partner|Entry 18: The AI identified 6 sources.|I opened the sources to verify them.|
|Checking data viability|Useful with supervision|Entry 6-8: The under 24HR target failed viability check, but then we tested top half as the target and it passed.|I reconsidered the original target even though it was of interest to me. Finding a replacement that was still useful was important.|
|Collecting data and recording provenance|Left more to be desired|Entry 26 The download script crashed|Identified the script didn't work and used AI to troubleshoot.|
|Cleaning and preprocessing|Useful with supervision|Entry 64: The dataset after cleaning passed the validation tests, but we needed to do additional cleaning afterwards.|I had to think about which decisions were reasonable and what I wanted to take out.|
|Building the codebook|Useful with supervision|Entry 48-60: The codebook values outside of the range, which we had to further clean.|I had to question whether finish times were realistic for 100-milers based on the world record currently.|
|Exploratory analysis|Useful with supervision|Entry 76:Calculations performed in excel matched the AIs result, verified by me.|Verified calculations and ensured that the interpretations were based on data and speculating and presuming.|
|Prototyping the visualizations|Useful with supervision|Entry 104,111,129, \& 140: Figures required additional corrections after development, requesting recommendations, etc.|Reviewed figures, identify what wasn't consistent or what wasn't aesthetically pleasing to the eye, what did and didn't flow.|
|The interactive HTML report|Strong partner|Entry 250: Webpage audit found no mismatch numbers, interactive visuals worked.|Had to specify interactions with the chart and then we did a side by side as a final check before commiting and pushing.|
|Regression models|Useful with supervision|Entry 170: Calculations matched results of regression.|Selected predictors that were meaningful and interpret the model.|
|Version control and GitHub|Left more to be desired|Entry 25: The AI attempted to make changes, and there was failure, so I pushed them myself.|Verified repo contained correct and recent files.|
|The replication package|Strong partner|Entry 188: Master script successfully completed all 28 steps.|Reviewed replication package and verified that files reproduced what they were supposed to.|
|The static report in LaTeX|Useful with supervision|Entry 226: The number audit did identify 2 discrepancies with numbers in the report.|Reviewed the report for accuracy and critique the findings for consistency.|
|Presentation|N/A|N/A|N/A|



1. &#x20;When it came to automation, coding and producing the HTML report, the AI was a very strong partner. The tasks had clear instructions and findings that could be verified. Entry 188: All 28 steps in script ran successfully. Entry 250: The HTML passed the audit with no external dependencies. When I gave AI specific guideline the stay in, and limitation, it worked very well. Having the results solid results made it simple to verify if the AI executed based off my intention. 
2. When it came to provenance, and data cleaning, the AI fell short. The download script crashed in Entry 26, and I had to troubleshoot the issue. Later we ran into data issues that made me revisit cleaning. I went back and rviewed supposedly finished work which took unexpected amounts of time. 



