"""Builds the notebooks from Markdown, so each lesson is written once.

Usage: python scripts/build_notebooks.py           builds every notebook and fills in the example output
       python scripts/build_notebooks.py --check   changes nothing, and fails if anything is out of date

Chapters: any foundations/*.md that contains ```python blocks becomes a notebook of the same name.
  ```python            an example. A ```text block straight after it holds the real output
  ```python exercise   the learner fills this in
  ```python live       an example whose answer changes. The build doesn't run it
  ```python solution   an answer. The build runs it and makes sure the checks accept it
  <!-- setup ... -->   hidden code that runs first in the notebook
  <!-- check ... -->   hidden code that marks the exercise above it

Use cases: every */learn.md becomes a notebook in the same way.

Swap-and-run notebooks: scripts/notebooks/*.md, listed in RUN_NOTEBOOKS.
  ```python form Title   becomes a form, with the code hidden in Colab
  # insert: a, b         is replaced by those functions from the real script
"""
import ast
import contextlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import nbformat as nf
from nbclient import NotebookClient

from sync_lesson import filled_text

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://github.com/HackrLife/Automations/blob/main/"
RUN_NOTEBOOKS = {
    "clean-your-data.md": ("foundations/clean-your-data.ipynb", "foundations/clean_data.py", "foundations/data/orders_messy.csv"),
    "calendar-day-plan-run.md": ("calendar-day-plan/run.ipynb", "calendar-day-plan/calendar_day_plan.py", "calendar-day-plan/sample/plumber.csv"),
    "contact-form-run.md": ("contact-form/run.ipynb", "contact-form/contact_form.py", "contact-form/sample/dogs.csv"),
    "reading-digest-run.md": ("reading-digest/run.ipynb", "reading-digest/reading_digest.py", "reading-digest/sample/space.csv"),
    "receipts-tracker-run.md": ("receipts-tracker/run.ipynb", "receipts-tracker/receipts_tracker.py", "receipts-tracker/sample/november.txt"),
    "blog-drafts-run.md": ("blog-drafts/run.ipynb", "blog-drafts/blog_drafts.py", "blog-drafts/sample/bread.txt"),
    "page-watch-run.md": ("page-watch/run.ipynb", "page-watch/page_watch.py", "page-watch/sample/juice-yesterday.txt"),
    "news-tracker-run.md": ("news-tracker/run.ipynb", "news-tracker/news_tracker.py", None),
}
LEARN_SECTIONS = ["## The story", "## Copy these three first", "### Example 4", "## What do we want to know?", "## Build the data",
                  "## Set it up", "## Write the commands", "## Run it", "## Wire up the boxes", "## Practice\n",
                  "## Test yourself", "## Practice work"]
PART = re.compile(r"^```python(?P<kind>[^\n]*)\n(?P<code>.*?)^```\n(?:\n```text\n(?P<out>.*?)^```\n)?|<!-- (?P<hidden>setup|check)\n(?P<hcode>.*?)-->\n", re.S | re.M)


def run(code, space):
    screen, home = io.StringIO(), os.getcwd()
    os.chdir(space.setdefault("__folder__", os.getcwd()))
    try:
        with contextlib.redirect_stdout(screen):
            exec(code, space)
    finally:
        os.chdir(home)
    return screen.getvalue()


def examples(text, folder):
    """Runs every example in order, in an empty folder, and returns the chapter with its real output."""
    space, last_check = {"__folder__": folder}, {}

    def replace(match):
        kind, code = match["kind"], match["code"]
        if match["hidden"]:
            if match["hidden"] == "setup":
                run(match["hcode"], space)
            else:
                last_check["code"] = match["hcode"]
                result = run(match["hcode"], space)
                assert "not yet" in result, f"this passes before the learner has done anything: {result}"
            return match[0]
        if (kind or "").strip() == "live":
            return match[0]
        if (kind or "").strip() == "solution":
            result = run(code, space) + run(last_check["code"], space)
            assert "not yet" not in result and "correct" in result, f"the solution is marked wrong: {result}"
            return match[0]
        if match["out"] is not None:
            return f"```python{kind}\n{code}```\n\n```text\n{run(code, space)}```\n"
        run(code, space)
        return match[0]

    return PART.sub(replace, text)


def absolute(text, folder):
    def fix(match):
        link = match[1]
        if "://" in link or link.startswith("#"):
            return match[0]
        return f"]({RAW}{(folder / link).resolve().relative_to(ROOT)})"
    return re.sub(r"\]\(([^)\s]+)\)", fix, text)


def code_cell(code, title=None):
    if title:
        cell = nf.v4.new_code_cell(f"#@title {title}\n{code.rstrip()}")
        cell.metadata["cellView"] = "form"
        return cell
    return nf.v4.new_code_cell(code.rstrip())


def finish(cells, cwd):
    for number, cell in enumerate(cells):
        cell["id"] = f"cell-{number:02d}"
    book = nf.v4.new_notebook(cells=cells, metadata={
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"}, "colab": {"provenance": []}})
    NotebookClient(book, timeout=120, resources={"metadata": {"path": str(cwd)}}).execute()
    for cell in book.cells:
        cell.metadata.pop("execution", None)
        joined = []
        for output in cell.get("outputs", []):
            if joined and output.output_type == "stream" == joined[-1].output_type and output.name == joined[-1].name:
                joined[-1].text += output.text
            else:
                joined.append(output)
        if cell.cell_type == "code":
            cell.outputs = joined
    return nf.writes(book) + "\n"


def chapter_notebook(text, folder):
    text = re.sub(r"<!-- insert [^>]+ -->\n(.*?)\n<!-- end -->", lambda m: m[1].replace("```python", "```py"), text, flags=re.S)
    text = re.sub(r"<details>.*?</details>", lambda m: m[0].replace("```python solution", "```py"), text, flags=re.S)
    cells, at = [], 0
    for match in PART.finditer(text):
        words = text[at:match.start()].strip()
        if words:
            cells.append(nf.v4.new_markdown_cell(absolute(words, folder)))
        at = match.end()
        if match["hidden"]:
            title = "Run this first" if match["hidden"] == "setup" else "Check my answer"
            cells.append(code_cell(match["hcode"], title))
        else:
            cells.append(code_cell(match["code"]))
            if match["kind"].strip() == "live":
                cells[-1].metadata["tags"] = ["skip-execution"]
    if text[at:].strip():
        cells.append(nf.v4.new_markdown_cell(absolute(text[at:].strip(), folder)))
    with tempfile.TemporaryDirectory() as empty:
        return finish(cells, empty)


def run_notebook(source, script, practice):
    code = script.read_text(encoding="utf-8")
    pieces = {}
    for item in ast.parse(code).body:
        if isinstance(item, ast.FunctionDef):
            pieces[item.name] = ast.get_source_segment(code, item)
        elif isinstance(item, ast.Assign):
            pieces[item.targets[0].id] = ast.get_source_segment(code, item)
    text = source.read_text(encoding="utf-8")
    text = re.sub(r"^# insert: (.+)$", lambda m: "\n\n\n".join(pieces[name] for name in m[1].split(", ")), text, flags=re.M)
    for box, name in (("up", "UP_WORDS"), ("down", "DOWN_WORDS")):
        if name in pieces:
            text = text.replace("{{" + box + "}}", ast.literal_eval(pieces[name].split(" = ", 1)[1]))
    if practice:
        text = text.replace("{{practice}}", practice.read_text(encoding="utf-8").strip())
    cells, at = [], 0
    for match in PART.finditer(text):
        if text[at:match.start()].strip():
            cells.append(nf.v4.new_markdown_cell(text[at:match.start()].strip()))
        at = match.end()
        cells.append(code_cell(match["code"], match["kind"].replace(" form ", "").strip()))
    if text[at:].strip():
        cells.append(nf.v4.new_markdown_cell(text[at:].strip()))
    with tempfile.TemporaryDirectory() as empty:
        book = nf.reads(finish(cells, empty), as_version=4)
    for cell in book.cells:
        if cell.cell_type == "code":
            cell.outputs, cell.execution_count = [], None
    return nf.writes(book) + "\n"


def main(check):
    stale = []

    def save(path, new):
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        if old != new:
            stale.append(str(path.relative_to(ROOT)))
            if not check:
                path.write_text(new, encoding="utf-8")

    folder = ROOT / "foundations"
    for chapter in sorted(folder.glob("[01]*.md")):
        text = filled_text(chapter.read_text(encoding="utf-8"), folder, script=folder / "clean_data.py")
        for section in ("## Copy these three first", "### Example 1", "### Example 2", "### Example 3", "### Example 4", "## Theory", "## Practice\n", "## Test yourself", "## Practice work"):
            assert section in text, f"{chapter.name} has no section called {section.strip('# ')}"
        if "```python" in text:
            with tempfile.TemporaryDirectory() as empty:
                text = examples(text, empty)
            save(chapter.with_suffix(".ipynb"), chapter_notebook(text, folder))
        save(chapter, text)
    for lesson in sorted(ROOT.glob("*/learn.md")):
        text = filled_text(lesson.read_text(encoding="utf-8"), lesson.parent, script=lesson.parent / (lesson.parent.name.replace("-", "_") + ".py"))
        for section in LEARN_SECTIONS:
            assert section in text, f"{lesson.parent.name}/learn.md has no section called {section.strip('# ')}"
        with tempfile.TemporaryDirectory() as empty:
            text = examples(text, empty)
        save(lesson.with_suffix(".ipynb"), chapter_notebook(text, lesson.parent))
        save(lesson, text)
    for source, (target, script, practice) in RUN_NOTEBOOKS.items():
        path = ROOT / "scripts" / "notebooks" / source
        if path.exists():
            save(ROOT / target, run_notebook(path, ROOT / script, ROOT / practice if practice else None))
    print(("Out of date: " if check else "Built: ") + ", ".join(stale) if stale else "Every notebook is up to date")
    return bool(stale) and check


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
