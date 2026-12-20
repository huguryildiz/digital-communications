/* Chapter 9B figures and slide furniture. Runs after KaTeX, before the deck engine. */
{
/* ---------- slide furniture: headers, openers, icons ---------- */
const CRUMB = 'EE 413 &nbsp;|&nbsp; Ch. 9B &nbsp;|&nbsp; Digital Modulation Methods';
const RULE = '<svg class="rule" width="1664" height="8" aria-label="Title rule"><rect y="3" width="1664" height="2" fill="#D5D9E6"/><rect width="180" height="8" fill="#C8102E"/></svg>';
// a header written <div class="hd" data-s="section" data-t="title" data-st="subtitle"></div>
document.querySelectorAll('.hd[data-t]').forEach(h => {
  const st = h.dataset.st ? `<p class="st">${h.dataset.st}</p>` : '';
  h.innerHTML = `<div class="crumb"><p>${CRUMB}</p><p class="eb">${h.dataset.s}</p></div><h2>${h.dataset.t}</h2>${st}${RULE}`;
});
// a section opener written <div class="op" data-n="1" data-t="title" data-g="chip|chip"></div>
document.querySelectorAll('.op[data-n]').forEach(o => {
  const g = (o.dataset.g || '').split('|').filter(Boolean).map(c => `<span class="gv">${c}</span>`).join('');
  o.outerHTML = `<div class="hd"><p class="eb" style="display:none">${o.dataset.t}</p></div>
 <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center"><div>
  <p class="op-eb">CHAPTER 9B &nbsp;•&nbsp; Digital Modulation Methods</p>
  <svg width="180" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 48px"><rect width="180" height="8" fill="#C8102E"/></svg>
  <p class="op-n">Section ${o.dataset.n}</p><p class="op-t" style="margin-top:20px">${o.dataset.t}</p>
  ${g ? `<div class="gvs" style="margin-top:44px">${g}</div>` : ''}</div><p class="bignum">${o.dataset.n}</p></div>`;
});
const BOOK = '<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#1C2A5E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-label="Open book icon" style="flex:none"><path d="M3 5.5C5.5 4.5 8.5 4.5 12 6c3.5-1.5 6.5-1.5 9-.5V19c-2.5-1-5.5-1-9 .5-3.5-1.5-6.5-1.5-9-.5z"/><path d="M12 6v13.5"/></svg>';
const CHECK = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#C8102E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-label="Check icon"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/></svg>';
document.querySelectorAll('.ph').forEach(p => p.insertAdjacentHTML('afterbegin', BOOK));
document.querySelectorAll('.srow').forEach(p => p.insertAdjacentHTML('afterbegin', CHECK));

/* ---------- numbers ---------- */
function erfc(x) {                                   // complementary error function, relative error below 1.2e-7
  const z = Math.abs(x), t = 1 / (1 + 0.5 * z);
  const r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 +
    t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
  return x >= 0 ? r : 2 - r;
}
const Q = x => 0.5 * erfc(x / Math.SQRT2);           // Gaussian tail probability
const dB = g => Math.pow(10, g / 10);                // decibels to a ratio
const lg = Math.log2;
// symbol error probabilities against Eb/N0 (ratio), as derived on the slides
const PE = {
  bpsk: g => Q(Math.sqrt(2 * g)),
  bfsk: g => Q(Math.sqrt(g)),
  psk: M => g => M === 2 ? Q(Math.sqrt(2 * g)) : 2 * Q(Math.sqrt(2 * lg(M) * g) * Math.sin(PI / M)),
  fsk: M => g => (M - 1) * Q(Math.sqrt(lg(M) * g)),
  ask: M => g => 2 * (M - 1) / M * Q(Math.sqrt(6 * lg(M) * g / (M * M - 1))),
  qam: M => g => 4 * (Math.sqrt(M) - 1) / Math.sqrt(M) * Q(Math.sqrt(3 * lg(M) * g / (M - 1))),
  qamx: M => g => { const L = Math.sqrt(M), P1 = 2 * (L - 1) / L * Q(Math.sqrt(3 * lg(M) * g / (M - 1))); return 1 - (1 - P1) ** 2; },   // exact
};
let seed = 12345;                                    // seeded generator: the same picture on every build
const rnd = () => {                                 // mulberry32: 32-bit integer generator, uniform in [0, 1)
  seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-12)) * Math.cos(2 * PI * rnd());

/* ---------- drawing helpers ---------- */
const COLS = ['#1f6fb8', '#c8102e', '#0b7a4b', '#7a2d9c', '#e08a00'];
const sty = (e, s) => { e.setAttribute('style', s); return e; };
function legend(ax, x, y, items, w) {                // a legend card inside the plot
  const g = mk('g', {}, ax.g), h = items.length * 34 + 16;
  mk('rect', {x, y, width: w || 190, height: h, fill: '#ffffff', stroke: '#9aa3ad', 'stroke-width': 1.2}, g);
  items.forEach(([lab, col, dash], k) => {
    sty(mk('line', {x1: x + 14, x2: x + 54, y1: y + 25 + 34 * k, y2: y + 25 + 34 * k}, g), `stroke:${col};stroke-width:4${dash ? ';stroke-dasharray:10 7' : ''}`);
    txt(g, x + 66, y + 33 + 34 * k, lab, 'tk', 'start');
  });
}
// error probability axes: x in dB, y as log10 of the probability
function peAxes(svg, o) {
  const yt = [];
  for (let e = o.ylo; e <= 0; e++) yt.push([e, e === 0 ? '1' : '10' + String(e).replace('-', '⁻').replace(/\d/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d])]);
  const xt = [];
  for (let v = o.xr[0]; v <= o.xr[1]; v += o.xs) xt.push([v, String(v)]);
  return axes(svg, {x: o.x, y: o.y, w: o.w, h: o.h, xr: o.xr, yr: [o.ylo, 0], xt, yt, grid: true, xl: o.xl || 'E_b/N₀ (dB)', yl: o.yl || 'Pₑ', ylOff: 86, title: o.title});
}
function peCurve(ax, f, col, dash) {                 // one probability curve, cut at the bottom of the axes
  const g = x => Math.log10(Math.max(f(dB(x)), 1e-300)), lo = ax.o.yr[0], hi = ax.o.yr[1];
  const cut = (a, b, lev) => { for (let k = 0; k < 60; k++) { const m = (a + b) / 2; if (g(m) > lev) a = m; else b = m; } return (a + b) / 2; };   // decreasing curve meets level lev
  let x0 = ax.o.xr[0], x1 = ax.o.xr[1];
  if (g(x0) > hi) x0 = cut(x0, x1, hi);                // start where the curve enters below Pe = 1
  if (g(x1) < lo) x1 = cut(x0, x1, lo);                // stop exactly on the bottom axis
  const c = curve(ax, x => Math.min(hi, Math.max(lo, g(x))), x0, x1, 300);   // data stays inside the frame without a clip path
  return sty(c, `fill:none;stroke:${col};stroke-width:3.5${dash ? ';stroke-dasharray:12 8' : ''}`);
}
function arrowDefs(svg, col) {                       // arrow head marker
  const d = mk('defs', {}, svg), m = mk('marker', {id: 'ah' + (++clipN), viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 8, markerHeight: 8, orient: 'auto-start-reverse'}, d);
  mk('path', {d: 'M0 0L10 5L0 10z', fill: col || '#1d2126'}, m);
  return `url(#${m.id})`;
}
function line(p, x1, y1, x2, y2, s, mark) {          // a straight stroke
  const l = sty(mk('line', {x1, y1, x2, y2}, p), s || 'stroke:#1d2126;stroke-width:2.5');
  if (mark) l.setAttribute('marker-end', mark);
  return l;
}
function dot(p, x, y, r, col) { return mk('circle', {cx: x, cy: y, r: r || 9, fill: col || '#1f6fb8'}, p); }
function label(p, x, y, s, size, col, anchor, style) {   // a text label with an optional subscript (a_b) or italic style
  const t = txt(p, x, y, s, 'tk', anchor || 'middle');
  t.setAttribute('style', `font-size:${size || 26}px;fill:${col || '#1d2126'}${style ? ';' + style : ''}`);
  return t;
}
function box(p, x, y, w, h, s, size) {               // a block-diagram box with a centred label
  mk('rect', {x, y, width: w, height: h, fill: '#ffffff', stroke: '#1d2126', 'stroke-width': 2.5}, p);
  String(s).split('|').forEach((r, k, a) => label(p, x + w / 2, y + h / 2 + 9 + (k - (a.length - 1) / 2) * 30, r, size || 24));
}
function mult(p, x, y, r) {                          // a multiplier circle
  mk('circle', {cx: x, cy: y, r: r || 20, fill: '#ffffff', stroke: '#1d2126', 'stroke-width': 2.5}, p);
  line(p, x - 12, y - 12, x + 12, y + 12); line(p, x - 12, y + 12, x + 12, y - 12);
}
// a carrier keyed by bits: amp(b), freq(b) in cycles per bit, phase(b)
function keyed(svg, o) {
  const n = o.bits.length;
  const ax = axes(svg, {x: o.x, y: o.y, w: o.w, h: o.h, xr: [0, n], yr: [-o.ymax, o.ymax], xt: o.xt === false ? [] : range(0, n).map(k => [k, k ? (k === 1 ? '' : k) + 'T_' + (o.T || 'b') : '0']), yt: o.yt || [], grid: false, zero: true});
  for (let k = 1; k < n; k++) line(ax.g, ax.X(k), ax.o.y, ax.X(k), ax.o.y + ax.o.h, 'stroke:#9aa3ad;stroke-width:1.5;stroke-dasharray:6 6');
  const f = t => { const k = Math.min(n - 1, Math.floor(t)), b = o.bits[k]; return o.amp(b) * Math.cos(2 * PI * o.freq(b) * t + o.phase(b)); };
  sty(curve(ax, f, 0, n, 1600), 'fill:none;stroke:#1f6fb8;stroke-width:3');
  if (o.labels) o.bits.forEach((b, k) => label(ax.g, ax.X(k + 0.5), ax.o.y - 14, o.labels(b, k), 30, '#c8102e'));
  if (o.name) label(ax.g, ax.o.x - 20, ax.o.y + ax.o.h / 2 + 10, o.name, 28, '#1C2A5E', 'end', 'font-weight:700');
  return ax;
}
// a one-dimensional constellation: points [x, name, label] on a line with decision thresholds
function line1d(svg, o) {
  const X = v => o.x + (v - o.xr[0]) / (o.xr[1] - o.xr[0]) * o.w, y = o.y;
  const g = mk('g', {}, svg);
  line(g, o.x - 20, y, o.x + o.w + 20, y, 'stroke:#1d2126;stroke-width:2.5', arrowDefs(svg));
  if (o.axis) label(g, o.x + o.w + 30, y + 10, o.axis, 30, '#1d2126', 'start', 'font-style:italic');
  (o.thr || []).forEach(t => line(g, X(t), y - 70, X(t), y + 60, 'stroke:#0b7a4b;stroke-width:3.5'));
  (o.thrLab || []).forEach((t, k) => label(g, X(o.thr[k]), y - 78, t, 22, '#0b7a4b', 'middle', 'font-weight:700'));
  (o.regions || []).forEach(([v, s]) => label(g, X(v), y - 46, s, 28, '#c8102e', 'middle', 'font-weight:700;font-style:italic'));
  o.pts.forEach(([v, nm, lb]) => { dot(g, X(v), y, 13); if (nm) label(g, X(v), y - 24 - (o.nameUp || 0), nm, 28, '#1d2126', 'middle', 'font-style:italic;font-weight:700');
    if (lb) label(g, X(v), y + 46, lb, 26); });
  return {X, g};
}

/* ---------- figures, by name ---------- */
const F = {};

F.keying = svg => {                                  // the same bits keyed three ways
  const bits = [1, 0, 1, 1, 0], o = {x: 330, w: 1300, h: 130, ymax: 1.3, bits, xt: false};
  keyed(svg, Object.assign({}, o, {y: 50, amp: b => b, freq: () => 3, phase: () => 0, labels: b => String(b)}));
  keyed(svg, Object.assign({}, o, {y: 230, amp: () => 1, freq: b => b ? 4 : 2, phase: () => 0}));
  keyed(svg, Object.assign({}, o, {y: 410, amp: () => 1, freq: () => 3, phase: b => b ? 0 : PI}));
  [['ASK', 'amplitude-shift keying', 'amplitude, like AM', 100], ['FSK', 'frequency-shift keying', 'frequency, like FM', 280], ['PSK', 'phase-shift keying', 'phase, like PM', 460]].forEach(([a, n, b, y]) => {
    label(svg, 10, y, a, 34, '#1C2A5E', 'start', 'font-weight:700'); label(svg, 10, y + 34, n, 24, '#1C2A5E', 'start'); label(svg, 10, y + 64, b, 24, '#4E5370', 'start'); });
};
F.bpskWave = svg => keyed(svg, {x: 110, y: 50, w: 1500, h: 220, ymax: 1.25, bits: [1, 0, 1, 0], amp: () => 1, freq: () => 3, phase: b => b ? 0 : PI,
  labels: b => String(b), yt: [[1, '1'], [0, '0'], [-1, '−1']]});
F.bfskWave = svg => keyed(svg, {x: 110, y: 50, w: 1500, h: 220, ymax: 1.25, bits: [1, 0, 1, 0], amp: () => 1, freq: b => b ? 4 : 3, phase: () => 0,
  labels: b => String(b), yt: [[1, '1'], [0, '0'], [-1, '−1']]});
F.baskWave = svg => keyed(svg, {x: 110, y: 50, w: 1500, h: 220, ymax: 1.25, bits: [1, 0, 1, 0], amp: b => b, freq: () => 3, phase: () => 0,
  labels: b => String(b), yt: [[1, '1'], [0, '0'], [-1, '−1']]});

F.bpskConst = svg => line1d(svg, {x: 120, y: 120, w: 860, xr: [-1.4, 1.4], axis: 'ψ(t)', thr: [0],
  regions: [[-0.7, 'R₀'], [0.7, 'R₁']], pts: [[-1, 's₀', '−√E_b'], [1, 's₁', '+√E_b']]});

F.bpskPdf = svg => {                                 // conditional densities of the correlator output
  const ax = axes(svg, {x: 90, y: 40, w: 1000, h: 330, xr: [-3.6, 3.6], yr: [0, 0.86], xt: [[-1, '−√E_b'], [0, '0'], [1, '+√E_b']], yt: [], grid: false, xl: 'correlator output r'});
  const s = 0.6, p = (r, m) => Math.exp(-((r - m) ** 2) / (2 * s * s)) / (s * Math.sqrt(2 * PI));
  const fill = (m, a, b, col) => { let d = `M${ax.X(a)} ${ax.Y(0)}`; for (let i = 0; i <= 120; i++) { const r = a + (b - a) * i / 120; d += `L${ax.X(r).toFixed(1)} ${ax.Y(p(r, m)).toFixed(1)}`; }
    d += `L${ax.X(b)} ${ax.Y(0)}Z`; mk('path', {d, fill: col, 'fill-opacity': 0.35, stroke: 'none'}, ax.g); };
  fill(-1, 0, 3.6, '#c8102e'); fill(1, -3.6, 0, '#e08a00');
  sty(curve(ax, r => p(r, -1), -3.6, 3.6, 300), 'fill:none;stroke:#1f6fb8;stroke-width:3.5');
  sty(curve(ax, r => p(r, 1), -3.6, 3.6, 300), 'fill:none;stroke:#0b7a4b;stroke-width:3.5');
  line(ax.g, ax.X(0), ax.Y(0), ax.X(0), ax.Y(0.74), 'stroke:#1d2126;stroke-width:3;stroke-dasharray:9 7');
  label(ax.g, ax.X(-2.1), ax.Y(0.55), 'f(r | s₀)', 28, '#1f6fb8'); label(ax.g, ax.X(2.1), ax.Y(0.55), 'f(r | s₁)', 28, '#0b7a4b');
  label(ax.g, ax.X(0) + 14, ax.Y(0.79), 'threshold 0', 24, '#1d2126', 'start');
  label(ax.g, ax.X(0.62), ax.Y(0.04) - 6, 'P(e | s₀)', 24, '#c8102e', 'start'); label(ax.g, ax.X(-0.62), ax.Y(0.04) - 6, 'P(e | s₁)', 24, '#b06a00', 'end');
};

F.bpskTRx = svg => {                                 // transmitter (top) and correlator receiver (bottom)
  const A = arrowDefs(svg);
  label(svg, 40, 40, 'Transmitter', 28, '#1C2A5E', 'start', 'font-weight:700');
  label(svg, 40, 110, 'bits', 26, '#1d2126', 'start'); line(svg, 100, 102, 170, 102, null, A);
  box(svg, 175, 57, 270, 90, 'polar NRZ|±√E_b per bit');
  line(svg, 445, 102, 520, 102, null, A); mult(svg, 540, 102); line(svg, 540, 180, 540, 124, null, A);
  label(svg, 540, 210, 'carrier ψ(t)', 24); line(svg, 560, 102, 680, 102, null, A); label(svg, 700, 110, 's(t)', 28, '#1d2126', 'start', 'font-style:italic');
  label(svg, 40, 300, 'Receiver', 28, '#1C2A5E', 'start', 'font-weight:700');
  label(svg, 40, 372, 'r(t)', 28, '#1d2126', 'start', 'font-style:italic'); line(svg, 100, 364, 168, 364, null, A); mult(svg, 190, 364);
  line(svg, 190, 446, 190, 386, null, A); label(svg, 190, 476, 'ψ(t), same phase', 24);
  line(svg, 210, 364, 290, 364, null, A); box(svg, 295, 324, 200, 80, 'integrate|over one bit');
  line(svg, 495, 364, 590, 364, null, A); label(svg, 542, 350, 'r', 28, '#1d2126', 'middle', 'font-style:italic');
  box(svg, 595, 324, 190, 80, 'decide|r > 0 → 1');
  line(svg, 785, 364, 860, 364, null, A); label(svg, 870, 372, 'bit', 26, '#1d2126', 'start');
};


// a two-dimensional frame with equal scales, axes through the origin
function plane(svg, o) {
  const X = v => o.cx + v * o.k, Y = v => o.cy - v * o.k, g = mk('g', {}, svg), A = arrowDefs(svg);
  line(g, X(o.xr[0]), Y(0), X(o.xr[1]), Y(0), 'stroke:#1d2126;stroke-width:2.5', A);
  line(g, X(0), Y(o.yr[0]), X(0), Y(o.yr[1]), 'stroke:#1d2126;stroke-width:2.5', A);
  if (o.xl) label(g, X(o.xr[1]) + 12, Y(0) + 10, o.xl, 28, '#1d2126', 'start', 'font-style:italic');
  if (o.yl) label(g, X(0), Y(o.yr[1]) - 14, o.yl, 28, '#1d2126', 'middle', 'font-style:italic');
  return {X, Y, g, o};
}
F.bfskConst = svg => {                               // two orthogonal points, decision line r1 = r0
  const P = plane(svg, {cx: 140, cy: 400, k: 230, xr: [-0.3, 1.7], yr: [-0.3, 1.5], xl: 'ψ₀', yl: 'ψ₁'});
  mk('path', {d: `M${P.X(-0.3)} ${P.Y(-0.3)}L${P.X(1.45)} ${P.Y(1.45)}L${P.X(1.6)} ${P.Y(1.45)}L${P.X(1.6)} ${P.Y(-0.3)}Z`, fill: '#1f6fb8', 'fill-opacity': 0.12}, P.g);
  mk('path', {d: `M${P.X(-0.3)} ${P.Y(-0.3)}L${P.X(1.45)} ${P.Y(1.45)}L${P.X(-0.3)} ${P.Y(1.45)}Z`, fill: '#0b7a4b', 'fill-opacity': 0.12}, P.g);
  line(P.g, P.X(-0.3), P.Y(-0.3), P.X(1.45), P.Y(1.45), 'stroke:#0b7a4b;stroke-width:3.5');
  line(P.g, P.X(1), P.Y(0), P.X(0), P.Y(1), 'stroke:#c8102e;stroke-width:3;stroke-dasharray:10 7');
  dot(P.g, P.X(1), P.Y(0), 13); dot(P.g, P.X(0), P.Y(1), 13);
  label(P.g, P.X(1), P.Y(0) + 40, '√E_b', 26); label(P.g, P.X(0) - 16, P.Y(1) + 9, '√E_b', 26, '#1d2126', 'end');
  label(P.g, P.X(1) + 22, P.Y(0) - 18, 's₀', 30, '#1d2126', 'start', 'font-style:italic;font-weight:700');
  label(P.g, P.X(0) + 22, P.Y(1) - 6, 's₁', 30, '#1d2126', 'start', 'font-style:italic;font-weight:700');
  label(P.g, P.X(0.62), P.Y(0.62) + 34, 'd = √(2E_b)', 26, '#c8102e', 'start');
  label(P.g, P.X(1.15), P.Y(0.35), 'R₀: r₀ > r₁', 26, '#1f6fb8', 'start', 'font-weight:700');
  label(P.g, P.X(0.12), P.Y(1.3), 'R₁: r₁ > r₀', 26, '#0b7a4b', 'start', 'font-weight:700');
};
F.bfskTRx = svg => {                                 // switched-tone transmitter and two-correlator receiver
  const A = arrowDefs(svg);
  label(svg, 30, 36, 'Transmitter', 28, '#1C2A5E', 'start', 'font-weight:700');
  label(svg, 30, 158, 'bits', 26, '#1d2126', 'start'); line(svg, 88, 150, 128, 150, null, A);
  box(svg, 132, 110, 180, 80, 'on-off|1 → √E_b');
  line(svg, 312, 150, 350, 150); line(svg, 350, 84, 350, 236);
  line(svg, 350, 84, 468, 84, null, A); mult(svg, 490, 84); label(svg, 490, 26, 'ψ₁(t)', 24); line(svg, 490, 36, 490, 62, null, A);
  box(svg, 380, 196, 130, 80, 'swap|0 ↔ √E_b', 22); line(svg, 350, 236, 378, 236, null, A); line(svg, 510, 236, 548, 236, null, A);
  mult(svg, 570, 236); label(svg, 570, 312, 'ψ₀(t)', 24); line(svg, 570, 292, 570, 258, null, A);
  mk('circle', {cx: 690, cy: 160, r: 22, fill: '#fff', stroke: '#1d2126', 'stroke-width': 2.5}, svg); label(svg, 690, 170, '+', 32);
  line(svg, 510, 84, 672, 146, null, A); line(svg, 590, 236, 672, 174, null, A); line(svg, 712, 160, 780, 160, null, A);
  label(svg, 790, 170, 's(t)', 28, '#1d2126', 'start', 'font-style:italic');
  label(svg, 30, 330, 'Receiver', 28, '#1C2A5E', 'start', 'font-weight:700');
  label(svg, 30, 468, 'r(t)', 28, '#1d2126', 'start', 'font-style:italic'); line(svg, 88, 460, 120, 460); line(svg, 120, 390, 120, 530);
  [[390, 'ψ₁(t)', 'r₁'], [530, 'ψ₀(t)', 'r₀']].forEach(([y, f, r]) => { line(svg, 120, y, 168, y, null, A); mult(svg, 190, y); const up = y < 460;
    label(svg, 190, up ? y - 52 : y + 70, f, 24); line(svg, 190, up ? y - 44 : y + 50, 190, up ? y - 22 : y + 22, null, A);
    line(svg, 210, y, 260, y, null, A); box(svg, 264, y - 36, 170, 72, 'integrate|over one bit', 22); line(svg, 434, y, 500, y, null, A); label(svg, 468, y - 12, r, 26, '#1d2126', 'middle', 'font-style:italic'); });
  mk('circle', {cx: 522, cy: 460, r: 22, fill: '#fff', stroke: '#1d2126', 'stroke-width': 2.5}, svg);
  line(svg, 500, 390, 522, 438, null, A); line(svg, 500, 530, 522, 482, null, A); label(svg, 538, 430, '+', 26); label(svg, 538, 512, '−', 30);
  line(svg, 544, 460, 610, 460, null, A); label(svg, 577, 448, 'l', 26, '#1d2126', 'middle', 'font-style:italic');
  box(svg, 614, 420, 180, 80, 'decide|l > 0 → 1'); line(svg, 794, 460, 850, 460, null, A); label(svg, 858, 468, 'bit', 26, '#1d2126', 'start');
};
F.baskConst = svg => line1d(svg, {x: 120, y: 120, w: 860, xr: [-0.35, 1.35], axis: 'ψ(t)', thr: [0.5],
  regions: [[0.18, 'R₀'], [0.82, 'R₁']], pts: [[0, 's₀', '0'], [1, 's₁', '√(2E_b)']]});
F.binPe = svg => {                                   // BPSK against BASK and BFSK
  const ax = peAxes(svg, {x: 120, y: 30, w: 760, h: 400, xr: [0, 15], xs: 3, ylo: -6, yl: 'P_b'});
  peCurve(ax, PE.bpsk, COLS[0]); peCurve(ax, PE.bfsk, COLS[1], true);
  legend(ax, ax.o.x + 470, ax.o.y + 16, [['BPSK', COLS[0]], ['BASK, BFSK', COLS[1], 1]], 270);
  const y = ax.Y(-5), A = arrowDefs(svg, '#c8102e');
  line(ax.g, ax.X(9.59), y, ax.X(12.6), y, 'stroke:#c8102e;stroke-width:2.5', A);
  label(ax.g, ax.X(11.1), y - 14, '3 dB', 26, '#c8102e');
};


const gray = (k, n) => (k ^ (k >> 1)).toString(2).padStart(n, '0');   // reflected Gray code word
// an M-PSK panel: points counter-clockwise from the positive axis, decision rays, Gray labels
function pskPanel(svg, cx, cy, R, M, o) {
  const g = mk('g', {}, svg), k = lg(M), L = R * 1.32;
  line(g, cx - L, cy, cx + L, cy, 'stroke:#9aa3ad;stroke-width:1.5'); line(g, cx, cy - L, cx, cy + L, 'stroke:#9aa3ad;stroke-width:1.5');
  mk('circle', {cx, cy, r: R, fill: 'none', stroke: '#d3d9df', 'stroke-width': 1.5}, g);
  for (let j = 0; j < M; j++) { const a = (2 * j + 1) * PI / M; line(g, cx, cy, cx + L * 1.0 * Math.cos(a), cy - L * Math.sin(a), 'stroke:#0b7a4b;stroke-width:2.5'); }
  if (M === 2) line(g, cx, cy - L, cx, cy + L, 'stroke:#0b7a4b;stroke-width:2.5');
  for (let i = 0; i < M; i++) {
    const a = 2 * PI * i / M, x = cx + R * Math.cos(a), y = cy - R * Math.sin(a);   // second coordinate is +sin: counter-clockwise, screen y points down
    dot(g, x, y, M > 8 ? 8 : 11);
    if (o.gray) label(g, cx + R * (M > 8 ? 1.22 : 1.3) * Math.cos(a), cy - R * (M > 8 ? 1.22 : 1.3) * Math.sin(a) + 8, M === 2 ? ['1', '0'][i] : gray(i, k), M > 8 ? 18 : 26, '#c8102e', 'middle', 'font-weight:700;paint-order:stroke;stroke:#fff;stroke-width:7px');
  }
  if (o.dmin) { const a2 = 2 * PI / M; line(g, cx + R, cy, cx + R * Math.cos(a2), cy - R * Math.sin(a2), 'stroke:#c8102e;stroke-width:3;stroke-dasharray:7 5'); }
  if (o.title) label(g, cx, cy - L - 14, o.title, 28, '#1C2A5E', 'middle', 'font-weight:700');
  label(g, cx + L + 4, cy + 36, 'ψ₁', 22, '#4E5370', 'end', 'font-style:italic'); label(g, cx - 34, cy - L + 6, 'ψ₂', 22, '#4E5370', 'end', 'font-style:italic');
  return g;
}
F.pskConst = svg => {
  [[2, 'BPSK'], [4, 'QPSK'], [8, '8-PSK'], [16, '16-PSK']].forEach(([M, t], j) => pskPanel(svg, 205 + 410 * j, 262, 128, M, {gray: true, title: t, dmin: true}));
  label(svg, 820, 500, 'for M ≥ 4 points run counter-clockwise from the first axis, s₀, s₁, …; green: decision boundaries; red dashes: dₘᵢₙ', 24, '#4E5370');
};
F.pskTri = svg => {                                  // two neighbours and the angle between them
  const cx = 90, cy = 300, R = 360, a = 2 * PI / 8;
  const x1 = cx + R, y1 = cy, x2 = cx + R * Math.cos(a), y2 = cy - R * Math.sin(a);
  line(svg, cx, cy, x1, y1, 'stroke:#1d2126;stroke-width:3'); line(svg, cx, cy, x2, y2, 'stroke:#1d2126;stroke-width:3');
  line(svg, x1, y1, x2, y2, 'stroke:#c8102e;stroke-width:3.5');
  mk('path', {d: `M${cx + 80} ${cy}A80 80 0 0 0 ${cx + 80 * Math.cos(a)} ${cy - 80 * Math.sin(a)}`, fill: 'none', stroke: '#1f6fb8', 'stroke-width': 3}, svg);
  label(svg, cx + 110, cy - 26, '2π/M', 28, '#1f6fb8', 'start');
  dot(svg, x1, y1, 13); dot(svg, x2, y2, 13);
  label(svg, x1 + 18, y1 + 8, 'sₘ', 30, '#1d2126', 'start', 'font-style:italic;font-weight:700');
  label(svg, x2 + 18, y2 - 6, 'sₘ₊₁', 30, '#1d2126', 'start', 'font-style:italic;font-weight:700');
  label(svg, (cx + x1) / 2, cy + 40, '√E_s', 28); label(svg, (cx + x2) / 2 - 30, (cy + y2) / 2 - 8, '√E_s', 28, '#1d2126', 'end');
  label(svg, (x1 + x2) / 2 + 20, (y1 + y2) / 2, 'dₘᵢₙ', 30, '#c8102e', 'start', 'font-style:italic');
};
F.pskPe = svg => {
  const ax = peAxes(svg, {x: 120, y: 30, w: 820, h: 420, xr: [0, 20], xs: 5, ylo: -6});
  [2, 4, 8, 16].forEach((M, j) => peCurve(ax, PE.psk(M), COLS[j], j === 1));
  legend(ax, ax.o.x + 16, ax.o.y + ax.o.h - 168, [['BPSK', COLS[0]], ['QPSK', COLS[1], 1], ['8-PSK', COLS[2]], ['16-PSK', COLS[3]]], 200);
};
F.qpsk = svg => {                                    // QPSK with the distances from s0
  const P = plane(svg, {cx: 300, cy: 280, k: 170, xr: [-1.45, 1.45], yr: [-1.45, 1.45], xl: 'ψ₁', yl: 'ψ₂'});
  line(P.g, P.X(-1.3), P.Y(-1.3), P.X(1.3), P.Y(1.3), 'stroke:#0b7a4b;stroke-width:2.5'); line(P.g, P.X(-1.3), P.Y(1.3), P.X(1.3), P.Y(-1.3), 'stroke:#0b7a4b;stroke-width:2.5');
  const pt = [[1, 0, 's₀'], [0, 1, 's₁'], [-1, 0, 's₂'], [0, -1, 's₃']];
  [[1], [2], [3]].forEach(([j]) => line(P.g, P.X(1), P.Y(0), P.X(pt[j][0]), P.Y(pt[j][1]), `stroke:${j === 2 ? '#7a2d9c' : '#c8102e'};stroke-width:3;stroke-dasharray:8 6`));
  pt.forEach(([x, y, n]) => { dot(P.g, P.X(x), P.Y(y), 12); label(P.g, P.X(x) + (x ? 24 * x : 26), P.Y(y) + (y ? -22 * y : -16) + 8, n, 28, '#1d2126', x < 0 ? 'end' : 'start', 'font-style:italic;font-weight:700'); });
  label(P.g, P.X(0.62), P.Y(-0.5) + 12, '√(2E_s)', 32, '#c8102e', 'start'); label(P.g, P.X(0.62), P.Y(0.5) - 2, '√(2E_s)', 32, '#c8102e', 'start');
  label(P.g, P.X(-0.5), P.Y(0) + 40, '2√E_s', 32, '#7a2d9c');
};


F.fsk3 = svg => {                                    // three orthogonal points in an oblique 3D view
  const O = [330, 330], u = {1: [260, 100], 2: [-230, 95], 3: [0, -230]};   // screen directions of psi1, psi2, psi3
  const P = k => [O[0] + u[k][0], O[1] + u[k][1]], A = arrowDefs(svg);
  [1, 2, 3].forEach(k => { const e = [O[0] + u[k][0] * 1.25, O[1] + u[k][1] * 1.25]; line(svg, O[0], O[1], e[0], e[1], 'stroke:#1d2126;stroke-width:2.5', A);
    label(svg, e[0] + (k === 2 ? -10 : 14), e[1] + (k === 3 ? -12 : 30), ['', 'ψ₁', 'ψ₂', 'ψ₃'][k], 30, '#1d2126', k === 2 ? 'end' : 'start', 'font-style:italic'); });
  [[1, 2], [2, 3], [3, 1]].forEach(([a, b]) => { const p = P(a), q = P(b); line(svg, p[0], p[1], q[0], q[1], 'stroke:#c8102e;stroke-width:3;stroke-dasharray:9 6');
    label(svg, (p[0] + q[0]) / 2 + (a === 2 ? -24 : 24), (p[1] + q[1]) / 2 + (a === 1 ? 40 : 0), '√(2E_s)', 26, '#c8102e', a === 2 ? 'end' : 'start'); });
  [1, 2, 3].forEach(k => { const p = P(k); dot(svg, p[0], p[1], 13); label(svg, p[0] + (k === 2 ? -20 : 20), p[1] + (k === 3 ? -6 : -16), ['', 's₁', 's₂', 's₃'][k], 30, '#1d2126', k === 2 ? 'end' : 'start', 'font-style:italic;font-weight:700'); });
  label(svg, O[0] - 12, O[1] + 34, '0', 26);
};
F.fskPe = svg => {
  const ax = peAxes(svg, {x: 120, y: 30, w: 820, h: 420, xr: [0, 15], xs: 3, ylo: -6});
  [2, 4, 8, 16].forEach((M, j) => peCurve(ax, PE.fsk(M), COLS[j], j === 1));
  legend(ax, ax.o.x + 16, ax.o.y + ax.o.h - 168, [['BFSK', COLS[0]], ['4-FSK', COLS[1], 1], ['8-FSK', COLS[2]], ['16-FSK', COLS[3]]], 200);
};


F.askWave = svg => keyed(svg, {x: 110, y: 50, w: 1500, h: 240, ymax: 3.4, bits: [-3, -1, 1, 3], amp: b => b, freq: () => 3, phase: () => 0, T: 's',
  labels: (b, k) => 's' + '₁₂₃₄'[k] + '(t)', yt: [[3, '3d/2'], [1, 'd/2'], [0, '0'], [-1, '−d/2'], [-3, '−3d/2']]});
F.askConst = svg => {                                // 2-, 4- and 8-ASK with Gray labels and thresholds
  [[2, 70], [4, 230], [8, 390]].forEach(([M, y]) => {
    const pts = range(1, M).map(i => [2 * i - 1 - M, 's' + (i < 10 ? '₀₁₂₃₄₅₆₇₈₉'[i] : i), gray(i - 1, lg(M))]);
    const thr = range(1, M - 1).map(i => 2 * i - M);
    const L = line1d(svg, {x: 220, y, w: 1300, xr: [-8, 8], thr, axis: 'ψ', pts: pts.map(([v, n]) => [v, n, (v < 0 ? '−' : '') + (Math.abs(v) === 1 ? '' : Math.abs(v)) + 'd/2'])});
    pts.forEach(([v, n, g]) => label(L.g, L.X(v), y - 50, g, 26, '#c8102e', 'middle', 'font-weight:700'));
    label(svg, 30, y + 10, M + '-ASK', 32, '#1C2A5E', 'start', 'font-weight:700');
  });
};
F.ask4 = svg => line1d(svg, {x: 60, y: 110, w: 760, xr: [-4, 4], thr: [-2, 0, 2], axis: 'ψ',
  pts: [[-3, 's₁', '−3d/2'], [-1, 's₂', '−d/2'], [1, 's₃', 'd/2'], [3, 's₄', '3d/2']], nameUp: 0});
F.askPe = svg => {
  const ax = peAxes(svg, {x: 120, y: 30, w: 820, h: 420, xr: [0, 25], xs: 5, ylo: -6, xl: 'average E_b/N₀ (dB)'});
  [2, 4, 8, 16].forEach((M, j) => peCurve(ax, PE.ask(M), COLS[j], j === 1));
  legend(ax, ax.o.x + 16, ax.o.y + ax.o.h - 168, [['2-ASK', COLS[0]], ['4-ASK', COLS[1], 1], ['8-ASK', COLS[2]], ['16-ASK', COLS[3]]], 200);
};


F.ask4s = svg => line1d(svg, {x: 40, y: 100, w: 470, xr: [-4, 4], thr: [-2, 0, 2], thrLab: ['−2A', '0', '2A'],
  pts: [[-3, 's₁', '−3A'], [-1, 's₂', '−A'], [1, 's₃', 'A'], [3, 's₄', '3A']]});
// a square QAM grid with optional decision lines, Gray labels and point classes
function qamPanel(svg, cx, cy, step, L, o) {
  const g = mk('g', {}, svg), h = step * L / 2 + step * 0.45, v = range(0, L - 1).map(k => (2 * k - (L - 1)) / 2);
  line(g, cx - h, cy, cx + h, cy, 'stroke:#9aa3ad;stroke-width:1.5'); line(g, cx, cy - h, cx, cy + h, 'stroke:#9aa3ad;stroke-width:1.5');
  if (o.dec) for (let k = 1; k < L; k++) { const p = (k - L / 2) * step;
    line(g, cx + p, cy - h, cx + p, cy + h, 'stroke:#0b7a4b;stroke-width:2'); line(g, cx - h, cy + p, cx + h, cy + p, 'stroke:#0b7a4b;stroke-width:2'); }
  const n = lg(L);
  v.forEach((x, i) => v.forEach((y, j) => {
    const X = cx + x * step, Y = cy - y * step;
    const edgeX = i === 0 || i === L - 1, edgeY = j === 0 || j === L - 1;
    const col = o.cls ? (edgeX && edgeY ? '#c8102e' : edgeX || edgeY ? '#1f6fb8' : '#0b7a4b') : '#1f6fb8';
    dot(g, X, Y, o.r || 9, col);
    if (o.gray) label(g, X, Y - 16, gray(i, n) + gray(j, n), 19, '#c8102e', 'middle', 'font-weight:700');
    if (o.cls) label(g, X + 18, Y - 12, String((edgeX ? 1 : 2) + (edgeY ? 1 : 2)), 24, col, 'start', 'font-weight:700');
    if (o.ring) label(g, X, Y + 34, String(((2 * x) ** 2 + (2 * y) ** 2)), 24, '#4E5370');
  }));
  if (o.ticks) v.forEach(x => { label(g, cx + x * step, cy + h + 26, String(2 * x).replace('-', '−'), 20, '#4E5370'); });
  if (o.title) label(g, cx, cy - h - 16, o.title, 28, '#1C2A5E', 'middle', 'font-weight:700');
  if (o.axes) { label(g, cx + h + 6, cy + 8, 'ψ₁', 24, '#4E5370', 'start', 'font-style:italic'); label(g, cx - 6, cy - h + 20, 'ψ₂', 24, '#4E5370', 'end', 'font-style:italic'); }
  return g;
}
F.qamConst = svg => {
  qamPanel(svg, 230, 285, 150, 2, {dec: true, title: '4-QAM', gray: true, r: 11, ticks: true, axes: true});
  qamPanel(svg, 780, 285, 100, 4, {dec: true, title: '16-QAM', gray: true, ticks: true, axes: true});
  qamPanel(svg, 1360, 285, 52, 8, {dec: true, title: '64-QAM', r: 7, ticks: true, axes: true});
};
F.qamNbr = svg => {                                  // 16-QAM point classes, with the d_min links of one point per class
  const cx = 310, cy = 290, st = 120, P = (x, y) => [cx + x * st, cy - y * st];
  const g = mk('g', {}, svg);
  [[[-1.5, 1.5], [[-0.5, 1.5], [-1.5, 0.5]], '#c8102e'], [[1.5, -0.5], [[1.5, 0.5], [1.5, -1.5], [0.5, -0.5]], '#1f6fb8'],
   [[-0.5, 0.5], [[0.5, 0.5], [-0.5, 1.5], [-0.5, -0.5], [-1.5, 0.5]], '#0b7a4b']].forEach(([a, nb, col]) =>
    nb.forEach(b => { const [x1, y1] = P(...a), [x2, y2] = P(...b); line(g, x1, y1, x2, y2, `stroke:${col};stroke-width:5;stroke-opacity:0.55`); }));
  qamPanel(svg, cx, cy, st, 4, {cls: true, r: 12});
};
F.qamRing = svg => qamPanel(svg, 270, 280, 115, 4, {ring: true, r: 11});
F.qamPam = svg => {                                  // 16-QAM as an in-phase and a quadrature 4-PAM decision
  const cy = 300, g = qamPanel(svg, 260, cy, 110, 4, {dec: true, r: 11});
  sty(mk('rect', {x: 30, y: cy - 110 / 2 - 55 + 2, width: 460, height: 106, rx: 14}, g), 'fill:#c8102e;fill-opacity:0.10;stroke:#c8102e;stroke-width:2.5');
  sty(mk('rect', {x: 260 + 55 - 53, y: cy - 230, width: 106, height: 460, rx: 14}, g), 'fill:#1f6fb8;fill-opacity:0.10;stroke:#1f6fb8;stroke-width:2.5');
  label(g, 260, 596, 'one row: in-phase 4-PAM', 24, '#c8102e'); label(g, 270, 22, 'one column: quadrature 4-PAM', 24, '#1f6fb8');
};
F.qamPe = svg => {
  const ax = peAxes(svg, {x: 120, y: 30, w: 820, h: 420, xr: [0, 20], xs: 5, ylo: -6, xl: 'average E_b/N₀ (dB)'});
  [4, 16, 64].forEach((M, j) => peCurve(ax, PE.qamx(M), COLS[j], j === 1));
  legend(ax, ax.o.x + 16, ax.o.y + ax.o.h - 134, [['4-QAM', COLS[0]], ['16-QAM', COLS[1], 1], ['64-QAM', COLS[2]]], 210);
};


F.cmp3 = svg => {                                    // PSK, ASK and QAM at M = 4, 16, 64
  [[4, 25], [16, 25], [64, 35]].forEach(([M, xmax], j) => {
    const ax = peAxes(svg, {x: 110 + 550 * j, y: 50, w: 410, h: 330, xr: [0, xmax], xs: 5, ylo: -6, title: 'M = ' + M, xl: 'average E_b/N₀ (dB)'});
    peCurve(ax, PE.psk(M), COLS[0]); peCurve(ax, PE.ask(M), COLS[1], true); peCurve(ax, PE.qamx(M), '#1d2126');
    if (j === 0) legend(ax, ax.o.x + ax.o.w - 192, ax.o.y + 12, [['M-PSK', COLS[0]], ['M-ASK', COLS[1], 1], ['M-QAM', '#1d2126']], 180);
  });
};
function needDb(f) {                                 // Eb/N0 in dB for Pe = 1e-5, by bisection
  let lo = -5, hi = 60;
  for (let k = 0; k < 80; k++) { const m = (lo + hi) / 2; if (f(dB(m)) > 1e-5) lo = m; else hi = m; }
  return (lo + hi) / 2;
}
F.tradeoff = svg => {                                // bandwidth efficiency against energy efficiency
  const ax = axes(svg, {x: 130, y: 30, w: 900, h: 440, xr: [0, 30], yr: [-3, 3], grid: true,
    xt: [0, 5, 10, 15, 20, 25, 30].map(v => [v, String(v)]), yt: [[-3, '1/8'], [-2, '1/4'], [-1, '1/2'], [0, '1'], [1, '2'], [2, '4'], [3, '8']],
    xl: 'E_b/N₀ needed for Pₑ = 10⁻⁵ (dB)', yl: 'r (bit/s/Hz)', ylOff: 80, zero: false});
  const set = (Ms, f, rho, col, nm) => {
    const P = Ms.map(M => [needDb(f(M)), Math.log2(rho(M)), M]);
    sty(pts(ax, P.map(p => [p[0], p[1]])), `fill:none;stroke:${col};stroke-width:2.5;stroke-dasharray:8 6`);
    P.forEach(([x, y, M]) => { dot(ax.g, ax.X(x), ax.Y(y), 9, col); const fs = nm === 'FSK'; label(ax.g, ax.X(x) + (fs ? 8 : -6), ax.Y(y) + (fs ? 28 : -12), String(M), 22, col, fs ? 'start' : 'end'); });
    const e = P[P.length - 1]; label(ax.g, ax.X(e[0]) + (nm === 'FSK' ? -16 : 14), ax.Y(e[1]) + (nm === 'FSK' ? 10 : 24), nm, 28, col, nm === 'FSK' ? 'end' : 'start', 'font-weight:700');
  };
  set([2, 4, 8, 16, 32, 64], PE.psk, M => Math.log2(M), COLS[0], 'PSK');
  set([4, 16, 64], PE.qam, M => Math.log2(M), '#1d2126', 'QAM');
  set([2, 4, 8, 16, 32, 64], PE.fsk, M => 2 * Math.log2(M) / M, COLS[2], 'FSK');
};
// a scatter of received points around a constellation, with theory and simulated symbol error rates
function scatter(svg, C, gs, theory) {               // gs: Es/N0 as a ratio
  const Es = C.reduce((a, p) => a + p[0] ** 2 + p[1] ** 2, 0) / C.length, sg = Math.sqrt(Es / (2 * gs));
  const R = Math.max(...C.map(p => Math.hypot(p[0], p[1]))) * 1.15 + 2.2 * sg;
  const W = 360, side = 236, k = side / (2 * R), cx = W / 2, cy = 44 + side / 2;
  mk('rect', {x: cx - side / 2, y: cy - side / 2, width: side, height: side, fill: '#fff', stroke: '#9aa3ad', 'stroke-width': 1.2}, svg);
  let err = 0; const N = 20000, g = mk('g', {fill: '#1f6fb8', 'fill-opacity': 0.5}, svg);
  for (let n = 0; n < N; n++) {
    const s = C[n % C.length], x = s[0] + sg * gauss(), y = s[1] + sg * gauss();
    let best = 0, bd = 1e9; C.forEach((c, j) => { const d = (x - c[0]) ** 2 + (y - c[1]) ** 2; if (d < bd) { bd = d; best = j; } });
    if (best !== n % C.length) err++;
    if (n < 400 && Math.abs(x) < R && Math.abs(y) < R) mk('circle', {cx: (cx + x * k).toFixed(1), cy: (cy - y * k).toFixed(1), r: 2.6}, g);
  }
  C.forEach(c => mk('circle', {cx: cx + c[0] * k, cy: cy - c[1] * k, r: 4.5, fill: '#c8102e'}, svg));
  const fm = v => v === 0 ? '0' : v < 1e-3 ? v.toExponential(1).replace('e-', '·10⁻').replace(/\d+$/, d => [...d].map(c => '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]).join('')) : v.toFixed(3);
  label(svg, cx, 28, 'theory ' + fm(theory) + ' · sim. ' + fm(err / N), 27, '#1d2126');
}
const PSKC = M => range(0, M - 1).map(i => [Math.cos(2 * PI * i / M), Math.sin(2 * PI * i / M)]);
const QAMC = M => { const L = Math.sqrt(M), v = range(0, L - 1).map(k => 2 * k - L + 1); return v.flatMap(a => v.map(b => [a, b])); };
F.sim = (svg, d) => {                                // one panel; data-m, data-k ('psk' or 'qam'), data-s (dB per symbol for PSK, per bit for QAM)
  const M = +d.m, e = +d.s, g = dB(e);
  if (d.k === 'psk') scatter(svg, PSKC(M), g, M === 4 ? 2 * Q(Math.sqrt(g)) - Q(Math.sqrt(g)) ** 2 : 2 * Q(Math.sqrt(2 * g) * Math.sin(PI / M)));
  else { const gs = lg(M) * g, L = Math.sqrt(M), P1 = 2 * (L - 1) / L * Q(Math.sqrt(3 * gs / (M - 1))); scatter(svg, QAMC(M), gs, 1 - (1 - P1) ** 2); }   // QAM panels: dB per bit
};

/* ---------- draw every figure on the page ---------- */
document.querySelectorAll('svg[data-fig]').forEach(s => { if (F[s.dataset.fig]) F[s.dataset.fig](s, s.dataset); });
}
