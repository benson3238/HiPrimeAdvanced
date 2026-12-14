# CHONEX B09 三語詢價前台｜隔離測試版 V1.0

狀態：正式候選頁使用 inquiry-live.mjs，僅在指定正式 origin 且後端已啟用時顯示。隔離預覽一律排除正式載入器。共用 UI 在 inquiry-ui.mjs。以下說明針對獨立隔離預覽。

## 檔案

- inquiry-core.mjs：三語共用驗證、測試模式、送出狀態及防重複機制。
- inquiry-preview.mjs：沿用現有三語表單；明確點擊後才載入 Turnstile，使用 action=cnx_inquiry、cData=UUID；同源 POST /api/inquiry。
- inquiry-preview.css：測試區塊、手機版及狀態訊息。
- build_preview.py：從既有 36 頁建立獨立預覽輸出；不改原始 HTML 或正式建置流程；各頁 noindex/nofollow，無 sitemap，拒絕正式 origin 與既有輸出目錄。
- test.mjs：核心離線測試。
- test_browser.py：Playwright 本機模擬測試；攔截全部網路，使用虛構資料、Turnstile stub 及模擬 API，不寄信、不碰正式主檔。

## 前台行為

- 保留原 Email 功能；在隔離測試頁另外顯示測試送出按鈕。未開啟測試預覽或 origin 不符，網頁不載入 Turnstile、不送 API。
- 測試只允許 .invalid 地址；六項必填與五項聯絡目的延用既有表單，三語共用與後台一致的驗證。
- 送出時鎖定表單，禁止連點及同時開啟郵件草稿。
- 只在 API 明確回傳 ok:true、合法詢價編號及 duplicate 布林值時顯示測試收件成功。HTTP 200 或模糊回應不等於收件。
- 逾時或收件不確定時保留頁面記憶中的原資料與 requestId；顯示識別碼，僅允許人工以同一份資料、同一 ID 和新 Token 重試，不自動重送。已成功或衝突時停止重送。
- 不使用 localStorage、sessionStorage、查詢參數或分析事件保存個資；不把密鑰、Apps Script URL 或主檔 ID 放前台。
- 測試預覽必須使用與正式系統分離的 Worker、Apps Script 部署、HMAC 密鑰、Turnstile 設定及測試試算表。不得把測試代理指向正式主檔。noindex 不是存取控制，測試站另需限制存取。

## 本機驗收

在已取得核准的乾淨工作副本中：

```bash
node _build/inquiry/frontend/test.mjs
python _build/inquiry/frontend/test_browser.py
```

瀏覽器測試使用 Python Playwright 及本機 Chromium，所有請求由 mock route 處理，不用真實服務或寄送郵件。

隔離預覽產生指令（需先確定獨立 HTTPS 測試 origin、公用測試 site key；不得用正式 origin、密鑰或部署到 cnxpwr.com）：

```bash
python _build/inquiry/frontend/build_preview.py --origin https://qa.example.invalid --site-key mock-sitekey --output /path/to/new-preview-directory
```

以上 origin/key 為示意值，不是可用測試網域或真實 Turnstile site key。輸出目錄需為不存在的新目錄；不提交預覽輸出或設定至公開 repo。若尚未完成 Apps Script 單檔授權、Worker/Turnstile 真實隔離環境與實際寫入回讀驗證，保持此版本為測試原始碼。

## 放行

先跑核心、瀏覽器模擬及既有 36 頁回歸 → 隔離環境真實驗證（不寄信）→ 核准寄送政策、後端嚴格額度及個資保存規則 → 受控實際收件驗收 → Benson 核准正式版本。正式前台切換必須另行核准，不在此測試版開啟。
