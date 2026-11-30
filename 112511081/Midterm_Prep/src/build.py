"""Build the question bank (Markdown) and the clickable quiz page (HTML) from src/q_*.txt.

Source format (blank line between questions):
  @<lec> <title>      start a lecture section
  Q <text>            question (Q! = keep option order as written)
  C <code line>       code block line
  + <option>          correct option
  - <option>          wrong option
  E <explanation>
Options are shuffled with a fixed seed so answers spread across A–D.
"""
import glob
import html
import json
import os
import random
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


def parse():
    lectures, cur, q = [], None, None
    for path in sorted(glob.glob(os.path.join(HERE, "q_*.txt"))):
        for raw in open(path, encoding="utf-8"):
            line = raw.rstrip("\n")
            tag, _, rest = line.partition(" ")
            if line.startswith("@"):
                cur = {"lec": int(tag[1:]), "title": rest, "qs": []}
                lectures.append(cur)
            elif tag in ("Q", "Q!"):
                q = {"q": rest, "code": [], "opts": [], "exp": "", "fixed": tag == "Q!"}
                cur["qs"].append(q)
            elif tag == "C" or line == "C":
                q["code"].append(line[2:])
            elif tag in ("+", "-"):
                q["opts"].append((rest, tag == "+"))
            elif tag == "E" or line == "E":
                q["exp"] = rest
            elif line.strip():
                sys.exit(f"{path}: unparsed line: {line!r}")
    return lectures


def finalize(lectures):
    rng = random.Random(20261129)
    errors = []
    for L in lectures:
        for i, q in enumerate(L["qs"], 1):
            q["id"] = f"{L['lec']}-{i}"
            if len(q["opts"]) != 4 or sum(c for _, c in q["opts"]) != 1:
                errors.append(q["id"] + " " + q["q"])
            opts = list(q["opts"])
            if not q["fixed"]:
                rng.shuffle(opts)
            q["choices"] = [t for t, _ in opts]
            q["ans"] = [c for _, c in opts].index(True)
    if errors:
        sys.exit("bad questions:\n" + "\n".join(errors))


def build_md(lectures):
    total = sum(len(L["qs"]) for L in lectures)
    out = [
        "# AOOP 期中觀念選擇題題庫（MIT 6.0001 Lec 5–12）",
        "",
        f"> 共 {total} 題，Lec 5–12 每講約 40 題。答案在每講最後。",
        "> 互動版（點選作答、自動對答案、錯題重練）：[AOOP_Midterm_Quiz.html](AOOP_Midterm_Quiz.html)",
        "> 先讀 [複習講義](AOOP_Midterm_Review_Notes.md) 再做題。程式輸出題都用 Python 3.13 跑過。",
        "",
        "| 講次 | 主題 | 題數 |",
        "|---|---|---|",
    ]
    for L in lectures:
        out.append(f"| Lec {L['lec']} | {L['title'].split('｜', 1)[-1]} | {len(L['qs'])} |")
    out += [f"| | **合計** | **{total}** |", ""]
    for L in lectures:
        out += ["---", "", f"## {L['title']}", ""]
        for q in L["qs"]:
            out.append(f"**{q['id']}.** {q['q']}")
            if q["code"]:
                out += ["```python", *q["code"], "```"]
            else:
                out.append("")
            for k, c in enumerate(q["choices"]):
                out.append(f"({'ABCD'[k]}) {c}  ")
            out.append("")
        out += [f"### Lec {L['lec']} 解答", "", "| 題 | 答 | 解析 |", "|---|---|---|"]
        for q in L["qs"]:
            exp = q["exp"].replace("|", "\\|")
            out.append(f"| {q['id']} | {'ABCD'[q['ans']]} | {exp} |")
        out.append("")
    return "\n".join(out)


def build_html(lectures):
    data = [
        {"lec": L["lec"], "title": L["title"],
         "qs": [{"id": q["id"], "q": q["q"], "code": "\n".join(q["code"]),
                 "c": q["choices"], "a": q["ans"], "e": q["exp"]} for q in L["qs"]]}
        for L in lectures
    ]
    tpl = open(os.path.join(HERE, "quiz_template.html"), encoding="utf-8").read()
    return tpl.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False))


def main():
    lectures = parse()
    finalize(lectures)
    open(os.path.join(OUT, "AOOP_Midterm_Question_Bank.md"), "w", encoding="utf-8").write(build_md(lectures))
    open(os.path.join(OUT, "AOOP_Midterm_Quiz.html"), "w", encoding="utf-8").write(build_html(lectures))
    for L in lectures:
        dist = Counter("ABCD"[q["ans"]] for q in L["qs"])
        print(f"Lec {L['lec']:>2}: {len(L['qs']):>3} 題  答案分布 {dict(sorted(dist.items()))}")
    print("total", sum(len(L["qs"]) for L in lectures))


if __name__ == "__main__":
    main()
