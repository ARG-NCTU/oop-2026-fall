# Lab02：推送與衝突處理

```bash
git status
git branch --show-current
git pull --ff-only
git push origin main
```

若 push 顯示 non-fast-forward，通常是遠端有新 commit；先取得更新並解決衝突，再重試。不可直接用 `--force` 覆蓋同學的提交。推送後可在 GitHub 檢查路徑與 commit。
