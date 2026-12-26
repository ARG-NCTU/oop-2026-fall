# Topic: AOOP Lec9（OOP、Class、Inheritance）    Date: 2026-11-30

## ① Check My Understanding

Questions completed: 5 / 5

Answers revised after AI hints: 1 / 5

- Q1 Information Hiding / Getter-Setter：True ✅
- Q2 Inheritance 與 isinstance：False ✅
- Q3 Class Variable：由 True 修正為 False ✅
- Q4 Method Overriding：False ✅
- Q5 Class Variable 查找機制：False ✅

---

## ② My Misconception

### Before: I thought…

我原本對 Class Variable 與 Instance Variable 的差異不夠清楚，傾向認為 count 會存在於每個物件中，因此每個物件可能各自擁有 count=1。

---

### Now: I understand…

Class Variable 是由整個類別共享，而不是每個物件各自存放一份。

當程式執行：

```python
Student.count += 1
```

修改的是類別層級的變數，因此建立三個物件後：

```python
Student.count == 3
```

所有物件看到的也都會是同一份共享資料。

此外，我也理解了 Information Hiding 的目的：

- 使用 getter 可以隔離內部實作變化。
- 類別內部欄位名稱改變時，只要介面不變，外部程式通常不需要修改。

---

## ③ Challenge the AI

### One AI-generated question I challenged:

第 4 題（Method Overriding）

> 因為 Dog 繼承自 Animal，所以執行時會先呼叫 Animal.speak()，輸出 Animal。

### Why?

☐ Ambiguous

☐ Oversimplified

☐ Technically questionable

☑ Too easy

☐ Other: __________

### Brief explanation:

因為只要知道方法覆寫（Method Overriding）的概念，就能很快判斷答案。

題目沒有涉及：

- Method Resolution Order (MRO)
- super()
- 多層繼承
- 多重繼承

因此難度偏低。

---

## ④ One-Minute Reflection

### One thing I am still unsure about:

我還不確定 Python 在繼承結構中呼叫方法時，查找順序究竟是如何決定的。

例如：

- 什麼時候會先找 Instance？
- 什麼時候會找 Class？
- 繼承鏈中如何往父類別尋找？
- super() 的實際作用是什麼？
- 多重繼承時 MRO（Method Resolution Order）如何運作？

---

## Next Study Focus

1. Attribute Lookup 順序
   - instance → class → parent class

2. Method Overriding
   - 子類別覆寫父類別方法

3. super()
   - 主動呼叫父類別實作

4. Method Resolution Order (MRO)
   - 單一繼承
   - 多重繼承

5. Class Variable vs Instance Variable
   - 共享資料
   - 個別資料
   - 查找機制
