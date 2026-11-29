# AOOP 2026 · Lecture 10 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Understanding Program Efficiency, Part 1（程式效率與成長階）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**（第 2 題由 AI 補充題目措辭的歧義）

### ② My Misconception

**Before**　我看到兩個迴圈各跑 n 次，判斷總工作量是 2n，因此回答 O(n²) 不對。

**Now**　兩個依序執行的迴圈總工作量是 Θ(n)。Big-O 表示上界，所以 O(n) 是較緊的上界，O(n²) 也仍是成立的上界。

### ③ Challenge the AI

**One AI-generated question I challenged**　第 2 題。兩個先後執行的迴圈各跑 n 次，整體時間複雜度是否為 O(n²)？

**Why?**　☑ Ambiguous

**Brief explanation**　這題可以理解為在問最緊的成長階，也可以理解為只在問 O(n²) 是否為上界。若改成問「整體工作量是否為 Θ(n²)」，答案便是 F。

### ④ One-Minute Reflection

**One thing I am still unsure about**　這次沒有另外提出疑問。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　利用輸入結構減少操作次數，並分析演算法在最壞情況下的成長速度。

**AI-generated coding challenge title**　計算符合上限的配對數

### 2. My Initial Approach — Before AI Help

我提交的第一版用了雙指標。左指標從第一個元素開始，右指標從最後一個元素開始。兩端相加符合上限時，一次計入固定左端的合格配對，再移動左指標。和超過上限時，將右指標左移。

### 3. AI Tutor Help

☑ Yes — 寫程式前收到一個利用排序的提示。程式第一版由我完成。

**The most useful hint/question from AI**　在 [1, 2, 4, 6] 中，已知 1 + 6 ≤ 7，還能一次確定哪些和 1 有關的配對都合格？

**It helped me realize that**　固定左端時，如果和目前最大的右端值相加仍符合上限，中間位置也都能和左端配對。

### 4. My Revision

☑ No — 第一版通過所有測試。最後補充了兩個分支與迴圈次數的理由。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（空清單、單一元素、負數與 100,000 個元素）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | nums = [-4, -2, 0, 3]，limit = -2 |
| Expected output | 3 |
| Actual output | 3 |

另外用逐對枚舉核對 8,712 組小型案例，結果全部一致。

### 6. One-Minute Reflection

**What idea did I transfer?**　我利用排序一次計入或排除多組候選配對，減少逐對比較的工作。

**Why it works**　若兩端的和 ≤ limit，固定 left 時，從 left + 1 到 right 的 right - left 個位置都合格，可以一次計入。若兩端的和 > limit，目前的 left 已是剩餘元素中最小的值，因此固定 right 時，剩餘其他左端也會超過上限，可以排除這個 right。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　每輪恰好移動一個指標，讓 right - left 減少 1。n ≥ 1 時迴圈跑 n - 1 輪，空清單跑 0 輪。每輪只做固定次數的運算，所以最壞時間複雜度是 O(n)。
