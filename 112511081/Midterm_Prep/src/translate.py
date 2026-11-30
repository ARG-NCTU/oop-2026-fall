"""One-off: replace the Q / + / - lines of src/q_*.txt with the English lines in src/en/q_*.txt.

Code (C) and explanation (E) lines are kept. The Chinese originals are saved to src/zh/.
Question order and option order stay the same, so the shuffled answer positions and the
quiz page's saved progress (keyed by question id) stay valid.
Usage: python translate.py q_05_06.txt [...]
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CJK = re.compile(r"[一-鿿]")


def tag(line):
    t = line.split(" ", 1)[0]
    return t if t in ("Q", "Q!", "+", "-") else None


for name in sys.argv[1:]:
    src = os.path.join(HERE, name)
    zh = os.path.join(HERE, "zh", name)
    os.makedirs(os.path.dirname(zh), exist_ok=True)
    if not os.path.exists(zh):
        shutil.copy(src, zh)
    orig = open(zh, encoding="utf-8").read().split("\n")
    en = [l for l in open(os.path.join(HERE, "en", name), encoding="utf-8").read().split("\n") if l.strip()]
    want = [l for l in orig if tag(l)]
    if len(want) != len(en):
        sys.exit(f"{name}: {len(want)} lines to translate, {len(en)} given")
    it = iter(en)
    out = []
    for l in orig:
        if tag(l):
            e = next(it)
            if tag(e) != tag(l):
                sys.exit(f"{name}: tag mismatch\n  zh: {l}\n  en: {e}")
            out.append(e)
        else:
            out.append(l)
    open(src, "w", encoding="utf-8").write("\n".join(out))
    left = [l for l in out if tag(l) and CJK.search(l)]
    code = [l for l in out if l.startswith("C") and CJK.search(l)]
    print(f"{name}: {len(en)} lines replaced; untranslated Q/opt {len(left)}; code lines with Chinese {len(code)}")
    for l in left + code:
        print("   ", l)
