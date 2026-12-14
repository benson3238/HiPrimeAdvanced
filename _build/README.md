# cnxpwr.com 開發說明（V2.3）

崇瀚動能 CHONEX 官網原始碼。部署：GitHub Pages（`main` 分支，CNAME = cnxpwr.com），前面有 Cloudflare。
`_build/` 以底線開頭，GitHub Pages 不會發布。

## 檔案

| 路徑 | 用途 | 可否手改 |
|---|---|---|
| `_build/content.py` | 三語所有文字、Email、連結、產品清單（唯一內容來源） | 可 |
| `_build/build.py` | 產生器：版型、head、結構化資料、sitemap、robots、404 | 可 |
| `_build/check_site.py` | 驗收檢查 | 可（只能加嚴，不能放寬） |
| `assets/site.css` | 全站樣式（取代 Tailwind CDN） | 可 |
| `assets/site.js` | 手機選單與詢價表單（第一階段在訪客的郵件程式建立草稿） | 可 |
| `assets/favicon.png` | 以新版頁首電池 O 的 CSS 樣式呈現，尺寸 180 × 180 | 保留品牌樣式 |
| `assets/og-image.png` | 社群分享圖 | 可替換 |
| `**/index.html`、`404.html`、`sitemap.xml`、`robots.txt` | 產生結果 | **不可手改**，改來源後重建 |
| `image/` | 舊站圖片，全為 AI 生成或軍用造型，**新版不引用**，保留待 Benson 決定 | 不可引用 |

## 流程

```bash
python3 _build/build.py                 # 重建 24 頁
python3 _build/check_site.py            # 靜態檢查
python3 _build/check_site.py --browser  # 加做各寬度、手機選單及詢價測試
```

全部 PASS 才提交。本批 B03 沿用 `v2.3-gpt-2` 開發。未經 Benson 另行核准，不合併或部署。

## 第 14 步驗收（2026-12-14）

- 環境需要 Python 3、Playwright 及 Chromium。瀏覽器測試使用本機 127.0.0.1 的 8799 連接埠，封鎖遠端字型。請在乾淨的工作副本中驗收，因為檢查會重建產物。
- 靜態檢查涵蓋三語網址、首頁 H1、區塊順序、供應聲明、舊圖路徑、語言切換、各頁 hreflang 及 sitemap。24 頁、404、sitemap 和 robots 均須與重建結果逐位元組一致。
- 瀏覽器測試保留 320、375、390、768、1024、1280、1920 px 全頁檢查。另測 361 px 頁首及手機選單收合。
- 詢價測試涵蓋產品頁連結、預選、切換語言、必填與選填、聯絡目的、錯誤焦點、郵件收件者、主旨和內文。測試使用虛構欄位，攔截 mailto 導向，並不寄信。
- 產品頁連至詢價頁時，只有有效的 product 和 purpose 預選值可帶至另一語言。訪客輸入的其他欄位不寫入網址。郵件須由訪客在郵件程式內確認並寄出。若腳本未載入，按鈕維持停用，訪客可使用頁面上的信箱連結。

## B03 發電機規格（2026-12-14）

- Benson 已確認額定連續輸出功率與最大輸出功率。數值集中於 `content.py` 的 `GENERATOR_CONTINUOUS` 和 `GENERATOR_MAXIMUM`，三語首頁產品卡、發電機規格表與頁面摘要共用。
- 第二批經 Benson 確認型號、交流輸出電壓與頻率。三語首頁發電機卡、規格表與摘要使用 `GENERATOR_MODEL`、`GENERATOR_AC_VOLTAGE` 及 `GENERATOR_FREQUENCY`。產品結構化資料同步型號。
- 第三批經 Benson 確認兩種電壓可同時輸出，本體重量為約值。以額定連續輸出功率運轉時可持續供電至氫氣耗盡。此條件只適用於額定連續輸出，未核定最大輸出持續時間或各電壓的功率分配。
- 「3 kW 系列」保留為系列名稱。外觀尺寸未量測，測試條件與運轉時數待確認。靜態驗收核對型號、功率、電壓、同時輸出、頻率、重量約值、表格順序及運轉條件。
- `DATA_REQUEST.md` 僅保留空白範本。填寫內容不得提交至公開儲存庫。

## 規則摘要

- 只公開 Benson 核准的資料；未確認規格寫「確認中，可透過技術詢價索取」。
- 不用 AI 圖冒充產品、測試、團隊或客戶。實拍照片圖說格式：`類型｜日期｜地點｜說明`。
- 禁用宣稱見 `check_site.py` 的 `BANNED`。
- 三語同步修改，語言切換須對應同一頁。
