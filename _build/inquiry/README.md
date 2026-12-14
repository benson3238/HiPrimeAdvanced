# CHONEX B09 詢價後台 V1.0

狀態：B09 候選版。實際授權、服務與投遞結果以私有驗收紀錄為準。離線測試不能證明正式收件。

## 候選版操作

1. 隔離驗收使用專用 Apps Script 專案，加入 Code.gs、qa/Smoke.gs 及 qa/appsscript.json。測試 manifest 不含寄信權限。私下設定 CNX_OWNER_EMAIL，核對登入人後執行 runIsolatedQA。它只會建立一份獨立測試試算表，執行實際 RAW 寫入、讀回及去重。若建檔結果不明會停止，須先查明原檔。它不會建立任何網路服務或永久簽章密鑰。
2. 後續隔離 API 驗收沿用該測試檔，將其 ID 在私有屬性內指定為 CNX_SHEET_ID，另設測試專用密鑰與 test 模式。正式環境另用獨立專案與原正式檔，絕不複製正式主檔或改用整個 Drive 權限。
3. 三語正式頁只在正確網域向同源 /api/inquiry/config 查詢公開設定。Worker 需在同一網域提供 /api/inquiry 和 /api/inquiry/config。啟用前須核實三個限流綁定、非測試 Turnstile、簽章、主檔與受控收件，並完成公司核准。CNX_PUBLIC_SITE_KEY 只存公開 sitekey。CNX_ENABLE_UI 預設 false，只有 production 且開關為 true 才受理正式申請。未就緒時只使用郵件入口。撤回時先關閉開關，再核對尚未完成的請求。
4. CNX_DAILY_MAIL_LIMIT 未設定時不寄信，核准後才可設為 1 到 50。兩種通知合計，台灣時間每日歸零，先在鎖內預留次數再交寄。失敗也計次，避免狀態不明時重複寄出。每一筆仍須核對收件匣才能驗收投遞。
5. 僅部署經驗收的正式頁和 assets 下的程式。測試預覽與 qa/Smoke.gs 不可上正式環境。所有測試版 Web App 及 Worker 使用獨立部署和權限。

## 01｜範圍

- 延用既有 GitHub Pages 36 頁及 mailto 詢價入口。候選頁加入預設關閉的線上詢價，正式開關仍由後端設定控制。
- 只接收崇瀚獨立詢價主檔，欄位固定為 01 詢價主檔 A:W 的 23 欄。
- 私有主檔 ID、帳號與所有憑證由管理人於部署環境設定，不放進 GitHub 或網頁。
- 詢價編號格式 CNX-RFQ-YYYYMMDD-0001（台灣時區）。同一 Apps Script 專案以 ScriptLock 保護取號、去重及寫入；禁止同時運行其他寫入程式或人工改動流水號／請求識別碼。
- 初期容量依已核准工作表列數；達上限時拒絕新增而不遺失資料，擴充前另行確認。
- 先讀回 23 欄確認保存，才回傳收件成功。郵件失敗不重建案件；郵件狀態不明時人工核對，不自動重寄。
- Sheets API 使用 RAW，客戶輸入不作公式解析。後續 CSV／Excel 匯出仍須另行處理公式注入風險。

## 02｜安全設計

網站 → Cloudflare 同源 API → Turnstile Siteverify（包含 hostname、action、請求限制）→ HMAC 簽章 → Apps Script → 獨立 Google Sheets → 回讀 → 經核准的郵件通知。

Cloudflare 代理、Siteverify 與限流原始碼已建立於 [worker/](worker/README.md)，尚未部署或實測。[frontend/](frontend/README.md) 含獨立測試版與正式入口。測試只接受 .invalid，正式拒絕 .invalid。不得將測試輸出部署到正式網域，不允許瀏覽器直接呼叫 Apps Script。請勿公開部署未受保護的寫入端點。

Apps Script 只接收已簽署的 JSON envelope：
```json
{"v":1,"ts":1760000000000,"body":"<JSON payload string>","sig":"<64-character lowercase hex HMAC>"}
```
- ts 為 Unix 毫秒，允許誤差 120 秒。HMAC-SHA256 的輸入為十進位 ts 字串 + LF + body 原字串，密鑰只在伺服器端。
- body 欄位：requestId（UUID v4）、lang（zh-TW/en/ja）、company、country、name、email、product（generator/microgrid/uav-power/motor/other）、purposes（quote/datasheet/evaluation/partner/other 陣列）；message、when、qty、phone 選填。
- 同一提交的重試沿用相同 requestId；同一 ID 對應不同內容時拒絕。不得依賴前台去重或 Turnstile token 單次驗證取代後台去重。
- 回應只包含 ok、inquiryId、duplicate 或不含個資的錯誤代碼。Apps Script ContentService 的 JSON 回應不保證有對應 HTTP 錯誤碼，代理應判讀 JSON，並安全處理 ContentService 回應轉址。
- 通知成功表示 MailApp 接受寄送，不等於實際投遞成功；收件必須另驗證。客戶確認信固定模板，不引用客戶自行輸入的需求內容，避免被用於轉寄任意文字。
- 任何外寄開關預設關閉；正式啟用前須另行核准寄送政策、每日額度、限流與濫用防護。

## 03｜私有部署設定（尚未執行）

僅使用已核實的 TECH12；不得切換其他 Google 帳號。設定應在私有 Apps Script 專案內完成，不將實際值填入公開 repo、對話或截圖。

| Script Properties | 設定 |
|---|---|
| CNX_MODE | 預設 disabled；隔離測試用 test；完成驗收且核准才改 production |
| CNX_OWNER_EMAIL | 依核准 TECH12 帳號填入；與 Session.getEffectiveUser() 比對，不符或空白拒絕 |
| CNX_SHEET_ID | 測試或正式檔案 ID（私有）；以檔名、時區、欄位驗證 |
| CNX_RELAY_SECRET | 獨立隨機密鑰至少 32 字元；僅 Apps Script Properties 與 Cloudflare Secrets |
| CNX_SEND_MANAGER | 預設 false；核准實際通知後才改 true |
| CNX_SEND_CUSTOMER | 預設 false；核准自動收件確認後才改 true |

- 使用獨立 Apps Script 專案，匯入 Code.gs 與 appsscript.json；開啟 Advanced Sheets service。
- manifest 採 drive.file 單檔授權、userinfo.email 身分核實及 script.send_mail 郵件發送範圍；不申請整個 Drive 或所有試算表。MailApp 不需 Gmail 信箱讀取權。
- drive.file 並非自動允許存取既有主檔：需在同一應用程式／OAuth 專案對該檔完成單檔授權（例如經核准的 Google Picker 流程），並實際驗證。若失敗，停止串接；不得擴大 OAuth 範圍、開啟公開分享或另建平行正式主檔。
- 測試用工作簿名稱固定為「崇瀚動能_CHONEX_官網詢價測試_V1.0」，與正式主檔隔離、維持 Asia/Taipei 與相同表頭。test 模式只收 .invalid 網域的測試資料，不寄信。
- 執行 verifyRuntime_：只驗證執行帳號、HMAC 已知向量、主檔名稱／時區與表頭，不寫資料、不寄信。若未能核實有效執行帳號，停止。
- 必須先核准 Web App 執行身分、存取設定與 Cloudflare 保護方式，再建立測試部署；正式 Web App URL 不放入前台。
- 正式上線前需核准個資告知、保存期限與刪除程序。正式主檔保持私有；任何測試不得混入正式案件。

## 04｜測試及放行

離線：執行 `node _build/inquiry/test.cjs`。測試依賴模擬儲存、模擬鎖與模擬簽章／郵件服務；不代表 Google 實際執行、真實 HMAC、並行、收信或 Turnstile 已通過。

放行依序：單檔授權與 verifyRuntime_ → 隔離測試主檔 → Cloudflare 代理與 Siteverify → 正常／異常／並行／重試實測 → 受控通知測試與收件核對 → Benson 核准 → 正式網站部署回讀。任何未測項目不得標示 PASS 或 COMPLETE。

## 05｜參考官方文件

- Apps Script Web Apps: https://developers.google.com/apps-script/guides/web
- Advanced Sheets Service: https://developers.google.com/apps-script/advanced/sheets
- Sheets 授權範圍: https://developers.google.com/workspace/sheets/api/scopes
- RAW 寫入: https://developers.google.com/workspace/sheets/api/reference/rest/v4/ValueInputOption
- LockService: https://developers.google.com/apps-script/reference/lock/lock-service
- Turnstile Siteverify: https://developers.cloudflare.com/turnstile/get-started/server-side-validation/
