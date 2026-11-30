"""Build the cheat sheet's back side and the 2-sided version.

Back side = the 15 LeetCode class-design solutions (src/back/lc/lc*.py, the code from the
Design canvas "AOOP 考試大抄", checked by src/back/lc/run_tests.py) laid out in columns,
followed by src/back/notes.html (multiple-choice key points).

Writes AOOP_Midterm_CheatSheet_Back.html and AOOP_Midterm_CheatSheet_2sided.html
(front page + back page); print each to PDF.
"""
import html
import io
import keyword
import os
import re
import tokenize

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
LC = os.path.join(HERE, "back", "lc")

PROBLEMS = [  # LeetCode order used on the canvas
    (1603, "Design Parking System", "Easy"), (1656, "Design an Ordered Stream", "Easy"),
    (933, "Number of Recent Calls", "Easy"), (303, "Range Sum Query - Immutable", "Easy"),
    (232, "Implement Queue using Stacks", "Easy"), (225, "Implement Stack using Queues", "Easy"),
    (705, "Design HashSet", "Easy"), (706, "Design HashMap", "Easy"),
    (690, "Employee Importance", "Easy"), (1598, "Crawler Log Folder", "Easy"),
    (1700, "Number of Students Unable to Eat Lunch", "Easy"), (2073, "Time Needed to Buy Tickets", "Easy"),
    (703, "Kth Largest Element in a Stream", "Easy"), (1396, "Design Underground System", "Medium"),
    (2043, "Simple Bank System", "Medium"),
]
BUILTINS = {"int", "str", "bool", "float", "List", "len", "sum", "min", "max", "range", "enumerate",
            "deque", "heapify", "heappush", "heappop", "divmod", "list", "dict", "set", "tuple"}
CONST = {"True", "False", "None"}


def highlight_line(line):
    """Colour one source line; leading spaces become grey dots so indentation can be counted."""
    indent = len(line) - len(line.lstrip(" "))
    body = line[indent:]
    out, pos, prev = [], 0, None
    try:
        toks = list(tokenize.generate_tokens(io.StringIO(body + "\n").readline))
    except (tokenize.TokenError, IndentationError):
        toks = []
    for tok in toks:
        if tok.type in (tokenize.NEWLINE, tokenize.NL, tokenize.ENDMARKER, tokenize.INDENT, tokenize.DEDENT):
            continue
        start, end = tok.start[1], tok.end[1]
        out.append(html.escape(body[pos:start]))
        text = html.escape(tok.string)
        cls = None
        if tok.type == tokenize.NAME:
            if tok.string in CONST:
                cls = "n"
            elif keyword.iskeyword(tok.string):
                cls = "k"
            elif prev in ("def", "class"):
                cls = "f"
            elif tok.string == "self":
                cls = "me"
            elif tok.string in BUILTINS:
                cls = "bi"
        elif tok.type == tokenize.NUMBER:
            cls = "n"
        elif tok.type == tokenize.STRING:
            cls = "s"
        out.append(f'<span class="{cls}">{text}</span>' if cls else text)
        prev, pos = tok.string, end
    out.append(html.escape(body[pos:]))
    dots = f'<span class="d">{"·" * indent}</span>' if indent else ""
    return f'<div class="l" style="--n:{indent}">{dots}{"".join(out)}</div>'


def code_box(num, title, level):
    src = open(os.path.join(LC, f"lc{num}.py"), encoding="utf-8").read().rstrip("\n").split("\n")
    lines = "".join(highlight_line(l) for l in src)
    return (f'<section class="lc"><div class="lh"><b>{num}</b><span>{html.escape(title)}</span>'
            f'<i class="{level.lower()}">{level}</i></div><div class="code">{lines}</div></section>')


BACK_CSS = """
  .lc { break-inside: avoid; border: 0.4pt solid #bbb; margin: 0 0 0.7mm; }
  .lh { display: flex; gap: 1mm; align-items: baseline; background: #047857; color: #fff; padding: 0 0.8mm; font-size: 6.6pt; line-height: 1.25; }
  .lh b { font-family: Consolas, monospace; }
  .lh span { font-weight: 700; }
  .lh i { margin-left: auto; font-style: normal; font-size: 5.6pt; opacity: .9; }
  .lh i.medium { color: #fde68a; }
  .code { font-family: Consolas, "Courier New", monospace; font-size: 6.45pt; line-height: 1.09; padding: 0.3mm 0.6mm; background: #fafafa; }
  .l { white-space: pre-wrap; word-break: break-all; padding-left: calc((var(--n) + 2) * 1ch); text-indent: calc((var(--n) + 2) * -1ch); }
  .d { color: #c4c4c4; }
  .k { color: #1d4ed8; font-weight: 700; } .f { color: #b91c1c; font-weight: 700; } .me { color: #7e22ce; }
  .bi { color: #0e7490; } .n { color: #c2410c; } .s { color: #15803d; }
  .bk { columns: 3; }
  .back { break-before: page; }
"""


def main():
    front = open(os.path.join(OUT, "AOOP_Midterm_CheatSheet.html"), encoding="utf-8").read()
    head = front.split("<body>")[0].replace("</style>", BACK_CSS + "</style>", 1)
    boxes = [code_box(*p) for p in PROBLEMS]
    notes = open(os.path.join(HERE, "back", "notes.html"), encoding="utf-8").read()
    # The first notes block goes before the last (tallest) code box, so it fills the gap at
    # the bottom of column 2 that the code box would otherwise leave blank.
    first, rest = notes.split("<!--SPLIT-->")
    body = "\n".join(boxes[:-1]) + "\n" + first + boxes[-1] + rest
    page = f'<div class="page bk back">\n{body}\n</div>'

    back_only = head.replace("<title>AOOP 期中大抄</title>", "<title>AOOP 期中大抄（背面）</title>")
    open(os.path.join(OUT, "AOOP_Midterm_CheatSheet_Back.html"), "w", encoding="utf-8").write(
        back_only + "<body>\n" + page.replace("page bk back", "page bk", 1) + "\n</body>\n</html>\n")

    front_body = re.search(r"<body>(.*)</body>", front, re.S).group(1)
    both = head.replace("<title>AOOP 期中大抄</title>", "<title>AOOP 期中大抄（雙面）</title>")
    open(os.path.join(OUT, "AOOP_Midterm_CheatSheet_2sided.html"), "w", encoding="utf-8").write(
        both + "<body>" + front_body + page + "\n</body>\n</html>\n")
    print("ok")


if __name__ == "__main__":
    main()
