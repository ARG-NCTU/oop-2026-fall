# AOOP 2026 · Lecture 12 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Searching and Sorting（搜尋與排序）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **1 / 5**（五題的 T／F 判斷皆正確，第 2 題修正了理由）

### ② My Misconception

**Before**　我原本把先做 Merge Sort、再做一次二分搜尋的總時間算成 n(log n)²。

**Now**　兩個步驟先後各執行一次，所以時間相加。最壞時間為 Θ(n log n) + Θ(log n) = Θ(n log n)，比直接做一次線性搜尋的 Θ(n) 成長得快。

### ③ Challenge the AI

**One AI-generated question I challenged**　沒有另外挑選題目。我追問了如何分析第 2 題的總時間，並請 AI 補充逆序對題的合併步驟。

### ④ One-Minute Reflection

**One thing I am still unsure about**　這次沒有另外提出疑問。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　利用合併排序的分割與合併，同時計算兩半之間的逆序對。

**AI-generated coding challenge title**　計算逆序對

### 2. My Initial Approach — Before AI Help

我提交的第一版讓每次遞迴回傳排好的清單和逆序對數。合併時，把左半、右半和跨兩半的逆序對數加起來。寫這一版前，我先請 AI 用例子說明如何數跨兩半的逆序對。

### 3. AI Tutor Help

☑ Yes — I received one or more hints

**The most useful hint/question from AI**　合併已排序的 [3, 5, 7] 和 [2, 6] 時，如果先取出右半的 2，它會與左半哪些尚未取出的元素形成逆序對？

**It helped me realize that**　左半的元素原本都位於右半元素之前。當右半目前的值比左半最小的剩餘值還小，它也比所有剩餘的左半元素小，所以可以一次加上剩餘數量。

### 4. My Revision

☑ Yes — 修正複雜度分析。程式第一版通過測試。

我一開始用 n/2^k 表示第 k 層的工作量。經提示後，我把它改為單一子問題的大小，並乘上該層約 2^k 個子問題，得到每層總工作量約為 n。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（5 個，另有 3,280 組與逐對比較核對的小型案例）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | 100,000 個整數，從 100,000 反向排到 1 |
| Expected output | 4,999,950,000 |
| Actual output | 4,999,950,000 |

其他測試包含空清單、單一元素、全相等與含負數的清單。

### 6. One-Minute Reflection

**What idea did I transfer?**　我保留 Merge Sort 的分割和合併，並在合併取出較小的右半元素時加上 len(left_sorted) - i。這是左半還沒被取出的元素數量。

**One thing I understand better now**　需要分清楚單一子問題有多少資料，以及同一層共有多少子問題。合併排序每層的總工作量是 Θ(n)，約有 log₂ n 層，所以總時間是 Θ(n log n)。

**One thing I am still unsure about**　這次沒有另外提出疑問。
