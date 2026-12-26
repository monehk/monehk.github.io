// =============================================================
//  MoneHK 全站設定（改名、換網域、加 AdSense 都只需改呢個檔案）
//  Single source of truth for brand, URL, author and AdSense.
// =============================================================

export const SITE = {
  // 品牌名稱（暫定）：改呢度，全站標題、Logo 文字、版權、JSON-LD 都會跟住變
  name: 'MoneHK',
  // 品牌副標題 / 口號
  tagline: '香港理財・慳錢・著數攻略',
  // 首頁及預設 meta description
  description:
    'MoneHK 整理香港最新理財、慳錢同著數資訊：商場泊車優惠、信用卡回贈、私人貸款、政府津貼、置業印花稅、報稅扣稅及公眾假期攻略，資料以官方來源為本。',
  // 正式網址（無尾斜線）。轉自訂網域時改呢度，並喺 public/ 加 CNAME（見 README）
  url: 'https://monehk.github.io',
  locale: 'zh-HK',
  ogLocale: 'zh_HK',
  // 聯絡電郵（聯絡我們、私隱政策會顯示）。⚠️ 申請 AdSense 前請填入你可收信嘅地址；
  // 留空時，聯絡頁只會顯示下面嘅 contactUrl（GitHub Issues）。
  contactEmail: 'vvotzs@gmail.com',
  contactUrl: 'https://github.com/monehk/monehk.github.io/issues',
  // 每頁文章數（首頁「最新」、分類、標籤、彙整分頁）
  postsPerPage: 9,
  // 預設分享圖（OG image）
  defaultOgImage: '/images/og-default.png',
  // 網站成立年份（版權用）
  foundedYear: 2026,
};

// =============================================================
//  品牌圖像（BRAND）：換品牌時換晒呢度嘅檔案路徑同 alt 就得，模板唔使改。
// =============================================================
export const BRAND = {
  logo: {
    alt: 'MoneHK 香港理財・慳錢・著數攻略',
    desktop: { webp: '/brand/logo-header.webp', png: '/brand/logo-header.png', width: 221, height: 44 },  // ≥640px
    mobile: { webp: '/brand/logo-header-m.webp', png: '/brand/logo-header-m.png', width: 169, height: 32 }, // <640px（無口號版）
  },
  // 所有品牌檔案放 public/brand/（/favicon.ico 例外：瀏覽器會直接搵根目錄）
  icon: '/brand/icon-512.png',            // JSON-LD publisher / Organization logo、manifest 512
  icon192: '/brand/icon-192.png',         // manifest 192
  favicon32: '/brand/favicon-32.png',
  appleTouchIcon: '/brand/apple-touch-icon.png', // 180×180，實色底
  footerIcon: '/brand/icon-72.png', // 頁尾細 icon（36px 顯示）
  footerBlurb: 'MoneHK 計算香港日常開支同著數：泊車、政府津貼、稅務、信用卡同貸款。每篇文章返查政府部門、法例同機構官方網頁，並列明最後核對日期；數字同優惠以官方最新公布為準。',
};

// 頁尾連結（分類一欄自動由 CATEGORIES 生成）
export const FOOTER = {
  about: { title: '關於本站', links: [ ['關於我們', '/about/'], ['聯絡我們', '/contact/'], ['電郵訂閱', '/subscribe/'], ['文章彙整', '/archive/'], ['RSS', '/rss.xml'] ] },
  legal: { title: '法律資訊', links: [ ['私隱政策', '/privacy/'], ['免責聲明', '/disclaimer/'], ['使用條款', '/terms/'] ] }, // 「Cookie 設定」自動加喺最尾
};

// =============================================================
//  首頁（HOME）：所有首頁文案同區塊都由呢度控制，模板係通用財經版面
//  （hero → 最新（頭條＋2）→ 精選工具 → 分類區塊 → 更多文章 → 按範疇瀏覽）。
// =============================================================
export const HOME = {
  hero: {
    eyebrow: '香港日常開支・津貼、稅務、泊車、卡數逐項計',
    title: ['泊車、交稅、津貼、卡數，', '計清條數先至唔會蝕。'], // 每個元素一行（桌面換行）
    sub: '商場泊車收費、政府津貼、印花稅、貸款利率同報稅扣除——每篇攻略都列明官方資料來源同最後核對日期，計法、例子同中伏位一次講晒。',
    note: 'MoneHK 唔係持牌銀行、保險公司、證券商或財務公司；內容只供一般參考，數字同優惠以各官方機構最新公布為準。',
    primary: { label: '免費訂閱', href: '/subscribe/' },
    secondary: { label: '瀏覽全部攻略', href: '/archive/' },
  },
  latestTitle: '最新慳錢攻略',
  moreTitle: '更多香港日常開支攻略',
  moreCount: 6,
  // 精選工具／指南（留空陣列 = 唔顯示呢個區塊）。slug = 文章檔名；icon = 24×24 SVG path（stroke 線條）。
  highlightsTitle: '逐個數字教你計',
  highlights: [
    { slug: 'stamp-duty-calculation-2026', title: '印花稅計算', desc: '樓價 × 稅率表、邊際寬減逐級計', icon: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18h8"/>' },
    { slug: 'personal-loan-apr-explained', title: '貸款 APR 換算', desc: '月平息點樣換算成實際年利率', icon: '<path d="M4 19 19 4"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>' },
    { slug: 'salaries-tax-allowances-deductions-2026-27', title: '薪俸稅估算', desc: '最新免稅額、扣除上限同累進稅率', icon: '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h7"/>' },
  ],
  // 分類區塊：按 CATEGORIES 次序，喺「最新」以外仲有 ≥ categoryBlockMin 篇嘅分類先出（每個 3 篇）；[] = 自動，填 key 陣列 = 指定。
  categoryBlocks: [],
  categoryBlockMin: 3,
  categoryBlockMax: 3, // 最多幾多個分類區塊
  browseTitle: '按省錢題目瀏覽',
};

// 作者（佔位編輯名，可自由修改；slug 會成為 /author/<slug>/ 網址）
export const AUTHORS = {
  'editor': {
    name: '陳理財',
    slug: 'chan-li-chai',
    title: 'MoneHK 理財主筆',
    bio: '陳理財專寫香港日常慳錢、政府津貼同個人理財題目。每篇文章都會返查政府部門、商場及銀行官方網頁，並標明資料核對日期；遇到未公布或者會變動嘅數字，會清楚寫明「以官方最新公布為準」。陳理財唔係持牌財務策劃師或投資顧問，文章只供一般參考，不構成財務、投資或稅務建議。',
  },
};
export const DEFAULT_AUTHOR = 'editor';

// 分類：key = 網址 slug（/category/<key>/），name = 顯示名稱
export const CATEGORIES = {
  parking: { name: '泊車優惠', description: '香港各大商場停車場時租、消費免費泊車門檻、夜泊及日泊攻略。' },
  'credit-card': { name: '信用卡', description: '信用卡回贈、里數、年費同還款知識，教你揀卡唔中伏。' },
  loans: { name: '借貸財務', description: '私人貸款實際年利率（APR）、財務公司與放債人條例、借錢前必睇注意事項。' },
  subsidies: { name: '政府津貼', description: '長者生活津貼、在職家庭津貼等政府津貼資格、金額及申請方法。' },
  property: { name: '置業', description: '印花稅、綠置居、居屋等置業資訊同計數方法。' },
  saving: { name: '生活慳錢', description: '報稅扣稅、日常開支慳錢方法同理財小貼士。' },
  deals: { name: '活動優惠', description: '公眾假期、請假攻略、節日活動同限時優惠。' },
};

// =============================================================
//  Google AdSense
//  ⚠️ publisherId 留空 = 全站唔會載入任何廣告程式碼，所有廣告位都唔會輸出，
//     亦唔會產生 ads.txt。AdSense 批核後，填入 "ca-pub-XXXXXXXXXXXXXXXX"。
//  slots：喺 AdSense 建立「廣告單元」後，把各自嘅 data-ad-slot 數字填入；
//         留空嘅位置會用「自動尺寸」單元但無 slot ID（建議逐個填好）。
// =============================================================
// Google Analytics 4 + Consent Mode v2：只喺 productionHost 上報（本地預覽 / localhost 唔會載入）
export const ANALYTICS = {
  ga4Id: 'G-MFFDM2HB5Z',
  productionHost: 'monehk.github.io',
  // 呢啲地區預設 denied（EEA + 英國 + 瑞士），其他地區預設 granted
  deniedRegions: ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH'],
};

export const ADSENSE = {
  publisherId: '', // 例如 'ca-pub-1234567890123456'（現時刻意留空）
  slots: {
    inArticleTop: '', // 文章引言之後
    inArticleMid: '', // 文章中段（約一半 H2 位置）
    afterContent: '', // 文章完結後
    sidebar: '', // 桌面版側欄
  },
};

export const adsEnabled = () => /^ca-pub-\d{10,20}$/.test(ADSENSE.publisherId.trim());

// =============================================================
//  配色主題（THEME）
//  改 THEME 一個字就換晒全站顏色。所有顏色會變成 CSS 變數（--c-primary、--c-accent…），
//  衍生色（淺色底、文字用嘅深色 accent、accent 按鈕上嘅字色）由 src/lib/theme.mjs
//  按 WCAG AA（4.5:1）自動計算，唔使手動調。
// =============================================================
export const THEMES = {
  'navy-gold':        { label: '1 海軍藍・金',   primary: '#0B1F3A', accent: '#C9A227', bg: '#F5F7FA', text: '#1A2433', muted: '#5B6B80' },
  'forest-champagne': { label: '2 森林綠・香檳', primary: '#0F3D33', accent: '#D4B26A', bg: '#F4F6F3', text: '#17231F', muted: '#5E6E68' },
  'midnight-teal':    { label: '3 午夜藍・青綠', primary: '#0A1A2F', accent: '#14B8A6', bg: '#F3F7F9', text: '#0F1C2B', muted: '#5A6B7D' },
  'burgundy-stone':   { label: '4 酒紅・石色',   primary: '#6B1E2E', accent: '#B8946A', bg: '#F7F4F2', text: '#2A1A1E', muted: '#76666A' },
  'graphite-amber':   { label: '5 石墨・琥珀',   primary: '#1C1F24', accent: '#F59E0B', bg: '#F6F6F4', text: '#16181C', muted: '#6B6F76' },
  // 6：白底＋信任藍＋橙（Harold 2026-12-23 核准嘅顏色角色）：
  //    primary #0B3B60 = 導航／頁頭／表格標題列（配白字）
  //    cta #C2410C = 全站唯一實色白字按鈕（訂閱／立即申請／睇優惠），hover #9A3412、active #7C2D12
  //    deal = 優惠／最低價／優惠碼框：底 #ECFDF5、字 #047857、邊 #A7F3D0
  //    tag  = 限時／折扣標籤：底 #FEF3C7、字 #92400E
  //    accent #F97316 只用作細小非文字裝飾（圖示、底線、進度條），永遠唔放喺文字底
  'trust-blue-orange': { label: '6 信任藍・橙', primary: '#0B3B60', accent: '#F97316', bg: '#FFFFFF', alt: '#F8FAFC', text: '#1E293B', muted: '#5B6B80',
    accentInk: '#C2410C', success: '#10B981', successInk: '#047857',
    cta: '#C2410C', ctaHover: '#9A3412', ctaActive: '#7C2D12',
    dealBg: '#ECFDF5', dealFg: '#047857', dealBorder: '#A7F3D0', tagBg: '#FEF3C7', tagFg: '#92400E' },
};
// 現用主題（Harold 2026-12-23 最終揀 6 trust-blue-orange；之前試過 4 burgundy-stone）。build 時可用環境變數 MONEHK_THEME 臨時覆蓋（只供預覽截圖）。
export const THEME = 'trust-blue-orange';

// =============================================================
//  電郵訂閱（Newsletter）
//  provider 留空 = 全站唔顯示任何訂閱表格（首頁、文章尾、頁尾都唔出），
//  /subscribe/ 頁只顯示「電郵訂閱即將推出」+ RSS，並設 noindex；唔會有壞咗嘅表格。
//  開通方法（揀一個，填好對應欄位）：
//   • buttondown：provider: 'buttondown'，buttondown.username = 你嘅 Buttondown 用戶名
//       → 表格 POST 去 https://buttondown.com/api/emails/embed-subscribe/<username>
//   • mailerlite：provider: 'mailerlite'，mailerlite.action = MailerLite 嵌入表格 HTML 入面
//       <form action="…"> 嘅完整網址（https://assets.mailerlite.com/jsonp/<帳戶ID>/forms/<表格ID>/subscribe）
//   • formspree：provider: 'formspree'，formspree.formId = Formspree 表格 ID（https://formspree.io/f/<formId>）
//  ⚠️ 唔好作一個用戶名／ID；未開帳戶就保持留空。
// =============================================================
export const NEWSLETTER = {
  provider: 'mailerlite', // '' | 'buttondown' | 'mailerlite' | 'formspree'
  buttondown: { username: '' },
  mailerlite: { action: 'https://assets.mailerlite.com/jsonp/2884528/forms/207659602569856178/subscribe' },
  formspree: { formId: '' },
  heading: '每星期一封，慳錢著數同政府收費更新',
  blurb: '泊車優惠、津貼限額、稅務同借貸新規，一有變動就話你知。免費訂閱，隨時一撳取消。',
};

/** 根據 NEWSLETTER 設定，回傳表格設定；未設定好就回傳 null（即唔顯示表格） */
export function newsletterForm() {
  const n = NEWSLETTER;
  const p = (n.provider || '').trim();
  if (p === 'buttondown' && /^[A-Za-z0-9_-]+$/.test(n.buttondown.username.trim()))
    return { provider: p, action: `https://buttondown.com/api/emails/embed-subscribe/${n.buttondown.username.trim()}`, emailName: 'email', hidden: { embed: '1' }, mode: 'no-cors' };
  if (p === 'mailerlite' && /^https:\/\/[^\s"]+$/.test(n.mailerlite.action.trim()))
    return { provider: p, action: n.mailerlite.action.trim(), emailName: 'fields[email]', hidden: { 'ml-submit': '1', anticsrf: 'true' }, mode: 'no-cors' };
  if (p === 'formspree' && /^[A-Za-z0-9]+$/.test(n.formspree.formId.trim()))
    return { provider: p, action: `https://formspree.io/f/${n.formspree.formId.trim()}`, emailName: 'email', hidden: {}, mode: 'cors', honeypotName: '_gotcha' };
  return null;
}
