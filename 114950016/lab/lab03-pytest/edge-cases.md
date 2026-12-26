# Lab03：邊界條件與例外

1. `divide(10, 0)` 應 raise `ValueError`，不是回傳一個數字。
2. `letter_grade(-1)` 和 `letter_grade(101)` 不在允許區間。
3. `letter_grade(90)` 應為 A、`letter_grade(80)` 應為 B。
4. `average([])` 無有效分母，應 raise `ValueError`。
5. 可另外檢查負數、浮點數及單一元素的平均，但新增測試前需釐清函式規格。
