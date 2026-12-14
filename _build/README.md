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
| `assets/site.js` | 詢價表單（第一階段以 Email 送出） | 可 |
| `assets/og-image.png` | 社群分享圖 | 可替換 |
| `**/index.html`、`404.html`、`sitemap.xml`、`robots.txt` | 產生結果 | **不可手改**，改來源後重建 |
| `image/` | 舊站圖片，全為 AI 生成或軍用造型，**新版不引用**，保留待 Benson 決定 | 不可引用 |

## 流程

```bash
python3 _build/build.py                 # 重建 24 頁
python3 _build/check_site.py            # 靜態檢查
python3 _build/check_site.py --browser  # 加 320~1920 px 溢出檢查
```

全部 PASS 才提交。只在自己的分支提交，不推送 `main`、`v2.3-redesign`、`backup/*`。

## 規則摘要

- 只公開 Benson 核准的資料；未確認規格寫「確認中，可透過技術詢價索取」。
- 不用 AI 圖冒充產品、測試、團隊或客戶。實拍照片圖說格式：`類型｜日期｜地點｜說明`。
- 禁用宣稱見 `check_site.py` 的 `BANNED`。
- 三語同步修改，語言切換須對應同一頁。
