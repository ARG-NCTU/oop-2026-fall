# Lab 08 — LeetCode 入門與 C 語言解題

姓名：高芮妮｜學號：114950016

## 題目與作法

| 題號 | 題目 | 檔案 | 方法 | 時間 | 額外空間 |
|---|---|---|---|---|---|
| 1 | Two Sum | `two_sum.c` | 使用雙層迴圈找不同索引的配對 | O(n²) | O(1) |
| 20 | Valid Parentheses | `valid_parentheses.c` | 用字元陣列實作堆疊，依後進先出配對 | O(n) | O(n) |
| 121 | Best Time to Buy and Sell Stock | `best_stock_profit.c` | 一次掃描，維持先前最低買入價與最大獲利 | O(n) | O(1) |

題目連結：[Two Sum](https://leetcode.com/problems/two-sum/)、[Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)、[Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)。

### 解題要點

**Two Sum：** 回傳的是索引而不是數值。內層迴圈從 `left + 1` 開始，避免使用同一元素兩次。`malloc()` 取得的結果陣列由呼叫端釋放。

**Valid Parentheses：** 只計算括號個數不足以判定合法，例如 `([)]` 的數量正確但閉合順序錯誤。每看到右括號，都要與最近尚未配對的左括號比較。函式在每個回傳路徑都應處理已配置的記憶體。

**Best Time to Buy and Sell Stock：** 僅可先買後賣，而且只能交易一次。記錄遍歷到今天之前的最低買價，才能確保時間順序正確。一路下跌時獲利為 0。

## 本機驗證

```bash
gcc -std=c11 -Wall -Wextra -pedantic two_sum.c valid_parentheses.c best_stock_profit.c test_local.c -o test_local
./test_local
```

測試涵蓋配對、相同數值、無解、括號巢狀與錯誤順序、空字串、上升與下降股價、單一日期。這些是本機測試，不等於已取得 LeetCode 的 Accepted 紀錄。

## 心得整理

這三題分別讓我練習雙層迴圈、堆疊與一次掃描。特別容易忽略的是規格：Two Sum 要兩個不同的索引；括號題需同時符合類型與順序；股票題不能使用未來的低價去買進過去的高價。另外在 C 語言中，寫出演算法之外，也必須確認 `malloc` 的失敗處理與 `free` 的責任。

參考資料：課程範例 `112511004/Lab08` 的題目安排；程式為另行撰寫的版本，並非該同學原始碼的複製。
