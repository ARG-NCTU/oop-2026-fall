# Learning Record

**Topic:** MIT 6.0001 Lecture 7 — Testing, Debugging, Exceptions, Assertions　　**Date:** 2026-11-21

---

## ① Check My Understanding

**Questions completed:** 5 / 5

**Answers revised after AI hints:** 1 / 5

> Q3 changed from False → True, once "safer" was defined.
> Q1 kept the same verdict (False) and the same main idea; the follow-ups only added a concrete example.
> Q2, Q4, and Q5 were correct on the first try.

---

## ② My Misconception

**Before:** I thought…

raising an exception was not really *safer* than returning a special value like `-1`, only *easier*, because the exception points to what went wrong.

⸻

**Now:** I understand…

- A special value can be used by accident. If a missing student's score comes back as `-1` and is added to a class average, the average drops and nobody notices.
- An exception interrupts the program, so the wrong result is never produced. No answer is usually better than a wrong answer that looks right.
- An exception shows where a problem was **detected**, which is not always where it was **caused**.

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q3: "Raising an exception is generally safer, because a caller can easily overlook a special return value, while an exception that nobody handles won't go unnoticed." (Expected answer: True)

⸻

**Why?**

☑ Ambiguous
☐ Oversimplified
☐ Technically questionable
☐ Too easy
☐ Other: __________

**Brief explanation:**

"Safer" was never defined, so the answer depended on what I thought it meant. I first answered False because I saw the benefit as "easier", not "safer". The answer only became clear once "safer" was defined as "less likely to carry on using a wrong result without anyone noticing".

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

How to test what a function is *meant* to do, and not only what its code does. I understand that running every path only tests the boundaries of the code as written, and that the intended logic could still be wrong, but I find it hard to describe this clearly and to turn it into a general way of choosing tests.

⸻
