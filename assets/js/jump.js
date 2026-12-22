/* 分类页小节快捷跳转条（2026-12-01）：点胶囊是原生锚点跳转（#sec-*），这里只做三件事：
     1. 滚动同步：把「当前所在小节」点亮成深绿胶囊（滚到哪一节亮哪一节，滚到底亮最后一节）；
     2. 横滑跟随：点亮的胶囊自动滚进可视区（scrollIntoView inline:nearest）；
     3. 溢出提示：横滑溢出时给 ul 打 .is-scroll，右端渐隐 + ••• 按钮，点 ••• 往右翻一屏，
        到末尾再点回到开头。
   只在有 .cat-jump 的分类页加载（见 scripts/build_site.py），首页与详情页不背这份 JS。 */
(function () {
  var bar = document.querySelector(".cat-jump");
  if (!bar) return;
  var ul = bar.querySelector("ul");
  var more = bar.querySelector(".cat-jump-more");
  var links = [].slice.call(bar.querySelectorAll(".cat-jump-a"));
  if (!ul || !links.length) return;

  var secs = links.map(function (a) {
    return document.getElementById(a.getAttribute("data-sec") || "");
  });
  var cur = -1;
  var ticking = false;

  /* ---------- 当前小节 → 胶囊高亮 ---------- */
  /* 只横滑 ul，绝不用 li.scrollIntoView()：scrollIntoView 会「中止」正在跑的整页平滑滚动，
     点胶囊后原生锚点还没滑到目标就被每次滚动帧的高亮逻辑打断（实测停在半路）。 */
  function revealPill(li) {
    if (!li || !ul) return;
    var r = li.getBoundingClientRect();
    var ur = ul.getBoundingClientRect();
    if (r.left >= ur.left - 1 && r.right <= ur.right + 1) return; /* 已完整可见 */
    var want = ul.scrollLeft + (r.left - ur.left) - Math.max(6, (ur.width - r.width) / 2);
    if (ul.scrollTo) ul.scrollTo({ left: Math.max(0, want), behavior: "smooth" });
    else ul.scrollLeft = Math.max(0, want);
  }

  function paint(i) {
    if (i === cur) return;
    cur = i;
    links.forEach(function (a, j) {
      var on = j === i;
      if (a.classList.contains("is-on") !== on) a.classList.toggle("is-on", on);
      if (on) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
    revealPill(links[i] && links[i].parentNode);
    syncFade();
  }

  function sync() {
    ticking = false;
    var line = bar.getBoundingClientRect().bottom + 12; // 小节顶部越过这条线就算「已到」
    var best = 0;
    for (var i = 0; i < secs.length; i++) {
      var s = secs[i];
      if (!s) continue;
      if (s.getBoundingClientRect().top - line <= 0) best = i;
      else break;
    }
    /* 到底：最后一段可能永远越不过那条线（页面不够长），直接点亮最后一节 */
    var doc = document.documentElement;
    if (window.innerHeight + window.pageYOffset >= (doc.scrollHeight || 0) - 4) {
      best = links.length - 1;
    }
    paint(best);
  }

  function onScroll() {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(sync);
  }

  /* ---------- 横滑溢出 → 右端渐隐 + ••• ---------- */
  /* 用「胶囊内容总宽 vs 条的整宽」判断要不要出 •••：不能拿 ul 的 scrollWidth 比，
     因为按钮一出现就把 ul 挤窄，会自己把自己判成溢出（永远回不去）。 */
  function contentWidth() {
    var w = 0;
    for (var i = 0; i < links.length; i++) {
      var li = links[i].parentNode;
      if (!li) continue;
      w += li.getBoundingClientRect().width + (i ? 5 : 0);
    }
    return w;
  }

  function syncFade() {
    /* 溢出判定用「胶囊内容总宽 vs 条的整宽」：不能拿 ul 的 scrollWidth 比，
       因为按钮一出现就把 ul 挤窄，会自己把自己判成溢出（永远回不去）。 */
    var contentW = contentWidth();
    var over = contentW > bar.clientWidth + 0.5;
    /* 是否已经滑到最右：用「内容总宽 − 已滑距离 − 可见宽」算剩余，留 6px 容差
       （安卓小数 DPR 下 scrollLeft / clientWidth 都是小数，取整会差 1–2px）。 */
    var gapRight = contentW - (ul.scrollLeft + ul.clientWidth);
    var atEnd = !over || gapRight <= 6;
    var atStart = !over || ul.scrollLeft <= 2;
    bar.classList.toggle("is-scroll", over);
    bar.classList.toggle("at-end", atEnd);
    bar.classList.toggle("at-start", atStart);
    if (more) {
      /* 滑到最右就把 ••• 整个收掉（Jun 135933：滑到最右后胶囊已全部露出，不该再留一个
         「回到开头」按钮），同时 CSS 的 .at-end 把右端渐隐一起关掉，
         最后一枚胶囊贴着条的右缘、后面的空隙归零。 */
      var show = over && !atEnd;
      if (more.hidden !== !show) more.hidden = !show;
      if (show) {
        more.setAttribute(
          "aria-label",
          document.documentElement.lang === "en" ? "More sections" : "向右看更多小节"
        );
      }
    }
  }

  /* ---------- 绑定 ---------- */
  links.forEach(function (a, i) {
    a.addEventListener("click", function () {
      paint(i); /* 点了就先变色，不等平滑滚动跑完 */
      syncFade();
    });
  });

  if (more) {
    more.addEventListener("click", function () {
      /* 只往右翻一屏；到最后它自己就隐藏了（不再兼任「回到开头」） */
      var left = ul.scrollLeft + Math.max(88, ul.clientWidth * 0.82);
      if (ul.scrollTo) ul.scrollTo({ left: left, behavior: "smooth" });
      else ul.scrollLeft = left;
      window.setTimeout(syncFade, 320);
    });
  }

  ul.addEventListener("scroll", function () {
    window.requestAnimationFrame(syncFade);
  }, { passive: true });
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", function () { onScroll(); syncFade(); });
  window.addEventListener("load", syncFade);

  syncFade();
  sync();
})();
