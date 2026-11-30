# AOOP 2026 · Lecture 11 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Understanding Program Efficiency, Part 2（認識程式效率）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **1 / 5**（五題的 T／F 判斷皆正確，第 4 題修正了理由）

### ② My Misconception

**Before**　我選了 F，但原本用「最好情況的工作量可能是常數」來解釋第 4 題，沒有把每個階段的工作量加起來。

**Now**　每個階段的工作量按資料大小減半。若第一階段要做 cn，全部階段的工作量至少是 cn，而且小於 2cn，因此總工作量是 Θ(n)。

### ③ Challenge the AI

**One AI-generated question I challenged**　沒有另外挑選題目。我在作答前追問了第 1 題的 Θ(log n) 和 O(log n) 有什麼差別。

**Brief explanation**　Big-O 表示成長上界。Θ 同時需要上界和下界，表示兩個正的常數倍可以夾住工作量。

### ④ One-Minute Reflection

**One thing I am still unsure about**　這次沒有另外提出疑問。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　把二分搜尋用在單調的達標條件上。每輪將候選時間範圍縮小到約一半。

**AI-generated coding challenge title**　兩台儀器何時完成目標？

### 2. My Initial Approach — Before AI Help

我提交的第一版從第 1 秒到 min(a, b) × target 秒做二分搜尋。第 t 秒的完成筆數用 t // a + t // b 計算。達標就把右邊界設成中點，未達標就把左邊界移到中點下一秒。

### 3. AI Tutor Help

☑ Yes — 寫程式前收到關於完成筆數和搜尋上限的引導問題，第一版由我完成。

**The most useful hint/question from AI**　哪個時間可以保證兩台儀器已經達標，拿來當搜尋上限？

**It helped me realize that**　就算較慢的儀器完全沒有完成任何樣品，較快的儀器也會在 min(a, b) × target 秒內獨自完成 target 筆，所以答案一定在搜尋範圍內。

### 4. My Revision

☑ No — 第一版通過全部測試。完成後補述搜尋上限、更新右邊界與複雜度的理由。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（3 個，另有 3,000 組與逐秒枚舉核對的小型案例）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | a = b = target = 1,000,000,000 |
| Expected output | 500,000,000,000,000,000 秒 |
| Actual output | 500,000,000,000,000,000 秒 |

### 6. One-Minute Reflection

**What idea did I transfer?**　我把每輪縮小範圍的二分搜尋，用在時間的達標條件上。累計完成筆數會隨時間推進而維持不變或增加。

**One thing I understand better now**　若 mid 已達標，更早的時間仍可能達標，而 mid 本身也可能就是最早時間。因此用 right = mid 來保留 mid，以及它左側尚未排除的時間。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　令 U = min(a, b) × target。初始共有 U 個候選秒數，每輪保留約一半，直到只剩一個。具體而言，輪數介於 ⌊log₂ U⌋ 和 ⌈log₂ U⌉ 之間。以每次整數運算為常數時間計，當 U 增大時，時間複雜度為 Θ(log U)。
