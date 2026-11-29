# AOOP 2026 · Lecture 1 · AI Tutor Learning Record

## Part A · True or False

**Topic**　What Is Computation? — 變數、指定值、型別與運算順序  
**Date**　2026-11-30

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **1 / 5**（第 3 題，修正型別名稱並補上數值）

### ② My Misconception

**Before**　我原本以為 Python 的 `0.5` 跟我熟悉的 C++ 一樣，型別叫作 `double`。

**Now**　我知道 Python 的 `0.5` 是 `float`，而 `2 + 0.5` 的結果是 `2.5`，型別也是 `float`。

### ③ Challenge the AI

**One AI-generated question I challenged**　第 3 題。若 `hours` 原先存的是整數 `2`，將 `hours + 0.5` 的結果存回去後，它是否仍然只能存整數？

**Why?**　☑ Other（題目可以明確指定使用 Python 的型別名稱）

**Brief explanation**　我比較熟悉 C++，所以作答時直覺用了 `double`。我建議題目明確寫出「請用 Python 的型別名稱回答」。如果作答後需要提示，可以用 `type(0.5)` 來確認。

### ④ One-Minute Reflection

**One thing I am still unsure about**　目前沒有。

## Part B · Coding Challenge

**Name**　魏子皓  
**Date**　2026-11-30  
**Topic**　Lecture 1 — 依執行順序更新變數

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　算式會在執行時讀取變數當下的值，計算結果須透過指定值存入變數。

**AI-generated coding challenge title**　Two-Way Water Transfer（雙向水箱轉移）

### 2. My Initial Approach — Before AI Help

我原本打算分兩步做。先用 `b += a*p` 更新 B，再用 `a = b*q` 更新 A。

### 3. AI Tutor Help

☑ Yes — I received one or more hints

**The most useful hint/question from AI**　第二次轉移時，如果 A 增加後變成 30 公升，最後一行會從 B 扣多少？這和 A 增加的水量一樣嗎？

**It helped me realize that**　一次轉移必須讓一邊增加、另一邊減少同樣的水量。第二次轉移的水量要依照第一次轉移完成後的 B 來算。

### 4. My Revision

☑ Yes

我先把輸入的百分比除以 `100.0`，並讓每次轉移都更新兩個水箱。第二次轉移時，我修正了 B 扣水量所用的變數，讓 A 增加和 B 減少的量都以當時的 B 水量計算。我也把註解改成 Python 的 `#`，並用兩次 `print` 依序印出 A、B 的結果。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（3 個）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input `(a, b, p, q)` | `(10, 20, 0, 100)` |
| Expected output | 第一行 `30`，第二行 `0` |
| Actual output | 第一行 `30.0`，第二行 `0.0` |

### 6. One-Minute Reflection

**What idea did I transfer?**　我把圓面積範例裡「先更新變數，後面的算式就會讀到更新後的值」用到第二次轉移，讓它讀取第一次轉移後的 B 水量。

**One thing I understand better now**　每次轉移都要更新兩邊。一邊加多少，另一邊就要扣多少。

**One thing I am still unsure about**　目前沒有。

**Why my solution works and its time complexity**　每次轉移都用當下的來源水量算出轉移量，再對兩個水箱做等量加減。程式固定執行兩次轉移和兩次輸出，因此時間複雜度為 `O(1)`。
