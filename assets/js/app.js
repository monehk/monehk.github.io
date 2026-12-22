/* CLMOW — interaction layer
   1. 单开手风琴（手机端整卡可点）              2. 搜索 / 筛选 / 排序（索引按需 fetch，不占首屏）
   3. 分类内整页切换（手机 5 张/页 · 桌面 8 张/页，按钮 / 左右滑翻页） 4. 热榜板 tab（桌面双板 / 手机单板）
   5. 右侧竖版滑轨高亮（桌面 + 手机）            6. 图标兜底
   7. 跳转卡落到分类详情（自动翻到所在页）       8. 筛选状态同步到 URL
   静态卡片已在 HTML 里，脚本只做增强，禁用 JS 也能正常阅读。 */
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  var PAGE_SIZE = 5;            // 手机端分类卡一页 5 条
  var PAGE_SIZE_LG = 8;         // 桌面端双列网格一页 8 条
  var TODAY_WINDOW_DAYS = 2;    // 与 scripts/common.py 的 TODAY_WINDOW_DAYS 保持一致
  var mqMobile = window.matchMedia("(max-width: 768px)");
  /* 系统开了「减少动态效果」就不滚动动画：滚动仍到位，只是不滑。 */
  var mqReduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  function scrollBehavior() { return mqReduce.matches ? "auto" : "smooth"; }

  /* ------------------------------------------------------------ favicons */
  /* 图标已在构建时缓存到 assets/fav/，加载失败就退回首字母块，不再请求第三方。 */
  window.__favFallback = function (img) {
    img.style.display = "none";
    var fb = img.nextElementSibling;
    if (fb && fb.classList.contains("fav-fallback")) fb.style.display = "grid";
  };

  $$(".fav").forEach(function (img) {
    if (img.complete && img.naturalWidth === 0) window.__favFallback(img);
  });

  /* ------------------------------------------------------------ Cookie 同意 */
  /* 面板、localStorage 与 window.__dhConsent 都在 /assets/js/consent.js（全站共用，含
     详情 / 分类 / 合规页）。首页这份交互脚本只在同意变化后通知按需加载的模块：
     以后接 GA4 / AdSense 时实现 window.__dhOnConsent = function (state) {…} 即可，
     不用在页面其它地方再判断一次。 */
  document.addEventListener("dh:consent-changed", function (ev) {
    if (typeof window.__dhOnConsent === "function") window.__dhOnConsent(ev.detail);
  });

  /* ------------------------------------------------------- 语言（中文 / English）*/
  /* 页面是单语的：/ 只有中文、/en/ 只有英文，DOM 里没有成对的中英节点。
     LANG 只用于 JS 自己生成的少量文案（aria-label、提交表单的 lang 字段）；
     切换语言是整页跳转（/ ↔ /en/），保留 #hash 与 ?q= 等参数。 */
  var IS_EN_PAGE = /^\/en(\/|$)/.test(location.pathname);
  var LANG = document.documentElement.getAttribute("data-lang") === "en" ? "en" : "zh";

  /* 另一语言版本的地址：同一套查询参数（去掉 lang）+ 当前 hash */
  function otherLangHref() {
    var params = new URLSearchParams(location.search);
    params.delete("lang");
    var qs = params.toString();
    return (IS_EN_PAGE ? "/" : "/en/") + (qs ? "?" + qs : "") + (location.hash || "");
  }

  /* ------------------------------------------------------- 搜索索引（按需加载）*/
  /* 首页只内联每类前 24 条（Hark 第七轮定稿的瘦身口径，2026-12-02 由 25 收成 24，
     桌面 8 条/页正好 3 满页），所以搜索要能搜全库。
     索引不再塞进 HTML：构建期写成 /data/search-index.<lang>.json，地址（带内容哈希）挂在
     #search-modal 的 data-search-index 上。首屏一个字节都不请求，点开搜索弹窗（或按
     Ctrl/⌘+K、/）才 fetch 一次，之后常驻内存；并发也只发一个请求。
     索引内容四部分：h 检索词 · c 分类词表（按分类只存一次）· t 标题（只给未内联的在效条目）·
     p 未内联条目：搜到时补一行轻量卡，点进它的 /d/<id>/ 独立页。
     内联卡片的标题直接从 DOM 的 h3 上取，不在索引里再存一份。
     索引结构：{t,h,c,p}；旧格式（{id: 文本} 或 {zh:…, en:…}）也还能读。 */
  var SEARCH = {};
  var TITLES = {};
  var POOL = {};
  var CATQ = {};
  var RAW_HAY = {};
  var OLD_FLAT = null;
  var INDEX_READY = false;    /* 索引已到手，SEARCH 已拼好 */
  var INDEX_PROMISE = null;   /* 加载中的那次请求（并发去重） */
  var INDEX_FAILED = false;   /* 上一次没拿到：不是永久锁死，打开 / 输入搜索时会再试 */
  var INDEX_TRY_AT = 0;       /* 上次发起请求的时刻（两次重试之间留间隔，别连发） */
  var INDEX_RETRY_MS = 15000; /* 失败后至少隔 15 秒才再打一次（断网时别连发） */
  var idxFailEl = document.getElementById("idx-fail");

  /* 索引拿不到时在搜索弹窗里亮一行轻提示 + 「重试」：
     现在只是退回 DOM 搜索（只能搜到首页内联的卡片），不说明的话用户会以为「搜不到就是没有」。 */
  function showIndexFail(on) {
    if (idxFailEl) idxFailEl.hidden = !on;
  }

  function indexUrl() {
    var host = $("#search-modal") || document.body;
    return (host && host.getAttribute("data-search-index")) || "";
  }

  /* 把索引 JSON 摊到各张表里，再拼检索串、按分类分好未内联条目 */
  function applyIndex(rawIndex) {
    if (!rawIndex) return;
    var legacy = rawIndex.zh || rawIndex.en ? (rawIndex[LANG] || rawIndex.zh || {}) : null;
    if (rawIndex.h) {
      CATQ = rawIndex.c || {};
      RAW_HAY = rawIndex.h;
      TITLES = rawIndex.t || {};
      POOL = rawIndex.p || {};
      // 旧版带 k（条目分类）的索引：这里只记下来，下面拼检索串时补进去
      var kMap = rawIndex.k || {};
      Object.keys(kMap).forEach(function (id) {
        if (RAW_HAY[id] !== undefined) RAW_HAY[id] += " " + (CATQ[kMap[id]] || "");
      });
    } else if (legacy) {
      OLD_FLAT = legacy;
    } else {
      OLD_FLAT = rawIndex;
    }
    indexPoolByCat();
    buildSearch();
  }

  /* 索引加载失败（断网 / 404）时的兜底：拿卡片 DOM 里现成的文字当检索串，
     至少内联的条目还能搜，不会一点就「0 条」。 */
  function fallbackSearchFromDOM() {
    SEARCH = {};
    modules.forEach(function (m) {
      m.items.forEach(function (card) {
        var key = card.dataset.key;
        if (!key) return;
        SEARCH[key] = (card.textContent || "").replace(/\s+/g, " ").trim().toLowerCase();
      });
    });
  }

  /* force = 用户明确要求再来一次（点开搜索 / 再敲关键词 / 点「重试」）。
     自动路径（render 里那次）不带 force：失败后不会每帧重发请求。 */
  function loadIndex(force) {
    if (INDEX_READY || INDEX_PROMISE) return INDEX_PROMISE;
    var now = Date.now();
    if (INDEX_FAILED && !force && now - INDEX_TRY_AT < INDEX_RETRY_MS) return null;
    var url = indexUrl();
    if (!url || !window.fetch) {
      INDEX_FAILED = true;
      INDEX_TRY_AT = now;
      fallbackSearchFromDOM();
      showIndexFail(true);
      if (isFiltering()) render();
      return null;
    }
    INDEX_FAILED = false;
    INDEX_TRY_AT = now;
    INDEX_PROMISE = fetch(url, { credentials: "same-origin" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (data) {
        applyIndex(data);
        INDEX_READY = true;
        INDEX_PROMISE = null;
        showIndexFail(false);
        /* 用户已经等在那里打关键词 / 点筛选了：数据一到就把搜索 + 筛选一起画出来 */
        if (isFiltering()) render();
      })
      .catch(function () {
        INDEX_FAILED = true;
        INDEX_PROMISE = null;
        fallbackSearchFromDOM();
        showIndexFail(true);
        if (isFiltering()) render();
      });
    return INDEX_PROMISE;
  }

  /* 明确的重试入口：打开弹窗、用户重新输入、点「重试」都走这里。
     15 秒内的重复动作合并成一次请求（断网时打开 / 关闭弹窗不会连发）。 */
  function retryIndex() {
    if (INDEX_READY || INDEX_PROMISE) return;
    if (!INDEX_FAILED) { loadIndex(); return; }
    if (Date.now() - INDEX_TRY_AT < INDEX_RETRY_MS) return;
    loadIndex(true);
  }

  /* 索引还在路上、而这次筛选非它不可（关键词要检索串，分类 / 门槛 / 时间要靠 p 里未内联的条目补行）：
     先别按空索引筛，否则整页会闪一下「一条都没有」。等索引到手 loadIndex 会自己 re-render 一次。
     排序只用卡片自带的 data-*，不等索引。 */
  function indexPending() {
    return isFiltering() && !INDEX_READY && !INDEX_FAILED;
  }

  /* 拼检索串：标题（未内联的来自索引，内联的取自卡片 h3）+ 其余检索词 + 分类词表。
     在 modules 建好后跑一次（内联卡片的 h3 那时已经在 DOM 里）。 */
  function buildSearch() {
    SEARCH = {};
    if (OLD_FLAT) {
      Object.keys(OLD_FLAT).forEach(function (id) { SEARCH[id] = String(OLD_FLAT[id]).toLowerCase(); });
      return;
    }
    function add(id, title, cat) {
      if (!id) return;
      SEARCH[id] = ((title || "") + " " + (SEARCH[id] || "") + " " + (CATQ[cat] || ""))
        .replace(/\s+/g, " ")
        .trim()
        .toLowerCase();
    }
    Object.keys(RAW_HAY).forEach(function (id) { SEARCH[id] = RAW_HAY[id]; });
    Object.keys(POOL).forEach(function (id) { add(id, TITLES[id] || "", POOL[id][0]); });
    modules.forEach(function (m) {
      m.items.forEach(function (card) {
        var h3 = card.querySelector("h3");
        add(card.dataset.key, h3 ? h3.textContent : "", card.dataset.cat);
      });
    });
  }

  /* 未内联条目按分类分好：搜索 / 筛选时直接往对应分区的轨道里补结果行
     （索引到手后才调用，所以这段从 applyIndex 里走） */
  var POOL_BY_CAT = {};
  /* 已归档条目单独一组：平时不进首页，只有过滤态才补进 #archive，
     按截止日倒序（与归档区、/archive/ 页的顺序一致）。 */
  var ARCHIVE_POOL = [];
  function indexPoolByCat() {
    POOL_BY_CAT = {};
    ARCHIVE_POOL = [];
    Object.keys(POOL).forEach(function (id) {
      var row = POOL[id];
      if (row[12]) { ARCHIVE_POOL.push(id); return; }
      var cat = row[0];
      (POOL_BY_CAT[cat] = POOL_BY_CAT[cat] || []).push(id);
    });
    ARCHIVE_POOL.sort(function (a, b) {
      return String(POOL[b][4] || "").localeCompare(String(POOL[a][4] || ""));
    });
  }
  var DETAIL_BASE = /^\/en(\/|$)/.test(location.pathname) ? "/en/d/" : "/d/";
  var HITS = {};

  /* 一条「首页没内联」的搜索结果行：图标 + 标题 + 价值 / 门槛 / 截止，点进独立详情页。
     字段顺序见 build_site.py 的 search_p：[cat, cost, verified, added_at, end,
     value_exp, fav, monogram, value_text, deadline, score, added_ts, ended, cost_slug]。
     最后三个是「综合推荐 / 最新」排序用的数字（S 分、入库毫秒时间戳）
     与已结束标记（1 = 已归档，行上加虚线框，截止文字本来就是「已结束」）。 */
  function hitEl(id) {
    var d = POOL[id];
    if (!d) return null;
    if (HITS[id]) return HITS[id];
    var a = document.createElement("a");
    a.className = "hit" + (d[12] ? " is-ended" : "");
    a.href = DETAIL_BASE + encodeURIComponent(id) + "/";
    a.dataset.key = id;
    a.dataset.cat = d[0];
    a.dataset.cost = d[13] || d[1];
    a.dataset.verified = d[2];
    a.dataset.addedAt = d[3];
    a.dataset.added = String(d[3] || "").slice(0, 10);
    a.dataset.end = d[4];
    a.dataset.valExp = d[5];
    a.dataset.score = d[10] || 0;
    a.dataset.addedTs = d[11] || 0;
    if (d[6]) {
      var img = document.createElement("img");
      img.className = "fav";
      img.src = "/assets/fav/" + d[6] + ".webp";
      img.width = 22;
      img.height = 22;
      img.alt = "";
      img.loading = "lazy";
      img.decoding = "async";
      img.onerror = function () { if (window.__favFallback) window.__favFallback(img); };
      a.appendChild(img);
      var fb = document.createElement("span");
      fb.className = "fav-fallback";
      fb.style.display = "none";
      fb.setAttribute("aria-hidden", "true");
      fb.textContent = d[7] || "?";
      a.appendChild(fb);
    } else {
      var letter = document.createElement("span");
      letter.className = "fav-fallback";
      letter.style.display = "grid";
      letter.setAttribute("aria-hidden", "true");
      letter.textContent = d[7] || "?";
      a.appendChild(letter);
    }
    var main = document.createElement("span");
    main.className = "hit-main";
    var title = document.createElement("span");
    title.className = "hit-t";
    title.textContent = TITLES[id] || id;
    var meta = document.createElement("span");
    meta.className = "hit-m";
    meta.textContent = [d[8], d[1], d[9]].filter(Boolean).join(" · ");
    main.appendChild(title);
    main.appendChild(meta);
    var go = document.createElement("span");
    go.className = "hit-go";
    go.setAttribute("aria-hidden", "true");
    go.textContent = "\u2197";
    a.appendChild(main);
    a.appendChild(go);
    HITS[id] = a;
    return a;
  }

  /* 有没有在搜索 / 筛：只有这种时候才把未内联的条目补成结果行，
     平时首页就是每类那 24 条，不为全库铺 DOM。 */
  function isFiltering() {
    return !!(state.q || state.time !== "all" || state.cat !== "all"
              || state.cost !== "all" || state.verify !== "all");
  }

  /* ------------------------------------------------------------- modules */
  var modules = $$(".module").map(function (sec) {
    return {
      el: sec,
      anchor: sec.id,
      isJump: sec.dataset.kind === "jump",
      track: $("[data-track]", sec),
      bar: $("[data-bar]", sec),
      label: $("[data-label]", sec),
      countEl: $("[data-count]", sec),
      empty: $(".module-empty", sec),
      more: $("[data-more]", sec),
      per: parseInt(sec.dataset.per, 10) || PAGE_SIZE,
      perLg: parseInt(sec.dataset.perLg, 10) || PAGE_SIZE_LG,
      items: $$(sec.dataset.kind === "jump" ? ".jump" : ".card:not(.is-sp)", sec),
      /* 首页广告卡（CMS「首页广告卡」）：不进 items（不搜、不计数、不排序），默认视图按 data-sp-pos 插回 */
      ads: $$(".card.is-sp", sec),
      seeAll: $$(".see-all", sec),
      total: 0
    };
  });

  /* 记下每张卡在 build_site.py 里的顺序 = score_deal 的顺序（AI 综合打分 + KYC 沉底 +
     多样性护栏）。切回「综合推荐」时按这个索引还原，绝不拿 valExp 重排。 */
  modules.forEach(function (m) {
    m.items.forEach(function (el, idx) { el.dataset.buildIdx = String(idx); });
    /* 反查：从 <section> 回到 module 对象（IntersectionObserver / 交互里要排它） */
    m.el.__mod = m;
  });

  /* 检索串不在这里拼了：索引是按需加载的，到手时 applyIndex 会自己调 buildSearch
     （内联卡片的标题那时从卡上的 h3 取，不占索引体积）。 */

  /* 板子 tab 上的条数、顶部「匹配 N 条」都是静态节点：初始化时查一次表，
     以后 render 直接改文字，不要再对整个 1.9 MB 文档做 querySelectorAll。 */
  var TABCOUNT = {};
  $$("[data-tabcount]").forEach(function (el) {
    var k = el.getAttribute("data-tabcount");
    (TABCOUNT[k] = TABCOUNT[k] || []).push(el);
  });
  var RESULT_ELS = $$("[data-result]");
  /* 页头「进行中 N」是全站在架库存（构建时按 deals 状态统计，与归档数同一口径）。
     搜索面板未筛选时「匹配 N 条」要报这个数：只数首页内联的百来张卡，
     用户会把「匹配 156 条」当成全站库存（实际 620+ 条）。 */
  var LIVE_TOTAL = (function () {
    var el = $(".stats-pill.mint b");
    var n = el ? parseInt(el.textContent, 10) : 0;
    return n > 0 ? n : 0;
  })();

  /* --------------------------------------------------------------- state */
  /* 默认排序 = "rank"：建时的综合序（score_deal 的 S 分 + order_category_deals 的多样性护栏），
     首屏卡片就是 DOM 里那一个顺序，不再按 data-val-exp 重排（2026-12-07 #15）。
     「价值 / 最新 / 截止」仍是可选项，选了照旧排序；改回综合点第一个 chip。 */
  var state = { q: "", time: "all", cat: "all", cost: "all", verify: "all", sort: "rank" };

  /* 「今天」必须按北京时间算：数据里的 added / end 都是北京时间日期，
     英文版主要受众在美国，用浏览器本地零点会把 24h / 48h 筛差一天。
     构建时把北京日期写进 <html data-today>，这里只做解析；拿不到才退回本地日期。 */
  var TODAY = (function () {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(document.documentElement.getAttribute("data-today") || "");
    var d = m ? new Date(+m[1], +m[2] - 1, +m[3]) : new Date();
    d.setHours(0, 0, 0, 0);
    return d;
  })();
  var DAY = 86400000;

  function cardDate(card, key) {
    var v = card.dataset[key];
    if (!v) return null;
    var d = new Date(v + "T00:00:00");
    return isNaN(d.getTime()) ? null : d;
  }

  function matches(card) {
    if (state.cat !== "all" && card.dataset.cat !== state.cat) return false;
    if (state.cost !== "all" && card.dataset.cost !== state.cost) return false;
    if (state.verify !== "all" && card.dataset.verified !== state.verify) return false;

    if (state.q) {
      var hay = (SEARCH[card.dataset.key] || "") + " " + (card.dataset.cat || "");
      var terms = state.q.toLowerCase().split(/\s+/).filter(Boolean);
      for (var i = 0; i < terms.length; i++) {
        if (hay.indexOf(terms[i]) === -1) return false;   // 空格分词，全部命中才算
      }
    }

    var end = cardDate(card, "end");
    /* 「近 24 / 48 小时 / 7 天」是滑动窗口，不是自然日：
       拿卡片上的 added_at 完整时间戳（带时区）和当前时刻比，
       不能拿「今天零点 − 收录日期」比——那样 24 小时会变成今天+昨天两天。 */
    if (state.time === "all") return true;   /* 默认不筛时间：省掉每张卡的日期解析 */
    var addedMs = addedTime(card);
    var nowMs = Date.now();

    if (state.time === "24h") {
      if (addedMs == null || nowMs - addedMs > DAY) return false;
    } else if (state.time === "48h") {
      if (addedMs == null || nowMs - addedMs > DAY * TODAY_WINDOW_DAYS) return false;
    } else if (state.time === "7d") {
      if (addedMs == null || nowMs - addedMs > DAY * 7) return false;
    } else if (state.time === "past") {
      var isOld = addedMs != null && nowMs - addedMs > DAY * 7;
      var isOver = end && end < TODAY;
      if (!isOld && !isOver) return false;
    }
    return true;
  }

  /* 入库时刻（毫秒）：优先 data-added-at 的完整时间戳，拿不到再退回日期零点。 */
  function addedTime(card) {
    var raw = card.dataset.addedAt || "";
    if (raw) {
      var t = Date.parse(raw);
      if (!isNaN(t)) return t;
    }
    var d = cardDate(card, "added");
    return d ? d.getTime() : null;
  }

  /* 结果行（.hit）的入库时刻（毫秒）：索引里给了整数 added_ts 就直接用，
     老索引 / 兜底 DOM 搜索没有这个字段时再解析 added_at。 */
  function hitAddedMs(el) {
    var ts = +el.dataset.addedTs;
    if (ts) return ts;
    var raw = el.dataset.addedAt || "";
    if (raw) {
      var t = Date.parse(raw);
      if (!isNaN(t)) return t;
    }
    var d = cardDate(el, "added");
    return d ? d.getTime() : 0;
  }

  function sortCards(list, anchor) {
    if (anchor === "rank" || anchor === "archive" || anchor === "lottery") return;
    var by = state.sort;
    list.sort(function (a, b) {
      if (by === "new") {
        /* 同一天入库的条目很多，只按日期排会退化成价值序：带时分的时间戳优先。
           卡片走 data-added-at（带时区），结果行走索引里的 added_ts，两边同一刻度。 */
        return hitAddedMs(b) - hitAddedMs(a) ||
               (+b.dataset.valExp || 0) - (+a.dataset.valExp || 0);
      }
      if (by === "end") {
        var ea = a.dataset.end || "9999-12-31";
        var eb = b.dataset.end || "9999-12-31";
        return ea.localeCompare(eb);
      }
      if (by === "value") {
        /* 「价值」按构建期算好的可预期到手价值（data-val-exp）降序，
           大额条目不会被编辑评分压到后面；同额再按 S 分、构建序稳定收口。 */
        return (+b.dataset.valExp || 0) - (+a.dataset.valExp || 0) ||
               (+b.dataset.score || 0) - (+a.dataset.score || 0) ||
               (+a.dataset.buildIdx || 0) - (+b.dataset.buildIdx || 0);
      }
      /* 其余值（URL 里不认识的排序）落回「综合推荐」：构建顺序就是 score_deal 的结论（已含 AI 打分、
         门槛/低通过率沉底、同源分散），卡片按构建索引还原；
         搜索补进来的 .hit 行没有 buildIdx，排在卡片之后、彼此按索引里的 S 分排，
         不再像以前那样整批丢到 1e9 后面（那时候它们之间永远是乱序的）。 */
      var ha = a.dataset.buildIdx === undefined;
      var hb = b.dataset.buildIdx === undefined;
      if (ha !== hb) return ha ? 1 : -1;
      if (ha) return (+b.dataset.score || 0) - (+a.dataset.score || 0);
      return +a.dataset.buildIdx - +b.dataset.buildIdx;
    });
  }

  /* ------------------------------------------------------------ rendering */
  /* 分类内一律按页切：手机单列一页 5 张（一屏装得下），桌面双列一页 8 张，
     左右横滑 + 页码条翻页；热榜跳转卡不平铺翻页，2 列网格全部展开。 */
  function perOf(m) {
    return mqMobile.matches ? m.per : m.perLg;
  }

  /* 广告格不参与 track 重建（2026-12-09 Hark 诊断 ④）：原来的 buildTrack 是
     「track.textContent="" 清空 → 重建 .page → 把 m.ads 原节点挂回」。已经 push 过的
     AdSense ins 被摘下再挂回，里面的 iframe 会重新加载变成空白，那一格就永远空着了；
     而「重建后再建一个新 ins 重 push」等于用户每筛一次就刷新一次广告，请求虚高、有刷新类政策风险。
     所以改成：广告格只留在它原来那一页里、全程不离开文档，其余卡片围着它重排。
     广告格掉出当前页（position 配置到第二页以后）时才走老的搬家路径，构建期会报警（HOME_AD_PAGE_MAX）。 */
  function adPageInTrack(m) {
    if (!m.ads) return null;
    for (var i = 0; i < m.ads.length; i++) {
      var par = m.ads[i].parentNode;
      if (par && par.classList && par.classList.contains("page") && par.parentNode === m.track) return par;
    }
    return null;
  }

  function buildTrack(m, visible, paged) {
    var track = m.track;
    if (!track) return;
    /* 广告格（2026-12-09 双路评审 P0）：
       1) 位置运行时钉死 min(每页条数, 5)，不会再落到翻页看不到的第 2 页；
       2) 已 push 过的广告格绝不 append/insert（搬动会让 iframe 重载变空白）；
       3) 首排时广告格还挂在 .track 上、没有 ins，这一次搬进第 1 页是安全的——__dhGa 在
          「父节点不是 .page」时不 push，等排好后再由下面的 __dhGa 调用接手。 */
    var per = paged ? perOf(m) : 0;
    if (m.ads && m.ads.length && visible.length) {
      visible = visible.slice();
      m.ads.forEach(function (ad) {
        var pos = parseInt(ad.dataset.spPos, 10) || 1;
        pos = Math.min(pos, per || 5, 5) - 1;
        visible.splice(Math.min(pos, visible.length), 0, ad);
        ad.classList.toggle("is-ga-off", !!state.q);
      });
    }
    if (!paged) {
      track.textContent = "";
      visible.forEach(function (el) {
        el.classList.remove("is-extra");
        track.appendChild(el);
      });
      return;
    }
    var groups = [];
    for (var i = 0; i < visible.length; i += per) groups.push(visible.slice(i, i + per));
    if (!groups.length) groups.push([]);
    var pg0 = adPageInTrack(m);
    if (!pg0) { pg0 = document.createElement("div"); pg0.className = "page"; }
    /* 第 1 页：先摘掉普通卡片（它们还在 m.items 里），广告格留在原地 */
    Array.prototype.slice.call(pg0.children).forEach(function (el) {
      if (!el.classList.contains("is-sp")) pg0.removeChild(el);
    });
    var first = groups[0];
    var adEl = null;
    for (var k = 0; k < first.length; k++) {
      if (first[k].classList.contains("is-sp") && first[k].parentNode === pg0) { adEl = first[k]; break; }
    }
    var cut = adEl ? first.indexOf(adEl) : -1;
    var head = cut < 0 ? first : first.slice(0, cut);
    var tail = cut < 0 ? [] : first.slice(cut + 1);
    head.forEach(function (el) {
      el.classList.remove("is-extra");
      if (el.classList.contains("is-sp") && el.querySelector("ins.adsbygoogle")) return; /* 已 push：不搬 */
      if (adEl) pg0.insertBefore(el, adEl); else pg0.appendChild(el);
    });
    tail.forEach(function (el) {
      el.classList.remove("is-extra");
      if (el.classList.contains("is-sp") && el.querySelector("ins.adsbygoogle")) return;
      pg0.appendChild(el);
    });
    var frag = document.createDocumentFragment();
    for (var j = 1; j < groups.length; j++) {
      var page = document.createElement("div");
      page.className = "page";
      groups[j].forEach(function (el) {
        el.classList.remove("is-extra");
        page.appendChild(el);
      });
      frag.appendChild(page);
    }
    Array.prototype.slice.call(track.children).forEach(function (el) {
      if (el !== pg0) track.removeChild(el);
    });
    if (pg0.parentNode !== track) track.appendChild(pg0);
    track.appendChild(frag);
    /* 排好了：这一轮才让广告格开始（首排的格子此前一直被 __dhGa 挡着） */
    if (m.ads && m.ads.length && window.__dhGa) m.ads.forEach(window.__dhGa);
  }

  /* 切到第 idx 页：只改「哪一页可见」，不碰任何滚动位置。
     非当前页仍留在布局里占位（opacity: 0，不绘制、不吃点击），
     所以分区高度恒等于最高的一页——切页时翻页条与下一个分区都不会跳动。

     dir（可选）给实时切页传方向：+1 = 下一页 / 左滑，-1 = 上一页 / 右滑。
     有方向时两页交叉过渡：进来的那页从 ±45%（轨道宽）滑到 0 并淡入，出去的那页朝反方向
     滑走并淡出（都在 style.css 的 .page 里，只有 transform / opacity）。
     首帧、跳转卡落地、系统开了减少动态效果时不传方向，行为与以前一致。 */
  function showPage(m, idx, dir) {
    if (!m.bar && !m.track) return;
    var pages = m.track ? $$(".page", m.track) : [];
    if (!pages.length) {
      if (m.bar) { m.bar.style.display = "none"; syncPeek(m, false); }
      return;
    }
    idx = Math.min(Math.max(idx || 0, 0), pages.length - 1);
    /* 现在露着的是哪一页：按 is-off 反查，不依赖 m._idx（筛选 / 重排会重新分页）。 */
    var cur = -1;
    pages.forEach(function (p, i) { if (!p.classList.contains("is-off")) cur = i; });
    var animate = !!dir && cur >= 0 && cur !== idx && !mqReduce.matches;
    m._idx = idx;
    pages.forEach(function (p, i) {
      var off = i !== idx;
      var fromRight = dir > 0;
      if (animate && i === idx) {
        /* 进来的这一页：先把起点（±45%、透明）落定 —— 临时关掉过渡、读一次
           offsetWidth —— 再撤掉 is-off，浏览器才会从起点滑进来。
           不这么做的话，同一次样式计算里它会被当成从「上一次停留的位置」开始，
           方向就会错（比如从右边进来却从左边起手）。 */
        p.classList.add("no-anim");
        p.classList.remove("is-from-left", "is-from-right");
        p.classList.add(fromRight ? "is-from-right" : "is-from-left");
        void p.offsetWidth;
        p.classList.remove("no-anim");
        p.classList.remove("is-off");
      } else {
        if (animate && i === cur) {
          /* 出去的这一页：标上反方向，跟着 is-off 一起滑走、淡出。 */
          p.classList.remove("is-from-left", "is-from-right");
          p.classList.add(fromRight ? "is-from-left" : "is-from-right");
        }
        p.classList.toggle("is-off", off);
      }
      /* 藏起来的那几页不该被读屏念到，也不该被 Tab 键走进去 */
      if (off) {
        p.setAttribute("aria-hidden", "true");
        p.setAttribute("inert", "");
      } else {
        p.removeAttribute("aria-hidden");
        p.removeAttribute("inert");
      }
    });
    applyBar(m, { pages: pages.length, show: pages.length > 1, idx: idx });
  }

  /* 往前 / 往后翻一页；到头了返回 false（按钮已经 disabled，手指多滑一下也没事） */
  function stepPage(m, dir) {
    if (!m.track) return false;
    var pages = $$(".page", m.track);
    if (!pages.length) return false;
    var cur = m._idx || 0;
    var next = Math.min(Math.max(cur + dir, 0), pages.length - 1);
    if (next === cur) return false;
    showPage(m, next, dir);
    return true;
  }

  /* 页码拆两段：当前页（粗 / 大 / 斜 / 下划线）+「/ 总数」（细、灰） */
  function setPagerLabel(m, idx, pages) {
    if (!m.bar) return;
    var cur = $("[data-cur]", m.bar);
    var tot = $("[data-tot]", m.bar);
    if (cur) cur.textContent = String(idx + 1);
    if (tot) tot.textContent = " / " + pages;
  }

  /* 翻页条与「查看全部」同行（.module-peek）：翻页条真的露出来时给行加 has-pager，
     左侧翻页、右侧文案分居两端；翻页条收起（只有一句查看全部）时去掉，回到居中。 */
  function syncPeek(m, show) {
    if (!m.bar) return;
    var row = m.bar.parentElement;
    if (row && row.classList.contains("module-peek")) {
      row.classList.toggle("has-pager", !!show);
    }
  }

  function applyBar(m, st) {
    if (!m.bar) return;
    m.bar.style.display = st.show ? "flex" : "none";
    syncPeek(m, st.show);
    if (!st.show) return;
    setPagerLabel(m, st.idx, st.pages);
    var prev = $("[data-prev]", m.bar);
    var next = $("[data-next]", m.bar);
    if (prev) prev.disabled = st.idx <= 0;
    if (next) next.disabled = st.idx >= st.pages - 1;
  }

  /* 把一个分区真正排出来：把可见卡搬进 .page、切到第 1 页、露出翻页条。
     这是初始化里最贵的一步——每排一个分区就多 5 页卡片内容要布局，7 个分区一起排
     会让整页一次冲上 2.4 秒的长任务（2026-11-28 PageSpeed 移动端实测）。
     所以 render 只先排「一屏多」的分区，其余等滚到附近再排（见 watchUnpaged）。 */
  function paintModule(m) {
    var visible = m._visible || [];
    if (m.track) {
      buildTrack(m, visible, !m.isJump);
      m.track.style.display = visible.length ? "" : "none";
    }
    // 桌面端也不再折叠：分类内一律翻页
    m.el.dataset.collapsed = "0";
    if (m.more) m.more.hidden = true;
    m.paged = true;
    m.el.classList.remove("is-unpaged");
    if (m.track || m.bar) showPage(m, 0);
  }

  /* 把已经排过的分区退回「未排」：清空旧轨道与翻页条。
     过滤 / 重排时，1.5 屏以下的分区本轮不立刻重画（避免一次重排 7 条轨道卡死主线程），
     但上一轮的卡片和「< 1 / 4 >」不能留在页面上：0 匹配时会顶着空态提示继续显示旧卡
     （2026-12-02 Yvn 复现：先滚到底触发全部分区分页，再回顶部搜 firsty）。 */
  function resetModule(m) {
    m.paged = false;
    m._idx = 0;
    if (m.track) {
      /* 2026-12-09：广告那一页留着（广告节点不能离开文档，否则 iframe 重载变空白），
         只把它里面的普通卡片摘掉；其余页正常清空。轨道整体隐藏，重排时会再显示。 */
      var keep = adPageInTrack(m);
      if (keep) {
        Array.prototype.slice.call(m.track.children).forEach(function (el) {
          if (el !== keep) m.track.removeChild(el);
        });
        Array.prototype.slice.call(keep.children).forEach(function (el) {
          if (!el.classList.contains("is-sp")) keep.removeChild(el);
        });
      } else {
        m.track.textContent = "";
      }
      m.track.style.display = "none";
    }
    if (m.bar) { m.bar.style.display = "none"; syncPeek(m, false); }
    if (m.more) m.more.hidden = true;
  }

  /* 还没排出来的分区：滚到视口前 400px（差半屏）就先排好，用户永远看不到「还没分页」
     的中间态。没有 IntersectionObserver 的老浏览器退回一次排完，行为同以前。 */
  var pagerIO = null;
  function watchUnpaged() {
    if (!("IntersectionObserver" in window)) {
      modules.forEach(function (m) { if (!m.paged) paintModule(m); });
      return;
    }
    if (!pagerIO) {
      pagerIO = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          var m = en.target.__mod;
          if (!m || m.paged) { pagerIO.unobserve(en.target); return; }
          if (!en.isIntersecting) return;
          pagerIO.unobserve(en.target);
          paintModule(m);
        });
      }, { rootMargin: "400px 0px" });
    }
    modules.forEach(function (m) { if (!m.paged) pagerIO.observe(m.el); });
  }

  /* 交互落到某个分区里的卡片（跳转卡、深链接、点开）时，先把那个分区排出来，
     否则卡片还藏在「只留第 1 页」的 CSS 里，滚过去会是一片空白。 */
  function ensurePaged(el) {
    var sec = el && el.closest ? el.closest(".module") : null;
    var m = sec && sec.__mod;
    if (m && !m.paged) paintModule(m);
    return m;
  }

  /* 桌面端板内高度锁死（.hot-panel-body 386px）：过滤后当前这块板一条都不剩时放开高度，
     不然会留一块 386px 的空白。tab 切换（applyBoard）与重算（render）都要重新判一次。 */
  var HOT_BODIES = [];
  modules.forEach(function (m) {
    var body = m.el.parentElement;
    if (body && body.classList && body.classList.contains("hot-panel-body")
        && HOT_BODIES.indexOf(body) < 0) {
      HOT_BODIES.push(body);
    }
  });
  function syncHotBodies() {
    var deep = isFiltering();
    HOT_BODIES.forEach(function (body) {
      var any = $$("section.module", body).some(function (sec) {
        var mm = sec.__mod;
        if (!mm || sec.hidden) return false;
        return mm._visible ? mm._visible.length > 0 : mm.items.length > 0;
      });
      body.classList.toggle("is-empty", deep && !any);
    });
  }

  function render() {
    var seen = {};
    var matchedTotal = 0;
    /* 关键词检索要靠索引：索引还在路上就先不重画（保持现有列表），
       弹窗里的「匹配 N 条」显示为「…」，数据一到 loadIndex 会自己再 render 一次。 */
    if (indexPending()) {
      loadIndex();
      RESULT_ELS.forEach(function (el) { el.textContent = "…"; });
      syncURL();
      return;
    }
    /* 搜索 / 筛选时把「首页没内联的条目」补进来：一行轻量卡，点进独立页。
       平时（默认状态）不补，首页只画每类前 24 条。
       归档区（#archive）平时只保留内联切片（24 条），过滤态下再把索引里
       全部已归档的命中项补进来，行上带 is-ended 虚线框、截止文字「已结束」；
       已经内联在归档区的那几张卡不再重复出行。 */
    var deep = isFiltering();
    var inlineArchive = {};
    modules.forEach(function (m) {
      if (m.anchor === "archive") {
        m.items.forEach(function (el) { if (el.dataset.key) inlineArchive[el.dataset.key] = 1; });
      }
    });

    /* 第一遍：只算，不动 DOM 结构 —— 每块分区的可见列表先挂在 m._visible 上，
       下面再按「离视口多远」决定立刻排还是等滚到附近再排。 */
    modules.forEach(function (m) {
      var visible = m.items.filter(matches);
      if (deep && !m.isJump) {
        var pool = m.anchor === "archive" ? ARCHIVE_POOL : (POOL_BY_CAT[m.anchor] || []);
        pool.forEach(function (id) {
          if (m.anchor === "archive" && inlineArchive[id]) return;
          var el = hitEl(id);
          if (el && matches(el)) visible.push(el);
        });
      }
      if (!m.isJump) sortCards(visible, m.anchor);
      m._visible = visible;
      m.total = visible.length;

      // 只数分类区里的完整卡：每个 data-key 只算一次，
      // 热榜的跳转卡不参与计数，避免「匹配 N 条」翻倍。
      if (!m.isJump) {
        visible.forEach(function (el) {
          var key = el.dataset.key;
          if (key && seen[key]) return;
          if (key) seen[key] = 1;
          matchedTotal++;
        });
      }

      /* 徽标默认显示全库总数（data-total，与「查看全部 N 条」一致），搜索 / 筛选时改成命中数 */
      if (m.countEl) m.countEl.textContent = deep ? visible.length : (m.countEl.dataset.total || visible.length);
      (TABCOUNT[m.anchor] || []).forEach(function (el) {
        el.textContent = visible.length;
      });
      if (m.empty) {
        /* 过滤态下的热榜板（最新收录 / 高价值榜 / 即将截止 / 抽奖）不写空态文案：
           tab 上的计数已经是 0，再摆一句「该分类暂无符合条件的优惠」只显啰嗦（
           热榜板本来也不是「分类」）。分类区照旧显示空态提示。 */
        m.empty.style.display = (!visible.length && !(deep && m.isJump)) ? "block" : "none";
      }
      /* 过滤后一块都不剩的热榜板收起高度（手机端平时为 4 块等高留的 min-height），
         否则会出现一块 200px 高的空白；退出过滤态立即恢复。 */
      m.el.classList.toggle("is-empty", deep && !visible.length);
      /* 过滤态下「还有 N 条没展开 · 查看全部 M 条」是上一轮全库的计数，跟当前结果对不上，
         先收起来；清除筛选（deep 变回 false）时按原样恢复。 */
      m.seeAll.forEach(function (el) {
        el.style.display = deep ? "none" : "";
      });
    });

    RESULT_ELS.forEach(function (el) {
      /* 未筛选（面板全是「全部」）时没有筛选可言，报全站在架库存；
         有筛选才报本轮命中的条数。 */
      el.textContent = deep ? matchedTotal : (LIVE_TOTAL || matchedTotal);
    });

    /* 桌面端的板内高度锁在 .hot-panel-body（386px）：过滤后左右两块板都没有可见条目时，
       这一块 386px 的空白要一起收起来（手机端高度本来就跟内容，不受影响）。 */
    syncHotBodies();

    /* 第二遍：一次量完所有分区的顶边（只有一次布局），再把一屏半以内的分区排出来；
       其余打上 is-unpaged（翻页条先藏、位置留住），滚到 400px 内由 IO 排。
       已经排过的分区如果本轮落在远处，必须先把旧轨道 / 翻页条撤掉（resetModule）：
       否则过滤后 0 匹配的分区会同时显示空态提示和上一轮残留的卡片。 */
    var limit = (window.innerHeight || 800) * 1.5;
    var tops = modules.map(function (m) {
      return m.el.getBoundingClientRect().top;
    });
    modules.forEach(function (m, i) {
      if (tops[i] < limit) {
        paintModule(m);
      } else {
        if (m.paged) resetModule(m);
        m.el.classList.add("is-unpaged");
      }
    });
    watchUnpaged();

    syncNav();
    syncURL();
  }

  /* 分类内左右翻页按钮（手机 / 桌面同一套）：直接切页，没有滚动动画 */
  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest("[data-prev], [data-next]");
    if (!btn) return;
    var m = modules.filter(function (x) { return x.bar && x.bar.contains(btn); })[0];
    if (!m || !m.track) return;
    ev.preventDefault();
    stepPage(m, btn.hasAttribute("data-prev") ? -1 : 1);
  });

  /* 手指左右滑 = 翻页。
     轨道已经不是滚动容器了，横滑得自己认：横向位移够大、且明显大于竖向位移才翻页，
     其余手势一概不管（竖向照常滚页面）。滑动结束后 0.4s 内的 click 一律吃掉，
     免得「滑一下」顺手把手指落点上的卡片展开或跳走。 */
  var touchState = null;
  var swipeStamp = 0;

  document.addEventListener("touchstart", function (ev) {
    touchState = null;
    if (ev.touches.length !== 1) return;
    var track = ev.target.closest && ev.target.closest("[data-track]");
    if (!track || !track.closest || !track.closest(".module:not(.hot-strip)")) return;
    touchState = { track: track, x: ev.touches[0].clientX, y: ev.touches[0].clientY, live: true };
  }, { passive: true });

  document.addEventListener("touchmove", function (ev) {
    if (!touchState || !touchState.live) return;
    var dx = ev.touches[0].clientX - touchState.x;
    var dy = ev.touches[0].clientY - touchState.y;
    /* 先竖向走起来了：这是滚页面，不是翻页，本轮手势不再判断 */
    if (Math.abs(dy) > 24 && Math.abs(dy) > Math.abs(dx)) touchState.live = false;
  }, { passive: true });

  document.addEventListener("touchend", function (ev) {
    var ts = touchState;
    touchState = null;
    if (!ts || !ts.live) return;
    var pt = ev.changedTouches[0];
    var dx = pt.clientX - ts.x;
    var dy = pt.clientY - ts.y;
    if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy) * 1.5) return;
    var m = modules.filter(function (x) { return x.track === ts.track; })[0];
    if (!m) return;
    if (stepPage(m, dx < 0 ? 1 : -1)) swipeStamp = Date.now();
  }, { passive: true });

  /* 刚滑完的那一下 click 不要落到卡片 / 链接上 */
  document.addEventListener("click", function (ev) {
    if (swipeStamp && Date.now() - swipeStamp < 400) {
      ev.preventDefault();
      ev.stopPropagation();
    }
  }, true);

  /* ------- 热榜板：桌面左「新收录 / 高价值榜」· 右「即将截止 / 抽奖」，手机合成一块 ------- */
  var hotBoard = $("[data-hot-board]");
  var hotPanels = [];
  var mobileTabs = [];
  var mobileActive = "fresh";

  if (hotBoard) {
    mobileTabs = $$(".hot-tabs-mobile .hot-tab", hotBoard);
    $$(".hot-panel", hotBoard).forEach(function (panel) {
      var tabs = $$(".hot-tab", panel);
      var current = null;
      tabs.forEach(function (t) { if (!current && t.classList.contains("on")) current = t; });
      current = current || tabs[0];
      hotPanels.push({
        el: panel,
        body: $("[data-panel-body]", panel),
        tabs: tabs,
        ids: tabs.map(function (t) { return t.dataset.tab; }),
        active: current ? current.dataset.tab : null
      });
    });
  }

  function panelOf(id) {
    for (var i = 0; i < hotPanels.length; i++) {
      if (hotPanels[i].ids.indexOf(id) >= 0) return hotPanels[i];
    }
    return null;
  }

  function markTab(tab, on) {
    tab.classList.toggle("on", !!on);
    tab.setAttribute("aria-selected", on ? "true" : "false");
    /* roving tabindex（2026-12-08 #12）：一组 tab 里只有选中的那个进 Tab 键序列，
       其余用方向键在组内移动，这是 WAI-ARIA tabs 的标准做法。 */
    tab.setAttribute("tabindex", on ? "0" : "-1");
  }

  /* 方向键切 tab（2026-12-08 #12）：tablist 里 ←/→（↑/↓ 同）、Home/End 移动焦点并切面板。
     只认 role="tablist" 里的 role="tab" 按钮；过滤掉当前断点下隐藏的那一份。 */
  $$('[role="tablist"]').forEach(function (list) {
    list.addEventListener("keydown", function (ev) {
      var tabs = $$('[role="tab"]', list).filter(function (t) { return t.getClientRects().length > 0; });
      var i = tabs.indexOf(ev.target);
      if (i < 0) return;
      var key = ev.key || "";
      var next = -1;
      if (key === "ArrowRight" || key === "ArrowDown") next = (i + 1) % tabs.length;
      else if (key === "ArrowLeft" || key === "ArrowUp") next = (i - 1 + tabs.length) % tabs.length;
      else if (key === "Home") next = 0;
      else if (key === "End") next = tabs.length - 1;
      if (next < 0) return;
      ev.preventDefault();
      tabs[next].focus();
      tabs[next].click();
    });
  });

  /* 手机：4 个 tab 共用一个 active；桌面：两块板各看各的 */
  function applyBoard() {
    var mobile = mqMobile.matches;
    var active = mobile ? mobileActive : null;

    hotPanels.forEach(function (panel) {
      panel.ids.forEach(function (id) {
        var sec = document.getElementById(id);
        if (!sec) return;
        sec.hidden = mobile ? id !== active : id !== panel.active;
      });
      panel.tabs.forEach(function (tab) {
        markTab(tab, mobile ? tab.dataset.tab === active : tab.dataset.tab === panel.active);
      });
    });
    mobileTabs.forEach(function (tab) {
      markTab(tab, mobile ? tab.dataset.tab === active : false);
    });

    /* 首屏防抖（CLS）：构建期 /rank /lottery 已经带 hidden，手机断点下 #closing 由 CSS
       先隐住（html:not(.board-ready)），这里把板子切成终态之后再放开，
       页面就不会在 applyBoard 执行时整块上跳。桌面端两块板本来就这样，不受影响。 */
    document.documentElement.classList.add("board-ready");

    syncHotBodies();
    syncNav();
    fitJumpTitles();
  }

  function showTab(id) {
    if (!panelOf(id)) return false;
    if (mqMobile.matches) mobileActive = id;
    else panelOf(id).active = id;
    applyBoard();
    return true;
  }

  /* ---------- 四分区小卡：两行标题按真实宽度截断（2026-12-12 Yet） ----------
     分类小标改成浮在卡片右下角的绝对定位胶囊（见 style.css），不再靠浮动尺子 /
     shape-outside 参与排版。标题最多两行：
       * 第一行用满标题的整行宽度（不提前省略）；
       * 第二行如果和小标在竖直方向重叠，就只让出「小标实际宽度 + 6px」；
       * 超出的字符在字符级截断并补省略号（不是固定字符数，也不是靠 CSS 猜）；
       * 逐卡量的是真实渲染结果（实际字体、语言、缩放、断点），换宽度 / 换语言重算。
     完整标题写进卡片链接的 aria-label，读屏和搜索仍拿到全文。 */
  var JUMP_GAP = 6;
  var jumpFitTimer = 0;

  /* 一个元素里所有文字按“真实行”合并后的矩形（Range 一次取回每一行的 client rect）。 */
  function jumpLineRects(el) {
    var rects = [];
    var range = document.createRange();
    range.selectNodeContents(el);
    var list = range.getClientRects();
    for (var i = 0; i < list.length; i++) {
      if (list[i].width > 0.5 && list[i].height > 0.5) rects.push(list[i]);
    }
    rects.sort(function (a, b) { return (a.top - b.top) || (a.left - b.left); });
    var lines = [];
    rects.forEach(function (r) {
      var last = lines[lines.length - 1];
      if (last && Math.abs(r.top - last.top) < 1) {
        last.left = Math.min(last.left, r.left);
        last.right = Math.max(last.right, r.right);
        last.bottom = Math.max(last.bottom, r.bottom);
      } else {
        lines.push({ top: r.top, bottom: r.bottom, left: r.left, right: r.right });
      }
    });
    return lines;
  }

  function fitJumpCard(card) {
    var title = card.querySelector(".jump-title");
    if (!title) return;
    var full = title.getAttribute("data-full");
    if (full === null) {
      full = title.textContent.replace(/\s+/g, " ").replace(/^\s+|\s+$/g, "");
      title.setAttribute("data-full", full);
    }
    title.textContent = full;
    var box = title.getBoundingClientRect();
    if (box.width < 1) return;               /* 隐藏的分区：等它露出来再量 */
    var cs = getComputedStyle(title);
    var padL = parseFloat(cs.paddingLeft) || 0;
    var padR = parseFloat(cs.paddingRight) || 0;
    var contentLeft = box.left + padL;
    var contentRight = box.right - padR;
    var chip = card.querySelector(".jump-cat");
    var chipRect = chip ? chip.getBoundingClientRect() : null;
    if (chipRect && chipRect.width > 0) {
      card.style.setProperty("--jump-chipw", chipRect.width.toFixed(2) + "px");
      card.setAttribute("data-chipw", chipRect.width.toFixed(2));
    }
    var limitFor = function (line) {
      var lim = contentRight;
      if (chipRect && chipRect.width > 0
          && line.bottom > chipRect.top + 0.5 && line.top < chipRect.bottom - 0.5) {
        lim = Math.min(lim, chipRect.left - JUMP_GAP);
      }
      return lim;
    };
    /* 当前 DOM 里的文字是否已经“两行以内、每行都在自己的右边界内”。 */
    var fits = function () {
      var lines = jumpLineRects(title);
      if (lines.length > 2) return false;
      for (var i = 0; i < lines.length; i++) {
        if (lines[i].right > limitFor(lines[i]) + 0.5) return false;
        if (lines[i].left < contentLeft - 0.5) return false;
      }
      return true;
    };
    if (!fits()) {
      var lo = 0, hi = full.length, best = 0;
      while (lo <= hi) {
        var mid = (lo + hi) >> 1;
        title.textContent = full.slice(0, mid).replace(/\s+$/, "") + "…";
        if (fits()) { best = mid; lo = mid + 1; } else { hi = mid - 1; }
      }
      title.textContent = full.slice(0, best).replace(/\s+$/, "") + "…";
    }
    /* 完整标题（＋地区/截止、分类）写进卡片链接的可访问名。
       首页小卡的可见标题被 card_title() 删了括号补充（「+首单7折」这类后文留着），
       读屏用的名字取构建时写进 data-full-title 的原始标题，不拿砍过的当可访问名。 */
    var fullTitle = title.getAttribute("data-full-title") || full;
    var label = fullTitle;
    var meta = card.querySelector(".jump-meta");
    var metaTxt = meta ? meta.textContent.replace(/\s+/g, " ").replace(/^\s+|\s+$/g, "") : "";
    var chipTxt = chip ? chip.textContent.replace(/\s+/g, " ").replace(/^\s+|\s+$/g, "") : "";
    if (metaTxt) label += " " + metaTxt;
    if (chipTxt) label += " " + chipTxt;
    card.setAttribute("aria-label", label);
  }

  function fitJumpTitles() {
    $$(".module.hot-strip .jump").forEach(fitJumpCard);
  }

  /* 宽度变化 / 字体晚到都要重算（先恢复全文再量，截断是可逆的）。 */
  window.addEventListener("resize", function () {
    clearTimeout(jumpFitTimer);
    jumpFitTimer = setTimeout(fitJumpTitles, 150);
  });
  if (document.fonts && document.fonts.ready && document.fonts.ready.then) {
    document.fonts.ready.then(fitJumpTitles);
  }

  /* 板子已经好好在屏幕里就别滚：点 tab 不该让页面自己动 */
  function scrollToBoard() {
    if (!hotBoard) return;
    var rect = hotBoard.getBoundingClientRect();
    var barH = mqMobile.matches ? 64 : 68;
    if (rect.top >= barH && rect.top <= window.innerHeight - 140) return;
    var top = window.scrollY + rect.top - barH;
    window.scrollTo({ top: Math.max(top, 0), behavior: scrollBehavior() });
  }

  /* 顶部 tab、右侧滑轨里指向热榜的入口都落到同一块板 */
  document.addEventListener("click", function (ev) {
    if (!ev.target.closest) return;
    var link = ev.target.closest(
      '[data-tab], a[href="#fresh"], a[href="#rank"], a[href="#closing"], a[href="#lottery"], a[href="#expiring"]'
    );
    if (!link || link.closest("[data-jump]")) return;
    var isTab = link.hasAttribute("data-tab");
    var id = link.dataset.tab || (link.getAttribute("href") || "").slice(1);
    if (id === "expiring") id = "closing";
    if (!panelOf(id)) return;
    if (!showTab(id)) return;
    ev.preventDefault();
    /* 切换标签（<button role="tab">）只在原地换面板：不滚动、不写 hash（2026-12-05 用户）。
       页面别处指向 #rank 之类的普通锚点链接才把看板带进视野并记下 hash。 */
    if (isTab) return;
    scrollToBoard();
    if (history.replaceState) history.replaceState(null, "", "#" + id);
  });

  /* ------------------------- 「即将截止」口径吐司：点迷你日历小标弹出，3.5 秒自己走 */
  var closingToast = document.getElementById("closing-toast");
  var closingInfoBtns = $$(".closing-cal");
  var closingToastTimer = null;
  var closingInfoOn = null;

  /* 吐司挂在小日历下方，左右都夹进视口：375px 窄屏也不会挤出横向滚动条；
     万一下方放不下（键盘弹起 / 屏很矮）就翻到按钮上方。 */
  function placeClosingToast(btn) {
    if (!closingToast || !btn) return;
    var r = btn.getBoundingClientRect();
    if (!r.width || r.bottom < 0 || r.top > window.innerHeight) {
      hideClosingToast();
      return;
    }
    var pad = 10;
    var w = closingToast.offsetWidth;
    var h = closingToast.offsetHeight;
    var left = r.left + r.width / 2 - 20;
    left = Math.min(Math.max(left, pad), window.innerWidth - w - pad);
    var top = r.bottom + 8;
    if (top + h > window.innerHeight - pad) top = Math.max(pad, r.top - h - 8);
    closingToast.style.left = Math.round(left) + "px";
    closingToast.style.top = Math.round(top) + "px";
  }

  function hideClosingToast() {
    if (!closingToast || closingToast.hidden) return;
    closingToast.hidden = true;
    clearTimeout(closingToastTimer);
    closingToastTimer = null;
    if (closingInfoOn) {
      closingInfoOn.setAttribute("aria-expanded", "false");
      closingInfoOn = null;
    }
  }

  function showClosingToast(btn) {
    if (!closingToast) return;
    closingToast.hidden = false;
    closingInfoOn = btn;
    btn.setAttribute("aria-expanded", "true");
    placeClosingToast(btn);
    clearTimeout(closingToastTimer);
    closingToastTimer = setTimeout(hideClosingToast, 3500);
  }

  closingInfoBtns.forEach(function (btn) {
    btn.addEventListener("click", function (ev) {
      // 小日历在 tab 旁边：别顺带切 tab、也别顺带收起展开的卡片
      ev.preventDefault();
      ev.stopPropagation();
      if (closingInfoOn === btn) hideClosingToast();
      else showClosingToast(btn);
    });
  });

  if (closingToast) {
    window.addEventListener("resize", function () { if (closingInfoOn) placeClosingToast(closingInfoOn); });
    window.addEventListener("scroll", function () {
      if (closingInfoOn) placeClosingToast(closingInfoOn);
    }, { passive: true });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") hideClosingToast();
    });
    // 点空白处关（捕获阶段先看一眼：点在 ⓘ / 吐司本身就别关）
    document.addEventListener("click", function (ev) {
      if (!closingInfoOn) return;
      if (ev.target.closest && ev.target.closest(".closing-cal, #closing-toast")) return;
      hideClosingToast();
    }, true);
  }

  /* ------------------------------------------------------------ accordion */
  /* 折叠卡的详情面板在 HTML 里只是一个 <template class="d-tpl">（惰性内容，不进文档树，
     不占节点、不参与样式计算）。第一次展开时把整棵子树搬进 .detail-in，之后 Dom 与
     以前完全一样。赞踩胶囊是后插进来的，votes.js 在首屏就 index 过一遍节点，
     所以搬完要叫它按快照重画一次（票数与已投状态）。 */
  /* 2026-12-05 审计 M4：首页不再内联 template，详情 HTML 按分类放在 /data/details/<lang>-<cat>.json，
     地址（带内容哈希）挂在 <body data-details>；第一次展开某张卡时 fetch 它所在分类那一份。
     旧产物里仍有 template 时照旧就地搬移（兼容缓存里的老 HTML）。 */
  var DETAIL_URLS = (function () {
    try { return JSON.parse(document.body.getAttribute("data-details") || "{}"); } catch (e) { return {}; }
  })();
  var DETAIL_DATA = {}, DETAIL_REQ = {};
  function loadDetails(cat) {
    if (DETAIL_DATA[cat]) return Promise.resolve(DETAIL_DATA[cat]);
    if (DETAIL_REQ[cat]) return DETAIL_REQ[cat];
    var url = DETAIL_URLS[cat];
    if (!url || !window.fetch) return Promise.resolve({});
    DETAIL_REQ[cat] = fetch(url, { credentials: "same-origin" })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (j) { DETAIL_DATA[cat] = j; return j; })
      .catch(function () { DETAIL_REQ[cat] = null; return {}; });
    return DETAIL_REQ[cat];
  }
  function fillDetail(box, htmlText) {
    if (box.hasAttribute("data-filled")) return;
    var wait = box.querySelector(".d-loading");
    if (wait) box.removeChild(wait);
    box.insertAdjacentHTML("beforeend", htmlText);
    box.setAttribute("data-filled", "1");
    if (window.__dhVotes && window.__dhVotes.paint) window.__dhVotes.paint(box);
  }
  function mountDetail(card) {
    var box = card.querySelector(".detail-in");
    if (!box || box.hasAttribute("data-filled")) return;
    var tpl = box.querySelector("template.d-tpl");
    if (tpl) {
      box.appendChild(tpl.content);   /* 一次性搬移整棵子树，模板就地清空 */
      box.removeChild(tpl);
      box.setAttribute("data-filled", "1");
      if (window.__dhVotes && window.__dhVotes.paint) window.__dhVotes.paint(box);
      return;
    }
    var key = card.dataset.key, cat = card.dataset.cat;
    if (DETAIL_DATA[cat]) { if (DETAIL_DATA[cat][key]) fillDetail(box, DETAIL_DATA[cat][key]); return; }
    if (!box.querySelector(".d-loading")) {
      box.insertAdjacentHTML("beforeend", '<p class="d-loading">' + (LANG === "en" ? "Loading…" : "加载中…") + "</p>");
    }
    loadDetails(cat).then(function (d) {
      if (d[key]) fillDetail(box, d[key]);
      else {
        var wait = box.querySelector(".d-loading");
        if (wait) wait.innerHTML = '<a href="' + (LANG === "en" ? "/en/d/" : "/d/") + key + '/">' +
          (LANG === "en" ? "Open the full details page →" : "打开详情页 →") + "</a>";
      }
    });
  }
  /* 手指 / 鼠标一碰到卡片就预取它那一类的详情，展开时多半已经到了 */
  ["pointerdown", "touchstart", "mouseover"].forEach(function (t) {
    document.addEventListener(t, function (ev) {
      var c = ev.target.closest && ev.target.closest(".card[data-cat]");
      if (c && !DETAIL_DATA[c.dataset.cat]) loadDetails(c.dataset.cat);
    }, { passive: true });
  });

  function setOpen(card, open) {
    if (open) {
      mountDetail(card);
      void card.offsetHeight;   /* 先让内容落进布局，grid-template-rows 0fr→1fr 才有过渡 */
    }
    card.classList.toggle("open", open);
    var toggle = $(".toggle", card);
    if (toggle) {
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", LANG === "en"
        ? (open ? "Collapse details" : "Expand details")
        : (open ? "收起详情" : "展开详情"));
    }
  }

  function closeAll(except) {
    $$(".card.open").forEach(function (card) {
      if (card !== except) setOpen(card, false);
    });
  }

  function openCard(card) {
    ensurePaged(card);
    closeAll(card);
    setOpen(card, true);
    syncNav();
  }

  /* 点卡片头部或「详情」按钮开合；手机端整张卡都能点开 */
  document.addEventListener("click", function (ev) {
    var card = ev.target.closest(".card");
    if (!card) return;
    if (card.classList.contains("is-sp")) {   /* 广告卡不展开：整张卡就是一个外链 */
      if (!ev.target.closest(".go")) { var ga = $(".go", card); if (ga) ga.click(); }
      return;
    }
    if (ev.target.closest(".go") || ev.target.closest(".url-link") || ev.target.closest(".dlink")) return; // 直达链接 / 详情页链接不触发折叠
    if (ev.target.closest(".cf-btn") || ev.target.closest(".cf-sheet") || cfLocked()) return; // 优惠内容按钮 / 吐司不触发折叠
    var head = ev.target.closest(".card-head");
    var toggle = ev.target.closest(".toggle");
    if (!head && !toggle) {
      // 手机端：没有「详情」按钮了，点卡片任意位置就展开（收起仍走头部，避免误触）
      if (!(mqMobile.matches && !card.classList.contains("open"))) return;
    }
    ev.preventDefault();
    if (card.classList.contains("open")) setOpen(card, false);
    else openCard(card);
  });

  /* 把某张卡带到视野中央：先切到它所在的那一页（手机 / 桌面） */
  function revealDeal(target, behavior, offset) {
    ensurePaged(target);   /* 分区还没排过就先排：不然卡片还藏在「只留第 1 页」里 */
    var track = target.closest("[data-track]");
    var page = target.closest(".page");
    if (track && page) {
      var m = modules.filter(function (x) { return x.track === track; })[0];
      if (m) {
        var pages = $$(".page", track);
        var idx = pages.indexOf(page);
        if (idx >= 0) showPage(m, idx);
      }
    }
    var rect = target.getBoundingClientRect();
    var top = window.scrollY + rect.top - (offset == null ? 80 : offset);
    window.scrollTo({ top: Math.max(top, 0), behavior: behavior || "auto" });
  }

  /* 跳转卡：翻到卡片所在页、滚到它并展开 */
  document.addEventListener("click", function (ev) {
    var jump = ev.target.closest("[data-jump]");
    if (!jump) return;
    var key = jump.dataset.jump;
    var target = document.getElementById(key);
    if (!target) return;
    ev.preventDefault();

    openCard(target);
    revealDeal(target, scrollBehavior(), 90);
    target.classList.remove("flash");
    void target.offsetWidth;
    target.classList.add("flash");
    if (history.replaceState) history.replaceState(null, "", "#" + key);
  });

  /* 点空白处（卡片与跳转卡之外）收起已展开的卡片 */
  document.addEventListener("click", function (ev) {
    if (ev.target.closest && ev.target.closest(".card.open")) return;
    if (ev.target.closest && ev.target.closest("[data-jump]")) return;
    if (ev.target.closest && ev.target.closest(".modal.on")) return;
    if (ev.target.closest && ev.target.closest(".cf-sheet")) return; // 点吐司（含遮罩）只收吐司，不折叠卡片
    if (cfLocked()) return;  // 吐司刚收起的那一次点击不再连锁收起卡片
    closeAll(null);
  });

  /* ------------------------------------------------------------ 滑轨高亮 */
  var navLinks = $$(".rail a[data-target]");
  var sections = $$(".module");
  /* 聚合看板里的四块板（新收录 / 高价值榜 / 即将截止 / 抽奖）在滑轨里只有一格 */
  var BOARD_TARGET = { fresh: 1, rank: 1, closing: 1, lottery: 1 };
  var navRaf = null;
  /* 点击滑轨后页面还要平滑滚一段：这段时间把高亮钉在刚点的分区，
     不要让高亮跟着中间分区一个个扫过去（那就是用户看到的「过渡延迟」） */
  var navJumpUntil = 0;

  function syncNav() {
    if (!navLinks.length) return;
    if (performance.now() < navJumpUntil) return;
    /* 探针放在视口约 40% 处（不低于顶栏高度）：上一分区只剩翻页条 / 尾巴、下一分区标题已进入上半屏时，
       高亮就切到下一分区，不再等标题顶到顶栏下沿（2026-12-05 Jun）。 */
    var probe = window.scrollY + Math.max(mqMobile.matches ? 72 : 76, window.innerHeight * 0.4);
    var visible = sections.filter(function (sec) { return !sec.hidden; });
    if (!visible.length) return;
    var current = null;
    visible.forEach(function (sec) {
      var top = sec.getBoundingClientRect().top + window.scrollY;
      if (top <= probe) current = sec.id;
    });
    // 站在页面最顶端时，取第一个分区；滑到底部时，直接归到最后一个分区
    if (!current) current = visible[0].id;
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 8) {
      current = visible[visible.length - 1].id;
    }
    // 滑轨里的「热榜」一个锚点替掉新收录 / 高价值榜 / 即将截止 / 抽奖四个板子：
    // 只要当前停在看板内的任一块板，就高亮这唯一的一格。
    var target = BOARD_TARGET[current] ? "hot" : current;
    navLinks.forEach(function (a) {
      var on = a.dataset.target === target;
      a.classList.toggle("active", on);
      /* 光换颜色读屏用户不知道自己在哪：当前分区同时打上 aria-current。 */
      if (on) a.setAttribute("aria-current", "location");
      else a.removeAttribute("aria-current");
    });
  }

  window.addEventListener("scroll", function () {
    if (navRaf) return;
    navRaf = requestAnimationFrame(function () { navRaf = null; syncNav(); });
  }, { passive: true });
  window.addEventListener("resize", function () { syncNav(); }, { passive: true });

  /* 跳到某个分区前，把它**以及它上面的**还没排的分区全部先排出来（未排的分区第 2 页起
     还没生成、翻页条也藏着）：否则浏览器按「还没分页」的版面算好锚点位置，随后平滑滚动
     经过上面那几个分区时它们一个个被排短，目标位置跟着上移，落地就偏低。
     （2026-12-07：首页点侧栏 eSIM 落到 -553px、高亮跳到归档，中英都复现。）
     其余分区仍交给 scroll 手势 / IntersectionObserver：排与不排本来就在滚过去的路上发生，
     现在只是把「目标上方」那几个提前到点击时排，视觉上没有区别。 */
  function paintUpTo(id) {
    var sec = id && document.getElementById(id);
    if (!sec) return sec;
    var target = sec.closest ? (sec.closest(".module") || sec) : sec;
    var found = false;
    for (var i = 0; i < modules.length; i++) {
      var m = modules[i];
      if (!m.paged) paintModule(m);
      if (m.el === target) { found = true; break; }
    }
    if (!found) ensurePaged(sec);   /* 不在 modules 里的节点（非 .module）照旧只排它自己 */
    return sec;
  }

  navLinks.forEach(function (a) {
    a.addEventListener("click", function (ev) {
      var id = a.dataset.target;
      if (panelOf(id)) {
        ev.preventDefault();
        showTab(id);
        scrollToBoard();
        if (history.replaceState) history.replaceState(null, "", "#" + id);
      } else if (id === "hot" && hotBoard) {
        // 合并后的「热榜」：平滑回到聚合看板顶部，看板里当前看的哪块板保持不变
        ev.preventDefault();
        var rect = hotBoard.getBoundingClientRect();
        var barH = mqMobile.matches ? 64 : 68;
        var top = window.scrollY + rect.top - barH;
        window.scrollTo({ top: Math.max(top, 0), behavior: scrollBehavior() });
        if (history.replaceState) history.replaceState(null, "", "#hot");
      }
      else {
        paintUpTo(id);   /* 普通锚点（#ai / #esim …）：落地前先排好，瞬移也不跳 */
      }
      navLinks.forEach(function (x) { x.classList.remove("active"); x.removeAttribute("aria-current"); });
      a.classList.add("active");
      a.setAttribute("aria-current", "location");
      navJumpUntil = performance.now() + 700;
      setTimeout(syncNav, 760);
    });
  });

  /* -------------------------------------------------------------- modal */
  var modal = $("#search-modal");
  var input = $("#q");
  var lastFocus = null;

  function openModal() {
    /* 点开搜索才开始拉索引：首屏不为它花一个请求、也不背 70 KB。
       上一次失败（断网 / 404）时这里再试一次；5 秒内的重复开合合并成一次请求。 */
    retryIndex();
    lastFocus = document.activeElement;
    modal.classList.add("on");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    capSheet();
    /* 入场动画结束后 transform 归位，再量一次（与投稿弹窗同一套节奏） */
    setTimeout(capSheet, 280);
    // 故意不聚焦输入框：避免手机键盘弹出遮住筛选面板
    var closeBtn = $(".sheet-close", modal);
    if (closeBtn && !mqMobile.matches) closeBtn.focus({ preventScroll: true });
  }

  function closeModal() {
    modal.classList.remove("on");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
    capSheet();
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }

  /* 手机搜索弹窗：位置与高度都照投稿弹窗（.submit-dialog），键盘弹出时用 visualViewport 收口：
     把 max-height 压到「可视高 - 16px」，保证底部「匹配 / 重置 / 完成」始终露在键盘上方。
     Android Chrome 带 interactive-widget=resizes-content 时 dvh 自己会缩，这里是给 iOS / 旧 WebView 的兜底。 */

  /* ------------------------------------------------ 弹窗在可视区内的统一摆放
     2026-12-01 Jun #28550 / #28718：搜索弹窗与投稿弹窗的位置与动画必须一模一样——
     两个都用 CSS 的 top:50% + translateY(-50%) 居中（手机断点），入场都用同一组 keyframes。
     JS 只处理一种情况：可视区不是整个布局视口（iOS 键盘弹起，布局视口不缩，
     可视区变成布局视口里的一条带子 [offsetTop, offsetTop+height]）。
     那时把 top 改成「带子中心线」，translateY(-50%) 自然把弹窗居中在这条带子里，
     max-height 收到「带子高 - 16」，内容超出就弹窗内部自己滚，顶边永远不会被顶出屏幕。
     不再量 offsetHeight 反推 top：之前那套一量错就把面板顶到屏幕顶上（「从上面掉下来」）。 */
  var vp = window.visualViewport || null;
  var PANEL_PAD = 8;

  function panelBox() {
    var vTop = Math.max(0, vp.offsetTop || 0);
    var vH = Math.max(160, vp.height || window.innerHeight || 0);
    return { top: vTop, h: vH };
  }

  function fitPanel(el) {
    if (!el) return;
    var box = panelBox();
    var avail = Math.max(120, box.h - PANEL_PAD * 2);
    el.style.maxHeight = avail.toFixed(1) + "px";
    /* 带子就是整个布局视口（键盘没弹，或 Android Chrome 的 interactive-widget=resizes-content
       已经把布局视口一起缩小）→ CSS 的 top:50% + translateY(-50%) 本来就在正中，不写内联 top。
       这一条同时挡住了「开弹窗时从 top:0 过渡到居中值」的滑落动画。 */
    var layoutH = window.innerHeight || box.h;
    if (box.top <= 0.5 && Math.abs(box.h - layoutH) <= 1) {
      el.style.top = "";
      el.style.bottom = "";
      el.style.marginTop = "";
      return;
    }
    el.style.top = (box.top + box.h / 2).toFixed(1) + "px";
    el.style.bottom = "auto";
    el.style.marginTop = "0";
  }

  function unfitPanel(el) {
    if (!el) return;
    el.style.maxHeight = "";
    el.style.top = "";
    el.style.bottom = "";
    el.style.marginTop = "";
  }

  function capSheet() {
    var sheet = $(".sheet", modal);
    if (!sheet) return;
    if (!modal.classList.contains("on") || !mqMobile.matches || !vp) {
      unfitPanel(sheet);
      return;
    }
    fitPanel(sheet);
  }

  if (vp) {
    vp.addEventListener("resize", capSheet);
    vp.addEventListener("scroll", capSheet);
  }
  window.addEventListener("resize", capSheet);
  window.addEventListener("orientationchange", function () { setTimeout(capSheet, 120); });

  /* 投稿弹窗的回调钩子：两个弹窗共用上面那套 visualViewport 摆放，
     键盘一弹 / 一收、转屏、页面缩放都同时重算两边（2026-12-01 Jun #28581）。 */
  var dialogFitHook = null;
  var syncPanels = function () {
    capSheet();
    if (dialogFitHook) dialogFitHook();
  };
  if (vp) {
    vp.addEventListener("resize", syncPanels);
    vp.addEventListener("scroll", syncPanels);
  }

  var opener = $("#open-search");
  if (opener) opener.addEventListener("click", openModal);
  $$("[data-close]", modal).forEach(function (el) { el.addEventListener("click", closeModal); });

  /* 索引失败提示里的「重试」：用户亲手点的，不受 15 秒间隔限制 */
  var idxRetryBtn = $("[data-idx-retry]", modal);
  if (idxRetryBtn) {
    idxRetryBtn.addEventListener("click", function () {
      if (!INDEX_FAILED) return;
      INDEX_TRY_AT = 0;
      loadIndex(true);
    });
  }

  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && modal.classList.contains("on")) closeModal();
    /* 搜索弹窗开着时把 Tab 圈在弹窗里：aria-modal="true" 只是声明，背景并没有 inert，
       不拦的话连按 Tab 会跑到页脚的「回到顶部」。首尾两个可聚焦元素之间循环。 */
    if (ev.key === "Tab" && modal.classList.contains("on")) {
      var focusables = $$(
        "a[href], button:not([disabled]), input, textarea, select, [tabindex]:not([tabindex='-1'])",
        modal
      ).filter(function (el) { return el.getClientRects().length > 0; });
      if (focusables.length) {
        var first = focusables[0];
        var last = focusables[focusables.length - 1];
        var cur = document.activeElement;
        if (!modal.contains(cur)) {
          ev.preventDefault();
          first.focus();
        } else if (ev.shiftKey && cur === first) {
          ev.preventDefault();
          last.focus();
        } else if (!ev.shiftKey && cur === last) {
          ev.preventDefault();
          first.focus();
        }
      }
    }
    /* ev.key 可能是 undefined（合成事件 / 老设备）：以前直接 .toLowerCase() 会抛错，
       后面「/」和 Enter 的快捷键全部失效（2026-12-08 #12） */
    if ((ev.metaKey || ev.ctrlKey) && (ev.key || "").toLowerCase() === "k") {
      ev.preventDefault();
      modal.classList.contains("on") ? closeModal() : openModal();
    }
    if (ev.key === "/" && !/input|textarea/i.test(document.activeElement.tagName) && !modal.classList.contains("on")) {
      ev.preventDefault();
      openModal();
    }
  });

  if (input) {
    var timer = null;
    input.addEventListener("input", function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        state.q = input.value.trim();
        /* 索引上次没拿到：用户又敲字了，隔 15 秒再试一次（失败期间先用 DOM 兜底搜） */
        if (INDEX_FAILED) retryIndex();
        render();
      }, 110);
    });
  }

  $$(".chips").forEach(function (group) {
    var key = group.dataset.group;
    group.addEventListener("click", function (ev) {
      var chip = ev.target.closest(".chip");
      if (!chip) return;
      $$(".chip", group).forEach(function (c) { c.classList.remove("on"); });
      chip.classList.add("on");
      state[key] = chip.dataset.value;
      render();
    });
  });

  function setChips(key, value) {
    var group = $('.chips[data-group="' + key + '"]');
    if (!group) return false;
    /* 先看这个值有没有对应的 chip：URL 里带了不认识的 ?cat=zzz 时不能把整组高亮全抹掉，
       否则筛选面板会显示成「一条都没选」而实际还在默认状态。 */
    var chips = $$(".chip", group);
    if (!chips.some(function (c) { return c.dataset.value === value; })) return false;
    chips.forEach(function (c) {
      c.classList.toggle("on", c.dataset.value === value);
    });
    return true;
  }

  var resetBtn = $("[data-reset]");
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      state = { q: "", time: "all", cat: "all", cost: "all", verify: "all", sort: "rank" };
      if (input) input.value = "";
      $$(".chips").forEach(function (group) {
        $$(".chip", group).forEach(function (c) {
          c.classList.toggle("on", c.dataset.value === "all" || (group.dataset.group === "sort" && c.dataset.value === "rank"));
        });
      });
      render();
    });
  }

  /* ------------------------------------------- URL 同步：?q=&cat=&cost=… */
  var URL_KEYS = ["cat", "cost", "verify", "time", "sort"];
  var DEFAULTS = { time: "all", cat: "all", cost: "all", verify: "all", sort: "rank" };
  /* 2026-12-05 起 cost 用英文代号；旧分享链接里的中文值照样认 */
  var COST_LEGACY = { "真正免费": "free", "免费试用": "trial", "需要充值": "deposit", "需要交易量": "volume", "需要邀请条件": "invite" };

  function syncURL() {
    if (!history.replaceState) return;
    var params = new URLSearchParams();
    if (state.q) params.set("q", state.q);
    URL_KEYS.forEach(function (k) {
      if (state[k] && state[k] !== DEFAULTS[k]) params.set(k, state[k]);
    });
    var qs = params.toString();
    var next = location.pathname + (qs ? "?" + qs : "") + location.hash;
    if (next !== location.pathname + location.search + location.hash) {
      history.replaceState(null, "", next);
    }
    /* 语言徽标的 href 跟着当前筛选 / hash 走：中键或新标签页打开也不会丢参数 */
    if (langBtn) langBtn.setAttribute("href", otherLangHref());
  }

  /* 带 ?q= 与筛选参数的链接打开就直接生效（2026-12-02 Zov 拍板，接通 SearchAction）：
     SearchAction 的 /?q={search_term_string} 与「复制当前筛选」的地址都要能落到结果上。
     旧行为（2026-11-25 定）是刷新一律回默认并把这些参数从地址栏抹掉，分享链接因此失效。
     这里只认自己认识的值：不认识的参数留在地址栏不动，也不改默认筛选（不会筛成空页）。 */
  function initFiltersFromURL() {
    var params;
    try { params = new URLSearchParams(location.search); } catch (err) { return; }
    var q = (params.get("q") || "").trim();
    if (q) {
      state.q = q;
      if (input) input.value = q;
    }
    URL_KEYS.forEach(function (k) {
      var v = params.get(k);
      if (k === "cost" && COST_LEGACY[v]) v = COST_LEGACY[v];
      if (!v || v === DEFAULTS[k]) return;
      /* setChips 会顺带把对应 chip 点亮；值不在这一组里就当没写（保持默认） */
      if (setChips(k, v)) state[k] = v;
    });
  }

  /* ---------------------------------------------------------- responsive */
  /* 断点变了：每页张数跟着变（手机 5 / 桌面 8），已排的分区全部作废，
     交给 render 重排 —— 一屏内的立刻重排，其余下次滚到附近再排。 */
  var onMQ = function () {
    modules.forEach(function (m) { m.paged = false; });
    render();
    applyBoard();
  };
  if (mqMobile.addEventListener) mqMobile.addEventListener("change", onMQ);
  else if (mqMobile.addListener) mqMobile.addListener(onMQ);

  /* ----------------------------------------------------------------- ads */
  $$(".ad-slot").forEach(function (slot) {
    if (slot.children.length > 0) slot.style.display = "block";
  });

  /* ------------------------------------------- 深链接：/ #deal-<id> 直接展开 */
  function openFromHash() {
    var m = /^#deal-(.+)$/.exec(location.hash || "");
    if (!m) return false;
    var key = m[1];
    try { key = decodeURIComponent(key); } catch (err) { /* 不是编码过的就算了 */ }
    var target = document.getElementById("deal-" + key);
    if (!target) {
      /* 首页只内联每类前 24 条：老链接 /#deal-<id> 指向没内联的条目时，
         直接落到它的独立详情页，不会变成一次「点了没反应」。 */
      location.replace(DETAIL_BASE + encodeURIComponent(key) + "/");
      return true;
    }
    document.documentElement.classList.add("deep-link");
    openCard(target);
    revealDeal(target, "auto", 80);
    requestAnimationFrame(function () {
      revealDeal(target, "auto", 80);
      setTimeout(function () { document.documentElement.classList.remove("deep-link"); }, 80);
    });
    return true;
  }

  /* 同一页里 hash 变了（点页内链接、浏览器前进 / 后退、手改地址）也要落到对应位置：
     老版本只在首次加载时看一次 hash，跳到 #deal-<id> 时卡片并不会展开、也不会滚过去。 */
  window.addEventListener("hashchange", function () {
    if (openFromHash()) return;
    var id = (location.hash || "").slice(1).replace(/^expiring$/, "closing");
    if (id && showTab(id)) {
      scrollToBoard();
      return;
    }
    if (id) paintUpTo(id);
    syncNav();
  });

  /* ---------------------------------------------------------------- init */
  /* 语言切换：整页跳到另一语言版本（/ ↔ /en/），带上当前查询参数与 #hash。
     链接的 href 在 syncURL 里同步维护，禁用 JS 时也能直接跳到默认的对应语言首页。 */
  var langBtn = $("#lang-switch");
  if (langBtn) {
    langBtn.setAttribute("href", otherLangHref());
    langBtn.addEventListener("click", function (ev) {
      ev.preventDefault();
      location.href = otherLangHref();
    });
  }

  /* ---------------------------------- 投稿（原生 <dialog> → Apps Script 直邮）
     不加载任何第三方脚本：弹窗就是页面里的 <dialog>，表单用 fetch（no-cors）POST 到
     Apps Script Web App，由它用 MailApp 发到 vvotzs@gmail.com。接口地址写在弹窗的
     data-endpoint 上（构建时由 build_site.py 注入），换接口只改那一处。
     禁用 JS 或不支持 showModal 时，按钮本身就是 TG 群链接，不会走进死路。 */
  var submitDialog = $("#submit-dialog");
  var submitBtn = $("#open-submit");
  if (submitDialog && submitBtn && typeof submitDialog.showModal === "function") {
    var GAS_URL = submitDialog.getAttribute("data-endpoint") || "";
    var submitForm = $("#submit-form", submitDialog);
    var donePanel = $("#sd-done", submitDialog);
    var errEl = $("#sd-err", submitDialog);
    var sendBtn = $(".sd-send", submitDialog);
    var nameEl = $("#sd-f1", submitDialog);
    var urlEl = $("#sd-f2", submitDialog);
    var regionEl = $("#sd-f3", submitDialog);
    var notesEl = $("#sd-f4", submitDialog);
    var hpEl = $("#sd-hp", submitDialog);   /* 蜜罐：真人看不到也碰不到（不设 name，不用 website 免得密码管理器自动填） */
    var segEl = $("#sd-seg", submitDialog);
    var modeInputs = segEl ? $$("input[name='sd-mode']", segEl) : [];
    var modeOpts = segEl ? $$(".sd-opt", segEl) : [];
    var doneTitle = $("#sd-done-t", submitDialog);
    /* 顶部开关：「投稿」（默认）/「失效反馈」。反馈模式下名称前带【失效反馈】：
       GAS 现有主题是「[投稿] 名称 · 地区」，前缀进了名称就进了主题，gmail 搜「【失效反馈】」直接命中；
       GAS 一行不改、不重新部署。GAS 把 name 截到 80 字，所以反馈模式下名称限 74 字，给前缀留 6 个。 */
    var MODE_PREFIX = "【失效反馈】";
    var mode = "submit";
    var sending = false;
    /* 5 秒防重复冷却的起点存在 sessionStorage 里：点「再投一条」或刷新页面都还在，
       只有请求失败才清零（允许立即重试）。新开标签页 = 新会话，冷却从头算。 */
    var SENT_KEY = "ydj_last_sent";
    var COOLDOWN_MS = 5000;
    var readSentAt = function () {
      try {
        var v = parseInt(sessionStorage.getItem(SENT_KEY), 10);
        return isNaN(v) ? 0 : v;
      } catch (err) { return 0; }
    };
    var lastSentAt = readSentAt();
    var writeSentAt = function (t) {
      lastSentAt = t;
      try {
        if (t) sessionStorage.setItem(SENT_KEY, String(t));
        else sessionStorage.removeItem(SENT_KEY);
      } catch (err) { /* 隐私模式等存不了：只在内存里生效 */ }
    };
    var openedAt = 0;                        /* 弹窗打开时间：随提交带 elapsed_ms，太快的多半是脚本 */

    /* 手机端自适应：与搜索弹窗共用同一套 visualViewport 摆放（见文件上面的 fitPanel）。
       键盘弹起后可视区变成一条带子 [vp.offsetTop, vp.offsetTop+vp.height]，
       弹窗就居中摆在这条带子里、max-height 收到「带子高 - 16」，超出的内容在弹窗内部滚，
       顶栏与发送键永远不会被顶到屏幕外。 */
    var mqNarrow = window.matchMedia("(max-width: 680px)");

    var syncDialogFit = function () {
      if (!submitDialog.open || !mqNarrow.matches || !vp) {
        unfitPanel(submitDialog);
        return;
      }
      fitPanel(submitDialog);
    };
    dialogFitHook = syncDialogFit;

    var fields = [nameEl, urlEl, regionEl, notesEl];
    fields.forEach(function (el) {
      if (!el) return;
      /* 聚焦 / 失焦各重算一次：有的 WebView 键盘弹起时 visualViewport 的 resize 会迟一帧，
         先算一次能把「被键盘遮住」的那一帧也盖住。 */
      el.addEventListener("focusin", function () {
        if (mqNarrow.matches && vp) syncDialogFit();
      });
      el.addEventListener("focusout", function () {
        setTimeout(syncDialogFit, 80);
      });
    });

    /* 提示文案：构建时已按页面语言写在 data-msg-<key> 上 */
    var msg = function (key) {
      return submitDialog.getAttribute("data-msg-" + key) || "";
    };

    var clearBad = function () {
      $$(".sd-row", submitDialog).forEach(function (row) { row.classList.remove("bad"); });
      errEl.textContent = "";
      errEl.hidden = true;
    };

    /* 顶部开关的实际切换：原生 radio 的选中态由 checked 决定，配一份 .on 给文字上色；
       占位文案、说明框 aria-label 与名称字数上限跟着模式走，已经填的内容一律不动。 */
    var applyPlaceholders = function (m) {
      [nameEl, urlEl, notesEl].forEach(function (el) {
        var ph = el && el.getAttribute("data-ph-" + m);
        if (ph != null) el.placeholder = ph;
      });
      if (notesEl) {
        var label = notesEl.getAttribute("data-al-" + m);
        if (label) notesEl.setAttribute("aria-label", label);
      }
      if (nameEl) nameEl.setAttribute("maxlength", m === "report" ? "74" : "80");
    };
    var setMode = function (m) {
      mode = m === "report" ? "report" : "submit";
      if (segEl) segEl.setAttribute("data-mode", mode);
      modeInputs.forEach(function (input) {
        input.checked = input.value === mode;
      });
      modeOpts.forEach(function (opt) {
        var input = $("input", opt);
        opt.classList.toggle("on", !!input && input.value === mode);
      });
      applyPlaceholders(mode);
    };
    modeInputs.forEach(function (input) {
      input.addEventListener("change", function () {
        if (!input.checked) return;
        setMode(input.value);
        clearBad();              /* 上一个模式的红字别留到新模式里 */
      });
    });
    setMode("submit");           /* 初始就是「投稿」；打开时 resetForm 还会再回一次默认 */
    var showErr = function (row, text) {
      clearBad();
      if (row) row.classList.add("bad");
      errEl.textContent = text;
      errEl.hidden = false;
    };
    /* 弹窗里没有 <form>（避开安卓 Chrome 的自动填充条），清空只能逐个写 value；
       submitForm 本身是 <div>，没有 reset()。 */
    var clearFields = function () {
      [nameEl, urlEl, regionEl, notesEl, hpEl].forEach(function (el) {
        if (el) el.value = "";
      });
    };
    var resetForm = function () {
      clearFields();
      setMode("submit");        /* 每次打开 / 「再投一条」都回到默认「投稿」 */
      /* 故意不清 lastSentAt：刷新 / 「再投一条」后 5 秒冷却继续生效，只有请求失败才清零 */
      clearBad();
      donePanel.hidden = true;
      submitForm.hidden = false;
      if (sendBtn) sendBtn.hidden = false;   /* 回到填写界面：发送按钮恢复 */
      syncDialogFit();                       /* 回到填写页 / 重新打开：按当前可视区重新居中 */
    };
    var showDone = function (sentMode) {
      /* 回执区分投稿与反馈：文案构建时已按页面语言写在 data-done-* 上 */
      if (doneTitle) {
        var t = submitDialog.getAttribute("data-done-" + (sentMode === "report" ? "report" : "submit"));
        if (t) doneTitle.textContent = t;
      }
      submitForm.hidden = true;     /* 同一张卡片就地换成回执，不改弹窗高度 */
      donePanel.hidden = false;
      if (sendBtn) sendBtn.hidden = true;
      syncDialogFit();              /* 成功页没有输入框：重新按当前可视区居中 */
    };
    var openDialog = function () {
      resetForm();
      openedAt = Date.now();                 /* 提交时算 elapsed_ms */
      submitDialog.showModal();
      syncDialogFit();
      /* 入场动画 240ms 结束后 transform 才真正落定（手机端是 translateY(-50%)），
         这里再量一次把位置收正——只有几 px 的修正，看不出跳。 */
      setTimeout(syncDialogFit, 280);
      document.documentElement.classList.add("dialog-open");
      /* 桌面端直接聚焦名称框；手机端不自动聚焦，避免一打开就弹键盘、把卡片顶到最上面。
         手机端把焦点显式放在 <dialog> 自己身上（tabindex="-1"）：不这么做时浏览器会自己挑
         弹窗里第一个可聚焦元素，安卓 Chrome 就可能在打开瞬间闪出键盘上方的 🔑💳📍 填充辅助栏。 */
      if (!mqNarrow.matches) {
        setTimeout(function () { if (nameEl) nameEl.focus(); }, 40);
      } else {
        try { submitDialog.focus({ preventScroll: true }); }
        catch (err) { submitDialog.focus(); }
      }
    };
    var closeDialog = function () {
      if (submitDialog.open) submitDialog.close();
    };

    submitBtn.addEventListener("click", function (ev) {
      ev.preventDefault();            /* 按钮的 href 留给禁用 JS 时的兜底 */
      openDialog();
    });
    $$("[data-submit-close]", submitDialog).forEach(function (el) {
      el.addEventListener("click", closeDialog);
    });
    /* 点遮罩关闭：::backdrop 不是 DOM 节点，点在卡片外时事件目标是 <dialog> 本身，
       再用坐标确认一次确实落在卡片外面（填写中与提交成功页都一样生效）。
       只看坐标：落在卡片矩形内（含内边距、提交成功页的按钮区域）就不关。 */
    submitDialog.addEventListener("click", function (ev) {
      if (ev.target !== submitDialog) return;
      var r = submitDialog.getBoundingClientRect();
      var outside = ev.clientX < r.left || ev.clientX > r.right ||
                    ev.clientY < r.top || ev.clientY > r.bottom;
      if (outside) closeDialog();
    });
    submitDialog.addEventListener("close", function () {
      document.documentElement.classList.remove("dialog-open");
      setMode("submit");       /* 关掉后回到默认「投稿」，下次打开不会带着上次的选择 */
    });
    var againBtn = $("[data-submit-again]", submitDialog);
    if (againBtn) againBtn.addEventListener("click", resetForm);
    [nameEl, urlEl, regionEl].forEach(function (el) {
      if (el) el.addEventListener("input", clearBad);
    });

    /* 没有 <form>，原生 submit 不会再触发：发送按钮的点击和单行输入框的 Enter 都走这里。
       下面这一整段（蜜罐 / 5 秒冷却 / 必填校验 / 提交中态 / 回执）与原来 submit 处理器逐行一致。 */
    var doSubmit = function () {
      if (sending) return;
      /* 蜜罐字段被填 = 机器人。静默走成功回执但不发请求，让它以为提交成功。 */
      if (hpEl && hpEl.value) { showDone(mode); return; }
      /* 5 秒防重复冷却：连点 / 脚本在同一份表单里反复 POST 只会有第一次真正发出去。
         起点存在 sessionStorage，刷新或「再投一条」之后照样生效。 */
      if (Date.now() - lastSentAt < COOLDOWN_MS) {
        showErr(null, msg("wait") || (LANG === "en" ? "Please wait a few seconds." : "请等几秒再试"));
        return;
      }
      var name = (nameEl.value || "").trim();
      var url = (urlEl.value || "").trim();
      if (!name) { showErr(nameEl.parentNode, msg(mode === "report" ? "name-report" : "name")); nameEl.focus(); return; }
      /* 链接只要求非空：用户写 testdomain.com 或一段文字说明也照收，不做前缀校验 */
      if (!url) { showErr(urlEl.parentNode, msg(mode === "report" ? "link-report" : "link")); urlEl.focus(); return; }
      /* 失效反馈：名称前带【失效反馈】，GAS 发信主题就是「[投稿] 【失效反馈】活动名 · 地区」 */
      if (mode === "report") name = MODE_PREFIX + name;

      var body = new URLSearchParams();
      body.set("name", name);
      body.set("url", url);
      body.set("region", (regionEl.value || "").trim());
      body.set("notes", (notesEl.value || "").trim());
      body.set("lang", LANG);
      /* 蜜罐与停留时长一起带给 Apps Script：服务端再按 hp_x7 非空 / elapsed_ms < 1500 拦一次 */
      body.set("hp_x7", hpEl ? hpEl.value : "");
      body.set("elapsed_ms", String(openedAt ? Date.now() - openedAt : 0));

      sending = true;
      writeSentAt(Date.now());
      sendBtn.disabled = true;
      clearBad();
      /* ok=false 时按服务端回来的错误码选文案：太频繁 / 忙 / 太快 → 「请等几秒」；
         网络断、邮件额度、服务端异常 → 「没发出去，检查网络再试一次」。 */
      var finish = function (ok, code) {
        sending = false;
        sendBtn.disabled = false;
        if (!ok) {
          writeSentAt(0);                 /* 失败允许立即重试 */
          var wait = code === "rate_limited" || code === "busy" || code === "too_fast";
          showErr(null, (wait && msg("wait")) || msg("failed"));
          return;
        }
        showDone(mode);
      };
      if (!GAS_URL) { finish(false, "no_endpoint"); return; }
      /* 旧写法 mode:"no-cors" 读不到响应：只要 fetch 没抛错就当「已发送」，限流 / 额度 /
         服务端拒绝全被显示成成功。改成 text/plain 的简单请求（不触发 CORS 预检）+ cors，
         就能读回 GAS 的 JSON：只有 {ok:true} 才算真的发出去了。
         代价：请求其实到达、只是响应被网络掐断时也会显示失败；服务端对同一链接有 30 分钟
         去重，用户重试不会重复发信（返回 dup:true 直接算成功）。 */
      fetch(GAS_URL, {
        method: "POST",
        mode: "cors",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: body.toString(),
      })
        .then(function (r) { return r.json(); })
        .then(function (data) { finish(!!(data && data.ok), data && data.error); })
        .catch(function () { finish(false, "network"); });
    };

    /* 发送：按钮点击（type="button"）；单行的三个框按 Enter 也发。
       这三个框是 <textarea rows="1">（安卓 Chrome 不会对 textarea 弹出填充辅助栏），
       所以换行得自己拦：
       - keydown 先拦一次（桌面与大多数安卓键盘）；
       - beforeinput 兜底拦 insertLineBreak / insertParagraph——Gboard 常常只给 beforeinput，
         keydown 是 keyCode 229，光靠 keydown 会漏一行换行。
       - 输入法组字中不提交；刚用回车确认完候选词（200ms 内）也不提交，
         否则拼音选词的回车会把半截内容发出去。多行说明框（sd-f4）保留正常换行，不介入。 */
    if (sendBtn) sendBtn.addEventListener("click", doSubmit);
    [nameEl, urlEl, regionEl].forEach(function (el) {
      if (!el) return;
      var composeEndedAt = 0;
      el.addEventListener("compositionend", function () { composeEndedAt = Date.now(); });
      var pickingCandidate = function () { return Date.now() - composeEndedAt < 200; };
      el.addEventListener("keydown", function (ev) {
        if (ev.key !== "Enter" || ev.isComposing || ev.keyCode === 229) return;
        ev.preventDefault();
        if (pickingCandidate()) return;   /* 这一下回车只算上屏，不发送 */
        doSubmit();
      });
      el.addEventListener("beforeinput", function (ev) {
        var type = ev.inputType;
        if (type !== "insertLineBreak" && type !== "insertParagraph") return;
        ev.preventDefault();
        if (ev.isComposing || pickingCandidate()) return;
        doSubmit();
      });
      /* 粘贴 / 拖入的多行文本折成一行：\r\n、\r、\n 都变空格，光标留在原处 */
      el.addEventListener("input", function () {
        var raw = el.value;
        if (raw.indexOf("\n") === -1 && raw.indexOf("\r") === -1) return;
        var caret = el.selectionStart == null ? raw.length : el.selectionStart;
        var head = raw.slice(0, caret).replace(/\r\n|\r|\n/g, " ");
        var tail = raw.slice(caret).replace(/\r\n|\r|\n/g, " ");
        el.value = head + tail;
        try { el.setSelectionRange(head.length, head.length); } catch (err) { /* 不支持就算了 */ }
      });
    });
  }

  /* -------------------------------------------------- 优惠内容浮层（卡片展开区） */
  /* 卡片里只留一颗胶囊，正文存在 .cf-body（display:none，SEO 照样能读到）；
     点开在浮层里显示全文：正文区自己滚动，点遮罩 / 关闭键 / Esc 收起。 */
  var cfSheet = null;
  var cfLastBtn = null;
  var cfTimer = null;
  /* 吐司开合后的 350ms 内，卡片折叠 / 空白收起一律不响应：
     同一次点击冒泡到 document 上的其它监听时，不会连锁把卡片折起来。 */
  var cfLockUntil = 0;
  function cfLocked() { return Date.now() < cfLockUntil; }
  function cfLock() { cfLockUntil = Date.now() + 350; }
  /* 优惠内容浮层停留 15 秒（普通小吐司是 2.5–3 秒）：长文有足够时间读；
     点遮罩、点浮层本身、Esc 或关闭键都能提前收起，收起时清掉定时器。 */
  var CF_MS = 15000;

  function cfClose() {
    clearTimeout(cfTimer);
    cfTimer = null;
    cfLock();
    if (!cfSheet || cfSheet.hidden) return;
    cfSheet.hidden = true;
    document.documentElement.classList.remove("cf-open");
    if (cfLastBtn) {
      cfLastBtn.setAttribute("aria-expanded", "false");
      try { cfLastBtn.focus({ preventScroll: true }); } catch (err) { cfLastBtn.focus(); }
    }
    cfLastBtn = null;
  }

  function cfEnsure() {
    if (cfSheet) return cfSheet;
    var wrap = document.createElement("div");
    wrap.className = "cf-sheet";
    wrap.hidden = true;
    wrap.innerHTML =
      '<div class="cf-card" role="dialog" aria-modal="true" aria-labelledby="cf-title">' +
        '<div class="cf-head">' +
          '<div class="cf-hmain"><span class="cf-eyebrow"></span>' +
            '<h2 class="cf-title" id="cf-title"></h2><span class="cf-badge" hidden></span></div>' +
          '<button class="cf-close" type="button" aria-label="' + (LANG === "en" ? "Close" : "关闭") + '">\u00d7</button>' +
        '</div>' +
        '<div class="cf-text"></div>' +
        '<div class="cf-foot"><span class="cf-foot-dot" aria-hidden="true"></span><span class="cf-foot-t"></span></div>' +
      '</div>';
    document.body.appendChild(wrap);
    wrap.addEventListener("click", function (ev) {
      var text = ev.target.closest ? ev.target.closest(".cf-text") : null;
      /* 正文还能滚（长文）时点正文不算关闭，免得起手就收起；短到不用滚就随手关掉 */
      if (text && text.scrollHeight > text.clientHeight + 2) return;
      cfClose();
    });
    wrap.querySelector(".cf-close").addEventListener("click", cfClose);
    cfSheet = wrap;
    return wrap;
  }

  function cfOpen(btn) {
    var field = btn.closest(".cf-field");
    var body = field && field.querySelector(".cf-body");
    if (!body) return;
    var sheet = cfEnsure();
    var field2 = btn.closest(".cf-field") || field;
    var kind = btn.querySelector(".cf-kind");
    sheet.querySelector(".cf-eyebrow").textContent = kind ? kind.textContent : "";
    sheet.querySelector(".cf-title").textContent = field2.getAttribute("data-cf-title") || "";
    var badge = sheet.querySelector(".cf-badge");
    var bv = field2.getAttribute("data-cf-value") || "";
    badge.textContent = bv;
    badge.hidden = !bv;
    sheet.querySelector(".cf-foot-t").textContent = field2.getAttribute("data-cf-foot") || "";
    var text = sheet.querySelector(".cf-text");
    text.textContent = (body.textContent || "").trim();
    text.scrollTop = 0;
    sheet.hidden = false;
    document.documentElement.classList.add("cf-open");
    btn.setAttribute("aria-expanded", "true");
    cfLastBtn = btn;
    clearTimeout(cfTimer);
    cfLock();
    cfTimer = setTimeout(cfClose, CF_MS);
    try { sheet.querySelector(".cf-close").focus({ preventScroll: true }); } catch (err) { /* 老浏览器 */ }
  }

  /* 捕获阶段先拦下：既不触发展开卡折叠，也不让点击冒到卡片头部 */
  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest ? ev.target.closest(".cf-btn") : null;
    if (!btn) return;
    ev.preventDefault();
    /* 同一个节点（document）上还挂着卡片折叠的监听：必须 stopImmediatePropagation，
       只 stopPropagation 拦不住同节点的其它监听，展开卡会在点开吐司的瞬间被折起来。 */
    ev.stopImmediatePropagation();
    cfOpen(btn);
  }, true);

  document.addEventListener("keydown", function (ev) {
    /* Esc 走同一道 350ms 锁（2026-12-08 #12）：浮层刚开、或刚收起那一下的连按，
       不再被同一次按键连锁关掉（和点击的 cfLocked() 同一口径） */
    if (ev.key === "Escape" && !cfLocked()) cfClose();
  });

  initFiltersFromURL();   /* ?q= / ?cat= / ?cost= … 链接打开即生效 */
  if (langBtn) langBtn.setAttribute("href", otherLangHref());
  render();   /* 首次渲染：分页、计数、语言徽标链接（页面已是单语，无需再切文案） */
  var hash = (location.hash || "").slice(1);
  if (hash === "expiring") hash = "closing";
  if (!showTab(hash)) applyBoard();
  openFromHash();
  /* 404 页的「站内搜索」指向 /#search：首页认这个 hash 直接开搜索弹窗。
     不走 ?q=，也不改任何默认筛选（?q= 现在会直接生效，但 404 这一下只是想打开搜索框）。 */
  if ((location.hash || "") === "#search") openModal();
  syncNav();
})();

/* 分类页小节快捷跳转条的滚动同步已搬到 assets/js/jump.js（2026-12-01）：
   分类页根本不加载 app.js，同一段逻辑留两处必然漂移，那正是「滚了不变色」的原因。 */
