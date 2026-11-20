# Learning Record

**Topic:** MIT 6.0001 Lecture 6 — Recursion and Dictionaries　　**Date:** 2026-11-20

---

## ① Check My Understanding

**Questions completed:** 5 / 5

**Answers revised after AI hints:** 3 / 5

> Q3 and Q5 changed from True → False.
> Q2 kept the correct verdict (False), but my first reasoning was about using the return value, not about what happens to `n`, so I had to revise it.
> Q1 and Q4 were correct on the first try, though in Q4 I was not sure whether a hash was the same thing as an address.

---

## ② My Misconception

**Before:** I thought…

each recursive call had its own separate dictionary `d`, just like it has its own `n`. So a result stored by one call would be lost unless `d` was returned or was a global variable. I also thought memoization would speed up a single `fact(n)` call the way it speeds up `fib(n)`.

⸻

**Now:** I understand…

- Each call has its own names, but `d` acts like a pointer: every call's `d` refers to the **same dictionary**, so what one call stores, the others can see.
- `n = n + 1` **rebinds** the name to a different object, while `d[n] = 100` **mutates** the object that `d` points to.
- Memoization helps within a single call only when the same subproblem comes up more than once. `fib(5)` calls `fib(3)` twice, but `fact(5)` never repeats a subproblem.

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q1: "If a recursive function includes a correct base case, then it is guaranteed to eventually stop, no matter what valid integer you call it with." (Expected answer: False)

⸻

**Why?**

☑ Ambiguous
☐ Oversimplified
☐ Technically questionable
☐ Too easy
☐ Other: __________

**Brief explanation:**

"Valid integer" was never defined. My counterexample was calling Fibonacci with -999, but if "valid" means an input the function is designed for, -999 does not count and "True" could be defended. Including an example would make the question clearer, but it would also limit the possibilities an engineer has to consider when actually building something.

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

How the machine knows which `n` belongs to which call. I understand that each call has its own `n` and that they all exist until their calls finish, but I am still getting used to the idea of stack frames, and to the difference between a variable's scope and its lifetime.

⸻
