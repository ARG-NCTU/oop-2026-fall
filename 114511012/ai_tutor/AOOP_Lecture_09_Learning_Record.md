# AOOP 2026 · Lecture 9 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Python Classes and Inheritance（Python 類別與繼承）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**（五題判斷皆正確，第 3、4 題補充理由）

### ② My Misconception

**Before**　我不確定呼叫父類別的 `__init__` 後，子類別要用 `self.name` 還是 `super().name` 讀取屬性。

**Now**　父類別的 `__init__` 操作的是同一個子類別物件，所以用 `self.name` 讀取該物件上的屬性。需要明確呼叫父類別的方法版本時，可以用 `super()`。

### ③ Challenge the AI

**One AI-generated question I challenged**　沒有另外挑選是非題。我追問了 Python 是否能禁止外部讀取物件屬性，以及如何在子類別讀取父類別初始化的屬性。

**Brief explanation**　單底線表示內部使用的慣例，雙底線會觸發名稱改寫。改寫後的名稱仍可存取。繼承時，父類別初始化的實例屬性仍存放在同一個物件上。

### ④ One-Minute Reflection

**One thing I am still unsure about**　上述追問已釐清，這次沒有另外提出疑問。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　透過繼承重用父類別的初始化和方法，再以方法覆寫補上子類別的規則。

**AI-generated coding challenge title**　實驗室器材租借

### 2. My Initial Approach — Before AI Help

我用 `EquipmentRental` 保存器材名稱和每小時費率，並提供 `get_name()` 和 `cost()`。我讓 `StudentRental` 繼承它，在初始化時呼叫 `super().__init__()`，再保存自己的折抵金額。覆寫後的 `cost()` 先呼叫 `super().cost(hours)` 得到原價，再折抵並把最低金額限制在 0。

### 3. AI Tutor Help

☑ No — 我獨立完成第一版程式，驗證後再追問 `self` 和 `super()` 的差別。

### 4. My Revision

☑ No — 第一版通過所有測試。

### 5. Verification

- ☑ Passed the provided examples（4 個）
- ☑ Passed additional edge cases（4 個）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | `StudentRental("電表", 30, 60).cost(2)` |
| Expected output | `0` |
| Actual output | `0` |

其他測試包含零時數、零折抵，以及同一器材的兩個實例使用不同折抵金額。

### 6. One-Minute Reflection

**What idea did I transfer?**　我用 `super().cost(hours)` 取得父類別算出的原價，再依學生折抵規則計算。父類別的原價公式一旦更新，只要方法介面仍相容，子類別就會使用新公式算出的原價。

**One thing I understand better now**　`super()` 可以指定從父類別找方法，而 `self.name` 取的是目前物件上的資料。父類別和子類別方法可以操作同一個物件。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　以整數算術為常數時間計，父類別只做一次乘法，子類別再做固定次數的算術和比較，所以一次 `cost()` 呼叫是 `O(1)`。
