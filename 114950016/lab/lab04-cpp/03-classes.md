# Lab04：封裝與類別

類別將資料與操作資料的函式放在一起；`private` 可避免外部程式直接破壞內部狀態，`public` 定義使用介面。

```cpp
class Counter {
private:
    int value = 0;
public:
    void increment() { ++value; }
    int get() const { return value; }
};
```

思考：初始化、不變量和介面清楚，比任意暴露欄位更有利於維護。
