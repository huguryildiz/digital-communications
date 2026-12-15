"""Section 3 (quantization, uniform quantizers, Lloyd–Max) and Section 4 (quantization noise and SQNR)."""
import math
from lib import *

st = Steps()
EB3, EB4 = 'Quantization', 'Quantization Noise and SQNR'
phi = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


# ---------------------------------------------------------------- figures
def stair(p, q, a, b, n=2000, color=BLUE, width=3.5):
    """Draw the staircase v = q(m) on [a, b] with vertical risers."""
    pts, prev = [], None
    for i in range(n + 1):
        x = a + (b - a) * i / n
        y = q(x)
        if prev is not None and abs(y - prev) > 1e-9:
            pts.append((x, prev))
        pts.append((x, y)); prev = y
    p.path(pts, color=color, width=width)


def q_midrise(D, L):
    return lambda m: max(-(L / 2 - 0.5) * D, min((L / 2 - 0.5) * D, D * (math.floor(m / D) + 0.5)))


def q_midtread(D, top):
    return lambda m: max(-top, min(top, D * math.floor(m / D + 0.5)))


def fig_ladder():
    p = Plot(60, 60, 760, 420, (0, 10), (-4, 4), xname='*t*', yname='', xt=[], yt=[(v, f'{v:g}'.replace('-', '−')) for v in (-3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 3.5)])
    for v in (-3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 3.5): p.hline(v, color='#C9CEDD', dash='5 5', width=1.5)
    f = lambda t: 3.2 * math.sin(2 * math.pi * t / 10 + 0.3)
    p.curve(f, 0, 10, color='#9AA3BD', width=2.5)
    qf = q_midrise(1, 8)
    for k in range(1, 10):
        v = f(k)
        p.dot(k, v, BLUE, 8)
        p.dot(k, qf(v), RED, 8)
        p.raw(f'<line x1="{p.X(k):.1f}" x2="{p.X(k):.1f}" y1="{p.Y(v):.1f}" y2="{p.Y(qf(v)):.1f}" stroke="{RED}" stroke-width="2.5"/>')
    s = p.svg() + lab(870, 150, 'sample value', 26, 'start', BLUE, 600) + lab(870, 200, 'nearest level', 26, 'start', RED, 600) + lab(870, 250, 'allowed levels (dashed)', 26, 'start', GREY, 600)
    return svg(1180, 540, s, 'Samples of a smooth signal (blue dots) are moved to the nearest of eight allowed levels (red dots)', scale=0.92)


def fig_mid():
    p = Plot(70, 60, 560, 480, (-5.4, 5.4), (-5, 5), xname='*m*', yname='*v* = ℚ(*m*)', xt=[(k, (str(k).replace('-', '−') if k in (-4, -2, 2, 4) else '')) for k in range(-5, 6)], yt=[(v, f'{v:g}'.replace('-', '−')) for v in (-4.5, -2.5, 2.5, 4.5)], grid=True)
    stair(p, q_midrise(1, 10), -5, 5)
    p.path([(0, -0.5), (0, 0.5)], color=RED, width=7)
    p.text(0.2, 0.9, 'riser at 0', 24, 'start', RED, weight=600)
    p.text(-5.2, 5.0, 'Midrise · *L* = 10', 26, 'start', NAVY, weight=700)
    p.raw(f'<line x1="{p.X(-3):.1f}" x2="{p.X(-2):.1f}" y1="{p.Y(-3.6):.1f}" y2="{p.Y(-3.6):.1f}" stroke="{RED}" stroke-width="2.5"/>')
    p.text(-2.5, -4.3, 'Δ = 1', 24, color=RED, weight=600)
    p2 = Plot(780, 60, 560, 480, (-5.4, 5.4), (-5, 5), xname='*m*', yname='*v* = ℚ(*m*)', xt=[(k + .5, (f'{k+.5:g}'.replace('-', '−') if k in (-4, 3) else '')) for k in range(-5, 5)], yt=[(v, str(v).replace('-', '−')) for v in (-4, -2, 2, 4)], grid=True)
    stair(p2, q_midtread(1, 4), -4.5, 4.5)
    p2.path([(-0.5, 0), (0.5, 0)], color=RED, width=7)
    p2.text(0.2, -0.8, 'tread at 0', 24, 'start', RED, weight=600)
    p2.text(-5.2, 5.0, 'Midtread · *L* = 9', 26, 'start', NAVY, weight=700)
    return svg(1420, 600, p.svg() + p2.svg(), 'Two uniform staircases with step 1: midrise with ten levels ±0.5 … ±4.5 and a riser at zero; midtread with nine levels −4 … 4 and a flat tread at zero', scale=0.92)


def fig_lloyd():
    p = Plot(60, 60, 1200, 300, (-3.2, 3.2), (0, 0.48), xname='*m*', yname='*f*_{*M*}(*m*)')
    p.curve(phi, -3.2, 3.2, color=BLUE)
    bnd = [-1.6, -0.6, 0.6, 1.6]
    for b in bnd: p.vline(b, color=NAVY, dash='', width=2.5, y0=0, y1=0.45)
    lv = [-2.1, -1.05, 0, 1.05, 2.1]
    p.area(phi, -0.6, 0.6, color=PALE)
    p.curve(phi, -3.2, 3.2, color=BLUE)
    for v in lv: p.dot(v, 0, RED, 9)
    p.text(-0.6, 0.455, '*m*_{*k*}', 26, color=NAVY, dy=-6)
    p.text(0.6, 0.455, '*m*_{*k*+1}', 26, color=NAVY, dy=-6)
    p.text(0, 0.03, '*v*_{*k*}', 26, color=RED, dy=-14, weight=600)
    p.text(0, 0.2, 'cell *J*_{*k*}', 24, color=INK)
    return svg(1320, 420, p.svg(), 'Input density with decision boundaries (vertical lines) and representation levels (red dots); level v_k sits inside its cell between m_k and m_{k+1}', scale=0.85)


def fig_noise():
    q = q_midrise(1, 8)
    p = Plot(70, 50, 620, 330, (-4.3, 4.3), (-4.3, 4.3), xname='*m*', yname='', xt=[(k, (str(k).replace('-', '−') if k % 2 == 0 and k else '')) for k in range(-4, 5)], yt=[(v, '') for v in (-3.5, 3.5)])
    p.curve(lambda m: m, -4, 4, color='#9AA3BD', width=2.5, dash='8 6')
    stair(p, q, -4, 4)
    p.text(-4.1, 4.0, 'input *m* and output ℚ(*m*)', 24, 'start', NAVY, weight=600)
    p2 = Plot(840, 50, 600, 330, (-4.3, 4.3), (-0.8, 0.8), xname='*m*', yname='', xt=[(k, (str(k).replace('-', '−') if k % 2 == 0 and k else '')) for k in range(-4, 5)], yt=[(0.5, 'Δ/2'), (-0.5, '−Δ/2')], xaxis_at=-0.8, yaxis_at=-4.3)
    p2.hline(0, color='#9AA3BD', dash='', width=1.5)
    p2.hline(0.5, color=GREY); p2.hline(-0.5, color=GREY)
    pts = []
    for k in range(-4, 4):
        pts += [(k, -0.5), (k + 1, 0.5)]
    p2.path(pts, color=RED, width=3.5)
    p2.text(-4.1, 0.78, 'noise *q* = *m* − ℚ(*m*)', 24, 'start', RED, weight=600)
    return svg(1520, 430, p.svg() + p2.svg(), 'Left: the staircase ℚ(m) follows the line v = m; right: their difference q = m − ℚ(m) is a sawtooth between −Δ/2 and Δ/2', scale=0.95)


def fig_cell():
    s = ''
    y = 120
    s += f'<line x1="80" x2="1000" y1="{y}" y2="{y}" stroke="{INK}" stroke-width="2.5"/>'
    for x, t in ((200, '*m*_{*k*}'), (880, '*m*_{*k*+1}')):
        s += f'<line x1="{x}" x2="{x}" y1="{y-30}" y2="{y+30}" stroke="{NAVY}" stroke-width="3"/>' + lab(x, y + 66, t, 30, color=NAVY)
    s += f'<circle cx="540" cy="{y}" r="10" fill="{RED}"/>' + lab(540, y + 66, '*v*_{*k*}', 30, color=RED, weight=600)
    s += wire(530, y - 40, 215, y - 40, RED) + wire(550, y - 40, 865, y - 40, RED)
    s += lab(370, y - 56, 'Δ/2', 28, color=RED, weight=600) + lab(710, y - 56, 'Δ/2', 28, color=RED, weight=600)
    s += lab(540, y + 130, 'any input in the cell is at most Δ/2 from its level', 26, color=BLUE)
    return svg(1080, 280, s, 'One quantization cell from m_k to m_{k+1} of width Δ with the level v_k in its middle; every input in the cell lies within Δ/2 of v_k', scale=0.9)


def fig_qpdf():
    p = Plot(110, 70, 560, 220, (-1.6, 1.6), (0, 1.4), xname='*q*', yname='*f*_{*Q*}(*q*)', xt=[(-1, '−Δ/2'), (0, '0'), (1, 'Δ/2')], yt=[(1, '1/Δ')], yaxis_at=-1.6)
    p.path([(-1.6, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (1.6, 0)], color=BLUE)
    p.area(lambda x: 1, -1, 1, color=PALE)
    p.path([(-1.6, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (1.6, 0)], color=BLUE)
    return svg(740, 330, p.svg(), 'Uniform density of the quantization noise: height 1/Δ between −Δ/2 and Δ/2', scale=0.9)


def fig_ex2():
    rows = []
    for i, L in enumerate((8, 16)):
        D = 10 / L
        q = q_midrise(D, L)
        y0 = 40 + i * 300
        p = Plot(70, y0 + 30, 560, 190, (-5, 5), (-5.6, 5.6), xname='*t*', xt=[(k, str(k).replace('-', '−')) for k in (-4, -2, 0, 2, 4)], yt=[(-5, '−5'), (5, '5')], xaxis_at=-5.6, yaxis_at=-5)
        p.hline(0, color='#C9CEDD', dash='4 4', width=1.5)
        p.curve(lambda t: 5 * math.cos(t), -5, 5, color='#9AA3BD', width=2.5, dash='8 6')
        stair(p, lambda t: q(5 * math.cos(t)), -5, 5, n=3000)
        p.text(-5, 6.4, f'{L} levels · {int(math.log2(L))} bits', 24, 'start', NAVY, dx=20, weight=700)
        p2 = Plot(800, y0 + 30, 520, 190, (-5, 5), (-0.75, 0.75), xname='*t*', xt=[(k, str(k).replace('-', '−')) for k in (-4, -2, 0, 2, 4)], yt=[(D / 2, f'{D/2:g}'), (-D / 2, f'−{D/2:g}')], xaxis_at=-0.75, yaxis_at=-5)
        p2.hline(0, color='#C9CEDD', dash='4 4', width=1.5)
        p2.curve(lambda t: 5 * math.cos(t) - q(5 * math.cos(t)), -5, 5, n=3000, color=RED, width=2)
        p2.text(-5, 0.86, 'error *m*(*t*) − ℚ(*m*(*t*))', 24, 'start', RED, dx=20, weight=700)
        rows.append(p.svg() + p2.svg())
    return svg(1420, 680, ''.join(rows), 'The signal 5 cos t quantized with 8 and with 16 uniform levels (staircases), and the two error signals, bounded by ±0.625 and ±0.3125', scale=0.8)


def q4(x):
    return -30 if x < -40 else -10 if x < -20 else 0 if x <= 20 else 10 if x <= 40 else 30


def fig_ex4q():
    p = Plot(70, 60, 560, 380, (-60, 60), (-35, 35), xname='*x*', yname='ℚ(*x*)', xt=[(v, str(v).replace('-', '−')) for v in (-40, -20, 20, 40)], yt=[(v, str(v).replace('-', '−')) for v in (-30, -10, 10, 30)], grid=True)
    stair(p, q4, -60, 60)
    return svg(680, 500, p.svg(), 'Quantizer of Example 4: output −30 below −40, −10 from −40 to −20, 0 from −20 to 20, 10 from 20 to 40, 30 above 40', scale=0.78)


def fig_ex4pdf(levels=(-30, -10, 0, 10, 30), tag=''):
    f = lambda x: phi(x / 20) / 20
    p = Plot(60, 60, 1100, 260, (-70, 70), (0, 0.022), xname='*x*', yname='*f*_{*X*}(*x*)', xt=[(v, str(v).replace('-', '−')) for v in (-60, -40, -20, 0, 20, 40, 60)])
    p.curve(f, -70, 70, color=BLUE)
    for b in (-40, -20, 20, 40): p.vline(b, color=NAVY, dash='', width=2.5, y0=0, y1=0.021)
    for v in levels: p.dot(v, 0, RED, 9)
    for v in levels:
        if v: p.text(v, 0.0, f'{v:.4g}'.replace('-', '−'), 22, color=RED, dy=-20, weight=600)
    if tag: p.text(-70, 0.023, tag, 24, 'start', NAVY, weight=700)
    return svg(1220, 380, p.svg(), 'Gaussian density with standard deviation 20, the four boundaries ±20 and ±40, and the representation levels as red dots', scale=0.66)


# ---------------------------------------------------------------- slides
def build():
    out = []
    out.append(opener(3, 'Quantization'))
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 1100px;gap:40px;align-items:center"><div>'
            '<p class="lead"><span class="term">Quantization</span> replaces each sample amplitude by one value from a finite set.</p>'
            '<p class="lead f" style="margin-top:18px">Each sample moves to an allowed level, usually the <b>nearest</b> one.</p>'
            '<p class="lead f" style="margin-top:26px">More levels give a closer copy, but past <span class="m">2^R</span> levels they need more bits.</p>'
            '<p class="ann f" style="margin-top:26px">A finite set is enough: ear and eye miss tiny differences.</p>'
            f'</div><div class="f">{fig_ladder()}</div></div></div>')
    out.append(slide(EB3, 'Rounding samples to a finite set of levels', body, aside='Slide 15, notes p. 5. Learns: what a quantizer does to each sample.', k=0.94))

    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 1fr;gap:30px">'
            + note('Uniform', 'All steps have the same size <span class="m">\\Delta</span>. Simple, and best when every amplitude is equally likely.', frag=False)
            + note('Non-uniform', 'Steps of different sizes: small where amplitudes are frequent, large where they are rare (Section 5).', frag=False, green=True)
            + '</div><p class="lead" style="margin-top:40px">Words used from now on:</p>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:16px 60px;margin-top:14px">'
            '<p class="lead" style="font-size:36px"><span class="term">level</span> <span class="m">v_k</span>: an allowed output value</p>'
            '<p class="lead" style="font-size:36px"><span class="term">boundary</span> <span class="m">m_k</span>: where the output changes</p>'
            '<p class="lead" style="font-size:36px"><span class="term">cell</span> <span class="m">J_k=\\{m_k&lt;m\\le m_{k+1}\\}</span></p>'
            '<p class="lead" style="font-size:36px"><span class="m">L</span>: number of levels; <span class="m">\\Delta</span>: step size</p></div></div>')
    out.append(slide(EB3, 'Uniform and non-uniform quantizers', body, aside='Slides 15–17, notes p. 5. Learns: the two families and the names level, boundary, cell, L and Δ.'))

    body = ('<div class="stage">' + f'<div>{fig_mid()}</div>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:4px">'
            '<p class="ann">Midrise: 0 is a boundary. Levels at <span class="m">\\pm\\Delta/2,\\pm3\\Delta/2,\\ldots</span> A symmetric midrise has an even number of levels.</p>'
            '<p class="ann">Midtread: 0 is a level. Small inputs give exactly 0. A symmetric midtread has an odd number of levels.</p></div></div>')
    out.append(slide(EB3, 'Midrise and midtread quantizers', body, aside='Slide 16, notes p. 5. Learns: the two uniform staircases and where zero sits in each.'))

    st.reset()
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:640px 1fr;gap:60px;align-items:start"><div>'
            '<p class="lead" style="font-size:36px">The midrise staircase with <span class="m">L=10</span>, <span class="m">\\Delta=1</span>, on <span class="m">[-5,5]</span>:</p>'
            + M('\\mathbb{Q}(m)=\\begin{cases}4.5, & 4<m\\le 5\\\\ 3.5, & 3<m\\le 4\\\\ \\ \\vdots & \\ \\ \\vdots\\\\ -3.5, & -4<m\\le -3\\\\ -4.5, & -5\\le m\\le -4\\end{cases}', 40, 'margin-top:20px')
            + '</div><div>'
            + st('k=\\lceil m/\\Delta\\rceil', 'the cell number: $m$ lies in the cell $((k-1)\\Delta,k\\Delta]$', gap=0, size=40)
            + st('\\mathbb{Q}(m)=\\Delta\\left(k-\\tfrac12\\right)', 'midrise: the level is the centre of its cell', size=40)
            + st('\\mathbb{Q}(2.3)=1\\cdot(3-\\tfrac12)=\\R{2.5}', '$k=\\lceil2.3\\rceil=3$', size=40)
            + st('\\mathbb{Q}(-1.7)=1\\cdot(-1-\\tfrac12)=\\R{-1.5}', '$k=\\lceil-1.7\\rceil=-1$: the ceiling rounds up, also for negatives', size=40)
            + st('\\mathbb{Q}(4)=1\\cdot(4-\\tfrac12)=\\R{3.5}', '$k=\\lceil4\\rceil=4$: a cell keeps its upper end, as in the table', size=40)
            + '<p class="ann f" style="margin-top:14px">The one exception is the end point <span class="m">m=-5</span>: it joins the lowest cell, <span class="m">k=-4</span>.</p>'
            + '</div></div></div>')
    out.append(slide(EB3, 'The quantizer function', body, aside='Slide 17, notes p. 5. Learns: the staircase as a function, and a formula that finds the level of any input.'))

    st.reset()
    body = ('<div class="stage"><p class="lead">For a given input density <span class="m">f_M(m)</span>, which boundaries and levels make the mean-square error smallest?</p>'
            f'<div class="f" style="margin-top:16px">{fig_lloyd()}</div>'
            + M('D=E\\big[(M-\\mathbb{Q}(M))^2\\big]=\\sum_{k=1}^{L}\\int_{m_k}^{m_{k+1}}(m-v_k)^2\\,f_M(m)\\,dm', 44, 'margin-top:10px', cls='f')
            + '<p class="ann f" style="margin-top:10px">Inside cell <span class="m">J_k</span> the output is <span class="m">v_k</span>, so the error there is <span class="m">m-v_k</span>.</p></div>')
    out.append(slide(EB3, 'The best quantizer for a given density', body, aside='Slide 17, notes p. 5. Learns: the design question and the error D written cell by cell.'))

    body = ('<div class="stage" style="justify-content:flex-start;margin-top:20px">'
            '<p class="lead">Setting the derivatives of <span class="m">D</span> to zero gives the <span class="term">Lloyd–Max conditions</span>. They hold for the best quantizer when every boundary and every level may be chosen freely and the density is positive on each cell.</p>'
            '<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:40px">'
            '<div class="f"><p class="lead" style="font-size:36px"><b>1. Midpoint condition.</b> Each boundary lies halfway between the two levels beside it.</p>'
            + result('m_k=\\tfrac12\\,(v_{k-1}+v_k)', 48, 'margin-top:24px', frag=False) + '</div>'
            '<div class="f"><p class="lead" style="font-size:36px"><b>2. Centroid condition.</b> Each level is the centre of mass of the density over its cell.</p>'
            + result('v_k=\\dfrac{\\int_{J_k} m\\,f_M(m)\\,dm}{\\int_{J_k} f_M(m)\\,dm}', 48, 'margin-top:24px', frag=False) + '</div></div>'
            '<p class="ann f" style="margin-top:34px">Condition 1 is the nearest-level rule for the given levels. Condition 2 is the conditional mean <span class="m">E[M\\mid M\\in J_k]</span>.</p></div>')
    out.append(slide(EB3, 'Lloyd–Max conditions', body, aside='Slide 17, notes p. 5. Learns: the two necessary conditions of an optimal scalar quantizer.'))

    st.reset()
    body = ('<div class="stage">'
            '<p class="lead" style="font-size:36px">The boundary <span class="m">m_k</span> is the upper limit of cell <span class="m">k-1</span> and the lower limit of cell <span class="m">k</span>. Only these two terms of <span class="m">D</span> contain it.</p>'
            + st('\\frac{\\partial D}{\\partial m_k}=(m_k-v_{k-1})^2f_M(m_k)-(m_k-v_k)^2f_M(m_k)', 'Leibniz rule: $d/dx$ of $\\int$ up to $x$ is the integrand at $x$; at a lower limit it enters with a minus sign', gap=20, size=42)
            + st('(m_k-v_{k-1})^2=(m_k-v_k)^2', 'set the derivative to zero and divide by $f_M(m_k)>0$', size=42)
            + st('m_k-v_{k-1}=v_k-m_k', 'take square roots; $v_{k-1}<m_k<v_k$, so both sides are positive', size=42)
            + st('\\R{m_k=\\tfrac12\\,(v_{k-1}+v_k)}', 'solve for $m_k$', size=42)
            + '</div>')
    out.append(slide(EB3, 'Midpoint condition', body, st='Derivation', aside='Derivation added (the result is stated without proof in both sources). Learns: where the midpoint rule comes from.'))

    st.reset()
    body = ('<div class="stage">'
            '<p class="lead" style="font-size:36px">The level <span class="m">v_k</span> appears only in the term of cell <span class="m">J_k</span>.</p>'
            + st('\\frac{\\partial D}{\\partial v_k}=\\int_{J_k}\\frac{\\partial}{\\partial v_k}(m-v_k)^2f_M(m)\\,dm=-2\\int_{J_k}(m-v_k)\\,f_M(m)\\,dm', 'the limits do not depend on $v_k$; differentiate inside; chain rule', gap=20, size=42)
            + st('\\int_{J_k}m\\,f_M(m)\\,dm-v_k\\int_{J_k}f_M(m)\\,dm=0', 'set to zero, divide by $-2$, split the integral; $v_k$ is a constant', size=42)
            + st('\\R{v_k=\\frac{\\int_{J_k}m\\,f_M(m)\\,dm}{\\int_{J_k}f_M(m)\\,dm}=E[M\\mid M\\in J_k]}', 'solve for $v_k$; the ratio is the mean of $M$ given that $M$ lies in $J_k$', size=42)
            + '</div>')
    out.append(slide(EB3, 'Centroid condition', body, st='Derivation', aside='Derivation added. Learns: the level is the conditional mean of its cell.'))

    st.reset()
    stmt = 'The input $M$ is uniform on $[-1,1]$. Use $L=4$ levels.'
    qs = [('a', 'Find the centroid of a cell $(a,b]$ inside $[-1,1]$.', True), ('b', 'Check that the uniform midrise quantizer meets both Lloyd–Max conditions.', False)]
    sol = (solhead('SOLUTION (a)') + st('v=\\frac{\\int_{a}^{b}m\\,\\tfrac12\\,dm}{\\int_{a}^{b}\\tfrac12\\,dm}', 'centroid condition with the flat density ½ on $[-1,1]$', gap=0)
           + st('=\\frac{(b^2-a^2)/4}{(b-a)/2}', 'antiderivatives $m^2/4$ and $m/2$')
           + st('=\\frac{(b-a)(b+a)/4}{(b-a)/2}=\\R{\\frac{a+b}{2}}', '$b^2-a^2=(b-a)(b+a)$; cancel $b-a$')
           + '<p class="ann f" style="margin-top:16px">For a flat density the centroid is the centre of the cell.</p>')
    out.append(example(EB3, 'Lloyd–Max for a flat density', 'Extra example · special case, part (a)', 'EXTRA EXAMPLE', stmt, qs, sol))
    st.reset()
    sol = (solhead('SOLUTION (b)') + st('\\text{cells }[-1,-0.5],\\ (-0.5,0],\\ (0,0.5],\\ (0.5,1]', 'four equal cells of width $\\Delta=2/4=0.5$', gap=0, size=40)
           + st('v=-0.75,\\ -0.25,\\ 0.25,\\ 0.75', 'part (a): each level at the centre of its cell, so the centroid condition holds', size=40)
           + st('\\begin{aligned}&\\tfrac12(-0.75-0.25)=-0.5,\\quad \\tfrac12(-0.25+0.25)=0\\\\ &\\tfrac12(0.25+0.75)=0.5\\end{aligned}', 'midpoint condition: each boundary is halfway between its two levels ✓', size=40)
           + '<p class="ann f" style="margin-top:16px">Both conditions hold: for a flat density the uniform midrise quantizer meets the Lloyd–Max conditions.</p>')
    out.append(example(EB3, 'Lloyd–Max for a flat density', 'Extra example · special case, part (b)', 'EXTRA EXAMPLE', stmt, [(a, b, not c) for a, b, c in qs], sol))

    st.reset()
    sol = (solhead() + st('\\text{midrise: } \\mathbb{Q}(m)=\\Delta\\big(\\lceil m/\\Delta\\rceil-\\tfrac12\\big)', 'the rule of the quantizer-function slide', gap=0, size=36)
           + st('\\text{midtread: } \\mathbb{Q}(m)=\\Delta\\big\\lfloor m/\\Delta+\\tfrac12\\big\\rfloor', 'rounds to the nearest multiple of $\\Delta$', size=36)
           + st('\\mathbb{Q}(0.3)=0.5,\\ \\ \\mathbb{Q}(-0.3)=-0.5,\\ \\ \\mathbb{Q}(0)=-0.5', 'midrise with $\\Delta=1$: $k=\\lceil0.3\\rceil=1$, $\\lceil-0.3\\rceil=0$, $\\lceil0\\rceil=0$', size=36)
           + st('\\mathbb{Q}(0.3)=0,\\ \\ \\mathbb{Q}(-0.3)=0,\\ \\ \\mathbb{Q}(0)=0', 'midtread with $\\Delta=1$: $\\lfloor0.8\\rfloor=0$, $\\lfloor0.2\\rfloor=0$, $\\lfloor0.5\\rfloor=0$', size=36)
           + st('|0.3-0.5|=0.2,\\qquad |0.3-0|=0.3', 'errors for $m=0.3$; both stay within $\\Delta/2=0.5$', size=36)
           + '<p class="ann f" style="margin-top:14px">(c) Near silence the midrise output jumps between $\\pm0.5$ on tiny noise; the midtread output stays at 0.</p>')
    out.append(example(EB3, 'Midrise or midtread for a quiet input', 'Extra example', 'EXTRA EXAMPLE',
                       'Two uniform quantizers with $\\Delta=1$ receive the small inputs $m=0.3$, $-0.3$ and 0.',
                       [('a', 'Find the midrise and the midtread outputs.', True), ('b', 'Compare the errors for $m=0.3$.', True), ('c', 'Which suits a channel that is mostly silent?', True)], sol, k=0.88))

    out.append(summary_slide(EB3, 'Quantizers and the Lloyd–Max conditions', [
        ('Midrise level ($-m_{\\max}$ joins the lowest cell)', M('\\mathbb{Q}(m)=\\Delta\\left(\\lceil m/\\Delta\\rceil-\\tfrac12\\right)', 42)),
        ('Error to minimize', M('D=\\sum_k\\int_{J_k}(m-v_k)^2f_M(m)\\,dm', 40)),
        ('Midpoint condition', M('m_k=\\tfrac12(v_{k-1}+v_k)', 42)),
        ('Centroid condition', M('v_k=E[M\\mid M\\in J_k]', 42))],
        'put the level at the centre of the cell for any density; the centroid moves toward the side where the density is larger.'))

    # ---------------- Section 4
    out.append(opener(4, 'Quantization Noise and SQNR'))
    body = ('<div class="stage"><p class="lead">Quantization changes almost every sample a little. The change is a signal of its own, the <span class="term">quantization noise</span>:</p>'
            + M('Q=M-V=M-\\mathbb{Q}(M)', 52, 'margin:20px 0 10px', cls='f') + f'<div class="f">{fig_noise()}</div>'
            '<p class="ann f">With each level at the centre of its cell, the noise is never larger than half a step: <span class="m">|q|\\le\\Delta/2</span> inside the quantizer range.</p></div>')
    out.append(slide(EB4, 'Quantization noise', body, aside='Slide 18, notes p. 6. Learns: the noise q = m − ℚ(m) and its sawtooth shape.'))

    st.reset()
    body = ('<div class="stage">'
            + M('D=E[Q^2]=E\\big[(M-\\mathbb{Q}(M))^2\\big]=\\int_{-\\infty}^{\\infty}\\big(m-\\mathbb{Q}(m)\\big)^2 f_M(m)\\,dm', 44, 'margin-bottom:24px')
            + '<p class="lead" style="font-size:36px">Is <span class="m">E[Q^2]</span> the noise <i>variance</i>? Only if the noise has zero mean. Assume a density that is even, <span class="m">f_M(-m)=f_M(m)</span>, and a symmetric quantizer, <span class="m">\\mathbb{Q}(-m)=-\\mathbb{Q}(m)</span> except at the boundaries (a set of probability zero).</p>'
            + st('E[Q]=E[M]-E[\\mathbb{Q}(M)]', 'expectation is linear', gap=18, size=42)
            + st('E[\\mathbb{Q}(M)]=\\int \\mathbb{Q}(m)\\,f_M(m)\\,dm=0,\\qquad E[M]=0', 'odd function times even function: the two halves cancel', size=42)
            + st('\\operatorname{Var}(Q)=E[Q^2]-(E[Q])^2=\\R{E[Q^2]}', 'variance formula with $E[Q]=0$', size=42)
            + '</div>')
    out.append(slide(EB4, 'Mean-square error and zero-mean noise', body, aside='Slide 18, notes p. 6. Learns: D as an integral; zero mean needs symmetry of both density and quantizer.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:38px">Let <span class="m">M</span> be uniform on <span class="m">[-m_{\\max},m_{\\max}]</span> and let a uniform quantizer cover that range with <span class="m">L</span> cells.</p>'
            + st('\\text{range}=m_{\\max}-(-m_{\\max})=2m_{\\max}', 'width of the input range', gap=24, size=42)
            + st('\\R{\\Delta=\\frac{2m_{\\max}}{L}}', '$L$ cells of equal width share the range', size=42)
            + f'<div class="f" style="margin-top:20px">{fig_cell()}</div>'
            + '</div>')
    out.append(slide(EB4, 'Step size of a uniform quantizer', body, aside='Slide 19, notes p. 6. Learns: Δ = 2m_max/L and why the noise is bounded by Δ/2.'))

    st.reset()
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 700px;gap:40px;align-items:center"><div>'
            '<p class="lead" style="font-size:36px">When <span class="m">\\Delta</span> is small and the input stays inside the range, its density usually varies little across each cell. We then model the error as uniform over the cell:</p>'
            + M('Q\\sim\\mathcal U\\!\\left(-\\tfrac{\\Delta}{2},\\tfrac{\\Delta}{2}\\right):\\ f_Q(q)=\\tfrac{1}{\\Delta}\\ \\text{for}\\ |q|\\le\\tfrac{\\Delta}{2},\\ 0\\ \\text{otherwise}', 34, 'margin-top:20px', cls='f')
            + f'</div><div class="f">{fig_qpdf()}</div></div>'
            + st('E[Q^2]=\\int_{-\\Delta/2}^{\\Delta/2}q^2\\,\\frac{1}{\\Delta}\\,dq=\\frac{1}{\\Delta}\\left[\\frac{q^3}{3}\\right]_{-\\Delta/2}^{\\Delta/2}', 'definition of the second moment; antiderivative of $q^2$', gap=20, size=42)
            + st('=\\frac{1}{\\Delta}\\cdot\\frac{2}{3}\\cdot\\frac{\\Delta^3}{8}=\\R{\\frac{\\Delta^2}{12}}', 'the two limits give $(\\Delta/2)^3/3-(-\\Delta/2)^3/3$', size=42)
            + '</div>')
    out.append(slide(EB4, 'The uniform noise model', body, st='Derivation', aside='Slide 20, notes p. 6. Learns: the uniform-noise model and the noise power Δ²/12.', k=0.92))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:38px">With <span class="m">R</span> bits per sample the encoder can name <span class="m">L=2^R</span> levels, so <span class="m">R=\\log_2L</span>.</p>'
            + st('E[Q^2]=\\frac{\\Delta^2}{12}=\\frac{1}{12}\\left(\\frac{2m_{\\max}}{L}\\right)^2=\\frac{m_{\\max}^2}{3L^2}', 'insert $\\Delta=2m_{\\max}/L$; $4/12=1/3$', gap=24, size=42)
            + st('E[Q^2]=\\frac{m_{\\max}^2}{3\\cdot 2^{2R}}', '$L^2=(2^R)^2=2^{2R}$', size=42)
            + st('\\text{SQNR}=\\frac{P_M}{E[Q^2]}=\\frac{P_M}{m_{\\max}^2/(3\\cdot2^{2R})}', 'signal-to-quantization-noise ratio: signal power over noise power', size=42)
            + '<div class="f" style="margin-top:16px">' + result('\\text{SQNR}=\\frac{3P_M}{m_{\\max}^2}\\,2^{2R}', 40, frag=False) + '</div></div>')
    out.append(slide(EB4, 'Signal-to-quantization-noise ratio', body, st='Derivation', aside='Slide 21, notes p. 6–7. Learns: SQNR in terms of the signal power, the range and the number of bits.', k=0.85))

    st.reset()
    body = ('<div class="stage">'
            + st('\\text{SQNR}_{\\text{dB}}=10\\log_{10}\\!\\left(\\frac{3P_M}{m_{\\max}^2}\\,2^{2R}\\right)=10\\log_{10}\\frac{3P_M}{m_{\\max}^2}+10\\log_{10}2^{2R}', 'definition of dB; the log of a product is a sum of logs', gap=0, size=40)
            + st('10\\log_{10}2^{2R}=20R\\log_{10}2=20R\\,(0.301)=6.02R', 'log of a power: $\\log(a^b)=b\\log a$', size=42)
            + '<div class="f" style="margin-top:30px">' + result('\\text{SQNR}_{\\text{dB}}=10\\log_{10}\\frac{3P_M}{m_{\\max}^2}+6.02R', 48, frag=False)
            + '<p class="lead" style="font-size:36px;margin-top:24px">In this model, each extra bit adds <b class="cr">6.02 dB</b>: it halves <span class="m">\\Delta</span> and divides the noise power by 4.</p></div></div>')
    out.append(slide(EB4, 'SQNR in decibels', body, st='Derivation', aside='Slides 21–22, notes p. 7. Learns: the 6 dB-per-bit rule.'))

    body = ('<div class="stage"><p class="lead">The same ratio, written for the two kinds of input:</p>'
            '<div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:40px">'
            '<div class="f"><p class="lead" style="font-size:36px"><b>Random input</b> <span class="m">X</span>: use expectations.</p>'
            + M('\\text{SQNR}=\\frac{E[X^2]}{E\\big[(X-\\mathbb{Q}(X))^2\\big]}', 46, 'margin-top:20px') + '</div>'
            '<div class="f"><p class="lead" style="font-size:36px"><b>Known signal</b> <span class="m">x(t)</span>: use time averages.</p>'
            + M('\\text{SQNR}=\\frac{\\lim_{T\\to\\infty}\\frac1T\\int_{-T/2}^{T/2}x^2(t)\\,dt}{\\lim_{T\\to\\infty}\\frac1T\\int_{-T/2}^{T/2}\\big(x(t)-\\mathbb{Q}(x(t))\\big)^2dt}', 34, 'margin-top:20px') + '</div></div>'
            '<p class="ann f" style="margin-top:36px">The time-average form assumes a signal with finite, nonzero average power. For a periodic signal both averages can be taken over one period; the factors <span class="m">1/T</span> cancel.</p></div>')
    out.append(slide(EB4, 'SQNR of a random variable and of a signal', body, aside='Slide 22. Learns: SQNR with expectations and with time averages.'))

    # Example 2
    stmt = 'The signal $m(t)=5\\cos t$ is quantized by a uniform midrise quantizer on $[-5,5]$.'
    qs = [('a', 'Find the average power of $m(t)$.', True), ('b', 'Find $\\Delta$ and the SQNR in dB for 3 bits per sample.', False), ('c', 'Repeat for 4 bits per sample.', False)]
    body = ('<div class="stage"><p class="lead" style="font-size:36px">The signal and its quantized versions, with the error <span class="m">m(t)-\\mathbb{Q}(m(t))</span> on the right. Each error stays within <span class="m">\\pm\\Delta/2</span>.</p>'
            f'<div class="f" style="margin-top:20px">{fig_ex2()}</div></div>')
    out.append(slide(EB4, 'SQNR of a quantized sinusoid', body, st='Example 2 · the signals', aside='Slides 23–24 (plots redrawn from the formulas). Learns: what 3-bit and 4-bit quantization do to a sine.'))
    st.reset()
    sol = (solhead('SOLUTION (a)')
           + st('5\\cos t=\\tfrac52e^{jt}+\\tfrac52e^{-jt}\\ \\Rightarrow\\ a_1=a_{-1}=\\tfrac52', 'Fourier series coefficients from Euler', gap=6, size=38)
           + st('P_M=\\sum_k|a_k|^2=2\\left(\\tfrac52\\right)^2=\\R{\\tfrac{25}{2}\\ \\text{V}^2}', 'Parseval: power is the sum of $|a_k|^2$', size=38, gap=14))
    out.append(example(EB4, 'SQNR of a quantized sinusoid', 'Example 2 · part (a)', 'EXAMPLE', stmt, qs, sol, k=0.88))
    st.reset()
    sol = (solhead('SOLUTION (b), (c)') + st('\\Delta=\\frac{2(5)}{8}=\\R{1.25\\ \\text{V}},\\qquad \\Delta=\\frac{2(5)}{16}=\\R{0.625\\ \\text{V}}', '$\\Delta=2m_{\\max}/L$ with $m_{\\max}=5$ V, $L=8$ and $L=16$', gap=0, size=40)
           + st('10\\log_{10}\\frac{3(25/2)}{5^2}=10\\log_{10}1.5=1.76\\ \\text{dB}', 'first term of the dB formula; $P_M=25/2$, $m_{\\max}^2=25$', size=40)
           + st('R=3:\\ 1.76+6.02(3)=\\R{19.82\\ \\text{dB}}', 'add 6.02 dB per bit', size=40)
           + st('R=4:\\ 1.76+6.02(4)=\\R{25.84\\ \\text{dB}}', 'one more bit, 6.02 dB more', size=40)
           + '<p class="ann f" style="margin-top:16px">Check: a direct time average of the error gives 19.09 dB and 25.31 dB. The uniform-noise model is close, and closer as $R$ grows.</p>')
    out.append(example(EB4, 'SQNR of a quantized sinusoid', 'Example 2 · parts (b) and (c)', 'EXAMPLE', stmt, [(a, b, not c) for a, b, c in qs], sol, k=0.92))

    # Example 3
    stmt = 'The input $M$ to a uniform quantizer is uniform on $[-1,1]$. The quantizer has 256 levels.'
    qs = [('a', 'Find the signal power and the step size.', True), ('b', 'Find the SQNR in dB.', False)]
    st.reset()
    sol = (solhead('SOLUTION (a)') + st('P_M=E[M^2]=\\int_{-1}^{1}m^2\\,\\tfrac12\\,dm=\\tfrac12\\left[\\tfrac{m^3}{3}\\right]_{-1}^{1}=\\R{\\tfrac13}', 'second moment; the density is ½ on $[-1,1]$', gap=0, size=42)
           + st('\\Delta=\\frac{2m_{\\max}}{L}=\\frac{2(1)}{256}=\\R{\\frac{1}{128}}', 'step size with $m_{\\max}=1$', size=42)
           + st('E[Q^2]=\\frac{\\Delta^2}{12}=\\frac{1}{12\\cdot128^2}=5.09\\times10^{-6}', 'uniform noise; here it is exact, since $M$ is flat in every cell', size=42))
    out.append(example(EB4, 'SQNR for a uniform input', 'Example 3 · part (a)', 'EXAMPLE', stmt, qs, sol))
    sol = (solhead('SOLUTION (b)') + st('\\text{SQNR}=\\frac{P_M}{E[Q^2]}=\\frac{1/3}{1/(12\\cdot128^2)}', 'signal power over noise power', gap=0, size=40)
           + st('=4\\cdot128^2=65\\,536', '$12/3=4$', size=40)
           + st('10\\log_{10}65\\,536=\\R{48.16\\ \\text{dB}}', 'to decibels', size=40)
           + st('10\\log_{10}\\frac{3(1/3)}{1^2}+6.02(8)=0+48.16\\ \\text{dB}\\ \\checkmark', 'check with the dB formula: $256=2^8$, so $R=8$', size=40)
           + '<p class="ann f" style="margin-top:16px">For a flat input that fills the range, $\\text{SQNR}=2^{2R}$ exactly: 6.02 dB per bit and nothing else.</p>')
    out.append(example(EB4, 'SQNR for a uniform input', 'Example 3 · part (b), a check', 'EXAMPLE', stmt, [(a, b, not c) for a, b, c in qs], sol, k=0.93))

    # Example 4
    stmt = ('The input $X(t)$ is a zero-mean, strict-sense stationary Gaussian process with power spectral density $S_X(f)=2$ for $|f|&lt;100$ Hz and 0 otherwise. '
            'It is sampled at the Nyquist rate. Each sample is quantized to the levels 0, $\\pm10$ and $\\pm30$, with boundaries at $\\pm20$ and $\\pm40$.')
    qs = [('a', 'Find the signal power and the density of one sample.', True), ('b', 'Find the noise power $E[(X-\\mathbb{Q}(X))^2]$.', False), ('c', 'Find the SQNR in dB.', False)]
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:640px 1fr;gap:40px;align-items:center">'
            f'<div>{fig_ex4q()}</div><div><p class="lead" style="font-size:36px">Five levels: <span class="m">0,\\ \\pm10,\\ \\pm30</span>. Boundaries at <span class="m">\\pm20</span> and <span class="m">\\pm40</span>.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:24px">Below, the density of one sample with the same boundaries and levels.</p></div></div>'
            f'<div class="f" style="margin-top:10px">{fig_ex4pdf()}</div></div>')
    out.append(slide(EB4, 'SQNR of a Gaussian source', body, st='Example 4 · the quantizer', aside='Slides 27–28. Learns: the quantizer of Example 4 over the Gaussian density.'))
    st.reset()
    sol = (solhead('SOLUTION (a)') + '<div style="display:flex;gap:20px;align-items:center"><div>'
           + st('P_X=\\int_{-100}^{100}2\\,df=\\R{400}', 'power is the area under the PSD $S_X(f)$', gap=0, size=38)
           + st('P_X=R_X(0)=E[X^2(t)]=\\sigma_X^2', 'zero mean, so the power is the variance', size=38)
           + st('f_X(x)=\\frac{1}{\\sqrt{800\\pi}}\\,e^{-x^2/800}', 'Gaussian density with $\\sigma^2=400$: $2\\pi\\sigma^2=800\\pi$, $2\\sigma^2=800$', size=38)
           + '</div></div>')
    out.append(example(EB4, 'SQNR of a Gaussian source', 'Example 4 · part (a)', 'EXAMPLE', stmt, qs, sol, cols=560, long=True, k=0.86))

    st.reset()
    qb = [('a', qs[0][1], False), ('b', qs[1][1], True), ('c', qs[2][1], False)]
    sol = (solhead('SOLUTION (b) · one cell, two integrals') + '<p class="ann" style="margin-bottom:10px">Cell <span class="m">(a,b]</span> with level <span class="m">v</span>; let <span class="m">P=\\Pr\\{a&lt;X\\le b\\}</span>.</p>'
           + st('f_X\'(x)=-\\frac{x}{\\sigma^2}f_X(x)\\ \\Rightarrow\\ x\\,f_X=-\\sigma^2f_X\'', 'differentiate $e^{-x^2/(2\\sigma^2)}$ with the chain rule', gap=0, size=36)
           + st('\\int_a^b x\\,f_X\\,dx=-\\sigma^2\\big[f_X\\big]_a^b=\\sigma^2\\big[f_X(a)-f_X(b)\\big]', 'integrate $-\\sigma^2f\'$', size=36)
           + st('\\int_a^b x^2f_X\\,dx=-\\sigma^2\\big[x f_X\\big]_a^b+\\sigma^2\\!\\int_a^b f_X\\,dx', 'by parts: $u=x$, $dv=-\\sigma^2f\'\\,dx$', size=36)
           + st('=\\sigma^2P+\\sigma^2\\big[a f_X(a)-b f_X(b)\\big]', 'the last integral is $P$', size=36))
    out.append(example(EB4, 'SQNR of a Gaussian source', 'Example 4 · part (b), one cell', 'EXAMPLE', stmt, qb, sol, cols=560, long=True))
    st.reset()
    sol = (solhead('SOLUTION (b) · one cell, the noise') + st('I=\\int_a^b(x-v)^2f_X\\,dx=\\int_a^b x^2f_X\\,dx-2v\\!\\int_a^b x f_X\\,dx+v^2P', 'expand $(x-v)^2=x^2-2vx+v^2$', gap=0, size=36)
           + st('I=(\\sigma^2+v^2)P+\\sigma^2\\big[(a-2v)f_X(a)-(b-2v)f_X(b)\\big]', 'insert the two integrals and collect terms', size=36)
           + st('P=\\Phi(b/20)-\\Phi(a/20)', '$\\Phi$: standard Gaussian distribution function; $\\sigma=20$', size=36)
           + st('f_X(20)=0.0120985,\\quad f_X(40)=0.0026995', 'density at $1\\sigma$ and $2\\sigma$', size=36))
    out.append(example(EB4, 'SQNR of a Gaussian source', 'Example 4 · part (b), one cell', 'EXAMPLE', stmt, qb, sol, cols=560, long=True))

    st.reset()
    tbl = ('<table class="tbl f" style="font-size:30px;margin-top:6px"><tr><th>cell</th><th>$v$</th><th>probability</th><th>integral</th></tr>'
           '<tr><td>$(-\\infty,-40]$</td><td>$-30$</td><td>0.02275</td><td>7.979</td></tr><tr><td>$(-40,-20]$</td><td>$-10$</td><td>0.13591</td><td>46.356</td></tr>'
           '<tr><td>$(-20,20]$</td><td>0</td><td>0.68269</td><td>79.499</td></tr><tr><td>$(20,40]$</td><td>10</td><td>0.13591</td><td>46.356</td></tr>'
           '<tr><td>$(40,\\infty)$</td><td>30</td><td>0.02275</td><td>7.979</td></tr></table>')
    sol = (solhead('SOLUTION (b), (c)') + st('I_{(20,40]}=500(0.135905)+400\\big[0-20(0.0026995)\\big]=67.9526-21.5964=46.356', 'one-cell formula: $a=20$, $b=40$, $v=10$; $a-2v=0$', gap=0, size=29)
           + tbl
           + st('E[(X-\\mathbb{Q}(X))^2]=\\textstyle\\sum I=\\R{188.17}', 'add the five cells of the table', size=36, gap=16)
           + st('\\text{SQNR}=10\\log_{10}\\frac{400}{188.17}=\\R{3.28\\ \\text{dB}}', 'signal power over noise power', size=36, gap=16))
    out.append(example(EB4, 'SQNR of a Gaussian source', 'Example 4 · parts (b) and (c)', 'EXAMPLE', stmt, [('a', qs[0][1], False), ('b', qs[1][1], True), ('c', qs[2][1], True)], sol, cols=560, long=True, k=0.9))

    st.reset()
    sol = (solhead() + st('m_{\\max}=A,\\ P_M=\\tfrac{A^2}{2}\\Rightarrow 10\\log_{10}\\tfrac{3}{2}=1.76\\ \\text{dB}', 'full load: the sine fills the range; power of $A\\cos$ is $A^2/2$', gap=0, size=40)
           + st('R=16:\\ 1.76+6.02(16)=\\R{98.1\\ \\text{dB}}', 'dB formula', size=40)
           + st('1.76+6.02R\\ge 40\\ \\Rightarrow\\ R\\ge\\frac{40-1.76}{6.02}=6.35', 'solve for $R$', size=40)
           + st('\\R{R=7\\ \\text{bits}}\\quad(1.76+6.02\\cdot7=43.9\\ \\text{dB})', 'round up to a whole bit; uniform-noise model (a direct average gives 43.7 dB)', size=40))
    out.append(example(EB4, 'How many bits for a target SQNR', 'Extra example', 'EXTRA EXAMPLE',
                       'A sinusoid fills the full range $[-A,A]$ of a uniform quantizer.',
                       [('a', 'Find the SQNR with 16 bits per sample.', True), ('b', 'Find the fewest bits that give $\\text{SQNR}\\ge40$ dB.', True)], sol))

    st.reset()
    sol = (solhead('SOLUTION (a)') + st('v=\\frac{\\int_a^b x f_X\\,dx}{P}=\\frac{\\sigma^2\\big[f_X(a)-f_X(b)\\big]}{P}', 'centroid condition with the first integral of Example 4', gap=0, size=40)
           + st('v_{(20,40]}=\\frac{400(0.0120985-0.0026995)}{0.135905}=\\R{27.663}', 'Example 4 values', size=40)
           + st('v_{(40,\\infty)}=\\frac{400(0.0026995-0)}{0.0227501}=\\R{47.464}', '$f_X(x)\\to0$ as $x\\to\\infty$', size=40)
           + st('\\text{inner cell: } v=0\\ \\Rightarrow\\ \\text{levels } 0,\\ \\pm27.66,\\ \\pm47.46', 'the inner cell is symmetric, so its centroid stays at 0', size=40))
    stmt5 = 'Keep the boundaries $\\pm20$ and $\\pm40$ of Example 4, but move each level to the centroid of its cell.'
    out.append(example(EB4, 'Better levels for the Gaussian source', 'Extra example · part (a)', 'EXTRA EXAMPLE', stmt5,
                       [('a', 'Find the new levels.', True), ('b', 'Find the new noise power and SQNR.', False), ('c', 'Is the midpoint condition still met?', False)], sol))
    st.reset()
    sol = (solhead('SOLUTION (b)') + st('I_k=\\int_{J_k}x^2f_X\\,dx-2v_k\\!\\int_{J_k}x\\,f_X\\,dx+v_k^2P_k', 'expand $(x-v_k)^2$ in the noise of cell $k$', gap=0, size=36)
           + st('\\int_{J_k}x\\,f_X\\,dx=v_kP_k\\ \\Rightarrow\\ I_k=\\int_{J_k}x^2f_X\\,dx-v_k^2P_k', 'centroid condition: the integral of $x\\,f_X$ over the cell is $v_kP_k$', size=36)
           + st('D=\\sum_k I_k=\\sigma^2-\\sum_k v_k^2P_k', 'the cells cover the line, so the $x^2$ integrals add to $E[X^2]=\\sigma^2$', size=36)
           + '<p class="ann f" style="margin-top:16px">With centroid levels the noise is the signal power minus the power of the levels.</p>')
    qb5 = [('a', 'Find the new levels.', False), ('b', 'Find the new noise power and SQNR.', True), ('c', 'Is the midpoint condition still met?', False)]
    out.append(example(EB4, 'Better levels for the Gaussian source', 'Extra example · part (b), the formula', 'EXTRA EXAMPLE', stmt5, qb5, sol))
    st.reset()
    sol = (solhead('SOLUTION (b)') + st('D=400-2\\big[27.663^2(0.135905)+47.4643^2(0.0227501)\\big]', 'the inner level is 0; two equal cells on each side', gap=0, size=34)
           + st('=400-2(104.00+51.253)=\\R{89.49}', 'compute the two products')
           + st('10\\log_{10}\\tfrac{400}{89.49}=\\R{6.50\\ \\text{dB}}', '3.23 dB better than the 3.28 dB of Example 4'))
    out.append(example(EB4, 'Better levels for the Gaussian source', 'Extra example · part (b), the numbers', 'EXTRA EXAMPLE', stmt5, qb5, sol))
    st.reset()
    sol = (solhead('SOLUTION (c)') + st('m=\\tfrac12(v_{(-20,20]}+v_{(20,40]})=\\tfrac12(0+27.663)=13.83', 'midpoint condition between the two new levels', gap=0, size=38)
           + st('13.83\\ne20', 'the boundary at 20 is not halfway between the new levels: it should move to 13.83')
           + '<p class="lead f" style="margin-top:30px;font-size:34px">Moving the boundaries, then the levels again, and so on, is the <b>Lloyd algorithm</b>.</p>'
           + '<p class="ann f" style="margin-top:16px">No step can increase $D$. Repeated, the steps settle close to a quantizer that meets both Lloyd–Max conditions.</p>')
    out.append(example(EB4, 'Better levels for the Gaussian source', 'Extra example · part (c)', 'EXTRA EXAMPLE', stmt5,
                       [('a', 'Find the new levels.', False), ('b', 'Find the new noise power and SQNR.', False), ('c', 'Is the midpoint condition still met?', True)], sol))

    out.append(summary_slide(EB4, 'Quantization noise and SQNR', [
        ('Noise power (small $\\Delta$)', M('E[Q^2]=\\frac{\\Delta^2}{12},\\quad \\Delta=\\frac{2m_{\\max}}{L}', 40)),
        ('SQNR', M('\\text{SQNR}=\\frac{3P_M}{m_{\\max}^2}\\,2^{2R}', 42)),
        ('In decibels', M('10\\log_{10}\\frac{3P_M}{m_{\\max}^2}+6.02R', 42)),
        ('Full-load sine', M('1.76+6.02R\\ \\text{dB}', 42))],
        'use <span class="m">\\Delta=m_{\\max}/L</span>; the range is <span class="m">2m_{\\max}</span> wide, so <span class="m">\\Delta=2m_{\\max}/L</span>.'))
    return out
