# CHONEX 官網維護

GitHub Pages 發布 main 分支根目錄。 `_config.yml` 排除 `_build/`、`image/` 和 `assets/og-image.png`。建置與驗收使用 Python 3.11 以上的標準函式庫，不連網也不提交變更。

## 先改來源

- `_build/source/` 依正式網址保留 105 個內容頁、6 個舊址轉向及 3 個錯誤頁（`404.html`、`en/404.html`、`jp/404.html`），另有完整 `sitemap.xml`。HTML 本身就是可維護的原始碼。請在這裡更新正文、搜尋摘要、分享標記、結構化資料及各語言連結，並更新站圖的最後修改日期。
- 直接維護根目錄 `assets/` 的圖片、樣式與腳本，並同步調整來源 HTML 的引用。保留根目錄的 `CNAME`、`robots.txt`、`llms.txt` 及 Google 驗證檔。`llms.txt` 是給 AI 助理看的網站摘要，只能連到正式網址，機型狀態有變時一起更新。驗證檔雖有 HTML 副檔名，獨立於上述 114 個頁面。
- 路由調整時一併修改 `build.py` 的語系、頁面和轉向清單。站圖僅列繁中、英文、日文各 35 個正式網址。每頁的 canonical 指向自身。HTML 和站圖每組均須有 `zh-Hant`、`en`、`ja` 及指向該組繁中頁的 `x-default`。站圖的 `lastmod` 使用實際修改日期，格式為 YYYY-MM-DD。2026-12-25 新增三語 `generator/` 並更新 82 頁，其餘沿用 2026-12-23。後續只需調整有變動頁面的日期，不得晚於建置日。
- `generator/` 自 2026-12-25 起是氫能發電機選購頁，不再轉向。這個網址是英文搜尋曝光最多的一頁，請保留。
- 兩個舊址 `charging/`、`uav-power/` 分別轉向同語系的 HC-5000、FC-6000。轉向頁的 canonical 與即時更新網址使用相同的完整正式網址，不加 `noindex`，讓搜尋引擎跟著轉到新頁。
- 選購說明區塊（`.bg-*`）和首頁快速連結（`.book-quick`）的樣式放在 `assets/buyer-guide.css`。耗氫量、供電時間和續航里程都是一般估算，更新數字時要同步三種語言。
- 18 個應用方案頁（`applications/<名稱>/`，三語共 54 頁）先顯示一頁簡介，按「看完整說明」（`.solution-details`，連到 `#details`）才在同一網址展開全文。全文是帶有 `data-brief-omitted` 的各段落，樣式和切換寫在 `assets/solution-brief.css`、`assets/solution-brief.js`。從別頁連到其中一段（例如 `#faq`、`#comparison`）會直接打開全文並捲到那一段。新增段落時加上 `data-brief-omitted=""`，並在 `.toc` 補上連結。
- 超過 60 KB 的照片都有縮小版，放在 `assets/cnx-web/`，檔名是「原檔名-原格式-寬度.webp」（480、840、1240），寫在 `<img>` 的 `srcset`，原圖留給放大檢視。新增大照片時一起產生縮小版。開頁時看不到的照片一律加 `loading="lazy"`，不要加 `fetchpriority`。
- 三個 404 頁保留 `noindex` 且不轉向。

## 在儲存庫根目錄建置與驗收

```sh
python _build/build.py
python _build/check_site.py
```

建置會先核對來源清單、網址、語言與索引設定，再按原始位元組更新根目錄的 114 個 HTML 和站圖。只更新有變動的檔案。驗收只讀取檔案，核對重建內容、頁面引用的本地資源及轉向。若資料有誤，先修正來源再建置。

## 匯出獨立靜態網站

```sh
python _build/build.py --out ../cnxpwr-public
python _build/check_site.py --out ../cnxpwr-public
```

請指定儲存庫外的獨立目錄，可重複匯出至同一目錄。若目錄已有清單以外的檔案，建置會停下，請改用空目錄。匯出直接讀取來源及根目錄公開資源，不必先覆蓋根目錄。驗收會對整份匯出檔逐一比對。人工驗收請以該目錄為網站根目錄測試。

## 發布與詢價

發布前檢查來源、根目錄輸出與共用資源的差異，核對三語頁面、手機導覽和詢價流程。一起提交來源和相符的發布檔，保留前一版提交供必要時回復。

`_build/inquiry/` 保留獨立的詢價服務與隔離驗收程式，建置不會載入、複製或啟用 B09。若日後調整送件方式，先確認只有一套流程處理提交，另驗證實際收件及重複送件。靜態檢查無法證明郵件已送達。

舊版的 42 頁建置、圖庫改寫程式與驗收可從 Git 歷史查閱。保留的圖庫資料及 SVG 僅供參考。
