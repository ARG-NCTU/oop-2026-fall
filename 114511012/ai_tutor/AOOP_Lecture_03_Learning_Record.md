# AOOP 2026 · Lecture 3 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　字串操作、逐一試猜、近似解與二分搜尋

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **1 / 5**（第 3 題）

### ② My Misconception

**Before**　我知道找非負整數立方根時，猜測值的立方必須剛好等於目標，但一開始沒看出什麼時候能提前確定無解。

**Now**　從 0 開始逐一試非負整數時，只要猜測值的立方超過目標，就可以停止。因為立方函數嚴格遞增，如果前面沒有命中，後面的立方只會更大。

### ③ Challenge the AI

**One AI-generated question I challenged**　無。

### ④ One-Minute Reflection

**One thing I am still unsure about**　無。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　用中點比較排除一半的搜尋範圍，並用字串索引讀取中點的字元。

**AI-generated coding challenge title**　找出第一個出現的位置

### 2. My Initial Approach — Before AI Help

我一開始打算從左到右逐一檢查字元，一找到目標就印出索引並結束迴圈。找不到就印出 `-1`。

### 3. AI Tutor Help

☑ Yes — I received one or more hints

**Hint I used**　切到右半邊後，請比較同一個字元在切片裡和原字串裡的索引。也要檢查在同一輪中，兩個獨立的 `if` 是否都可能切字串。

**It helped me realize that**　切片會重新從索引 0 開始，可能讓我回傳錯誤的位置。若切完又重算中點，同一輪就可能再切一次，甚至索引到空字串。

### 4. My Revision

☑ Yes

我先把線性搜尋改成每輪比較中點。試用切片後，我改成保留原字串，以 `left` 和 `right` 表示目前的搜尋範圍。每輪只算一次 `mid`，用互斥的分支更新邊界。中點字元等於目標時，我記下 `ans`，再往左找更早的位置。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（7 個指定案例、3,960 組短字串測試，另有一組長度 100,000 的測試）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | `s = "ABCDEFG"`，`target = "F"` |
| Expected output | `5` |
| Actual output | `5` |

### 6. One-Minute Reflection

**What idea did I transfer?**　我把立方根範例中「比較中點後縮小搜尋範圍」的想法，用到排序字串的搜尋。

**One thing I understand better now**　命中時，`ans` 先保留目前找到的位置。繼續往左搜尋，如果又命中就更新成更小的索引。搜尋範圍清空時，`ans` 就保留最早的位置。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　每次迭代將剩餘範圍縮小到約一半，因此只算搜尋本身，最壞時間複雜度是 `O(log n)`。
