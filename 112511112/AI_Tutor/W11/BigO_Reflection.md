# Big-O Complexity Reflection

**Topic:** Big-O Complexity / Complexity Classes  
**Date:** 2026-11-30

---

## ① Check My Understanding

Questions completed: **5 / 5**

Answers revised after AI hints: **2 / 5**

- Q1: 理解問題規模縮小一半不代表一定是 O(log n)，還需要考慮遞迴分支數。
- Q2: 理解 Big-O 描述的是 n 趨近無限時的成長趨勢，而非所有 n 的實際執行時間。
- Q3: 理解列舉 Power Set 時，輸出大小本身就可能決定時間複雜度下界。
- Q4: 理解 Big-O 會保留主導項並忽略低階項。
- Q5: 理解較小的 Big-O 不代表在所有實際情況下都一定更快。

---

## ② My Misconception

### Before: I thought…

我原本以為只要問題規模每次減半，時間複雜度就一定是 O(log n)。

另外，我對 Big-O 與實際執行時間的差異沒有完全掌握，容易認為 O(n) 一定比 O(n²) 快。

---

### Now: I understand…

現在我知道：

- Big-O 衡量的是 **n 趨近無限時的成長率（asymptotic growth rate）**。
- 遞迴複雜度除了看深度，也要考慮每層產生多少個子問題。
- 較小的 Big-O 不等於所有情況下執行時間都較短。
- 分析問題時必須考慮輸出大小（Output Size）。
- Big-O 分析通常保留主導項（Dominant Term），忽略低階項與常數項。

---

## ③ Challenge the AI

### One AI-generated question I challenged:

第 5 題

> 假設有兩個演算法：
>
> A：O(n log n)
>
> B：O(n²)
>
> 因為 n log n < n²，所以 A 一定比 B 更有效率。

---

### Why?

- [ ] Ambiguous
- [ ] Oversimplified
- [ ] Technically questionable
- [x] Too easy
- [ ] Other: __________

### Brief explanation:

這題的核心概念與第 2 題高度相似，都是區分 Big-O 的漸近成長率與實際執行時間。

在完成前面題目後，已經能直接判斷 Big-O 較小不代表所有情況都比較快，因此挑戰性偏低。

---

## ④ One-Minute Reflection

### One thing I am still unsure about:

我仍然不太確定：

**在什麼情況下可以安全地捨棄較小成長項？**

例如：

- O(n² + n)
- O(n log n + n)
- O(n³ + 1000n²)

雖然課堂上通常直接保留最高階項，但我仍想進一步理解：

1. 為什麼在數學上可以忽略低階項？
2. 什麼時候這種近似是合理的？
3. 在實務工程中，常數項與低階項何時仍然值得關注？

---

## Personal Learning Summary

本次練習最大的收穫，是將「Big-O 描述長期成長趨勢」與「實際執行時間」兩個概念分開理解。

我也開始理解分析演算法時，不應只看問題規模是否縮小，而必須同時考慮遞迴分支數、輸出規模以及主導成長項。