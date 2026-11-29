# AOOP 2026 · Lecture 8 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Object-Oriented Programming（物件導向程式設計）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**（五題的 T／F 判斷皆正確，第 1、5 題補充了理由的用詞）

### ② My Misconception

**Before**　我不確定 self.x 是不是在執行 self.x = x 時才建立，也想知道能不能在其他方法裡新增屬性。

**Now**　在一般的 Python 類別中，self.x = x 會建立或更新目前物件的 x 屬性。也能在其他方法裡透過 self.z = 值建立 z。單寫 self.z 會讀取屬性，如果還沒建立，就會出現 AttributeError。

### ③ Challenge the AI

**One AI-generated question I challenged**　沒有另外挑選題目。我追問了與第 3 題相關的屬性建立方式。

**Brief explanation**　方法內的 count 是區域變數，self.count 則存放在物件上，讓同一個物件的其他方法可以讀取。

### ④ One-Minute Reflection

**One thing I am still unsure about**　屬性建立的疑問已釐清，這次沒有另外提出疑問。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　以物件屬性儲存狀態，用方法讀取和更新狀態，並用 __str__ 定義物件的文字表示。

**AI-generated coding challenge title**　實驗室樣品盒（SampleBox）

### 2. My Initial Approach — Before AI Help

我在 __init__ 把容量存到 self.capacity，並將 self.count 設為 0。add() 和 take() 都先判斷能不能操作，成功才更新樣品數。__str__ 回傳樣品數和容量組成的字串。

### 3. AI Tutor Help

☑ No — 我獨立完成程式，AI Tutor 協助測試。

### 4. My Revision

☑ No — 第一版通過測試。

### 5. Verification

- ☑ Passed the provided examples（4 個操作）
- ☑ Passed additional edge cases（4 個額外測試）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | 容量為 5 的盒子已裝滿，再呼叫 add(1) |
| Expected output | 回傳 False，str(box) 仍為 "5/5" |
| Actual output | 回傳 False，str(box) 仍為 "5/5" |

額外測試包含取到空盒、從空盒再取、單次加入超過容量，以及確認兩個盒子的樣品數各自獨立。

### 6. One-Minute Reflection

**What idea did I transfer?**　我用 self.capacity 和 self.count 儲存各個盒子自己的資料，讓方法可以用 self 操作當前盒子。

**One thing I understand better now**　如果加入會超過容量，或盒內沒有足夠的樣品可取，self.count 應保持原值。因此要先比較，再決定是否更新。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　以整數運算為常數時間計，add() 和 take() 各執行固定次數的比較和算術操作，所以兩者都是 O(1)。
