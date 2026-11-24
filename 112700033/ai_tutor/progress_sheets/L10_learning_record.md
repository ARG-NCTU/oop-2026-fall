# Learning Record

**Topic:** MIT 6.0001 Lecture 10 — Understanding Program Efficiency, Part 1　　**Date:** 2026-11-24

---

## ① Check My Understanding

**Questions completed:** 5 / 5

**Answers revised after AI hints:** 0 / 5

> All five answers were correct on the first try, without hints.

---

## ② My Misconception

**Before:** I thought…

No misconception came up in this session: all my answers and reasons were correct on the first try.

⸻

**Now:** I understand…

- Timing one input size does not show how the time **grows**.
- Constants are dropped in Big O, so half of n² is still O(n²). For small inputs, though, the constants can matter more than the order of growth.
- I should count the work, not the visible loops: `in` on a list is a hidden loop, so using it inside a loop over n items gives O(n²).
- It matters what n stands for. Looping over the digits of a number is O(log n) in the number's value, but O(n) if n is the number of digits.

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q3: A function loops once through a list of n items and uses `in` to check whether each item appears in a second list of n items. "Since the function has only one loop, and that loop runs n times, its order of growth is O(n)." (Expected answer: False)

⸻

**Why?**

☐ Ambiguous
☐ Oversimplified
☑ Technically questionable
☐ Too easy
☐ Other: __________

**Brief explanation:**

The question never said which operations count as one step. If `in` is treated as a single step, O(n) could be defended. The expected answer, O(n²), only follows if each comparison that `in` makes inside the list is counted. The question should have said what counts as a step.

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

The order of growth of recursive functions. With loops I can count how many times they run, but I am not sure how to work it out when a function calls itself, for example `fact(n)` compared with `fib(n)`, with and without memoization.

⸻
