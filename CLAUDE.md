# Project rules

This is a course project in exploratory data analysis (BUAN 314-370). I am the analyst and decision-maker. You write the code; I run it. I am not a programmer, so explain what you did in plain English.

## Running code (my rule; stricter than the course template)
- Never run analysis code without my explicit go. Write the script, explain each line in plain English, ask me to predict the output only when the prediction is worth it for learning or exam prep (say so when it is; skip it for reruns that only redraw), then give me the command and I run it in my terminal. Read the output from my terminal when I say "done".
- Setup commands I have asked for in a prompt (for example Git and GitHub steps) may be run by you, explaining each step in one plain sentence.

## Tools
- Language: Python for all data work, analysis, models and figures. Do not switch languages.
- Visualizations are prototyped with any plotting library in Python. The finished versions are saved by the numbered scripts, and those files are the ones used in the LaTeX report and in the slides. Quick trials go in the scratch folder.
- The HTML report shows the same visualizations, rebuilt in its own CSS and JavaScript. Do not paste image files into it.
- The static report is LaTeX, compiled in Overleaf.
- The interactive report is one hand-written HTML file with its CSS and JavaScript inside it. No page generators, no notebooks exported to HTML, no libraries loaded from the web.
- Use paths relative to the project folder. Set a seed wherever anything is random.

## Data
- Never change, rename or delete anything in data/raw.
- Every change to the data happens in a numbered script in scripts/, never by hand and never in a one-off command.
- Never drop rows, drop columns, fill in missing values or recode categories unless I have approved that specific step.

## Documentation (do this without being asked)
- After any step that changes rows or columns, add a row to documentation/wrangling_log.md: step number, what changed, why, rows before, rows after, script name.
- Whenever a variable is created, renamed or recoded, update documentation/codebook.md.
- After each prompt, add an entry to documentation/prompt_log.md: date, my prompt as I wrote it, a one-line summary of what you did, the files you changed.
- The prompt log is plain text, no markdown symbols (bullets are fine). Record my prompts and predictions word for word. Never write my interpretations; leave the "Notes:" lines for me. Do not log comments I mark as offline.
- Take variable definitions from the source's data dictionary. If something is undocumented, write UNDOCUMENTED. Do not guess.

## Models
- Models are ordinary linear regressions only, fitted on all rows of the processed data. That includes the classification problem, which uses a linear probability model. Do not use any other kind of model. Do not split the data or choose variables automatically.

## Results
- Report numbers and where you saved them. Give the count behind every average and percentage.
- Do not interpret findings or write conclusions for me unless I ask. If I ask for your view, label it as yours.

## How to answer me
- Number the answers when I ask several questions.

## Git and safety
- Ask before installing software, deleting any file, or creating anything on GitHub.
- No passwords, keys or personal information in any file.
- Keep the raw data files (over 50 MB) and documentation/course_instructions.txt off GitHub. Before every commit, list any file over 50 MB and leave it out.
- When a step is finished and checked, commit with a message that says what changed and why, then push. Never rewrite history.
- At the end of every course part, and whenever I stop for the day (or say "let's sync up"), run the end-of-session checklist (course Prompt 3.3): list every file created or changed since the last commit; check that the wrangling log, codebook and prompt log reflect the work and fix any gaps; show me the commit message; commit and push; confirm GitHub holds the same commit as my computer.
