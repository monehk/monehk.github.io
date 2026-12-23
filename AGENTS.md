# AGENTS.md — MoneHK 網站操作手冊（俾之後接手嘅 agent / 編輯）

香港理財・慳錢・著數內容網站。Astro 5 靜態網站，GitHub Actions 自動部署到 GitHub Pages（https://monehk.github.io）。

## 一句講晒
- 加文章 = 喺 `src/content/posts/` 新增一個 `.md`，push 上 `main`，Actions 會自動 build + deploy。
- 改品牌名／網址／作者／AdSense = 只改 `site.config.mjs`。
- push 前必跑：`npm run check:content && npm run build`（兩個都要 exit 0）。

## 目錄
```
site.config.mjs            全站設定（品牌、網址、作者、分類、AdSense）
src/content/posts/*.md     文章（檔名 = 網址 slug：/<slug>/）
src/content.config.ts      文章 frontmatter schema（Zod 驗證，錯咗 build 會失敗）
src/pages/                 頁面：首頁、[slug] 文章、category / tag / archive 分頁、author、search、法律頁、rss.xml、sitemap.xml、robots.txt、404
src/components/            Header / Footer / PostCard / Pagination / Breadcrumbs / AdSlot / CookieConsent
src/lib/posts.ts           文章查詢、閱讀時間、相關文章、分頁、JSON-LD 工具
src/lib/rehype-plugins.mjs 表格包 .table-wrap（手機左右捲）、文章內廣告位插入
public/images/covers/      封面圖（1200×675 WebP）
scripts/check-content.mjs  文章質素檢查
.github/workflows/deploy.yml  CI：npm ci → check:content → build → deploy-pages
```

## 新增文章流程
1. 揀 slug：細楷英文 + 數字 + `-`，例如 `apm-parking-fee-free-parking`。唔可以用 about/contact/privacy/disclaimer/terms/search/archive/category/tag/author。
2. 封面：用免版稅圖（Unsplash / Pexels）或自製圖，轉成 1200×675 WebP（< 150KB）放 `public/images/covers/<slug>.webp`：
   ```bash
   convert in.jpg -resize 1200x675^ -gravity center -extent 1200x675 -quality 72 public/images/covers/<slug>.webp
   ```
   Unsplash 圖填 `coverCredit: "Photo via Unsplash（Unsplash License）"` + `coverCreditUrl: <相片頁>`；知道攝影師名可寫 `Photo by 名 / Unsplash`。**唔好用 moneyhk101 或其他網站嘅圖。**
3. 建立 `src/content/posts/<slug>.md`：
   ```yaml
   ---
   title: "主題＋年份＋問題鈎（時租幾錢？邊間好？即睇…）（12月更新）"
   description: "80–160 字，包含關鍵數字"
   date: 2026-12-23          # 發佈日期
   updated: 2026-12-23       # 最後核對日期（改內容就更新）
   category: parking         # parking | credit-card | loans | subsidies | property | saving | deals
   tags: ["商場泊車", "沙田"]
   cover: "/images/covers/<slug>.webp"
   coverAlt: "描述圖片內容"
   coverCredit: "Photo via Unsplash（Unsplash License）"
   coverCreditUrl: "https://unsplash.com/photos/<id>"
   author: editor            # 對應 site.config.mjs AUTHORS 嘅 key（可省略）
   faq:                      # 會喺文末顯示 FAQ，並輸出 FAQPage JSON-LD
     - q: "問題？"
       a: "答案。"
   ---
   ```
4. 正文格式（跟現有文章）：
   - 引言段：**粗體關鍵數字** + 「本文截至YYYY年M月，為你全面整理…」+ 資料來源說明；
   - 每個 `##` H2 回答一個搜尋問題（最新收費/資格、優惠攻略、位置/流程、必睇注意事項（防伏指南）、比較/後備選擇）；
   - 用 Markdown 表格（自動手機橫向捲動）、粗體開頭嘅 bullet、`### 實戰計數` 例子；
   - `## 總結` 一段可執行建議；
   - 最尾 `**資料來源**：` 列官方連結 + 「資料核對日期：…，以官方最新公布為準。」
   - 唔好寫 `## 常見問題`，FAQ 放 frontmatter。
5. 內容規則：數字只可以來自官方/一手來源（gov.hk、社署、稅務局、房委會、商場官網、銀行官網）；唔肯定就寫「以官方最新公布為準」；**不得抄寫或改寫其他網站文章**；正文＋FAQ 漢字 ≥ 1,500（`check:content` 會驗）。
6. `npm run check:content && npm run build`，兩個都過先 commit + push。

## AdSense
- `site.config.mjs` → `ADSENSE.publisherId` **留空時：無任何廣告 script、無廣告位 HTML、無 ads.txt**。
- 批核後填 `ca-pub-XXXXXXXXXXXXXXXX`，再按需要填 `slots.inArticleTop / inArticleMid / afterContent / sidebar`（AdSense 廣告單元嘅 data-ad-slot）。
- 廣告位置：文章第一段後、文章中段 H2 前（≥3 個 H2 先有）、文章完結後、桌面側欄。
- ads.txt 會喺 build 時自動生成到網站根目錄。
- 用戶揀「只用必要 cookies」→ 自動 `requestNonPersonalizedAds = 1`。
- 唔好自己作一個 publisher ID。

## 改品牌名 / 換網域
- 品牌：`SITE.name`、`SITE.tagline`、`SITE.description`。
- 自訂網域：改 `SITE.url`，新增 `public/CNAME`（內容只有網域，例如 `monehk.com`），再喺 GitHub repo Settings → Pages 設定 custom domain + Enforce HTTPS。

## 部署
- push `main` → `.github/workflows/deploy.yml`。Pages source 必須係「GitHub Actions」。
- 部署後檢查：首頁、/category/parking/、任一文章、/privacy/、/sitemap.xml、/robots.txt、/rss.xml、亂打網址（404）都應該正常。
- 冷啟動嘅 Pages 第一次可能 ERR_EMPTY_RESPONSE，reload 就得。

## 本地開發
```bash
npm ci
npm run dev        # http://localhost:4321
npm run build      # 輸出 dist/，包含 pagefind 搜尋索引
npm run preview
```
注意：搜尋（/search/）要 build 後先有 pagefind 索引，dev 模式唔會有結果。
