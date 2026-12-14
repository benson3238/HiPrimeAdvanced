# CHONEX B09｜Cloudflare Worker 安全代理 V1.0

狀態：原始碼已建立；離線模擬已執行；Cloudflare Worker、Turnstile、Apps Script 實際端點與 DNS 路由均未部署或啟用。

## 一、範圍與資料流程

正式候選頁保留 mailto，只有在後端允許時顯示線上送出。此階段只新增開發用代理與測試，不更動正式網站或既有 DNS。

瀏覽器（同源 POST /api/inquiry）→ Worker → IP 限流 → 欄位驗證 → Turnstile Siteverify → 收件地址與每節點總量限流 → HMAC-SHA256 簽章 → Apps Script → 私有試算表寫入與回讀 → 安全回應。

Turnstile 必須在伺服器端驗證 success、hostname、action 與 cdata，不能單靠前台小工具。正式網站 AJAX 串接前仍維持 mailto；未取得後端實際收件證明不得顯示送出成功。

## 二、前後端契約

- 除了 GET /api/inquiry/config 公開啟用狀態與 sitekey 外，僅接受指定 HTTPS origin、POST /api/inquiry、JSON；不得接受其他網域、任意目的端點或額外欄位。請求上限 24 KiB。
- JSON 欄位沿用 Apps Script 白名單，另加 turnstileToken。瀏覽器必須以小寫 UUID v4 作為 requestId，Turnstile action 固定 cnx_inquiry、cData 設為同一 requestId。送出後不得將 Turnstile token 轉交 Apps Script。
- Worker 使用既有 Apps Script 簽章契約（十進位 Unix 毫秒 + LF + JSON body）。HMAC 是完整性及來源驗證，不是內容加密；傳輸依 HTTPS 保護。
- Google ContentService 若回傳 302 或 303，只允許指定 script.googleusercontent.com/macros/echo 的 HTTPS 回應網址，以 GET 讀取一次性結果，不重送原始 POST 或轉發憑證。
- 回傳成功必須是明確的 ok:true、合法詢價編號及 duplicate 布林值；HTTP 200 本身不代表資料已保存。錯誤只回傳通用代碼，不回傳個資、私有端點、密鑰或內部錯誤。
- RECEIPT_UNKNOWN：不得假報成功或自動重送；讓客戶保留原內容並使用相同 requestId、重新取得 Turnstile token 後手動重試。REQUEST_CONFLICT 表示同一 ID 的內容不同，不覆寫既有紀錄。
- 限流暫定每 IP 8 次/60 秒、每收件地址 3 次/60 秒、每 Cloudflare 節點總量 30 次/60 秒。IP 及 Email 限流鍵使用 HMAC，不直接記錄原始識別值。Workers Rate Limiting binding 為節點級近似限流，非跨節點嚴格每日額度。若正式啟用自動確認信，必須先核准寄件政策與後端嚴格寄送上限。

## 三、私有部署設定（不得填入公開 GitHub）

| 設定 | 說明 |
|---|---|
| CNX_ENABLE_UI | 預設 false，正式核准後才開啟。關閉時正式 POST 也會拒絕 |
| CNX_PUBLIC_SITE_KEY | 正式 Turnstile 公開 sitekey，禁止填入密鑰 |
| CNX_RELAY_MODE | 預設 disabled；隔離測試使用 test；核准後才使用 production |
| CNX_ORIGIN | 先使用核准測試 HTTPS 網域；production 僅 https://cnxpwr.com |
| CNX_APP_SCRIPT_URL | 私有 Apps Script Web App 端點，保存在 Worker Secret |
| CNX_RELAY_SECRET | 與 Apps Script 私有設定一致的隨機簽章密鑰 |
| TURNSTILE_SECRET_KEY | Turnstile 驗證密鑰；不得出現在前台 |
| CNX_IP_LIMITER | 專用 IP 限流 binding |
| CNX_RECIPIENT_LIMITER | 專用收件地址限流 binding |
| CNX_TOTAL_LIMITER | 專用節點總量限流 binding |

wrangler.example.toml 只是範例，namespace_id 須確認未與其他 Worker 共用；不得直接部署。Worker Dev 子網域與 Preview URL 預設停用，正式網域路由暫不設定。不得修改 MX、SPF、DKIM、DMARC 或擴大 Google 權限。

## 四、驗收與交付

1. node _build/inquiry/worker/test.mjs：核心代理離線模擬及 WebCrypto、UTF-8 流式大小限制、HTTP adapter、Google 轉址等測試；區分實際執行結果與尚未執行項目。
2. 核對 Apps Script 及 Worker 欄位、HMAC 契約、模式與允許的 origin；真實執行環境使用獨立測試主檔，只接受 .invalid 測試信箱，禁止寄信。
3. 使用核准的隔離測試網域完成 Turnstile 測試，包括過期 token、錯誤 hostname/action/cData、重放、跨網域與限流。
4. 執行隔離試算表實際寫入、回讀、重複提交、並行、異常及通知失敗測試；核對端點實際收件結果。
5. 前台三語串接（保留 mailto 備案）及隱私權公告；核准寄件政策、嚴格寄送上限及實際收件測試後，才開啟正式通知。
6. 完成 Benson 核准、獨立驗收與正式部署回讀後，才標示 B09 COMPLETE。

本次不接觸正式客戶資料、不寄信、不啟用任何公開端點。

## 五、參考

- Turnstile Siteverify：https://developers.cloudflare.com/turnstile/get-started/server-side-validation/
- Workers Rate Limiting：https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/
- Workers Web Crypto：https://developers.cloudflare.com/workers/runtime-apis/web-crypto/
- Apps Script ContentService：https://developers.google.com/apps-script/guides/content
