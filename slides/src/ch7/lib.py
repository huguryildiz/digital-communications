"""Helpers that write Chapter 7 slides: slide frames, derivation steps, example panels and SVG plots."""
import math, re, html, json, pathlib

CRUMB = 'EE 413 &nbsp;|&nbsp; Ch. 7 &nbsp;|&nbsp; The Transition from Analog to Digital'
RULE = ('<svg class="rule" width="1664" height="8" aria-label="Title rule"><rect y="3" width="1664" height="2" '
        'fill="#D5D9E6"/><rect width="180" height="8" fill="#C8102E"/></svg>')
BOOK = ('<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#1C2A5E" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round" aria-label="Open book icon" style="flex:none">'
        '<path d="M3 5.5C5.5 4.5 8.5 4.5 12 6c3.5-1.5 6.5-1.5 9-.5V19c-2.5-1-5.5-1-9 .5-3.5-1.5-6.5-1.5-9-.5z"/>'
        '<path d="M12 6v13.5"/></svg>')
CHECK = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#C8102E" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-label="Check icon"><circle cx="12" cy="12" r="9"/>'
         '<path d="M8 12.5l2.7 2.7L16.5 9"/></svg>')

# colours of the drawings
NAVY, BLUE, RED, GOLD, PALE, INK, GREY, GREEN = '#1C2A5E', '#1F5FBF', '#C8102E', '#E9B824', '#F6E3A1', '#23264A', '#8A8FA8', '#1E7B4F'


def head(eb, title, st=None):
    """Breadcrumb, eyebrow, title, optional subtitle and the title rule."""
    s = f'<p class="st">{st}</p>' if st else ''
    return (f'<div class="hd"><div class="crumb"><p>{CRUMB}</p><p class="eb">{eb}</p></div>'
            f'<h2>{title}</h2>{s}{RULE}</div>')


def shrink(h, k):
    """Scale every font size, margin-top and svg size inside h by k (to fit a crowded slide)."""
    if k == 1: return h
    h = re.sub(r'font-size:(\d+)px', lambda m: f'font-size:{round(int(m.group(1))*k)}px', h)
    h = re.sub(r'margin-top:(\d+)px', lambda m: f'margin-top:{round(int(m.group(1))*k)}px', h)
    h = re.sub(r'<svg width="(\d+)" height="(\d+)" viewBox', lambda m: f'<svg width="{round(int(m.group(1))*k)}" height="{round(int(m.group(2))*k)}" viewBox', h)
    return h


def slide(eb, title, body, st=None, cls='', aside='', k=1):
    """One teaching slide; body is the HTML under the title."""
    body = shrink(body, k)
    c = 'slide' + (' ' + cls if cls else '')
    # $...$ in the title and body is inline maths; the speaker notes stay plain text
    return f'<section class="{c}" data-p="">\n {dollars(head(eb, title, st))}\n {dollars(body)}\n <aside>{aside}</aside>\n</section>\n'


def opener(n, name, blurb=''):
    """Section opener on the pale ground, big faded number at the right."""
    b = f'<p class="lead" style="margin-top:40px;color:#4E5370">{blurb}</p>' if blurb else ''
    return (f'<section class="slide dark" data-p="">\n <div class="hd"><p class="eb" style="display:none">{name}</p></div>\n'
            f' <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center">\n  <div>\n'
            f'   <p class="op-eb">CHAPTER 7 &nbsp;•&nbsp; The Transition from Analog to Digital</p>\n'
            f'   <svg width="180" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 48px"><rect width="180" height="8" fill="#C8102E"/></svg>\n'
            f'   <p class="op-n">Section {n}</p>\n   <p class="op-t" style="margin-top:20px">{name}</p>\n   {b}\n  </div>\n'
            f'  <p class="bignum">{n}</p>\n </div>\n <aside>Opener of section {n}.</aside>\n</section>\n')


def esc(tex):
    """Escape raw < and & of TeX for HTML, keep existing entities."""
    tex = re.sub(r'&(?!(lt|gt|amp|nbsp);)', '&amp;', tex)
    return tex.replace('<', '&lt;').replace('>', '&gt;')


# display maths the slide converter can set as plain text (tex_ok.json, written by tex_check.js)
_OKF = pathlib.Path(__file__).with_name('tex_ok.json')
TEX_OK = json.loads(_OKF.read_text()) if _OKF.exists() else {}
TEX_ALL = []


def M(tex, size=44, style='', cls=''):
    """Display maths block; flat maths becomes a text line so the converter keeps it as text."""
    TEX_ALL.append(tex)
    if TEX_OK.get(tex) and cls in ('', 'f'):
        c = ('Mt ' + cls).strip()
        return (f'<p class="{c}" style="font-size:{size}px;margin:0;line-height:1.2;white-space:nowrap;{style}">'
                f'<span class="m">{esc(tex)}</span></p>')
    tex = esc(tex)
    c = 'M' + (' ' + cls if cls else '')
    return f'<div class="{c}" style="font-size:{size}px;margin:0;{style}">{tex}</div>'


def m(tex):
    """Inline maths."""
    tex = esc(tex)
    return f'<span class="m">{tex}</span>'


def dollars(h):
    """Inline maths written as $...$ becomes a KaTeX span."""
    return re.sub(r'\$([^$]+)\$', lambda mm: m(mm.group(1)), h)


def annfmt(t):
    """Annotation text: $...$ parts are kept as maths, the rest gets the plain sub/superscript markup."""
    return ''.join(p if len(p) > 1 and p[0] == p[-1] == '$' else _plainfmt(p) for p in re.split(r'(\$[^$]*\$)', t))


def _plainfmt(t):
    """Plain-text annotation: x_{ab} or x_ab as subscript, a^{bc} or a^b as superscript."""
    t = re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', t)
    t = re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', t)
    t = re.sub(r'(?<=[A-Za-zδΦ])_([A-Za-z0-9δ]+)', r'<sub>\1</sub>', t)
    t = re.sub(r'(?<=[A-Za-z0-9)])\^([A-Za-z0-9]+)', r'<sup>\1</sup>', t)
    return t


class Steps:
    """Numbered derivation steps; the counter runs on across slides until reset."""
    def __init__(self):
        self.k = 0

    def reset(self):
        self.k = 0

    def __call__(self, tex, ann='', size=40, gap=22, frag=True):
        self.k += 1
        size = round(size * 0.92)
        a = f'<p class="ann" style="margin-top:6px">{annfmt(ann)}</p>' if ann else ''
        f = ' f' if frag else ''
        return (f'<div class="nstep{f}" style="margin-top:{gap}px"><span class="n">{self.k}</span>'
                f'<div>{M(tex, size)}{a}</div></div>')


def result(tex, size=50, style='', frag=True):
    """Boxed result."""
    f = ' f' if frag else ''
    tex = esc(tex)
    return f'<div class="result M{f}" style="font-size:{size}px;margin:0;display:inline-block;padding:24px 44px;{style}">{tex}</div>'


def err(text, frag=True):
    """Common-error line: the error first, then the reason."""
    f = ' f' if frag else ''
    return (f'<div class="tbox{f}" style="margin-top:30px"><div class="tab"><p>Common error</p></div>'
            f'<div class="tbody"><p>{text}</p></div></div>')


def note(tab, text, frag=True, green=False, style=''):
    """Tagged box with a short statement."""
    f = ' f' if frag else ''
    g = ' green' if green else ''
    return (f'<div class="tbox{g}{f}" style="{style}"><div class="tab"><p>{tab}</p></div>'
            f'<div class="tbody"><p>{text}</p></div></div>')


def example(eb, title, st, label, statement, qs, sol, cols=640, long=False, k=1):
    """Worked-example slide: problem panel left, solution right.
    qs: list of (letter, text, on); sol: HTML of the solution column."""
    sol = shrink(sol, k)
    q = ''.join(f'<p class="q{" on" if on else ""}"><b>({a})</b> {t}</p>' for a, t, on in qs)
    lg = ' long' if long else ''
    body = (f'<div class="ex" style="grid-template-columns:{cols}px 1fr"><div class="panel{lg}">'
            f'<div class="ph">{BOOK}<p class="gt">{label}</p></div><p class="gx">{statement}</p>{q}</div>'
            f'<div class="solv">{sol}</div></div>')
    return slide(eb, title, body, st=st, cls='tint', aside=f'{label.capitalize()}.')


def solhead(t='SOLUTION'):
    return f'<div class="srow">{CHECK}<p>{t}</p></div>'


def summary(eb, st, cards, aside=''):
    """Summary slide: up to four cards (title, html) and a common-error box."""
    kinds = ['card', 'card red', 'card gold', 'card']
    cs = ''.join(f'<div class="{kinds[i % 4]}"><h3>{t}</h3>{h}</div>' for i, (t, h) in enumerate(cards))
    return cs


def summary_slide(eb, st, cards, mistake):
    kinds = ['card', 'card red', 'card gold', 'card']
    cs = ''.join(f'<div class="{kinds[i % 4]}" style="padding:22px 30px"><h3>{t}</h3>{h}</div>' for i, (t, h) in enumerate(cards))
    body = (f'<div class="stage" style="justify-content:flex-start"><div style="display:grid;grid-template-columns:1fr 1fr;gap:26px">{cs}</div>'
            f'{err(mistake, frag=False) if mistake else ""}</div>')
    return slide(eb, 'Summary', body, st=st, cls='dark', aside=f'Summary of {eb.lower()}.')


# ---------------------------------------------------------------- SVG drawing
def lab(x, y, s, size=26, anchor='middle', color=INK, weight=400, font="'Source Sans 3',Arial,sans-serif"):
    """SVG text with a light markup: *x* italic, _{..} subscript, ^{..} superscript."""
    out, i = [], 0
    toks = re.findall(r'\*[^*]+\*|_\{[^}]*\}|\^\{[^}]*\}|[^*_^]+|[_^]', s)
    shift = 0
    for t in toks:
        if t.startswith('*'):
            out.append(f'<tspan font-style="italic">{html.escape(t[1:-1])}</tspan>')
        elif t.startswith('_{'):
            inner = t[2:-1]
            body = re.sub(r'\*([^*]+)\*', r'<tspan font-style="italic">\1</tspan>', html.escape(inner, quote=False))
            out.append(f'<tspan dy="{0.28*size:.1f}" font-size="{0.72*size:.1f}">{body}</tspan><tspan dy="{-0.28*size:.1f}"> </tspan>')
        elif t.startswith('^{'):
            inner = t[2:-1]
            body = re.sub(r'\*([^*]+)\*', r'<tspan font-style="italic">\1</tspan>', html.escape(inner, quote=False))
            out.append(f'<tspan dy="{-0.38*size:.1f}" font-size="{0.72*size:.1f}">{body}</tspan><tspan dy="{0.38*size:.1f}"> </tspan>')
        else:
            out.append(html.escape(t))
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{"".join(out)}</text>')


def arrowhead(x, y, dx, dy, color=INK, s=12):
    """Small filled arrowhead at (x, y) pointing along (dx, dy)."""
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    pts = [(x, y), (x - s * ux + s * 0.45 * px, y - s * uy + s * 0.45 * py), (x - s * ux - s * 0.45 * px, y - s * uy - s * 0.45 * py)]
    return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{color}"/>'


class Plot:
    """Axes through the origin (or at the lower edge) with arrowheads, ticks and names."""
    def __init__(self, x, y, w, h, xr, yr, xname='', yname='', xt=(), yt=(), box=False, grid=False, xaxis_at=None, yaxis_at=None, tsize=24):
        self.x, self.y, self.w, self.h, self.xr, self.yr = x, y, w, h, xr, yr
        self.parts = []
        X, Y = self.X, self.Y
        ya = 0 if yr[0] <= 0 <= yr[1] else yr[0]
        xa = 0 if xr[0] <= 0 <= xr[1] else xr[0]
        if xaxis_at is not None: ya = xaxis_at
        if yaxis_at is not None: xa = yaxis_at
        if grid:
            for v, _ in xt: self.parts.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{y:.1f}" y2="{y+h:.1f}" stroke="#E1E4EE" stroke-width="1.5"/>')
            for v, _ in yt: self.parts.append(f'<line x1="{x:.1f}" x2="{x+w:.1f}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#E1E4EE" stroke-width="1.5"/>')
        if box:
            self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{GREY}" stroke-width="1.5"/>')
        # x axis with arrow
        self.parts.append(f'<line x1="{x:.1f}" x2="{x+w+18:.1f}" y1="{Y(ya):.1f}" y2="{Y(ya):.1f}" stroke="{INK}" stroke-width="2"/>')
        self.parts.append(arrowhead(x + w + 24, Y(ya), 1, 0))
        # y axis with arrow
        self.parts.append(f'<line x1="{X(xa):.1f}" x2="{X(xa):.1f}" y1="{y+h:.1f}" y2="{y-18:.1f}" stroke="{INK}" stroke-width="2"/>')
        self.parts.append(arrowhead(X(xa), y - 24, 0, -1))
        for v, s in xt:
            self.parts.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{Y(ya)-6:.1f}" y2="{Y(ya)+6:.1f}" stroke="{INK}" stroke-width="2"/>')
            if s: self.parts.append(lab(X(v), Y(ya) + 8 + tsize, s, tsize))
        for v, s in yt:
            self.parts.append(f'<line x1="{X(xa)-6:.1f}" x2="{X(xa)+6:.1f}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{INK}" stroke-width="2"/>')
            if s: self.parts.append(lab(X(xa) - 12, Y(v) + tsize * 0.35, s, tsize, 'end'))
        if xname: self.parts.append(lab(x + w + 34, Y(ya) + 9, xname, 28, 'start'))
        if yname: self.parts.append(lab(X(xa) + 14, y - 22, yname, 28, 'start'))

    def X(self, v):
        return self.x + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def Y(self, v):
        return self.y + self.h - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def clipY(self, v):
        return min(max(self.Y(v), self.y - 2), self.y + self.h + 2)

    def path(self, pts, color=BLUE, width=3.5, dash=None, fill='none', opacity=None, clip=True):
        d = ''.join(('M' if i == 0 else 'L') + f'{self.X(a):.1f} {(self.clipY(b) if clip else self.Y(b)):.1f}' for i, (a, b) in enumerate(pts))
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        op = f' fill-opacity="{opacity}"' if opacity else ''
        sc = 'none' if fill != 'none' and width == 0 else color
        self.parts.append(f'<path d="{d}" fill="{fill}"{op} stroke="{sc}" stroke-width="{width}"{ds} stroke-linejoin="round"/>')

    def curve(self, f, a, b, n=400, **k):
        self.path([(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], **k)

    def area(self, f, a, b, color=PALE, n=200, base=0, opacity=None):
        pts = [(a, base)] + [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)] + [(b, base)]
        self.path(pts, color=color, width=0, fill=color, opacity=opacity)

    def stem(self, t, v, color=RED, r=7, width=3):
        self.parts.append(f'<line x1="{self.X(t):.1f}" x2="{self.X(t):.1f}" y1="{self.Y(0):.1f}" y2="{self.Y(v):.1f}" stroke="{color}" stroke-width="{width}"/>')
        self.parts.append(f'<circle cx="{self.X(t):.1f}" cy="{self.Y(v):.1f}" r="{r}" fill="{color}"/>')

    def dot(self, t, v, color=RED, r=7):
        self.parts.append(f'<circle cx="{self.X(t):.1f}" cy="{self.Y(v):.1f}" r="{r}" fill="{color}"/>')

    def impulse(self, t, v, color=RED, width=3):
        """Impulse arrow of height v (arrowhead away from the axis)."""
        y0, y1 = self.Y(0), self.Y(v)
        sgn = -1 if v > 0 else 1
        self.parts.append(f'<line x1="{self.X(t):.1f}" x2="{self.X(t):.1f}" y1="{y0:.1f}" y2="{y1 - sgn*10:.1f}" stroke="{color}" stroke-width="{width}"/>')
        self.parts.append(arrowhead(self.X(t), y1, 0, sgn, color, 16))

    def vline(self, t, color=GREY, dash='8 6', width=2, y0=None, y1=None):
        a = self.y + self.h if y0 is None else self.Y(y0)
        b = self.y if y1 is None else self.Y(y1)
        self.parts.append(f'<line x1="{self.X(t):.1f}" x2="{self.X(t):.1f}" y1="{a:.1f}" y2="{b:.1f}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def hline(self, v, color=GREY, dash='8 6', width=2, x0=None, x1=None):
        a = self.x if x0 is None else self.X(x0)
        b = self.x + self.w if x1 is None else self.X(x1)
        self.parts.append(f'<line x1="{a:.1f}" x2="{b:.1f}" y1="{self.Y(v):.1f}" y2="{self.Y(v):.1f}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def text(self, t, v, s, size=26, anchor='middle', color=INK, dx=0, dy=0, weight=400):
        self.parts.append(lab(self.X(t) + dx, self.Y(v) + dy, s, size, anchor, color, weight))

    def raw(self, s):
        self.parts.append(s)

    def svg(self):
        return ''.join(self.parts)


def svg(w, h, inner, label, style='', scale=1.0):
    """Wrap drawing parts in an svg element; scale sets the shown size."""
    return (f'<svg width="{w*scale:.0f}" height="{h*scale:.0f}" viewBox="0 0 {w} {h}" aria-label="{html.escape(label, quote=True)}" '
            f'style="display:block;flex:none;{style}">{inner}</svg>')


def box(x, y, w, h, s, size=30, fill='#FFFFFF', stroke=NAVY):
    """Block-diagram box with a centred label."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            + lab(x + w / 2, y + h / 2 + size * 0.35, s, size, weight=600, color=NAVY))


def wire(x1, y1, x2, y2, color=INK):
    """Arrow from (x1, y1) to (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ex, ey = x2 - dx / L * 12, y2 - dy / L * 12
    return (f'<line x1="{x1}" y1="{y1}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{color}" stroke-width="2.5"/>' + arrowhead(x2, y2, dx, dy, color))


def sinc(x):
    """sinc(x) = sin(pi x)/(pi x)."""
    return 1.0 if abs(x) < 1e-12 else math.sin(math.pi * x) / (math.pi * x)
