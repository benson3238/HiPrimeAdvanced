# CHONEX 官網 V2.4

崇瀚動能 → 業務與品牌行銷 → 官方網站 V2.4 → 產品與解決方案

## 來源與版本

- 2026-12-17｜依使用者更正，「產品與解決方案」與「核心技術」必須分成獨立頁：products/、technology/，三語共新增 6 頁，目前合計 42 頁。首頁只保留三個導流入口；四系統只在 products/、四技術只在 technology/、十二情境只在 applications/ 顯示完整內容。導覽連到實際頁面，不再用首頁錨點；舊 #products／#technology／#applications 書籤導向同語系獨立頁。此安排取代下方曾將三區合併於首頁的紀錄。
- 2026-12-17｜本次使用者確認 H2-5000 5kW、H2-80K 80kW～MW、PEMFC／SOFC／複合系統與氨裂解文案可對外發布。三語首頁同步為四大系統、四條技術路線、十二個應用情境及新 CTA；applications/ 沿用原網址並同步十二情境。技術按鈕的 #applications 留在首頁滑動，#news／#tests 仍導向消息頁。以下舊版六卡、八情境與手動首頁輪播紀錄已由本次安排取代。
- 全站色彩集中於 assets/site.css 唯一 :root：#FAFBFD／#F1F5F9 區塊背景、#FFFFFF 卡片、#1A2230 主文字、#0B5FFF 與 #10B981 重點色。共用頁首、頁尾、其他產品頁、About 與詢價提示框一起使用變數；不再由 About 局部覆蓋一套顏色。詢價樣式只改 CSS，後端、金鑰、啟用設定與送件邏輯不變。
- 本次驗收改依新需求檢查四系統、四技術、十二情境、本頁滑動與亮色；原 H-3 規格、詢價、語系、既有主文、消息單一四事件、禁詞及精確宣稱負向測試持續保留。新增確認原文只在繁中首頁／應用頁按完整段落各允許一次，並非全站宣稱豁免。日文用語檢查針對可見文字，指定圖片檔名不因語系而更名。
- 圖片依指定檔名由 assets/catalog/ 讀取；未提供的四張產品圖與十二張情境圖維持有標籤的佔位，不發出不存在圖片的載入請求，不以既有概念產品圖冒充實拍。H-3 詳情頁的 2.6／3.0 kW 已核准數據獨立保留，不與 H2-5000 混用。
- 2026-12-17｜已核對 117 個追蹤檔案與目前三語網站的資產引用，清理 18 個無載入引用的舊素材：image/ 13 檔、assets/og-image.png、assets/industry/ 4 個 SVG。現行 assets/catalog/、favicon、詢價部署檔與維護來源、產生器、驗收、CNAME 及搜尋驗證檔保留。舊路徑繼續列在 Pages 排除設定作為保護，圖檔可從 Git 歷史回復。
- 2026-12-17｜依最新指示，國際交流與合作合併至既有三語 news/ 頁，標題為「最新消息與國際交流」。沿用「產業應用」右側的「最新消息」入口，不新增選單或頁面。首頁、#products 與三語 About 都不再顯示交流摘要；原四則完整事件在消息頁保留一次。此安排取代先前的首頁版位。
- 2026-12-17｜驗收檢查導覽相鄰關係、消息頁單一完整四事件時序，以及首頁／產品區／About 零殘留。繁中 About 使用本次提供的完整文案；「首台／零碳」仍只在九個指定原文情境各允許一次，其他禁詞檢查不變。
- 起點為 main 的 a20e526。發電機採 df09b8b 的確認資料。詢價程式採 30edcc3 的 B09 版本並同步擴充產品和聯絡目的。此版本不調整帳號、DNS、後端開關、憑證或郵件額度。
- 舊版 24 個語系網址原位更新。新增三語 rental、charging、applications、news，現在共 36 頁。舊首頁 #news 與 #tests 書籤由 site.js 導向同語系消息與實績專頁，其他舊錨點仍可使用。隱私頁保留在頁尾。
- 詳情分類、頁尾與聯絡選單沿用發電機、微電網、租賃、移動充電、馬達、HPU 六類；首頁四大系統與十二情境由 content.py 的 SYNC_CONTENT 統一管理。文件編號不在前台顯示。
- 2026-12-16｜三語首頁 #products 保留六項產品與服務，下接製造與技術實力。桌機與手機主選單的「產業應用」直接進入同語系 applications/，舊的首頁 #applications 書籤由 site.js 導至該專頁。首頁不再顯示應用摘要或場景圖。
- 2026-12-16｜三語首頁移除「最新消息與技術實績」摘要及展會照片區塊。消息與實績僅保留於同語系 news/ 專頁；桌機、手機選單與原有新聞連結保留，產品六項及詢價不變。
- 八個場域的固定錨點、相關產品、提問、評估和詢價資料由 content.py 的 APPLICATIONS 管理。第一項產品用於預選詢價，租賃選 rental，其餘選 evaluation。
- 首頁主視覺以 X8 起始，另外兩張為發電機及移動充電設備，採手動切換。原始外觀保留，產品圖片僅作示意，不以圖像中的型號或檔名推定規格。能源展會場照與概念圖分開標示。測試照片和供應聲明必須經核准。
- H-3 以 2.6 kW 為連續輸出，3.0 kW 為最大輸出，雙電壓受合計功率限制。不得從 H-20、H-80 推算額定功率。500 kW 為專案規劃級距。充電輸出、電堆額定輸出與儲能分開確認。
- 馬達組裝圖僅說明類型，非五款實物認證。定翼圖不代表 VTOL 機構驗證，示意圖不作交付、測試或續航證明。
- 2026-12-16｜舊 image/ 中五張 uav-*.webp 已與 assets/catalog/ 同名檔逐一核對 Git blob SHA，內容完全一致。原有四張技術圖保留；補上 uav-flight-secondary.webp 為獨立定翼巡航概念示意圖，不重製或重複上傳。三語 HPU 頁面共八張場景與技術圖卡，內部結構圖另保留。
- 本版沿用 GitHub Pages 主分支部署。正式發佈須另行核准。上線前檢查 main 是否仍為起點，若變動需重新比對。發佈後驗證 Pages 部署提交、三語頁面、快取及詢價。故障時使用 Git revert 撤銷發佈提交，避免重設共用分支。

## 維護

| 路徑 | 用途 |
|---|---|
| _build/content.py | 三語資料、型號、文案、已核准的聯絡方式 |
| _build/build.py | 產生 42 個靜態頁、語系標籤、結構化資料、404 和 sitemap |
| assets/site.css、assets/site.js | 共用樣式、手機選單、手動主視覺與郵件草稿 |
| assets/catalog/ | 現行 WebP 素材，前台不引用舊 image/ 路徑 |
| _build/inquiry/ | B09 原始碼、設定範本與隔離驗收，後端須單獨發佈 |
| _build/check_site.py、_build/check_catalog.cjs | 重建比對、語系、導覽、詢價與版面驗收 |

修改來源後重建，勿手改輸出頁。不得提交客戶資料、已填寫的資料需求表、憑證或正式設定。網頁公開文案由品牌負責人核准，工程負責人核對規格與圖說，網站維護人員重建及記錄驗收結果。

## 驗收

在專案根目錄執行。瀏覽器驗收使用 Node.js、Playwright 和 Chrome，或設定 CHROME_CHANNEL。所有網路請求由本機測試攔截，資料、驗證和回執均為模擬。另可用 Python Playwright 執行 check_site.py --browser 及 inquiry/frontend/test_browser.py。

```sh
python3 _build/build.py
python3 _build/check_site.py
node _build/check_catalog.cjs
node _build/inquiry/test.cjs
node _build/inquiry/worker/test.mjs
node _build/inquiry/frontend/test.mjs
node _build/inquiry/frontend/test-release.mjs
node _build/inquiry/qa/test-staging.mjs
```

B09 的郵件程式入口由訪客確認後寄送。線上送出僅在正式網域取得有效啟用設定時出現。若後端仍使用四類產品與五種目的的舊清單，先同步驗證三端選項，再另行驗收及核准啟用。不得以離線模擬替代實際收件、回讀及去重驗收。
