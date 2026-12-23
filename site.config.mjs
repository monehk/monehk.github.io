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
  contactEmail: 'ociaez@gmail.com',
  contactUrl: 'https://github.com/monehk/monehk.github.io/issues',
  // 每頁文章數（首頁「最新」、分類、標籤、彙整分頁）
  postsPerPage: 9,
  // 預設分享圖（OG image）
  defaultOgImage: '/images/og-default.png',
  // 網站成立年份（版權用）
  foundedYear: 2026,
};

// 作者（佔位編輯名，可自由修改；slug 會成為 /author/<slug>/ 網址）
export const AUTHORS = {
  'editor': {
    name: '陳理財',
    slug: 'editor',
    title: 'MoneHK 編輯',
    bio: 'MoneHK 編輯，專寫香港日常慳錢、政府津貼同個人理財題目。每篇文章都會返查政府部門、商場及銀行官方網頁，並標明資料核對日期；遇到未公布或者會變動嘅數字，會清楚寫明「以官方最新公布為準」。',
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
  provider: '', // '' | 'buttondown' | 'mailerlite' | 'formspree'
  buttondown: { username: '' },
  mailerlite: { action: '' },
  formspree: { formId: '' },
  heading: '每星期一封，香港最新慳錢著數',
  blurb: '泊車優惠、津貼限額、稅務同借貸新規，有變動第一時間話你知。免費訂閱，隨時一撳取消。',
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
