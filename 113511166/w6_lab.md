## Lab 05：MOOS-IvP（1）

**Lab 目標**：認識 MOOS-IvP 自主導航框架，完成安裝與編譯，執行範例任務，並修改任務設定。

**重點整理**
- **MOOS-IvP**（Mission Oriented Operating Suite – Interval Programming）是開源的 C++ 自主導航軟體框架；MOOS 來自 Oxford Robotics Institute，IvP Helm 來自 MIT LAMSS。
- **解決的核心問題**：
  1. 所有應用程式（MOOSApp）彼此獨立，只透過中央的 MOOSDB 以發布／訂閱（Publish-Subscribe）方式溝通。
  2. 後座駕駛架構（Backseat Driver）：把載具分成前座（硬體層）與後座（智慧決策層）。
  3. 用效用函數（Utility Function）疊加各個行為的評分，在決策空間中找出總分最高的組合，解決多目標衝突。
- **MOOS-IvP 與 ROS 比較**：MOOS-IvP 為海洋無人載具（AUV/USV）設計，採星型拓撲（所有節點連向 MOOSDB），每艘船有獨立的 MOOSDB，能適應極低頻寬的水聲通訊，核心定位是決策（IvP Helm）；ROS 為陸地機器人設計，採 P2P 拓撲（透過 ROS Master），較依賴高頻寬網路，核心定位是感測資料管道與工具箱。現代系統常用「ROS 2 + MOOS-IvP」橋接。
- **安裝流程**：安裝相依套件 → `git clone` MOOS-IvP（v24.8.1）→ `./build.sh` 編譯 → 把 `~/moos-ivp/bin` 加入 PATH → 用 `which MOOSDB` 驗證；以 `pAntler alpha.moos` 啟動範例任務。
- **主要程式**：MOOSDB、uSimMarineV22（模擬）、pHelmIvP（決策）、pMarinePIDV22（控制）、pMarineViewer（GUI）、pNodeReporter、pLogger、uProcessWatch；行為設定檔（`.bhv`）中的 `waypt_survey`、`waypt_return`。

**Demo 任務（已完成並通過）**
- 將船隻改成自己喜歡的顏色
- 將移動軌跡改為正方形
- 新增 MUCHSLO、MUCHFST 兩個按鈕，將速度分別設定為 1.0 和 4.0 m/s
- 解釋如何改變船隻的轉向反應

**本週 OCW 的關聯**：本週學習程式效率；MOOS-IvP 的 Helm 要在「航向 × 航速」的決策空間中快速找出最佳解，正是效率的實際應用。