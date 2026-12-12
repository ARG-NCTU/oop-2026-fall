# Lab04：C++ 引數傳遞與參考

傳值會複製參數，傳參考可直接操作呼叫端物件。只讀但不希望複製時可用 `const T&`。

```cpp
void add_one(int& value) { value += 1; }
void inspect(const std::string& text) { /* read only */ }
```

指標可用 `nullptr` 表示沒有目標；參考通常必須在建立時綁定有效物件，且不能重新綁定另一個物件。
