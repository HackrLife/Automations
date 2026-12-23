"""Checks that an automation folder follows FORMAT.md. Usage: python scripts/check_module.py <folder>"""
import json
import re
import subprocess
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

from sync_lesson import MARKER, filled

SECTIONS = ["The business need", "Define the problem", "Run it free first", "Build the data", "Set it up",
            "Write the commands", "Wire up the nodes", "Run it",
            "Common problems and fixes", "Test yourself", "Practice work"]
KEYS = re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{16,}|xox[abprs]-[A-Za-z0-9-]{10,}|hooks\.slack\.com/services/T\w+|AIza[\w-]{30,}")
NOTES = re.compile(r"\bTODO\b|\bTBD\b|\\?\[Dev:|lorem ipsum", re.I)


def check(folder):
    problems = []
    script = folder / (folder.name.replace("-", "_") + ".py")
    notebooks = [folder / "learn.ipynb", folder / "run.ipynb"]
    workflows = [folder / "free-workflow.json", folder / "workflow.json"]
    deeper = (folder / "lesson.md").exists()
    if deeper:
        notebooks += [folder / "notebook.ipynb", folder / "exercise/solution/solution.ipynb"]
        workflows += [folder / "exercise/solution/workflow.json"]
    for path in [folder / "automation.json", folder / "README.md", folder / "learn.md", folder / "sample",
                 script, *notebooks, *workflows]:
        if not path.exists():
            problems.append(f"missing: {path}")
    if problems:
        return problems

    needs_login = [node["name"] for node in json.loads((folder / "free-workflow.json").read_text(encoding="utf-8"))["nodes"]
                   if re.search(r"langchain|slack|gmail|google|openAi", node["type"])]
    if needs_login:
        problems.append(f"free-workflow.json must run without logins, but uses {needs_login}")
    if deeper:
        lesson = (folder / "lesson.md").read_text(encoding="utf-8")
        if filled(folder) != lesson:
            problems.append("lesson.md does not match the code: run scripts/sync_lesson.py")
        markers = {m.group(1) for m in MARKER.finditer(lesson)}
        if not {"workflow", "script", "file: free-workflow.json"} <= markers:
            problems.append("lesson.md must show the free workflow, the whole workflow and the whole script")
        shown = " + ".join(m for m in markers if m.startswith("node: "))
        for node in json.loads((folder / "workflow.json").read_text(encoding="utf-8"))["nodes"]:
            if node["name"] not in shown:
                problems.append(f"lesson.md does not explain the node: {node['name']}")
        headings = re.findall(r"^## (.+)$", re.sub(r"^```.*?^```$", "", lesson, flags=re.S | re.M), re.M)
        if headings != SECTIONS:
            problems.append(f"lesson.md sections are {headings}")

    for path in workflows:
        flow = json.loads(path.read_text(encoding="utf-8"))
        names = {node["name"] for node in flow["nodes"]}
        linked = set(flow["connections"])
        for outputs in flow["connections"].values():
            linked |= {link["node"] for groups in outputs.values() for group in groups for link in group or []}
        if linked - names:
            problems.append(f"{path}: connections to missing nodes {linked - names}")
        if any(node.get("credentials") for node in flow["nodes"]):
            problems.append(f"{path}: contains credentials")

    for path in folder.rglob("*"):
        if path.suffix not in {".md", ".json", ".py", ".ipynb", ".xml", ".csv", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8")
        for label, pattern in (("possible key", KEYS), ("unfinished note", NOTES)):
            if pattern.search(text):
                problems.append(f"{path}: {label}")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)#\s]+)", text):
                if "://" not in link and not (path.parent / link).exists():
                    problems.append(f"{path}: broken link {link}")

    for path in notebooks:
        try:
            NotebookClient(nbformat.read(path, as_version=4), timeout=120, allow_errors=False,
                           resources={"metadata": {"path": str(path.parent)}}).execute()
        except Exception as error:
            problems.append(f"{path}: did not run: {error}")
    done = subprocess.run([sys.executable, script.name], cwd=folder, capture_output=True, text=True)
    if done.returncode or not done.stdout.strip():
        problems.append(f"{script}: practice run failed: {done.stderr[-300:]}")
    return problems


if __name__ == "__main__":
    target = Path(sys.argv[1]).resolve()
    found = check(target)
    print("\n".join(found) if found else f"{target.name}: all checks passed")
    sys.exit(bool(found))
