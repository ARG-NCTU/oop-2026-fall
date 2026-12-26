# Name: ____________________
# Date: ____________________
# Topic: Merge Sort、Divide and Conquer、Counting Inversions

## 1. Today’s Challenge

### Core concept from today’s OCW lecture:
利用 Merge Sort 的 Divide and Conquer 思想，在合併兩個已排序子陣列的過程中，同步統計符合條件的配對數量。

---

### AI-generated coding challenge title:
Count Smaller Pairs

---

## 2. My Initial Approach — Before AI Help

### My approach:
我打算使用 Merge Sort。

先將陣列遞迴切成左右兩半，分別計算左半部與右半部內部的符合條件配對數。

接著在 merge 過程中，若 right[j] 小於 left[i]，表示 left[i] 以及其後所有尚未合併的元素都大於 right[j]，因此可一次累加 len(left)-i 個配對，而不需要逐一比較。

最後回傳：

left_inv + right_inv + split_inv

作為總配對數。

---

## 3. AI Tutor Help

### Did you ask the AI Tutor for help?
☐ No — I solved it independently
☑ Yes — I received one or more hints

### The most useful hint/question from AI was:
這題與今天課程中的哪個概念最有關？以及如何將 Merge Sort 的想法轉移到新的問題上？

### It helped me realize that:
Merge Sort 不只能排序資料，也能利用 merge 階段取得跨左右子陣列的資訊，因此可以把排序過程轉換成統計問題。

---

## 4. My Revision

### Did you change your approach or code after interacting with AI?
☑ No
☐ Yes

### What did you change, and why?
在確認題目後，維持 Merge Sort 解法。因為時間複雜度可以從 O(n²) 降低至 O(n log n)，符合題目的資料規模要求。

---

## 5. Verification

### My final program:
☑ Passed the provided examples
☑ Passed additional edge cases
☐ Still has unresolved problems

### One edge case I tested:
Input: []

Expected output: 0

Actual output: 0

---

## 6. One-Minute Reflection

### What idea from the OCW lecture did you transfer to this new problem?
將 Merge Sort 的分割與合併流程遷移到配對計數問題，而不是只拿來完成排序。

### One thing I understand better now:
Merge 階段除了能合併排序結果，也能利用兩個已排序子陣列的特性快速統計資訊，避免暴力枚舉。

### One thing I am still unsure about:
除了 inversion counting 之外，還有哪些問題可以利用 Merge Sort 的 merge 階段進行優化，以及如何判斷某個問題適合 Divide and Conquer。

---

## Code Submitted

```python
def count_smaller_pairs(nums:list[int]) -> int:
    def merge_sort(arr:list[int]) -> tuple[list[int], int]:
        if len(arr) <= 1:
            return (arr, 0)

        mid = len(arr) // 2
        (left, left_inv) = merge_sort(arr[:mid])
        (right, right_inv) = merge_sort(arr[mid:])

        merge = []
        i = j = 0
        split_inv = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merge.append(left[i])
                i += 1
            else:
                merge.append(right[j])
                split_inv += len(left) - i
                j += 1

        merge.extend(left[i:])
        merge.extend(right[j:])

        return merge, left_inv + right_inv + split_inv

    abc, out = merge_sort(nums)
    return out
```
