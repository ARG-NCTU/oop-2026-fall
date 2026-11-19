# Learning Record

**Topic:** MIT 6.0001 Lecture 5 — Tuples, Lists, Aliasing, Mutability, Cloning　　**Date:** 2026-11-19

---

## ① Check My Understanding

**Questions completed:** 5 / 5

**Answers revised after AI hints:** 5 / 5

> Q3 changed from True → False; Q5 went from "it depends" → False.
> Q1, Q2, and Q4 kept the correct verdict, but my reasoning was wrong at first and had to be revised.

---

## ② My Misconception

**Before:** I thought…

a container holds its element objects directly. So I believed an immutable tuple meant nothing inside it could change (not even a list stored in it), and that a clone made with `L1[:]` was completely independent from `L1`. I was also picturing a Python list as a linked list.

⸻

**Now:** I understand…

a container stores **arrows (references) to its elements' objects**, and a name is also just an arrow to an object.
- A tuple's immutability fixes its arrows, not the objects they point to, so `t[1].append(4)` works when `t[1]` is a list.
- `L1[:]` copies the arrows, not the objects, so mutating a shared inner list through the clone also changes `L1`.
- `=` **rebinds** a name (moves an arrow). Methods like `.append` **mutate** the object, and every alias sees that change.
- A Python list is a dynamic array of arrows. `remove` shifts later slots left, so removing inside `for e in L1:` skips elements. Looping over a clone (`for e in L1[:]:`) fixes this.

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q4: "If you loop with `for e in L1:` and remove elements from `L1` inside the loop body, the loop will still visit every element that was originally in `L1`." (Expected answer: False)

⸻

**Why?**

☑ Ambiguous
☐ Oversimplified
☑ Technically questionable
☐ Too easy
☐ Other: __________

**Brief explanation:**

The result depends on which elements you remove. Removing the last element on the last round skips nothing, so in that case every element *is* visited. "False" is only correct if "will" means "is it **guaranteed**?", and the question did not say that. It also depends on knowing the internal position counter, which you cannot see from Python's surface syntax. (Q1 had a similar problem: "nothing inside" could mean the arrows, which never change, or the objects they point to, which can.)

Broad True/False questions train me to look for edge cases, but they also let a vague answer slip through. In Q1 and Q4 my verdict was right while my reasoning was wrong. Prediction ("what does this print?") and tracing questions are harder to bluff.

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

How `copy.deepcopy` works in detail. We did not cover it in lecture. I know it copies every mutable object reachable through the arrows, not just the outer list. But I am not sure about cases like `L1 = [a, a]`, where two slots point to the same list: does the deep copy keep those two slots pointing to one shared copy?

⸻
