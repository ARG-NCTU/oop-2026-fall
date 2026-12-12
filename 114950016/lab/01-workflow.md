# Lab02：Git 三個階段

- Working tree：本機實際編輯中的檔案
- Staging area：`git add` 選好的下一次提交內容
- Commit history：已提交的快照與訊息

```bash
git status
git diff
git add path/to/file
git diff --cached
git commit -m "Explain Git workflow"
```

應在提交前看 diff，避免把不相關作業一起加入。
