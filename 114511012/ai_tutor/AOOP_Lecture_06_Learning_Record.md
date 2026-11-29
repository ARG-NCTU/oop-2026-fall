# AOOP 2026 · Lecture 6 · AI Tutor Learning Record

**Name**　魏子皓  
**Date**　2026-11-30

## Part A · True or False

**Topic**　Recursion and Dictionaries（遞迴與字典）

### ① Check My Understanding

- Questions completed — **5 / 5**
- Answers revised after AI hints — **0 / 5**（五題的 T／F 判斷皆正確，第 2 題補充了理由的用詞）

### ② My Misconception

**Before**　我用「獨立的副本」描述每一層遞迴呼叫的參數。

**Now**　每一層呼叫有自己的區域參數。呼叫 f(n - 1) 時，內層的 n 綁定到 n - 1 的結果，外層的 n 仍保留原值。如果把同一個 list 傳給內層，兩層的參數也可以指向同一個物件。

### ③ Challenge the AI

**One AI-generated question I challenged**　無。

### ④ One-Minute Reflection

**One thing I am still unsure about**　無。

## Part B · Coding Challenge

### 1. Today’s Challenge

**Core concept from today’s OCW lecture**　用站名當字典的 key 查出分數與下一站，再把後續路線交給遞迴處理。

**AI-generated coding challenge title**　計算路線總分

### 2. My Initial Approach — Before AI Help

我先查目前站點的資料。如果這站沒有下一站，就回傳本站分數。否則把下一站當成新的起點，遞迴求後續路線的總分，再加上本站分數。

### 3. AI Tutor Help

☑ Yes — I received one or more hints

**The most useful hint/question from AI**　「目前這站是最後一站」和「目前根本沒有站」是兩種情況。哪一種要在查字典之前先判斷？

**It helped me realize that**　如果 start 一開始就是 None，先查 stations[start] 會產生 KeyError。這個情況可以在查字典前直接回傳 0。

### 4. My Revision

☑ Yes

我把基底情況改為 start 等於 None 時回傳 0。只要目前有站點，就加上本站分數，並遞迴處理下一站。到了最後一站，下一層接到 None 時會直接回傳 0。

### 5. Verification

- ☑ Passed the provided examples（3 個）
- ☑ Passed additional edge cases（3 個）
- ☐ Still has unresolved problems

| One edge case I tested | Result |
|---|---|
| Input | stations 為空字典，start 為 None |
| Expected output | 0 |
| Actual output | 0 |

其他額外測試包含單站負分與 100 站路線。

### 6. One-Minute Reflection

**What idea did I transfer?**　我把「從目前站開始的路線總分」拆成「本站分數」和「從下一站開始的路線總分」，並用字典取得這兩部分需要的資料。

**One thing I understand better now**　最後一站那層已經取得本站分數。下一層遇到 None 時回傳 0，於是最後一站回傳本站分數加 0，前面等候的呼叫也能依序完成加總。

**One thing I am still unsure about**　無。

**Time complexity**　路線有 n 站，每站處理一次，每層只做固定次數的操作，字典查找以平均 O(1) 計，因此總時間複雜度為 O(n)。
