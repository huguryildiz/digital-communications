/* Chapter 8 figures: every drawing is computed from its formula and written into an empty <svg id="c8-..."> placeholder. */
{
/* ---------- palette and small SVG kit ---------- */
const C = {ink:'#23264A', mute:'#4E5370', red:'#C8102E', blue:'#1F5FBF', green:'#1E7B4F', gold:'#E9B824',
  fill:'#F6E3A1', grid:'#D5D9E6', pale:'#AEB6CC', navy:'#1C2A5E', soft:'#F5F7FC'};
const NSV = 'http://www.w3.org/2000/svg', FONT = "'Source Sans 3',Arial,sans-serif";
let uid = 0;                                                     // unique ids for markers and clips
const el = (t, a, p) => { const e = document.createElementNS(NSV, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const f1 = v => (+v).toFixed(1);

/* a placeholder <svg id=...>: set its viewBox from its size and give it an arrow marker */
function SV(id) {
  const s = document.getElementById(id); if (!s) return null;
  const w = +s.getAttribute('width'), h = +s.getAttribute('height');
  s.setAttribute('viewBox', `0 0 ${w} ${h}`); s.style.flex = 'none';
  const d = el('defs', {}, s); const m = 'mk' + (++uid);
  ['ink', 'red', 'blue', 'green', 'mute'].forEach(k => {
    const mk = el('marker', {id: m + k, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse'}, d);
    el('path', {d: 'M0 0L10 5L0 10z', fill: C[k]}, mk);
  });
  s._m = k => `url(#${m}${k || 'ink'})`; s._d = d; s._w = w; s._h = h;
  return s;
}

/* text with a tiny markup: *x* italic, _x or _{..} subscript, ^x or ^{..} superscript */
function T(p, x, y, s, o = {}) {
  const e = el('text', {x: f1(x), y: f1(y), 'text-anchor': o.a || 'middle',
    style: `font-family:${FONT};font-size:${o.fs || 28}px;fill:${o.c || C.ink};font-weight:${o.b ? 700 : 400}`}, p);
  let it = !!o.i, i = 0;
  const seg = (txt, sh) => { if (!txt) return; const t = el('tspan', {}, e); t.textContent = txt;
    if (it) t.setAttribute('font-style', 'italic');
    if (sh) { t.setAttribute('baseline-shift', sh); t.setAttribute('font-size', '0.68em'); } };
  let buf = '';
  while (i < s.length) {
    const ch = s[i];
    if (ch === '*') { seg(buf); buf = ''; it = !it; i++; continue; }
    if (ch === '_' || ch === '^') {
      seg(buf); buf = ''; i++;
      let g;
      if (s[i] === '{') { const j = s.indexOf('}', i); g = s.slice(i + 1, j); i = j + 1; } else { g = s[i]; i++; }
      const keep = it; seg(g, ch === '_' ? 'sub' : 'super'); it = keep;
      const z = el('tspan', {}, e); z.textContent = '​';                 // returns to the baseline
      continue;
    }
    buf += ch; i++;
  }
  seg(buf);
  return e;
}

/* axes: frame:true draws a boxed data plot with a grid; otherwise arrowed axes through the origin */
function AX(s, o) {
  const g = el('g', {}, s);
  const X = v => o.x + (v - o.xr[0]) / (o.xr[1] - o.xr[0]) * o.w;
  const Y = o.logy ? v => o.y + o.h - (Math.log10(v) - o.yr[0]) / (o.yr[1] - o.yr[0]) * o.h
                   : v => o.y + o.h - (v - o.yr[0]) / (o.yr[1] - o.yr[0]) * o.h;
  const fs = o.fs || 26;
  const cid = 'cl' + (++uid); const cp = el('clipPath', {id: cid}, s._d);
  el('rect', {x: o.x - 2, y: o.y - (o.frame ? 2 : 30), width: o.w + 4, height: o.h + (o.frame ? 4 : 60)}, cp);
  if (o.frame) {
    if (o.grid !== false) {
      (o.xt || []).forEach(t => el('line', {x1: f1(X(t[0])), x2: f1(X(t[0])), y1: o.y, y2: o.y + o.h, stroke: C.grid, 'stroke-width': 1.2}, g));
      (o.yt || []).forEach(t => el('line', {x1: o.x, x2: o.x + o.w, y1: f1(Y(t[0])), y2: f1(Y(t[0])), stroke: C.grid, 'stroke-width': 1.2}, g));
    }
    if (!o.logy && o.yr[0] < 0 && o.yr[1] > 0) el('line', {x1: o.x, x2: o.x + o.w, y1: f1(Y(0)), y2: f1(Y(0)), stroke: C.pale, 'stroke-width': 1.5}, g);
    el('rect', {x: o.x, y: o.y, width: o.w, height: o.h, fill: 'none', stroke: C.mute, 'stroke-width': 1.5}, g);
    (o.xt || []).forEach(t => T(g, X(t[0]), o.y + o.h + fs + 6, t[1], {fs, i: t[2]}));
    (o.yt || []).forEach(t => T(g, o.x - 10, Y(t[0]) + fs * 0.35, t[1], {fs, a: 'end', i: t[2]}));
    if (o.xl) T(g, o.x + o.w / 2, o.y + o.h + 2 * fs + 16, o.xl, {fs: fs + 2, i: true});
    if (o.yl) { const yy = o.y + o.h / 2, xx = o.x - (o.ylOff || 70);
      const t = T(g, xx, yy, o.yl, {fs: fs + 2, i: true}); t.setAttribute('transform', `rotate(-90 ${f1(xx)} ${f1(yy)})`); }
  } else {
    const x0 = X(Math.max(o.xr[0], Math.min(0, o.xr[1]))), y0 = Y(o.yr[0] < 0 && o.yr[1] > 0 ? 0 : o.yr[0]);
    el('line', {x1: o.x - 10, x2: o.x + o.w + 26, y1: f1(y0), y2: f1(y0), stroke: C.ink, 'stroke-width': 2.2, 'marker-end': s._m()}, g);
    if (o.yaxis !== false) el('line', {x1: f1(x0), x2: f1(x0), y1: o.y + o.h + 10, y2: o.y - 26, stroke: C.ink, 'stroke-width': 2.2, 'marker-end': s._m()}, g);
    (o.xt || []).forEach(t => { el('line', {x1: f1(X(t[0])), x2: f1(X(t[0])), y1: f1(y0 - 6), y2: f1(y0 + 6), stroke: C.ink, 'stroke-width': 2}, g);
      T(g, X(t[0]) + (t[3] || 0), y0 + fs + 10, t[1], {fs, i: t[2]}); });
    (o.yt || []).forEach(t => { el('line', {x1: f1(x0 - 6), x2: f1(x0 + 6), y1: f1(Y(t[0])), y2: f1(Y(t[0])), stroke: C.ink, 'stroke-width': 2}, g);
      T(g, x0 - 14, Y(t[0]) + fs * 0.35, t[1], {fs, a: 'end', i: t[2]}); });
    if (o.xl) T(g, o.x + o.w + 34, y0 + 9, o.xl, {fs: fs + 4, a: 'start', i: true});
    if (o.yl) T(g, x0 + 14, o.y - 22, o.yl, {fs: fs + 4, a: 'start', i: true});
  }
  return {X, Y, g, clip: `url(#${cid})`, s, o};
}
const st = (o = {}) => ({fill: o.fill || 'none', stroke: o.c || C.blue, 'stroke-width': o.w || 3.2, 'stroke-linejoin': 'round',
  'stroke-dasharray': o.dash || 'none', opacity: o.op == null ? 1 : o.op});
function PL(ax, P, o = {}) {                                     // polyline through data points
  const d = P.map((p, i) => (i ? 'L' : 'M') + f1(ax.X(p[0])) + ' ' + f1(ax.Y(p[1]))).join('') + (o.close ? 'Z' : '');
  return el('path', Object.assign({d, 'clip-path': ax.clip}, st(o)), ax.g);
}
function FN(ax, f, a, b, n, o = {}) { const P = []; for (let i = 0; i <= n; i++) { const t = a + (b - a) * i / n; P.push([t, f(t)]); } return PL(ax, P, o); }
function AREA(ax, f, a, b, n, o = {}) {                         // region between a curve and y = base
  const base = o.base || 0, P = [[a, base]];
  for (let i = 0; i <= n; i++) { const t = a + (b - a) * i / n; P.push([t, f(t)]); }
  P.push([b, base]);
  return PL(ax, P, {fill: o.fill || C.fill, c: 'none', w: 0, close: true, op: o.op});
}
const LN = (s, x1, y1, x2, y2, o = {}) => el('line', Object.assign({x1: f1(x1), y1: f1(y1), x2: f1(x2), y2: f1(y2)}, st(o),
  o.arrow ? {'marker-end': s._m(o.mk || 'ink')} : {}, o.arrow2 ? {'marker-start': s._m(o.mk || 'ink')} : {}), s);
function IMP(ax, x, v, o = {}) {                                 // impulse arrow of weight v
  el('line', {x1: f1(ax.X(x)), x2: f1(ax.X(x)), y1: f1(ax.Y(0)), y2: f1(ax.Y(v) + (v > 0 ? 4 : -4)), stroke: o.c || C.blue, 'stroke-width': 3.2,
    'marker-end': ax.s._m(o.mk || 'blue')}, ax.g);
}
function DOT(ax, x, y, o = {}) { el('circle', {cx: f1(ax.X(x)), cy: f1(ax.Y(y)), r: o.r || 7, fill: o.fill || o.c || C.red, stroke: o.c || C.red, 'stroke-width': 2.5}, ax.g); }
function BOX(s, x, y, w, h, label, o = {}) {                     // a block of a block diagram
  el('rect', {x, y, width: w, height: h, fill: o.fill || '#FFFFFF', stroke: C.ink, 'stroke-width': 2.4}, s);
  const L = Array.isArray(label) ? label : [label], fs = o.fs || 28;
  L.forEach((t, k) => T(s, x + w / 2, y + h / 2 + fs * 0.35 + (k - (L.length - 1) / 2) * fs * 1.15, t, {fs}));
}
function SUM(s, x, y, r = 26) { el('circle', {cx: x, cy: y, r, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 2.4}, s); T(s, x, y + 11, 'Σ', {fs: 32}); }
function SWITCH(s, x, y, len = 70) {                             // sampler: two contacts and an open blade
  el('circle', {cx: x, cy: y, r: 6, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 2.4}, s);
  el('circle', {cx: x + len, cy: y, r: 6, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 2.4}, s);
  LN(s, x + 5, y - 3, x + len - 6, y - 30, {c: C.ink, w: 2.4});
}

/* seeded random numbers: the noisy pictures are the same at every build */
function RNG(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function GAUSS(r) { return () => { const u = Math.max(r(), 1e-12), v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }; }
const sinc = x => Math.abs(x) < 1e-9 ? 1 : Math.sin(Math.PI * x) / (Math.PI * x);
function erfc(x) { const z = Math.abs(x), t = 1 / (1 + 0.5 * z);                       // Numerical Recipes erfc, error < 1.2e-7
  const r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 + t * (0.27886807 +
    t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
  return x >= 0 ? r : 2 - r; }
const Q = x => 0.5 * erfc(x / Math.SQRT2);
const gpdf = (y, m, v) => Math.exp(-(y - m) * (y - m) / (2 * v)) / Math.sqrt(2 * Math.PI * v);
const RC = (t, a) => {                                           // raised-cosine pulse, W = 1/2 (time in units of T_b)
  const d = 1 - 4 * a * a * t * t;
  if (a > 0 && Math.abs(d) < 1e-6) return sinc(t) * Math.PI / 4;
  return sinc(t) * Math.cos(Math.PI * a * t) / d; };
const PRC = (f, a) => {                                          // raised-cosine spectrum, W = 1/2, in units of T_b
  const W = 0.5, f1_ = (1 - a) * W, af = Math.abs(f);
  if (a === 0 && Math.abs(af - W) < 1e-12) return 0.5;               // ideal rectangle: half height at the edge
  if (af <= f1_) return 1;
  if (af >= 2 * W - f1_) return 0;
  return 0.5 * (1 - Math.sin(Math.PI * (af - W) / (2 * W - 2 * f1_))); };

/* ================= Section 1 · additive Gaussian noise ================= */
(() => { const s = SV('c8-noise'); if (!s) return;
  const bits = [1, 0, 1, 0, 1], g = t => (bits[Math.min(4, Math.floor(t))] ? 1 : -1);
  const rows = [[null, 'no noise'], [0.1, 'σ = 0.1'], [0.5, 'σ = 0.5'], [1, 'σ = 1']];
  const H = 100, gap = 26, n = 600;
  rows.forEach((r, k) => {
    const y = 18 + k * (H + gap), lim = r[0] === 1 ? 4 : r[0] === 0.5 ? 2.5 : 1.8;
    const ax = AX(s, {frame: true, x: 150, y, w: 1100, h: H, xr: [0, 5], yr: [-lim, lim], fs: 22,
      xt: k === 3 ? [[0, '0'], [1, 'T_b', 1], [2, '2T_b', 1], [3, '3T_b', 1], [4, '4T_b', 1], [5, '5T_b', 1]] : [[0, ''], [1, ''], [2, ''], [3, ''], [4, ''], [5, '']],
      yt: [[-1, '−1'], [1, '1']]});
    T(s, 20, y + H / 2 + 10, k ? `*x*_${k}(*t*)` : '*g*(*t*)', {fs: 30, a: 'start'});
    T(s, 1270, y + H / 2 + 10, r[1], {fs: 26, a: 'start', c: C.mute});
    if (r[0] == null) { PL(ax, [[0, 1], [1, 1], [1, -1], [2, -1], [2, 1], [3, 1], [3, -1], [4, -1], [4, 1], [5, 1]], {c: C.blue}); return; }
    const z = GAUSS(RNG(11 + k)), P = [];
    for (let i = 0; i <= n; i++) { const t = 5 * i / n; P.push([t, g(t - 1e-9 * (i === n)) + r[0] * z()]); }
    PL(ax, P, {c: C.blue, w: 1.6});
  });
  T(s, 700, 18 + 4 * (H + gap) + 30, 't', {fs: 30, i: true});
})();

/* ================= Section 2 · matched filter ================= */
(() => { const s = SV('c8-rx'); if (!s) return;                // receiver model
  const y = 110;
  T(s, 60, y - 34, 'Signal', {fs: 28}); T(s, 60, y + 46, '*g*(*t*)', {fs: 28});
  LN(s, 10, y, 230, y, {c: C.ink, w: 2.4, arrow: true}); SUM(s, 260, y);
  LN(s, 260, y + 120, 260, y + 30, {c: C.ink, w: 2.4, arrow: true});
  T(s, 260, y + 160, 'White noise *w*(*t*)', {fs: 28});
  LN(s, 286, y, 560, y, {c: C.ink, w: 2.4, arrow: true}); T(s, 420, y - 18, '*x*(*t*)', {fs: 28});
  BOX(s, 560, y - 70, 380, 140, ['Linear time-invariant', 'filter, impulse', 'response *h*(*t*)'], {fs: 28});
  LN(s, 940, y, 1100, y, {c: C.ink, w: 2.4}); T(s, 1020, y - 18, '*y*(*t*)', {fs: 28});
  SWITCH(s, 1100, y); LN(s, 1176, y, 1420, y, {c: C.ink, w: 2.4, arrow: true}); T(s, 1300, y - 18, '*y*(*T*)', {fs: 28});
  T(s, 1135, y + 50, 'sample at *t* = *T*', {fs: 26, c: C.mute});
})();
(() => { const s = SV('c8-white'); if (!s) return;              // R_w(τ) and S_w(f)
  let ax = AX(s, {x: 30, y: 60, w: 330, h: 220, xr: [-1, 1], yr: [0, 1.2], xt: [[0, '0']], xl: 'τ', yl: 'R_w(τ)'});
  IMP(ax, 0, 1); T(s, ax.X(0) + 18, ax.Y(1) + 8, '*N*_0/2', {fs: 28, a: 'start', c: C.blue});
  ax = AX(s, {x: 470, y: 60, w: 330, h: 220, xr: [-1, 1], yr: [0, 1.2], xt: [[0, '0']], xl: 'f', yl: 'S_w(f)'});
  FN(ax, () => 0.6, -1, 1, 2); T(s, ax.X(0.45), ax.Y(0.6) - 16, '*N*_0/2', {fs: 28, c: C.blue});
})();
(() => { const s = SV('c8-filt'); if (!s) return;                // w(t) -> h(t) -> n(t)
  T(s, 40, 62, '*w*(*t*)', {fs: 30}); LN(s, 86, 52, 200, 52, {c: C.ink, w: 2.4, arrow: true});
  BOX(s, 200, 12, 150, 80, '*h*(*t*)', {fs: 30}); LN(s, 350, 52, 464, 52, {c: C.ink, w: 2.4, arrow: true}); T(s, 510, 62, '*n*(*t*)', {fs: 30});
})();
(() => { const s = SV('c8-ramp'); if (!s) return;               // s(t), s(-t), h(t) = s(T - t)
  const pan = [['*s*(*t*)', [[-1.15, 0], [0, 0], [1, 1], [1, 0], [1.15, 0]], [[0, '0'], [1, '*T*']]],
               ['*s*(−*t*)', [[-1.15, 0], [-1, 0], [-1, 1], [0, 0], [1.15, 0]], [[-1, '−*T*'], [0, '0']]],
               ['*h*(*t*) = *s*(*T* − *t*)', [[-1.15, 0], [0, 0], [0, 1], [1, 0], [1.15, 0]], [[0, '0'], [1, '*T*']]]];
  pan.forEach((p, k) => {
    const x = 40 + k * 340, ax = AX(s, {x, y: 60, w: 230, h: 170, xr: [-1.15, 1.15], yr: [0, 1.25], xt: p[2], yt: [[1, '*A*']], xl: 't', fs: 24});
    T(s, x + 115, 30, p[0], {fs: 26});
    PL(ax, p[1], {c: C.red});                                     // each ramp is zero outside its interval
    PL(ax, [[k === 1 ? -1 : 0, 1], [k === 1 ? 0 : 1, 1]], {c: C.mute, w: 1.6, dash: '6 6'});
    if (k < 2) LN(s, x + 262, 150, x + 318, 150, {c: C.blue, w: 3, arrow: true, mk: 'blue'});
    if (k < 2) T(s, x + 290, 128, k ? 'shift' : 'reverse', {fs: 22, c: C.blue});
  });
})();
(() => { const s = SV('c8-rampout'); if (!s) return;            // y(t) for the ramp
  const ax = AX(s, {x: 110, y: 40, w: s._w - 160, h: s._h - 110, xr: [0, 2.2], yr: [0, 0.42], xt: [[1, '*T*'], [2, '2*T*']], yt: [[1 / 3, '*A*^2*T*/3']], xl: 't', yl: 'y(t)', fs: 26});
  const y = t => { const u = t <= 1 ? t : 2 - t; return t < 0 || t > 2 ? 0 : u * u / 2 - u * u * u / 6; };
  FN(ax, y, 0, 2.2, 400, {c: C.green});
  PL(ax, [[0, 1 / 3], [1, 1 / 3], [1, 0]], {c: C.mute, w: 1.6, dash: '6 6'});
  DOT(ax, 1, 1 / 3, {c: C.red, fill: 'none', r: 11});
})();
(() => { const s = SV('c8-rectout'); if (!s) return;            // y(t) for a rectangular pulse
  const ax = AX(s, {x: 90, y: 40, w: s._w - 140, h: s._h - 110, xr: [0, 2.2], yr: [0, 1.2], xt: [[1, '*T*'], [2, '2*T*']], yt: [[1, '*A*^2*T*']], xl: 't', yl: 'g_0(t)', fs: 26});
  PL(ax, [[0, 0], [1, 1], [2, 0], [2.2, 0]], {c: C.green});
  PL(ax, [[0, 1], [1, 1]], {c: C.mute, w: 1.6, dash: '6 6'}); DOT(ax, 1, 1, {c: C.red, fill: 'none', r: 11});
})();

/* ================= Section 3 · matched-filter demodulator ================= */
(() => { const s = SV('c8-basis'); if (!s) return;               // ψ(t), s0(t), s1(t)
  const P = [['*ψ*(*t*)', 1, [[1, '1/√*T*_b']]], ['*s*_0(*t*)', -1, [[-1, '−*A*']]], ['*s*_1(*t*)', 1, [[1, '*A*']]]];
  P.forEach((p, k) => {
    const x = 120 + k * 470, ax = AX(s, {x, y: 70, w: 300, h: 200, xr: [-0.2, 1.4], yr: [-1.3, 1.3], xt: [[1, '*T*_b', 0, 18]], yt: p[2], xl: 't', fs: 28});
    T(s, x + 150, 34, p[0], {fs: 30});
    PL(ax, [[-0.2, 0], [0, 0], [0, p[1]], [1, p[1]], [1, 0], [1.4, 0]], {c: k ? C.red : C.blue});
  });
})();
function mfRow(ax, pulse, hfun, kind) {                          // matched-filter output of one bit, by numeric convolution
  const N = 400, dt = 1 / N, P = [];
  for (let i = 0; i <= N; i++) { const t = i * dt; let acc = 0;
    for (let j = 0; j < N; j++) { const tau = (j + 0.5) * dt; acc += pulse(tau) * hfun(t - tau) * dt; } P.push([t, acc]); }
  return P;
}
(() => { const s = SV('c8-mfgrid'); if (!s) return;
  const nrz1 = t => (t >= 0 && t < 1 ? 1 : 0), man1 = t => (t >= 0 && t < 0.5 ? 1 : t >= 0.5 && t < 1 ? -1 : 0);
  const test = t => (t >= 0 && t < 1 ? (t >= 0.25 && t < 0.5 ? -1 : 1) : 0);   // +1, −1, +1, +1 on the four quarters
  const rows = [['polar NRZ, bit 1', nrz1, nrz1], ['polar NRZ, bit 0', t => -nrz1(t), nrz1], ['Manchester, bit 1', man1, man1],
                ['Manchester, bit 0', t => -man1(t), man1], ['test signal', test, test]];
  const cols = ['*g*(*t*)', '*h*(*t*) = *ψ*(*T*_b − *t*)', '*x*(*t*) = *g*(*t*) + *w*(*t*)', '*y*(*t*), sampled at *T*_b'];
  const X0 = [240, 600, 960, 1320], N = 400, z = GAUSS(RNG(11));
  cols.forEach((c, j) => T(s, X0[j] + 135, 30, c, {fs: 26}));
  rows.forEach((r, k) => {
    const y = 56 + k * 112, psi = r[2], h = t => psi(1 - t), last = k === rows.length - 1;
    T(s, 10, y + 50, r[0], {fs: 24, a: 'start'});
    const xt = [[0, '0'], [0.5, ''], [1, '*T*_b']], box = x0 => AX(s, {frame: true, x: x0, y, w: 270, h: 84, xr: [0, 1], yr: [-1.6, 1.6], fs: 20,
      xt: last ? xt : xt.map(t => [t[0], '']), yt: [[-1, '−1'], [1, '1']]});
    const xs = []; for (let j = 0; j < N; j++) xs.push(r[1]((j + 0.5) / N) + 0.25 * z());   // received samples, σ = 0.25 each
    let ax = box(X0[0]); FN(ax, t => r[1](Math.min(t, 0.99999)), 0, 1, 400, {c: C.blue, w: 2.6});
    ax = box(X0[1]); FN(ax, t => h(Math.max(t, 0.00001)), 0, 1, 400, {c: C.mute, w: 2.6});
    ax = box(X0[2]); PL(ax, xs.map((v, j) => [(j + 0.5) / N, v]), {c: C.blue, w: 1.2});
    const out = []; for (let i = 0; i <= N; i++) { const t = i / N; let a = 0;             // y(t) = ∫ x(τ) h(t − τ) dτ over [0, t]
      for (let j = 0; j < i; j++) a += xs[j] * h(t - (j + 0.5) / N) / N; out.push([t, a]); }
    ax = box(X0[3]); PL(ax, out, {c: C.green, w: 2.6});
    DOT(ax, 1, out[N][1], {c: C.red, fill: 'none', r: 9});
  });
})();
function seqFig(id, man) {                                       // a ten-bit sequence through the matched filter
  const s = SV(id); if (!s) return;
  const bits = [0, 1, 0, 1, 1, 0, 0, 1, 0, 0], NB = 10, N = 80;
  const psi = t => (man ? (t >= 0 && t < 0.5 ? 1 : t >= 0.5 && t < 1 ? -1 : 0) : (t >= 0 && t < 1 ? 1 : 0));
  const g = t => { const k = Math.floor(t); if (k < 0 || k >= NB) return 0; return (bits[k] ? 1 : -1) * psi(t - k); };
  const z = GAUSS(RNG(man ? 7 : 5)), x = [];
  for (let i = 0; i < NB * N; i++) x.push(g((i + 0.5) / N) + 1.0 * z());
  const H = 130, xt = [...Array(NB + 1).keys()].map(k => [k, String(k)]);
  const mk = (row, yl, yr) => AX(s, {frame: true, x: 100, y: 40 + row * (H + 40), w: 700, h: H, xr: [0, NB], yr, fs: 20, xt: row === 2 ? xt : xt.map(t => [t[0], '']), yt: yr[1] > 2 ? [[-3, '−3'], [0, '0'], [3, '3']] : [[-1, '−1'], [0, '0'], [1, '1']]});
  T(s, 470, 24, man ? 'Manchester' : 'polar NRZ', {fs: 28, b: true});
  let ax = mk(0, 'g', [-1.5, 1.5]); T(s, 14, 40 + H / 2 + 8, '*g*(*t*)', {fs: 26, a: 'start'});
  FN(ax, t => g(Math.min(t, NB - 1e-6)), 0, NB, NB * N, {c: C.blue, w: 2.4});
  bits.forEach((b, k) => T(s, ax.X(k + 0.5), 40 + 26, String(b), {fs: 22, c: b ? C.blue : C.red}));
  ax = mk(1, 'x', [-4, 4]); T(s, 14, 40 + (H + 40) + H / 2 + 8, '*x*(*t*)', {fs: 26, a: 'start'});
  PL(ax, x.map((v, i) => [(i + 0.5) / N, v]), {c: C.blue, w: 1.2});
  ax = mk(2, 'y', [-1.5, 1.5]); T(s, 14, 40 + 2 * (H + 40) + H / 2 + 8, '*y*(*t*)', {fs: 26, a: 'start'});
  const yv = [], yc = [];                                        // y(t) = ∫ x(τ) ψ(T_b − (t − τ)) dτ over the last bit
  for (let i = 0; i <= NB * N; i++) { let a = 0, c = 0;
    for (let j = Math.max(0, i - N); j < i; j++) { const tau = (j + 0.5) / N, w = psi(1 - (i / N - tau)) / N; a += x[j] * w; c += g(tau) * w; }
    yv.push([i / N, a]); yc.push([i / N, c]); }
  PL(ax, yc, {c: C.pale, w: 2.4}); PL(ax, yv, {c: C.green, w: 2.4});
  PL(ax, [[0, 0], [NB, 0]], {c: C.red, w: 1.6});
  for (let k = 1; k <= NB; k++) DOT(ax, k, yv[k * N][1], {c: C.red, fill: 'none', r: 8});
}
seqFig('c8-seqnrz', false); seqFig('c8-seqman', true);

/* ================= Section 4 · correlator ================= */
(() => { const s = SV('c8-corr'); if (!s) return;               // matched filter and correlator side by side
  let y = 120;
  T(s, 40, y + 10, '*x*(*t*)', {fs: 28}); LN(s, 80, y, 160, y, {c: C.ink, w: 2.4, arrow: true});
  BOX(s, 160, y - 50, 220, 100, '*ψ*(*T*_b − *t*)', {fs: 28}); LN(s, 380, y, 450, y, {c: C.ink, w: 2.4});
  SWITCH(s, 450, y); LN(s, 526, y, 640, y, {c: C.ink, w: 2.4, arrow: true});
  T(s, 420, y - 12, '*y*(*t*)', {fs: 24}); T(s, 590, y - 14, '*y*(*T*_b)', {fs: 24});
  T(s, 485, y - 60, 'sample at *t* = *T*_b', {fs: 22, c: C.mute}); T(s, 330, y + 100, 'MATCHED FILTER', {fs: 26, b: true, c: C.red});
  const x0 = 800;
  T(s, x0 + 30, y + 10, '*x*(*t*)', {fs: 28}); LN(s, x0 + 70, y, x0 + 150, y, {c: C.ink, w: 2.4, arrow: true});
  el('circle', {cx: x0 + 176, cy: y, r: 24, fill: '#fff', stroke: C.ink, 'stroke-width': 2.4}, s); T(s, x0 + 176, y + 10, '×', {fs: 34});
  LN(s, x0 + 176, y + 90, x0 + 176, y + 26, {c: C.ink, w: 2.4, arrow: true}); T(s, x0 + 176, y + 122, '*ψ*(*t*)', {fs: 28});
  LN(s, x0 + 200, y, x0 + 270, y, {c: C.ink, w: 2.4, arrow: true});
  BOX(s, x0 + 270, y - 50, 190, 100, '∫_0^{t} (·) *dτ*', {fs: 30}); LN(s, x0 + 460, y, x0 + 530, y, {c: C.ink, w: 2.4});
  SWITCH(s, x0 + 530, y); LN(s, x0 + 606, y, x0 + 720, y, {c: C.ink, w: 2.4, arrow: true});
  T(s, x0 + 495, y - 12, '*y*(*t*)', {fs: 24}); T(s, x0 + 670, y - 14, '*y*(*T*_b)', {fs: 24});
  T(s, x0 + 565, y - 60, 'sample at *t* = *T*_b', {fs: 22, c: C.mute}); T(s, x0 + 400, y + 100, 'CORRELATOR', {fs: 26, b: true, c: C.red});
})();
(() => { const s = SV('c8-corrvsmf'); if (!s) return;           // ramp basis: the two outputs agree only at T_b
  const ax = AX(s, {frame: true, x: 80, y: 14, w: s._w - 100, h: s._h - 90, xr: [0, 1], yr: [0, 1.1], fs: 22,
    xt: [[0, '0'], [0.5, '*T*_b/2'], [1, '*T*_b']], yt: [[0, '0'], [0.5, '0.5'], [1, '1']], xl: 't', yl: 'signal part / s_m', ylOff: 60});
  FN(ax, t => t * t * t, 0, 1, 200, {c: C.blue});
  FN(ax, t => 3 * (t * t / 2 - t * t * t / 6), 0, 1, 200, {c: C.green});
  DOT(ax, 0.5, 0.125, {c: C.blue, r: 7}); DOT(ax, 0.5, 0.3125, {c: C.green, r: 7}); DOT(ax, 1, 1, {c: C.red, fill: 'none', r: 11});
  el('rect', {x: 110, y: 36, width: 230, height: 92, fill: '#fff', stroke: C.grid, 'stroke-width': 1.5}, s);
  LN(s, 122, 66, 162, 66, {c: C.green, w: 3.2}); T(s, 172, 75, 'matched filter', {fs: 24, a: 'start'});
  LN(s, 122, 104, 162, 104, {c: C.blue, w: 3.2}); T(s, 172, 113, 'correlator', {fs: 24, a: 'start'});
})();

/* ================= Section 5 · probability of error ================= */
function pdfPair(id, o) {                                        // the two conditional densities f(y|s0), f(y|s1)
  const s = SV(id); if (!s) return;
  const v = o.v || 0.5, ax = AX(s, {frame: true, x: 110, y: 20, w: o.w || 900, h: o.h || 300, xr: [-4, 4], yr: [0, o.top || 0.65], fs: 24,
    xt: [[-1, '−*A*√*T*_b'], [0, '0'], [1, '*A*√*T*_b']], yt: [[0, '0'], [0.2, '0.2'], [0.4, '0.4'], [0.6, '0.6']], xl: 'y', yl: 'f_Y(y | s_m)'});
  FN(ax, y => gpdf(y, -1, v), -4, 4, 300, {c: C.blue}); FN(ax, y => gpdf(y, 1, v), -4, 4, 300, {c: C.red});
  T(s, ax.X(-1.9), ax.Y(0.5), '*f*_Y(*y*|*s*_0)', {fs: 26, c: C.blue}); T(s, ax.X(1.9), ax.Y(0.5), '*f*_Y(*y*|*s*_1)', {fs: 26, c: C.red});
  return ax;
}
pdfPair('c8-pdfs', {});
(() => { const s = SV('c8-dec'); if (!s) return;                // receiver with decision device
  const y = 90;
  T(s, 50, y - 22, 'PCM wave', {fs: 24}); T(s, 50, y + 40, '*s*(*t*)', {fs: 26});
  LN(s, 10, y, 140, y, {c: C.ink, w: 2.4, arrow: true}); SUM(s, 166, y);
  LN(s, 166, y + 110, 166, y + 30, {c: C.ink, w: 2.4, arrow: true}); T(s, 166, y + 140, 'white Gaussian noise *w*(*t*)', {fs: 24});
  LN(s, 192, y, 300, y, {c: C.ink, w: 2.4, arrow: true}); BOX(s, 300, y - 50, 200, 100, ['matched', 'filter'], {fs: 26});
  LN(s, 500, y, 560, y, {c: C.ink, w: 2.4}); SWITCH(s, 560, y); LN(s, 636, y, 760, y, {c: C.ink, w: 2.4, arrow: true});
  T(s, 700, y - 14, '*y*', {fs: 28}); T(s, 600, y + 50, 'sample at *t* = *T*_b', {fs: 22, c: C.mute});
  BOX(s, 760, y - 50, 200, 100, ['decision', 'device'], {fs: 26});
  LN(s, 860, y + 120, 860, y + 52, {c: C.ink, w: 2.4, arrow: true}); T(s, 860, y + 150, 'threshold *λ*', {fs: 24});
  LN(s, 960, y - 30, 1060, y - 30, {c: C.ink, w: 2.4, arrow: true}); LN(s, 960, y + 30, 1060, y + 30, {c: C.ink, w: 2.4, arrow: true});
  T(s, 1072, y - 22, 'decide 1 if *y* > *λ*', {fs: 26, a: 'start'}); T(s, 1072, y + 38, 'decide 0 if *y* < *λ*', {fs: 26, a: 'start'});
})();
(() => { const s = SV('c8-tails'); if (!s) return;               // the two error areas for a threshold λ
  const lam = -0.4, v = 0.5;
  [[-1, 'blue', '*P*(error | *s*_0)', l => [lam, 3.5]], [1, 'red', '*P*(error | *s*_1)', l => [-2.5, lam]]].forEach((p, k) => {
    const x = 110 + k * 760, ax = AX(s, {frame: true, x, y: 20, w: 600, h: 280, xr: p[0] < 0 ? [-3.5, 2] : [-2, 3.5], yr: [0, 0.65], fs: 22,
      xt: [[p[0], p[0] < 0 ? '−*A*√*T*_b' : '*A*√*T*_b'], [lam, '*λ*'], [0, '0']], yt: [[0, '0'], [0.2, '0.2'], [0.4, '0.4'], [0.6, '0.6']], xl: 'y', yl: k ? 'f_Y(y | s_1)' : 'f_Y(y | s_0)'});
    const r = p[3]();
    AREA(ax, y => gpdf(y, p[0], v), r[0], r[1], 200, {fill: C.fill});
    FN(ax, y => gpdf(y, p[0], v), -3.5, 3.5, 300, {c: C[p[1]]});
    PL(ax, [[lam, 0], [lam, 0.62]], {c: C.ink, w: 2, dash: '8 6'});
    T(s, ax.X(p[0] < 0 ? -2.3 : 2.3), ax.Y(0.5), p[2], {fs: 26, c: C.red});
  });
})();
(() => { const s = SV('c8-priors'); if (!s) return;              // weighted densities and λ_opt for three priors
  const v = 0.5, cases = [[0.8, 0.2], [0.5, 0.5], [0.2, 0.8]];
  cases.forEach((pp, k) => {
    const lam = (2 * v / 4) * Math.log(pp[0] / pp[1]);           // N0/(4A√Tb) ln(P0/P1) with A√Tb = 1, N0 = 2v
    const x = 90 + k * 560, ax = AX(s, {frame: true, x, y: 60, w: 440, h: 250, xr: [-3.5, 3.5], yr: [0, 0.5], fs: 22,
      xt: [[-2, '−2'], [0, '0'], [2, '2']], yt: k ? [] : [[0, '0'], [0.2, '0.2'], [0.4, '0.4']]});
    FN(ax, y => pp[0] * gpdf(y, -1, v), -3.5, 3.5, 260, {c: C.blue}); FN(ax, y => pp[1] * gpdf(y, 1, v), -3.5, 3.5, 260, {c: C.red});
    PL(ax, [[lam, 0], [lam, 0.48]], {c: C.ink, w: 2, dash: '8 6'});
    T(s, x + 220, 36, `*P*(*s*_0) = ${pp[0]}, *P*(*s*_1) = ${pp[1]}`, {fs: 24});
    T(s, x + 220, 60 + 250 + 72, `*λ*_{opt} = ${lam.toFixed(2).replace('-', '−')}`, {fs: 28, c: C.red});
  });
})();
(() => { const s = SV('c8-q'); if (!s) return;                   // Q(x) with its tail area
  const ax = AX(s, {frame: true, x: 110, y: 20, w: s._w - 160, h: 330, xr: [-4, 4], yr: [0, 1.05], fs: 24,
    xt: [[-4, '−4'], [-2, '−2'], [0, '0'], [2, '2'], [4, '4']], yt: [[0, '0'], [0.5, '0.5'], [1, '1']], xl: 'x', yl: 'Q(x)'});
  FN(ax, Q, -4, 4, 300, {c: C.blue});
  DOT(ax, 0, 0.5, {c: C.red, r: 7}); T(s, ax.X(0) + 16, ax.Y(0.5) - 12, '*Q*(0) = 1/2', {fs: 24, a: 'start', c: C.red});
})();
(() => { const s = SV('c8-qtail'); if (!s) return;               // standard normal density, tail beyond x
  const ax = AX(s, {frame: true, x: 90, y: 20, w: 560, h: 250, xr: [-4, 4], yr: [0, 0.44], fs: 24,
    xt: [[-1.2, '−*x*'], [0, '0'], [1.2, '*x*']], yt: [[0, '0'], [0.2, '0.2'], [0.4, '0.4']], xl: 'z', yl: 'f_X(z)', ylOff: 66});
  AREA(ax, z => gpdf(z, 0, 1), 1.2, 4, 120); AREA(ax, z => gpdf(z, 0, 1), -4, -1.2, 120);
  FN(ax, z => gpdf(z, 0, 1), -4, 4, 300, {c: C.blue});
  T(s, ax.X(2.4), ax.Y(0.12), '*Q*(*x*)', {fs: 26, c: C.red}); T(s, ax.X(-2.4), ax.Y(0.12), '*Q*(*x*)', {fs: 26, c: C.red});
})();
function berFig(id, mark) { const s = SV(id); if (!s) return;  // P_e = Q(√(2Eb/N0)) against Eb/N0 in dB
  const ax = AX(s, {frame: true, logy: true, x: 130, y: 20, w: s._w - 160, h: s._h - 110, xr: [0, 10], yr: [-6, -1], fs: 26,
    xt: [[0, '0'], [2, '2'], [4, '4'], [6, '6'], [8, '8'], [10, '10']], yt: [[1e-6, '10^{−6}'], [1e-5, '10^{−5}'], [1e-4, '10^{−4}'], [1e-3, '10^{−3}'], [1e-2, '10^{−2}'], [1e-1, '10^{−1}']],
    xl: 'E_b/N_0 (dB)', yl: 'P_e', ylOff: 90});
  FN(ax, d => Q(Math.sqrt(2 * Math.pow(10, d / 10))), 0, 10, 200, {c: C.blue});
  if (mark) { PL(ax, [[0, 1e-5], [9.59, 1e-5], [9.59, 1e-6]], {c: C.red, w: 2, dash: '8 6'}); DOT(ax, 9.59, 1e-5, {c: C.red, r: 8}); }
}
berFig('c8-ber', false); berFig('c8-ber2', true);

/* ================= Section 6 · intersymbol interference ================= */
(() => { const s = SV('c8-isisys'); if (!s) return;              // baseband system
  const y = 80, L = (a, b) => LN(s, a, y, b, y, {c: C.ink, w: 2.4, arrow: true});
  T(s, 40, y - 14, 'bits', {fs: 22}); T(s, 40, y + 22, '{*b*_k}', {fs: 24}); L(70, 110);
  BOX(s, 110, y - 44, 180, 88, ['pulse-amplitude', 'modulator'], {fs: 22}); L(290, 350); T(s, 320, y - 12, '{*a*_k}', {fs: 22});
  BOX(s, 350, y - 44, 140, 88, ['transmit', 'filter *g*(*t*)'], {fs: 22}); L(490, 550); T(s, 520, y - 12, '*s*(*t*)', {fs: 22});
  BOX(s, 550, y - 44, 140, 88, ['channel', '*h*(*t*)'], {fs: 22}); L(690, 760); SUM(s, 786, y, 24);
  LN(s, 786, y + 100, 786, y + 26, {c: C.ink, w: 2.4, arrow: true}); T(s, 786, y + 126, 'noise *w*(*t*)', {fs: 22});
  L(810, 870); T(s, 840, y - 12, '*x*(*t*)', {fs: 22});
  BOX(s, 870, y - 44, 150, 88, ['receive', 'filter *c*(*t*)'], {fs: 22}); LN(s, 1020, y, 1070, y, {c: C.ink, w: 2.4}); T(s, 1046, y - 12, '*y*(*t*)', {fs: 22});
  SWITCH(s, 1070, y, 60); L(1136, 1220); T(s, 1100, y + 46, '*t*_i = *iT*_b', {fs: 22, c: C.mute});
  BOX(s, 1220, y - 44, 140, 88, ['decision', 'device'], {fs: 22}); LN(s, 1290, y + 110, 1290, y + 46, {c: C.ink, w: 2.4, arrow: true}); T(s, 1290, y + 134, 'threshold *λ*', {fs: 22});
  L(1360, 1420); T(s, 1430, y + 8, 'bits', {fs: 22, a: 'start'});
  [[20, 520, 'transmitter'], [520, 830, 'channel'], [830, 1500, 'receiver']].forEach(r => {
    LN(s, r[0] + 6, 236, r[1] - 6, 236, {c: C.mute, w: 1.6, arrow: true, arrow2: true, mk: 'mute'}); T(s, (r[0] + r[1]) / 2, 266, r[2], {fs: 22, c: C.mute}); });
})();
const smooth = t => 0.5 * (erfc((-t) / 0.22 / Math.SQRT2) - erfc((1 - t) / 0.22 / Math.SQRT2));  // rect of width T_b through a smooth low-pass
(() => { const s = SV('c8-spread'); if (!s) return;              // one pulse in, one wider pulse out
  [[1, '1'], [-1, '0']].forEach((p, k) => {
    const y = 20 + k * 200;
    let ax = AX(s, {x: 60, y, w: 300, h: 140, xr: [-0.6, 1.6], yr: [-1.2, 1.2], xt: [[0, '0', 0, -16], [1, '*T*_b', 0, 24]], xl: 't', fs: 24, yaxis: false});
    PL(ax, [[-0.6, 0], [0, 0], [0, p[0]], [1, p[0]], [1, 0], [1.6, 0]], {c: C.blue});
    T(s, 20, y + 80, `"${p[1]}"`, {fs: 26});
    LN(s, 420, y + 70, 520, y + 70, {c: C.red, w: 3, arrow: true, mk: 'red'}); T(s, 470, y + 52, '∗ *h*(*t*)', {fs: 24, c: C.red});
    ax = AX(s, {x: 580, y, w: 300, h: 140, xr: [-0.6, 1.6], yr: [-1.2, 1.2], xt: [[0, '0', 0, -16], [1, '*T*_b', 0, 24]], xl: 't', fs: 24, yaxis: false});
    FN(ax, t => p[0] * smooth(t), -0.6, 1.6, 200, {c: C.green});
  });
})();
(() => { const s = SV('c8-isisum'); if (!s) return;              // bits 101101: each received pulse and their sum
  const bits = [1, 0, 1, 1, 0, 1], a = bits.map(b => (b ? 1 : -1));
  const ax = AX(s, {frame: true, x: 90, y: 50, w: 900, h: s._h - 110, xr: [-0.3, 6.3], yr: [-1.3, 1.3], fs: 22,
    xt: [[0, '0'], [1, '*T*_b'], [2, '2*T*_b'], [3, '3*T*_b'], [4, '4*T*_b'], [5, '5*T*_b'], [6, '6*T*_b']], yt: [[-1, '−1'], [0, '0'], [1, '1']], xl: 't'});
  PL(ax, [[-0.3, 0], [0, 0]].concat(a.flatMap((v, k) => [[k, v], [k + 1, v]])).concat([[6, 0], [6.3, 0]]), {c: C.pale, w: 2});
  a.forEach((v, k) => FN(ax, t => v * smooth(t - k), -0.3, 6.3, 260, {c: C.blue, w: 1.6, dash: '6 5'}));
  FN(ax, t => a.reduce((acc, v, k) => acc + v * smooth(t - k), 0), -0.3, 6.3, 400, {c: C.green, w: 3.2});
  bits.forEach((b, k) => T(s, ax.X(k + 0.5), 38, String(b), {fs: 26, c: C.blue, b: true}));
})();
(() => { const s = SV('c8-twotap'); if (!s) return;              // a pulse whose samples leak into the neighbours
  const ax = AX(s, {x: 50, y: 50, w: s._w - 110, h: s._h - 90, xr: [-3.4, 3.4], yr: [-0.2, 1.15], fs: 24,
    xt: [[-3, '−3*T*_b'], [-2, '−2*T*_b'], [-1, '−*T*_b'], [1, '*T*_b'], [2, '2*T*_b'], [3, '3*T*_b']], yt: [[1, '1'], [0.2, '0.2']], xl: 't', yl: 'p(t)'});
  const n = Math.log(0.2) / Math.log(0.5), p = t => (Math.abs(t) >= 2 ? 0 : Math.pow((1 + Math.cos(Math.PI * t / 2)) / 2, n));   // p(0) = 1, p(±T_b) = 0.2, p(kT_b) = 0 for |k| ≥ 2
  FN(ax, p, -3.4, 3.4, 300, {c: C.blue});
  [-1, 0, 1].forEach(k => { PL(ax, [[k, 0], [k, p(k)]], {c: C.red, w: 2, dash: '6 5'}); DOT(ax, k, p(k), {c: C.red, r: 7}); });
  [-3, -2, 2, 3].forEach(k => DOT(ax, k, 0, {c: C.red, r: 7}));                  // zero samples further out
})();

/* ================= Section 7 · eye diagram ================= */
const ramp = t => (t <= 0 ? 0 : t >= 1 ? 1 : 0.5 - 0.5 * Math.cos(Math.PI * t));   // a smooth 0 → 1 transition over one bit
(() => { const s = SV('c8-eyeform'); if (!s) return;             // eight 3-bit patterns of unipolar NRZ, then their overlay
  const pats = ['000', '100', '010', '110', '001', '101', '011', '111'];
  const sig = (p, t) => { const b = [...p].map(Number), k = Math.min(2, Math.floor(t)), u = t - k;   // value with smooth edges at bit borders
    const prev = k ? b[k - 1] : b[0]; return u < 0.5 && prev !== b[k] ? prev + (b[k] - prev) * ramp(u + 0.5) : (u >= 0.5 && k < 2 && b[k + 1] !== b[k] ? b[k] + (b[k + 1] - b[k]) * ramp(u - 0.5) : b[k]); };
  pats.forEach((p, i) => {
    const x = 20 + (i % 4) * 250, y = 40 + Math.floor(i / 4) * 150;
    const ax = AX(s, {frame: true, grid: false, x, y, w: 210, h: 80, xr: [0, 3], yr: [-0.2, 1.2], fs: 18});
    FN(ax, t => sig(p, Math.min(t, 2.9999)), 0, 3, 150, {c: C.blue, w: 2.4});
    T(s, x + 105, y - 10, p, {fs: 22, b: true});
  });
  const ax = AX(s, {frame: true, x: 1060, y: 40, w: 520, h: 230, xr: [0.5, 2.5], yr: [-0.2, 1.2], fs: 22, xt: [[1, '*T*_b'], [2, '2*T*_b']], yt: [[0, '0'], [1, '1']], xl: 't'});
  pats.forEach(p => FN(ax, t => sig(p, t), 0.5, 2.5, 200, {c: C.blue, w: 2.4}));
  T(s, 1320, 24, 'all eight overlaid: the eye', {fs: 24, b: true});
  LN(s, 1010, 150, 1050, 150, {c: C.red, w: 3, arrow: true, mk: 'red'});
})();
(() => { const s = SV('c8-eyeint'); if (!s) return;              // reading an eye diagram
  const cx = 560, cy = 280, W = 360, top = 140, bot = 420;
  el('rect', {x: cx - W - 40, y: top - 30, width: 2 * W + 80, height: 30, fill: '#E4E8F2', stroke: C.mute, 'stroke-width': 1.5}, s);
  el('rect', {x: cx - W - 40, y: bot, width: 2 * W + 80, height: 30, fill: '#E4E8F2', stroke: C.mute, 'stroke-width': 1.5}, s);
  const band = (x1, y1, x2, y2) => el('path', {d: `M${x1} ${y1 - 10}L${x2} ${y2 - 10}L${x2} ${y2 + 10}L${x1} ${y1 + 10}Z`, fill: '#C9D3EA', stroke: C.blue, 'stroke-width': 1.5, opacity: 0.85}, s);
  band(cx - W, bot - 10, cx, top + 10); band(cx - W, top + 10, cx, bot - 10); band(cx, top + 10, cx + W, bot - 10); band(cx, bot - 10, cx + W, top + 10);
  const xin = y => cx - W + W * (y - top - 10) / (bot - top - 20);   // left edge of the opening at height y
  LN(s, cx - W - 60, cy, cx + W + 15, cy, {c: C.mute, w: 1.6, dash: '10 8'});                     // decision threshold
  LN(s, cx, 72, cx, bot + 40, {c: C.mute, w: 1.6, dash: '10 8'}); T(s, cx, 60, 'best sampling time', {fs: 26, b: true});
  LN(s, cx + 24, top + 12, cx + 24, cy - 4, {c: C.green, w: 2.6, arrow: true, arrow2: true, mk: 'green'});           // trace to threshold
  T(s, cx + 40, 100, 'margin over noise', {fs: 22, a: 'start', c: C.green});
  LN(s, cx - 24, top - 2, cx - 24, top + 22, {c: C.red, w: 2.6, arrow: true, arrow2: true, mk: 'red'});               // band thickness
  T(s, cx - 40, 100, 'distortion at the sampling time', {fs: 22, a: 'end', c: C.red});
  LN(s, cx - W / 2 - 10, cy - 30, cx - W / 2 + 70, cy - 30 - 64, {c: C.blue, w: 2.6, arrow: true, arrow2: true, mk: 'blue'});
  T(s, 20, 200, 'slope: sensitivity', {fs: 22, a: 'start', c: C.blue}); T(s, 20, 224, 'to timing error', {fs: 22, a: 'start', c: C.blue});
  LN(s, 186, 214, cx - W / 2 - 12, cy - 30, {c: C.blue, w: 1.2, dash: '4 4'});                                          // leader to the slope arrow
  LN(s, cx + W / 2 - 26, cy, cx + W / 2 + 26, cy, {c: C.red, w: 2.6, arrow: true, arrow2: true, mk: 'red'});         // spread of the crossing
  T(s, cx + W + 30, cy - 6, 'zero-crossing', {fs: 22, a: 'start', c: C.red}); T(s, cx + W + 30, cy + 18, 'distortion (jitter)', {fs: 22, a: 'start', c: C.red});
  LN(s, xin(cy + 18) + 12, cy + 18, 2 * cx - xin(cy + 18) - 12, cy + 18, {c: C.ink, w: 2.4, arrow: true, arrow2: true});
  T(s, cx, bot + 80, 'black arrow: interval over which the signal can be sampled', {fs: 22});
})();
function eyeFig(s, x0, a, snr, seed) {                         // one eye diagram of polar raised-cosine signalling, at x0
  const NB = 46, SP = 24, L = 8, r = RNG(seed), z = GAUSS(RNG(seed + 100));
  const b = []; for (let k = 0; k < NB; k++) b.push(r() < 0.5 ? -1 : 1);
  const sig = []; for (let i = 0; i < NB * SP; i++) { const t = i / SP; let v = 0;
    for (let k = Math.max(0, Math.floor(t) - L); k <= Math.min(NB - 1, Math.floor(t) + L); k++) v += b[k] * RC(t - k, a); sig.push(v); }
  const pw = sig.reduce((u, v) => u + v * v, 0) / sig.length;                // average signal power
  const sd = snr == null ? 0 : Math.sqrt(pw / Math.pow(10, snr / 10));         // SNR = signal power / noise variance per sample
  const ax = AX(s, {frame: true, x: x0 + 60, y: 10, w: 290, h: s._h - 50, xr: [-0.5, 0.5], yr: [-2, 2], fs: 20,
    xt: [[-0.5, '−*T*_b/2'], [0, '0'], [0.5, '*T*_b/2']], yt: [[-1, '−1'], [0, '0'], [1, '1']]});
  let d = '';
  for (let k = L; k < NB - L; k++) { for (let j = -SP / 2; j <= SP / 2; j++) { const i = k * SP + j;
    d += (j === -SP / 2 ? 'M' : 'L') + f1(ax.X(j / SP)) + ' ' + f1(ax.Y(sig[i] + sd * z())); } }
  el('path', {d, fill: 'none', stroke: C.blue, 'stroke-width': 1.3, opacity: 0.7, 'clip-path': ax.clip}, ax.g);
}
[[0, 0], [0.5, 1], [1, 2]].forEach(p => { const s = SV(`c8-eyerow${p[1]}`); if (!s) return;   // one row: no noise, SNR 10, 30, 50 dB
  [null, 10, 30, 50].forEach((q, k) => eyeFig(s, k * 386, p[0], q, 31)); });

/* ================= Sections 8–10 · Nyquist criterion, Nyquist channel, raised cosine ================= */
(() => { const s = SV('c8-nyqP'); if (!s) return;                // rectangular spectrum
  const ax = AX(s, {x: 40, y: 60, w: 520, h: 200, xr: [-1, 1], yr: [0, 1.2], xt: [[-0.5, '−*W*'], [0, '0'], [0.5, '*W*']], xl: 'f', yl: 'P(f)', fs: 26});
  PL(ax, [[-1, 0], [-0.5, 0], [-0.5, 1], [0.5, 1], [0.5, 0], [1, 0]], {c: C.blue});
  T(s, ax.X(0.25), ax.Y(1) - 14, '1/(2*W*)', {fs: 26});
})();
(() => { const s = SV('c8-sinc'); if (!s) return;               // p(t) = sinc(2Wt), zero at every k T_b
  const ax = AX(s, {x: 40, y: 50, w: 720, h: 240, xr: [-4.4, 4.4], yr: [-0.3, 1.15], fs: 24,
    xt: [[-3, '−3*T*_b'], [-2, '−2*T*_b'], [-1, '−*T*_b'], [1, '*T*_b'], [2, '2*T*_b'], [3, '3*T*_b']], yt: [[1, '1']], xl: 't', yl: 'p(t)'});
  FN(ax, sinc, -4.4, 4.4, 500, {c: C.blue});
  [-4, -3, -2, -1, 1, 2, 3, 4].forEach(k => DOT(ax, k, 0, {c: C.red, r: 7}));
})();
(() => { const s = SV('c8-nyqtile'); if (!s) return;            // shifted copies of the rectangle tile the axis
  const ax = AX(s, {x: 40, y: 70, w: 1000, h: 170, xr: [-2.2, 2.2], yr: [0, 1.3], fs: 24, yaxis: false,
    xt: [[-1.5, '−3*W*'], [-0.5, '−*W*'], [0.5, '*W*'], [1.5, '3*W*']], xl: 'f'});
  [[-1, C.red, '*P*(*f* + 2*W*)'], [0, C.green, '*P*(*f*)'], [1, C.blue, '*P*(*f* − 2*W*)']].forEach(p => {
    PL(ax, [[p[0] - 0.5, 0], [p[0] - 0.5, 1], [p[0] + 0.5, 1], [p[0] + 0.5, 0]], {c: p[1]});
    T(s, ax.X(p[0]), ax.Y(1) - 44, p[2], {fs: 24, c: p[1]}); T(s, ax.X(p[0]), ax.Y(1) - 14, '*T*_b', {fs: 24}); });
  T(s, ax.X(-1.95), ax.Y(0.5), '⋯', {fs: 40}); T(s, ax.X(1.95), ax.Y(0.5), '⋯', {fs: 40});
})();
(() => { const s = SV('c8-rcP'); if (!s) return;                 // raised-cosine spectra
  const ax = AX(s, {frame: true, x: 100, y: 20, w: 620, h: 320, xr: [-1.05, 1.05], yr: [0, 1.1], fs: 22,
    xt: [[-1, '−2*W*'], [-0.5, '−*W*'], [0, '0'], [0.5, '*W*'], [1, '2*W*']], yt: [[0, '0'], [0.5, '*T*_b/2'], [1, '*T*_b']], xl: 'f', yl: 'P(f)'});
  [[0, C.blue], [0.5, C.red], [1, C.ink]].forEach(p => FN(ax, f => PRC(f, p[0]), -1.05, 1.05, 420, {c: p[1]}));
  el('rect', {x: 108, y: 26, width: 138, height: 120, fill: '#fff', stroke: C.grid, 'stroke-width': 1.5}, s);
  [[0, C.blue], [0.5, C.red], [1, C.ink]].forEach((p, k) => { LN(s, 116, 54 + k * 36, 150, 54 + k * 36, {c: p[1], w: 3.2}); T(s, 158, 62 + k * 36, `*α* = ${p[0]}`, {fs: 24, a: 'start'}); });
})();
(() => { const s = SV('c8-rcp'); if (!s) return;                 // raised-cosine pulses
  const ax = AX(s, {frame: true, x: 100, y: 20, w: 620, h: 320, xr: [-3, 3], yr: [-0.3, 1.1], fs: 22,
    xt: [[-3, '−3*T*_b'], [-2, '−2*T*_b'], [-1, '−*T*_b'], [0, '0'], [1, '*T*_b'], [2, '2*T*_b'], [3, '3*T*_b']], yt: [[0, '0'], [0.5, '0.5'], [1, '1']], xl: 't', yl: 'p(t)'});
  [[0, C.blue], [0.5, C.red], [1, C.ink]].forEach(p => FN(ax, t => RC(t, p[0]), -3, 3, 600, {c: p[1]}));
})();
(() => { const s = SV('c8-fold'); if (!s) return;                // copies of a raised cosine add up to a constant
  const a = 0.5;
  let ax = AX(s, {frame: true, x: 100, y: 20, w: 620, h: 280, xr: [-1.05, 1.05], yr: [0, 1.15], fs: 22,
    xt: [[-1, '−2*W*'], [-0.5, '−*W*'], [0, '0'], [0.5, '*W*'], [1, '2*W*']], yt: [[0, '0'], [0.5, '*T*_b/2'], [1, '*T*_b']], xl: 'f'});
  [[-1, C.blue], [0, C.red], [1, C.ink]].forEach(p => FN(ax, f => PRC(f - p[0], a), -1.05, 1.05, 420, {c: p[1]}));
  [[-1, C.blue, '*P*(*f* + 2*W*)'], [0, C.red, '*P*(*f*)'], [1, C.ink, '*P*(*f* − 2*W*)']].forEach((p, k) => T(s, ax.X(p[0] * 0.75), ax.Y(1) - 10 - (k === 1 ? 0 : 0), p[2], {fs: 22, c: p[1]}));
  LN(s, 750, 160, 830, 160, {c: C.blue, w: 3, arrow: true, mk: 'blue'}); T(s, 790, 140, 'add', {fs: 24, c: C.blue});
  ax = AX(s, {frame: true, x: 900, y: 20, w: 520, h: 280, xr: [-1.05, 1.05], yr: [0, 1.15], fs: 22,
    xt: [[-1, '−2*W*'], [-0.5, '−*W*'], [0, '0'], [0.5, '*W*'], [1, '2*W*']], yt: [[0, '0'], [0.5, '*T*_b/2'], [1, '*T*_b']], xl: 'f'});
  FN(ax, f => PRC(f, a) + PRC(f - 1, a) + PRC(f + 1, a) + PRC(f - 2, a) + PRC(f + 2, a), -1.05, 1.05, 420, {c: C.green});
  T(s, ax.X(0), ax.Y(1) + 34, 'sum of all copies = *T*_b', {fs: 24, c: C.green});
})();
(() => { const s = SV('c8-rcbands'); if (!s) return;             // the bands of one raised-cosine spectrum
  const a = 0.5, ax = AX(s, {x: 40, y: 60, w: 760, h: 200, xr: [-1.1, 1.1], yr: [0, 1.2], fs: 24, yaxis: false,
    xt: [[-0.75, '−(1+*α*)*W*'], [-0.25, '−*f*_1', 0, -8], [0.25, '*f*_1', 0, 8], [0.75, '(1+*α*)*W*']], xl: 'f'});
  FN(ax, f => PRC(f, a), -1.1, 1.1, 400, {c: C.blue});
  PL(ax, [[0.5, 0], [0.5, 1.1]], {c: C.mute, w: 1.6, dash: '6 6'}); T(s, ax.X(0.5), ax.Y(1.1) - 8, '*W*', {fs: 24});
  const br = (x1, x2, y, t, c) => { LN(s, ax.X(x1) + 4, y, ax.X(x2) - 4, y, {c, w: 2.4, arrow: true, arrow2: true, mk: c === C.red ? 'red' : c === C.green ? 'green' : 'blue'}); T(s, ax.X((x1 + x2) / 2), y - 12, t, {fs: 22, c}); };
  br(-0.25, 0.25, 40, 'passband (flat)', C.green); br(0.25, 0.75, 40, 'transition band', C.red); br(0.5, 0.75, 108, '*αW*', C.blue);
  T(s, ax.X(0.95), ax.Y(0.3), 'stopband', {fs: 22, c: C.mute});
})();
}
