# Lab04：繼承與多型

繼承表達 is-a 關係；若要透過基底類別指標呼叫衍生類別實作，成員函式應宣告 `virtual`，覆寫時使用 `override`。

```cpp
struct Base {
    virtual ~Base() = default;
    virtual int value() const = 0;
};
```

具有多型用途的基底類別應注意虛擬解構子，避免透過基底指標刪除衍生物件時產生未定義行為。
