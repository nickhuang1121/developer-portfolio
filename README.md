# 黃裕淵 · 個人開發者官網

[正式網站](https://nickhuang1121.github.io/developer-portfolio/) · [繁體中文](https://nickhuang1121.github.io/developer-portfolio/zh/) · [English](https://nickhuang1121.github.io/developer-portfolio/en/)

靜態網站以 Python 標準函式庫產生 HTML，包含中英文首頁及每款行動產品的獨立頁面。首次開啟根網址時依瀏覽器語言進入繁中或英文版，手動選取的語言會儲存在目前瀏覽器。可直接分享帶有語言的網址。圖庫支援鍵盤操作與 Escape 關閉。

## 更新介紹與下載連結

1. 開啟 [產品資料檔](data/products.json)，用產品的永久識別碼 `id` 找到該筆資料。例如 `yomiame` 對應《黃泉雨》。
2. 修改 `title`、`type`、`summary` 或 `description` 下面的 `zh` 與 `en`。首頁和產品頁會採用同一筆資料。
3. `ios` 填 Apple 產品網址。Android 尚未開放下載時保留 `"android": null`。上架後將 `null` 換成雙引號包住的正式 Google Play 商品網址，系統會將「敬請期待」轉為可前往商店的平台連結。
4. 開發工具及書籍使用 `url` 儲存展示、安裝、購書網址，`action` 是對應的雙語連結文字。
5. 將修改提交至 `main`。GitHub Actions 會重新產生網站並部署到此 Repository 的 Pages。在 [部署紀錄](https://github.com/nickhuang1121/developer-portfolio/actions) 可確認更新完成。

## 新增產品

複製資料檔中**同類型**的一筆物件，改為新的、唯一的 `id`（英文小寫、數字及連字號）。產品依資料檔中的順序排列，遊戲輪播亦沿用此順序。

| 欄位 | 內容 |
| --- | --- |
| `section` | `games` 遊戲、`applications` 應用程式、`tools` 工具或 `publications` 出版品 |
| `feature`、`alt` | 展示圖片的檔名，以及雙語圖片描述 |
| `short`、`subtitle` | 遊戲輪播短標題與副標。書籍使用 `subtitle` 保存完整副書名 |
| `hero`、`mobileHero`、`heroAlt` | 選用的寬幅主視覺、手機直幅及雙語描述。省略專屬主視覺時會使用 `feature` |
| `smallFeature` | 選用的 720px 小尺寸展示圖，應與 1100px 主展示圖採相同構圖 |
| `screens`、`captions` | 圖庫檔名陣列與 `zh`、`en` 對應順序的圖說陣列 |
| `publisher`、`author`、`date`、`pages`、`isbn`、`topics` | 書籍出版資訊、頁數與技術主題 |

將網站版圖片放在 [site/assets/products](site/assets/products/)，資料填檔名即可。優先使用壓縮 WebP、核准的宣傳圖與已公開的操作畫面。每次在 [素材紀錄](docs/game-assets.md) 或 [工具與出版品紀錄](docs/tools-publication.md) 補上來源與裁切方式。

新增遊戲或應用程式後，建置流程會產生 `zh/產品-id/` 與 `en/產品-id/`。新增工具或書籍會出現在對應的首頁章節。改動已發布產品的 `id` 會改變其分享網址。

## 本機預覽

在專案根目錄執行下列命令，瀏覽器開啟 http://localhost:8000/ 。

```sh
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```

`site/assets/style.css` 管理版面，`site/assets/ui.js` 管理輪播、選單與圖庫，`scripts/build.py` 管理頁面樣板、SEO 與 sitemap。網站發布網址由建置檔的 `BASE` 設定。Actions 僅上傳 `dist/` 作為靜態網站。

## 素材紀錄

- [遊戲與應用程式的本機來源、專案辨識、裁切與取得狀態](docs/game-assets.md)
- [開發工具實機截圖、書封與出版資訊](docs/tools-publication.md)
- [Apple 與 Android 識別素材、使用方式與署名](docs/platforms.md)
