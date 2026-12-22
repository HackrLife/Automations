"""Copies the real code into lesson.md, so the lesson always shows what the files contain.

Usage: python scripts/sync_lesson.py <folder>

In lesson.md, put a marker where the code should go and <!-- end --> on the next line:
  <!-- insert workflow -->                 the whole workflow.json
  <!-- insert node: Name + Name -->        those nodes, ready to paste into n8n
  <!-- insert code: Name -->               the program inside a Code node
  <!-- insert prompt -->                   the system and user messages of the AI step
  <!-- insert script -->                   the whole Python script
  <!-- insert file: name.json -->          another file from the same folder
  <!-- insert python: name, name -->       those functions or settings
"""
import ast
import json
import re
import sys
from pathlib import Path

MARKER = re.compile(r"<!-- insert ([^>]+?) -->\n.*?<!-- end -->", re.S)


def fence(language, text):
    return f"```{language}\n{text.rstrip()}\n```"


def filled(folder):
    lesson = (folder / "lesson.md").read_text(encoding="utf-8")
    return filled_text(lesson, folder, folder / (folder.name.replace("-", "_") + ".py"))


def filled_text(lesson, folder, script):
    path = folder / "workflow.json"
    flow = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"nodes": [], "connections": {}}
    nodes = {node["name"]: node for node in flow["nodes"]}
    script = script.read_text(encoding="utf-8")
    pieces = {}
    for item in ast.parse(script).body:
        if isinstance(item, ast.FunctionDef):
            pieces[item.name] = ast.get_source_segment(script, item)
        elif isinstance(item, ast.Assign):
            pieces[item.targets[0].id] = ast.get_source_segment(script, item)

    def paste(names):
        links = {}
        for name in names:
            for kind, groups in flow["connections"].get(name, {}).items():
                kept = [[link for link in group or [] if link["node"] in names] for group in groups]
                if any(kept):
                    links.setdefault(name, {})[kind] = kept
        return json.dumps({"nodes": [nodes[name] for name in names], "connections": links}, ensure_ascii=False, indent=2)

    def block(match):
        kind, _, rest = match.group(1).partition(": ")
        if kind == "workflow":
            body = fence("json", json.dumps(flow, ensure_ascii=False, indent=2))
        elif kind == "node":
            body = fence("json", paste(rest.split(" + ")))
        elif kind == "code":
            body = fence("js", nodes[rest]["parameters"]["jsCode"])
        elif kind == "prompt":
            step = next(node for node in flow["nodes"] if node["type"].endswith(".chainLlm"))["parameters"]
            system = step["messages"]["messageValues"][0]["message"].removeprefix("=")
            body = "System message:\n\n" + fence("", system) + "\n\nUser message:\n\n" + fence("", step["text"].removeprefix("="))
        elif kind == "file":
            body = fence("json", (folder / rest).read_text(encoding="utf-8"))
        elif kind == "script":
            body = fence("python", script)
        elif kind == "python":
            names = rest.split(", ")
            gap = "\n\n\n" if names[0] in pieces and pieces[names[0]].startswith("def") else "\n"
            body = fence("python", gap.join(pieces[name] for name in names))
        else:
            raise ValueError(f"unknown marker: {match.group(1)}")
        return f"<!-- insert {match.group(1)} -->\n{body}\n<!-- end -->"

    return MARKER.sub(block, lesson)


if __name__ == "__main__":
    target = Path(sys.argv[1]).resolve()
    (target / "lesson.md").write_text(filled(target), encoding="utf-8")
    print(f"{target.name}: lesson.md now matches the files")
