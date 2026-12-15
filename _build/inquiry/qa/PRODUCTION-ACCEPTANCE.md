# CHONEX B09 正式環境驗收手冊
基準：main 4bcc2f9549cba44781e7cef042cc7d2315ffa169（2026-12-15）。
本手冊補足既有 B09 原始碼的正式驗收步驟。此分支只提供管理員前置檢查，無正式站改動。

## 1. 正式前置檢查（不部署、不寫入、不寄信）
- 確認 Google 登入帳號為核准主控 TECH12。既有隔離測試專案保留；不得直接轉為正式專案。
- 使用獨立、尚無公開部署的正式 Apps Script 專案。加入 main 的 Code.gs、appsscript.json 及本資料夾的 ProductionPreflight.gs。開啟 Advanced Sheets，保留既有 OAuth scopes，不加入整個 Drive/Sheets 讀寫權限。
- 私下設定 CNX_MODE=disabled、CNX_OWNER_EMAIL=核准主控帳號、CNX_SHEET_ID=已核准的**既有正式詢價主檔** ID、CNX_SEND_MANAGER=false、CNX_SEND_CUSTOMER=false。不要在對話或 GitHub 貼上私有 ID、權杖或憑證。
- 在 Apps Script 編輯器執行 runProductionPreflight。只回報遮蔽後的 PASS 或錯誤代碼。本程式只讀取正式檔、驗證表頭、時區、有效帳號、序號唯一性與 HMAC 已知向量；不需要正式 relay secret。
- 若 FORMAL_FILE_ACCESS_FAILED，須由擁有者針對與正式 Apps Script 相同 OAuth/標準 Cloud 專案，以 Google Picker 取得該既有檔案的 drive.file 單檔授權，再重跑。不得替換主檔、公開分享或擴大 OAuth scopes。Google Picker 需要標準 Cloud 專案、同一 project number、範圍及受限制的 API 金鑰：https://developers.google.com/apps-script/guides/dialogs#file-open_dialogs
- 預期：B09 PROD PREFLIGHT {"ok":true,"mode":"disabled","headerColumns":23,"existingRecords":0,"writePerformed":false,"mailSent":false}。正式檔有任何真實案件時，以回讀數量為準，不清空。
- 前置檢查通過後，正式部署版本**僅含正式 Code.gs 及 manifest**；不得附帶此 preflight、Smoke.gs、Session.gs、staging.mjs 或任何測試程式。

## 2. 正式服務就緒（尚不開放）
- 由管理員在正式 Worker 與 Apps Script 私有設定輸入獨立高強度 relay secret，確認兩邊一致；不得提交到 GitHub。正式端點與 Turnstile secret 一律由管理員保管。
- 正式 Apps Script 的驗證使用原 Code.gs verifyRuntime_；發布 Web App 前需核准執行身分、存取方式，確保 HTTP POST 必須通過 HMAC。
- Worker 使用 main 的 worker/worker.mjs；wrangler.example.toml 是範例，namespace ID 必須管理員確認；確認三個實際 Rate Limiting bindings、非測試 Turnstile hostname、action、cData、HTTPS upstream。Workers Dev、Preview 與正式路由保持關閉直至核准。
- 配置正式路由時只允許必要的同源 API 路徑，不接管整站；CNX_ENABLE_UI=false、CNX_RELAY_MODE=disabled 起始。確認關閉狀態不接受送件，mailto 可用，不變更 DNS/MX/SPF/DKIM/DMARC。
- 完成核准的管理人投遞查核。寄件備份不等於送達；實際通知額度、收件者與客戶確認信開關另依 Benson 核准。未核准皆保持關閉。

## 3. 正式放行及回讀
- 先以既有實際隔離 QA 的驗收結果與最新 main 回歸為依據。若要進行正式端到端提交，須由 Benson 另核准一筆明確標記的內部驗收案件及控制的實際收件地址；測試資料不得混入正式客戶案件，不擅自刪除任何列。
- 確認管理員批准正式啟用後，才切換正式 mode、路由與 UI；核對正式回應、主檔保存與重送行為。通知仍依獨立核准控制。
- 任何異常先關 CNX_ENABLE_UI、保留原 mailto，核對在途請求及既有案件；禁止盲目重送或擅自擴權。
- 管理責任：Benson 核准正式權限、開關及通知政策；TECH12 主管控。結果記錄於既有私有 B09 驗收紀錄。正式功能只有實際核實後才能標記 COMPLETE。
