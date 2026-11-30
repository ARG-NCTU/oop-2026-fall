## Lab 07：pybind11 —— 讓 Python 呼叫 C++

**Lab 目標**：了解 pybind11 的用途與基本綁定語法，完成成績分析 Mini Lab，從 Python 呼叫 C++ 函式與類別。

**重點整理**
- **為什麼需要 pybind11**：結合 Python 的開發效率與 C++ 的既有程式碼及運算效能，不需要重寫整套專案。
- **NumPy vs pybind11**：NumPy 適合現成的陣列與統計運算；pybind11 適合既有的 C++ 函式庫與客製演算法，但呼叫與型別轉換也有成本。原則：NumPy 有現成運算先用 NumPy，需要自訂 C++ 邏輯時用 pybind11。
- **效能比較（100 萬筆成績，每筆 +10、限制在 0～100 後求平均）**：Python 逐筆迴圈 162.9 ms；NumPy 向量化 3.34 ms（約快 49 倍，但多個運算會產生中間陣列）；pybind11 + C++ 0.86 ms（約快 190 倍，把條件運算合併為單趟，直接讀取 ndarray）。
- **流程**：撰寫 C++（`grade.cpp`）→ 撰寫綁定（`PYBIND11_MODULE`、`m.def`、`py::class_`）→ 用 g++ 編譯成 `.so` → 在 Python 中 `import gradecpp`。模組名稱必須一致。
- **語法**：
  - `m.def("add_bonus", &add_bonus)`：公開 C++ 函式
  - `#include <pybind11/stl.h>`：讓 Python list 轉成 `std::vector`（會複製資料）
  - `py::class_<GradeBook>(m, "GradeBook").def(py::init<>()).def("add", &GradeBook::add)`：公開 C++ 類別、建構子與方法
  - C++ 的 `std::invalid_argument` 在 Python 端會變成 `ValueError`
- **編譯**：`g++ -O2 -shared -std=c++17 -fPIC $(python -m pybind11 --includes) grade.cpp -o "gradecpp$(python3-config --extension-suffix)"`；修改 C++ 後必須重新編譯。

**Mini Lab（已完成，`python lab.py` 三關皆 PASS）**
1. Task 1：`add_bonus(score, bonus)`，加分後最高 100 分（函式綁定 `m.def`）
2. Task 2：`average_scores(list)`，Python list → C++ vector 計算平均，空清單丟出 `invalid_argument`
3. Task 3：`GradeBook` 類別，Python 建立 C++ 物件並呼叫 `add`、`count`、`average`（`py::class_`）

**本週 OCW 的關聯**：本週的貪婪演算法與 Lab 都在權衡「效率」：貪婪法用 O(n log n) 換取不一定最佳的解；pybind11 則是把運算密集的部分交給 C++，以換取更快的執行速度。