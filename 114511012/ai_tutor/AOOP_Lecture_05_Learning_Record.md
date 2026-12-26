# AOOP 2026 · Lecture 5 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Tuples, Lists, Aliasing, Mutability, and Cloning

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**（五題初答都正確，第 5 題進一步釐清說法）

### ② My Misconception

**Before**　我知道淺拷貝後，兩個外層 list 會共用內層 list。我一開始用「改變 b[0]」來描述這個操作。

**Now**　b[0].append(9) 會修改 a[0] 和 b[0] 共用的內層 list。b[0] = [9] 則只會改變 b 的第一格所指向的物件。

### ③ Challenge the AI

**One AI-generated question I challenged**　第 5 題是我追問的題目。題目用巢狀 list 檢查 a[:] 是否也會複製內層 list。

**Why?**　☑ Other（想更精確地說明淺拷貝）

**Brief explanation**　a[:] 只建立新的外層 list，而兩個外層 list 所含的內層 list 仍是同一批物件。所以透過 b[0] 呼叫 append() 後，從 a[0] 也看得到新增的值。

### ④ One-Minute Reflection

**One thing I am still unsure about**　第 5 題的疑問已釐清，這次沒有另外提出疑問。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　建立獨立的 list 來收集結果，並用 tuple 回傳多個結果。

**AI-generated coding challenge title**　清理感測器讀值

### 2. My Initial Approach — Before AI Help

我建立一個空的 cleaned，依序走訪 readings。只要讀值在指定範圍內，就用 append() 加到 cleaned。最後回傳 cleaned 和原長度減去篩選後長度的差。

### 3. AI Tutor Help

☑ Yes — 第一版程式獨立寫出，之後收到分析時間複雜度的提示。

**The most useful hint/question from AI**　當 read 是某一筆讀值時，low <= read <= high 會掃描其他讀值嗎？每筆資料要做的工作會隨著 n 增加嗎？

**It helped me realize that**　每次迭代只比較當前的讀值和兩個界線，沒有再掃描其餘資料。

### 4. My Revision

☑ Yes — 修正複雜度分析。程式第一版通過測試。

我起初以為每次迭代還會掃描整份資料，所以判斷為 O(n²)。確認迴圈內只有固定次數的比較，合格時至多做一次攤銷 O(1) 的 append() 後，我把整體時間複雜度修正為 O(n)。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（3 個）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | readings = [4, 2, 4, 3]，low = 2，high = 4 |
| Expected output | ([4, 2, 4, 3], 0)，結果中的 list 可以獨立修改 |
| Actual output | ([4, 2, 4, 3], 0)，對回傳的 list 執行 append(99) 後，原始 readings 仍為 [4, 2, 4, 3] |

### 6. One-Minute Reflection

**What idea did I transfer?**　我建立新的 list 收集合格讀值，保留原始 readings，再以 tuple 回傳篩選結果和排除筆數。

**One thing I understand better now**　逐一從前往後讀取，並把每個合格的值加在新 list 的尾端，就能保留合格讀值的相對順序。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　n 是 readings 的筆數。每筆資料處理一次，每次只做固定次數的比較，append() 的攤銷時間為 O(1)，所以整體為 O(n)。
