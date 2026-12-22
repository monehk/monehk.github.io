/* CLMOW — Cookie 同意（Consent）管理 + GA4 统计加载
   全站共用的一份轻量脚本：首页 / 分类页 / 详情页 / 合规页都加载它。
   1. 把选择存进 localStorage["dh_consent_v1"]（necessary / analytics / ads / ts）；
   2. 暴露 window.__dhConsent（get / has / allows / set / open）与 dh:consent-changed 事件；
   3. 面板用 position: fixed 的底部抽屉，打开前后都不推动页面（零 CLS）；
   4. 默认由页脚「Cookie 设置」打开；只有 <html data-consent-required="1"> 且访客还没做过
      选择、又处在需要同意的地区（EU/EEA/UK/CH）时，才在首访自动弹出；
   5. GA4 由这里按同意状态唯一加载，页面别处不再判断：没做过选择的访客，同意地区以外默认
      加载；同意地区内只有点了「统计」或「全部接受」才加载；做过选择的访客一律按选择办。
      外链点击 outbound_click 与分类胶囊 category_nav_click 也在这里上报，失败静默。
   6. 调试免统计（noga）：?noga=1 当天有效（存当天日期，过午夜自动失效）、并清掉地址栏参数，
      不再加载 GA（见下方 NOGA），?noga=0 解除。
   文案在脚本里中英成对维护，构建时页面只带 data-lang，不额外增加 HTML 体积。 */
(function () {
  "use strict";

  var KEY = "dh_consent_v1";
  var GA_ID = "G-QJ0YZR8S9P";   /* CLMOW 的 GA4 网页数据流衡量 ID（公开前端配置） */
  var root = document.documentElement;
  var LANG = root.getAttribute("data-lang") === "en" ? "en" : "zh";
  var REQUIRED = root.getAttribute("data-consent-required") === "1";
  var PRIVACY_HREF = (LANG === "en" ? "/en" : "") + "/privacy/";

  /* ------------------------------------------------------------ 调试免统计（noga） */
  /* URL 带 ?noga=1 写入 localStorage.noga=<当天日期>，?noga=0 清除（解除口）；只有
     「存值 == 今天」时这份脚本完全不碰 GA：不加载 gtag.js（因此不会有 config 与
     /g/collect）、不把任何同意项 update 成 granted，dataLayer 里只剩 <head> 已入队的
     default=denied。过了午夜自动失效（2026-12-12 站长「noga值改成每天的日历」）。
     <head> 的内联脚本（build_site.py 的 adsense_head）已先做过同样的事并留下
     window.__dhNoGA；404 这类没有内联脚本的页面靠这里自己读 location.search。
     AdSense 广告加载不在这个开关的范围，照旧走它自己的 loader。 */
  var NOGA = false;
  var nogaParam = "";
  try { nogaParam = (/[?&]noga=([01])(?:&|$)/.exec(location.search) || [])[1] || ""; } catch (err) {}
  /* 当天日期（浏览器本地时区，YYYY-MM-DD）：有参数时存的是日历而不是永久 "1"，
     分享出去的链接第二天对谁都不生效；旧版留下的 "1" 不等于今天，这里顺手清掉。 */
  var nogaToday = "";
  var d = new Date();
  nogaToday = d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
  try {
    if (nogaParam === "1") localStorage.setItem("noga", nogaToday);
    else if (nogaParam === "0") localStorage.removeItem("noga");
    var nogaStamp = localStorage.getItem("noga");
    if (nogaStamp && nogaStamp !== nogaToday) localStorage.removeItem("noga");
    NOGA = nogaParam === "1" || nogaStamp === nogaToday || window.__dhNoGA === 1;
  } catch (err) {
    /* 存不了（隐私模式）：?noga=1 这次照样生效，只是不跨页面保留 */
    NOGA = nogaParam === "1" || window.__dhNoGA === 1;
  }
  /* 写入后把地址栏上的 noga 参数清掉（2026-12-12）：自己用 ?noga=1 照旧生效，但复制 /
     分享出去的链接不带参数（旧版谁点了谁整站永久无广告）。其余参数原样保留。 */
  if (nogaParam) {
    try {
      var nogaUrl = new URL(location.href);
      nogaUrl.searchParams.delete("noga");
      history.replaceState(null, "", nogaUrl.pathname + nogaUrl.search + nogaUrl.hash);
    } catch (err) {}
  }

  var T = {
    zh: {
      title: "Cookie 设置",
      lead: "本站使用必要的本地存储，以及 Google Analytics 4 统计与 Google AdSense 广告。欧洲经济区、英国与瑞士默认关闭，其他地区默认开启；你可以随时在这里改。",
      necessary: "必要",
      necessaryDesc: "投稿冷却与这份同意记录，关掉站点就无法正常工作。",
      always: "始终开启",
      analytics: "统计",
      analyticsDesc: "Google Analytics 4 的匿名访问量与页面偏好，用来知道哪些活动有人看。",
      ads: "广告",
      adsDesc: "Google AdSense 广告。欧洲经济区、英国与瑞士默认关闭个性化，其他地区默认开启；关闭后只投放非个性化广告。",
      essential: "仅必要",
      save: "保存选择",
      all: "全部接受",
      close: "关闭",
      policy: "隐私政策"
    },
    en: {
      title: "Cookie Settings",
      lead: "This site uses necessary local storage plus Google Analytics 4 and Google AdSense. Both are off by default in the EEA, UK and Switzerland and on by default elsewhere; change that here at any time.",
      necessary: "Necessary",
      necessaryDesc: "Submit cooldown and this consent record. The site cannot work without them.",
      always: "Always on",
      analytics: "Analytics",
      analyticsDesc: "Anonymous traffic and page preferences from Google Analytics 4, to see which offers get read.",
      ads: "Ads",
      adsDesc: "Google AdSense ads. Personalised ads are off by default in the EEA, UK and Switzerland and on elsewhere; with it off only non-personalised ads are shown.",
      essential: "Essential only",
      save: "Save choices",
      all: "Accept all",
      close: "Close",
      policy: "Privacy policy"
    }
  };
  var t = T[LANG];

  /* ------------------------------------------------------------ 读写同意状态 */
  /* 只接受布尔值：localStorage 里的值可能被手动改过，脏数据一律当作「没选过」。 */
  function read() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return null;
      var v = JSON.parse(raw);
      if (!v || typeof v !== "object") return null;
      return {
        necessary: true,
        analytics: v.analytics === true,
        ads: v.ads === true,
        ts: typeof v.ts === "string" ? v.ts : ""
      };
    } catch (err) { return null; }
  }

  var state = read();

  function snapshot() {
    return state
      ? { necessary: true, analytics: state.analytics, ads: state.ads, ts: state.ts }
      : null;
  }

  function emit() {
    var detail = snapshot();
    try {
      document.dispatchEvent(new CustomEvent("dh:consent-changed", { detail: detail }));
    } catch (err) { /* 极老的浏览器没有 CustomEvent：不影响存储与后续读取 */ }
  }

  function persist(next) {
    state = {
      necessary: true,
      analytics: !!(next && next.analytics),
      ads: !!(next && next.ads),
      ts: new Date().toISOString()
    };
    try { localStorage.setItem(KEY, JSON.stringify(state)); }
    catch (err) { /* 隐私模式存不了：本次会话仍按内存里的选择生效 */ }
    emit();
    syncAnalytics();
    syncConsent();
    return snapshot();
  }

  window.__dhConsent = {
    get: snapshot,
    has: function () { return !!state; },
    allows: function (kind) { return !!(state && state[kind] === true); },
    set: function (next) { return persist(next); },
    open: function () { openPanel(); }
  };

  /* ------------------------------------------------------------ GA4 统计 */
  /* 谁的访问算「需要同意」，与首访弹面板用的是同一个判断：按浏览器时区粗判 EU/EEA/UK/CH。 */
  function inConsentRegion() {
    try {
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
      /* Europe/* 之外还属于 EU/EEA 的时区：葡萄牙亚速尔 / 马德拉、西班牙加那利 / 休达、
         塞浦路斯、法国海外省（瓜德罗普、马提尼克、法属圭亚那、留尼汪、马约特）与法属圣马丁
         （America/Marigot；荷属 Lower_Princes 与圣巴泰勒米不在欧盟内，不列入）。 */
      return /^Europe\//.test(tz) ||
        /^Atlantic\/(Canary|Madeira|Azores|Reykjavik|Faroe)$/.test(tz) ||
        /^(Asia\/(Nicosia|Famagusta)|Africa\/Ceuta|America\/(Guadeloupe|Martinique|Cayenne|Marigot)|Indian\/(Reunion|Mayotte))$/.test(tz);
    } catch (err) { return false; }
  }

  /* 做过选择就按选择；没做过选择时，同意地区以外默认统计（与 Cloudflare 自带统计同口径），
     同意地区内不加载，等访客在面板上明确同意。 */
  function analyticsAllowed() {
    if (state) return state.analytics === true;
    return !inConsentRegion();
  }

  var gaLoaded = false;
  var consentDefaulted = false;

  /* Consent Mode v2：默认值的地区三层在页面 <head> 里已经入队（必须早于 config）；这里只是
     没有 <head> 内联（404 等）时的兜底，全 denied，之后 syncConsent 再按存量选择 update。
     gtag.js 是异步注入的，dataLayer 里的顺序就是生效顺序。 */
  function ensureGtag() {
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    if (!consentDefaulted) {
      consentDefaulted = true;
      // 页面 <head> 已经内联过 default（AdSense loader 之前）就不再重复入队
      if (window.__dhConsentDefault) return;
      window.gtag("consent", "default", {
        ad_storage: "denied",
        ad_user_data: "denied",
        ad_personalization: "denied",
        analytics_storage: "denied",
        /* 等最多 500ms 让本脚本按已存的选择发 update：广告请求不会抢在 update 之前发出 */
        wait_for_update: 500
      });
    }
  }

  /* 当前该给 Google 的同意状态：统计按既有口径（同意地区要明确同意，其他地区没选过
     也允许统计）；广告只有面板里打开过才 granted。 */
  function consentState() {
    var ads = !!(state && state.ads === true);
    return {
      ad_storage: ads ? "granted" : "denied",
      ad_user_data: ads ? "granted" : "denied",
      ad_personalization: ads ? "granted" : "denied",
      analytics_storage: analyticsAllowed() ? "granted" : "denied"
    };
  }

  function syncConsent() {
    if (NOGA) return;   /* 调试免统计：连 update 都不发，广告也维持 head 里的地区默认值 */
    /* 2026-12-09 同意默认值按地区分三层（build_site.py 的 adsense_head）：没做过选择的访客
       不能在这里发 update，否则 consentState() 的「广告/统计都 denied」会当场把 head 里
       下好的地区默认值覆盖掉，欧洲以外的人每页都拿非个性化。只在访客自己选过时 update。 */
    if (!state) return;
    if (!window.gtag) return;
    window.gtag("consent", "update", consentState());
  }

  /* 只加载一次：gtag.js 异步引入，gtag() 在脚本到位前的调用会进 dataLayer 排队。 */
  function loadGA() {
    if (NOGA) return;   /* 调试免统计：不加载 gtag.js，自然没有 config 与 collect */
    if (gaLoaded) return;
    ensureGtag();
    gaLoaded = true;
    // 先按当前选择 update，再 config：Consent Mode v2 要求 default 在 config 前
    syncConsent();
    window.gtag("js", new Date());
    window.gtag("config", GA_ID, { send_page_view: true });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    (document.head || document.documentElement).appendChild(s);
  }

  /* 撤回同意：已加载的 gtag 立即停用 Cookie 存储，并清掉 GA 的两个 Cookie；
     下次刷新页面干脆不再加载（页面每次进来都先走 analyticsAllowed）。 */
  function unloadGA() {
    if (!gaLoaded || !window.gtag) return;
    window.gtag("consent", "update", {
      analytics_storage: "denied", ad_storage: "denied",
      ad_user_data: "denied", ad_personalization: "denied"
    });
    var names = ["_ga", "_ga_" + GA_ID.replace(/^G-/, "")];
    var host = location.hostname;
    var domains = ["", "; domain=" + host, "; domain=." + host];
    for (var i = 0; i < names.length; i++) {
      for (var j = 0; j < domains.length; j++) {
        document.cookie = names[i] + "=; Max-Age=0; path=/" + domains[j];
      }
    }
  }

  function syncAnalytics() {
    if (analyticsAllowed()) loadGA();
    else unloadGA();
  }

  /* ------------------------------------------------------------ 轻量事件埋点 */
  /* 只在 GA 已加载时上报：不阻塞跳转（捕获阶段先记账，浏览器随后照常打开链接），
     网络失败也静默——埋点永远不能影响读站与出门。 */
  function track(name, params) {
    if (!gaLoaded || !window.gtag) return;
    try { window.gtag("event", name, params); } catch (err) {}
  }

  document.addEventListener("click", function (ev) {
    var el = ev.target;
    if (!el || !el.closest) return;
    var a = el.closest("a[href]");
    if (!a) return;
    var href = a.getAttribute("href") || "";
    /* 专题胶囊 / 分类导航：站内 /category/<slug>/ 与 /en/category/<slug>/ */
    var m = /^\/(?:en\/)?category\/([a-z0-9-]+)\//.exec(href);
    if (m) {
      track("category_nav_click", { category: m[1], link_url: href.slice(0, 120) });
      return;
    }
    /* 官方 / 原帖外链：只在真的出站（跨域 http(s)）时上报 */
    if (!/^https?:\/\//i.test(href)) return;
    var host = "";
    try { host = new URL(href, location.href).hostname; } catch (err) { return; }
    if (host === location.hostname) return;
    var card = a.closest("[data-key]");
    var params = {
      link_url: href.slice(0, 300),
      link_domain: host,
      link_type: a.classList.contains("ghost") ? "source" : "official"
    };
    if (card) {
      params.deal_id = card.getAttribute("data-key") || "";
      params.category = card.getAttribute("data-cat") || "";
    }
    track("outbound_click", params);
  }, true);

  /* ------------------------------------------------------------ 面板 */
  var panel = null;
  var lastFocus = null;
  var checkAnalytics = null;
  var checkAds = null;

  function build() {
    panel = document.createElement("div");
    panel.className = "consent";
    panel.id = "dh-consent";
    panel.setAttribute("aria-hidden", "true");
    panel.innerHTML =
      '<div class="consent-scrim" data-consent-close></div>' +
      '<section class="consent-card" role="dialog" aria-modal="true" aria-labelledby="dh-consent-title">' +
        '<div class="consent-head">' +
          '<h2 class="consent-title" id="dh-consent-title">' + t.title + '</h2>' +
          '<button class="consent-x" type="button" data-consent-close aria-label="' + t.close + '">' +
            '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5.2 5.2 14.8 14.8M14.8 5.2 5.2 14.8"/></svg>' +
          '</button>' +
        '</div>' +
        '<p class="consent-lead">' + t.lead + '</p>' +
        '<ul class="consent-list">' +
          '<li class="consent-row is-fixed">' +
            '<div class="consent-copy"><b>' + t.necessary + '</b><small>' + t.necessaryDesc + '</small></div>' +
            '<span class="consent-always">' + t.always + '</span>' +
          '</li>' +
          '<li class="consent-row">' +
            '<div class="consent-copy"><b>' + t.analytics + '</b><small>' + t.analyticsDesc + '</small></div>' +
            '<label class="consent-sw"><input type="checkbox" data-consent-cat="analytics" aria-label="' + t.analytics + '">' +
              '<span class="consent-track" aria-hidden="true"><i></i></span></label>' +
          '</li>' +
          '<li class="consent-row">' +
            '<div class="consent-copy"><b>' + t.ads + '</b><small>' + t.adsDesc + '</small></div>' +
            '<label class="consent-sw"><input type="checkbox" data-consent-cat="ads" aria-label="' + t.ads + '">' +
              '<span class="consent-track" aria-hidden="true"><i></i></span></label>' +
          '</li>' +
        '</ul>' +
        '<div class="consent-actions">' +
          '<button class="consent-btn" type="button" data-consent-essential>' + t.essential + '</button>' +
          '<button class="consent-btn" type="button" data-consent-save>' + t.save + '</button>' +
          '<button class="consent-btn mint" type="button" data-consent-all>' + t.all + '</button>' +
        '</div>' +
        '<p class="consent-foot"><a href="' + PRIVACY_HREF + '">' + t.policy + '</a></p>' +
      '</section>';
    document.body.appendChild(panel);

    checkAnalytics = panel.querySelector('[data-consent-cat="analytics"]');
    checkAds = panel.querySelector('[data-consent-cat="ads"]');

    panel.addEventListener("click", function (ev) {
      var el = ev.target;
      if (el && el.closest && el.closest("[data-consent-close]")) { closePanel(); return; }
      if (el && el.closest && el.closest("[data-consent-essential]")) {
        persist({ analytics: false, ads: false });
        closePanel();
        return;
      }
      if (el && el.closest && el.closest("[data-consent-save]")) {
        persist({ analytics: !!(checkAnalytics && checkAnalytics.checked),
                  ads: !!(checkAds && checkAds.checked) });
        closePanel();
        return;
      }
      if (el && el.closest && el.closest("[data-consent-all]")) {
        persist({ analytics: true, ads: true });
        closePanel();
      }
    });

    document.addEventListener("keydown", function (ev) {
      if (!panel || !panel.classList.contains("is-open")) return;
      if (ev.key === "Escape" || ev.keyCode === 27) { ev.preventDefault(); closePanel(); return; }
      /* Tab 只在面板内循环：aria-modal 的对话框不能让焦点跑到背后的页面上 */
      if (ev.key === "Tab" || ev.keyCode === 9) {
        var items = panel.querySelectorAll("button, a[href], input:not([type=hidden])");
        if (!items.length) return;
        var first = items[0];
        var last = items[items.length - 1];
        if (ev.shiftKey && document.activeElement === first) { ev.preventDefault(); last.focus(); }
        else if (!ev.shiftKey && document.activeElement === last) { ev.preventDefault(); first.focus(); }
      }
    });
  }

  function syncChecks() {
    if (checkAnalytics) checkAnalytics.checked = !!(state && state.analytics);
    if (checkAds) checkAds.checked = !!(state && state.ads);
  }

  function openPanel() {
    if (!panel) build();
    if (!panel) return;
    syncChecks();
    lastFocus = document.activeElement;
    panel.classList.add("is-open");
    panel.setAttribute("aria-hidden", "false");
    var first = panel.querySelector("[data-consent-essential]");
    if (first) { try { first.focus({ preventScroll: true }); } catch (err) { first.focus(); } }
  }

  function closePanel() {
    if (!panel) return;
    panel.classList.remove("is-open");
    panel.setAttribute("aria-hidden", "true");
    if (lastFocus && lastFocus.focus) {
      try { lastFocus.focus({ preventScroll: true }); } catch (err) {}
    }
  }

  /* 页脚「Cookie 设置」：事件委托，任何页面（首页 / 分类 / 详情 / 合规页）都生效。 */
  document.addEventListener("click", function (ev) {
    var el = ev.target;
    if (el && el.closest && el.closest("[data-consent-open]")) {
      ev.preventDefault();
      openPanel();
    }
  });

  /* ------------------------------------------------------------ 启动 */
  /* Consent Mode v2：head 已按地区下好默认值（欧洲三地 + fail-closed 名单 denied，其余 granted），
     这里只在访客有存量选择时按选择 update（syncConsent 内部就拦了没选择的）；再按同意状态
     决定这一次要不要加载 GA（同意地区又没做过选择的先不加载，首访面板会来问）。 */
  ensureGtag();
  /* 启动时按已存的选择同步一次（2026-12-07 #10）：以前只有「统计开」的访客走 loadGA()
     才发 update，「广告开 + 统计关」的老访客每页都拿不到 ad_storage=granted，广告一直是 denied。
     2026-12-09：syncConsent 内部只在有存量选择时才发，没选择的访客维持 head 的地区默认值。 */
  syncConsent();
  syncAnalytics();

  /* 首访自动弹出：只有构建时把 CONSENT_REQUIRED 改成 "1"（真的接了统计 / 广告）才会走到这里；
     已做过选择的访客永不重复弹。按浏览器时区粗略判断 EU/EEA/UK/CH，其他地方先不打扰。 */
  if (REQUIRED && !state && inConsentRegion()) {
    var start = function () { openPanel(); };
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", start);
    } else {
      start();
    }
  }
})();
