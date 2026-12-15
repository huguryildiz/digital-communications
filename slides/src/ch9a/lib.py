"""Slide and drawing helpers for the Chapter 9A deck (writes the same markup as the EE 304 decks)."""
import html, math, re

CRUMB = 'EE 413 &nbsp;|&nbsp; Ch. 9A &nbsp;|&nbsp; Signal Space and Optimum Receivers'
RULE = ('<svg class="rule" width="1664" height="8" aria-label="Title rule"><rect y="3" width="1664" height="2" fill="#D5D9E6"/>'
        '<rect width="180" height="8" fill="#C8102E"/></svg>')
ACCENT = ('<svg width="180" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 48px">'
          '<rect width="180" height="8" fill="#C8102E"/></svg>')
BOOK = ('<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#1C2A5E" stroke-width="1.8" stroke-linecap="round" '
        'stroke-linejoin="round" aria-label="Open book icon" style="flex:none"><path d="M3 5.5C5.5 4.5 8.5 4.5 12 6c3.5-1.5 6.5-1.5 9-.5V19c-2.5-1-5.5-1-9 .5-3.5-1.5-6.5-1.5-9-.5z"/>'
        '<path d="M12 6v13.5"/></svg>')
CHECK = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#C8102E" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-label="Check icon"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/></svg>')

INK, RED, BLUE, NAVY, GREEN, GREY = '#23264A', '#C8102E', '#1F5FBF', '#1C2A5E', '#1E7B4F', '#8A8FA8'
GOLD, PALE, SKY, MINT, ROSE = '#F6E3A1', '#D5D9E6', '#BFEAF5', '#CDEBD8', '#F4CFCF'
FONT = "'Source Sans 3',Arial,sans-serif"

E = lambda s: html.escape(s, quote=False)          # TeX into HTML text


def md(t):
    """Inline text: $...$ becomes a KaTeX span, the rest is kept as HTML.
    Simple symbols are written as Unicode so the converted deck can keep the line as text."""
    def flat(x):
        x = re.sub(r"\\(psi|sigma|mu|lambda|theta)(?![a-z])", lambda g: GREEK[g.group(1)], x)
        x = re.sub(r"\\bar\s*\{?([A-Za-z])\}?", lambda g: ' ' + g.group(1) + '\u0304', x)
        x = x.replace('\\lVert', '‖').replace('\\rVert', '‖')
        return x
    t = re.sub(r'(\$.+?\$)|([^$]+)', lambda m: m.group(1) or plain_sub(m.group(2)), t)
    return re.sub(r'\$(.+?)\$', lambda m: f'<span class="m">{E(flat(m.group(1)))}</span>', t)


# Unicode subscript letters and digits
SUB = dict(zip('0123456789aehijklmnoprstuvx', '₀₁₂₃₄₅₆₇₈₉ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ'))


def plain_sub(x):
    """Plain text: X_k or X_{kj} becomes a Unicode subscript, or inline math when a letter has none."""
    def one(g):
        base, sub = g.group(1), g.group(2) or g.group(3)
        if all(c in SUB for c in sub):
            return base + ''.join(SUB[c] for c in sub)
        return f'${base}_{{{sub}}}$'
    return re.sub(r'(?<![A-Za-z])([A-Za-zα-ωΑ-Ω]\u0304?)_(?:\{([A-Za-z0-9]+)\}|([A-Za-z0-9]+))', one, x)


GREEK = {'psi': 'ψ', 'sigma': 'σ', 'mu': 'μ', 'lambda': 'λ', 'theta': 'θ'}


def M(tex, size=46, cls='', style=''):
    """Display mathematics."""
    c = ('M ' + cls).strip()
    return f'<div class="{c}" style="font-size:{size}px;margin:0;{style}">{E(tex)}</div>'


def sub(t, size=36):
    """A small blue subheading (plain text, so it stays text in the converted deck)."""
    return f'<p style="font-size:{size}px;font-weight:700;color:#1F5FBF;margin:0 0 10px">{md(t)}</p>'


def lead(t, style='', cls=''):
    c = ('lead ' + cls).strip()
    return f'<p class="{c}" style="{style}">{md(t)}</p>'


def ann(t, style=''):
    return f'<p class="ann" style="{style}">{md(t)}</p>'


def ul(items, size=40, cls='b', gap=14, frag=False):
    f = ' f' if frag else ''
    rows = ''.join(f'<li class="{f.strip()}" style="font-size:{size}px;margin:0 0 {gap}px">{md(i)}</li>' for i in items)
    return f'<ul class="{cls}">{rows}</ul>'


def step(n, tex, note=None, size=44, mt=26, frag=True):
    """One numbered derivation step: the equation and what it uses."""
    f = ' f' if frag else ''
    a = ann(note, 'margin-top:6px') if note else ''
    return (f'<div class="nstep{f}" style="margin-top:{mt}px"><span class="n">{n}</span>'
            f'<div>{M(tex, size)}{a}</div></div>')


def tbox(tab, body, cls='', style=''):
    return (f'<div class="tbox {cls}" style="{style}"><p class="tab">{md(tab)}</p>'
            f'<div class="tbody">{body}</div></div>')


def card(h, body, cls='', style=''):
    return f'<div class="card {cls}" style="{style}"><h3>{md(h)}</h3>{body}</div>'


def hd(eb, title, st=None):
    s = f'<p class="st">{md(st)}</p>' if st else ''
    return (f'<div class="hd"><div class="crumb"><p>{CRUMB}</p><p class="eb">{E(eb)}</p></div>'
            f'<h2>{md(title)}</h2>{s}{RULE}</div>')


def slide(eb, title, body, st=None, cls='', note='', align=''):
    a = f'<aside>{E(note)}</aside>' if note else ''
    c = ('slide ' + cls).strip()
    return (f'<section class="{c}" data-p="">\n {hd(eb, title, st)}\n'
            f' <div class="stage" style="{align}">\n{body}\n </div>\n {a}\n</section>\n')


def opener(n, title, chips, note=''):
    gv = ''.join(f'<span class="gv">{md(c)}</span>' for c in chips)
    return (f'<section class="slide dark" data-p="">\n <div class="hd"><p class="eb" style="display:none">{E(title)}</p></div>\n'
            f' <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center">\n  <div>\n'
            f'   <p class="op-eb">CHAPTER 9A &nbsp;•&nbsp; Signal Space and Optimum Receivers</p>\n   {ACCENT}\n'
            f'   <p class="op-n">Section {n}</p>\n   <p class="op-t" style="margin-top:20px">{md(title)}</p>\n'
            f'   <div class="gvs" style="margin-top:44px">{gv}</div>\n  </div>\n  <p class="bignum">{n}</p>\n </div>\n'
            f' <aside>{E(note)}</aside>\n</section>\n')


def example(eb, title, st, tag, given, parts, on, sol_label, steps, note='', panel_w=640, extra_panel=''):
    """A worked example: problem panel left (current parts highlighted), numbered solution steps right."""
    qs = ''.join(f'<p class="q{" on" if k in on else ""}"><b>({k})</b> {md(t)}</p>' for k, t in parts)
    return (f'<section class="slide tint" data-p="">\n {hd(eb, title, st)}\n'
            f' <div class="ex" style="grid-template-columns:{panel_w}px 1fr">\n  <div class="panel">\n'
            f'   <div class="ph">{BOOK}<p class="gt">{tag}</p></div>\n   <p class="gx">{md(given)}</p>\n   {qs}{extra_panel}\n  </div>\n'
            f'  <div class="solv">\n   <div class="srow">{CHECK}<p>{sol_label}</p></div>\n{steps}\n  </div>\n </div>\n'
            f' <aside>{E(note)}</aside>\n</section>\n')


def summary(eb, st, cards, error, note='', gap=18):
    """Section summary: the key results in one card (one drawing), then the common error."""
    rows = r'\\[4pt] '.join(r'\text{' + h + r'}\quad & ' + t for h, t in cards)
    body = M(r'\begin{aligned}' + rows + r'\end{aligned}', 36)
    err = error and (f'<div class="tbox" style="margin-top:{gap}px"><p class="tab">Common error</p>'
           f'<div class="tbody"><p style="font-size:30px">{md(error)}</p></div></div>')
    return (f'<section class="slide dark" data-p="">\n {hd(eb, "Summary", st)}\n <div class="stage">\n'
            f'  <div class="card" style="padding:30px 40px"><h3>Key results</h3>{body}</div>\n  {err or ""}\n </div>\n'
            f' <aside>{E(note)}</aside>\n</section>\n')


# ---------------- drawings ----------------
_mk = [0]


def lab(s):
    """Label markup: x_{k} subscript, x^{2} superscript, *x* italic-free; returns tspans."""
    out, i = '', 0
    for m in re.finditer(r'([_^])\{([^}]*)\}|([_^])(.)', s):
        out += E(s[i:m.start()])
        kind, body = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        shift = '0.3em' if kind == '_' else '-0.55em'
        back = '-0.3em' if kind == '_' else '0.55em'
        out += f'<tspan dy="{shift}" font-size="70%">{E(body)}</tspan><tspan dy="{back}"> </tspan>'
        i = m.end()
    return out + E(s[i:])


def T(x, y, s, size=32, anchor='middle', color=INK, italic=False, weight=400):
    st = f"font-family:{FONT};font-size:{size}px;font-weight:{weight};fill:{color}" + (';font-style:italic' if italic else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{st}">{lab(s)}</text>'


def svg(w, h, label, body, top=0, left=0, style=''):
    _mk[0] += 1
    mid = f'c9m{_mk[0]}'
    body = body.replace('MARK', mid)
    return (f'<svg width="{w}" height="{h}" viewBox="{left} {top} {w} {h}" aria-label="{E(label)}" style="flex:none;{style}">'
            f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0L10 5L0 10z" fill="{INK}"/></marker>'
            f'<marker id="{mid}r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0L10 5L0 10z" fill="{RED}"/></marker>'
            f'<marker id="{mid}b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker></defs>{body}</svg>')


def line(x1, y1, x2, y2, color=INK, w=2.5, dash=None, arrow=None, both=False):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    suf = {INK: '', RED: 'r', BLUE: 'b'}.get(color, '')
    a = f' marker-end="url(#MARK{suf})"' if arrow else ''
    if both:
        a += f' marker-start="url(#MARK{suf})"'
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}{a}/>'


def path(pts, color=BLUE, w=4, fill='none', dash=None, close=False):
    d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ('Z' if close else '')
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"{da}/>'


def dot(x, y, r=11, color=BLUE):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


class Ax:
    """A plain coordinate frame: data (u, v) -> pixels."""

    def __init__(self, x0, y0, w, h, ur, vr):
        self.x0, self.y0, self.w, self.h, self.ur, self.vr = x0, y0, w, h, ur, vr

    def X(self, u):
        return self.x0 + (u - self.ur[0]) / (self.ur[1] - self.ur[0]) * self.w

    def Y(self, v):
        return self.y0 + self.h - (v - self.vr[0]) / (self.vr[1] - self.vr[0]) * self.h

    def P(self, u, v):
        return self.X(u), self.Y(v)

    def axes(self, xl='t', yl='', xt=(), yt=(), size=30, lsize=34, ext=24, xshift=(), yright=False):
        """Arrowed axes through the origin with tick labels [(value, text)]."""
        X0, Y0 = self.X(max(self.ur[0], min(0, self.ur[1]))), self.Y(max(self.vr[0], min(0, self.vr[1])))
        s = line(self.x0 - 6, Y0, self.x0 + self.w + ext, Y0, arrow=True)
        s += line(X0, self.y0 + self.h + 6, X0, self.y0 - ext, arrow=True)
        s += T(self.x0 + self.w + ext + 8, Y0 + 10, xl, lsize, 'start', italic=True)
        # keep the y-axis title inside the frame: its baseline never rises above 1.2 x its font size
        s += T(X0 + 10, max(self.y0 - ext - 6, 1.2 * lsize), yl, lsize, 'start', italic=True)
        for u, t in xt:
            s += line(self.X(u), Y0 - 7, self.X(u), Y0 + 7, w=2)
            # a tick label whose tick is crossed by the waveform moves right of the crossing
            s += T(self.X(u) + (16 if u in xshift else 0), Y0 + 38, t, size)
        for v, t in yt:
            s += line(X0 - 7, self.Y(v), X0 + 7, self.Y(v), w=2)
            s += T(X0 + 14, self.Y(v) + 10, t, size, 'start') if yright else T(X0 - 14, self.Y(v) + 10, t, size, 'end')
        return s

    def pwc(self, segs, color=BLUE, w=4):
        """Piecewise-constant waveform from [(t0, t1, level)], drawn with vertical jumps."""
        if not segs:
            return ''
        pts = []
        for a, b, v in segs:
            pts += [self.P(a, v), self.P(b, v)]
        pts = [self.P(segs[0][0], 0)] + pts + [self.P(segs[-1][1], 0)]
        return path(pts, color, w)

    def curve(self, f, a, b, n=200, color=BLUE, w=4, dash=None):
        return path([self.P(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)], color, w, dash=dash)


def wave_panel(x0, y0, w, h, segs, tr, vr, name, xt, yt, color=BLUE):
    """One small waveform plot with its name above the vertical axis."""
    a = Ax(x0, y0, w, h, tr, vr)
    # ticks where a segment below the axis starts or ends are crossed by its vertical edge
    xs = {u for t0, t1, lv in segs if lv < 0 for u in (t0, t1)}
    return a.axes('t', name, xt, yt, xshift=xs) + a.pwc(segs, color)


def blocks(boxes, wires, labels=()):
    """Block diagram: boxes [(x, y, w, h, text)], wires [((x1,y1),(x2,y2),arrow)], free labels [(x, y, text, size, anchor, color)]."""
    s = ''
    for x, y, w, h, t in boxes:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
        for k, ln in enumerate(t.split('|')):
            n = len(t.split('|'))
            s += T(x + w / 2, y + h / 2 + 10 + (k - (n - 1) / 2) * 34, ln, 28)
    for p, q, arr in wires:
        s += line(p[0], p[1], q[0], q[1], w=2.5, arrow=arr)
    for lb in labels:
        x, y, t = lb[:3]
        size = lb[3] if len(lb) > 3 else 28
        anc = lb[4] if len(lb) > 4 else 'middle'
        col = lb[5] if len(lb) > 5 else INK
        s += T(x, y, t, size, anc, col)
    return s


def mult(x, y, r=20):
    """A multiplier circle with a cross."""
    d = r * 0.62
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
            + line(x - d, y - d, x + d, y + d, w=2.5) + line(x - d, y + d, x + d, y - d, w=2.5))


def adder(x, y, r=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
            + line(x - r * 0.6, y, x + r * 0.6, y, w=2.5) + line(x, y - r * 0.6, x, y + r * 0.6, w=2.5))
