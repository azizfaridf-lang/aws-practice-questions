#!/usr/bin/env python3
"""Check data/questions.json. Exits with an error if anything is wrong."""
import json, pathlib, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "data/questions.json").read_text(encoding="utf-8"))
exams = {e["slug"]: e for e in data["exams"]}
errors, seen_ids, seen_q = [], set(), set()

for e in data["exams"]:
    if sum(w for _, w in e["domains"]) != 100:
        errors.append(f"{e['slug']}: domain weights do not add up to 100")
for q in data["questions"]:
    where = q.get("id", "?")
    for key in ("id", "exam", "domain", "topic", "question", "choices", "answer", "explanation"):
        if key not in q:
            errors.append(f"{where}: missing {key}")
    if q["id"] in seen_ids:
        errors.append(f"{where}: duplicate id")
    seen_ids.add(q["id"])
    text = q["question"].strip().lower()
    if text in seen_q:
        errors.append(f"{where}: duplicate question")
    seen_q.add(text)
    if q["exam"] not in exams:
        errors.append(f"{where}: unknown exam {q['exam']}")
    elif not 1 <= q["domain"] <= len(exams[q["exam"]]["domains"]):
        errors.append(f"{where}: unknown domain {q['domain']}")
    if len(q["choices"]) != 4 or len(set(q["choices"])) != 4:
        errors.append(f"{where}: needs four different choices")
    if q["answer"] not in range(4):
        errors.append(f"{where}: answer must be 0-3")
    if len(q["explanation"]) < 40:
        errors.append(f"{where}: explanation is too short")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(data['questions'])} questions")
for slug, n in Counter(q["exam"] for q in data["questions"]).items():
    print(f"  {slug}: {n}")
