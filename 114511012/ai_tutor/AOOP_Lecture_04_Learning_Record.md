# AOOP 2026 · Lecture 4 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Decomposition, Abstraction, and Functions（拆解、抽象化與函式）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**（五題的 T／F 判斷皆正確，第 2 題的理由收到用詞補充）

### ② My Misconception

**Before**　我知道第 2 題的 `result` 不會是印出來的整數 `7`，但我原本把它描述成「沒有任何值」。

**Now**　當函式執行到結尾而沒有執行 `return` 時，Python 會回傳 `None`。因此 `result` 的值是 `None`，型別是 `NoneType`。

### ③ Challenge the AI

**One AI-generated question I challenged**　第 2 題最有收穫。題目問只執行 `print(7)` 的函式，呼叫結果是否為整數 `7`。

**Why?**　☑ Other（釐清輸出和回傳值的差別）

**Brief explanation**　我原本不知道沒有執行 `return` 的函式會回傳 `None`。這題讓我理解，畫面顯示的 `7` 和指定給 `result` 的值可以不同。

### ④ One-Minute Reflection

**One thing I am still unsure about**　這次沒有另外提出疑問。

## Part B · Coding Challenge

**Topic**　使用函式拆解計算與輸入輸出

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　用函式封裝可以重複使用的計算，再把回傳值交給主程式使用。

**AI-generated coding challenge title**　多戶分段電費

### 2. My Initial Approach — Before AI Help

我用 `electricity_bill(kwh)` 判斷單戶用電量落在哪個級距，把前面已用完的級距費用和本級距的費用加起來，再回傳結果。主程式逐戶讀入用電量，呼叫函式後將每戶電費加進總額。

### 3. AI Tutor Help

☑ No — I solved it independently

### 4. My Revision

☑ No — 第一版通過所有測試。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（7 個）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | 住戶數 `1`，用電量 `101` 度 |
| Expected output | `203` |
| Actual output | `203` |

### 6. One-Minute Reflection

**What idea did I transfer?**　我把計算單戶電費的規則放在 `electricity_bill` 裡。每次需要把用電量轉成價格，只要呼叫這個函式。主程式只負責讀取、累加和輸出。

**One thing I understand better now**　函式用 `return` 把單戶的計算結果交回主程式，所以主程式可以直接使用這個值來累加。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　`electricity_bill` 每次只做固定次數的比較和計算，所以是 `O(1)`。主程式讀取 `n` 戶，每戶呼叫函式一次並累加，總時間複雜度為 `O(n)`。
