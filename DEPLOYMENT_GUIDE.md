# 數位葡萄園 DigiVineyard｜寫作與部署指南

在 VS Code 開啟 `D:\CodexProjects\Blog-Digi-Vineyard`。下列 PowerShell 指令都在內層網站專案執行。每次發布走「本機草稿 → 專用分支 → GitHub 拉取請求（PR）→ 檢查通過 → 合併 master → Cloudflare 正式部署 → 線上驗收」。

## 1. 建立本次發布分支

```powershell
Set-Location D:\CodexProjects\Blog-Digi-Vineyard\DigiVineyard
git status -sb
git switch master
git fetch origin master
git merge --ff-only origin/master
git switch -c docs/foam-reading
```

每次換一個分支名稱。若有已追蹤檔案的未完成修改，先確認歸屬再切換。遇到衝突或快轉失敗就停下來檢查 `git status` 和 `git log --oneline --left-right master...origin/master`。未追蹤草稿通常會跟著工作目錄保留。

## 2. 寫筆記或文章

- 手機素材可從 LINE 的 `#garden` 歸檔挑選。原稿留在外層 `_inbox`，核對來源和公開範圍後再整理成網站內容。
- 筆記用 `content/notes/foam-reading.md`，一篇記一個觀點。文章用 `content/post/foam-workflow/index.md`，封面和圖片放在同一資料夾。使用封面時加上 `image: "cover.webp"`。
- 檔名或文章資料夾名與網址代稱（slug）一致，採小寫英文和連字號，跨文章和筆記保持唯一。筆記網址為 `/notes/foam-reading/`，文章為 `/p/foam-workflow/`。

筆記範本如下。文章也可套用，記得換掉標題、摘要、日期與 slug。日期用實際台灣時間，可用 `Get-Date -Format 'yyyy-MM-ddTHH:mm:sszzz'` 取得。

```markdown
---
title: "閱讀時如何保留上下文"
date: 2026-12-28T09:00:00+08:00
slug: "foam-reading"
draft: true
description: "先讀連結摘要，再決定是否離開原文。"
tags: [foam, knowledge-management]
categories: []
---

我想比較[[hover-preview|懸停預覽]]和直接開啟新頁面的閱讀體驗。
```

Foam 的工作區設定在外層 `.vscode/settings.json`，排除 `_inbox`、`public` 和 `resources`，連結定義維持 `off`。在雙括號連結上按 F12 檢查目標。網站從目標頁的 `description` 取出懸停摘要，並自動列出引用來源。公開前逐一核對連結目標也能公開。若目標仍是草稿，請改連已發布的內容或先移除該引用。

## 3. 本機預覽與正式建置

Windows 使用專案腳本，需備妥 `D:\HugoCache` 的 Hugo 0.171.0 和 Dart Sass 1.108.2，以及 Python 3。

```powershell
.\scripts\preview-v4.ps1 -IncludeDrafts
```

在瀏覽器開啟 [本機預覽](http://localhost:1313/)，按上方網址規則進入新頁面。檢查圖片、手機版面、懸停摘要和反向連結。按 Ctrl+C 停止。若 1313 已占用，可加 `-Port 1314`。

完成審稿後，將這次要發布的檔案設為 `draft: false`，再用新的暫存目錄測試正式版。

```powershell
$out = Join-Path $env:TEMP ("dv-" + [guid]::NewGuid())
.\scripts\preview-v4.ps1 -BuildOnly -Destination $out
python .\scripts\check-notes.py $out
if ($LASTEXITCODE -ne 0) { throw "筆記檢查失敗" }
Test-Path "$out\notes\foam-reading\index.html"
Test-Path "$out\p\foam-workflow\index.html"
```

只檢查本次要發布的路徑，預期為 True。草稿路徑應為 False。Windows 若遇到圖片快取清理權限錯誤，可使用上述腳本，它會壓縮輸出並略過 `--gc`。若 VS Code 顯示原始雙括號，先核對檔名與 Foam 設定。若網站顯示雙括號，檢查目標是否在正式建置中，以及檔尾是否有自動產生的連結定義。

## 4. 只提交本次發布的檔案

以下示範同時發布一篇筆記和一篇文章。只發布其中一篇時，刪去另一個路徑。

```powershell
git status --short
git add -- content/notes/foam-reading.md content/post/foam-workflow/
git diff --cached --name-status
git diff --cached --check
git diff --cached
git commit -m "docs(garden): 新增 Foam 閱讀筆記與操作文章"
git push -u origin docs/foam-reading
```

確認暫存清單只含預定公開的內容。避免 `git add .`，因為 GitHub 儲存庫可公開讀取已推送的 Markdown，包含標記為草稿的檔案。若誤加檔案，用 `git restore --staged -- 路徑` 取消暫存。推送前確認分支名稱。

## 5. 開 PR 並等候檢查

1. 到 [GitHub 拉取請求](https://github.com/777tycoon/Ianshih/pulls) 選 New pull request。base 選 `master`，compare 選本次分支。核對 Files changed，填寫標題、變更摘要及本機測試結果，再按 Create pull request。
2. 在 PR 的 Checks 確認最新提交的 GitHub Actions `Build site` 中 `build` 工作成功。它會建置正式版、檢查 `/links/`、指定測試草稿和 Bilibili 資源，再檢查筆記連結、摘要、預覽腳本和反向連結。一般文章分支在開 PR 後才觸發這項工作。
3. 確認 Cloudflare Pages 預覽成功，開啟預覽網址試讀。若失敗，查看失敗步驟，在同一分支修正、提交並再次推送，等最新檢查通過。
4. 確認可合併及內容可公開後，選 Merge pull request → Confirm merge。GitHub 目前允許直接推送 master，日常請遵循上述檢查順序。

## 6. 正式部署與驗收

合併後，GitHub Actions 和 Cloudflare Pages 會各自執行。到 [GitHub Actions](https://github.com/777tycoon/Ianshih/actions) 和 [Cloudflare](https://dash.cloudflare.com/) 的 Workers & Pages → ianshih → Deployments 核對同一筆合併提交。確認環境為 Production、分支為 master、部署成功。

開啟 [正式網站](https://digivineyard.com/) 的新頁面，確認正文、圖片、懸停摘要、反向連結及回程。若頁面仍是舊版，先核對部署提交，再強制重新整理。確認後回到本機執行 `git switch master`、`git fetch origin master`、`git merge --ff-only origin/master` 和 `git status -sb`。

若 Cloudflare 建置失敗，查看該次部署的 Build log。核對建置指令 `bash scripts/build-cloudflare.sh`、輸出目錄 `public`、正式環境 `HUGO_VERSION=extended_0.171.0`。腳本要求 Dart Sass 1.108.2。修正原因後重試該次部署，重新核對正式網址。

## 正式部署紀錄

### 2026-12-28 筆記連結檢查

PR #2 合併提交 `980d6f5`，正式部署與建置通過。三篇筆記的四次懸停及四條反向連結均通過線上測試。 [PR #2](https://github.com/777tycoon/Ianshih/pull/2) · [建置紀錄](https://github.com/777tycoon/Ianshih/actions/runs/52216285112)

### 2026-11-25 閱讀版面

- **平台與分支**：Cloudflare Pages 專案 ianshih，production，master。
- **完整提交**：ee47aa0de8c1a691c20f510f009b02b707e4d442。
- **部署完成**：2026-11-25 10:02:01（Asia/Taipei，UTC+8），deploy 階段回傳 success。
- **部署 ID**：23c2e658-66df-4cc5-9da3-dcfc101bf846。
- **變更內容**：閱讀欄寬、正文排版與手機寬表格的區塊水平捲動。
- **正式版本查驗**：2026-11-27 查閱 Cloudflare Pages，該專案的正式部署指向此提交。
- **配色狀態**：截至 2026-11-27，暖白與森林綠仍是 assets/scss/custom.scss 的本機未提交變更，尚未部署。
- **來源**：[GitHub 提交](https://github.com/777tycoon/Ianshih/commit/ee47aa0de8c1a691c20f510f009b02b707e4d442) · [Cloudflare 部署](https://23c2e658.ianshih.pages.dev)。
