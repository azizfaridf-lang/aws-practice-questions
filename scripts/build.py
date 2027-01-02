#!/usr/bin/env python3
"""Build the question pages, quiz data, flashcards and README from data/questions.json.

Usage: python3 scripts/build.py [--owner GITHUB_NAME] [--repo REPO_NAME]
"""
import argparse, csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg_path = ROOT / "config.json"
cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
ap = argparse.ArgumentParser()
ap.add_argument("--owner")
ap.add_argument("--repo")
args = ap.parse_args()
cfg["owner"] = args.owner or cfg["owner"]
cfg["repo"] = args.repo or cfg["repo"]
cfg_path.write_text(json.dumps(cfg, indent=1) + "\n", encoding="utf-8")

data = json.loads((ROOT / "data/questions.json").read_text(encoding="utf-8"))
QUIZ = f"https://{cfg['owner'].lower()}.github.io/{cfg['repo']}/"
REPO = f"https://github.com/{cfg['owner']}/{cfg['repo']}"


def site(path):
    return f"{cfg['site']}{path}?{cfg['utm']}"


# 1. One Markdown page per exam
for e in data["exams"]:
    qs = [q for q in data["questions"] if q["exam"] == e["slug"]]
    out = [f"# AWS Certified {e['name']} Practice Questions ({e['code']})", "",
           f"{len(qs)} original {e['code']} questions with explanations. Pick an answer before you open the solution.", "",
           f"[Take these as an interactive quiz]({QUIZ}#{e['slug']}) · [Official exam guide]({e['guide']}) · [All exams](../README.md)", "",
           "| Exam fact | Value |", "| --- | --- |",
           "| Questions | 65 (50 scored, 15 unscored) |",
           f"| Time | {e['time']} minutes |",
           f"| Passing score | {e['passing']} on a scale of 100–1,000 |", ""]
    n = 0
    for i, (dname, w) in enumerate(e["domains"], 1):
        out += [f"## Domain {i}: {dname} ({w}%)", ""]
        for q in (q for q in qs if q["domain"] == i):
            n += 1
            out += [f"### {n}. {q['topic']}", "", q["question"], ""]
            out += [f"- **{'ABCD'[j]}.** {c}" for j, c in enumerate(q["choices"])]
            a = q["answer"]
            out += ["", "<details>", "<summary>Show answer</summary>", "",
                    f"**{'ABCD'[a]}. {q['choices'][a]}**", "", q["explanation"], "", "</details>", ""]
    out += ["---", "", "## Keep going", "",
            f"- [Free AWS {e['name']} practice exam ({e['code']}): 25 more questions, timed, no signup]({site(e['free'])})",
            f"- [AWS {e['name']} cheat sheet ({e['code']})]({site(e['cheat'])})",
            f"- [AWS {e['name']} study guide ({e['code']})]({site(e['study'])})",
            "- [Service comparisons](../study/service-comparisons.md)", "",
            "Found a mistake? [Open an issue](" + REPO + "/issues/new/choose).", ""]
    (ROOT / "questions" / f"{e['slug']}.md").write_text("\n".join(out), encoding="utf-8")

# 2. Data file for the quiz page
payload = {"exams": [{k: e[k] for k in ("code", "name", "slug", "domains", "time", "passing")}
                     | {"free": site(e["free"]), "cheat": site(e["cheat"])} for e in data["exams"]],
           "questions": data["questions"], "repo": REPO, "quiz": QUIZ}
js = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
(ROOT / "docs/data.js").write_text("window.QUIZ=" + js + ";\n", encoding="utf-8")

# 3. Flashcards (Anki: File > Import)
with (ROOT / "study/flashcards.csv").open("w", newline="", encoding="utf-8") as f:
    f.write("#separator:Comma\n#html:false\n#columns:Front,Back,Tags\n#tags column:3\n")
    w = csv.writer(f)
    for q in data["questions"]:
        w.writerow([q["question"], f"{q['choices'][q['answer']]}. {q['explanation']}",
                    f"{q['exam']} {q['exam']}::domain-{q['domain']}"])

# 4. README and quiz page placeholders
rows = []
for e in data["exams"]:
    n = sum(q["exam"] == e["slug"] for q in data["questions"])
    rows.append(f"| **AWS Certified {e['name']}** ({e['code']}) | [{n} questions](questions/{e['slug']}.md) | "
                f"[Start quiz]({QUIZ}#{e['slug']}) | [{e['code']} cheat sheet]({site(e['cheat'])}) | "
                f"[Free {e['code']} practice exam]({site(e['free'])}) |")
subs = {"{{TOTAL}}": str(len(data["questions"])), "{{EXAM_TABLE}}": "\n".join(rows), "{{QUIZ}}": QUIZ, "{{REPO}}": REPO,
        "{{SITE}}": site("/"), "{{PLAN}}": site("/aws-exam-recovery-plan/")}
for src, dst in (("scripts/README.template.md", "README.md"), ("scripts/index.template.html", "docs/index.html")):
    t = (ROOT / src).read_text(encoding="utf-8")
    for k, v in subs.items():
        t = t.replace(k, v)
    (ROOT / dst).write_text(t, encoding="utf-8")
print(f"Built {len(data['questions'])} questions for {REPO}")
