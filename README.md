# MoneHK

香港理財・慳錢・著數攻略網站（暫定品牌名，可喺 `site.config.mjs` 一處改名）。

- 線上：https://monehk.github.io
- 技術：Astro 5（純靜態）＋ Pagefind 站內搜尋 ＋ GitHub Actions → GitHub Pages
- 內容：`src/content/posts/*.md`（一篇一個檔案）

## 功能
- 首頁（最新文章、最新列表、分類瀏覽）、分類頁、標籤頁、全部文章彙整（分頁）
- 文章頁：麵包屑、分類標籤、作者、日期、閱讀時間、分享掣、封面＋圖片來源、最後更新、目錄（TOC）、FAQ、相關文章、側欄
- SEO：canonical、OG / Twitter meta、JSON-LD（WebSite、Organization、Article、BreadcrumbList、FAQPage、ProfilePage）、`/sitemap.xml`、`/robots.txt`、`/rss.xml`、`lang="zh-HK"`
- AdSense 準備：關於我們、聯絡我們、私隱政策（cookies + Google AdSense）、免責聲明、使用條款、Cookie 同意橫額、可設定嘅 publisher ID 及廣告位（未設定 = 唔輸出任何廣告）
- 手機優先、系統字型（零外部字型）、表格只喺表格內橫向捲動

## 常用指令
```bash
npm ci
npm run dev
npm run check:content   # 文章質素檢查
npm run build           # astro build + pagefind
```

## 設定
全部喺 `site.config.mjs`：品牌名、網址、聯絡方法、作者、分類、AdSense publisher ID 同廣告位 slot。

## 寫文章
詳見 [AGENTS.md](./AGENTS.md)（給編輯同 AI agent 嘅完整流程同格式規範）。

## AdSense 申請前待辦
1. 建議綁定自訂網域（改 `SITE.url` + `public/CNAME`）。
2. 喺 `SITE.contactEmail` 填入可收信嘅電郵。
3. 持續新增原創文章。
4. 批核後喺 `ADSENSE.publisherId` 填入 `ca-pub-…`，push 即會載入廣告及生成 `ads.txt`。

## 圖片
封面相片來自 Unsplash（Unsplash License），每篇文章封面下有來源連結。站標及預設分享圖為自製圖。
