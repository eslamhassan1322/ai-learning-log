#!/usr/bin/env python3
"""Rewrite the log table in README.md from the entries on disk.

Run from the repository root, after the PDFs are built:
    python3 tools/update-index.py

Day number comes from the file name, the title from the first heading, the stage
from the stage folder, and the date from the commit that first added the entry.
A row that is already in the table keeps its date, topic and stage, so the table
is only filled in and its file links refreshed, never rewritten by surprise.
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
HEADER = "| Day | Date | Stage | Topic | Files |"
ROW = re.compile(r"^\|\s*(\d+)\s*\|")


def first_commit_date(rel_path):
    try:
        out = subprocess.run(
            ["git", "log", "--diff-filter=A", "--follow", "--format=%ad", "--date=short", "--", rel_path],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.strip().splitlines()
    except subprocess.CalledProcessError:
        return ""
    return out[-1] if out else ""


def existing_rows(lines):
    rows = {}
    for line in lines:
        match = ROW.match(line)
        if not match:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        rows[int(cells[0])] = {"date": cells[1], "stage": cells[2], "topic": cells[3]}
    return rows


def main():
    text = README.read_text(encoding="utf-8")
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines)
                  if re.match(r"^\|\s*Day\s*\|", line) and "Topic" in line), None)
    if start is None:
        raise SystemExit("log table header not found in README.md")
    known = existing_rows(lines[start:])

    entries = {}
    for md in sorted(ROOT.glob("*/day-*.md")):
        match = re.search(r"day-(\d+)", md.name)
        if not match:
            continue
        day = int(match.group(1))
        rel = md.relative_to(ROOT).as_posix()
        row = dict(known.get(day, {}))
        if not row.get("topic"):
            for line in md.read_text(encoding="utf-8").splitlines():
                if line.startswith("# "):
                    row["topic"] = line[2:].strip()
                    break
        if not row.get("stage"):
            stage_match = re.match(r"(\d+)", md.parent.name)
            row["stage"] = str(int(stage_match.group(1))) if stage_match else ""
        if not row.get("date"):
            row["date"] = first_commit_date(rel)
        files = f"[md]({rel})"
        pdf = rel[:-3] + ".pdf"
        if (ROOT / pdf).exists():
            files += f" · [pdf]({pdf})"
        row["files"] = files
        entries[day] = row

    table = [HEADER, "| --- | --- | --- | --- | --- |"]
    for day in sorted(entries):
        row = entries[day]
        table.append(f"| {day} | {row.get('date','')} | {row.get('stage','')} | {row.get('topic','')} | {row['files']} |")

    end = start + 2
    while end < len(lines) and ROW.match(lines[end]):
        end += 1
    new_lines = lines[:start] + table + lines[end:]
    README.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    print(f"index updated: {len(entries)} entries")


if __name__ == "__main__":
    main()
