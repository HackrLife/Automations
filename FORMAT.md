# How the course is built

Two kinds of chapter, each with a fixed shape. The checks at the bottom enforce it.

## Every chapter has four parts

1. **Theory:** the idea, in plain words, with an example
2. **Practice:** something to do now, with the answers
3. **Test:** questions to answer before opening the solution
4. **Practice work:** a bigger task, a solution, and a line that says what good looks like

## Foundation chapters

They live in `foundations/`, numbered in reading order, with these headings: Theory, Practice, Test yourself, Practice work. A chapter with Python in it is also built as a notebook that marks the answers.

Write for someone who has never coded:

- One new idea at a time, and use it before adding another.
- Show the code, then its real output, then say it aloud in words.
- Reuse the Harbour Lane Coffee data so that the example is never the hard part.
- Say what goes wrong and how to read the error.

## Use cases

One folder each. News Tracker is the model.

```
<automation-id>/
  lesson.md                  the chapter
  run.ipynb                  swap-and-run notebook: boxes to fill in, code hidden, free by default
  free-workflow.json         n8n version that runs as soon as it is pasted: no logins, no AI
  workflow.json              the full n8n version, without credentials
  notebook.ipynb             the Python, step by step
  <automation_id>.py         the Python as a script
  sample/                    synthetic practice data
  exercise/                  the first practice task, with both solutions
  automation.json, README.md quick reference and version
```

Sections, in this order:

1. **The business need:** a person, what the problem costs them, who else has it
2. **Define the problem:** the six questions, the one-sentence version, when not to build it
3. **Run it free first:** the notebook, the free JSON, and what the free version gives up
4. **Build the data:** a data dictionary for what goes in and what comes out, the source, the cleaning, the practice data
5. **Set it up**
6. **Write the commands:** every function, with a table of the commands in it
7. **Wire up the nodes:** the full JSON, then every node with its own JSON
8. **Run it:** practice, real and free, full version, timer, cost, and whether it solved the problem
9. **Common problems and fixes**
10. **Test yourself**
11. **Practice work**

## Rules

- The free version needs no keys, no logins and no AI. Test it against the full version and report the difference honestly.
- Python and n8n give the same result on the same input.
- Where a step needs a model, use Gemini.
- Practice data is synthetic and says so.
- Claims about time, cost or results come from a test. Leave out anything untested.
- Point out weaknesses. A learner should know where a build falls short.
- No keys, personal details or unfinished notes in any file.

## Never paste code into a chapter by hand

Put a marker where it belongs and let the scripts copy it from the real files.

```
pip install nbformat nbclient ipykernel
python scripts/build_notebooks.py               build the notebooks and fill in example output
python scripts/sync_lesson.py news-tracker      copy the real code into a use case
python scripts/build_notebooks.py --check       check the foundations
python scripts/check_module.py news-tracker     check a use case
```

The checks run every example, notebook and script. They also confirm that each solution is marked right and each unanswered question is marked wrong. The markers are explained at the top of each script.
