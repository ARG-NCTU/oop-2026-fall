# Topic: Searching and Sorting Algorithms    Date: __________

## ① Check My Understanding

Questions completed: **5 / 5**

Answers revised after AI hints: **0 / 5**

---

## ② My Misconception

### Before: I thought…
- 只要 Big-O 較小，演算法實際上就一定比較快。
- Bubble Sort 與 Selection Sort 同為 O(n²)，實際表現應該差不多。

### Now: I understand…
- Big-O 描述的是 n 趨近無限大時的成長趨勢，不等同於實際執行時間。
- 常數因子、額外成本與資料特性都可能影響實際效能。
- Bubble Sort 與 Selection Sort 雖然同為 O(n²)，但操作方式不同。
- Bubble Sort 在特定實作下可利用 early termination 提前停止，因此面對接近排序完成的資料時可能明顯較快。
- 搜尋與排序的分析必須將前置成本納入考量，而非只比較最後一步的演算法。

---

## ③ Challenge the AI

### One AI-generated question I challenged:
第 5 題

### Why?
- [ ] Ambiguous
- [ ] Oversimplified
- [ ] Technically questionable
- [x] Too easy
- [ ] Other: __________

### Brief explanation:
題目直接比較 O(n) 與 O(n log n) 的漸進成長率，答案相對明顯。只要理解 log(n) 會隨 n 成長，即可判斷 O(n) 的成長速度較慢，因此挑戰性不足。

---

## ④ One-Minute Reflection

### One thing I am still unsure about:
我已經知道 Bubble Sort 與 Selection Sort 的差異，以及 Big-O 的基本概念；但我仍不太確定「分類（classification）」與「排序（sorting）」之間的詳細關聯，以及在實際問題中應如何判斷該先分類還是先排序。

---

### Additional Notes

本次測驗重點：
1. 搜尋一次時，必須將排序成本納入考量。
2. Binary Search 利用排除區間，而非逐一檢查元素。
3. 相同 Big-O 不代表相同實際效能。
4. 小規模資料時，常數因子可能比漸進成長率更重要。
5. Big-O 比較的是趨近無限大的成長趨勢。
