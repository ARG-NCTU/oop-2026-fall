# AOOP 2026 · Lecture 2 · AI Tutor Learning Record

## Part A · True or False

**Topic**　Branching and Iteration（條件分支與迴圈）  
**Date**　2026-11-30

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**

### ② My Misconception

**Before**　五題初答都正確，這次沒有需要修正的是非判斷。

**Now**　第 4 題讓我更了解 `range` 的運作方式。`range(2, 8, 2)` 從 `2` 開始，每次加 `2`，在停止值 `8` 前結束，所以只會產生 `2、4、6`。

### ③ Challenge the AI

**Question I reviewed**　第 4 題，`range(2, 8, 2)` 是否會產生 `2、4、6、8`？

**Why?**　☑ Other（用具體的數列檢查 `range` 的停止值）

**Brief explanation**　我覺得這題設計得好，因為它讓我確認 `range` 的停止值不包含在產生的數列裡。

### ④ One-Minute Reflection

**One thing I am still unsure about**　這次沒有另外提出疑問。

## Part B · Coding Challenge

**Name**　魏子皓  
**Date**　2026-11-30  
**Topic**　用迴圈和條件分支模擬一連串檢查站

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　使用 `for` 逐次處理輸入，以 `if` 判斷狀態，遇到停止條件時用 `break` 結束迴圈。

**AI-generated coding challenge title**　探測車能通過幾個檢查站？

### 2. My Initial Approach — Before AI Help

我先用一個迴圈把每站的耗電量存成清單，再用另一個迴圈模擬探測車通過各站的狀況。每次先檢查電量能否通過，成功才更新電量並檢查是否超過容量。

### 3. AI Tutor Help

☑ Yes — I received one or more hints

**The most useful hint/question from AI**　第一個迴圈把各站耗電量都讀進同一個變數後，第二個迴圈會讀到哪一站的耗電量？

**It helped me realize that**　如果先用一個變數讀完整批輸入，這個變數最後只保留最後一站的耗電量。每一站的耗電量可以在要處理該站時才讀取。

### 4. My Revision

☑ Yes

我把兩個迴圈合併，每次迭代先讀取當前這一站的耗電量，再檢查電量夠不夠。我也修正了條件式裡的變數拼字。這樣既能對每站使用正確的耗電量，也能在電量不足時用 `break` 停止。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（3 個）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | `n = 1, capacity = 10, battery = 4, r = 0`，唯一一站耗電 `4` |
| Expected output | 第一行 `1`，第二行 `0` |
| Actual output | 第一行 `1`，第二行 `0` |

### 6. One-Minute Reflection

**What idea did I transfer?**　我用 `for` 依序處理每一站，用條件式判斷能否通過，遇到電量不足時用 `break` 結束。

**One thing I understand better now**　`i` 從 0 開始。如果在第 `i + 1` 站失敗，前面就已經通過了 `i` 站，所以應該印出 `i`。

**One thing I am still unsure about**　這次沒有另外提出疑問。

**Time complexity**　最壞情況逐一處理所有 `n` 站，每站只做固定次數的操作，所以時間複雜度是 `O(n)`。
