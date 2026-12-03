# Stack v4 Mermaid 與提示區塊對比修正驗收

日期：2026-12-03（台灣）。目前結論：本次要求修正的文字在四種本機預覽組合均達至少 4.5:1；正文維持桌面 18px、手機 17px，桌面有效欄寬 760px。未 commit、push 或部署。

## 修改內容

- `assets/scss/custom.scss`：分別覆寫淺深色五類提示語意色，保留原有提示底色；標題及左側色線同步使用新語意色。
- 深色提示內連結改用既有 accent 淺綠；保留底線，hover / focus-visible 使用更亮的 accent-color-darker，既有鍵盤焦點框保留。
- Mermaid 深色 edgeLabel 改為 #edf2e9，涵蓋內嵌圖與放大視窗；以 scoped !important 覆寫產生的 SVG ID 色彩規則，沒有變更節點、背景、字級或圖表尺寸。
- 測試草稿為其餘四類提示補上頁內連結，讓五種背景都有連結測試樣本。
- 先前新增的 preview helper IncludeDrafts 開關與測試草稿保留；沒有修改正式文章。

## 桌面與手機驗收

本機預覽：[測試頁](http://localhost:1315/p/stack-v4-feature-check/)。原 1314 埠已占用，因此本次使用 1315。

啟動方式：`powershell -ExecutionPolicy Bypass -File ./scripts/preview-v4.ps1 -IncludeDrafts -Port 1315`

以瀏覽器 1440×900、390×844 CSS viewport，各驗收淺深色，共四組。以 computed style 的實際色彩與所有祖先背景逐層 alpha 疊合後，使用 WCAG 相對亮度公式量測；下列數字四捨五入至小數兩位，判定使用未捨入值。

| 提示標題 | 淺色 | 深色 | 結果 |
| --- | ---: | ---: | --- |
| NOTE（含自訂標題） | 5.83:1 | 5.99:1 | 通過 |
| TIP | 6.14:1 | 7.05:1 | 通過 |
| IMPORTANT | 6.19:1 | 5.67:1 | 通過 |
| WARNING | 5.82:1 | 6.36:1 | 通過 |
| CAUTION | 5.79:1 | 5.91:1 | 通過 |

| 文字與版面 | 淺色 | 深色 |
| --- | ---: | ---: |
| 提示正文最低對比 | 11.33:1 | 10.55:1 |
| 五類提示連結最低對比 | 7.59:1 | 7.42:1 |
| 行內程式碼最低對比 | 6.88:1 | 8.87:1 |
| Mermaid 節點文字最低對比 | 10.83:1 | 10.17:1 |
| Mermaid 分支「是／否」文字 | 10.32:1 | 6.26:1 |

- 桌面 18px／有效文字寬 760px；手機 17px／約 305.2px 文字寬。四組均未發現頁面或提示區塊水平溢出，兩張流程圖都成功渲染。
- 同頁淺深色切換後圖表與提示顏色正確更新；以畫面確認桌面、手機的標題、正文、連結與段落呈現。
- 深色桌面與手機放大視窗的分支文字均為 #edf2e9 對 #585858，6.26:1；Escape 關閉正常。
- 深色提示連結以 Tab 檢查五類及自訂標題區塊：focus-visible 有實線焦點框，文字由正常淺綠轉為更亮的焦點色；轉場中取樣亦高於正常色最低對比。hover 與 focus-visible 共用同一色彩規則，未另做指標懸停狀態逐項量測。
- 本次預覽未捕捉到 JavaScript console error。

## 正式建置與隔離檢查

- Hugo 0.171.0 / Stack v4.0.3 / Dart Sass 1.108.2。
- `./scripts/preview-v4.ps1 -BuildOnly -Destination D:\HugoCache\feature-contrast-production-20261203` 成功：94 pages。
- 正式輸出不含測試頁路徑；搜尋 HTML/XML/JSON/TXT 無測試 slug，草稿沒有進入正式輸出。
- `git diff --check` 通過；仍只有已知上游 Sass 棄用警告。
- 現有未提交變更：custom.scss、先前的 preview-v4.ps1、測試草稿、此驗收報告。

## 既有限制

本次通過的是測試頁中原生 Mermaid 流程圖及提示文字的色彩對比。手機為瀏覽器窄視窗驗收，未以實體手機測試觸控。水平六節點圖的內嵌字仍會縮小，需 Expand 後閱讀；本次未變更這項版面行為，也不是全站無障礙認證。

---

以下保留 2026-12-02 修正前的驗收紀錄；其中失敗項目與「尚未執行」是當日狀態，以本頁上方 2026-12-03 結果為準。

# Stack v4 Mermaid 與 Markdown 提示區塊驗收

日期：2026-12-02（台灣）
分支：feat/stack-v4-migration；基準提交：1ab3558。
結論：功能可用、版面維持，但文字對比未全數通過；本次沒有修改全站樣式，沒有 commit、push 或部署。

## 本機測試頁

- 原稿：content/post/stack-v4-feature-check/index.md
- 預覽：[測試頁](http://localhost:1314/p/stack-v4-feature-check/)
- 啟動：`powershell -ExecutionPolicy Bypass -File ./scripts/preview-v4.ps1 -IncludeDrafts -Port 1314`
- 內容：垂直五節點含條件分支流程圖、水平六節點壓力圖，NOTE / TIP / IMPORTANT / WARNING / CAUTION、自訂提示標題、多段內容、粗體、連結、行內程式碼、一般引用對照。
- 使用 Stack v4.0.3 原生渲染，Mermaid 11 CDN 與 panzoom；測試資料均為合成內容。
- `draft: true`、`build.list: never`。預覽 helper 新增 IncludeDrafts 開關，預設仍不包含草稿。

## 桌面與手機版面

以本機瀏覽器 1440×900、390×844 CSS viewport，各測試淺色與深色，共四種組合；手機為瀏覽器窄視窗，未使用實體手機驗收。

| 項目 | 結果 |
| --- | --- |
| 正文字級 | 桌面 18px，手機 17px，四組均維持 |
| 桌面正文有效寬度 | 760px（article-content 外框 820px，包含既有左右內距） |
| 手機正文 | 外框約 345.2px，左右各 20px 內距，內容約 305.2px |
| 頁面水平溢出 | 四組 document.scrollWidth 未超過 viewport；提示區塊 scrollWidth 未超過 clientWidth，手機右邊界約 360.2px，位於 375px 可用頁面內 |
| 提示與一般引用 | 五類提示、自訂標題、多段與一般引用均正確渲染、可換行 |
| Mermaid | 兩圖均成功渲染；同一頁淺深色切換會更新節點顏色 |
| Console | 測試期間未捕捉到 error |

## Mermaid 流程圖與放大操作

- 垂直流程圖 viewBox 172×614，內嵌寬 172px，節點文字 16px，桌面與手機均不需縮小。
- 水平六節點圖 viewBox 1010×70：桌面縮至 760px，等效文字約 12.04px；手機縮至約 305.2px，等效文字僅約 4.83px。雖未溢出，手機內嵌閱讀不合格，需 Expand 後閱讀。
- 手機 Expand 可開啟全螢幕；Zoom In / Zoom Out / Reset / Fit / Close 按鈕可操作；Escape 可關閉。Reset 動畫完成後 transform matrix 為 1（100%）。原生控制按鈕在 390px 測試寬度內排得下。
- 不將「按鈕可操作」視為已驗收實體手機雙指縮放或拖曳；觸控操作未驗收。
- 節點文字對節點填色：淺色 10.83:1、深色 10.17:1，通過 4.5:1。
- 分支「是／否」實際文字為 p，深色 #ccc 對 #585858 約 **4.43:1，未達 4.5:1**。淺色分支文字通過（即使以最暗的原生半透明背景端點計算亦超過 10:1）。
- 工具按鈕文字：淺色 #29352f／白底，深色 #edf2e9／#333，均超過 4.5:1。

## Markdown 提示區塊文字對比

方法：取瀏覽器 computed style，以提示區塊 rgba 背景疊合文章卡片底色後，依 WCAG sRGB 相對亮度公式計算。一般文字及目前提示標題採 4.5:1 門檻；裝飾 emoji 不納入文字色計算。桌面與手機使用相同色彩，結果一致。

| 提示類型 | 淺色標題 | 深色標題 | 判定 |
| --- | ---: | ---: | --- |
| NOTE | 2.45:1 | 4.73:1 | 淺色失敗 |
| TIP | 2.37:1 | 4.87:1 | 淺色失敗 |
| IMPORTANT | 4.34:1 | 2.75:1 | 兩者失敗 |
| WARNING | 2.32:1 | 4.75:1 | 淺色失敗 |
| CAUTION | 2.97:1 | 3.81:1 | 兩者失敗 |

- 自訂 NOTE 標題使用相同色彩，與 NOTE 同結果。
- 提示正文：淺色最低 11.33:1；深色最低 10.55:1，通過。
- 提示內行內程式碼：淺色 #35533d／#e4e8dd、深色 #edf2e9／#34463a，通過。
- 提示內連結：淺色 NOTE 約 7.96:1；深色仍套用 #35533d，NOTE 約 **1.45:1，失敗**。本次同時在自訂 NOTE 連結重現。

## 正式建置隔離檢查

執行兩種 production 建置至獨立快取目錄，均成功；僅有已知上游 Sass 棄用警告。

1. 不含草稿：`./scripts/preview-v4.ps1 -BuildOnly -Destination D:\HugoCache\feature-validation-production`
   - 94 pages；測試頁路徑不存在。
   - 搜尋所有 HTML/XML/JSON/TXT，沒有測試 slug。
2. 含草稿：`./scripts/preview-v4.ps1 -BuildOnly -IncludeDrafts -Destination D:\HugoCache\feature-validation-drafts`
   - 95 pages；測試 slug 只出現在測試頁自己的 HTML。
   - 首頁、封存、搜尋、RSS、sitemap 等其他文字輸出皆無測試 slug。

`git diff --check` 通過。沒有變更字級、760px 欄寬、佈景樣式或遠端設定。

## 後續修訂建議（尚未執行）

1. 分別為淺深色提示標題設定可達 4.5:1 的語意色，保留五類辨識；調色後要以各自實際半透明底重新驗收。
2. 修正深色提示內連結使用既有深色 accent 色，並檢查 hover / focus。
3. 將深色 Mermaid 分支文字調亮，避免 4.43:1 壓線失敗。
4. 長流程優先使用 TD 直向或拆圖；若要直接內嵌閱讀，可另討論保留原尺寸並水平捲動。不要以縮到手機寬度就宣稱可讀。

上述未通過項目修正前，不應宣告兩項新功能已完全通過可讀性驗收。本報告不是全站無障礙認證。
