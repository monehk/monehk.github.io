// 由 site.config.mjs 嘅 THEME 計出全站 CSS 變數（包括 WCAG AA 對比度保證嘅衍生色）
import { THEMES, THEME } from '../../site.config.mjs';

const hex2rgb = (h) => { const n = parseInt(h.replace('#', ''), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
const rgb2hex = (c) => '#' + c.map((v) => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('').toUpperCase();
const lum = (h) => { const [r, g, b] = hex2rgb(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
export const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
/** mix(a, b, t)：a 同 b 按 t（0–1，b 嘅比例）混色 */
export const mix = (a, b, t) => { const A = hex2rgb(a), B = hex2rgb(b); return rgb2hex(A.map((v, i) => v + (B[i] - v) * t)); };
/** 將 color 逐步向 toward 推，直至對 against 達到 ratio */
const ensure = (color, against, ratio, toward) => { let c = color; for (let t = 0; t <= 1.0001 && contrast(c, against) < ratio; t += 0.02) c = mix(color, toward, t); return c; };

export function themeName() {
  const env = typeof process !== 'undefined' ? process.env.MONEHK_THEME : undefined;
  return env && THEMES[env] ? env : (THEMES[THEME] ? THEME : 'navy-gold');
}

export function themeVars(name = themeName()) {
  const t = THEMES[name];
  const white = '#FFFFFF';
  // 喺淺色底用作文字／細標籤嘅 accent（≥4.5:1 對白色及 bg）
  const accentInk = ensure(ensure(t.accentInk || t.accent, white, 4.5, t.text), t.bg, 4.5, t.text);
  // accent 按鈕上嘅字色：優先用 primary，唔夠對比就用 text / 黑 / 白
  const onAccent = [t.primary, t.text, '#000000', white].find((c) => contrast(c, t.accent) >= 4.5) || '#000000';
  // 深色 primary 底上嘅 accent 文字（≥4.5:1）
  const accentOnPrimary = ensure(t.accent, t.primary, 4.5, white);
  // muted 文字對 bg 都要 ≥4.5
  const muted = ensure(ensure(t.muted, t.bg, 4.5, t.text), white, 4.5, t.text);
  const alt = t.alt || mix(t.bg, t.primary, 0.025);
  const success = t.success || '#10B981';
  const successInk = ensure(ensure(t.successInk || '#047857', white, 4.5, '#000000'), alt, 4.5, '#000000');
  // 白字按鈕用嘅 accent：accentInk 對白字 ≥4.5（例如 #C2410C）
  const accentBtnWhite = ensure(accentInk, white, 4.5, '#000000');
  const cta = t.cta || accentBtnWhite;
  const ctaHover = t.ctaHover || mix(cta, '#000000', 0.2);
  const ctaActive = t.ctaActive || mix(cta, '#000000', 0.35);
  const dealBg = t.dealBg || '#ECFDF5', dealFg = ensure(t.dealFg || '#047857', dealBg, 4.5, '#000000'), dealBorder = t.dealBorder || '#A7F3D0';
  const tagBg = t.tagBg || mix(t.accent, white, 0.85), tagFg = ensure(t.tagFg || accentInk, tagBg, 4.5, t.text);
  const vars = {
    '--c-cta': ensure(cta, white, 4.5, '#000000'),
    '--c-cta-hover': ctaHover,
    '--c-cta-active': ctaActive,
    '--c-deal-bg': dealBg, '--c-deal-fg': dealFg, '--c-deal-border': dealBorder,
    '--c-tag-bg': tagBg, '--c-tag-fg': tagFg,
    '--c-primary': t.primary,
    '--c-primary-2': mix(t.primary, white, 0.12), // hover／漸層
    '--c-primary-deep': mix(t.primary, '#000000', 0.25),
    '--c-primary-soft': mix(t.primary, white, 0.93), // 淺色區塊底
    '--c-primary-line': mix(t.primary, white, 0.82),
    '--c-accent': t.accent,
    '--c-accent-ink': accentInk,
    '--c-on-accent': onAccent,
    '--c-accent-on-primary': accentOnPrimary,
    '--c-accent-soft': mix(t.accent, white, 0.88),
    '--c-accent-btn': accentBtnWhite, // 白字橙／金按鈕底色
    '--c-success': success,
    '--c-success-ink': successInk,
    '--c-on-success': [t.text, '#000000'].find((c) => contrast(c, success) >= 4.5) || '#000000',
    '--c-bg': t.bg,
    '--c-alt': alt,
    '--c-surface': white,
    '--c-text': t.text,
    '--c-muted': muted,
    '--c-line': mix(t.primary, white, 0.88),
    '--c-zebra': mix(t.primary, white, 0.965),
    '--c-on-primary-muted': mix(t.primary, white, 0.72),
  };
  return vars;
}

export const themeCss = (name) => ':root{' + Object.entries(themeVars(name)).map(([k, v]) => `${k}:${v}`).join(';') + '}';

/** 列出每個主題嘅對比度（俾 check 用） */
export function themeReport() {
  return Object.keys(THEMES).map((n) => {
    const v = themeVars(n);
    return {
      theme: n,
      onAccent: [v['--c-on-accent'], +contrast(v['--c-on-accent'], v['--c-accent']).toFixed(2)],
      accentInkOnWhite: [v['--c-accent-ink'], +contrast(v['--c-accent-ink'], '#FFFFFF').toFixed(2)],
      accentInkOnBg: +contrast(v['--c-accent-ink'], v['--c-bg']).toFixed(2),
      accentOnPrimary: [v['--c-accent-on-primary'], +contrast(v['--c-accent-on-primary'], v['--c-primary']).toFixed(2)],
      whiteOnPrimary: +contrast('#FFFFFF', v['--c-primary']).toFixed(2),
      mutedOnBg: [v['--c-muted'], +contrast(v['--c-muted'], v['--c-bg']).toFixed(2)],
      primaryOnSoft: +contrast(v['--c-primary'], v['--c-primary-soft']).toFixed(2),
      accentBtnWhite: [v['--c-accent-btn'], +contrast('#FFFFFF', v['--c-accent-btn']).toFixed(2)],
      successInk: [v['--c-success-ink'], +contrast(v['--c-success-ink'], '#FFFFFF').toFixed(2)],
      onSuccess: +contrast(v['--c-on-success'], v['--c-success']).toFixed(2),
      cta: [v['--c-cta'], +contrast('#FFFFFF', v['--c-cta']).toFixed(2), 'hover', +contrast('#FFFFFF', v['--c-cta-hover']).toFixed(2)],
      deal: +contrast(v['--c-deal-fg'], v['--c-deal-bg']).toFixed(2),
      tag: +contrast(v['--c-tag-fg'], v['--c-tag-bg']).toFixed(2),
      onPrimaryMuted: +contrast(v['--c-on-primary-muted'], v['--c-primary']).toFixed(2),
    };
  });
}
