# 遊戲與應用程式的素材來源

2026-12-03 檢視。以下路徑以本機 Godot 工作目錄 `~/godot/` 為基準。網站採用開發者既有的宣傳圖與實際遊戲畫面，所有網站圖檔均為壓縮後的 WebP。行動版《黃泉雨》使用獨立直幅構圖。

## 產品與商店核對

以 Chrome 開啟指定的四個 App Store 產品頁，並用 Apple 的公開商店資料比對產品 ID、繁體中文及美國英文名稱、介紹與官方截圖。另逐張檢視本機上架圖與 Apple iPad 螢幕截圖；下載的商店校對檔只留在工作暫存區。

| 專案 | 繁中名稱 | 美國英文商店名稱 | 核對依據 |
| --- | --- | --- | --- |
| `yomiame` | [黃泉雨](https://apps.apple.com/tw/app/%E9%BB%83%E6%B3%89%E9%9B%A8/id6836343396) | YOMIAME: Nightfall Samurai | project.godot 的遊戲標題為「黃泉雨」。同層的 ashen_veil 為此目錄的符號連結。 |
| `galaxy-heart` | [銀河之心 Galaxy Heart](https://apps.apple.com/tw/app/%E9%8A%80%E6%B2%B3%E4%B9%8B%E5%BF%83-galaxy-heart/id6838578931) | Galaxy Heart | project.godot 的名稱與描述分別記載 Galaxy Heart 及銀河之心。 |
| `the-last-lightkeeper` | [光之遺跡](https://apps.apple.com/tw/app/%E5%85%89%E4%B9%8B%E9%81%BA%E8%B7%A1/id6838331037) | The Last Lightkeeper | project.godot 使用專案開發名，docs/mobile-localization-1.1.0.md 的標題為「光之遺跡」，App Store 亦列有相同的英文名稱。 |
| `exam-velocity` | [考速傳說](https://apps.apple.com/tw/app/%E8%80%83%E9%80%9F%E5%82%B3%E8%AA%AA/id6832570447) | 考速傳說 | project.godot 使用正式中文名，README.md 另列專案英文名 Exam Velocity。 |

## 網頁實際使用檔案

路徑位於網站的 `assets/products/`。展示圖可裁切遊戲畫面，圖庫保留完整畫幅。表內尺寸是網站檔案的寬與高，單位為像素。

| 網站檔名 | 本機來源 | 尺寸 |
| --- | --- | --- |
| `yomiame-hero.webp` | `yomiame/上架使用素材/04_來源與可編輯檔/feature_background_generated.png` | 1800 × 687 |
| `yomiame-hero-mobile.webp` | `yomiame/上架使用素材/04_來源與可編輯檔/原海報無字背景.png` | 720 × 1080 |
| `yomiame-feature.webp` | `yomiame/上架使用素材/02_App_Store/iPad_13吋_2064x2752/01_雨夜交鋒.jpg` | 1100 × 733 |
| `galaxy-heart-feature.webp` | `galaxy-heart/docs/store-listing/screenshots/ipad/01-aim.jpg` | 1100 × 733 |
| `lightkeeper-feature.webp` | `the-last-lightkeeper/dist/store-assets/apple/ipad-13/zh-Hant/03-portals.png` | 1100 × 602 |
| `lightkeeper-feature-small.webp` | `the-last-lightkeeper/dist/store-assets/apple/ipad-13/zh-Hant/03-portals.png` | 720 × 394 |
| `galaxy-heart-feature-small.webp` | `galaxy-heart/docs/store-listing/screenshots/ipad/01-aim.jpg` | 720 × 480 |
| `exam-velocity-feature.webp` | `exam-velocity/output/store-release/apple-product-header.png` | 1200 × 514 |
| `yomiame-screen-1.webp` | `yomiame/上架使用素材/02_App_Store/iPad_13吋_2064x2752/01_雨夜交鋒.jpg` | 800 × 1067 |
| `yomiame-screen-2.webp` | `yomiame/上架使用素材/02_App_Store/iPad_13吋_2064x2752/02_竹林燈守.jpg` | 800 × 1067 |
| `galaxy-heart-screen-1.webp` | `galaxy-heart/docs/store-listing/screenshots/ipad/01-aim.jpg` | 800 × 1067 |
| `galaxy-heart-screen-2.webp` | `galaxy-heart/docs/store-listing/screenshots/ipad/03-storm.jpg` | 800 × 1067 |
| `lightkeeper-screen-1.webp` | `the-last-lightkeeper/dist/store-assets/apple/ipad-13/zh-Hant/02-stone-gates.png` | 1080 × 810 |
| `lightkeeper-screen-2.webp` | `the-last-lightkeeper/dist/store-assets/apple/ipad-13/zh-Hant/04-final-board.png` | 1080 × 810 |
| `exam-velocity-screen-1.webp` | `exam-velocity/output/store-release/ios-ipad/01-run-and-quiz.png` | 800 × 1067 |
| `exam-velocity-screen-2.webp` | `exam-velocity/output/store-release/ios-ipad/04-question-review.png` | 800 × 1067 |

## 製作與授權依據

- 《黃泉雨》的上架素材包將原版海報列為官網與社群宣傳用途。首頁橫幅用既有無字宣傳背景的左側墨色延展留白，保留武士、神社與鳥居的原構圖。直幅來自同套直式無字海報。專案紀錄記載該套既有橫幅曾以生成工具延展。兩款海報皆屬宣傳美術。遊戲展示及圖庫另外採用實際上架截圖。
- 《黃泉雨》專案將角色與部分場景來源列為 Grab3D、Poly Haven 的 CC0 素材。專案亦使用已購特效 Animations Fusion © Dreams Circle，其手冊將使用範圍限於整合後的作品。官網選用既有的雨夜與竹林商店畫面，未取用特效圖集、音效、模型或貼圖。原專案參考文件為 `yomiame/assets/source/THIRD-PARTY-LICENSES.txt`、`yomiame/assets/source/animations_fusion/MANUAL.txt` 及 `yomiame/上架使用素材/尺寸規範與使用說明.md`。
- 《銀河之心》和《光之遺跡》的展示圖由實際商店遊戲畫面裁切而成。《考速傳說》的橫向宣傳美術取自開發者的商店上架輸出，兩張操作畫面為同組 Apple 平板截圖。

## 素材取得狀態

社群分享圖 `site/assets/brand/social.jpg` 使用同一張《黃泉雨》橫幅，加上開發者署名，輸出 1200 × 630 JPEG。

四項產品均有本機宣傳圖或已上架遊戲截圖可用，亦已取得 Apple 公開的 iPhone、iPad 截圖供比對。這批展示所需的手機產品素材皆已取得。宣傳影片未納入本次版面。
