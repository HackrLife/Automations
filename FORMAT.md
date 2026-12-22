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

1. What you will build
2. What you will learn
3. What you need
4. The flow at a glance, with a table matching nodes to functions
5. Build it in n8n
6. Build it in Python
7. Why it works
8. Run it for real
9. Common problems and fixes
10. Your turn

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

The check looks for missing files and sections, broken links, broken workflow connections, keys and leftover notes, then runs both notebooks and the script.
