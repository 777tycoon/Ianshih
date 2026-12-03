# Stack v4 最終整體回歸驗收

日期：2026-12-03（台灣）
分支：feat/stack-v4-migration；已提交基準：1ab3558，另包含目前未提交的對比修正、預覽開關與測試草稿。

結論：本次閱讀版面及對比修改的回歸檢查通過，沒有發現新的文字對比、圖片載入或頁面溢出問題。手機橫向長流程圖仍需放大；外部影音不列為通過。本次只新增驗收文件，沒有再改樣式、文章正文、字級或欄寬，未 commit、push 或部署。

## 驗收範圍與方法

- Hugo 0.171.0、Stack v4.0.3、Dart Sass 1.108.2。
- 預覽：[首頁](http://localhost:1315/)、[功能測試草稿](http://localhost:1315/p/stack-v4-feature-check/)。
- 首頁＋全部 15 篇正式文章＋1 篇測試草稿，共 17 頁。
- 桌面 1440×900、手機 390×844 CSS viewport，各含淺深色：共 68 組。
- 所有頁面均以瀏覽器 DOM 與 computed style 檢查正文尺寸、實際背景／文字色、圖片與區塊邊界，並以代表畫面及實際互動複查。不是逐頁逐畫面人工目測，也不是實體手機測試。
- 文字以直接文字節點取樣，同色彩／字級／背景組合去重；共讀取 4,716 個節點出現次數，並非 4,716 種獨立色彩。排除隱藏區域、裝飾 emoji、SVG（Mermaid 另測）、外部 iframe 內文。
- 背景逐層合成 alpha，依 WCAG 相對亮度計算；一般文字統一以 4.5:1 驗收，取穩定配色狀態，不把模式切換過場動畫當成最終色。數值顯示至小數兩位，判定使用未捨入值。

## 首頁與文章文字對比

| 尺寸／模式 | 頁面數 | 最低文字對比 | 不足 4.5:1 | 頁面水平溢出 |
| --- | ---: | ---: | ---: | ---: |
| 桌面淺色 | 17 | 4.70:1 | 0 | 0 |
| 桌面深色 | 17 | 5.23:1 | 0 | 0 |
| 手機淺色 | 17 | 4.70:1 | 0 | 0 |
| 手機深色 | 17 | 5.23:1 | 0 | 0 |

最低值位於 GitHub Actions 文章的程式碼語法色；正文、標題、摘要、分類、日期、閱讀時間、頁尾、連結及程式碼取樣均未發現穩定狀態對比失敗。Shortcodes 的 GitLab 程式碼在動態載入後另行複查，穩定淺深色皆通過。

| 頁面（路徑） | 淺色最低 | 深色最低 | 四組結果 |
| --- | ---: | ---: | --- |
| / | 5.90 | 8.87 | 通過 |
| /p/chatgpt-status-check-and-troubleshooting/ | 5.90 | 7.23 | 通過 |
| /p/why-i-chose-chatgpt-plus/ | 5.90 | 7.23 | 通過 |
| /p/llm-wiki-blog-youtuber/ | 5.90 | 8.74 | 通過 |
| /p/obsidian-hugo-github-actions-automation/ | 4.70 | 5.23 | 通過 |
| /p/obsidian-hugo-wikilinks-fix-guide/ | 5.90 | 7.23 | 通過 |
| /p/second-brain/ | 5.90 | 7.23 | 通過 |
| /p/obsidian-your-second-brain/ | 5.90 | 7.23 | 通過 |
| /p/how-use-theme/ | 5.90 | 8.74 | 通過 |
| /p/how-post/ | 5.90 | 8.24 | 通過 |
| /p/hugo-reinstall-feeling/ | 5.90 | 9.21 | 通過 |
| /p/hello-world/ | 5.90 | 7.23 | 通過 |
| /p/markdown-syntax-guide/ | 5.90 | 6.48 | 通過 |
| /p/image-gallery/ | 5.90 | 6.48 | 通過 |
| /p/shortcodes/ | 5.90 | 7.23 | 通過 |
| /p/math-typesetting/ | 5.90 | 8.24 | 通過 |
| /p/stack-v4-feature-check/ | 5.79 | 5.67 | 通過 |

## 字級與 760px 欄寬

- 16 個文章／測試頁的四組檢查皆維持桌面正文 18px、手機正文 17px。
- 桌面有效文字寬 760px；手機有效文字寬約 305.2px（依瀏覽器捲軸與既有內距計算）。
- 圖片封面、既有文章資訊與正文排版未作變更；本次沒有新增版型調整。

## Mermaid 流程圖驗收

- 測試頁的垂直條件流程圖與六節點水平流程圖，四組皆成功渲染。
- 淺深色切換能更新圖表，沒有遺失文字或節點。
- 節點文字對比：淺色最低 10.83:1、深色最低 10.17:1。
- 分支「是／否」：淺色約 10.31:1（保守背景端點值），深色 6.26:1。
- 四組皆開啟放大視窗，分支文字色正確；關閉與 Escape 正常。縮放按鈕完整操作另見先前功能驗收紀錄，本次沒有修改其行為。
- **閱讀限制保留**：水平圖桌面內嵌等效文字約 12.04px，手機約 4.83px。手機直接內嵌閱讀不合格，需 Expand／Reset 100% 閱讀；不能因沒有溢出就宣告可直接閱讀。垂直圖維持 16px，沒有縮小。

## Markdown 提示區塊驗收

四組皆正確呈現 NOTE / TIP / IMPORTANT / WARNING / CAUTION，以及自訂標題 NOTE，共六塊；一般引用維持原樣。

| 文字 | 淺色最低 | 深色最低 | 結果 |
| --- | ---: | ---: | --- |
| 提示標題 | 5.79:1 | 5.67:1 | 通過 |
| 提示正文 | 11.33:1 | 10.55:1 | 通過 |
| 提示內連結 | 7.59:1 | 7.42:1 | 通過 |
| 行內程式碼 | 6.88:1 | 8.87:1 | 通過 |

提示文字、內距、換行與邊界正常，未發現水平溢出。焦點樣式與修正色碼詳見 [功能驗收](stack-v4-feature-validation.md)。

## 圖片、表格與程式碼驗收

- **圖片**：另補查完整 main 區域，包含封面、正文、相關文章縮圖與 GitLab 標誌。每組 29 個圖片出現位置，四組共 116 次；捲到頁底、將相關文章列最後一個連結移入可視範圍後，皆 complete=true、naturalWidth>0，未發現圖片越出其卡片邊界。這些是出現次數，並非 116 張不同圖片。
- 原本未進入畫面的 lazy loading 縮圖不會立即載入；實際橫向滑動相關文章列後會載入，不列作破圖。
- **圖片燈箱**：Image gallery 在桌面、手機及淺深色皆可開啟 Image 1、切換為 2 / 2 並關閉，未見卡住或版面外溢。
- **一般表格**：Markdown Syntax Guide 的三張表格均未引起頁面外溢；程式碼行號表格獨立辨識，沒有套用一般表格捲動規則。
- **手機寬表格實際捲動**：區塊 clientWidth 約 305px、scrollWidth 580px；深色從 scrollLeft=0 捲至約 274.4px，淺色捲回 0；全程頁面 scrollX=0，可讀到 A–F 全欄。
- **程式碼**：檢查各篇 fenced code、行內程式碼、行號、diff、運算子及一般 pre；寬內容受自己的 overflow-x:auto 管理，未造成頁面外溢。
- **手機程式碼實際捲動**：diff 範例 clientWidth 約 283px、scrollWidth 437px，實際捲至 scrollLeft 約 154.4px；頁面 scrollX=0。語法色對比達標。

## 正式建置與草稿隔離

執行：

```powershell
./scripts/preview-v4.ps1 -BuildOnly -Destination D:\HugoCache\final-regression-production-20261203
python scripts/verify-migration.py --baseline D:\HugoCache\migration-v3-baseline --candidate D:\HugoCache\final-regression-production-20261203
```

- 正式建置成功：94 pages、9 paginator pages、36 aliases；上游 Sass 棄用警告仍存在，沒有建置錯誤。
- 100 個 HTML 路徑與 v3 基準一致；15 篇文章正文及標題錨點保持一致。
- WikiLink 在程式碼中的字面內容未錯誤轉成連結。
- 搜尋 15 筆記錄與 RSS 18 筆條目 URL 保持一致，llms.txt 存在。
- 測試草稿路徑未輸出；搜尋正式 HTML/XML/JSON/TXT 無測試 slug。
- robots.txt 與基準皆不存在，沒有在本次擴大修改。
- `git diff --check` 通過。

## 外部服務與驗收邊界

- Console 捕捉到 Bilibili 外部 `bili-user-fingerprint.min.js` 的 `report is not found` 錯誤；未捕捉到本站來源的 error。未藉此推斷外部影片播放正常，亦未修改第三方嵌入。
- 外部 Bilibili／Tencent／YouTube iframe 僅確認容器沒有導致版面外溢；其播放器內部文字、登入／地區限制、播放與第三方可用性不列為通過。
- 本次沒有實體手機、觸控手勢、螢幕閱讀器、全瀏覽器或全站無障礙認證。
- CSS viewport 測試尺寸已於完成後還原。

## 最終交付狀態

本次新增此驗收文件；原有 custom.scss、preview-v4.ps1、測試草稿及前次功能驗收文件保持未提交狀態。沒有 push、部署、合併或修改遠端設定。

## 後續更新：預設淺色與移除 Bilibili（2026-12-03）

- 查核 `config/_default/params.toml`：原設定即為 `[colorScheme] default = "light"`、toggle=true。本次未虛構設定變更；先前預覽為深色的原因是瀏覽器記住驗收時的選擇。
- 以未使用過的本機來源 localhost:1316 驗證首次首頁為 light；桌面 1440px 與手機 390px 的 Shortcodes 頁皆為淺色，正文各為 18px、17px，手機無水平溢出。
- 已透過模式按鈕將原 localhost:1315 預覽偏好切回淺色，重新載入後仍為 light。保留讀者手動切換及記住偏好的原生功能；不是每頁強制覆蓋讀者選擇。
- 移除 Shortcodes 範例的 Bilibili 標題與嵌入；將本機 bilibili shortcode 改為空覆寫，移除播放器 HTML 與外部載入網址，避免回退到模組內原生播放器模板。
- 預覽 DOM 無 Bilibili／hdslb iframe 或 script 來源。正式建置至 D:\HugoCache\light-no-bilibili-20261203 成功（94 pages）；搜尋全部 HTML/JS/JSON/XML 無 bilibili、hdslb、bili-user 字串。
- 上文 Bilibili 錯誤是移除前的歷史結果；本次已移除其載入來源。其他外部影音仍未驗收播放。
- 字級、760px 欄寬及配色樣式未再調整；git diff --check 通過；未 commit、push 或部署。
