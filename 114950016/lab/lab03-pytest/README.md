# Lab03：pytest 單元測試

來源：課程倉庫原有 `114950016/lab03-pytest/` 下四個本人檔案。

執行：
```bash
python -m pip install pytest
python -m pytest -q
```

`calculator.py` 測試加法、除法及除以零的異常；`grade.py` 測試成績等第、分數邊界及平均數空清單異常。測試原始碼使用 `assert` 及 `pytest.raises`。
