# AOOP 2026 · Lecture 7 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Testing, Debugging, Exceptions, and Assertions（測試、除錯、例外與斷言）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**（五題的 T／F 判斷皆正確，第 3 至 5 題補充技術用詞）

### ② My Misconception

**Before**　我一開始用「不同的 except」來描述 ValueError 和 ZeroDivisionError。

**Now**　這兩個名稱代表不同的例外類型。except 區塊負責處理匹配的例外。raise 會主動拋出例外，而 assert 的條件不成立時會拋出 AssertionError。

### ③ Challenge the AI

**One AI-generated question I challenged**　沒有另外挑選題目。我另外追問了教學例子裡的 3、1、0 各代表什麼。

**Brief explanation**　它們是訂票函式的三組測試輸入。3 是一般情況，1 是最小合法張數，0 則用來確認函式會正確拋出例外。

### ④ One-Minute Reflection

**What I found useful**　我覺得 try、except、raise 和 assert 都對我除錯時有幫助。

**One thing I am still unsure about**　這次沒有另外提出疑問。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　在迴圈內處理單筆輸入的例外，再依整份資料的處理結果決定是否拋出例外給呼叫者。

**AI-generated coding challenge title**　計算有效的電壓讀值

### 2. My Initial Approach — Before AI Help

我把 try 和 except 放在迴圈裡，嘗試把每筆字串用 float() 轉成數值並加總，再判斷是否超出 0 到 5000 mV。第一版用整份清單的長度當分母，只在清單為空時主動拋出例外。

### 3. AI Tutor Help

☑ Yes — I received one or more hints

**The most useful hint/question from AI**　以 ["5001", "1000"] 為例，如果 5001 已經先加入總和，再進入 except，剛剛加進去的值會被移除嗎？計算平均時應該算幾筆？

**It helped me realize that**　進入 except 後，前面已做的加總仍會保留。要在確認轉換成功、數值也符合範圍後，才更新總和和有效筆數。

### 4. My Revision

☑ Yes

我去掉 raise 行尾的冒號，把計數器改用 Python 的 += 1，並改成先驗證再加總。我加入 int(reading) 檢查輸入是否為可轉換的整數字串，並改用有效筆數 cc 作為分母。當 cc 是 0 時，在迴圈結束後拋出 ValueError("No valid readings")。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（4 個）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | ["12.5", "1000"] |
| Expected output | 跳過 "12.5"，回傳 1000.0 |
| Actual output | 跳過 "12.5"，回傳 1000.0 |

其他測試包含空清單、超過上限後仍有有效讀值，以及只有一筆 0 mV。全部無效和空清單都正確拋出 ValueError("No valid readings")。

### 6. One-Minute Reflection

**What idea did I transfer?**　我用迴圈裡的 try／except 處理單筆資料。某筆無效時，其他筆仍可能可以使用。整份資料都無效時無法算平均，所以在迴圈外拋出例外給呼叫者。

**One thing I understand better now**　例外處理區塊的位置會影響程式接下來怎麼執行。把處理單筆錯誤的 except 放在迴圈內，就能跳過該筆並讀取下一筆。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　假設每筆字串長度有固定上限，n 筆讀值各處理一次，總時間複雜度是 O(n)。
