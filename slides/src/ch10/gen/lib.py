"""Helpers that write the Chapter 10 slides in the shared TEDU academic look."""
import html, json, math, pathlib, re

CRUMB = 'EE 413 &nbsp;|&nbsp; Ch. 10 &nbsp;|&nbsp; An Introduction to Information Theory'
RULE = ('<svg class="rule" width="1664" height="8" aria-label="Title rule"><rect y="3" width="1664" height="2" '
        'fill="#D5D9E6"/><rect width="180" height="8" fill="#C8102E"/></svg>')
NAVY, RED, BLUE, GREEN, GOLD, GRID, INK = '#1C2A5E', '#C8102E', '#1F5FBF', '#1E7B4F', '#B07D10', '#D5D9E6', '#23264A'
FONT = 'Source Sans 3, sans-serif'
BOOK = ('<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#1C2A5E" stroke-width="1.8" stroke-linecap="round" '
        'stroke-linejoin="round" aria-label="Open book icon" style="flex:none"><path d="M3 5.5C5.5 4.5 8.5 4.5 12 6c3.5-1.5 6.5-1.5 9-.5V19'
        'c-2.5-1-5.5-1-9 .5-3.5-1.5-6.5-1.5-9-.5z"/><path d="M12 6v13.5"/></svg>')
CHECK = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#C8102E" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-label="Check icon"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/></svg>')
BULB = ('<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-label="Light bulb icon"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5'
        'c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>')
WARN = ('<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-label="Warning icon"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>')

SLIDES = []          # collected slide markup, in order
SEC = ['']           # current section name (eyebrow of each slide)


def esc(t):
    """Escape TeX for HTML text content (KaTeX reads textContent back)."""
    return html.escape(t, quote=False)


def tx(s):
    """Text with $...$ inline maths turned into KaTeX spans; the rest is literal HTML."""
    return re.sub(r'\$(.+?)\$', lambda m: f'<span class="m">{esc(m.group(1))}</span>', s)


def annfix(s):
    """In plain annotation text, set words with _ or ^ as inline maths."""
    if '$' in s:
        return s
    # keep a bracket that holds maths in one word: p(x_j, y_k) -> p(x_j,y_k)
    s = re.sub(r'\(([^()]*_[^()]*)\)', lambda m: '(' + m.group(1).replace(', ', ',') + ')', s)
    out = []
    for w in s.split(' '):
        if ('_' in w or '^' in w) and '<' not in w:
            a = len(w) - len(w.lstrip('(['))
            b = len(w) - len(w.rstrip(',:;.)'))
            core = w[a:len(w) - b] if b else w[a:]
            if core.count('(') > core.count(')') and b:   # keep a closing bracket that belongs to the word
                core += ')'; b -= 1
            core = core.replace('−', '-').replace('′', "'").replace('l_max', 'l_{\\max}')
            w = w[:a] + '$' + core + '$' + (w[len(w) - b:] if b else '')
        out.append(w)
    return ' '.join(out)


# display maths the slide converter can set as plain text (written by tex_ok.js)
_OKF = pathlib.Path(__file__).with_name('tex_ok.json')
TEX_OK = json.loads(_OKF.read_text()) if _OKF.exists() else {}
TEX_ALL = []


def M(t, size=46, style='', cls=''):
    """Display maths block; flat maths becomes a centred text line so it stays editable."""
    TEX_ALL.append(t)
    if TEX_OK.get(t) and cls in ('', 'f'):
        return (f'<p class="{('Mt ' + cls).strip()}" style="font-size:{size}px;margin:0;text-align:left;line-height:1.5;white-space:nowrap;{style}">'
                f'<span class="m">{esc(t)}</span></p>')
    c = ('M ' + cls).strip()
    return f'<div class="{c}" style="font-size:{size}px;margin:0;{style}">{esc(t)}</div>'


def hd(title, st=None):
    s = f'<p class="st">{tx(st)}</p>' if st else ''
    return (f' <div class="hd"><div class="crumb"><p>{CRUMB}</p><p class="eb">{SEC[0]}</p></div>'
            f'<h2>{tx(title)}</h2>{s}{RULE}</div>\n')


def slide(title, body, st=None, cls='slide', p='', note=''):
    SLIDES.append(f'<section class="{cls}" data-p="{p}">\n{hd(title, st)} <div class="stage">\n{body}\n </div>\n'
                  f' <aside>{note}</aside>\n</section>\n')


def step(n, tex, ann='', size=44, top=26, frag=True):
    a = f'<p class="ann" style="margin-top:4px">{tx(annfix(ann))}</p>' if ann else ''
    f = ' f' if frag else ''
    return (f'<div class="nstep{f}" style="margin-top:{top}px"><span class="n">{n}</span><div>'
            f'{M(tex, size)}{a}</div></div>')


def steps(items, start=1, size=44, top=26, first=0):
    out = []
    for k, it in enumerate(items):
        tex, ann = (it + ('',))[:2] if isinstance(it, tuple) else (it, '')
        out.append(step(start + k, tex, ann, size, first if k == 0 else top))
    return '\n'.join(out)


def lead(s, size=44, style='', frag=False):
    f = ' f' if frag else ''
    return f'<p class="lead{f}" style="font-size:{size}px;{style}">{tx(s)}</p>'


def li(s, size=40, frag=False, style=''):
    f = ' f' if frag else ''
    return f'<p class="li{f}" style="font-size:{size}px;{style}"><span class="sq">■</span><span>{tx(s)}</span></p>'


def ann(s, size=32, style=''):
    return f'<p class="ann" style="font-size:{size}px;{style}">{tx(s)}</p>'


def tbox(title, text, kind='green', frag=True, size=34, style=''):
    """Tagged box: green = result to keep, navy = common error."""
    icon = BULB if kind == 'green' else WARN
    cls = 'tbox green' if kind == 'green' else 'tbox'
    f = ' f' if frag else ''
    return (f'<div style="{style}"><div class="{cls}{f}"><div class="tab">{icon}<p>{title}</p></div>'
            f'<div class="tbody"><p style="font-size:{size}px">{tx(text)}</p></div></div></div>')


def result(tex, size=50, style=''):
    return f'<div class="result M f" style="font-size:{size}px;margin:0;{style}">{esc(tex)}</div>'


def card(h, inner, cls='card', style=''):
    return f'<div class="{cls}" style="{style}"><h3>{tx(h)}</h3>{inner}</div>'


def opener(n, title, chips, note=''):
    gv = ''.join(f'<span class="gv">{tx(c)}</span>' for c in chips)
    SEC[0] = title
    SLIDES.append(f'''<section class="slide dark" data-p="">
 <div class="hd"><p class="eb" style="display:none">{title}</p></div>
 <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center">
  <div>
   <p class="op-eb">CHAPTER 10 &nbsp;•&nbsp; An Introduction to Information Theory</p>
   <svg width="180" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 48px"><rect width="180" height="8" fill="#C8102E"/></svg>
   <p class="op-n">Section {n}</p>
   <p class="op-t" style="margin-top:20px">{title}</p>
   <div class="gvs" style="margin-top:44px">{gv}</div>
  </div>
  <p class="bignum">{n}</p>
 </div>
 <aside>{note}</aside>
</section>
''')


def example(title, st, tag, given, qs, on, sol_label, sol, note='', panel_cls='panel'):
    """Worked example: problem panel on the left, numbered solution on the right.
    given: list of paragraphs; qs: list of (label, text); on: set of labels highlighted."""
    g = ''.join(f'<p class="gx" style="margin-top:8px">{tx(x)}</p>' for x in given)
    q = ''.join(f'<p class="q{" on" if l in on else ""}"><b>({l})</b> {tx(t)}</p>' for l, t in qs)
    SLIDES.append(f'''<section class="slide tint" data-p="">
{hd(title, st)} <div class="ex">
  <div class="{panel_cls}">
   <div class="ph">{BOOK}<p class="gt">{tag}</p></div>
   {g}
   {q}
  </div>
  <div class="solv">
   <div class="srow">{CHECK}<p>{sol_label}</p></div>
   {sol}
  </div>
 </div>
 <aside>{note}</aside>
</section>
''')


def summary(st, cards, mistake, note=''):
    cs = ''.join(card(h, M(t, 38)) for h, t in cards)
    SLIDES.append(f'''<section class="slide dark" data-p="">
{hd('Summary', st)} <div class="stage">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:28px">{cs}</div>
  {tbox('Common error', mistake, 'navy', frag=False, size=32, style='margin-top:30px')}
 </div>
 <aside>{note}</aside>
</section>
''')


def table(head, rows, size=32, style='', cls='tbl'):
    th = ''.join(f'<th>{tx(h)}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{tx(c)}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table class="{cls}" style="font-size:{size}px;{style}"><tr>{th}</tr>{tr}</table>'


# ---------------- SVG drawing ----------------
def T(x, y, s, size=26, anchor='middle', color=INK, weight=400, extra=''):
    """SVG text; s may hold tspans made by it()/sub()."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-family="{FONT}" font-weight="{weight}" {extra}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, size=18):
    return f'<tspan dy="7" font-size="{size}">{s}</tspan><tspan dy="-7"> </tspan>'


def svg(w, h, inner, label, style=''):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="flex:none;display:block;{style}" '
            f'aria-label="{html.escape(label)}">{inner}</svg>')


class Axes:
    """Linear (or log-y) plot frame in pixel space."""
    def __init__(s, x, y, w, h, xr, yr, logy=False):
        s.x, s.y, s.w, s.h, s.xr, s.yr, s.logy = x, y, w, h, xr, yr, logy

    def X(s, v):
        return s.x + (v - s.xr[0]) / (s.xr[1] - s.xr[0]) * s.w

    def Y(s, v):
        if s.logy:
            a, b = math.log10(s.yr[0]), math.log10(s.yr[1])
            return s.y + s.h - (math.log10(v) - a) / (b - a) * s.h
        return s.y + s.h - (v - s.yr[0]) / (s.yr[1] - s.yr[0]) * s.h

    def frame(s, xt, yt, xl='', yl='', grid=True, ylx=None, size=24):
        o = []
        for v, lab in xt:
            X = s.X(v)
            if grid: o.append(f'<line x1="{X:.1f}" y1="{s.y}" x2="{X:.1f}" y2="{s.y+s.h}" stroke="{GRID}" stroke-width="1.5"/>')
            # the tick at the left edge starts there, clear of the lowest y label
            o.append(T(X - 6, s.y + s.h + 34, lab, size, 'start') if abs(X - s.x) < 1 else T(X, s.y + s.h + 32, lab, size))
        for v, lab in yt:
            Y = s.Y(v)
            if grid: o.append(f'<line x1="{s.x}" y1="{Y:.1f}" x2="{s.x+s.w}" y2="{Y:.1f}" stroke="{GRID}" stroke-width="1.5"/>')
            o.append(T(s.x - 12, Y + (0 if abs(Y - s.y - s.h) < 1 else 8), lab, size, 'end'))   # bottom label lifted clear of the x ticks
        o.append(f'<rect x="{s.x}" y="{s.y}" width="{s.w}" height="{s.h}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
        if xl: o.append(T(s.x + s.w / 2, s.y + s.h + 72, xl, 30))
        if yl:
            yx = ylx if ylx is not None else s.x - 70
            o.append(T(yx, s.y + s.h / 2, yl, 30, extra=f'transform="rotate(-90 {yx} {s.y+s.h/2})"'))
        return ''.join(o)

    def curve(s, f, a, b, n=200, color=BLUE, width=4, dash=''):
        pts = []
        for i in range(n + 1):
            t = a + (b - a) * i / n
            v = f(t)
            if v is None: continue
            pts.append(f'{s.X(t):.1f},{s.Y(v):.1f}')
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{d}/>'

    def poly(s, P, color=BLUE, width=4, dash=''):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        pts = ' '.join(f'{s.X(a):.1f},{s.Y(b):.1f}' for a, b in P)
        return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{d}/>'

    def dot(s, a, b, color=RED, r=8):
        return f'<circle cx="{s.X(a):.1f}" cy="{s.Y(b):.1f}" r="{r}" fill="{color}"/>'


def box(x, y, w, h, label, size=28, fill='#F5F7FC', stroke=NAVY, color=INK):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            + T(x + w / 2, y + h / 2 + size * 0.35, label, size, color=color))


def arrow(x1, y1, x2, y2, color=INK, width=3):
    """Line with a solid arrowhead at (x2, y2)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    L, W = 16, 8
    bx, by = x2 - L * math.cos(ang), y2 - L * math.sin(ang)
    px, py = -math.sin(ang) * W, math.cos(ang) * W
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{color}"/>')


def code_tree(codes, w=520, h=360, dx=None, label='code tree', size=26):
    """Binary code tree: root at the left, bit 0 up, bit 1 down. Unused branches are drawn as short dashed stubs.
    A codeword that is a leaf carries its label to the right; one inside the tree carries it beside the node."""
    nodes = {''}
    for c in codes.values():
        for k in range(1, len(c) + 1):
            nodes.add(c[:k])
    real = set(nodes)
    for n in list(real):
        if n: nodes.add(n[:-1] + ('1' if n[-1] == '0' else '0'))   # sibling stubs
    depth = max(len(n) for n in nodes)
    dx = dx or (w - 190) / depth
    leaves = sorted([n for n in nodes if n + '0' not in nodes and n + '1' not in nodes])
    ypos = {}
    gap = (h - 60) / max(1, len(leaves) - 1)
    for i, n in enumerate(leaves):
        ypos[n] = 30 + i * gap

    def Yof(n):
        if n in ypos: return ypos[n]
        kids = [Yof(n + b) for b in '01' if n + b in nodes]
        ypos[n] = sum(kids) / len(kids)
        return ypos[n]
    Yof('')
    X = lambda n: 30 + len(n) * dx
    o = []
    for n in sorted(nodes, key=lambda n: (len(n), n)):   # fixed order: same drawing on every run
        if n == '': continue
        p = n[:-1]
        stub = n not in real
        col, dash = ('#9AA3AD', ' stroke-dasharray="6 6"') if stub else (INK, '')
        o.append(f'<line x1="{X(p):.1f}" y1="{ypos[p]:.1f}" x2="{X(n):.1f}" y2="{ypos[n]:.1f}" stroke="{col}" stroke-width="2.5"{dash}/>')
        if not stub:
            mx, my = (X(p) + X(n)) / 2, (ypos[p] + ypos[n]) / 2
            o.append(T(mx - 4, my + (-10 if n[-1] == '0' else 26), n[-1], 22, color=BLUE))
    inv = {c: s for s, c in codes.items()}
    for n in sorted(nodes):   # set order varies between runs; sort it
        if n in inv:
            leaf = n in leaves
            o.append(f'<circle cx="{X(n):.1f}" cy="{ypos[n]:.1f}" r="8" fill="{RED}"/>')
            bw = 16 * len(n) + 52
            bx = X(n) + 14 if leaf else X(n) - bw / 2
            by = ypos[n] - 18 if leaf else (ypos[n] - 58 if n[-1] == '0' else ypos[n] + 22)
            o.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="36" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2"/>')
            o.append(T(bx + 6, by + 27, inv[n] + ' ' + f'<tspan fill="{BLUE}">{n}</tspan>', size, 'start'))
        elif n in real or n == '':
            o.append(f'<circle cx="{X(n):.1f}" cy="{ypos[n]:.1f}" r="5" fill="{INK}"/>')
    return svg(w, h, ''.join(o), label)


def S(k):
    """Symbol s_k for SVG text."""
    return it('s') + sub(str(k))
