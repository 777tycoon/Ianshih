# Stack v4 本機遷移與驗收紀錄

日期：2026-12-02（Asia/Taipei）。分支：`feat/stack-v4-migration`。
狀態：本機建置與預覽驗收通過；未 push、未合併、未部署。

## 回退基準

- `573064c`：`fix(a11y): 補強語法運算子與搜尋提示文字對比`。
- 此提交在 `design/digital-garden-phase1` 保存已驗收的對比修正與既有部署紀錄，再由它建立本遷移分支。
- 原本的 Hugo 0.154.5 與 v3 基準建置保留，不覆蓋系統 PATH。
- 切回基準前先保存本分支的未提交工作；不要使用 `reset --hard` 或 `clean`。

## 固定版本

| 工具 | 版本／位置 |
|---|---|
| Stack | `github.com/CaiJimmy/hugo-theme-stack/v4 v4.0.3`，由 go.mod/go.sum 鎖定 |
| Hugo | 官方 Extended 發行套件 `0.171.0`，`D:\HugoCache\tools\hugo-0.171.0\hugo.exe` |
| Dart Sass | `1.108.2`，`D:\HugoCache\tools\sass-1.108.2\dart-sass` |
| 快取 | `D:\HugoCache`，避開 Windows 長路徑 |

Hugo ZIP SHA256：`DFB3CE650476A9DD310F3A0A46AF48E57842C7F19460BF2D5D17E023FE12B21F`，已與官方 checksums 核對。
Dart Sass ZIP SHA256：`8C9F35AC5A82090B36DF59D3F411FE4403CE04332DFF5ABBFC633C91B5E3FE13`。

## 相容性處理

- `layouts/partials` → `layouts/_partials`，`layouts/shortcodes` → `layouts/_shortcodes`。
- `index.html` → `home.html`；`index.llms.txt` → `home.llms.txt`。
- 模組只保留一個 v4 匯入，避免原本 theme 與 module 重複載入。
- 語系改為 `zh-hant-tw`，locale 使用 `zh-Hant-TW`；沿用 YYYY-MM-DD 日期格式。
- 頭像改用 v4 字串設定；favicon 增加 assets 資源副本，既有 static 圖示仍保留。
- `imageProcessing.cover` 改為 `imageProcessing.thumbnail`，首頁圖片資源與文章 details 呼叫改用 v4 介面，保留首張圖片優先載入。
- 側欄以 v4 模板為基礎，保留原生按鈕、aria-pressed 與鍵盤焦點。
- WikiLink 轉換與程式碼範例保護繼續生效；未修改文章正文。
- JSON-LD 改用新頭像介面與 `site.Language.Locale`。
- 新版 Hugo 移除舊 Analytics 內建模板，head 改呼叫專案既有停用 partial；沒有啟用追蹤。
- gist 使用本機 shortcode，保留原有嵌入行為；第三方播放器功能未列為通過。
- 首頁 RSS 原有 18 筆（含 3 個功能頁）以相容模板保留，沒有因 v4 預設篩選而刪減訂閱項目。
- v4 搜尋索引使用相對 URL；以網站 URL 正規化後，15 篇文章的目標網址完全一致。
- 更新主題工作流程改用 Hugo 0.171.0 與明確的 Stack v4.0.3，避免排程自動漂移版本。未執行遠端工作流程。

## 本機啟動

在專案根目錄執行：

```powershell
powershell.exe -NoProfile -File .\scripts\preview-v4.ps1
```

或雙擊 `D:\HugoCache\Preview-DigiVineyard-v4.cmd`。
預覽僅綁定 `127.0.0.1`，網址為 http://localhost:1313/；在啟動視窗按 Ctrl+C 停止。
啟動腳本會檢查 Hugo 與 Dart Sass 精確版本，並只在程序期間設定 PATH 與 HUGO_BUILD_NOJSCONFIGINASSETS。
若將專案搬到其他電腦，需先安裝上述工具，並以 `-HugoPath`、`-SassDirectory`、`-CacheDirectory` 指定位置。
舊的 `Preview-DigiVineyard.cmd` 保留作為 v3 使用，不能用來建置本分支。

正式模式本機建置（不發布）：

```powershell
powershell.exe -NoProfile -File .\scripts\preview-v4.ps1 -BuildOnly
python .\scripts\verify-migration.py --baseline D:\HugoCache\migration-v3-baseline --candidate D:\HugoCache\migration-v4-build
```

## 驗收結果

| 項目 | 結果與證據 |
|---|---|
| Hugo 正式模式壓縮建置 | PASS：94 頁、9 個分頁、36 個別名，與 v3 數量一致 |
| HTML 輸出路徑 | PASS：100 個 HTML 相對路徑完全一致 |
| 文章內容與錨點 | PASS：15 篇文章正文與標題錨點一致；程式碼內沒有誤轉換的 WikiLink |
| 搜尋索引 | PASS：15 筆，正規化後網址一致 |
| RSS | PASS：18 筆，順序與網址一致 |
| llms.txt | PASS：輸出存在 |
| 首頁＋15 篇文章＋搜尋頁 | PASS：1440px／390px、淺色／深色，共 68 組本機瀏覽器檢查 |
| 文字對比 | PASS：可量測文字樣本最低值為淺色 4.61:1、深色 5.23:1；不含裝飾 emoji 與第三方 iframe |
| 閱讀版面 | PASS：桌面正文 18px／760px，手機 17px；1024px 斷點另驗證 18px／760px |
| 文章資訊對齊 | PASS：分類、標題、摘要、日期資訊及文章頁尾與正文對齊 760px |
| 圖片／表格／程式碼 | PASS：未發現破圖或未受控溢出；手機寬表格與長程式碼保留區塊內水平捲動 |
| 搜尋互動 | PASS：手機搜尋 Obsidian 顯示 5 個結果，未記錄到前端錯誤 |
| PhotoSwipe v5 | PASS：開啟 Image 1、切換到 Image 2、關閉成功 |
| 明暗按鈕 | PASS：實際切換配色，aria-pressed 同步 |

## 已知限制與發布前條件

- Stack v4.0.3 上游仍使用 Sass @import 與舊全域函式，Dart Sass 會回報棄用警告；目前建置成功，未壓制警告或修改模組核心。
- 基準與候選都沒有輸出 robots.txt，因原設定放在 pagination 表格內；本次不順帶改變其行為。
- 尚未測試實體手機、完整輔助科技、圖片內文字及第三方嵌入內容的完整無障礙／播放行為。
- Cloudflare Pages、production 分支與雲端環境沒有變更。正式發布前需另行確認雲端使用 Hugo 0.171.0 並能執行 Dart Sass 1.108.2；不可沿用舊建置環境直接推送。
- 本分支的遷移變更已整理為本機 Git 提交，附修改摘要與驗收結果；沒有 push 或部署。

## 官方參考

- [Stack v4 遷移指南](https://stack.cai.im/guide/upgrade-to-v4)
- [Stack v4.0.3](https://github.com/CaiJimmy/hugo-theme-stack/releases/tag/v4.0.3)
- [Hugo 0.171.0](https://github.com/gohugoio/hugo/releases/tag/v0.171.0)
- [Hugo Dart Sass 要求](https://gohugo.io/functions/css/sass/)
