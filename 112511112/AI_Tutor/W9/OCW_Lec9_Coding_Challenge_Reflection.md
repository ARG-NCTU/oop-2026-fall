# Name: ____________________
Date: 2026-11-30
Topic: OCW Lec9 - Class、Object Composition、Operator Overloading

## 1. Today’s Challenge

### Core concept from today’s OCW lecture:

- Class Variable
- Object Composition
- Operator Overloading (`__add__`, `__eq__`)
- Object Identity vs Custom Equality

---

### AI-generated coding challenge title:

Research Team Network

---

## 2. My Initial Approach — Before AI Help

### My approach:

建立一個 `Researcher` 類別。

- 使用 class variable `_next_id` 自動產生唯一編號。
- 使用 `parent1`、`parent2` 記錄合作來源。
- 透過 `__add__` 建立新的研究員物件。
- 透過 `__eq__` 判斷兩位研究員是否來自相同父母。
- 父母順序不重要，因此 `(A, B)` 與 `(B, A)` 視為相同。

---

## 3. AI Tutor Help

### Did you ask the AI Tutor for help?

☑ Yes — I received one or more hints

### The most useful hint/question from AI was:

> 相等到底代表「同一個物件」還是「來自相同父母」？

### It helped me realize that:

`__eq__` 可以重新定義物件的相等意義。

在這題中，相等不是比較記憶體位置或 id，而是比較兩個研究員是否來自相同合作來源。

---

## 4. My Revision

### Did you change your approach or code after interacting with AI?

☐ No

☑ Yes

### What did you change, and why?

重新檢查了 `__eq__` 的設計邏輯。

確認：

- 沒有父母的基礎研究員以 id 比較。
- 有父母的研究員則以父母來源比較。
- 必須同時考慮 `(A, B)` 與 `(B, A)`。

這讓我更清楚區分 object identity 與 custom equality。

---

## 5. Verification

### My final program:

☑ Passed the provided examples

☑ Passed additional edge cases

☐ Still has unresolved problems

### One edge case I tested:

Input:

```python
r1 = Researcher()
r2 = Researcher()

r3 = r1 + r2
r4 = r2 + r1

print(r3 == r4)
```

Expected output:

```python
True
```

Actual output:

```python
True
```

---

## 6. One-Minute Reflection

### What idea from the OCW lecture did you transfer to this new problem?

運算子多載（Operator Overloading）與物件組合（Object Composition）。

我將課堂中利用物件建立新物件的想法，轉移到研究員合作關係的情境。

### One thing I understand better now:

- Class Variable 是整個類別共享。
- `__add__` 可以有自訂行為。
- `__eq__` 可以重新定義相等條件。
- 物件內部可以保存其他物件作為成員。

### One thing I am still unsure about:

Python 方法與屬性的查找順序（Attribute Lookup 與 MRO）。

尤其是：

- instance → class → parent 的查找流程
- `super()` 的運作方式
- 多重繼承下的 Method Resolution Order
