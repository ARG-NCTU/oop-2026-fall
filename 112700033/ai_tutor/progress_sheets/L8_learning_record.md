# Learning Record

**Topic:** MIT 6.0001 Lecture 8 — Object-Oriented Programming　　**Date:** 2026-11-22

---

## ① Check My Understanding

**Questions completed:** 5 / 5

**Answers revised after AI hints:** 1 / 5

> All five verdicts were correct on the first try.
> Q3 kept the same verdict (False), but I needed a hint to explain *why* the author has to decide what "equal" means.

---

## ② My Misconception

**Before:** I thought…

I did not get a verdict wrong this time, but one idea was incomplete. I knew that the author of a class decides what "equal" means, but I had not explained why Python cannot just compare the stored attributes.

⸻

**Now:** I understand…

- What an object **stores** and what it **represents** can be different. 1/2 and 2/4 store different numbers but are equal.
- Python only sees the stored data, so the author has to define the meaning in `__eq__`.
- The same gap is why outside code should use methods: `p.x` breaks if the way the data is stored changes, but `p.get_x()` can keep working.

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q4: One programmer reads `p.x` and another calls `p.get_x()`. The class later stores an angle and a distance instead of `x` and `y`, and its methods are updated to return the same results. "The two programmers' code is equally likely to stop working, because both were getting the same value before the change." (Expected answer: False)

⸻

**Why?**

☐ Ambiguous
☑ Oversimplified
☐ Technically questionable
☐ Too easy
☐ Other: __________

**Brief explanation:**

The question treats it as a simple choice: direct access breaks and methods keep working. In Python, the author can use a property to keep `p.x` working after the change, so `p.x` does not have to break. The question should have said that the class does not do this.

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

How `self` gets passed in automatically. I understand that a method's code is shared and that `self` tells it which object to use, but I am not sure how Python turns `p.distance()` into a call where `p` becomes `self`.

⸻
