# Lab03：如何設計測試

採 Arrange–Act–Assert：先準備資料，再呼叫函式，最後比較結果。例外測試使用 `pytest.raises`，避免例外被當成失敗的意外結果。

測試名稱應指出行為，例如 `test_divide_by_zero_raises_error`。每個測試盡量只檢驗一個明確條件；未經實際執行不宣稱已通過新的測試。
