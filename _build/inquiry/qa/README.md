# CHONEX B09 隔離驗收

只供本專案的合成資料驗收。正式環境不匯入這個資料夾。測試程式只申請 drive.file 及 userinfo.email，沒有寄信權限。

## 測試範圍

1. 使用專用測試專案、獨立試算表及 qa/appsscript.json。加入 Code.gs、Smoke.gs 及 Session.gs。先以 runIsolatedQA 驗證，重跑結果應為同一筆。只有測試專案可安裝 Session.gs。
2. 取得網路測試授權後再建立 Web App 和專用 workers.dev 測試服務。請勿對正式網域加路由。測試小工具只設定這個完整測試主機名。機密值僅透過私有設定處理。
3. staging.mjs 使用原本的 Worker 模組。將兩個公開占位值替換成已核准的完整測試主機名和公開 sitekey。單檔編輯器可移除 worker.mjs 最後的 default 匯出與 staging.mjs 的 import 後依序合併，其他邏輯保持原樣。正式限流驗收須另行確認三項原生綁定。沒有原生綁定時，只有隔離測試版使用程序內限流，不能作為正式限流通過證據。
4. 手動執行 openB09TestWindow。期間為 60 分鐘，私有屬性僅指向先前建立的隔離檔。將簽章密鑰、測試 Web App 網址及 Turnstile 密鑰分別放入同名 Worker Secret。不要將任何機密放進網址、原始碼或截圖。使用限時驗收碼進入。session cookie 最多 30 分鐘，不能啟用正式寄信或讀取正式主檔。
5. 測試繁中及相同識別碼重送、英日並行，核對試算表實際紀錄。網路測試最多新增三筆固定資料，與編輯器原始測試列分開。若有異常，先確認試算表再以同一資料重試。不得以離線成功替代服務實測。
6. 完成後執行 closeB09TestWindow 立即停用，清除本次暫時簽章及驗收碼。回讀確認端點不能再寫入，保留測試證據。測試時段到期後，Worker 與 Apps Script 會各自拒絕新請求。

## 離線測試

執行 node _build/inquiry/qa/test-staging.mjs 檢查開關、密碼驗證、測試資料限制、三語重送與關閉。測試不使用任何正式服務。
