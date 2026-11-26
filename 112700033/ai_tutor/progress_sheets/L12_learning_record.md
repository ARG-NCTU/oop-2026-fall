# Learning Record

**Topic:** MIT 6.0001 Lecture 12 — Searching and Sorting Algorithms　　**Date:** 2026-11-26

---

## ① Check My Understanding

**Questions completed:** 5 / 5

**Answers revised after AI hints:** 0 / 5

> All five answers were correct on the first try, without needing to revise.

---

## ② My Misconception

**Before:** I thought…

No misconception came up in this session: all my answers and reasons were correct on the first try.

⸻

**Now:** I understand…

- The best case and the worst case are different. Bubble sort takes about n steps on a sorted list, but a reversed list needs about n passes, so its worst case is O(n²).
- Selection sort always scans the whole unsorted part to find the smallest item, so the starting order does not change how many comparisons it makes.
- In merge sort, every level places all n items, and there are about log n levels, so it is O(n log n).
- Merging only needs to compare the front items, because both halves are already sorted.
- A better worst case does not mean faster on every input: bubble sort can beat merge sort on a list that is already sorted.

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q5: Bubble sort here stops after a pass with no swaps, and merge sort always splits all the way down. "However large n gets, there are still lists of n items that this bubble sort finishes in fewer steps than this merge sort." (Expected answer: True)

⸻

**Why?**

☐ Ambiguous
☑ Oversimplified
☐ Technically questionable
☐ Too easy
☐ Other: __________

**Brief explanation:**

The question only counts comparisons between items. Real running time also depends on how often items are moved, and merge sort needs extra memory for the merged lists. So "fewer steps" here does not tell the whole story about which sort is better in practice.

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

Why no comparison-based sort can beat O(n log n) in the worst case. I understand why merge sort takes O(n log n), but I am not sure how anyone can prove that no better algorithm exists, including ones nobody has invented yet.

⸻
