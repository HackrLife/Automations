# The format every automation follows

News Tracker is the model. Copy its folder, change the contents, and run the check.

```
<automation-id>/
  automation.json            name, summary, version, apps, tutorial link
  workflow.json              the n8n version, without credentials
  README.md                  quick reference: setup, settings, test result
  lesson.md                  the full lesson
  <automation_id>.py         the Python version as a script
  notebook.ipynb             the Python version, step by step
  sample/                    invented practice data
  exercise/README.md         one change to make
  exercise/solution/         workflow.json and solution.ipynb
```

## Lesson sections, in this order

1. **The situation:** a person with the problem, what it costs them, who else has it, and when not to use this
2. **What you will build**
3. **What you will learn**
4. **What you need**
5. **The flow at a glance**, with a table of what goes into and comes out of each step
6. **Build it in n8n:** the whole workflow to copy, then every node with its own JSON and an explanation
7. **Build it in Python:** the whole script to copy, then every function with an explanation
8. **Why it works**
9. **Run it for real**
10. **Common problems and fixes**
11. **Check your understanding**
12. **Your turn**

## Explaining code

- Show the code first, then say what goes in, what each part does and what comes out.
- Say why a choice was made, and what would break without it.
- Explain a term the first time it appears.
- Point out weaknesses in the build. A learner should know where it falls short.

Never paste code into a lesson by hand. Put a marker where it belongs and run `python scripts/sync_lesson.py <folder>`, which copies it from the real files. The markers are listed at the top of that script.

## Rules

- Both versions take the same steps and give the same result on the same input.
- The practice run needs no accounts, sends nothing and spends nothing.
- Where a step needs an AI model, use Gemini.
- Practice data is invented and says so.
- Claims about time, cost or results come from a test. Leave out anything untested.
- No keys, personal details or unfinished notes in any file.

## Check it

```
pip install nbformat nbclient ipykernel
python scripts/check_module.py news-tracker
```

The check looks for missing files and sections, nodes that are not explained, code that differs from the real files, broken links, broken workflow connections, keys and leftover notes, then runs both notebooks and the script.
