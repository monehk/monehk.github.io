# AGENTS.md — MoneHK 網站操作手冊（俾之後接手嘅 agent / 編輯）

香港理財・慳錢・著數內容網站。Astro 5 靜態網站，GitHub Actions 自動部署到 GitHub Pages（https://monehk.github.io）。

## 一句講晒
- 加文章 = 喺 `src/content/posts/` 新增一個 `.md`，push 上 `main`，Actions 會自動 build + deploy。
- 改品牌名／網址／作者／AdSense／配色（THEME）／電郵訂閱（NEWSLETTER）／聯絡電郵 = 只改 `site.config.mjs`。
- push 前必跑：`npm run check:content && npm run build`（兩個都要 exit 0）。

## 目錄
```
site.config.mjs            全站設定（品牌、網址、聯絡電郵、作者、分類、AdSense、THEME 配色、NEWSLETTER 電郵訂閱）
src/content/posts/*.md     文章（檔名 = 網址 slug：/<slug>/）
src/content.config.ts      文章 frontmatter schema（Zod 驗證，錯咗 build 會失敗）
src/pages/                 頁面：首頁、[slug] 文章、category / tag / archive 分頁、author、search、法律頁、rss.xml、sitemap.xml、robots.txt、404
src/components/            Header（含手機抽屜選單）/ Footer / PostCard / Pagination / Breadcrumbs / AdSlot / CookieConsent /
                           KeyTakeaways（30秒重點）/ Newsletter（訂閱表格）/ ContactEmail（防爬電郵）/ CategoryIcon（分類線條圖示）
src/lib/theme.mjs          由 THEME 計 CSS 顏色變數（含 WCAG AA 對比度保證）
src/pages/subscribe.astro  /subscribe/ 電郵訂閱頁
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
   updated: 2026-12-23       # 最後核對日期 → 文首「最後核對」綠色徽章（改內容／重新核對就更新）
   category: parking         # parking | credit-card | loans | subsidies | property | saving | deals
   tags: ["商場泊車", "沙田"]
   cover: "/images/covers/<slug>.webp"
   coverAlt: "描述圖片內容"
   coverCredit: "Photo via Unsplash（Unsplash License）"
   coverCreditUrl: "https://unsplash.com/photos/<id>"
   author: editor            # 對應 site.config.mjs AUTHORS 嘅 key（可省略）
   takeaways:                # 「30秒重點」fact sheet：3–4 點，每點一句，用 **粗體** 標決定性數字（必填，check:content 會驗）
     - "樓價 **HK$400 萬或以下**：從價印花稅只係 **HK$100**。"
   changelog:                # 「更新紀錄」：文末顯示；每次改內容喺最頂加一行（必填）
     - date: 2026-12-23
       note: "首次發佈。"
   faq:                      # 會喺文末顯示 FAQ，並輸出 FAQPage JSON-LD
     - q: "問題？"
       a: "答案。"
   ---
   ```
4. 正文格式（MoneHK 自家風格；**唔好再用「本文截至YYYY年M月，為你全面整理…」或任何其他網站嘅套語**，check:content 會擋）：
   - **引言（hook）**：一段 2–4 句，用自然嘅香港書面廣東話，由讀者處境入題（例如「揸車去尖沙咀，最驚兩件事…」），即刻講出 1–2 個**粗體關鍵數字**，最後一句講下面會拆咩。每篇開頭都要唔同，唔好用共用模板句；唔使寫「資料核對自…」（核對日期由 `updated` 徽章顯示，來源放文末）。
   - 文首自動顯示：「最後核對」徽章（`updated`）＋「30秒重點」（`takeaways`）——唔好喺正文重複寫一次。
   - 每個 `##` H2 回答一個搜尋問題（最新收費/資格、優惠攻略、位置/流程、比較/後備選擇）；
   - 中伏位一節用 `## 最易中伏嘅幾個位`（唔好用「必睇注意事項（防伏指南）」）；
   - 產品／計劃／優惠類文章，喺結尾前加 `## 適合邊類人／唔適合邊類人`（兩個粗體小標＋bullet，例如「**適合**」「**唔太適合**」，或「**里數卡較啱**」「**現金回贈卡較啱**」）；法規／純教學類（例如放債人條例、APR）可以唔加，避免變成個人建議；
   - 用 Markdown 表格（自動手機橫向捲動、標題列深藍、斑馬紋）、粗體開頭嘅 bullet、`### 實戰計數` 例子、`>` 引用＝提示框；
   - 結尾用 `## 一句講晒` 一段可執行重點（唔好叫「總結」）；
   - 最尾 `**資料來源**：` 列官方連結，收尾一句「數字如有修訂，一律以官方最新公布為準。」（唔好寫「資料核對日期：…」，日期已喺徽章同更新紀錄）；
   - 唔好寫 `## 常見問題`，FAQ 放 frontmatter；「更新紀錄」放 frontmatter `changelog`。
   - 寫完可以用 12 字中文 n-gram 對比參考網站（例如 moneyhk101 同題文章），只應剩官方名稱／表格標題重疊，唔可以有共用句子。
5. 內容規則：數字只可以來自官方/一手來源（gov.hk、社署、稅務局、房委會、商場官網、銀行官網）；唔肯定就寫「以官方最新公布為準」；**不得抄寫或改寫其他網站文章**；正文＋FAQ 漢字 ≥ 1,500（`check:content` 會驗）。
6. `npm run check:content && npm run build`，兩個都過先 commit + push。

## AdSense
- `site.config.mjs` → `ADSENSE.publisherId` **留空時：無任何廣告 script、無廣告位 HTML、無 ads.txt**。
- 批核後填 `ca-pub-XXXXXXXXXXXXXXXX`，再按需要填 `slots.inArticleTop / inArticleMid / afterContent / sidebar`（AdSense 廣告單元嘅 data-ad-slot）。
- 廣告位置：文章第一段後、文章中段 H2 前（≥3 個 H2 先有）、文章完結後、桌面側欄。
- ads.txt 會喺 build 時自動生成到網站根目錄。
- 用戶揀「只用必要 cookies」→ 自動 `requestNonPersonalizedAds = 1`。
- 唔好自己作一個 publisher ID。

## 配色主題（THEME）
- `site.config.mjs` → `THEMES` 有 6 個預設：`navy-gold`、`forest-champagne`、`midnight-teal`、`burgundy-stone`、`graphite-amber`、`trust-blue-orange`。
- **現用 `THEME = 'trust-blue-orange'`**（Harold 2026-12-23 揀定）。改呢一個字就換晒全站顏色；預覽其他主題可以 `MONEHK_THEME=navy-gold npm run build`（唔使改檔）。
- `src/lib/theme.mjs` 會喺 build 時注入 `:root` CSS 變數，並自動調深 accent／muted 等到 WCAG AA（4.5:1）。用 `node -e "import('./src/lib/theme.mjs').then(m=>console.table(m.themeReport()))"` 睇每個主題嘅對比度。
- **trust-blue-orange 顏色角色（唔好亂用）**：

  | Token | 值 | 用途 |
  | --- | --- | --- |
  | `--c-primary` | #0B3B60 | 頁頭頂線、hero、H1/H2、表格標題列、logo（配白字） |
  | `--c-cta` | #C2410C | **全站唯一實色白字按鈕**（`.btn--cta`／`.btn--primary`：訂閱、立即申請、睇優惠），白字 5.18:1 |
  | `--c-cta-hover` | #9A3412 | CTA `:hover` |
  | `--c-cta-active` | #7C2D12 | CTA `:active`（撳落） |
  | focus | 3px `--c-primary` 外框＋白色間隔 | CTA `:focus-visible`；其他元素用 3px `--c-accent` 外框 |
  | `--c-deal-bg` / `--c-deal-fg` / `--c-deal-border` | #ECFDF5 / #047857 / #A7F3D0 | 優惠、最低價、優惠碼框（`.deal`）、「最後核對」徽章、訂閱成功訊息 |
  | `--c-tag-bg` / `--c-tag-fg` | #FEF3C7 / #92400E | 限時／折扣標籤（`.tag`）、表格錯誤提示 |
  | `--c-accent` | #F97316 | **只作細小非文字裝飾**：圖示、底線、編號底線、進度；永遠唔好放喺文字底或者做實色色塊 |
  | `--c-success` / `--c-success-ink` | #10B981 / #047857 | 綠色只作填色／圖示（配深色字）；綠色文字用 #047857 |
  | `--c-bg` / `--c-alt` | #FFFFFF / #F8FAFC | 頁面底色／交替區塊、表格斑馬紋、卡片區 |
  | `--c-text` / `--c-muted` | #1E293B / #5B6B80 | 正文／次要文字 |

- 其他按鈕：`.btn--outline`（白底深藍字＋細邊，hover 淺藍底）、`.btn--ghost`（深藍底上嘅白框按鈕）。唔好新增其他實色按鈕、唔好用珊瑚色／紅色做 accent。
- 字體：系統字（PingFang HK／Noto Sans HK…）；標題用 `"MHK Serif"`，只會用裝置本身已有嘅宋體／Noto Serif（`local()`，零下載），冇就自動用無襯線，保持 LCP。數字用 tabular-nums。

## 版面規範（2026-12-23 層級＋簡約版）
- **字級（`global.css` → `--fs-*`）**：mobile／≥640／≥1080：display 26/36/44、h1 24/28/34、h2 20/22/24、h3 17.5/18.5/19.5、卡片標題 17（mobile 列表 17.5）、正文 16.5/17/17、small 14/14/14.5、meta 12.5/12.5/13。新元件一律用 token，唔好寫死 px。
- **間距**：`--sp-section` 28/40/52、`--sp-head` 14/18/20、`--sp-card` 16/20/24。區塊之間用 1px 分隔線，唔再用交替底色 band；卡片無陰影、無框。
- **卡片系統（PostCard）**：首頁／分類／彙整／相關文章同一款：封面（mobile 2:1、≥640 16:9）＋分類徽章疊喺封面左上＋標題＋（≥640 先有 2 行摘要）＋日期・閱讀時間。
- **首頁（通用財經版面，全部由 `HOME` 控制）**：hero → 最新（頭條 ≥900 佔 2×2＋2 張）→ 精選工具（`HOME.highlights`，空陣列就唔出）→ 分類區塊（「最新」以外仲有 ≥ `categoryBlockMin` 篇嘅分類，每個 3 篇，最多 `categoryBlockMax` 個）→ 更多文章（未出現過嘅，`moreCount` 篇）→ 按範疇瀏覽（chips，由 `CATEGORIES` 生成）。模板入面唔好寫死任何主題（泊車、優惠…）或分類。
- **文章**：≥1080 正文欄 720px（約 42 個中文字）＋ 280px 目錄側欄；960–1079 側欄 240px；640–959 單欄置中。
- **Logo／icon**：全部喺 `public/brand/`，路徑同 alt 喺 `site.config.mjs → BRAND`。頁頭 `logo-header`（≥640，44px 高，含口號）／`logo-header-m`（<640，32px 高，去咗口號字）；`icon-192/512.png`、`favicon-32.png`、`apple-touch-icon.png`（實色底）；`/favicon.ico`（16/32/48）留喺 `public/` 根目錄。`/site.webmanifest` 由 `src/pages/site.webmanifest.ts` 按 config 生成。唔好改色或重畫 Harold 提供嘅原圖。
- **搜尋**：頁頭放大鏡開浮動搜尋（Header.astro，Pagefind 第一次打開先載入；最多 8 個結果，分類／日期來自文章 `data-pagefind-meta`）。無 JS 時照去 `/search/`。
- **廣告**：publisherId 空白時無任何廣告 HTML；開通後 `.ad-slot` 只有上下 32px 中性間距，無底色無框。

## 用呢個 repo 開第二個網站／換品牌（同一套 code，多個站）
版面係通用財經新聞版（頁頭＋分類導航、頭條＋最新、分類區塊、文章＋目錄側欄、頁尾），所有品牌／題材嘢只喺 `site.config.mjs` 同 `public/brand/`：
1. 複製 repo（GitHub「Use this template」或 fork 去新 repo，例如 `<org>/<org>.github.io`），Settings → Pages → Source 揀「GitHub Actions」。
2. `site.config.mjs`：
   - `SITE`：`name`、`tagline`、`description`、`url`、`contactEmail`、`contactUrl`、`foundedYear`。
   - `BRAND`：logo（desktop／mobile 兩個尺寸＋`width`/`height`＋`alt`）、icon 路徑、`footerBlurb`。
   - `HOME`：hero 文案同兩個掣、各區塊標題、`highlights`（精選工具，可以 `[]`）、`categoryBlocks`／`categoryBlockMin`／`categoryBlockMax`／`moreCount`。
   - `CATEGORIES`：key = 網址 slug，`name`、`description`，可選 `icon`（24×24 stroke SVG path；冇就用通用圖示）。頁頭導航、手機選單、頁尾、首頁 chips、分類頁全部自動跟。
   - `AUTHORS`／`DEFAULT_AUTHOR`、`FOOTER`（關於本站／法律資訊連結）、`THEME`（6 個配色預設揀一個，AA 對比自動計）、`ADSENSE`（新站留空，批核後先填）、`NEWSLETTER`（`provider: ''` = 唔出表格）。
3. `public/brand/`：換晒 logo（透明底，裁走空邊；頁頭圖輸出 2 倍高度 WebP＋PNG）、`icon-192/512.png`、`favicon-32.png`、`apple-touch-icon.png`；`public/favicon.ico` 根目錄；`public/images/og-default.png`（1200×630）。
4. 刪舊文章：`src/content/posts/*.md`、`public/images/covers/*`；按「新增文章流程」寫新站文章（frontmatter `category` 要對應新 `CATEGORIES` key）。
5. 改 `src/pages/about.astro`、`contact.astro`、`privacy.astro`、`disclaimer.astro`、`terms.astro` 入面嘅網站描述；頁尾「重要提示」（`Footer.astro`）按新站題材調整合規字眼（唔好刪合規聲明）。
6. `npm run check:content && npm run build`，兩個 exit 0 先 push；部署後跑「部署後檢查」。
唔好喺 component 入面寫死品牌名、分類或題材文字——要加新嘢就加 config 欄位。

## 電郵訂閱（NEWSLETTER）
- 設定喺 `site.config.mjs` → `NEWSLETTER`；**`provider: ''`（現時）= 全站唔顯示任何訂閱表格**（首頁 band、文章尾、側欄 CTA 全部唔出），`/subscribe/` 只顯示「電郵訂閱即將推出」＋ RSS，並設 `noindex`、唔入 sitemap。頁頭／hero「免費訂閱」掣照樣連去 `/subscribe/`。
- 開通（揀一個，**由 Harold 自己開帳戶**，唔好代開、唔好作 ID）：
  - Buttondown：`provider: 'buttondown'`，`buttondown.username: '<用戶名>'` → 表格 POST `https://buttondown.com/api/emails/embed-subscribe/<用戶名>`（欄位 `email`，另加 `embed=1`）。
  - MailerLite：`provider: 'mailerlite'`，`mailerlite.action: '<嵌入表格 form action 完整網址>'`（欄位 `fields[email]`、`ml-submit=1`、`anticsrf=true`）。
  - Formspree：`provider: 'formspree'`，`formspree.formId: '<ID>'` → `https://formspree.io/f/<ID>`（JSON 回應，有真正成功／失敗判斷；honeypot 用 `_gotcha`）。
- 表格功能：同意剔格（連去 `/privacy/#newsletter`）、隱藏 honeypot 欄（有人填就當成功但唔提交）、前端電郵格式檢查、提交中／成功（綠色 deal 樣式）／錯誤（黃色 tag 樣式）狀態；無 JS 時會直接 POST 去供應商（新分頁）。Buttondown／MailerLite 用 `no-cors` 提交，只能判斷網絡錯誤；要準確錯誤訊息揀 Formspree。
- 開通後：喺 `/subscribe/` 試一次真實訂閱、確認收到確認信；私隱政策第 2 節已寫好電郵訂閱資料處理（如供應商唔係上述三個，要改返名）。

## 聯絡電郵
- `SITE.contactEmail = 'vvotzs@gmail.com'`：聯絡我們（主要聯絡方法卡）、私隱政策第 9 節都會顯示。
- 輕度防爬：HTML 只有倒轉咗嘅字串，由 JS 砌返 `mailto:`；無 JS 顯示「vvotzs [at] gmail [dot] com」。GitHub Issues 只係次要選項。

## 合規字眼（唔好刪）
- 頁尾「重要提示」、關於我們、免責聲明都寫明：本站係獨立資訊網站，**唔係銀行／持牌財務機構／放債人，未獲 HKMA 或 SFC 發牌**，內容不構成財務建議。唔好加任何牌照號碼、虛構地址或「客戶經理」相片。

## 改品牌名 / 換網域
- 品牌：`SITE.name`、`SITE.tagline`、`SITE.description`。
- 自訂網域：改 `SITE.url`，新增 `public/CNAME`（內容只有網域，例如 `monehk.com`），再喺 GitHub repo Settings → Pages 設定 custom domain + Enforce HTTPS。

## 部署
- push `main` → `.github/workflows/deploy.yml`。Pages source 必須係「GitHub Actions」。
- 部署後檢查：首頁、/category/parking/、任一文章、/subscribe/、/contact/、/privacy/、/sitemap.xml、/robots.txt、/rss.xml、亂打網址（404）都應該正常；390px 同 1440px 唔可以有橫向捲動。
- 冷啟動嘅 Pages 第一次可能 ERR_EMPTY_RESPONSE，reload 就得。

## 本地開發
```bash
npm ci
npm run dev        # http://localhost:4321
npm run build      # 輸出 dist/，包含 pagefind 搜尋索引
npm run preview
```
注意：搜尋（/search/）要 build 後先有 pagefind 索引，dev 模式唔會有結果。
