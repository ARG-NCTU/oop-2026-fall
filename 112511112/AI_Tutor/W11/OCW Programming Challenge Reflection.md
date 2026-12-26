# OCW Programming Challenge Reflection

**Name:** ____________________  
**Date:** 2026-11-30  
**Topic:** Recursive Subset Generation / Recursion / Divide and Conquer Thinking

---

# 1. Today's Challenge

## Core concept from today's OCW lecture:

利用遞迴將問題拆解為「選取目前元素」與「不選取目前元素」兩種情況，並透過遞迴探索所有可能的子集合。

---

## AI-generated coding challenge title:

**Subset Sum Counter**

計算有多少個子集合的元素總和恰好等於指定的 target。

---

# 2. My Initial Approach — Before AI Help

Before asking AI for hints, briefly describe how you planned to solve the problem.

## My approach:

我會使用遞迴的方式處理。

對於每個元素，都有兩種選擇：

- 選取該元素
- 不選取該元素

遞迴過程中維護目前累積和 current_sum。

當所有元素都處理完成後，檢查 current_sum 是否等於 target。

若相等則計數 1，否則計數 0。

最後將所有遞迴分支的結果加總。

---

# 3. AI Tutor Help

## Did you ask the AI Tutor for help?

☐ No — I solved it independently  
☑ Yes — I received one or more hints

## The most useful hint/question from AI was:

AI 詢問我：

- 遞迴函式應該回傳什麼？
- Base Case 成功與失敗時應回傳什麼數值？
- 兩個遞迴分支的結果應該如何合併？

## It helped me realize that:

我不需要回傳所有子集合。

遞迴函式只需要回傳「符合條件的子集合數量」。

因此：

- 成功 Base Case 回傳 1
- 失敗 Base Case 回傳 0
- 最後將 pick 與 not_pick 的結果相加

即可得到答案。

---

# 4. My Revision

## Did you change your approach or code after interacting with AI?

☐ No  
☑ Yes

## What did you change, and why?

一開始只想到使用選或不選的遞迴。

在討論過程中進一步明確定義：

- 遞迴函式的回傳值
- Base Case 的設計
- 如何合併子問題結果

最後確認應回傳整數計數值，而非儲存所有子集合。

這讓解法更簡潔。

---

# 5. Verification

## My final program:

☑ Passed the provided examples  
☑ Passed additional edge cases  
☐ Still has unresolved problems

## One edge case I tested:

Input:

```python
nums = []
target = 0
```

Expected output:

```python
1
```

Actual output:

```python
1
```

原因：空集合的總和為 0，因此存在一個符合條件的子集合。

---

# 6. One-Minute Reflection

## What idea from the OCW lecture did you transfer to this new problem?

我套用了 genSubsets() 的核心遞迴思想。

對每個元素進行：

- 選取
- 不選取

兩種決策。

透過遞迴列舉所有可能的子集合，再統計符合條件的解。

---

## One thing I understand better now:

我更理解如何把「產生所有子集合」的遞迴模式，轉換成其他問題的求解方式。

重點不在於重寫相同程式，而是在於轉移選／不選的遞迴結構。

---

## One thing I am still unsure about:

當輸入規模變大時，例如 n = 40、50 或更大，

此類遞迴列舉所有子集合的方法會產生 O(2^n) 的時間複雜度。

我仍不確定有哪些常見技巧可以降低複雜度，例如：

- Memoization
- Dynamic Programming
- Meet-in-the-Middle

以及它們適合套用的情境。

---

# Final Solution Summary

```python
def count_subsets(nums:list[int], target:int) -> int:
    def dfs(index:int, current_sum:int) -> int:
        if index == len(nums):
            return int(current_sum == target)

        pick = dfs(index + 1, current_sum + nums[index])
        not_pick = dfs(index + 1, current_sum)

        return pick + not_pick

    return dfs(0, 0)
```

### Correctness Idea

- 每個元素恰好考慮一次
- 每個元素都有選與不選兩種情況
- 所有子集合都被枚舉一次
- 不會重複計數
- 不會遺漏合法解

### Time Complexity

O(2^n)

### Lecture Concept Transferred

從 genSubsets() 轉移出的選／不選遞迴結構，而非 Binary Search 的搜尋區間縮減概念。
