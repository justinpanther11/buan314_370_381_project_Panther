# Postmortem evidence (course Prompt 13.1)

Counted from the record only: documentation/prompt_log.md (Entries 1 to 253), documentation/wrangling_log.md and the commit history (48 commits, 17ab0c0 to c4a2f5a). No ratings, no explanations. "E74 (Dec 7)" means prompt log Entry 74, dated December 7, 2026. All dates are 2026.

How each column was counted:

- **Prompts I gave**: the log entries filed under the task. One entry can hold several of your messages, and some hold only predictions. Every entry from 1 to 253 is counted once, under one task (4 entries fit no task and are listed at the end). Course prompt cards run for the task are named in brackets.
- **Asked again or corrected**: entries where the record shows you asking for something to be redone, re-explained or clarified, or telling the AI to change what it had done.
- **Checkpoints failed on the first try**: a run, check or verify step whose first result did not pass or had to be redone.
- **Errors of mine that you caught**: an error by the AI that the record shows came to light through your message or your run. The quotes are below the table.
- **Sent back to an earlier part**: the task made you reopen work from an earlier course part.

## The table

| Task | Prompts I gave | Asked again or corrected | Checkpoints failed on the first try | Errors of mine that you caught | Sent back to an earlier part |
|---|---|---|---|---|---|
| 1. Brainstorming research questions | 3: E12 to E14 (Nov 23) [1.1, 1.2] | 0 | 0 | 0 | 0 |
| 2. Refining the problem statements | 5: E15 (Nov 23), E16 (Nov 28), E67 to E69 (Dec 6) [1.3, 1.4] | 1: E69 (Dec 6) | 0 | 0 | 0 |
| 3. Searching for data | 1: E18 (Nov 28) [2.1] | 0 | 0 | 0 | 0 |
| 4. Checking data viability | 15: E3 (Nov 20), E4 (Nov 20), E5 to E8 (Nov 21), E9 and E10 (Nov 22), E11 (no date in heading), E17 (Nov 28), E19 to E23 (Nov 30) [2.2, 2.3, 2.4] | 1: E7 (Nov 21) | 1: E6 and E7 (Nov 21) | 3: E9 (Nov 22), E12 (Nov 23), E17 (Nov 28) | 2: E12 (Nov 23), E17 (Nov 28) |
| 5. Collecting data and recording provenance | 8: E1 and E2 (Nov 19), E26 (Nov 30), E27 and E28 (Dec 2), E29, E31 and E32 (Dec 6) [4.1, 4.2] | 1: E31 (Dec 6) | 1: E26 (Nov 30) | 2: E26 (Nov 30), E28 (Dec 2) | 0 |
| 6. Cleaning and preprocessing | 24: E34 to E45, E47, E52 to E59, E62 to E64 (all Dec 6) [5.1, 5.2, 5.3, 5.5] | 5: E38, E41, E43, E44, E59 (all Dec 6) | 3: E34, E40, E54 (all Dec 6) | 1: E55 (Dec 6) | 0 |
| 7. Building the codebook | 5: E48 to E51, E60 (all Dec 6) [5.4] | 1: E50 (Dec 6) | 1: E48 (Dec 6) | 0 | 1: E48 to E59 (Dec 6) |
| 8. Exploratory analysis | 33: E66 and E70 (Dec 6), E71 to E78 (Dec 7), E79 to E101 (Dec 9; E70 runs into Dec 7 and E101 into Dec 13) [6.1, 6.2, 6.3, 6.4] | 6: E70 (Dec 6) three times, E74 (Dec 7), E88 (Dec 9), E101 (Dec 13) | 0 | 1: E74 (Dec 7) | 1: E66 to E68 (Dec 6) |
| 9. Prototyping the visualizations | 54: E102 to E148 (Dec 13; E116 not counted here), E153 to E160 (Dec 16) [7.1, 7.2, 7.3] | 4: E109, E122, E123, E133 (all Dec 13) | 4: E104, E111, E129, E140 (all Dec 13) | 0 | 1: E118 and E119 (Dec 13) |
| 10. The interactive HTML report | 21: E149 to E152 (Dec 16), E236 to E251 and E253 (Dec 19) [7.4, 7.5, 11.1 to 11.5] | 1: E242 (Dec 19) | 1: E246 (Dec 19) | 1: E242 (Dec 19) | 0 |
| 11. Regression models | 25: E161 to E166 (Dec 16), E167 to E185 (Dec 17) [8.1 to 8.5] | 2: E163 (Dec 16), E173 (Dec 17) | 0 | 0 | 1: E162 and E163 (Dec 16) |
| 12. Version control and GitHub | 16: E24 and E25 (Nov 30), E33 and E65 (Dec 6), E186, E189, E192 and E194 (Dec 17), E198, E199, E211, E228, E230, E231 and E235 (Dec 18), E252 (Dec 19) [3.1, 3.2, 3.3 checklist] | 1: E33 (Dec 6) | 1: E25 (Nov 30) | 1: E33 (Dec 6) | 0 |
| 13. The replication package | 8: E187, E188, E190, E191, E193 and E195 (Dec 17), E196 and E197 (Dec 18) [9.1, 9.2, 9.3] | 0 | 1: E195 (Dec 17) | 0 | 0 |
| 14. The static report in LaTeX | 31: E200 to E210, E212 to E227, E229, E232 to E234 (all Dec 18) [10.1, 10.2, 10.3] | 3: E209, E211, E234 (all Dec 18) | 5: E217, E221, E222, E226, E232 (all Dec 18) | 0 | 1: E208 (Dec 18) |
| 15. Preparing the presentation | 1, part of E37 (Dec 6) | no record | no record | no record | no record |

Four entries fit no single task: E30 (Dec 6, time estimate), E46 (Dec 6, rule to stop before each sub-step), E61 (Dec 6, compact the conversation) and E116 (Dec 13, rule to ask for predictions only when they are worth it).

## What is behind each count

### 2. Refining the problem statements
- Asked again: E69 (Dec 6). You asked "so this is updated?" The record says the own-words file "had been saved from my editor at 22:27 with the old statements plus my new "Row count after cleaning" line, which replaced the AI's change from Entries 67-68", and the AI applied the change again.

### 4. Checking data viability
- Corrected: E7 (Nov 21). You asked: "wait but was there correlation over .2 from a variable we are not going to drop (like avg speed)". The AI then "Pointed out that without average speed, nothing reached 0.2 with under 24 hours in Screen B".
- Checkpoint failed: E6 and E7 (Nov 21). The correlation screen for the "under 24 hours" target: "Correlations with under 24 hours: ... None reached 0.2" (E7). It passed with new candidate targets in E8 (Nov 21).
- Errors caught:
  - E9 (Nov 22). Your question: "isn't average past race placing the same as prior ultras (or do they mean placing as in top 3 finishers?)". The log: "Corrected itself: it had said the two correlate only weakly with each other, but that pair was never checked."
  - E12 (Nov 23). Your question: "what about [Prompt 1.2] and what about [Prompt 1.3] Have we done the do this yet ?". The log: "Checked the course instructions: Part 1 (Prompts 1.1 to 1.4) had not been done. Part 1 should come before the viability scorecard (Prompt 2.4)."
  - E17 (Nov 28). Your message: "have we not logged prior prompt cards that we need to? if so, remember this prompt and we need to go in order we will come back to 2.4". The log: "Prompt 2.2 is only partly done ... Prompt 2.1 (search for candidate data sets) has not been run."
- Sent back:
  - E12 (Nov 23): Part 1 was run before Prompt 2.4.
  - E17 (Nov 28): Prompt 2.4 was saved and you went back to 2.1 and 2.2.

### 5. Collecting data and recording provenance
- Asked again: E31 (Dec 6). "i didnt understand your explanation what step are we on". The AI "re-explained in simpler words".
- Checkpoint failed: E26 (Nov 30). The first run of scripts/01_download.py stopped before the row count. It worked on the second run.
- Errors caught:
  - E26 (Nov 30), found by your run of the script: "The script then stopped with an error (TypeError) before the row count, so data\_provenance.md was not written. Cause (AI's error): the data card writes the number in bold ("contains \*\*7,461,226"), and the script's search pattern did not allow for the two asterisks."
  - E28 (Dec 2). Your question: "did you run code without me i noticed you ran commands not in the terminal so was there code i shouldve watched you run?". The log: "Three were short Python commands, run without my go".

### 6. Cleaning and preprocessing
- Asked again or corrected (all Dec 6):
  - E38: "step 16 i need all 4 options laid out and what you recommend plainly" (after you asked in E37 "would keeping them and listing as a limitation really be the recommended one?").
  - E41: "no i need a pasteable decision for every row so i can send you a prompt".
  - E43: "Dumb this down".
  - E44: "what is stage_race? what are you talking about with step 24-25".
  - E59: "if you are referring to something else be specific and brief".
- Checkpoints failed (all Dec 6):
  - E34: in the audit, "for checks #11 and #14 the example rows show the common spelling ... so they do not let me see the problem". The checks were fixed and rerun in E35.
  - E40: the script 12 run "still ranked stage-race times in step 23 ... so steps 23 to 25 need one more run".
  - E54: the script 12 run counted the Wood Splitter races as splits. It was rerun in E56.
- Error caught: E55 (Dec 6). Your message: "but it says wood splitter 9 hr which you can look up and see if this is a distance or timed race". E54 records that the split rule had caught "3 real races caught by mistake: "Wood Splitter Winter Solstice Challenge 9 Hour (USA)" 40 rows, "Wood Splitter Summer Solstice Challenge (USA)" 24, "Wood Splitter Winter Solstice Challenge 4 Hour (USA)" 1". The races were then kept out of step 28.

### 7. Building the codebook
- Asked again: E50 (Dec 6). "what do i have to do with the lebels that say undocumented in plain englsih".
- Checkpoint failed: E48 (Dec 6). The range check found "one variable is outside its stated range: avg_past_pct, 3 rows with the value 1.0000000000000002". The value was rounded in E50, and the check passed in E60: "Variables outside their stated range: none."
- Sent back: E48 to E59 (Dec 6). The codebook showed finish times "from 5.70 to 136.91 hours" (E48). That led back to cleaning (Part 5.3): split rows were removed (step 28), an 11-hour minimum was added (step 29), and scripts 12 and 13 were rerun.
  - The wrangling log shows steps 28 and 29 out of number order (step 28 right after step 15, step 29 right after step 9).
  - The commit is a6531cd (Dec 6), "Part 5.4: codebook, plus split removal and an 11-hour minimum".

### 8. Exploratory analysis
- Asked again or corrected:
  - E70 (Dec 6), three times:
    - "I feel like the questions are spread out too much like maybe you're giving me too much in the beginning and you should let me try to answer"
    - "Try again"
    - "no like all the answers for these questions goes into one entry"
  - E74 (Dec 7): "so you produced the results without my predictions beside the results?"
  - E88 (Dec 9): "(did you mean about how many runners do you think rana  100-miler?)" (two spaces as typed)
  - E101 (Dec 13): "q5 break it down more dumb it down"
- Error caught: E74 (Dec 7). Your question is quoted above. The log: "Agreed: only the three run predictions had been compared."
- Sent back: E66 to E68 (Dec 6). The EDA plan listed that "the statement's population (190,858) and row key differ from the cleaned file (183,544 rows; key athlete_id + race_id)". All three problem statements (Part 1) were updated. The commit is abe03fc (Dec 7), "statements use the cleaned row count".

### 9. Prototyping the visualizations
- Asked again or corrected (all Dec 13):
  - E109: "how would i know this" (about prediction 1).
  - E122: "just because youre critiquing it doesnt mean you have to make your mind up about which is bettee, a suggestion is respected so now run a comparison of the two charts".
  - E123: "i don't believe the shades or sizes of green really do it for me, use a diferent color pallete and show me".
  - E133: "the black line on the box and whisker plot connecting the two boxes from the circles inside of the boxes makes that plot look too busy".
- Checkpoints failed (all Dec 13):
  - E104: "the gray #a3a3a3 vs placement 0.5-0.6 differs by only 3.1 for red-weak vision (need 6)". Stripes were added in E105.
  - E111: "the label over the first bar ("n = 8,858") runs into the second bar".
  - E129: "the "Men -3.37 years" label touches the top of the not-top-half whisker".
  - E140: "the label "28.50 h, n = 12,913" runs past the left axis line".
- Sent back: E118 and E119 (Dec 13). Your sub-question 9 "What I found" in documentation/eda_plan.md (Part 6) was corrected from n = 107 to n = 96.

### 10. The interactive HTML report
- Corrected: E242 (Dec 19). See the error below.
- Checkpoint failed: E246 (Dec 19). "Fixed during checks: a share shown as 49.63% instead of 49.64% (rounding of the stored 49.635), a "-0" tick on Figure 9, and labels cut off at phone width on Figures 5, 7 and 8."
- Not counted as failed: in the E250 audit (Dec 19), both verify lists were empty. It found three other differences, which were fixed in E251.
- Error caught: E242 (Dec 19). Your message: "Issue: Figure 4 on the webpage does not match Figure 4 in my original report. The title compares zero prior ultras with 50+ prior ultras instead of showing where each age group experienced its greatest reduction in median finish time." The log: "Figure 4 was still a placeholder on the page (the 0 to 50+ title was the prototype's, in the suggested prompt), so it was built now."

### 11. Regression models
- Asked again:
  - E163 (Dec 16): "Prompt 8.1, word for word, sent again with my fixed predictive statement".
  - E173 (Dec 17): "i dont understand prediction #1".
- Sent back: E162 and E163 (Dec 16). The predictive problem statement (Part 1) was rewritten before Prompt 8.1 was run again. The request to fix it was off the record (E162).

### 12. Version control and GitHub
- Corrected, and error caught: E33 (Dec 6). Your message: "Change the message / no keep the old message just take co-authored part and I will attribute claude in the sources and be transparent on your assistance". The log: "Committed and pushed with the message shown to me, without the co-author line."
- Checkpoint failed: E25 (Nov 30). "Its push failed ("Cannot prompt because user interactivity has been disabled"), so I ran "git push -u origin main" in my own terminal".

### 13. The replication package
- Checkpoint failed: E195 (Dec 17). In the fresh-copy test, "76 match byte for byte ... 2 do not: output/figures/.gitkeep ... and documentation/data_provenance.md".

### 14. The static report in LaTeX
- Asked again (all Dec 18):
  - E209: "notepad is closed, put them back" ("saving from Notepad had overwritten three AI edits").
  - E211: "saved it, commit again" (E210: "the latest writing may not be saved yet").
  - E234: "I'll re-download it" (after E233).
- Checkpoints failed (all Dec 18):
  - E217: "The executive summary is 333 words against the course limit of 250".
  - E221: first Overleaf compile, "the 3 warnings on lines 24, 27 and 28 of main.tex".
  - E222: "27 pages ... The course aims for 10 to 14 pages before the references and appendices" (26 pages after E223; you chose to leave it in E225).
  - E226: "2 do not match" in the number audit (fixed in E227).
  - E232: the PDF copy failed (E233).
- Sent back: E208 (Dec 18). The recording row was removed from README.md (Part 9).

### 15. Preparing the presentation
- E37 (Dec 6): you asked for talking points "for me to speak on for my presentation". The AI wrote documentation/cleaning_talking_points.md. E208 (Dec 18) records that the recording requirement was dropped. No other record.

## Errors in the record that no message of yours brought to light

These are listed for completeness and are not in the counts above.

- E16 (Nov 28): "8 problems plus 1 typo (corrected from an earlier count of 7)". The record does not say who corrected it.
- E19 (Nov 30): "AI flagged its own error: screens 05 and 06 defined a race as Event name + Event dates without distance".
- E34 (Dec 6): "The script has 23 checks, not 22 as the AI first said."
- E42 (Dec 6): "Found that script 12 had ranked stage-race times in step 23, not only distance races as the plan says".
- E89 (Dec 9): "The lookup command included a flag that accepted the package sources' terms (Microsoft Store source); the AI reported this to me."
- E90 (Dec 9): "The AI also ran a one-line count of the events (21) on the processed data without asking ... it told me."
- E233 (Dec 18): "Entry 232 is wrong: the copy failed because the downloaded PDF was no longer in Downloads". Commits e2b0c34 and 97d9900 have the same message, "Add the compiled static report PDF from Overleaf".
- Duplicate entries in the prompt log, with no record of either being caught:
  - Entry 163 appears twice. The second copy drops the minus signs, for example "age 0.0991 / 0.1704" where the first has "age 0.0991 / −0.1704".
  - Entry 218 appears twice, with identical text.
