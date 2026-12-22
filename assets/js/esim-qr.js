/* eSIM 激活码 / LPA → 站内风格二维码（2026-12-08）
 *
 * 纯前端、零上传：激活码只在浏览器里拼、在 canvas 上画，页面不发任何请求
 * （「全部下载 ZIP」时才按需加载本地打包的 jszip.min.js）。
 * 二维码矩阵来自本地 assets/js/qrcode.js（qrcode-generator 1.4.4，MIT），
 * 像素由这里自绘：深棕橙圆角模块 + 品牌橙定位角 + 米白底 + 可选底注 + 站名 + 批量编号。
 *
 * 两种模式：
 *   eSIM 模式（默认）：SM-DP+ 地址 + 激活码 → LPA:1$地址$激活码；批量能从不规整文字里挑码。
 *   普通模式：任意文字 / 链接直接变二维码；批量每行一条，空行跳过。
 * 页面结构由 build_site.esim_qr_html 生成，参数来自指南 frontmatter（data-max / data-cols / 三色）。
 */
(function () {
  'use strict';

  var MAX_HISTORY = 5;
  var HIST_KEY = 'esimqr:history:v2';

  var T = {
    zh: {
      need_both: '请填好 SM-DP+ 地址和激活码，或者直接粘贴完整的 LPA 字符串。',
      bad_lpa: 'LPA 字符串格式不对，应形如 LPA:1$地址$激活码。',
      bad_addr: 'SM-DP+ 地址看着不像域名，例如 example.com。',
      bad_code: '激活码太短了，至少 6 位（可以带连字符）。',
      need_text: '先写点要变成二维码的文字或链接。',
      ok_single: '已生成。装 eSIM 用另一台设备扫；同一台手机可以长按图片识别。',
      empty_bulk: '先粘贴一段文字：eSIM 模式要 LPA 串或「地址 + 激活码」。',
      empty_plain: '先把要转成二维码的文字按行粘贴进来（空行会跳过）。',
      none: '没识别到激活码。可以直接粘贴 LPA:1$…$… 这样的完整字符串。',
      found: '识别到 {n} 条，下面可以直接改地址、激活码和文字，删掉不要的行再生成。',
      found_plain: '读到 {n} 行，空行已跳过；删掉不要的行再生成。',
      over: '识别到 {n} 条，每次最多生成 {max} 条：清单照列全部，本次只生成前 {max} 条。',
      generated: '已生成 {n} 条（编号 QR_01 起，与上面清单的行号一致）。',
      no_rows: '清单是空的，先识别或手动填一条。',
      no_rows_plain: '清单是空的，先贴入内容或手动填一行。',
      bulk: '把商家发来的文字整段贴进来',
      bulk_plain: '每行一条内容（空行自动跳过）',
      list_tip: '识别出来的清单可以直接改：地址、激活码、文字都能动；删掉不要的行再生成。',
      list_tip_plain: '清单可以直接改：内容和底注文字都能动；删掉不要的行再生成。',
      dup_merged: '另有 {d} 处与前面的码完全相同，已合并成一条。',
      no_addr: '清单里的码还没有 SM-DP+ 地址，补上地址再生成。',
      no_addr_n: '有 {n} 条缺 SM-DP+ 地址，没有生成。',
      zip_none: '还没有生成的二维码，先生成再打包下载。',
      downloading: '正在打包 {n} 张 PNG…',
      copied: '已复制。',
      copy_fail: '复制没成功，手动选中文字复制吧。',
      saved: '图片已保存。',
      mode_switched: '已切到{mode}。',
      hist: '上次生成的码',
      hist_use: '重新打开',
      hist_dl: '存图',
      dl_one: '保存图片',
      copy_one: '复制',
      share: '分享',
      row_text: '每行一条',
      v2_idle: '还没识别到激活码',
      v2_none: '没找到 LPA 激活码，格式应为 LPA:1$地址$激活码',
      v2_found: '识别到 <b>{n}</b> 条',
      v2_will: '将生成 <b>{n}</b> 张',
      v2_capped: '，一次最多 {max} 条，超出部分不生成',
      v2_cut: '；有一条码疑似被换行截断，请检查完整码',
      v2_nomid: '；有码缺匹配 ID，已跳过',
      v2_pair: '地址和激活码要一起填',
      v2_copied: '已复制',
      v2_copy: '复制',
      v2_host: 'SM-DP+ 地址',
      v2_code: '激活码',
      v2_full: '完整',
      v2_content: '内容',
      v2_confirm: '这条需要确认码，扫码后按运营商给的确认码输入。',
      v2_dlpng: '下载 PNG',
      v2_count: '共 {n} 张',
      v2_toolong: '内容太长，放不进一个二维码',
      v2_fail: '生成失败：',
      v2_copy_content: '复制内容',
      v2_nopaste: '浏览器不支持一键粘贴，请长按输入框粘贴',
      v2_nopaste2: '没有剪贴板权限，请长按输入框粘贴',
      v2_theme_brick: '橙（默认）',
      v2_theme_ink: '焦糖',
      v2_theme_sea: '墨'
    },
    en: {
      need_both: 'Fill in both the SM-DP+ address and the activation code, or paste a full LPA string.',
      bad_lpa: 'That LPA string is malformed: it should look like LPA:1$address$code.',
      bad_addr: 'That SM-DP+ address does not look like a domain, e.g. example.com.',
      bad_code: 'The activation code is too short: at least 6 characters, hyphens allowed.',
      need_text: 'Type the text or link you want as a QR code first.',
      ok_single: 'Done. Scan it from another device, or touch and hold the image on this phone.',
      empty_bulk: 'Paste some text first: eSIM mode needs LPA strings or an address plus code.',
      empty_plain: 'Paste the lines you want as QR codes first; blank lines are skipped.',
      none: 'No activation data found. Paste the complete LPA:1$…$… string instead.',
      found: '{n} found. Edit the address, code or caption below, delete rows you do not need, then generate.',
      found_plain: '{n} lines read, blank lines skipped. Delete what you do not need, then generate.',
      over: '{n} found, but each run makes at most {max}: all are listed, the first {max} are generated.',
      generated: '{n} generated, numbered QR_01 upwards to match the list above.',
      no_rows: 'The list is empty: detect again or add a row by hand.',
      no_rows_plain: 'The list is empty: paste the lines or add one by hand.',
      bulk: 'Paste the whole message from your seller',
      bulk_plain: 'One item per line (blank lines are skipped)',
      list_tip: 'Edit anything in the list: address, code or caption. Delete the rows you do not need, then generate.',
      list_tip_plain: 'Edit anything here: the text and caption. Delete the rows you do not need, then generate.',
      dup_merged: 'Merged into one row: {d} identical repeat(s) of an earlier code.',
      no_addr: 'Those codes have no SM-DP+ address yet: fill it in, then generate.',
      no_addr_n: '{n} rows have no SM-DP+ address and were skipped.',
      zip_none: 'Nothing generated yet. Generate the codes first.',
      downloading: 'Packing {n} PNGs…',
      copied: 'Copied.',
      copy_fail: 'Copying failed: select the text and copy it by hand.',
      saved: 'Image save started.',
      mode_switched: 'Switched to {mode}.',
      hist: 'Recently generated',
      hist_use: 'Open again',
      hist_dl: 'Save',
      dl_one: 'Save image',
      copy_one: 'Copy',
      share: 'Share',
      row_text: 'one per line',
      v2_idle: 'Nothing detected yet',
      v2_none: 'No LPA code found — it should look like LPA:1$address$code',
      v2_found: '<b>{n}</b> code(s) found',
      v2_will: '<b>{n}</b> card(s) will be made',
      v2_capped: ', {max} max per run, the rest is skipped',
      v2_cut: '; one code looks cut off by a line break — please check it',
      v2_nomid: '; a code with no matching ID was skipped',
      v2_pair: 'Fill in both the address and the activation code',
      v2_copied: 'Copied',
      v2_copy: 'Copy',
      v2_host: 'SM-DP+ address',
      v2_code: 'Code',
      v2_full: 'Full',
      v2_content: 'Content',
      v2_confirm: 'This one needs a confirmation code: scan, then enter the code your carrier sends.',
      v2_dlpng: 'Download PNG',
      v2_count: '{n} card(s)',
      v2_toolong: 'Too much content for a single QR code',
      v2_fail: 'Could not draw it: ',
      v2_copy_content: 'Copy text',
      v2_nopaste: 'This browser cannot read the clipboard: press and hold the box to paste',
      v2_nopaste2: 'No clipboard permission: press and hold the box to paste',
      v2_theme_brick: 'Orange (default)',
      v2_theme_ink: 'Caramel',
      v2_theme_sea: 'Ink'
    }
  };

  function langOf(root) { return (root.getAttribute('data-lang') || 'zh') === 'en' ? 'en' : 'zh'; }
  function t(root, key, fmt) {
    var s = (T[langOf(root)] || T.zh)[key] || key;
    if (fmt) for (var k in fmt) if (Object.prototype.hasOwnProperty.call(fmt, k)) s = s.split('{' + k + '}').join(fmt[k]);
    return s;
  }
  function num(root, attr, dflt) {
    var v = parseInt(root.getAttribute(attr) || '', 10);
    return isNaN(v) || v <= 0 ? dflt : v;
  }
  function color(root, attr, dflt) {
    var v = String(root.getAttribute(attr) || '').trim();
    return /^#[0-9a-fA-F]{6}$/.test(v) ? v : dflt;
  }
  function q(sel, root) { return (root || document).querySelector(sel); }
  function qa(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function field(root, name) { return q('[data-f="' + name + '"]', root); }
  function val(root, name) { var el = field(root, name); return el ? String(el.value || '').trim() : ''; }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function qrLabel(i) { return 'QR_' + pad2(i + 1); }

  /* ---------------------------------------------------------------- 二维码矩阵 */
  /* qrcode-generator 自带的 stringToBytes 是按 UTF-16 码位截成 1 字节，中文会编成错内容；
     这里换成 UTF-8 编码（只影响本站页面加载的这个实例，非 ASCII 文本才用得上）。 */
  function utf8Bytes(s) {
    var out = [], i, c;
    for (i = 0; i < s.length; i++) {
      c = s.charCodeAt(i);
      if (c < 0x80) out.push(c);
      else if (c < 0x800) out.push(0xc0 | (c >> 6), 0x80 | (c & 0x3f));
      else if (c < 0xd800 || c >= 0xe000) {
        out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
      } else {
        i++;
        c = 0x10000 + (((c & 0x3ff) << 10) | (s.charCodeAt(i) & 0x3ff));
        out.push(0xf0 | (c >> 18), 0x80 | ((c >> 12) & 0x3f), 0x80 | ((c >> 6) & 0x3f), 0x80 | (c & 0x3f));
      }
    }
    return out;
  }

  function matrixOf(text) {
    if (window.qrcode && window.qrcode.stringToBytes !== utf8Bytes) window.qrcode.stringToBytes = utf8Bytes;
    var qq = window.qrcode(0, 'M');   // 0 = 自动版本；M 级纠错
    qq.addData(text, 'Byte');
    qq.make();
    var n = qq.getModuleCount();
    var rows = [];
    for (var r = 0; r < n; r++) {
      var row = [];
      for (var c = 0; c < n; c++) row.push(qq.isDark(r, c) ? 1 : 0);
      rows.push(row);
    }
    return { n: n, rows: rows };
  }

  function roundRect(ctx, x, y, w, h, r) {
    r = Math.max(0, Math.min(r, w / 2, h / 2));
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function inFinder(r, c, n) {
    return (r < 7 && c < 7) || (r < 7 && c >= n - 7) || (r >= n - 7 && c < 7);
  }

  /* 模块圆角比例（× 模块边长）：0.5 = 圆形。验收脚本会扫不同半径看 cv2 能不能解码。 */
  var RAD = 0.5;
  /* 静区（模块数）与卡片内边距（× 模块边长）：两者一起决定码四周留多少米白，
     cv2 的自适应阈值对留白敏感，验收脚本会扫这组参数。 */
  var QUIET = 4;
  var PAD_MUL = 2.0;
  /* 定位角三层的圆角（× 模块边长）：外框 / 镂空 / 内芯 */
  var FINDER = [0.5, 0.35, 0.2];   // 定位角外框 / 镂空 / 内芯的圆角（× 模块边长）
  /* 圆角不能太大：实测 1.2 以上的定位角圆角会让 cv2.QRCodeDetector 解不出来，
     0.5 既能看出圆角、又稳过解码（见 qs-verify/ 下的验收记录）。 */

  /* 一张卡片：米白底 + 圆角模块 + 橙色定位角 + 可选编号 / 底注 / 站名。
     label 是批量编号（QR_01…），画在卡片左上角、二维码静区之外，不压码。 */
  function drawCard(canvas, text, caption, target, col, label) {
    var m = matrixOf(text);
    var n = m.n, quiet = QUIET;
    var cell = Math.max(4, Math.floor(target / (n + quiet * 2)));
    var qr = (n + quiet * 2) * cell;
    var pad = Math.round(cell * PAD_MUL);
    /* 底注与站名字号（× 模块边长）。2026-12-08 站长：卡片文字偏小——
       底注上调约 45%（1.2 → 1.75），水印同比小幅上调（0.92 → 1.1）但不抢码面。
       capH / brandH 跟着字号走，卡片总高变大；3 列网格里 canvas 走 width:100%，不会被拉变形。*/
    var fs = Math.max(16, Math.round(cell * 1.75));
    var capH = caption ? Math.round(fs * 1.75) : 0;
    var brandFs = Math.max(12, Math.round(cell * 1.1));
    var brandH = Math.round(brandFs * 2.1);
    var labelFs = Math.max(12, Math.round(cell * 0.95));
    var labelH = label ? Math.round(labelFs * 1.9) : 0;
    var W = qr + pad * 2, H = qr + pad * 2 + capH + brandH + labelH;
    canvas.width = W;
    canvas.height = H;
    var ctx = canvas.getContext('2d');
    ctx.fillStyle = col.bg;
    ctx.fillRect(0, 0, W, H);

    var ox = pad + quiet * cell, oy = pad + labelH + quiet * cell;
    ctx.fillStyle = col.dark;
    for (var r = 0; r < n; r++) {
      for (var c2 = 0; c2 < n; c2++) {
        if (!m.rows[r][c2] || inFinder(r, c2, n)) continue;
        roundRect(ctx, ox + c2 * cell, oy + r * cell, cell, cell, cell * RAD);
        ctx.fill();
      }
    }
    // 三个定位角：橙色圆角外框 + 米白镂空 + 深棕橙实心内芯
    var corners = [[0, 0], [0, n - 7], [n - 7, 0]];
    for (var i = 0; i < corners.length; i++) {
      var x = ox + corners[i][1] * cell, y = oy + corners[i][0] * cell;
      ctx.fillStyle = col.accent;
      roundRect(ctx, x, y, 7 * cell, 7 * cell, cell * FINDER[0]);
      ctx.fill();
      ctx.fillStyle = col.bg;
      roundRect(ctx, x + cell, y + cell, 5 * cell, 5 * cell, cell * FINDER[1]);
      ctx.fill();
      ctx.fillStyle = col.dark;
      roundRect(ctx, x + 2 * cell, y + 2 * cell, 3 * cell, 3 * cell, cell * FINDER[2]);
      ctx.fill();
    }

    var family = '"PingFang SC","Noto Sans SC","Microsoft YaHei",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif';
    if (label) {
      // 编号徽标：左上角，橙色实底 + 米白字，与清单行号一致（QR_01 = 第 1 条）
      ctx.font = '700 ' + labelFs + 'px ' + family;
      var tw = ctx.measureText(label).width;
      var bx = pad * 0.75, by = labelH * 0.2, bh = labelFs * 1.45;
      ctx.fillStyle = col.accent;
      roundRect(ctx, bx, by, tw + labelFs * 0.9, bh, bh / 2);
      ctx.fill();
      ctx.fillStyle = col.bg;
      ctx.textAlign = 'left';
      ctx.textBaseline = 'middle';
      ctx.fillText(label, bx + labelFs * 0.45, by + bh / 2 + labelFs * 0.04);
    }
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    if (caption) {
      ctx.fillStyle = col.dark;
      ctx.font = '600 ' + fs + 'px ' + family;
      var maxW = W - pad * 2;
      var txt = caption;
      if (ctx.measureText(txt).width > maxW) {
        while (txt.length > 2 && ctx.measureText(txt + '…').width > maxW) txt = txt.slice(0, -1);
        txt += '…';
      }
      ctx.fillText(txt, W / 2, pad + labelH + qr + capH * 0.5);
    }
    ctx.fillStyle = 'rgba(154,74,16,.62)';
    ctx.font = '600 ' + brandFs + 'px ' + family;
    ctx.fillText('CLMOW.com', W / 2, pad + labelH + qr + capH + brandH * 0.42);
    return { w: W, h: H };
  }

  /* ---------------------------------------------------------------- 解析（2026-12-09 新页面）
     按站长给的 HTML 原型落地：比旧版耐脏得多——NFKC 归一化（全角 ＄ ：）、零宽字符 / 方向控制符、
     软连字符、HTML 实体与 %24 编码的 $、LPA: 前缀可缺省、LPA:1$host$mid$oid$1 变体，
     还有「SM-DP+ 地址 + 激活码」分开写成对出现时的退路。上限 30 条只在内部管，页面不给用户选数量。 */
  var V2MAX = 30;

  /* 文本清洗：全角/实体/URL 编码、零宽与方向控制符、软连字符（2026-12-09 站长的原型解析思路） */
  function v2clean(raw) {
    var s = String(raw || '');
    try { s = s.normalize('NFKC'); } catch (e) { /* 老浏览器没有 normalize：跳过，后面照样兜 */ }
    s = s.replace(/[\u200B-\u200F\u2028\u2029\u202A-\u202E\u2060-\u2064\uFEFF\u00AD]/g, '');
    s = s.replace(/&#0*36;|&#x0*24;|&dollar;/gi, '$')
         .replace(/&#0*58;|&#x0*3a;|&colon;/gi, ':')
         .replace(/%24/gi, '$').replace(/%3A/gi, ':');
    s = s.replace(/[\u00A0\u3000]/g, ' ');
    s = s.replace(/[＄﹩]/g, '$').replace(/[：﹕]/g, ':');
    return s;
  }

  /* 按 $ 分词解析（2026-12-09 修原型 P0）：
     原型的 MID 正则遇到空格 / 折行 / 点号就地把 matching ID 截断，生成一张「能扫但激活必败」的码，
     界面上还显示「识别到 1 条」。这里改成：定位到 1$ 之后，按 $ 切 token，
     token 里的空格、制表、不换行空格直接删掉（复制邮件带入的干扰），遇到换行就结束这个 token；
     matching ID 之后若紧接着还有字母数字（说明被截断了）就标出来让界面提示，绝不静默吞掉。 */
  var V2_HOST_OK = /^(?:[A-Za-z0-9](?:[A-Za-z0-9\-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}$/;

  function v2parseEsim(raw) {
    var s = v2clean(raw);
    /* 行尾连字符折行先接上：ABCD-1234-\nEFGH → ABCD-1234-EFGH */
    s = s.replace(/-[ \t]*\r?\n[ \t]*(?=[A-Za-z0-9])/g, '-');
    var items = [], seen = {}, total = 0, cut = 0, skipMid = 0;

    function push(host, mid, oid, confirm) {
      host = String(host || '').toLowerCase().replace(/\.+$/, '');
      mid = String(mid || '').replace(/\.+$/, '');
      if (!host || !V2_HOST_OK.test(host)) return;
      if (!mid) { skipMid++; return; }                       // P2-1：没有匹配 ID 就不生成
      var code = 'LPA:1$' + host + '$' + mid + (oid ? '$' + oid : '') + (confirm ? '$1' : '');
      var key = host + '\u0000' + mid;                        // P2-2：mid 大小写敏感，不合并
      if (seen[key]) return;
      seen[key] = 1;
      total++;
      if (items.length < V2MAX) items.push({ code: code, host: host, mid: mid, confirm: !!confirm, cut: false });
    }

    var re = /(?:LPA\s*:\s*)?1\s*\$/gi, m;
    while ((m = re.exec(s))) {
      var p = re.lastIndex, toks = [], cur = '', endedByNewline = false, q = p;
      for (; q < s.length && toks.length < 4; q++) {
        var ch = s.charAt(q);
        if (ch === '$') { toks.push(cur); cur = ''; continue; }
        if (ch === '\n' || ch === '\r') { endedByNewline = true; break; }
        if (ch === ' ' || ch === '\t') continue;
        if (!/[A-Za-z0-9._\-]/.test(ch)) break;
        cur += ch;
      }
      if (cur) toks.push(cur);
      var tail = toks.slice(2).filter(function (x) { return x !== ''; });
      var oid = '', confirm = false;
      for (var i2 = 0; i2 < tail.length; i2++) {
        if (tail[i2] === '1') confirm = true;                 // P1-3：$1 确认码标志保留
        else if (/^[0-9]+(?:\.[0-9]+)+$/.test(tail[i2])) oid = tail[i2];
      }
      var before = items.length;
      push(toks[0], toks[1], oid, confirm);
      /* 截断判定：token 是被换行打断的，下一行开头还是字母数字 → 疑似被截断 */
      if (endedByNewline && items.length > before) {
        var rest = s.slice(q).replace(/^\s+/, '');
        if (/^[A-Za-z0-9._\-]/.test(rest) && !/^(?:LPA\s*:\s*)?1\s*\$/i.test(rest.slice(0, 12))) {
          cut++;
          items[items.length - 1].cut = true;
        }
      }
      re.lastIndex = p;
    }

    /* 退路：「SM-DP+ 地址：xxx / 激活码：yyy」分开写（原型也认这种） */
    if (!items.length) {
      var hosts = [], codes = [], mm;
      var reH = /(?:SM-?DP\+?|SMDP\+?|SM-DP\s*plus)\s*(?:地址|服务器|address|server)?\s*[:=\-]?\s*([A-Za-z0-9][A-Za-z0-9.\-]*\.[A-Za-z]{2,})/gi;
      var reC = /(?:激活码|激活代碼|激活代码|activation\s*code|matching\s*id)\s*[:=\-]?\s*([A-Za-z0-9][A-Za-z0-9\-_]{3,})/gi;
      while ((mm = reH.exec(s))) hosts.push(mm[1]);
      while ((mm = reC.exec(s))) codes.push(mm[1]);
      var n2 = Math.min(hosts.length, codes.length);
      for (var i3 = 0; i3 < n2; i3++) push(hosts[i3], codes[i3], '', false);
    }
    return { items: items, total: total, capped: total > V2MAX, cut: cut, skipMid: skipMid };
  }

  function v2parsePlain(raw, perLine) {
    var s = String(raw || '').replace(/[\u200B-\u200D\u2060\uFEFF]/g, '');
    var list = perLine
      ? s.split(/\r?\n/).map(function (x) { return x.trim(); }).filter(Boolean)
      : (s.trim() ? [s.replace(/^\s+|\s+$/g, '')] : []);
    var seen = {}, out = [], total = 0;
    list.forEach(function (x) {
      /* 每行一张时不去重：想打印 3 份同样的码是正当需求（原型 P2-3） */
      if (!perLine) { if (seen[x]) return; seen[x] = 1; }
      total++;
      if (out.length < V2MAX) out.push({ code: x });
    });
    return { items: out, total: total, capped: total > V2MAX };
  }

  /* 二维码矩阵（UTF-8 字节，纠错级别由调用方给） */
  function v2matrix(text, ecc) {
    if (window.qrcode && window.qrcode.stringToBytesFuncs && window.qrcode.stringToBytesFuncs['UTF-8']) {
      window.qrcode.stringToBytes = window.qrcode.stringToBytesFuncs['UTF-8'];
    } else if (window.qrcode && window.qrcode.stringToBytes !== utf8Bytes) {
      window.qrcode.stringToBytes = utf8Bytes;
    }
    var qq = window.qrcode(0, ecc || 'M');
    qq.addData(text, 'Byte');
    qq.make();
    var n = qq.getModuleCount(), rows = [], r, c;
    for (r = 0; r < n; r++) {
      var row = [];
      for (c = 0; c < n; c++) row.push(qq.isDark(r, c) ? 1 : 0);
      rows.push(row);
    }
    return { n: n, rows: rows };
  }

  /* ---------------------------------------------------------------- 两张卡面（2026-12-09 站长新设计）
     eSIM 卡：站长发来的卡面设计稿（1254×1254，二维码区留白）当底图，圆点码 + 橙色定位角画上去，
     底部信息条写「套餐名 | 有效期」。qy/qs 特意留够静区：码下沿到信息条 ≥ 4 个模块。
     普通模式：站内配色的方形卡（1080），三套配色照原型。 */
  var V2FONT = '"Nunito","Varela Round","Arial Rounded MT Bold","PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans CJK SC",system-ui,sans-serif';
  var V2CARD = {
    size: 1254,
    qx: 282, qy: 40, qs: 690,       // 码面：690/33 ≈ 20.9 px/模块；下沿 730 到信息条 816 = 86 px ≈ 4 个模块
    dot: '#8F3C02', ring: '#EE8208', gap: '#FFF8EA', eye: '#8F3C02',
    barX: 110, barW: 900, barY: 871, ink: '#6B2900', sep: '#B06A2A'
  };

  function v2fitText(ctx, str, weight, size, maxW) {
    var s = size;
    while (s > 14) {
      ctx.font = weight + ' ' + s + 'px ' + V2FONT;
      if (ctx.measureText(str).width <= maxW) break;
      s -= 1;
    }
    return s;
  }
  function v2cutText(ctx, str, weight, size, limit) {
    ctx.font = weight + ' ' + size + 'px ' + V2FONT;
    if (ctx.measureText(str).width <= limit) return str;
    while (str.length > 1 && ctx.measureText(str + '…').width > limit) str = str.slice(0, -1);
    return str + '…';
  }

  /* eSIM 卡：底图 + 圆点码 + 底部信息条（套餐名 | 有效期或备注） */
  function v2drawEsim(ctx, payload, label, tpl) {
    var W = V2CARD.size, C = V2CARD;
    ctx.clearRect(0, 0, W, W);
    if (tpl && tpl.naturalWidth) ctx.drawImage(tpl, 0, 0, W, W);
    var g = v2matrix(payload, 'Q'), n = g.n, m = C.qs / n, x0 = C.qx, y0 = C.qy, r, c;
    ctx.fillStyle = C.dot;
    for (r = 0; r < n; r++) {
      for (c = 0; c < n; c++) {
        if (!g.rows[r][c] || inFinder(r, c, n)) continue;
        ctx.beginPath();
        ctx.arc(x0 + (c + 0.5) * m, y0 + (r + 0.5) * m, m * 0.45, 0, Math.PI * 2);
        ctx.fill();
      }
    }
    [[0, 0], [0, n - 7], [n - 7, 0]].forEach(function (p) {
      var fx = x0 + p[1] * m, fy = y0 + p[0] * m;
      ctx.fillStyle = C.ring;
      roundRect(ctx, fx, fy, 7 * m, 7 * m, m * 1.3); ctx.fill();
      ctx.fillStyle = C.gap;
      roundRect(ctx, fx + m, fy + m, 5 * m, 5 * m, m * 0.8); ctx.fill();
      ctx.fillStyle = C.eye;
      roundRect(ctx, fx + 2 * m, fy + 2 * m, 3 * m, 3 * m, m * 0.55); ctx.fill();
    });

    var t = String((label && label.title) || '').trim();
    var sub = String((label && label.sub) || '').trim();
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';
    ctx.fillStyle = C.ink;
    if (!t && !sub) t = 'eSIM';
    var sep = (t && sub) ? 30 : 0, maxW = C.barW;
    var ts = 50, ss = 40, tw = 0, sw = 0;
    function meas() {
      ctx.font = '800 ' + ts + 'px ' + V2FONT; tw = t ? ctx.measureText(t).width : 0;
      ctx.font = '600 ' + ss + 'px ' + V2FONT; sw = sub ? ctx.measureText(sub).width : 0;
    }
    meas();
    while (tw + sw + sep * 2 > maxW && ts > 40) { ts -= 2; ss = Math.max(32, Math.round(ts * 0.8)); meas(); }
    if (tw + sw + sep * 2 > maxW) {
      if (sub) { sub = v2cutText(ctx, sub, '600', ss, Math.max(maxW * 0.38, maxW - tw - sep * 2)); meas(); }
      if (t && tw + sw + sep * 2 > maxW) { t = v2cutText(ctx, t, '800', ts, maxW - sw - sep * 2); meas(); }
    }
    var total = tw + sw + sep * 2, x = C.barX + (maxW - total) / 2, y = C.barY;
    if (t) { ctx.font = '800 ' + ts + 'px ' + V2FONT; ctx.fillText(t, x, y + 2); x += tw; }
    if (t && sub) {
      ctx.fillStyle = C.sep;
      roundRect(ctx, x + sep - 2, y - ts * 0.42, 4, ts * 0.84, 2); ctx.fill();
      ctx.fillStyle = C.ink;
      x += sep * 2;
    }
    if (sub) { ctx.font = '600 ' + ss + 'px ' + V2FONT; ctx.fillText(sub, x, y + 2); }
  }

  /* 普通模式：站内配色的方形卡，三套配色（照原型） */
  var V2THEMES = {
    brick: { name: '橙', top: '#FFEAD9', bg: '#FAF4EC', card: '#FFFDFB', ink: '#29231F', eye: '#E06D0E', accent: '#F38020', mute: '#6E6259', tagBg: '#FFEAD9', tagInk: '#9A4A10' },
    ink:   { name: '焦糖', top: '#F4EADF', bg: '#FAF4EC', card: '#FFFDFB', ink: '#9A4A10', eye: '#F38020', accent: '#F38020', mute: '#7A5A3E', tagBg: '#F4EADF', tagInk: '#9A4A10' },
    sea:   { name: '墨', top: '#F4EADF', bg: '#FAF4EC', card: '#FFFDFB', ink: '#29231F', eye: '#29231F', accent: '#F38020', mute: '#6E6259', tagBg: '#F4EADF', tagInk: '#29231F' }
  };
  function v2drawPlain(ctx, payload, opt) {
    var W = 1080, th = V2THEMES[opt.theme] || V2THEMES.brick;
    var cap = String(opt.caption || '').trim(), tag = String(opt.tag || '').trim();
    var logo = opt.logo;   /* 宣传横幅（绵羊 + CLMOW.com），普通模式也带上 */
    ctx.clearRect(0, 0, W, W);
    var gr = ctx.createLinearGradient(0, 0, 0, W);
    gr.addColorStop(0, th.top); gr.addColorStop(0.55, th.bg); gr.addColorStop(1, th.bg);
    ctx.fillStyle = gr; ctx.fillRect(0, 0, W, W);
    var cx = 90, cy = 70, cw = 900, ch = 940;
    ctx.save();
    ctx.shadowColor = 'rgba(28,25,23,.16)'; ctx.shadowBlur = 48; ctx.shadowOffsetY = 18;
    ctx.fillStyle = th.card; roundRect(ctx, cx, cy, cw, ch, 44); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = '#EFE4D8'; ctx.lineWidth = 2;
    roundRect(ctx, cx + 1, cy + 1, cw - 2, ch - 2, 43); ctx.stroke();
    var top = cy + 46;
    if (tag) {
      ctx.font = '800 30px ' + V2FONT; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
      var tw0 = ctx.measureText(tag).width, ph = 50, pw = tw0 + 44;
      ctx.fillStyle = th.tagBg; roundRect(ctx, cx + 48, top, pw, ph, ph / 2); ctx.fill();
      ctx.fillStyle = th.tagInk; ctx.fillText(tag, cx + 48 + 22, top + ph / 2 + 1);
    }
    var g = v2matrix(payload, 'M'), n = g.n, r, c;
    /* 下方给横幅留出位置：码面在剩余空间里取最大正方形（静区就是卡片底色，不压装饰） */
    var LH = logo ? 92 : 0, foot = logo ? cy + ch - 40 - LH : cy + ch - 70;
    var qtop = tag ? top + 80 : cy + 56, room = foot - qtop - (cap ? 104 : 26);
    var qs = Math.min(720, room), qx = (W - qs) / 2;
    var qy = qtop + (cap ? 0 : Math.max(0, (room - qs) / 2)), m = qs / n;
    ctx.fillStyle = th.ink;
    for (r = 0; r < n; r++) {
      for (c = 0; c < n; c++) {
        if (!g.rows[r][c] || inFinder(r, c, n)) continue;
        var R0 = m * 0.32;
        var L = !!(c > 0 && g.rows[r][c - 1] && !inFinder(r, c - 1, n));
        var Rt = !!(c < n - 1 && g.rows[r][c + 1] && !inFinder(r, c + 1, n));
        var x = qx + c * m + (L ? 0 : m * 0.06);
        var w = m - (L ? 0 : m * 0.06) - (Rt ? 0 : m * 0.06);
        roundRect(ctx, x, qy + r * m + m * 0.06, w + (Rt ? 0.6 : 0), m * 0.88, (L || Rt) ? R0 * 0.6 : R0);
        ctx.fill();
      }
    }
    [[0, 0], [0, n - 7], [n - 7, 0]].forEach(function (p) {
      var fx = qx + p[1] * m, fy = qy + p[0] * m;
      ctx.fillStyle = th.ink; roundRect(ctx, fx, fy, 7 * m, 7 * m, m * 1.6); ctx.fill();
      ctx.fillStyle = th.card; roundRect(ctx, fx + m, fy + m, 5 * m, 5 * m, m * 1.1); ctx.fill();
      ctx.fillStyle = th.eye; roundRect(ctx, fx + 2 * m, fy + 2 * m, 3 * m, 3 * m, m * 0.9); ctx.fill();
    });
    ctx.textBaseline = 'middle'; ctx.textAlign = 'center';
    if (cap) {
      var fs = v2fitText(ctx, cap, '800', 44, cw - 120);
      ctx.font = '800 ' + fs + 'px ' + V2FONT;
      ctx.fillStyle = th.ink;
      ctx.fillText(cap, W / 2, qy + qs + 60);
    }
    if (logo && logo.naturalWidth) {
      var lw = LH * logo.naturalWidth / logo.naturalHeight;
      ctx.drawImage(logo, (W - lw) / 2, foot + 8, lw, LH);
    } else {
      var my = cy + ch - 48;
      ctx.font = '800 26px ' + V2FONT;
      var mk = 'CLMOW.com', mw = ctx.measureText(mk).width, mx = W / 2 - (mw + 22) / 2;
      ctx.fillStyle = th.accent;
      ctx.beginPath(); ctx.arc(mx + 7, my, 7, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = th.mute; ctx.textAlign = 'left';
      ctx.fillText(mk, mx + 22, my + 1);
    }
  }

  /* ---------------------------------------------------------------- LPA 解析 / 校验 */
  var LPA_RE = /LPA\s*[:：]\s*1\s*\$\s*([^$\s]+?)\s*\$\s*([^$\s]+)/gi;
  var DOMAIN_RE = /(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,}/g;
  var CODE_RE = /[A-Za-z0-9][A-Za-z0-9-]{5,}[A-Za-z0-9]/g;
  var TAIL = /[.,;:，。；、)\]】"'”’。]+$/;

  function isDomain(s) {
    return /^(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,}$/.test(String(s || '').trim());
  }
  /* 裸激活码：≥16 位字母数字（可带连字符）、至少含一个字母与一个数字。
     纯数字（手机号 / ICCID）不要；纯字母的随机单词也不要（url 里的 slug 就属于这种）。 */
  function bareCodeOK(s) {
    var alnum = String(s || '').replace(/-/g, '');
    return alnum.length >= 16 && /[A-Za-z]/.test(alnum) && /\d/.test(alnum) && /^[A-Za-z0-9]+$/.test(alnum);
  }
  function pairCodeOK(s) {
    var alnum = String(s || '').replace(/-/g, '');
    return alnum.length >= 6 && /[A-Za-z]/.test(alnum) && /\d/.test(alnum) && /^[A-Za-z0-9-]+$/.test(s);
  }
  function parseLPA(raw) {
    var s = String(raw || '').trim().replace(TAIL, '');
    var m = /^LPA\s*[:：]\s*1\s*\$\s*([^$\s]+)\s*\$\s*([^$\s]+)$/i.exec(s);
    if (!m) return null;
    var addr = m[1].trim().replace(TAIL, '');
    var code = m[2].trim().replace(TAIL, '');
    if (!isDomain(addr) || code.replace(/-/g, '').length < 6) return null;
    return { addr: addr, code: code };
  }

  /* 一段杂乱文字 → 激活信息清单：
     优先级：完整 LPA → 域名 + 附近的激活码 → 裸激活码（排除手机号 / ICCID / 网址路径段）。
     详细版同时回报被合并的重复处数（merged），供界面说清楚「贴了几行、为什么清单少一条」。 */
  function parseBulkDetail(text) {
    var src = String(text || '');
    var items = [], used = {}, spans = [], merged = 0;

    function overlap(a, b) {
      for (var i = 0; i < spans.length; i++) if (a < spans[i][1] && b > spans[i][0]) return true;
      return false;
    }
    /* 去重（2026-12-08 站长真机复核后定）：
       - 完全相同的条目（地址 + 激活码都一样）只留一条，合并数回报给界面写明；
       - 同一个激活码配不同 SM-DP+ 地址是两个不同的二维码，两条都留（旧逻辑按码去重会吞掉一条）；
       - 裸激活码（没地址）若同一串码已经在清单里，不再重复加一条。 */
    function add(addr, code, at) {
      var key = (addr || '') + '|' + code;
      if (used['full|' + key] || (!addr && used['code|' + code])) { merged++; return; }
      used['full|' + key] = 1;
      used['code|' + code] = 1;
      items.push({ mode: 'esim', addr: addr || '', code: code, note: '', at: at });
    }

    var m;
    LPA_RE.lastIndex = 0;
    while ((m = LPA_RE.exec(src))) {
      var addr = m[1].trim().replace(TAIL, '');
      var code = m[2].trim().replace(TAIL, '');
      spans.push([m.index, m.index + m[0].length]);
      if (isDomain(addr) && code.replace(/-/g, '').length >= 6) add(addr, code, m.index);
    }

    var lines = [], pos = 0;
    src.split('\n').forEach(function (line) {
      lines.push({ text: line, at: pos });
      pos += line.length + 1;
    });
    for (var li = 0; li < lines.length; li++) {
      var line = lines[li].text;
      if (!line || overlap(lines[li].at, lines[li].at + line.length)) continue;
      var dm;
      DOMAIN_RE.lastIndex = 0;
      while ((dm = DOMAIN_RE.exec(line))) {
        var domain = dm[1] || dm[0];
        var after = line.slice(dm.index + dm[0].length);
        // 同一行里域名之后出现的第一个「像激活码」的串（允许前面隔着「激活码：」这种中文）
        var cm = /[A-Za-z0-9][A-Za-z0-9-]{5,}[A-Za-z0-9]/.exec(after);
        if (cm) {
          var cand2 = cm[0];
          var pre = after.charAt(cm.index - 1);
          if (/[\/.@_]/.test(pre) || /\/\//.test(after.slice(0, cm.index + 1))) cm = null;   // 网址路径段不要
        }
        if (!cm && li + 1 < lines.length) {
          var nxt = lines[li + 1].text.replace(/^[^A-Za-z0-9]+/, '');
          var cm2 = /^([A-Za-z0-9][A-Za-z0-9-]{5,}[A-Za-z0-9])(?=$|[\s,;，。；|)\]】"'])/.exec(nxt);
          if (cm2 && pairCodeOK(cm2[1])) add(domain, cm2[1], lines[li].at + dm.index);
          continue;
        }
        if (cm && pairCodeOK(cm[0])) add(domain, cm[0], lines[li].at + dm.index);
      }
    }

    CODE_RE.lastIndex = 0;
    while ((m = CODE_RE.exec(src))) {
      var cand = m[0];
      var s0 = m.index, s1 = m.index + cand.length;
      if (overlap(s0, s1) || !bareCodeOK(cand)) continue;
      var before = s0 > 0 ? src.charAt(s0 - 1) : '';
      var after2 = s1 < src.length ? src.charAt(s1) : '';
      if (/[\/.@:_-]/.test(before) || /[\/.@_]/.test(after2)) continue;
      add('', cand, s0);
    }

    items.sort(function (a, b) { return a.at - b.at; });
    return { items: items, merged: merged };   // 地址识别不到就留空：不猜、不拿上一条的地址顶替（顶替会把码拼错）
  }

  function parseBulk(text) { return parseBulkDetail(text).items; }

  /* ---------------------------------------------------------------- 下载 */
  function fileStem(code, i) {
    return 'bricksub-esim-qr-' + String(i + 1).replace(/^(\d)$/, '0$1') + '-' +
      String(code).replace(/[^A-Za-z0-9-]/g, '').slice(0, 24);
  }
  function saveBlob(blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }
  function canvasBlob(canvas) {
    return new Promise(function (res) {
      if (canvas.toBlob) canvas.toBlob(res, 'image/png');
      else {
        var bin = atob(canvas.toDataURL('image/png').split(',')[1]);
        var arr = new Uint8Array(bin.length);
        for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
        res(new Blob([arr], { type: 'image/png' }));
      }
    });
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (res, rej) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      document.body.removeChild(ta);
      ok ? res() : rej(new Error('copy'));
    });
  }

  /* ---------------------------------------------------------------- 历史（本机） */
  function readHistory() {
    try {
      var raw = localStorage.getItem(HIST_KEY);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr.filter(function (x) { return x && x.payload; }).slice(0, MAX_HISTORY) : [];
    } catch (e) { return []; }
  }
  function pushHistory(rec) {
    try {
      var arr = readHistory().filter(function (x) { return x.payload !== rec.payload; });
      arr.unshift({ mode: rec.mode, payload: rec.payload, note: rec.note || '', at: Date.now() });
      localStorage.setItem(HIST_KEY, JSON.stringify(arr.slice(0, MAX_HISTORY)));
    } catch (e) { /* 隐私模式 / 存储被禁：降级，不影响生成 */ }
  }

  /* ---------------------------------------------------------------- 实例（v2：2026-12-09 新页面）
     页面结构由 build_site.esim_qr_html_v2 生成。交互照站长给的 HTML 原型：
     边打字边识别（提示「识别到 N 条」、没识别到就禁用生成）、粘贴 / 清空、套餐名 + 有效期、
     「多张时在套餐名后加编号」、生成后按张列卡片（可改这一张的套餐名、复制地址/激活码/整串、单独下载）、
     多张时能整体打包 ZIP、普通模式三套配色 + 「每行生成一张」+ 底部宣传横幅。
     全站原有功能照旧保留：LPA 自动识别、复制 LPA 串、分享、上次生成的码（只存本机）。
     结果卡片直接画在 <canvas> 上：站点 CSP 的 img-src 没有 blob:，用 blob 图会被拦。 */
  function initV2(root) {
    var MAX = Math.min(num(root, 'data-max', V2MAX), V2MAX);
    /* 2026-12-09 站长：eSIM 详情页嵌入的也是这套新设计——紧凑版没有实时预览区，
       生成后结果卡直接列在下面（单张也在），绝不把唯一的码藏起来。 */
    var compact = (root.getAttribute('data-mode') || 'full') === 'compact';
    var canvas = q('[data-canvas]', root);
    var framePh = q('[data-frame-ph]', root);
    var bigEl = q('[data-big]', root) || q('[data-big]');
    var mode = 'esim';
    var theme = 'brick';
    var results = [];
    var timer = null;

    var tpl = null;
    var tplReady = new Promise(function (res) {
      tpl = new Image();
      tpl.decoding = 'async';
      tpl.onload = function () { res(true); drawPreview(); };
      tpl.onerror = function () { res(false); };
      tpl.src = root.getAttribute('data-tpl') || '/assets/img/esimqr/card-template.webp';
    });
    var fontsReady = (document.fonts && document.fonts.ready) || Promise.resolve();
    /* 普通模式卡面底部的宣传横幅（与页头同一个 logo） */
    var logoImg = new Image();
    logoImg.decoding = 'async';
    logoImg.onload = function () { drawPreview(); };
    logoImg.src = root.getAttribute('data-logo') || '/assets/img/esimqr/logo.webp';
    function logoFor() { return logoImg.naturalWidth ? logoImg : null; }

    function el(sel) { return q(sel, root); }
    function els(sel) { return qa(sel, root); }
    function fval(name) { var f = field(root, name); return f ? String(f.value || '') : ''; }
    function fchk(name) { var f = field(root, name); return !!(f && f.checked); }
    /* 紧凑版保留了「SM-DP+ 地址 + 激活码」分开填的老手感（站长红线：两种输入方式都要留）：
       两个都填了就把它们拼成一条 LPA 一起解析；只填一个就提示要一起填。 */
    function pairRaw() {
      var a = fval('addr2').trim(), c = fval('code2').trim();
      return (a && c) ? 'LPA:1$' + a + '$' + c : '';
    }
    function pairHalf() {
      var a = fval('addr2').trim(), c = fval('code2').trim();
      return (!!a !== !!c);
    }
    function esimRaw() {
      var raw = fval('in');
      var p = pairRaw();
      return p ? (raw + '\n' + p) : raw;
    }
    function toast(msg) {
      var t = el('[data-toast]');
      if (!t) return;
      t.textContent = msg;
      t.classList.add('is-on');
      clearTimeout(toast.t);
      toast.t = setTimeout(function () { t.classList.remove('is-on'); }, 1800);
    }
    function copyText2(text) {
      var done = function () { toast(t(root, 'v2_copied')); };
      var fail = function () {
        /* iOS 上必须 contentEditable + setSelectionRange，textarea 选区会失效（原型 P1-2） */
        var a = document.createElement('textarea');
        a.value = text;
        a.contentEditable = 'true';
        a.setAttribute('readonly', '');
        a.style.position = 'fixed';
        a.style.top = '0';
        a.style.left = '0';
        a.style.opacity = '0';
        document.body.appendChild(a);
        a.focus();
        a.setSelectionRange(0, text.length);
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
        a.remove();
        toast(ok ? t(root, 'v2_copied') : t(root, 'copy_fail'));
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fail);
      else fail();
    }
    function dl(blob, name) {
      var a = document.createElement('a');
      var u = URL.createObjectURL(blob);
      a.href = u;
      a.download = name;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(function () { URL.revokeObjectURL(u); }, 4000);
    }
    function pad2(n) { return String(n).replace(/^(\d)$/, '0$1'); }
    function fname(rec, i) {
      if (rec.type === 'plain') return (rec.tag || 'QR') + '.png';
      var base = (rec.title || 'esim').replace(/[\\/:*?"<>|#\s]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'qr';
      return pad2(i + 1) + '-' + base + '.png';
    }

    /* ---- 识别提示 ---- */
    function hintEsim() {
      var half = pairHalf();
      var r = v2parseEsim(esimRaw());
      var h = el('[data-hint="esim"]');
      var raw = esimRaw().trim();
      if (h) {
        if (half && !r.total) {
          h.innerHTML = '<span class="is-warn">' + t(root, 'v2_pair') + '</span>';
        } else if (!r.total) {
          h.innerHTML = raw ? '<span class="is-warn">' + t(root, 'v2_none') + '</span>' : t(root, 'v2_idle');
        } else {
          h.innerHTML = t(root, 'v2_found', { n: r.total }) +
            (r.capped ? '<span class="is-warn">' + t(root, 'v2_capped', { max: MAX }) + '</span>' : '') +
            (r.cut ? '<span class="is-warn">' + t(root, 'v2_cut') + '</span>' : '') +
            (r.skipMid ? '<span class="is-warn">' + t(root, 'v2_nomid') + '</span>' : '') +
            (half ? '<span class="is-warn">' + t(root, 'v2_pair') + '</span>' : '');
        }
      }
      els('[data-pane="esim"] [data-act="go"]').forEach(function (b) { b.disabled = !r.items.length; });
      return r;
    }
    function hintPlain() {
      var r = v2parsePlain(fval('pin'), fchk('pline'));
      var h = el('[data-hint="plain"]');
      if (h) {
        h.innerHTML = r.total
          ? t(root, 'v2_will', { n: r.items.length }) +
            (r.capped ? '<span class="is-warn">' + t(root, 'v2_capped', { max: MAX }) + '</span>' : '')
          : '&nbsp;';
      }
      els('[data-pane="plain"] [data-act="go"]').forEach(function (b) { b.disabled = !r.items.length; });
      return r;
    }

    /* ---- 画一张卡（等底图 / 字体就绪再画，画完回调） ---- */
    function sizeOf(rec) { return rec.type === 'esim' ? V2CARD.size : 1080; }
    function drawCardInto(cv, rec, size) {
      var nat = sizeOf(rec);
      var px = size || nat;
      cv.width = px;
      cv.height = px;
      try {
        var ctx = cv.getContext('2d');
        var paint = function (c) {
          if (rec.type === 'esim') v2drawEsim(c, rec.item.code, rec.label, tpl);
          else v2drawPlain(c, rec.item.code, { theme: rec.theme, caption: rec.caption, tag: rec.tag, logo: logoFor() });
        };
        if (px === nat) paint(ctx);
        else {
          /* 卡面按设计稿的 1254 坐标画，再整体缩到目标尺寸（ZIP 里用 900 省内存） */
          var tmp = document.createElement('canvas');
          tmp.width = tmp.height = nat;
          paint(tmp.getContext('2d'));
          ctx.drawImage(tmp, 0, 0, nat, nat, 0, 0, px, px);
          tmp.width = tmp.height = 0;
        }
        rec.err = '';
        return true;
      } catch (e) {
        rec.err = /overflow|length|too long|Invalid/i.test(String(e)) ? t(root, 'v2_toolong') : t(root, 'v2_fail');
        try {
          var c2 = cv.getContext('2d');
          c2.clearRect(0, 0, px, px);
        } catch (e2) {}
        return false;
      }
    }
    function renderInto(cv, rec) {
      tplReady.then(function () {
        fontsReady.then(function () {
          if (!drawCardInto(cv, rec)) showFail(cv, rec);
        });
      });
    }
    /* 单张失败不拖垮整批：卡上盖一层可读提示 + 把这张的下载按钮禁掉（原型 P1-1） */
    function showFail(cv, rec) {
      var box = cv.parentNode && cv.parentNode.querySelector('.eq2-item-err');
      if (!box) {
        box = document.createElement('p');
        box.className = 'eq2-item-err';
        if (cv.parentNode) cv.parentNode.insertBefore(box, cv.nextSibling);
      }
      box.textContent = rec.err || t(root, 'v2_fail');
      var btns = cv.parentNode ? cv.parentNode.querySelectorAll('.eq2-item-acts button') : [];
      [].forEach.call(btns, function (b) { b.disabled = true; });
    }
    /* toBlob 可能因为内存紧返回 null：降级到小一号再试，最后才报错 */
    function blobOf(rec, size) {
      return tplReady.then(function () {
        return fontsReady.then(function () {
          var trySize = size || sizeOf(rec);
          return new Promise(function (ok) {
            var off = document.createElement('canvas');
            if (!drawCardInto(off, rec, trySize)) { ok(null); return; }
            off.toBlob(function (b) {
              if (b) { ok(b); return; }
              var small = Math.round(trySize * 0.72);
              var off2 = document.createElement('canvas');
              drawCardInto(off2, rec, small);
              off2.toBlob(function (b2) { ok(b2 || null); }, 'image/png');
            }, 'image/png');
          });
        });
      });
    }

    /* ---- 实时预览：边打字边把第一张画出来 ---- */
    function previewRecord() {
      if (mode === 'esim') {
        var r = v2parseEsim(esimRaw());
        var it = r.items[0];
        var title = fval('title').trim();
        var sub = fval('sub').trim();
        return {
          type: 'esim',
          item: it || { code: 'LPA:1$example.com$PREVIEW-0000', host: 'example.com', mid: 'PREVIEW-0000' },
          title: title || 'eSIM',
          sub: sub,
          label: { title: title || 'eSIM', sub: sub }
        };
      }
      var rp = v2parsePlain(fval('pin'), fchk('pline'));
      return {
        type: 'plain',
        item: rp.items[0] || { code: 'https://bricksub.com/' },
        caption: fval('pcap').trim(),
        tag: '',
        theme: theme
      };
    }
    function drawPreview() {
      if (!canvas) return;
      /* 多张时预览区只留白底提示（2026-12-09 站长）：不画码，码在下方结果区逐张列 */
      if (framePh && !framePh.hidden) return;
      var rec = previewRecord();
      drawCardInto(canvas, rec);
    }
    /* 切「预览空白/画码」两态：结果 ≥2 张就该空白，单张就该画码 */
    function blankPreview(on) {
      if (framePh) framePh.hidden = !on;
      if (!canvas) return;
      canvas.classList.toggle('is-blank', !!on);
      if (on) canvas.setAttribute('aria-hidden', 'true');
      else canvas.removeAttribute('aria-hidden');
    }
    function refresh() {
      if (mode === 'esim') hintEsim(); else hintPlain();
      drawPreview();
    }

    /* ---- 生成 ---- */
    function clearOut() {
      results = [];
      var g = el('[data-grid]');
      if (g) g.innerHTML = '';
      var out = el('[data-out]');
      if (out) out.hidden = true;
      blankPreview(false);
    }
    function labelFor(i, n) {
      var base = fval('title').trim() || 'eSIM';
      return (n > 1 && fchk('num')) ? base + ' #' + (i + 1) : base;
    }
    function recCard(rec, i) {
      var zh = langOf(root) !== 'en';
      var d = document.createElement('li');
      d.className = 'eq2-item';
      var cv = document.createElement('canvas');
      cv.setAttribute('role', 'img');
      cv.setAttribute('aria-label', (zh ? '第 ' : 'Card ') + (i + 1));
      d.appendChild(cv);
      renderInto(cv, rec);
      var meta = document.createElement('div');
      meta.className = 'eq2-item-meta';
      var no = document.createElement('div');
      no.className = 'eq2-item-no';
      no.textContent = rec.tag || (zh ? '第 ' + (i + 1) + ' 张' : 'Card ' + (i + 1));
      if (!(compact && results.length === 1)) meta.appendChild(no);
      if (rec.type === 'esim') {
        var ti = document.createElement('input');
        ti.type = 'text';
        ti.className = 'eq2-item-t';
        ti.maxLength = 60;
        ti.value = rec.title;
        ti.setAttribute('aria-label', zh ? '这一张的套餐名' : 'Card title');
        var tm = null;
        ti.addEventListener('input', function () {
          clearTimeout(tm);
          tm = setTimeout(function () {
            rec.title = ti.value;
            rec.label = { title: ti.value.trim() || 'eSIM', sub: rec.sub };
            drawCardInto(cv, rec);
          }, 260);
        });
        if (!(compact && results.length === 1)) meta.appendChild(ti);
        var kv = document.createElement('dl');
        kv.className = 'eq2-kv';
        [[t(root, 'v2_host'), rec.item.host],
         [t(root, 'v2_code'), rec.item.mid || (zh ? '（空）' : '(empty)')],
         [t(root, 'v2_full'), rec.item.code]].forEach(function (pair) {
          var k = document.createElement('dt');
          k.textContent = pair[0];
          var v = document.createElement('dd');
          var code = document.createElement('code');
          code.textContent = pair[1];
          v.appendChild(code);
          var b = document.createElement('button');
          b.type = 'button';
          b.textContent = t(root, 'v2_copy');
          b.addEventListener('click', function () { copyText2(pair[1]); });
          v.appendChild(b);
          kv.appendChild(k);
          kv.appendChild(v);
        });
        meta.appendChild(kv);
        if (rec.item.confirm) {
          var cf = document.createElement('p');
          cf.className = 'eq2-item-warn';
          cf.textContent = t(root, 'v2_confirm');
          meta.appendChild(cf);
        }
      } else {
        var pl = document.createElement('dl');
        pl.className = 'eq2-kv';
        var pk = document.createElement('dt');
        pk.textContent = t(root, 'v2_content');
        var pv = document.createElement('dd');
        var pc = document.createElement('code');
        pc.textContent = rec.item.code.length > 120 ? rec.item.code.slice(0, 120) + '…' : rec.item.code;
        pv.appendChild(pc);
        var pb = document.createElement('button');
        pb.type = 'button';
        pb.textContent = t(root, 'v2_copy');
        pb.addEventListener('click', function () { copyText2(rec.item.code); });
        pv.appendChild(pb);
        pl.appendChild(pk);
        pl.appendChild(pv);
        meta.appendChild(pl);
      }
      var acts = document.createElement('div');
      acts.className = 'eq2-item-acts';
      var save = document.createElement('button');
      save.type = 'button';
      save.className = 'eq2-act is-primary';
      save.textContent = t(root, 'v2_dlpng');
      save.addEventListener('click', function () {
        blobOf(rec).then(function (b) { if (b) { dl(b, fname(rec, i)); toast(t(root, 'saved')); } });
      });
      acts.appendChild(save);
      /* 详情页紧凑版：老版有「分享」，新设计的结果卡也得留着（不删功能） */
      if (compact) {
        var sh = document.createElement('button');
        sh.type = 'button';
        sh.className = 'eq2-act';
        sh.textContent = t(root, 'share');
        sh.addEventListener('click', function () { shareRec(rec); });
        acts.appendChild(sh);
      }
      meta.appendChild(acts);
      d.appendChild(meta);
      cv.addEventListener('click', function () { openBig(rec); });
      return d;
    }
    function renderGrid() {
      var out = el('[data-out]');
      var grid = el('[data-grid]');
      var h = el('[data-out-h]');
      if (!out || !grid) return;
      grid.innerHTML = '';
      results.forEach(function (rec, i) { grid.appendChild(recCard(rec, i)); });
      if (h) h.textContent = t(root, 'v2_count', { n: results.length });
      /* 站长 2026-12-09：单张不重复列结果区（预览区已经画了）；多张反过来，
         预览区不画码、只留白底提示，下面结果区逐张列。
         详情页嵌入的紧凑版没有预览区：不论几张，结果卡就是唯一的码，始终列出。 */
      if (compact) {
        out.hidden = !results.length;
      } else {
        var many = results.length > 1;
        out.hidden = !many;
        blankPreview(many);
        if (!many) drawPreview();
      }
      /* 详情页紧凑版单张：不再顶一句「共 1 张」（站长 2026-12-09 单张不重复列） */
      var bar = el('.eq2-bar');
      if (bar) bar.hidden = compact && results.length === 1;
      var zipBtn = el('[data-act="zip"]');
      if (zipBtn) zipBtn.hidden = results.length < 2;
    }

    function runGenerate() {
      var items;
      if (mode === 'esim') {
        var r = v2parseEsim(esimRaw());
        if (!r.items.length) { toast(t(root, 'v2_none')); return; }
        var sub = fval('sub').trim();
        items = r.items.map(function (it, i) {
          var title = labelFor(i, r.items.length);
          return { type: 'esim', item: it, title: title, sub: sub, label: { title: title, sub: sub } };
        });
      } else {
        var rp = v2parsePlain(fval('pin'), fchk('pline'));
        if (!rp.items.length) return;
        var cap = fval('pcap').trim(), N = rp.items.length;
        items = rp.items.map(function (it, i) {
          return { type: 'plain', item: it, caption: cap, theme: theme, tag: N > 1 ? 'QR_' + pad2(i + 1) : '' };
        });
      }
      clearOut();
      results = items;
      renderGrid();
      for (var k = items.length - 1; k >= 0; k--) {
        pushHistory({ mode: mode, payload: items[k].item.code, note: items[k].title || items[k].caption || '' });
      }
      renderHistory();
      setTimeout(function () {
        /* 紧凑版：结果卡直接列在下面，滚到结果区；完整版单张时结果区收起，滚到预览卡 */
        var tgt = compact ? el('[data-out]')
          : (results.length > 1 ? el('[data-out]') : (el('.eq2-frame') || el('[data-out]')));
        if (tgt && tgt.scrollIntoView) tgt.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }, 120);
    }

    /* ---- 预览卡下三个动作：保存 / 复制 LPA / 分享（有结果就作用在第一张） ---- */
    function currentRec() { return results.length ? results[0] : previewRecord(); }
    function saveCurrent() {
      var rec = currentRec();
      blobOf(rec).then(function (b) {
        if (!b) { toast(t(root, 'v2_fail')); return; }
        dl(b, fname(rec, 0));
        toast(t(root, 'saved'));
      });
    }
    function copyCurrent() { copyText2(currentRec().item.code); }
    function shareRec(rec) {
      blobOf(rec).then(function (b) {
        if (!b) { toast(t(root, 'v2_fail')); return; }
        var name = fname(rec, 0);
        var file = null;
        try { file = new File([b], name, { type: 'image/png' }); } catch (e) { file = null; }
        var payload = { title: 'CLMOW.com', text: rec.item.code };
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) payload.files = [file];
        if (navigator.share) navigator.share(payload).catch(function () { dl(b, name); });
        else dl(b, name);
      });
    }
    function shareCurrent() { shareRec(currentRec()); }

    /* ---- ZIP（照原型自带的 store 打包，不额外加载库） ---- */
    var CRCT = (function () {
      var t2 = new Uint32Array(256);
      for (var n = 0; n < 256; n++) {
        var c = n;
        for (var k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
        t2[n] = c >>> 0;
      }
      return t2;
    })();
    function crc32(u) {
      var c = 0xFFFFFFFF;
      for (var i = 0; i < u.length; i++) c = CRCT[(c ^ u[i]) & 255] ^ (c >>> 8);
      return (c ^ 0xFFFFFFFF) >>> 0;
    }
    function zipFiles(files) {
      var n = new Date();
      var DT = [(n.getHours() << 11) | (n.getMinutes() << 5) | (n.getSeconds() >> 1),
        ((n.getFullYear() - 1980) << 9) | ((n.getMonth() + 1) << 5) | n.getDate()];
      var enc = new TextEncoder(), parts = [], central = [], off = 0;
      files.forEach(function (f) {
        var nm = enc.encode(f.name), d = f.data, crc = crc32(d);
        var h = new DataView(new ArrayBuffer(30));
        h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true);
        h.setUint16(10, DT[0], true); h.setUint16(12, DT[1], true);
        h.setUint32(14, crc, true); h.setUint32(18, d.length, true); h.setUint32(22, d.length, true);
        h.setUint16(26, nm.length, true);
        parts.push(h.buffer, nm, d);
        var c = new DataView(new ArrayBuffer(46));
        c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true);
        c.setUint16(8, 0x0800, true); c.setUint16(12, DT[0], true); c.setUint16(14, DT[1], true);
        c.setUint32(16, crc, true); c.setUint32(20, d.length, true); c.setUint32(24, d.length, true);
        c.setUint16(28, nm.length, true); c.setUint32(42, off, true);
        central.push(c.buffer, nm);
        off += 30 + nm.length + d.length;
      });
      var cs = central.reduce(function (s, x) { return s + (x.byteLength || x.length); }, 0);
      var e = new DataView(new ArrayBuffer(22));
      e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true);
      e.setUint32(12, cs, true); e.setUint32(16, off, true);
      return new Blob(parts.concat(central, [e.buffer]), { type: 'application/zip' });
    }
    function zipAll() {
      if (!results.length) { toast(t(root, 'zip_none')); return; }
      toast(t(root, 'downloading', { n: results.length }));
      /* 逐张生成、逐张转字节：不在内存里同时攒 30 张 1254² 的 PNG（原型 P2-7） */
      var files = [], i = 0;
      function step() {
        if (i >= results.length) {
          if (!files.length) return;
          dl(zipFiles(files), (mode === 'esim' ? 'bricksub-esim-qr-' : 'bricksub-qr-') +
            new Date().toISOString().slice(0, 10) + '.zip');
          return;
        }
        var rec = results[i], idx = i++;
        blobOf(rec, 900).then(function (b) {
          if (!b) { step(); return; }
          return b.arrayBuffer().then(function (buf) {
            files.push({ name: fname(rec, idx), data: new Uint8Array(buf) });
            step();
          }, function () { step(); });
        }, function () { step(); });
      }
      step();
    }

    /* ---- 大图 ---- */
    function openBig(rec) {
      if (!bigEl) return;
      var cv = q('canvas', bigEl);
      drawCardInto(cv, rec);
      bigEl.setAttribute('data-rec', '1');
      bigEl._rec = rec;
      bigEl.hidden = false;
      document.body.classList.add('esimqr-lock');
      var close = q('[data-act="big-close"]', bigEl);
      if (close) close.focus();
    }
    function closeBig() {
      if (!bigEl) return;
      bigEl.hidden = true;
      document.body.classList.remove('esimqr-lock');
    }

    /* ---- 上次生成的码（本机） ---- */
    function renderHistory() {
      var box = el('[data-hist]');
      if (!box) return;
      var list = q('[data-hist-list]', box);
      var empty = q('[data-hist-empty]', box);
      if (!list) return;
      var hist = readHistory();
      list.innerHTML = '';
      if (empty) empty.hidden = !!hist.length;
      hist.forEach(function (rec2, i) {
        var li = document.createElement('li');
        li.className = 'eq2-hist-row';
        var tx = document.createElement('span');
        tx.className = 'eq2-hist-t';
        tx.textContent = rec2.note ? rec2.note + ' · ' + rec2.payload : rec2.payload;
        var use = document.createElement('button');
        use.type = 'button';
        use.className = 'eq2-mini-btn';
        use.textContent = t(root, 'hist_use');
        use.addEventListener('click', function () {
          if (rec2.mode === 'plain') {
            setMode('plain');
            if (field(root, 'pin')) field(root, 'pin').value = rec2.payload;
          } else {
            setMode('esim');
            if (field(root, 'in')) field(root, 'in').value = rec2.payload;
            if (field(root, 'title') && rec2.note) field(root, 'title').value = rec2.note;
          }
          refresh();
          runGenerate();
        });
        var sa = document.createElement('button');
        sa.type = 'button';
        sa.className = 'eq2-mini-btn';
        sa.textContent = t(root, 'hist_dl');
        sa.addEventListener('click', function () {
          var one = rec2.mode === 'plain'
            ? { type: 'plain', item: { code: rec2.payload }, caption: rec2.note || '', theme: theme, tag: '' }
            : { type: 'esim', item: { code: rec2.payload, host: '', mid: '' }, title: rec2.note || 'eSIM', sub: '',
                label: { title: rec2.note || 'eSIM', sub: '' } };
          blobOf(one).then(function (b) { if (b) dl(b, fname(one, i)); });
        });
        li.appendChild(tx);
        li.appendChild(use);
        li.appendChild(sa);
        list.appendChild(li);
      });
    }

    /* ---- 模式 / 配色 ---- */
    function setMode(next) {
      /* 详情页紧凑版只有 eSIM 模式（2026-12-09 站长：详情页无需普通模式），
         页面里没有普通模式页签和面板，这里也不让 mode 切到 plain。 */
      if (compact && next !== 'esim') return;
      mode = next === 'plain' ? 'plain' : 'esim';
      els('[data-pane-btn]').forEach(function (b) {
        var on = b.getAttribute('data-pane-btn') === mode;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-selected', on ? 'true' : 'false');
      });
      els('[data-pane]').forEach(function (p) { p.hidden = p.getAttribute('data-pane') !== mode; });
      var cp = el('[data-act="copy"]');
      if (cp) cp.textContent = mode === 'esim' ? t(root, 'copy') : t(root, 'v2_copy_content');
      /* 已生成的结果留着（原型 P2-4 的修法）：只切面板 */
      refresh();
    }
    function buildThemes() {
      var box = el('[data-themes]');
      if (!box) return;
      box.innerHTML = '';
      Object.keys(V2THEMES).forEach(function (k) {
        var th = V2THEMES[k];
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'eq2-theme';
        b.title = t(root, 'v2_theme_' + k) || th.name;
        b.setAttribute('aria-label', b.title);
        b.style.background = 'linear-gradient(135deg,' + th.ink + ' 50%,' + th.eye + ' 50%)';
        b.setAttribute('aria-pressed', k === theme ? 'true' : 'false');
        b.addEventListener('click', function () {
          theme = k;
          [].forEach.call(box.children, function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
          drawPreview();
          results.forEach(function (r) { if (r.type === 'plain') { r.theme = theme; } });
          if (mode === 'plain' && results.length) {
            var cvs = els('[data-grid] .eq2-item canvas');
            results.forEach(function (r, i) { if (cvs[i]) drawCardInto(cvs[i], r); });
          }
        });
        box.appendChild(b);
      });
    }

    /* ---- 事件 ---- */
    root.addEventListener('click', function (ev) {
      var target = ev.target;
      var paneBtn = target.closest ? target.closest('[data-pane-btn]') : null;
      if (paneBtn && root.contains(paneBtn)) { setMode(paneBtn.getAttribute('data-pane-btn')); return; }
      var btn = target.closest ? target.closest('[data-act]') : null;
      if (!btn || !root.contains(btn)) return;
      var act = btn.getAttribute('data-act');
      if (act === 'go') runGenerate();
      else if (act === 'clear' || act === 'clear2') {
        var ta = field(root, mode === 'esim' ? 'in' : 'pin');
        if (ta) ta.value = '';
        /* 紧凑版的「清空」与旧版一致：地址、激活码、套餐名、有效期、图下文字一起清；
           指南页完整版保持新设计原有行为（只清输入框），不受影响 */
        if (compact) {
          ['addr2', 'code2', 'title', 'sub', 'pcap'].forEach(function (n) {
            var f2 = field(root, n);
            if (f2) f2.value = '';
          });
          var def = root.getAttribute('data-default') || '';
          var tf = field(root, 'title');
          if (def && tf) tf.value = def;   /* CMS 预填的套餐名放回去 */
        }
        clearOut();
        refresh();
        if (ta) ta.focus();
      } else if (act === 'paste') {
        if (!navigator.clipboard || !navigator.clipboard.readText) { toast(t(root, 'v2_nopaste')); return; }
        navigator.clipboard.readText().then(function (txt) {
          var ta = field(root, 'in');
          if (ta) ta.value = txt;
          refresh();
        }, function () { toast(t(root, 'v2_nopaste2')); });
      } else if (act === 'dl') saveCurrent();
      else if (act === 'copy') copyCurrent();
      else if (act === 'share') shareCurrent();
      else if (act === 'zip') zipAll();
    });
    root.addEventListener('input', function (ev) {
      var f = ev.target;
      if (!f || !f.getAttribute) return;
      var name = f.getAttribute('data-f');
      if (!name) return;
      if (timer) clearTimeout(timer);
      var quick = name === 'title' || name === 'sub' || name === 'pcap';
      timer = setTimeout(function () {
        timer = null;
        if (name === 'pcap' && mode === 'plain' && results.length) {
          var cap = fval('pcap').trim();
          var cvs = els('[data-grid] .eq2-item canvas');
          results.forEach(function (r, i) {
            if (r.type === 'plain') { r.caption = cap; if (cvs[i]) drawCardInto(cvs[i], r); }
          });
        }
        refresh();
      }, quick ? 170 : 280);
    });
    root.addEventListener('change', function (ev) {
      var f = ev.target;
      if (f && f.getAttribute) {
        var n = f.getAttribute('data-f');
        if (n === 'pline' || n === 'num') refresh();
      }
    });
    root.addEventListener('keydown', function (ev) {
      if (ev.key === 'Enter' && (ev.metaKey || ev.ctrlKey) && mode === 'esim') {
        var f = ev.target;
        if (f && f.getAttribute && f.getAttribute('data-f')) { ev.preventDefault(); runGenerate(); }
      }
    });
    if (bigEl) {
      bigEl.addEventListener('click', function (ev) {
        var tg = ev.target;
        var act = tg.getAttribute ? tg.getAttribute('data-act') : '';
        if (tg === bigEl || act === 'big-close') closeBig();
        else if (act === 'big-dl') {
          var rec = bigEl._rec;
          if (rec) blobOf(rec).then(function (b) { if (b) dl(b, fname(rec, 0)); });
        } else if (act === 'big-copy') {
          if (bigEl._rec) copyText2(bigEl._rec.item.code);
        }
      });
      document.addEventListener('keydown', function (ev) {
        if (ev.key === 'Escape' && !bigEl.hidden) closeBig();
      });
    }

    buildThemes();
    var defTitle = root.getAttribute('data-default') || '';
    if (defTitle && field(root, 'title') && !field(root, 'title').value) field(root, 'title').value = defTitle;
    renderHistory();
    refresh();
    tplReady.then(function () { drawPreview(); });
    fontsReady.then(function () { drawPreview(); });
  }

  /* ---------------------------------------------------------------- 实例 */
  function init(root) {
    var compact = (root.getAttribute('data-mode') || 'full') === 'compact';
    var MAX_BATCH = num(root, 'data-max', 30);
    var col = {
      dark: color(root, 'data-dark', '#9A4A10'),
      accent: color(root, 'data-accent', '#F38020'),
      bg: color(root, 'data-bg', '#FFF1E6')
    };
    var singleCanvas = q('[data-canvas]', root);
    var cur = null;
    var items = [];
    var made = [];
    var outEl = q('[data-out]', root);
    var emode = 'esim';
    var bulkTimer = null;

    /* 紧凑版新卡面（2026-12-09 站长拍板）：eSIM 详情页嵌的这块也换成和指南页工具同一张卡面——
       底图 + 圆点码 + 信息条（套餐名 ｜ 有效期）。页面用 data-tpl 给底图地址；
       底图拿不到（离线 / 文件没了）就退回旧画法，绝不给一张空白卡。 */
    var cardV2 = compact && !!root.getAttribute('data-tpl');
    var cardTpl = null;
    var tplReady = null;
    if (cardV2) {
      cardTpl = new Image();
      cardTpl.decoding = 'async';
      tplReady = new Promise(function (res) {
        function done(ok) {
          if (!ok || !cardTpl.naturalWidth) cardV2 = false;   // 底图失败：整个退回旧画法
          res(cardV2);
        }
        cardTpl.onload = function () { done(true); };
        cardTpl.onerror = function () { done(false); };
        cardTpl.src = root.getAttribute('data-tpl');
        if (cardTpl.complete && cardTpl.naturalWidth) done(true);   // 缓存命中时 onload 可能不触发
      });
    }

    function say(text, isErr) {
      var el = q('.esimqr-pane:not([hidden]) [data-msg]', root) || q('[data-msg]', root);
      if (!el) return;
      el.textContent = text || '';
      el.className = 'esimqr-msg' + (isErr ? ' is-err' : ' is-ok');
    }
    function payloadOf(item) {
      return item.mode === 'plain' ? item.text : 'LPA:1$' + item.addr + '$' + item.code;
    }
    function setMode(mode) {
      var next = mode === 'plain' ? 'plain' : 'esim';
      if (next === emode) return;   // 点当前已选模式：什么都不做（不再把结果清一遍）
      emode = next;
      // 状态只放在 emode 这个变量里（2026-12-08 Hark 复核 + 站长拍板）：
      // 根元素上不再写任何模式属性——之前写 data-emode 会让点击代理的 closest() 命中根元素，
      // 把工具块内所有点击当成模式切换吞掉（站长报的「普通→eSIM 点不了批量」就是这个）。
      qa('.esimqr-mode[data-emode]', root).forEach(function (b) {
        var on = b.getAttribute('data-emode') === emode;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      qa('[data-group]', root).forEach(function (g) {
        g.hidden = g.getAttribute('data-group') !== emode;
      });
      var bulk = field(root, 'bulk');
      if (bulk) bulk.setAttribute('placeholder', emode === 'plain'
        ? (langOf(root) === 'en' ? 'Paste or type the text or link, one per line' : '粘贴或输入文字/链接，一行一条')
        : (langOf(root) === 'en' ? 'Paste the whole message from your seller here' : '把商家发来的文字整段粘贴到这里'));
      // 文案跟着模式走：普通模式下整块不出现「激活码 / 识别 / 地址 / SM-DP+」字样（2026-12-08 站长）
      var lbls = {
        bulk: emode === 'plain' ? 'bulk_plain' : 'bulk',
        list_tip: emode === 'plain' ? 'list_tip_plain' : 'list_tip'
      };
      Object.keys(lbls).forEach(function (k) {
        qa('[data-lbl="' + k + '"]', root).forEach(function (el) {
          // 只换字典里真有的键：缺键时留着构建时写好的原文，绝不把键名（list_tip / bulk）贴到页面上
          if (T[langOf(root)] && T[langOf(root)][lbls[k]]) el.textContent = t(root, lbls[k]);
        });
      });
      // 模式真的变了才重置：清单/结果/单条输出都不再属于新模式；输入框里的内容一律保留
      items = [];
      made = [];
      cur = null;
      var gridSw = q('[data-grid]', root);
      if (gridSw) gridSw.innerHTML = '';
      var zipSw = q('[data-act="zip"]', root);
      if (zipSw) zipSw.hidden = true;
      renderList();
      if (outEl) outEl.hidden = true;
      var active = root.querySelector('.esimqr-mode[data-emode="' + emode + '"]');
      say(t(root, 'mode_switched', { mode: active ? active.textContent : emode }), false);
    }

    /* --- 清空（生成按钮旁的次级按钮） --- */
    function clearMsg() {
      // 只清当前看得到的那个页签；另一页签的消息不动（Hark 复核 ③）
      var el = q('.esimqr-pane:not([hidden]) [data-msg]', root);
      if (!el) return;
      el.textContent = '';
      el.className = 'esimqr-msg';
    }
    function clearSingle() {
      ['addr', 'code', 'lpa', 'text', 'caption', 'title', 'sub'].forEach(function (name) {
        var el = field(root, name);
        if (el) el.value = '';
      });
      var dflt = root.getAttribute('data-default') || '';
      if (cardV2) {
        if (dflt && field(root, 'title')) field(root, 'title').value = dflt;   // 清空后把 CMS 预填的套餐名放回去
      } else {
        var cap = field(root, 'caption');
        if (cap && dflt) cap.value = dflt;   // 清空后把 CMS 预填的底注放回去（Hark 复核 ④）
      }
      cur = null;
      if (singleCanvas && singleCanvas.getContext) {
        var ctx = singleCanvas.getContext('2d');
        ctx.clearRect(0, 0, singleCanvas.width, singleCanvas.height);
      }
      if (outEl) outEl.hidden = true;
      clearMsg();
    }
    function clearBatch() {
      var bulk = field(root, 'bulk');
      if (bulk) bulk.value = '';
      items = [];
      made = [];
      var grid = q('[data-grid]', root);
      if (grid) grid.innerHTML = '';
      var zipBtn = q('[data-act="zip"]', root);
      if (zipBtn) zipBtn.hidden = true;
      renderList();
      clearMsg();
    }

    /* --- 单条 --- */
    function buildSingle() {
      if (emode === 'plain') {
        // 普通模式：一个字都不动用户写的内容（只判空）
        var rawText = field(root, 'text') ? String(field(root, 'text').value || '') : '';
        if (!rawText.trim()) return { err: 'need_text' };
        return { mode: 'plain', text: rawText };
      }
      var lpa = val(root, 'lpa');
      if (lpa) {
        var p = parseLPA(lpa);
        if (!p) return { err: 'bad_lpa' };
        return { mode: 'esim', addr: p.addr, code: p.code };
      }
      var addr = val(root, 'addr'), code = val(root, 'code');
      if (!addr || !code) return { err: 'need_both' };
      if (!isDomain(addr)) return { err: 'bad_addr' };
      if (code.replace(/-/g, '').length < 6) return { err: 'bad_code' };
      return { mode: 'esim', addr: addr, code: code };
    }

    function genSingle() {
      var r = buildSingle();
      if (r.err) { say(t(root, r.err), true); if (outEl) outEl.hidden = true; cur = null; return; }
      if (cardV2) {
        r.title = val(root, 'title').slice(0, 60);
        r.sub = val(root, 'sub').slice(0, 40);
        r.note = r.title || r.sub;   // 历史记录里显示的标签
      } else {
        var cap = val(root, 'caption').slice(0, 40);
        r.note = cap;
      }
      cur = r;
      paintSingle();
      pushHistory({ mode: r.mode, payload: payloadOf(r), note: r.note || '' });
      renderHistory();
      if (outEl) outEl.hidden = false;
      say(t(root, 'ok_single'), false);
    }
    /* 单张出图：紧凑版走新卡面（异步等底图），底图没拿到或旧版表单就照旧 drawCard。
       返回 Promise：存图 / 分享要等这张真的画完再取像素，否则拿到的是一张空画布。 */
    function paintSingle() {
      if (!cur || !singleCanvas || !singleCanvas.getContext) return Promise.resolve(false);
      if (!cardV2) {
        drawCard(singleCanvas, payloadOf(cur), cur.note || '', 760, col, null);
        return Promise.resolve(true);
      }
      return tplReady.then(function (ok) {
        if (!ok) {
          drawCard(singleCanvas, payloadOf(cur), cur.sub || cur.title || '', 760, col, null);
          return true;
        }
        singleCanvas.width = V2CARD.size;
        singleCanvas.height = V2CARD.size;
        v2drawEsim(singleCanvas.getContext('2d'), payloadOf(cur),
          { title: cur.title || '', sub: cur.sub || '' }, cardTpl);
        return true;
      });
    }
    function saveCurrent() {
      if (!cur) { genSingle(); if (!cur) return; }
      var name = cur.mode === 'plain' ? 'bricksub-qr.png' : fileStem(cur.code, 0) + '.png';
      paintSingle().then(function () {
        return canvasBlob(singleCanvas).then(function (b) { saveBlob(b, name); say(t(root, 'saved'), false); });
      });
    }
    function copyCurrent() {
      if (!cur) { genSingle(); if (!cur) return; }
      copyText(payloadOf(cur)).then(function () { say(t(root, 'copied'), false); },
        function () { say(t(root, 'copy_fail'), true); });
    }
    function shareCurrent() {
      if (!cur) { genSingle(); if (!cur) return; }
      paintSingle().then(function () {
        return canvasBlob(singleCanvas).then(function (b) {
        var name = cur.mode === 'plain' ? 'bricksub-qr.png' : fileStem(cur.code, 0) + '.png';
        var file = null;
        try { file = new File([b], name, { type: 'image/png' }); } catch (e) { file = null; }
        var payload = { title: 'CLMOW.com', text: payloadOf(cur) };
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) payload.files = [file];
        if (navigator.share) navigator.share(payload).catch(function () { saveBlob(b, name); });
        else saveBlob(b, name);
        });
      });
    }

    /* --- 批量 --- */
    function renderList() {
      var list = q('[data-list]', root);
      if (!list) return;
      var zh = langOf(root) !== 'en';
      list.innerHTML = '';
      items.forEach(function (it, i) {
        var li = document.createElement('li');
        li.className = 'esimqr-row' + (it.mode === 'plain' ? ' is-plain' : '');
        li.setAttribute('data-i', String(i));
        var no = document.createElement('span');
        no.className = 'esimqr-row-n';
        no.textContent = qrLabel(i);
        li.appendChild(no);
        var keys = it.mode === 'plain'
          ? [['text', zh ? '每行一条' : 'one per line'], ['note', zh ? '文字（可选）' : 'Caption (optional)']]
          : [['addr', zh ? 'SM-DP+ 地址' : 'SM-DP+ address'],
             ['code', zh ? '激活码' : 'Activation code'],
             ['note', zh ? '文字（可选）' : 'Caption (optional)']];
        keys.forEach(function (pair) {
          var f = document.createElement('input');
          f.type = 'text';
          f.className = 'esimqr-row-f' + (pair[0] === 'note' ? ' is-note' : '') + (pair[0] === 'text' ? ' is-wide' : '');
          f.setAttribute('data-k', pair[0]);
          f.setAttribute('aria-label', qrLabel(i) + ' ' + pair[1]);
          if (pair[0] === 'note') { f.setAttribute('maxlength', '40'); f.setAttribute('placeholder', pair[1]); }
          f.spellcheck = false;
          f.value = it[pair[0]] || '';
          li.appendChild(f);
        });
        var del = document.createElement('button');
        del.type = 'button';
        del.className = 'esimqr-row-x';
        del.setAttribute('data-act', 'row-del');
        del.setAttribute('aria-label', zh ? '删掉这一行' : 'Remove this row');
        del.textContent = '×';
        li.appendChild(del);
        list.appendChild(li);
      });
      var count = q('[data-count]', root);
      var wrap = q('[data-count-wrap]', root);
      if (count) count.textContent = items.length ? String(items.length) : '';
      if (wrap) wrap.hidden = !items.length;
    }

    function readList() {
      var list = q('[data-list]', root);
      var rows = list ? qa('.esimqr-row[data-i]', list) : [];
      if (!rows.length) return;
      var next = [];
      rows.forEach(function (row) {
        var rec = { mode: emode, addr: '', code: '', text: '', note: '' };
        qa('[data-k]', row).forEach(function (f) { rec[f.getAttribute('data-k')] = String(f.value || '').trim(); });
        if (rec.mode === 'plain' ? rec.text : rec.code) next.push(rec);
      });
      items = next;
    }

    function parseNow() {
      if (emode === 'plain') {
        var raw = field(root, 'bulk') ? String(field(root, 'bulk').value || '') : '';
        if (!raw.trim()) { say(t(root, 'empty_plain'), true); return; }
        // 普通模式不识别、不解析：一行一条原样进清单（只跳过纯空白行，不动用户的内容）
        items = raw.split('\n').map(function (line, i) {
          return { mode: 'plain', text: line, note: '', at: i };
        }).filter(function (it) { return it.text.trim() !== ''; });
        made = [];
        var grid0 = q('[data-grid]', root);
        if (grid0) grid0.innerHTML = '';
        var zip0 = q('[data-act="zip"]', root);
        if (zip0) zip0.hidden = true;
        renderList();
        if (!items.length) { say(t(root, 'empty_plain'), true); return; }
        say(items.length > MAX_BATCH
          ? t(root, 'over', { n: items.length, max: MAX_BATCH })
          : t(root, 'found_plain', { n: items.length }), items.length > MAX_BATCH);
        return;
      }
      var text = val(root, 'bulk');
      if (!text) { say(t(root, 'empty_bulk'), true); return; }
      var parsed = parseBulkDetail(text);
      items = parsed.items;
      made = [];
      var grid = q('[data-grid]', root);
      if (grid) grid.innerHTML = '';
      renderList();
      var zipBtn = q('[data-act="zip"]', root);
      if (zipBtn) zipBtn.hidden = true;
      if (!items.length) { say(t(root, 'none'), true); return; }
      say(t(root, items.length > MAX_BATCH ? 'over' : 'found', { n: items.length, max: MAX_BATCH }) +
        (parsed.merged ? ' ' + t(root, 'dup_merged', { d: parsed.merged }) : ''),
        items.length > MAX_BATCH);
    }

    function genBatch() {
      // 清单是空、但输入框里还有内容（例如刚切完模式清单被重置）：先按当前模式出清单再生成
      if (!q('.esimqr-row[data-i]', root)) {
        var bt = field(root, 'bulk');
        if (bt && String(bt.value || '').trim()) parseNow();
      }
      readList();
      if (!items.length) { say(t(root, 'no_rows'), true); return; }
      var grid = q('[data-grid]', root);
      if (!grid) return;
      grid.innerHTML = '';
      made = [];
      var queue = [];
      var zh = langOf(root) !== 'en';
      // 缺地址的行（eSIM 模式）不生成，但编号仍按清单行号走：清单第 9 行就是 QR_09
      var take = [];
      for (var k = 0; k < items.length && take.length < MAX_BATCH; k++) {
        if (emode === 'esim' && !items[k].addr) continue;
        take.push({ item: items[k], idx: k });
      }
      var skippedAddr = (emode === 'esim' ? items.filter(function (it) { return !it.addr; }).length : 0);
      if (!take.length) { say(t(root, 'no_addr'), true); return; }
      take.forEach(function (pair, i) {
        var item = pair.item, idx = pair.idx;
        item.mode = emode;
        var tile = document.createElement('div');
        tile.className = 'esimqr-tile';
        var cardBtn = document.createElement('button');
        cardBtn.type = 'button';
        cardBtn.className = 'esimqr-tile-btn';
        cardBtn.setAttribute('data-act', 'tile');
        cardBtn.setAttribute('data-i', String(i));
        cardBtn.setAttribute('aria-label', (zh ? '放大 ' : 'Enlarge ') + qrLabel(idx));
        var cv = document.createElement('canvas');
        cardBtn.appendChild(cv);
        var acts = document.createElement('span');
        acts.className = 'esimqr-tile-acts';
        var dl = document.createElement('button');
        dl.type = 'button';
        dl.setAttribute('data-act', 'tile-dl');
        dl.setAttribute('data-i', String(i));
        dl.textContent = zh ? '存图' : 'Save';
        var cp = document.createElement('button');
        cp.type = 'button';
        cp.setAttribute('data-act', 'tile-copy');
        cp.setAttribute('data-i', String(i));
        cp.textContent = zh ? '复制' : 'Copy';
        acts.appendChild(dl);
        acts.appendChild(cp);
        tile.appendChild(cardBtn);
        tile.appendChild(acts);
        grid.appendChild(tile);
        queue.push({ item: item, canvas: cv, idx: idx });
        made.push({ item: item, canvas: cv, label: qrLabel(idx) });
      });
      // 先画 6 张，其余按帧分批画：30 张也不卡手机
      var at = 0;
      (function step() {
        var end = Math.min(queue.length, at + 6);
        for (; at < end; at++) {
          drawTile(queue[at].canvas, queue[at].item, queue[at].idx);
          pushHistory({ mode: queue[at].item.mode, payload: payloadOf(queue[at].item), note: queue[at].item.note });
        }
        if (at < queue.length) requestAnimationFrame(step);
        else renderHistory();
      })();
      var zipBtn = q('[data-act="zip"]', root);
      if (zipBtn) zipBtn.hidden = false;
      say(t(root, 'generated', { n: take.length }) +
        (skippedAddr ? ' ' + t(root, 'no_addr_n', { n: skippedAddr }) : '') +
        (items.length > MAX_BATCH ? ' ' + t(root, 'over', { n: items.length, max: MAX_BATCH }) : ''),
        items.length > MAX_BATCH || skippedAddr > 0);
    }

    function drawTile(canvas, item, i) { drawCard(canvas, payloadOf(item), item.note || '', 600, col, qrLabel(i)); }

    function saveTile(i) {
      var rec = made[i];
      if (!rec) return;
      var off = document.createElement('canvas');
      drawCard(off, payloadOf(rec.item), rec.item.note || '', 900, col, rec.label);
      canvasBlob(off).then(function (b) { saveBlob(b, rec.label + '.png'); say(t(root, 'saved'), false); });
    }
    function copyTile(i) {
      var rec = made[i];
      if (!rec) return;
      copyText(payloadOf(rec.item)).then(function () { say(t(root, 'copied'), false); },
        function () { say(t(root, 'copy_fail'), true); });
    }

    function ensureZip() {
      return new Promise(function (res) {
        if (window.JSZip) return res(true);
        var s = document.createElement('script');
        s.src = '/assets/js/jszip.min.js';
        s.onload = function () { res(!!window.JSZip); };
        s.onerror = function () { res(false); };
        document.head.appendChild(s);
      });
    }

    function zipAll() {
      if (!made.length) { say(t(root, 'zip_none'), true); return; }
      say(t(root, 'downloading', { n: made.length }), false);
      var jobs = made.map(function (rec, i) {
        var off = document.createElement('canvas');
        drawCard(off, payloadOf(rec.item), rec.item.note || '', 900, col, rec.label);
        return canvasBlob(off).then(function (b) { return { name: rec.label + '.png', blob: b }; });
      });
      Promise.all(jobs).then(function (files) {
        var txt = 'CLMOW.com — QR codes\n' + made.map(function (rec) {
          return rec.label + '  ' + payloadOf(rec.item) + (rec.item.note ? '  # ' + rec.item.note : '');
        }).join('\n') + '\n';
        return ensureZip().then(function (hasZip) {
          if (!hasZip) {
            files.forEach(function (f, i) { setTimeout(function () { saveBlob(f.blob, f.name); }, i * 450); });
            return;
          }
          var zip = new window.JSZip();
          files.forEach(function (f) { zip.file(f.name, f.blob); });
          zip.file('qr-list.txt', txt);
          return zip.generateAsync({ type: 'blob', compression: 'STORE' }).then(function (b) {
            saveBlob(b, 'bricksub-qr-' + made.length + '.zip');
          });
        });
      });
    }

    /* --- 大图 --- */
    function bigBox() { return q('[data-big]', root) || q('[data-big]'); }
    function openBig(i) {
      var rec = made[i];
      var box = bigBox();
      if (!rec || !box) return;
      drawCard(q('canvas', box), payloadOf(rec.item), rec.item.note || '', 720, col, rec.label);
      var dl = q('[data-act="big-dl"]', box);
      var cp = q('[data-act="big-copy"]', box);
      if (dl) dl.textContent = t(root, 'dl_one');
      if (cp) cp.textContent = t(root, 'copy_one');
      box.hidden = false;
      box.setAttribute('data-cur', String(i));
      document.body.classList.add('esimqr-lock');
      var close = q('[data-act="big-close"]', box);
      if (close) close.focus();
    }
    function closeBig() {
      var box = bigBox();
      if (!box) return;
      box.hidden = true;
      document.body.classList.remove('esimqr-lock');
    }

    /* --- 历史 --- */
    function renderHistory() {
      var box = q('[data-hist]', root);
      if (!box) return;
      var list = q('[data-hist-list]', box);
      var empty = q('[data-hist-empty]', box);
      if (!list) return;
      var hist = readHistory();
      list.innerHTML = '';
      if (empty) empty.hidden = !!hist.length;
      hist.forEach(function (rec, i) {
        var li = document.createElement('li');
        li.className = 'esimqr-hist-row';
        var tx = document.createElement('span');
        tx.className = 'esimqr-hist-t';
        tx.textContent = rec.note ? rec.note + ' · ' + rec.payload : rec.payload;
        var use = document.createElement('button');
        use.type = 'button';
        use.className = 'esimqr-btn ghost small';
        use.setAttribute('data-act', 'hist-use');
        use.setAttribute('data-i', String(i));
        use.textContent = t(root, 'hist_use');
        var dl = document.createElement('button');
        dl.type = 'button';
        dl.className = 'esimqr-btn ghost small';
        dl.setAttribute('data-act', 'hist-dl');
        dl.setAttribute('data-i', String(i));
        dl.textContent = t(root, 'hist_dl');
        li.appendChild(tx);
        li.appendChild(use);
        li.appendChild(dl);
        list.appendChild(li);
      });
    }
    function histRec(i) { return readHistory()[i]; }

    /* --- 事件 --- */
    root.addEventListener('click', function (ev) {
      var el = ev.target;
      var mbtn = el.closest ? el.closest('.esimqr-mode[data-emode]') : null;
      if (mbtn && root.contains(mbtn)) { setMode(mbtn.getAttribute('data-emode')); return; }
      var tab = el.closest ? el.closest('[data-tab]') : null;
      if (tab && root.contains(tab)) {
        qa('[data-tab]', root).forEach(function (b) {
          var on = b === tab;
          b.classList.toggle('is-on', on);
          b.setAttribute('aria-selected', on ? 'true' : 'false');
        });
        qa('[data-pane]', root).forEach(function (p) {
          p.hidden = p.getAttribute('data-pane') !== tab.getAttribute('data-tab');
        });
        return;
      }
      var btn = el.closest ? el.closest('[data-act]') : null;
      if (!btn || !root.contains(btn)) return;
      var act = btn.getAttribute('data-act');
      var i = parseInt(btn.getAttribute('data-i'), 10);
      if (act === 'single-go') genSingle();
      else if (act === 'single-clear') clearSingle();
      else if (act === 'batch-clear') clearBatch();
      else if (act === 'single-dl') saveCurrent();
      else if (act === 'single-copy') copyCurrent();
      else if (act === 'single-share') shareCurrent();
      else if (act === 'batch-go') genBatch();
      else if (act === 'zip') zipAll();
      else if (act === 'tile') openBig(i);
      else if (act === 'tile-dl') saveTile(i);
      else if (act === 'tile-copy') copyTile(i);
      else if (act === 'row-del') {
        var row = btn.closest('[data-i]');
        if (row) row.parentNode.removeChild(row);
        readList();
      } else if (act === 'hist-use') {
        var h = histRec(i);
        if (!h) return;
        if (h.mode === 'plain') {
          setMode('plain');
          if (field(root, 'text')) field(root, 'text').value = h.payload;
        } else {
          setMode('esim');
          var pp = parseLPA(h.payload) || { addr: '', code: h.payload };
          if (field(root, 'addr')) field(root, 'addr').value = pp.addr;
          if (field(root, 'code')) field(root, 'code').value = pp.code;
          if (field(root, 'lpa')) field(root, 'lpa').value = h.payload;
        }
        if (field(root, 'caption') && h.note) field(root, 'caption').value = h.note;
        if (field(root, 'title') && h.note) field(root, 'title').value = h.note;
        var tabS = q('[data-tab="single"]', root);
        if (tabS) tabS.click();
        genSingle();
      } else if (act === 'hist-dl') {
        var h2 = histRec(i);
        if (!h2) return;
        var off = document.createElement('canvas');
        drawCard(off, h2.payload, h2.note || '', 900, col, null);
        canvasBlob(off).then(function (b) { saveBlob(b, 'bricksub-qr-' + (i + 1) + '.png'); });
      }
    });

    root.addEventListener('input', function (ev) {
      var f = ev.target;
      if (!f || !f.getAttribute) return;
      if (f.getAttribute('data-k') && f.closest('[data-i]')) readList();
      // 批量输入框：粘贴或手输后自动识别（300ms 防抖），两种模式同一套动作
      if (f.getAttribute('data-f') === 'bulk') {
        if (bulkTimer) clearTimeout(bulkTimer);
        bulkTimer = setTimeout(function () { bulkTimer = null; parseNow(); }, 300);
      }
      if (f.getAttribute('data-f') === 'lpa' && f.value.trim()) {
        var p = parseLPA(f.value);
        if (p) {
          if (field(root, 'addr')) field(root, 'addr').value = p.addr;
          if (field(root, 'code')) field(root, 'code').value = p.code;
        }
      }
    });

    root.addEventListener('keydown', function (ev) {
      var f = ev.target;
      if (ev.key === 'Enter' && f && f.getAttribute && f.getAttribute('data-f') === 'code') {
        ev.preventDefault();
        genSingle();
      }
    });

    var big = bigBox();
    if (big) {
      big.addEventListener('click', function (ev) {
        var el = ev.target;
        var act = el.getAttribute ? el.getAttribute('data-act') : '';
        if (el === big || act === 'big-close') closeBig();
        else if (act === 'big-dl') saveTile(parseInt(big.getAttribute('data-cur'), 10));
        else if (act === 'big-copy') copyTile(parseInt(big.getAttribute('data-cur'), 10));
      });
      document.addEventListener('keydown', function (ev) {
        if (ev.key === 'Escape' && !big.hidden) closeBig();
      });
    }

    var def = root.getAttribute('data-default') || '';
    if (def && cardV2 && field(root, 'title') && !field(root, 'title').value) field(root, 'title').value = def;
    if (def && !cardV2 && field(root, 'caption') && !field(root, 'caption').value) field(root, 'caption').value = def;
    renderHistory();
  }

  function histRec(i) { return readHistory()[i]; }

  function boot() {
    if (typeof window.qrcode !== 'function') return;   // 库没加载成功就静默退出，页面其余部分照常
    qa('[data-esimqr]').forEach(function (el) {
      if (el.hasAttribute('data-v2')) initV2(el);
      else init(el);
    });
  }

  // 给验收脚本一个入口：识别 / 绘制两段纯函数可以在无浏览器环境里直接跑（本地实测用，页面不依赖）
  window.CLMOWEsimQR = { parseBulk: parseBulk, parseBulkDetail: parseBulkDetail, parseLPA: parseLPA, drawCard: drawCard, matrixOf: matrixOf,
    v2parseEsim: v2parseEsim, v2parsePlain: v2parsePlain, v2drawEsim: v2drawEsim, v2drawPlain: v2drawPlain, V2CARD: V2CARD,
    setRadius: function (v) { RAD = Math.max(0, Math.min(0.5, Number(v) || 0)); return RAD; },
    setLayout: function (quiet, padMul) { QUIET = quiet || QUIET; PAD_MUL = padMul || PAD_MUL; return [QUIET, PAD_MUL]; },
    setFinder: function (a, b, c) { FINDER = [a, b, c]; return FINDER; } };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
