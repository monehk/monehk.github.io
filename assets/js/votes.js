/* 赞 / 踩：只拉一次票数填充显示，只乐观更新本卡数字，永不重排。
   契约见 docs/votes-api.md（schema 1）。 */
(function () {
  "use strict";

  var meta = document.querySelector('meta[name="dh-votes-base"]');
  var BASE = meta && meta.getAttribute("content");
  if (!BASE) return;

  var isEn = (document.documentElement.getAttribute("data-lang") || "zh") === "en";
  var LS_VID = "dh_vid";
  var LS_VOTES = "dh_votes";

  function randomVid() {
    var bytes = new Uint8Array(16);
    if (window.crypto && window.crypto.getRandomValues) {
      window.crypto.getRandomValues(bytes);
    } else {
      for (var i = 0; i < 16; i++) bytes[i] = Math.floor(Math.random() * 256);
    }
    return Array.prototype.map
      .call(bytes, function (b) {
        return ("0" + b.toString(16)).slice(-2);
      })
      .join("");
  }

  function readJson(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (e) {
      return fallback;
    }
  }

  function writeJson(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch (e) {
      /* 隐私模式 / 配额满：退化为单次会话内的乐观更新 */
    }
  }

  var vid = "";
  try {
    vid = localStorage.getItem(LS_VID) || "";
    if (!/^[0-9a-f]{32}$/.test(vid)) {
      vid = randomVid();
      localStorage.setItem(LS_VID, vid);
    }
  } catch (e) {
    vid = randomVid();
  }

  var myVotes = readJson(LS_VOTES, {}) || {};
  if (typeof myVotes !== "object" || Array.isArray(myVotes)) myVotes = {};

  /* 首页折叠卡的详情面板由 app.js 展开时才从 <template> 搬进文档，搬进来之后才存在
     这些 [data-vote] 节点，所以不缓存节点表：每次按需现查（几十个节点，querySelectorAll
     成本可忽），否则展开后的票数永远停在「–」、已投状态也不亮。 */
  function barsNow() {
    return Array.prototype.slice.call(document.querySelectorAll("[data-vote]"));
  }

  /* 首页的赞踩胶囊在折叠卡的 <template class="d-tpl"> 里，首屏 [data-vote] 可能一个都没有；
     这时直接 return 的话，展开后新搬进来的胶囊永远拿不到票数、点了也没反应。
     所以只在「既没有胶囊也没有待展开面板」的页面上才提前收工。 */
  if (!document.querySelector("[data-vote], template.d-tpl, body[data-details]")) return;  /* 2026-12-05：首页详情改为按需 fetch（body[data-details]） */

  var counts = {}; // id -> {up, down}

  function box(id) {
    return barsNow().filter(function (b) {
      return b.getAttribute("data-vote") === id;
    });
  }

  function setCount(id, up, down) {
    counts[id] = { up: Math.max(0, up), down: Math.max(0, down) };
    box(id).forEach(function (b) {
      var u = b.querySelector('[data-n="up"]');
      var d = b.querySelector('[data-n="down"]');
      if (u) u.textContent = String(counts[id].up);
      if (d) d.textContent = String(counts[id].down);
    });
  }

  /* 还不知道票数（首屏拉取失败 / 还没回来）时回滚用：把数字清空（不再放「–」，像坏掉，2026-12-04），
     不要留着一个自己刚点上、服务器没认的 +1。 */
  function clearCount(id) {
    delete counts[id];
    box(id).forEach(function (b) {
      var u = b.querySelector('[data-n="up"]');
      var d = b.querySelector('[data-n="down"]');
      if (u) u.textContent = "";
      if (d) d.textContent = "";
    });
  }

  /* 理由气泡的容器不再写进 HTML（首页 144 张卡就是 144 个空节点，DOM 数直接顶到 1.3 万
     上限），等真要显示理由时才建：只在 showWhy() 里调。 */
  function whyOf(bar) {
    var why = bar.querySelector(".vote-why");
    if (!why) {
      why = document.createElement("span");
      why.className = "vote-why";
      why.hidden = true;
      bar.appendChild(why);
    }
    return why;
  }

  function paintPressed(id) {
    var state = myVotes[id] || { v: 0, reason: "none" };
    box(id).forEach(function (b) {
      Array.prototype.forEach.call(b.querySelectorAll(".vb"), function (btn) {
        var v = Number(btn.getAttribute("data-v"));
        btn.setAttribute("aria-pressed", String(state.v === v));
      });
      var why = b.querySelector(".vote-why");
      if (why) {
        var open = state.v === -1 || (state.v === 1 && state.reason === "claimed");
        if (open) showWhy(b, state.v, state.reason);
        else {
          why.hidden = true;
          why.textContent = "";
        }
      }
    });
  }

  /* 后插进来的胶囊（首页展开卡从 <template> 搬详情）在这里补画一次：
     票数用已经拉到的 counts，已投状态用 myVotes。 */
  window.__dhVotes = window.__dhVotes || {};
  window.__dhVotes.paint = function (root) {
    Array.prototype.forEach.call((root || document).querySelectorAll("[data-vote]"), function (bar) {
      var id = bar.getAttribute("data-vote");
      var c = counts[id];
      if (c) {
        var u = bar.querySelector('[data-n="up"]');
        var d = bar.querySelector('[data-n="down"]');
        if (u) u.textContent = String(c.up);
        if (d) d.textContent = String(c.down);
      }
      var state = myVotes[id] || { v: 0 };
      Array.prototype.forEach.call(bar.querySelectorAll(".vb"), function (btn) {
        btn.setAttribute("aria-pressed", String(state.v === Number(btn.getAttribute("data-v"))));
      });
    });
  };

  var LABELS = isEn
    ? { claimed: "Got it", useless: "Useless", expired: "Expired", inaccurate: "Inaccurate", rateLimited: "Too many votes, try again later" }
    : { claimed: "已领到", useless: "没用", expired: "已失效", inaccurate: "信息不准", rateLimited: "投票太频繁，请稍后再试" };

  function showWhy(bar, v, reason) {
    var why = whyOf(bar);
    if (!why) return;
    var keys = v === 1 ? ["claimed"] : ["useless", "expired", "inaccurate"];
    why.textContent = "";
    keys.forEach(function (key) {
      var chip = document.createElement("button");
      chip.type = "button";
      chip.className = "vw" + (reason === key ? " on" : "");
      chip.setAttribute("data-reason", key);
      chip.textContent = LABELS[key];
      why.appendChild(chip);
    });
    why.hidden = false;
  }

  /* 服务端明确说被限流时才提示：其余失败（网络、忙、写失败）照旧静默回滚，不吓人。 */
  var LIMIT_CODES = { rate_limited: 1, id_rate_limited: 1, daily_limit: 1 };
  function isLimit(code) {
    return !!LIMIT_CODES[code];
  }
  function noteLimit(id) {
    box(id).forEach(function (bar) {
      var why = whyOf(bar);
      why.textContent = "";
      /* 不依赖 CSS：直接给一句灰字，4 秒后自己收回去 */
      var note = document.createElement("span");
      note.className = "vote-why-note";
      note.style.cssText = "font-size:11px;line-height:1.35;color:var(--ink-3,#8A8175)";
      note.textContent = LABELS.rateLimited;
      why.appendChild(note);
      why.hidden = false;
      clearTimeout(bar.__limitTimer);
      bar.__limitTimer = setTimeout(function () {
        var state = myVotes[id] || { v: 0, reason: "none" };
        if (state.v === 0) {
          why.hidden = true;
          why.textContent = "";
        } else {
          paintPressed(id);      /* 有票就把「已领到 / 已失效…」的小胶囊画回来 */
        }
      }, 4000);
    });
  }

  function optimistic(id, nextV) {
    var prev = myVotes[id] || { v: 0, reason: "none" };
    var c = counts[id] || { up: 0, down: 0 };
    var up = c.up;
    var down = c.down;
    if (prev.v === 1) up -= 1;
    if (prev.v === -1) down -= 1;
    if (nextV === 1) up += 1;
    if (nextV === -1) down += 1;
    setCount(id, up, down);
  }

  function post(id, v, reason, cb) {
    var body = JSON.stringify({
      schema: 1,
      type: "vote",
      id: id,
      vid: vid,
      v: v,
      reason: reason,
      lang: isEn ? "en" : "zh",
    });
    fetch(BASE, {
      method: "POST",
      mode: "cors",
      headers: { "Content-Type": "text/plain;charset=utf-8" },
      body: body,
    })
      .then(function (r) {
        return r.json();
      })
      .then(function (data) {
        cb(data && data.ok ? null : data, data);
      })
      .catch(function (err) {
        cb(err, null);
      });
  }

  function apply(id, v, reason, previous, beforeCounts) {
    if (v === 0) delete myVotes[id];
    else myVotes[id] = { v: v, reason: reason || "none" };
    writeJson(LS_VOTES, myVotes);
    paintPressed(id);
    post(id, v, reason || "none", function (err, data) {
      box(id).forEach(function (bar) { clearTimeout(bar.__busyTimer); bar.removeAttribute("aria-busy"); });
      if (err || !data) {
        // 失败就退回投票前的状态与本卡数字，避免显示一个服务器没有的票
        if (previous) myVotes[id] = previous;
        else delete myVotes[id];
        writeJson(LS_VOTES, myVotes);
        paintPressed(id);
        if (beforeCounts) setCount(id, beforeCounts.up, beforeCounts.down);
        else clearCount(id);
        if (data && isLimit(data.error)) noteLimit(id);
        return;
      }
      if (typeof data.up === "number" && typeof data.down === "number") {
        setCount(id, data.up, data.down);
      }
    });
  }

  document.addEventListener("click", function (ev) {
    var chip = ev.target.closest ? ev.target.closest(".vote-why .vw") : null;
    if (chip) {
      var bar = chip.closest("[data-vote]");
      if (!bar) return;
      ev.preventDefault();
      var id = bar.getAttribute("data-vote");
      var state = myVotes[id] || { v: 0 };
      var reason = chip.getAttribute("data-reason");
      if (state.v !== 1 && state.v !== -1) return;
      myVotes[id] = { v: state.v, reason: reason };
      writeJson(LS_VOTES, myVotes);
      paintPressed(id);
      post(id, state.v, reason, function (err, data) {
        if (!err && data && typeof data.up === "number") setCount(id, data.up, data.down);
        else if (data && isLimit(data.error)) noteLimit(id);
      });
      return;
    }

    var btn = ev.target.closest ? ev.target.closest(".vb") : null;
    if (!btn) return;
    var host = btn.closest("[data-vote]");
    if (!host) return;
    ev.preventDefault();
    var dealId = host.getAttribute("data-vote");
    var v = Number(btn.getAttribute("data-v"));
    if (v !== 1 && v !== -1) return;
    /* 请求在途时整条投票条 aria-busy=true：连点（同一颗或下一颗）直接丢掉，
       不会再发第二次 POST 变成「投了又撤」（2026-12-07 #16）。响应回来由 apply 清掉。 */
    if (host.getAttribute("aria-busy") === "true") return;
    host.setAttribute("aria-busy", "true");
    /* 网络一直不回（不报错也不超时）时 12 秒后自己解锁，别让按钮永久点不动 */
    clearTimeout(host.__busyTimer);
    host.__busyTimer = setTimeout(function () { host.removeAttribute("aria-busy"); }, 12000);
    var previous = myVotes[dealId] ? { v: myVotes[dealId].v, reason: myVotes[dealId].reason } : null;
    var nextV = previous && previous.v === v ? 0 : v;
    var beforeCounts = counts[dealId] ? { up: counts[dealId].up, down: counts[dealId].down } : null;
    optimistic(dealId, nextV);
    apply(dealId, nextV, "none", previous, beforeCounts);
    if (nextV === -1 || nextV === 1) showWhy(host, nextV, "none");
  });

  // 只拉一次票数；失败就保持「–」，不阻塞页面
  fetch(BASE + "?r=votes&_=" + Date.now(), { cache: "no-store" })
    .then(function (r) {
      return r.json();
    })
    .then(function (data) {
      if (!data || data.schema !== 1 || !data.items) return;
      Object.keys(data.items).forEach(function (id) {
        var pair = data.items[id];
        if (Array.isArray(pair) && pair.length >= 2) {
          counts[id] = { up: Number(pair[0]) || 0, down: Number(pair[1]) || 0 };
        }
      });
      barsNow().forEach(function (bar) {
        var id = bar.getAttribute("data-vote");
        var c = counts[id] || { up: 0, down: 0 };
        var u = bar.querySelector('[data-n="up"]');
        var d = bar.querySelector('[data-n="down"]');
        if (u) u.textContent = String(c.up);
        if (d) d.textContent = String(c.down);
        paintPressed(id);
      });
    })
    .catch(function () {
      /* 离线 / GAS 不可达：票数保持「–」，按钮仍可点（乐观更新） */
    });
})();
