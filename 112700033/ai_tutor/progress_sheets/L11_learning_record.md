# Learning Record

**Topic:** MIT 6.0001 Lecture 11 — Understanding Program Efficiency, Part 2　　**Date:** 2026-11-25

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

- In bisection search, doubling the list adds only one more step. When generating subsets, adding one item doubles the work.
- Hidden work counts: if bisection search copies each half, the copies add up to O(n), even though there are only O(log n) calls.
- Some costs belong to the problem, not the algorithm. There are 2ⁿ subsets to generate, so it takes at least 2ⁿ steps.
- Halving the input does not always mean O(log n). If both halves are processed, the calls double at each level and add up to about 2n, which is O(n).

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q4: "The exponential time of `fib` came from a poor algorithm, not from the problem itself. So a clever enough algorithm could also generate all the subsets in a number of steps like O(n²)." (Expected answer: False)

⸻

**Why?**

☐ Ambiguous
☐ Oversimplified
☐ Technically questionable
☑ Too easy
☐ Other: __________

**Brief explanation:**

The question before it had already said that a list of n items has 2ⁿ subsets, and this one repeated that generating one subset is one step. Put together, that nearly gives the answer: at least 2ⁿ steps. It would be harder if I had to work out the number of subsets myself.

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

When sorting a list first is worth it. Bisection search is much faster than checking every item, but it needs a sorted list, and sorting takes time too. I am not sure how to decide when that extra cost pays off.

⸻
