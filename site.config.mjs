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
  contactEmail: '',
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
