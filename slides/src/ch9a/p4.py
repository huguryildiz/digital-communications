"""Part 4: sections 8-10 (decision regions; error probability; union bound) and the chapter summary."""
from lib import *
from math import erfc, sqrt, log10, sin, pi

S8, S9, S10 = 'Decision Regions', 'Error Probability from Decision Regions', 'Union Bound'
Qf = lambda x: 0.5 * erfc(x / sqrt(2))


def fig_binary(mu_frac=0.38, show_r=True, labels=True, w=900):
    """One-dimensional binary set: s0 at −d/2, s1 at +d/2, threshold at distance mu from s1."""
    a = Ax(40, 40, w - 160, 160, (-1.5, 1.5), (-1, 1))
    lam = 1 - 2 * mu_frac           # threshold position in units of d/2
    y = a.Y(0)
    s = f'<rect x="{a.X(-1.5):.1f}" y="40" width="{a.X(lam) - a.X(-1.5):.1f}" height="160" fill="{PALE}"/>'
    s += f'<rect x="{a.X(lam):.1f}" y="40" width="{a.X(1.5) - a.X(lam):.1f}" height="160" fill="{GOLD}"/>'
    s += line(a.X(-1.5), y, a.X(1.5) + 20, y, arrow=True) + T(a.X(1.5) + 26, y + 10, 'ψ(t)', 30, 'start', INK)
    s += line(a.X(lam), 40, a.X(lam), 200, GREEN, 3)
    s += T(a.X(-1.35), 76, 'R_0', 32, 'start') + T(a.X(1.35), 76, 'R_1', 32, 'end')
    s += dot(a.X(-1), y, 14, RED) + dot(a.X(1), y, 14, RED) + T(a.X(-1), y - 24, 's_0', 30) + T(a.X(1), y - 24, 's_1', 30)
    s += line(a.X(0), y - 8, a.X(0), y + 8, w=2) + T(a.X(0), y + 36, '0', 26)
    if labels:
        s += line(a.X(lam), y + 50, a.X(1), y + 50, INK, 2, arrow=True, both=True) + T((a.X(lam) + a.X(1)) / 2, y + 82, 'μ', 30)
        s += line(a.X(-1), y + 50, a.X(lam), y + 50, INK, 2, arrow=True, both=True) + T((a.X(-1) + a.X(lam)) / 2, y + 82, 'd − μ', 30)
        s += T(a.X(lam), 32, 'λ*', 28, 'middle', GREEN)
    s += T(a.X(-1), y + 128, '−d/2', 26) + T(a.X(1), y + 128, 'd/2', 26)
    return svg(w, 340, 'Binary set on one axis: s0 at −d/2, s1 at d/2; the threshold lambda* lies at distance mu from s1; R0 is left of it, R1 right', s, top=0)


def fig_bisector():
    a = Ax(60, 40, 400, 320, (-.3, 3.2), (-.3, 2.6))
    si, sj = (0.6, 0.5), (2.4, 1.7)
    m = ((si[0] + sj[0]) / 2, (si[1] + sj[1]) / 2)
    dx, dy = sj[0] - si[0], sj[1] - si[1]
    p1 = (m[0] - dy * .75, m[1] + dx * .75)
    p2 = (m[0] + dy * .75, m[1] - dx * .75)
    s = path([a.P(*p1), a.P(*p2), a.P(3.2, -.3), a.P(3.2, 2.6)], GOLD, 0, fill=GOLD, close=True).replace('stroke-width="0"', 'stroke-width="0" opacity="0.6"')
    s += line(*a.P(*si), *a.P(*sj), GREY, 2.5, '8 6')
    s += line(*a.P(*p1), *a.P(*p2), GREEN, 4)
    s += dot(*a.P(*si), 13) + dot(*a.P(*sj), 13) + T(a.X(si[0]) - 16, a.Y(si[1]) + 8, 's̄_i', 32, 'end', BLUE) + T(a.X(sj[0]) + 16, a.Y(sj[1]) + 8, 's̄_j', 32, 'start', BLUE)
    s += dot(*a.P(*m), 7, INK) + T(a.X(m[0]) - 20, a.Y(m[1]) + 8, 'midpoint', 26, 'end')
    s += T(a.X(p1[0]) + 10, a.Y(p1[1]) + 10, 'boundary', 26, 'start', GREEN)
    return svg(540, 400, 'Points s_i and s_j joined by a dashed segment; the green boundary passes through its midpoint at a right angle; the side of s_j is shaded', s)


def fig_regions4():
    def panel(x0, pts, kind, title):
        a = Ax(x0, 40, 300, 300, (-1.5, 1.5), (-1.5, 1.5))
        cols = [GOLD, SKY, MINT, PALE]
        s = ''
        if kind == 'square':
            quads = [(0, 0, 1.5, 1.5), (0, -1.5, 1.5, 0), (-1.5, 0, 0, 1.5), (-1.5, -1.5, 0, 0)]
            for c, (u0, v0, u1, v1) in zip(cols, quads):
                s += f'<rect x="{a.X(u0):.1f}" y="{a.Y(v1):.1f}" width="{a.X(u1) - a.X(u0):.1f}" height="{a.Y(v0) - a.Y(v1):.1f}" fill="{c}"/>'
        else:
            tri = [[(0, 0), (1.5, 1.5), (1.5, -1.5)], [(0, 0), (1.5, 1.5), (-1.5, 1.5)], [(0, 0), (-1.5, 1.5), (-1.5, -1.5)], [(0, 0), (-1.5, -1.5), (1.5, -1.5)]]
            for c, t in zip(cols, tri):
                s += path([a.P(*p) for p in t], c, 0, fill=c, close=True)
            s += line(*a.P(-1.5, -1.5), *a.P(1.5, 1.5), GREEN, 3) + line(*a.P(-1.5, 1.5), *a.P(1.5, -1.5), GREEN, 3)
        s += a.axes('ψ_1', 'ψ_2', [], [], ext=16)
        if kind == 'square':
            s += line(a.X(0), a.Y(1.5), a.X(0), a.Y(-1.5), GREEN, 3) + line(a.X(-1.5), a.Y(0), a.X(1.5), a.Y(0), GREEN, 3)
        for u, v, nm in pts:
            s += dot(*a.P(u, v), 12) + T(a.X(u) + (14 if u >= 0 else -14), a.Y(v) - 16, nm, 28, 'start' if u >= 0 else 'end', BLUE)
        s += T(x0 + 150, 400, title, 26)
        return s
    s = panel(50, [(1, 0, 's̄_1'), (0, 1, 's̄_2'), (-1, 0, 's̄_3'), (0, -1, 's̄_4')], 'diamond', 'points on the axes')
    s += panel(520, [(1, 1, 's̄_1'), (1, -1, 's̄_2'), (-1, 1, 's̄_3'), (-1, -1, 's̄_4')], 'square', 'points in the quadrants')
    return svg(920, 420, 'Decision regions of two four-point sets with equal priors: points on the axes give diagonal boundaries; points in the quadrants give the axes as boundaries', s)


def fig_three_level():
    a = Ax(40, 30, 820, 120, (-3.2, 3.2), (-1, 1))
    y = a.Y(0)
    s = ''
    for u0, u1, c in [(-3.2, -1.173, PALE), (-1.173, 1.173, GOLD), (1.173, 3.2, SKY)]:
        s += f'<rect x="{a.X(u0):.1f}" y="30" width="{a.X(u1) - a.X(u0):.1f}" height="120" fill="{c}"/>'
    s += line(a.X(-3.2), y, a.X(3.2) + 16, y, arrow=True)
    for u in (-1.173, 1.173):
        s += line(a.X(u), 30, a.X(u), 150, GREEN, 3) + T(a.X(u), 186, f'{u:+.3f}'.replace('+', '').replace('-', '−'), 26, 'middle', GREEN)
    for u in (-1, 1):
        s += line(a.X(u), 30, a.X(u), 150, GREY, 2, '6 6')
    for u, nm in [(-2, 's_1'), (0, 's_2'), (2, 's_3')]:
        s += dot(a.X(u), y, 12) + T(a.X(u), y - 22, nm, 28, 'middle', BLUE) + T(a.X(u), 216, str(u).replace('-', '−'), 26)
    return svg(900, 230, 'Three points at −2, 0, 2; MAP boundaries at ±1.173 (green) lie outside the midpoints ±1 (grey dashed): the likelier middle region grows', s)


def fig_three_msg():
    a = Ax(70, 40, 340, 340, (-1.6, 1.6), (-1.6, 1.6))
    s = path([a.P(0, 0), a.P(1.6, 1.6), a.P(1.6, -1.6)], GOLD, 0, fill=GOLD, close=True)
    s += path([a.P(0, 0), a.P(1.6, 1.6), a.P(-1.6, 1.6), a.P(-1.6, 0)], SKY, 0, fill=SKY, close=True)
    s += path([a.P(0, 0), a.P(1.6, -1.6), a.P(-1.6, -1.6), a.P(-1.6, 0)], MINT, 0, fill=MINT, close=True)
    s += a.axes('r_1', 'r_2', [(1, '√T')], [(1, '√T'), (-1, '−√T')], ext=16)
    s += line(*a.P(0, 0), *a.P(1.6, 1.6), GREEN, 3) + line(*a.P(0, 0), *a.P(1.6, -1.6), GREEN, 3) + line(*a.P(0, 0), *a.P(-1.6, 0), GREEN, 3)
    for u, v, nm, dx in [(1, 0, 's̄_1', 14), (0, 1, 's̄_2', 14), (0, -1, 's̄_3', 14)]:
        s += dot(*a.P(u, v), 12) + T(a.X(u) + dx, a.Y(v) - 16, nm, 28, 'start', BLUE)
    s += T(a.X(.72), a.Y(.2), 'R_1', 30) + T(a.X(-.9), a.Y(.9), 'R_2', 30) + T(a.X(-.9), a.Y(-.9), 'R_3', 30)
    return svg(500, 440, 'Three messages: s1 at (sqrtT, 0), s2 at (0, sqrtT), s3 at (0, −sqrtT); R1 is the wedge |r2| < r1; R2 is above both the line r2 = r1 and the r1 axis; R3 is its mirror image', s, top=-10)


def _clip(poly, a, b, c):
    """Keep the part of polygon poly where a*u + b*v >= c (one Sutherland-Hodgman pass)."""
    out = []
    for k in range(len(poly)):
        p, q = poly[k], poly[(k + 1) % len(poly)]
        fp, fq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if fp >= 0:
            out.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def fig_union():
    """Four points on the axes; s1 sent: the union of A12, A13, A14 and each event alone."""
    pts = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    box = [(-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5)]
    half = {2: (-1, 1, 0), 3: (-1, 0, 0), 4: (-1, -1, 0)}   # A_1j: closer to s_j than to s_1
    cols = {2: SKY, 3: PALE, 4: MINT}
    s = ''
    for k, (x0, y0, which, title) in enumerate([(30, 30, (2, 3, 4), 'A_{12} ∪ A_{13} ∪ A_{14}'), (300, 30, (2,), 'A_{12}'), (30, 330, (3,), 'A_{13}'), (300, 330, (4,), 'A_{14}')]):
        a = Ax(x0, y0, 220, 220, (-1.5, 1.5), (-1.5, 1.5))
        for j in which:
            poly = _clip(box, *half[j])
            s += path([a.P(u, v) for u, v in poly], cols[j], 0, fill=cols[j], close=True).replace('stroke-width="0"', 'stroke-width="0" opacity="0.75"')
        s += a.axes('', '', (), (), ext=10)
        for i, (u, v) in enumerate(pts, 1):
            s += dot(*a.P(u, v), 8, RED if i == 1 else BLUE) + T(a.X(u) + 10, a.Y(v) - 10, f's̄_{i}', 20, 'start', RED if i == 1 else BLUE)
        s += T(x0 + 110, y0 + 256, title, 24, 'middle', INK)
    return svg(540, 620, 'Four points on the axes with s1 sent: A12, A13 and A14 are the half-planes closer to s2, s3 and s4 than to s1; their union is everything outside R1, and they overlap', s)


def fig_square(dmark=True):
    a = Ax(70, 50, 320, 320, (-1.6, 1.6), (-1.6, 1.6))
    s = a.axes('ψ_1', 'ψ_2', [(1, 'd/2'), (-1, '−d/2')], [(1, 'd/2'), (-1, '−d/2')], size=26)
    for (u, v), nm in zip([(1, 1), (1, -1), (-1, 1), (-1, -1)], ['s̄_1', 's̄_2', 's̄_3', 's̄_4']):
        lx = a.X(u) + (16 if u > 0 else -16) if (u, v) != (1, -1) else a.X(u) - 16
        s += dot(*a.P(u, v), 13) + T(lx, a.Y(v) + (-16 if (u, v) != (1, -1) else 40), nm, 30, 'start' if u > 0 and (u, v) != (1, -1) else 'end', BLUE)
    if dmark:
        s += line(*a.P(-1, 1.32), *a.P(1, 1.32), RED, 2.5, arrow=True, both=True) + T(a.X(0) + 36, a.Y(1.32) - 10, 'd', 28, 'middle', RED)
        s += line(*a.P(1.45, 1), *a.P(1.45, -1), RED, 2.5, arrow=True, both=True) + T(a.X(1.45) + 12, a.Y(.15), 'd', 28, 'start', RED)
        s += line(*a.P(-.92, -.92), *a.P(.92, .92), RED, 2.5, arrow=True, both=True) + T(a.X(-.3), a.Y(.1), '√2 d', 28, 'end', RED)
    return svg(470, 440, 'Square constellation of side d centred at the origin: s1 (d/2, d/2), s2 (d/2, −d/2), s3 (−d/2, d/2), s4 (−d/2, −d/2); sides d, diagonal sqrt2 d', s, top=-10)


def fig_bounds():
    a = Ax(110, 30, 640, 380, (0, 3), (-3, 0.5))
    s = ''
    for v in range(-3, 1):
        s += line(a.X(0), a.Y(v), a.X(3), a.Y(v), PALE, 1.5) + T(a.X(0) - 12, a.Y(v) + 9, f'10^{v}' if v else '1', 26, 'end')
    for u in (0, 1, 2, 3):
        s += line(a.X(u), a.Y(-3), a.X(u), a.Y(.5), PALE, 1.5) + T(a.X(u), a.Y(-3) + 36, str(u), 26)
    s += f'<rect x="{a.x0}" y="{a.y0}" width="{a.w}" height="{a.h}" fill="none" stroke="{GREY}" stroke-width="2"/>'
    s += T(a.X(1.5), a.Y(-3) + 74, 'd/√(2N_0)', 30)
    s += T(a.x0 - 84, a.Y(-1.25), 'P_e', 30, 'middle')
    xs = [0.02 * k for k in range(1, 151)]
    curves = [(lambda x: 2 * Qf(x) + Qf(sqrt(2) * x), BLUE, None, 'general union bound'),
              (lambda x: 2 * Qf(x), RED, None, 'intelligent = nearest neighbour'),
              (lambda x: 2 * Qf(x) - Qf(x) ** 2, GREEN, '10 7', 'exact')]
    for f, c, dash, _ in curves:
        s += a.curve(lambda x, f=f: max(-3, min(.5, log10(f(x)))), 0.02, 3, 200, c, 4, dash)
    lx = a.X(1.2)
    for k, (_, c, dash, name) in enumerate(curves):
        y = a.Y(.2) + k * 36
        s += line(lx, y, lx + 50, y, c, 4, dash) + T(lx + 62, y + 9, name, 24, 'start')
    return svg(820, 500, 'Error probability on a log scale against d over sqrt(2 N0) from 0 to 3: the general union bound (blue) exceeds 1 at small d; the intelligent bound (red) and the exact value (green dashed) merge as d grows', s)


def build():
    out = []
    A = out.append
    # ===== Section 8 =====
    A(opener(8, S8, ['Regions of the signal space', 'Binary threshold', 'Perpendicular bisectors', 'Unequal priors'],
             'Graphical interpretation of decision regions.'))
    A(slide(S8, 'Decision regions', f'''
  {ul(['The signal space is split into $M$ disjoint <span class="term">decision regions</span> $R_1,R_2,\\dots,R_M$ (a point on a boundary, which has probability zero, is given to any one of its regions).',
       'If $\\bar r\\in R_i$, the receiver decides that $s_i$ was sent.',
       '<span class="term">Aim:</span> choose the regions so that $P_e$ is as small as possible. The MAP rule already does this.'], 38)}
  <div class="f" style="margin-top:20px">{lead('MAP region of $s_i$: every point whose MAP metric is smallest for $s_i$,', 'font-size:36px')}
   {M(r"R_i=\Big\{\bar r:\ \lVert\bar r-\bar s_i\rVert^2-N_0\ln P(s_i)\le\lVert\bar r-\bar s_j\rVert^2-N_0\ln P(s_j)\ \ \forall j\neq i\Big\}", 40, 'result', 'margin-top:12px;display:inline-block')}</div>
  <div class="f" style="margin-top:18px">{lead('Equal priors: the $\\ln P$ terms cancel, and $R_i$ is the set of points closer to $\\bar s_i$ than to any other $\\bar s_j$.', 'font-size:36px')}</div>''',
            note='Decision regions; MAP region with the prior terms, and the equal-prior (minimum-distance) form.'))
    A(slide(S8, 'Binary transmission: the threshold', f'''
  <div style="display:grid;grid-template-columns:900px 1fr;gap:30px;align-items:start">
   <div>{fig_binary()}
    {ann('for $\\bar r$ between the points, $d_0+d_1=d$; $\\mu$ is measured from $s_1$ toward $s_0$, with $\\lambda^*=d/2-\\mu$; extreme priors can put $\\lambda^*$ outside the two points')}</div>
   <div>
    {step(1, r"d_1^2-d_0^2\ \underset{s_0}{\overset{s_1}{\lessgtr}}\ N_0\ln\frac{P(s_1)}{P(s_0)}", 'MAP: decide $s_1$ when its metric is smaller', 34, 0)}
    {step(2, r"d_1=\mu,\ d_0=d-\mu:\ \ d_1^2-d_0^2=2d\mu-d^2", '$\\mu^2-(d-\\mu)^2$, expanded', 32)}
   </div>
  </div>
  <div class="f" style="margin-top:6px">{step(3, r"\R{\mu^*=\frac d2+\frac{N_0}{2d}\ln\frac{P(s_1)}{P(s_0)}}:\quad \mu^*\begin{cases}=d/2,&P(s_0)=P(s_1)\\ >d/2,&P(s_1)>P(s_0)\\ <d/2,&P(s_1)<P(s_0)\end{cases}", 'solve $2d\\mu-d^2=N_0\\ln(P(s_1)/P(s_0))$ for $\\mu$; then $R_1=\\{r>\\lambda^*\\}$, $\\lambda^*=d/2-\\mu^*$', 36, 0)}</div>''',
            note='Binary MAP threshold, derived.'))
    A(slide(S8, 'Equal priors: perpendicular bisectors', f'''
  <div style="display:grid;grid-template-columns:1fr 540px;gap:40px;align-items:center">
   <div>
    {step(1, r"\lVert\bar r-\bar s_i\rVert^2=\lVert\bar r-\bar s_j\rVert^2", 'boundary between $R_i$ and $R_j$: equal distances', 38, 0)}
    {step(2, r"-2\bar r\cdot\bar s_i+E_i=-2\bar r\cdot\bar s_j+E_j\ \Rightarrow\ \R{\bar r\cdot(\bar s_j-\bar s_i)=\tfrac12(E_j-E_i)}", 'expand both sides; $\\lVert\\bar r\\rVert^2$ cancels: a straight line (a hyperplane in $N$ dimensions); for $M>2$ only the part where no third point is closer is a boundary', 36)}
    {step(3, r"\bar r=\tfrac12(\bar s_i+\bar s_j):\ \ \tfrac12(\bar s_i+\bar s_j)\cdot(\bar s_j-\bar s_i)=\tfrac12(E_j-E_i)\ \checkmark", 'the midpoint lies on it; the line is normal to $\\bar s_j-\\bar s_i$', 36)}
   </div>
   <div class="f">{fig_bisector()}</div>
  </div>''', note='Decision boundaries are perpendicular bisectors (stated without proof in both sources); derived.'))
    A(slide(S8, 'Regions of four-point sets', f'''
  <div style="display:grid;grid-template-columns:920px 1fr;gap:40px;align-items:center">
   <div>{fig_regions4()}</div>
   <div>{ul(['Boundaries are perpendicular to the line joining two signal points.',
          'With equal priors they lie exactly halfway between the points.',
          'With unequal priors each boundary moves toward the <b>less</b> probable of its two points.'], 34)}
    {ann('regions are drawn here for equal priors; a boundary moves when the priors of its two points differ', 'margin-top:10px')}</div>
  </div>''', note='Optimum decision regions of two four-point constellations; remarks.'))
    A(example(S8, 'Binary decisions with numbers', 'Example · equal priors', 'EXAMPLE',
              'Binary set with $d=2$ ($s_0=-1$, $s_1=+1$) and $P(s_0)=P(s_1)=0.5$. Decide for <b>(A)</b> $r=0.4$ and <b>(B)</b> $r=-0.6$.',
              [('a', 'Find the threshold.'), ('b', 'Decide in cases A and B.')], 'ab', 'SOLUTION',
              step(1, r"\ln\tfrac{0.5}{0.5}=0\ \Rightarrow\ \mu^*=\tfrac d2=1", 'the threshold is the midpoint 0', 40, 0)
              + step(2, r"\text{A: } d_1^2-d_0^2=0.6^2-1.4^2=-1.6<0\ \Rightarrow\ \R{s_1}", '$d_1=|0.4-1|$, $d_0=|0.4+1|$', 40)
              + step(3, r"\text{B: } d_1^2-d_0^2=1.6^2-0.4^2=2.4>0\ \Rightarrow\ \R{s_0}", '$r=-0.6$ is closer to $s_0$', 40),
              'Numeric example with equal priors.'))
    A(example(S8, 'Binary decisions with unequal priors', 'Example · unequal priors', 'EXAMPLE',
              'Same set ($d=2$), now with $N_0=5$, $P(s_0)=0.6$, $P(s_1)=0.4$. Decide for <b>(A)</b> $r=0.4$ and <b>(B)</b> $r=-0.6$.',
              [('a', 'Find the threshold.'), ('b', 'Decide in cases A and B.')], 'ab', 'SOLUTION',
              step(1, r"c=N_0\ln\tfrac{0.4}{0.6}=-2.03,\quad \mu^*=1+\tfrac54\ln\tfrac{0.4}{0.6}=0.49", '$R_1$ shrinks: $\\lambda^*=1-0.49=0.51$, so $R_1=\\{r>0.51\\}$', 40, 0)
              + step(2, r"\text{A: } -1.6>-2.03\ \Rightarrow\ \R{s_0}", '$r=0.4<\\lambda^*=0.51$', 40)
              + step(3, r"\text{B: } 2.4>-2.03\ \Rightarrow\ \R{s_0}", 'decide $s_1$ only if $d_1^2-d_0^2<c$', 40),
              'Numeric example with unequal priors: case A changes its decision.', panel_w=560))
    A(example(S8, 'Three levels, unequal priors', 'Extra example', 'EXTRA EXAMPLE',
              'Points $-2$, $0$, $2$ on one axis with priors $0.25$, $0.5$, $0.25$ and $N_0=1$.',
              [('a', 'Find the MAP boundaries.'), ('b', 'Compare with equal priors.')], 'ab', 'SOLUTION',
              step(1, r"(r+2)^2-\ln0.25=r^2-\ln0.5\ \Rightarrow\ 4r+4=\ln0.5", 'boundary between −2 and 0: equal MAP metrics', 38, 0)
              + step(2, r"r=\frac{-0.693-4}{4}=\R{-1.173},\ \ \text{and } \R{+1.173}\text{ by symmetry}", 'solve for $r$', 34)
              + step(3, r"\mu^*=\tfrac d2+\tfrac{N_0}{2d}\ln\tfrac{0.5}{0.25}=1+\tfrac14\ln2=1.173\ \checkmark", 'binary formula from 0, with $d=2$; equal priors give $\\pm1$', 38),
              'Extra example, added.', extra_panel=f'<div style="margin-top:16px">{fig_three_level().replace('width="900" height="230"', 'width="560" height="143"')}</div>', panel_w=600))
    A(summary(S8, 'Decision regions',
              [('MAP region', r"R_i=\{\bar r:\ D^2_i-N_0\ln P(s_i)\le D^2_j-N_0\ln P(s_j)\ \forall j\neq i\}"),
               ('Binary threshold', r"\lambda^*=\tfrac d2-\mu^*,\ \ \mu^*=\tfrac d2+\tfrac{N_0}{2d}\ln\tfrac{P(s_1)}{P(s_0)}"),
               ('Equal priors', r"\bar r\cdot(\bar s_j-\bar s_i)=\tfrac12(E_j-E_i)"),
               ('Unequal priors', r"\text{each boundary moves toward the less likely point}")],
              'drop the priors from a MAP region; that region is then the ML (minimum-distance) region.',
              'Summary of section 8.'))

    # ===== Section 9 =====
    A(opener(9, S9, ['Correct-decision probability', 'Binary error probability', 'General expression', 'Three messages'],
             'Probability of error from the decision regions.'))
    A(slide(S9, 'Correct decisions and errors', f'''
  {ul(['Suppose $s_i$ is sent and $\\bar r$ is received. The decision is correct when $\\bar r\\in R_i$:'], 38)}
  {M(r"P(C\mid s_i)=P(\bar r\in R_i\mid s_i\ \text{sent})", 44, style='margin:0 0 18px 50px')}
  <div class="f">{ul(['Average over the transmitted symbols (total probability):'], 38)}
   {M(r"P(C)=\sum_{i=1}^M P(\bar r\in R_i\mid s_i\ \text{sent})\,P(s_i)", 44, style='margin:0 0 18px 50px')}</div>
  <div class="f">{M(r"P_e=1-P(C)=1-\sum_{i=1}^M P(\bar r\in R_i\mid s_i\ \text{sent})\,P(s_i)", 46, 'result', 'display:inline-block')}</div>''',
            note='Probability of a correct decision and average probability of error.'))
    A(slide(S9, 'Binary case: correct decisions', f'''
  <div style="display:grid;grid-template-columns:900px 1fr;gap:30px;align-items:start">
   <div>{fig_binary()}</div>
   <div>{lead('$s_1=+d/2$, $s_0=-d/2$, threshold $\\lambda^*=d/2-\\mu$. Noise $n\\sim\\mathcal N(0,N_0/2)$.', 'font-size:32px')}
    {tbox('Reminder', lead('$Y\\sim\\mathcal N(m,\\sigma^2)$: $P(Y>y)=Q\\big(\\frac{y-m}{\\sigma}\\big)$, $Q(-x)=1-Q(x)$.', 'font-size:28px'), style='margin-top:14px')}</div>
  </div>
  <div>
   {step(1, r"P(C\mid s_1)=P\Big(\tfrac d2+n>\lambda^*\Big)=P(n>-\mu)=\R{1-Q\Big(\frac{\mu}{\sqrt{N_0/2}}\Big)}", '$r=d/2+n$; correct when $r$ lies in $R_1$', 32, 0)}
   {step(2, r"P(C\mid s_0)=P\Big(-\tfrac d2+n<\lambda^*\Big)=P(n<d-\mu)=\R{1-Q\Big(\frac{d-\mu}{\sqrt{N_0/2}}\Big)}", '$r=-d/2+n$; correct when $r$ lies in $R_0$', 32)}
  </div>''', note='Binary case: conditional probabilities of a correct decision.'))
    A(slide(S9, 'Binary case: error probability', f'''
  {step(3, r"P(C)=P(s_0)\Big[1-Q\Big(\tfrac{d-\mu}{\sqrt{N_0/2}}\Big)\Big]+P(s_1)\Big[1-Q\Big(\tfrac{\mu}{\sqrt{N_0/2}}\Big)\Big]", 'average the two conditional probabilities', 40, 0)}
  {step(4, r"\R{P_e=1-P(C)=P(s_0)\,Q\Big(\frac{d-\mu}{\sqrt{N_0/2}}\Big)+P(s_1)\,Q\Big(\frac{\mu}{\sqrt{N_0/2}}\Big)}", '$P(s_0)+P(s_1)=1$', 42)}
  {step(5, r"P(s_0)=P(s_1)=\tfrac12,\ \mu=\tfrac d2:\ \ P_e=Q\Big(\frac{d/2}{\sqrt{N_0/2}}\Big)=\R{Q\Big(\sqrt{\frac{d^2}{2N_0}}\Big)}", 'equal priors: the two terms are equal', 42)}''',
            note='Binary error probability with any priors, and with equal priors.'))
    A(slide(S9, 'What the error probability depends on', f'''
  <div style="display:grid;grid-template-columns:1.3fr 1fr;gap:90px;align-items:start">
   <div>
    {lead('Antipodal signals, equal priors: $\\lVert\\bar s_0\\rVert^2=\\lVert\\bar s_1\\rVert^2=E_b$, so $d=2\\sqrt{E_b}$.', 'font-size:36px')}
    {M(r"P_e=Q\Big(\frac{d/2}{\sqrt{N_0/2}}\Big)=Q\Big(\frac{\sqrt{E_b}}{\sqrt{N_0/2}}\Big)=\R{Q\Big(\sqrt{\frac{2E_b}{N_0}}\Big)}", 34, 'result', 'margin-top:16px;display:inline-block')}
   </div>
   <div class="f">{ul(['With the optimum receiver, $P_e$ does <b>not</b> depend on the waveform shapes.',
       'For a given $N_0$ and given priors, $P_e$ depends only on the <b>geometry</b> of the points in signal space.',
       'Here it depends on the waveforms only through their distance, that is, their energies.'], 36)}</div>
  </div>''', note='Energy per bit form; dependence on geometry only.'))
    A(slide(S9, 'General expression for the error probability', f'''
  {step(1, r"P(\bar r\in R_i\mid s_i\ \text{sent})=\underbrace{\int_{R_i}}_{\B{N\text{-dimensional}}}\underbrace{f_{\bar r}(\bar r\mid s_i)}_{\B{\text{likelihood}}}\,d\bar r", 'probability of a region = integral of the conditional density over it', 42, 0)}
  {step(2, r"\R{P_e=1-\frac1M\sum_{i=1}^M\int_{R_i}f_{\bar r}(\bar r\mid s_i)\,d\bar r}", 'equally likely symbols: $P(s_i)=1/M$', 44)}
  <div class="f" style="margin-top:24px">{tbox('Difficulty', lead('Each term is an $N$-dimensional integral over a region whose edges are generally not aligned with the axes. Closed forms are rare, so section 10 bounds $P_e$ instead.', 'font-size:34px'))}</div>''',
            note='General Pe in terms of likelihood functions.'))
    A(slide(S9, 'Three messages', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;align-items:start">
   <div>{lead('Three equally likely messages over AWGN with PSD $N_0/2$, on $0\\le t\\le T$:', 'font-size:36px')}
    {M(r"\begin{aligned}s_1(t)&=1\\ s_2(t)&=\begin{cases}1,&0\le t<T/2\\-1,&T/2\le t\le T\end{cases}\\ s_3(t)&=-s_2(t)\end{aligned}", 40, style='margin:12px 0 0 30px')}</div>
   <div>{ul(['(1) Dimension of the signal space?', '(2) A basis, found without Gram–Schmidt.', '(3) The signal constellation.',
          '(4) The optimal decision regions.', '(5) Which message is most vulnerable to errors?'], 36)}</div>
  </div>''', st='Problem', cls='tint', note='Textbook-type problem, restated.'))
    A(slide(S9, 'Three messages · basis and regions', f'''
  <div style="display:grid;grid-template-columns:1fr 500px;gap:30px;align-items:start">
   <div>
    {step(1, r"\int_0^T s_1(t)s_2(t)\,dt=\tfrac T2-\tfrac T2=0,\ \ s_3(t)=-s_2(t)\ \Rightarrow\ \R{N=2}", '$s_1\\perp s_2$; $s_3$ adds no direction', 36, 0)}
    {step(2, r"\begin{aligned}&\psi_1(t)=\tfrac{s_1(t)}{\sqrt T},\ \psi_2(t)=\tfrac{s_2(t)}{\sqrt T};\\&\bar s_1=(\sqrt T,0),\ \bar s_2=(0,\sqrt T),\ \bar s_3=(0,-\sqrt T)\end{aligned}", 'both have energy $T$; normalize', 34)}
    {step(3, r"\bar r\cdot\bar s_1=\sqrt T\,r_1,\quad \bar r\cdot\bar s_2=\sqrt T\,r_2,\quad \bar r\cdot\bar s_3=-\sqrt T\,r_2", 'equal priors and energies: largest correlation', 34)}
    {step(4, r"R_1:\ r_1>|r_2|;\quad R_2:\ r_2>r_1,\ r_2>0;\quad R_3:\ -r_2>r_1,\ r_2<0", 'compare the three correlations pairwise', 34)}
   </div>
   <div class="f">{fig_three_msg()}</div>
  </div>''', st='Solution (1/3)', cls='tint', note='Three messages: dimension, basis, constellation and decision regions.'))
    A(slide(S9, 'Three messages · error probability of $s_1$', f'''
  {step(5, r"\bar r=(\sqrt T+n_1,\ n_2):\quad \text{correct}\iff \underbrace{n_1-n_2}_{\B{x}}>-\sqrt T\ \text{and}\ \underbrace{n_1+n_2}_{\B{y}}>-\sqrt T", '$R_1$: $r_1>r_2$ and $r_1>-r_2$', 38, 0)}
  {step(6, r"\mathrm{Var}(x)=\mathrm{Var}(y)=N_0,\quad \mathrm{Cov}(x,y)=\mathrm{Var}(n_1)-\mathrm{Var}(n_2)=0", '$x$ and $y$ are jointly Gaussian and uncorrelated: independent', 38)}
  {step(7, r"P(C\mid s_1)=\Big[1-Q\Big(\sqrt{\tfrac{T}{N_0}}\Big)\Big]^2\ \Rightarrow\ \R{P(e\mid s_1)=2Q\Big(\sqrt{\tfrac{T}{N_0}}\Big)-Q^2\Big(\sqrt{\tfrac{T}{N_0}}\Big)}", '$P(x>-\\sqrt T)=1-Q(\\sqrt T/\\sqrt{N_0})$; multiply the two', 38)}''',
            st='Solution (2/3)', cls='tint', note='Three messages: exact error probability of s1. The sum 2Q(√(T/N0)) counts the overlap of the two error events twice, so it is only an upper bound.'))
    A(slide(S9, 'Three messages · the most vulnerable message', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:44px">
   <div>
    {step(8, r"\text{error}\mid s_2:\ \{n_2<-\sqrt T\}\cup\{n_1-n_2>\sqrt T\}", '$r_2<0$ or $r_1>r_2$', 34, 0)}
    {step(9, r"P(e\mid s_2)\le Q\Big(\sqrt{\tfrac{2T}{N_0}}\Big)+Q\Big(\sqrt{\tfrac{T}{N_0}}\Big)", '$\\mathrm{Var}(n_2)=N_0/2$, $\\mathrm{Var}(n_1-n_2)=N_0$; the events overlap, so the sum is an upper bound', 34)}
    {step(10, r"P(e\mid s_3)=P(e\mid s_2)", 'mirror symmetry about the $r_1$ axis', 34)}
   </div>
   <div class="f">
    {step(11, r"\begin{aligned}R_2&\supset\text{a }90^\circ\text{ wedge about }\bar s_2\\ R_1&=\text{a }90^\circ\text{ wedge about }\bar s_1\end{aligned}", 'both points are $\\sqrt T$ from the apex; the noise looks the same in every direction', 32, 0)}
    {step(12, r"\R{P(e\mid s_1)>P(e\mid s_2)=P(e\mid s_3)}", '$s_1$ is the most vulnerable message, at every SNR', 34)}
    {step(13, r"\tfrac{T}{N_0}=4:\ \ 0.0450\ \text{vs}\ 0.0237\ (\le 0.0251)", 'check: $s_1$ exact; $s_2$ by numerical integration, with its bound', 32)}
   </div>
  </div>''', st='Solution (3/3)', cls='tint', note='Three messages: s2 and s3, and the comparison. Numbers: Q(2) = 0.02275. The exact P(e|s2) = 0.02366 is Q(b) + ∫₀^∞ φ(z − b) Q(z) dz with b = √(2T/N0) and φ the standard normal density, evaluated numerically.'))
    A(example(S9, 'MAP threshold against the midpoint', 'Extra example', 'EXTRA EXAMPLE',
              'Binary set $s_{0,1}=\\mp1$ ($d=2$), $N_0=1$, $P(s_0)=0.7$, $P(s_1)=0.3$.',
              [('a', 'Find $\\mu^*$ and $P_e$ of the MAP receiver.'), ('b', 'Find $P_e$ with the midpoint threshold.'), ('c', 'Compare.')], 'abc', 'SOLUTION',
              step(1, r"\mu^*=1+\tfrac14\ln\tfrac37=0.788,\qquad \sqrt{N_0/2}=0.707", 'binary threshold formula', 38, 0)
              + step(2, r"P_e=0.7\,Q(1.714)+0.3\,Q(1.115)=\R{0.0700}", 'general binary result: $(d-\\mu^*)/\\sigma=1.212/0.707$, $\\mu^*/\\sigma=0.788/0.707$', 38)
              + step(3, r"\mu=1:\ \ P_e=Q(\sqrt2)=\R{0.0786}>0.0700\ \checkmark", 'the midpoint ignores the priors and does worse, as MAP optimality says', 38),
              'Extra example, added.'))
    A(example(S9, 'Energy needed for a target error rate', 'Extra example', 'EXTRA EXAMPLE',
              'Antipodal binary signalling, equal priors, optimum receiver.',
              [('a', 'Find $E_b/N_0$ for $P_e=10^{-5}$.'), ('b', 'Express it in dB.')], 'ab', 'SOLUTION',
              step(1, r"Q(x)=10^{-5}\ \Rightarrow\ x=4.2649", 'invert $Q$ (table or software)', 42, 0)
              + step(2, r"\sqrt{2E_b/N_0}=4.2649\ \Rightarrow\ E_b/N_0=\tfrac{4.2649^2}{2}=\R{9.09}", '$P_e=Q(\\sqrt{2E_b/N_0})$', 40)
              + step(3, r"10\log_{10}9.09=\R{9.6\ \text{dB}}", 'decibels', 42),
              'Extra example, added.', panel_w=560))
    A(summary(S9, 'Error probability from decision regions',
              [('Average', r"P_e=1-\textstyle\sum_i P(\bar r\in R_i\mid s_i)P(s_i)"),
               ('Binary', r"P_e=P(s_0)Q\big(\tfrac{d-\mu}{\sqrt{N_0/2}}\big)+P(s_1)Q\big(\tfrac{\mu}{\sqrt{N_0/2}}\big)"),
               ('Equal priors', r"P_e=Q\big(\sqrt{d^2/2N_0}\big)"),
               ('Antipodal', r"P_e=Q\big(\sqrt{2E_b/N_0}\big)")],
              'add the probabilities of two error events that can happen together; the sum is then an upper bound, not the error probability.',
              'Summary of section 9.'))

    # ===== Section 10 =====
    A(opener(10, S10, ['Union of error events', 'Pairwise error probability', 'Intelligent union bound', 'Nearest neighbours'],
             'Union bound and its variants; Example 6.'))
    A(slide(S10, 'Error events and the union inequality', f'''
  <div style="display:grid;grid-template-columns:1fr 540px;gap:30px;align-items:start">
   <div>
    {lead('Multi-dimensional integrals are hard, so we bound $P_e$ instead. When $s_k$ is sent, let $A_{kj}$ be the event that $\\bar r$ is closer to $\\bar s_j$ than to $\\bar s_k$.', 'font-size:34px')}
    {step(1, r"P(\text{error}\mid s_k)=P(\bar r\notin R_k\mid s_k)=P\Big(\bigcup_{j\neq k}A_{kj}\Big)", 'an error means at least one other point is closer (equal priors)', 36)}
    {step(2, r"P(A\cup B)=P(A)+P(B)-P(A\cap B)\le P(A)+P(B)", 'probabilities are non-negative; repeat for more events', 36)}
    {step(3, r"\R{P(\text{error}\mid s_k)\le\sum_{j\neq k}P(A_{kj})}", 'union bound: overlaps are counted more than once', 38)}
   </div>
   <div class="f">{fig_union()}</div>
  </div>''', note='Union of error events and the union inequality, derived for two events; the figure shows the four-point case.'))
    A(slide(S10, 'Pairwise error probability', f'''
  {lead('$P(s_k\\to s_j)=P(A_{kj})$: the error probability of a binary system that uses only $s_k$ and $s_j$, equally likely.', 'font-size:36px')}
  {step(1, r"\bar u=\frac{\bar s_j-\bar s_k}{d_{kj}},\qquad n_u=\bar n\cdot\bar u\sim\mathcal N\big(0,\tfrac{N_0}{2}\big)", 'project the noise on the line from $\\bar s_k$ to $\\bar s_j$; $\\mathrm{Var}=(N_0/2)\\sum_i u_i^2=N_0/2$', 40)}
  {step(2, r"A_{kj}\iff n_u>\frac{d_{kj}}{2}", '$\\bar r$ crosses the perpendicular bisector, $d_{kj}/2$ from $\\bar s_k$', 40)}
  {step(3, r"\R{P(s_k\to s_j)=Q\Big(\frac{d_{kj}/2}{\sqrt{N_0/2}}\Big)=Q\Big(\sqrt{\frac{d_{kj}^2}{2N_0}}\Big)},\quad d_{kj}=\lVert\bar s_k-\bar s_j\rVert", 'the binary result of section 9', 40)}''',
            note='Pairwise error probability, derived by projecting the noise.'))
    A(slide(S10, 'Union bound', f'''
  {step(1, r"P(\text{error}\mid s_k)\le\sum_{j\neq k}Q\Big(\sqrt{\frac{d_{kj}^2}{2N_0}}\Big)", 'union inequality + pairwise probabilities', 40, 0)}
  {step(2, r"\R{P_e=\frac1M\sum_{k=1}^M P(\text{error}\mid s_k)\le\frac1M\sum_{k=1}^M\sum_{j\neq k}Q\Big(\sqrt{\frac{d_{kj}^2}{2N_0}}\Big)}", 'equally likely symbols: the general union bound in AWGN', 40)}
  {step(3, r"d_{\min}=\min_{k\neq j}d_{kj},\ \ Q\text{ decreasing}\ \Rightarrow\ \R{P_e\le(M-1)\,Q\Big(\sqrt{\frac{d_{\min}^2}{2N_0}}\Big)}", 'each of the $M-1$ terms is at most the $d_{\\min}$ term; then average', 40)}''',
            note='Union bound, its general form and its d_min form.'))
    A(slide(S10, 'Intelligent union bound and nearest neighbours', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px">
   <div>{sub('Intelligent union bound')}
    {lead('Only the neighbours $N_{\\mathrm{ML}}(k)$ whose bisectors form the edges of $R_k$ matter: leaving $R_k$ means crossing one of those edges.', 'font-size:32px')}
    {M(r"P(\text{error}\mid s_k)\le\sum_{j\in N_{\mathrm{ML}}(k)}Q\Big(\sqrt{\frac{d_{kj}^2}{2N_0}}\Big)", 38, 'result', 'margin-top:14px')}
   </div>
   <div class="f">{sub('Nearest-neighbour approximation')}
    {lead('Keep only the $N_{d_{\\min}}(k)$ neighbours at distance $d_{\\min}$; their terms dominate at high SNR.', 'font-size:32px')}
    {M(r"\begin{aligned}P_e&\approx\bar N_{d_{\min}}\,Q\Big(\sqrt{\frac{d_{\min}^2}{2N_0}}\Big)\\ \bar N_{d_{\min}}&=\frac1M\sum_{k=1}^M N_{d_{\min}}(k)\end{aligned}", 36, 'result', 'margin-top:14px')}
    {ann('$\\bar N$ is the average number of nearest neighbours per point')}
   </div>
  </div>''', note='Variants of the union bound.'))
    A(slide(S10, 'Example 6 · four points on a square', f'''
  <div style="display:grid;grid-template-columns:470px 1fr;gap:60px;align-items:center">
   <div>{fig_square()}</div>
   <div>{lead('Four equally likely points at the corners of a square of side $d$ centred at the origin. Bound the symbol error probability with', 'font-size:38px')}
    {ul(['(1) the general union bound (an upper bound),', '(2) the intelligent union bound (an upper bound),', '(3) the nearest-neighbour approximation (an estimate).'], 38)}</div>
  </div>''', st='Problem', cls='tint', note='Example 6.'))
    A(slide(S10, 'Example 6 · general union bound', f'''
  <div style="display:grid;grid-template-columns:1fr 470px;gap:40px;align-items:start">
   <div>
    {step(1, r"d_{12}=d_{13}=d,\qquad d_{14}=\sqrt2\,d", 'two sides and one diagonal from $\\bar s_1$', 40, 0)}
    {step(2, r"P(\text{error}\mid s_1)\le 2Q\Big(\sqrt{\frac{d^2}{2N_0}}\Big)+Q\Big(\sqrt{\frac{2d^2}{2N_0}}\Big)", 'one $Q$ term per other point', 40)}
    {step(3, r"\R{P_e\le 2Q\Big(\sqrt{\frac{d^2}{2N_0}}\Big)+Q\Big(\sqrt{\frac{d^2}{N_0}}\Big)}", 'by symmetry every point gives the same bound', 40)}
   </div>
   <div>{fig_square(False)}</div>
  </div>''', st='Solution (1/2)', cls='tint', note='Example 6: general union bound.'))
    A(slide(S10, 'Example 6 · tighter bounds', f'''
  <div style="display:grid;grid-template-columns:1fr 820px;gap:20px;align-items:start">
   <div>
    {step(4, r"N_{\mathrm{ML}}(s_1)=\{s_2,s_3\}\ \Rightarrow\ \R{P_e\le 2Q\Big(\sqrt{\tfrac{d^2}{2N_0}}\Big)}", '$R_1$ is a quadrant; its edges are the bisectors with $s_2$ and $s_3$', 34, 0)}
    {step(5, r"\bar N_{d_{\min}}=2\ \Rightarrow\ P_e\approx2Q\Big(\sqrt{\tfrac{d^2}{2N_0}}\Big)", '$d_{\\min}=d$; two nearest neighbours per point', 34)}
    {step(6, r"P_e=2Q(x)-Q^2(x),\ \ x=\tfrac{d}{\sqrt{2N_0}}", 'exact: $1-(1-Q(x))^2$, the two coordinates are independent', 34)}
   </div>
   <div class="f">{fig_bounds()}</div>
  </div>
  {ann('as $d$ grows all three agree; for small $d$ the general union bound exceeds 1 and is of no use', 'margin-top:6px')}''',
            st='Solution (2/2)', cls='tint', note='Example 6: intelligent union bound, nearest-neighbour approximation, and the exact value for comparison.'))
    A(example(S10, 'Union bound for 8-PSK', 'Extra example', 'EXTRA EXAMPLE',
              '8-PSK with symbol energy $E_s$ (radius $\\sqrt{E_s}$), equally likely symbols, $E_s/N_0=10$.',
              [('a', 'Find the distances from $\\bar s_0$.'), ('b', 'Evaluate the union bound.'), ('c', 'Evaluate the nearest-neighbour approximation.')], 'abc', 'SOLUTION',
              step(1, r"d_{0k}=2\sqrt{E_s}\sin\tfrac{k\pi}{8},\quad \frac{d_{0k}^2}{2N_0}=20\sin^2\tfrac{k\pi}{8}", 'chord of a circle; $k=1,\\dots,7$', 38, 0)
              + step(2, r"\begin{aligned}P_e&\le 2\big[Q(1.7114)+Q(3.1623)+Q(4.1317)\big]\\&\quad+Q(4.4721)=\R{0.0886}\end{aligned}", 'pairs $k$ and $8-k$ are equal; symmetry: every point gives the same sum', 34)
              + step(3, r"P_e\approx 2Q(1.7114)=\R{0.0870}", '$d_{\\min}$ at $k=1$ and $k=7$: two neighbours; the other terms add only 0.0016', 38),
              'Extra example, added. Q(1.7114) = 0.0435, Q(3.1623) = 7.8e-4, Q(4.1317) = 1.8e-5, Q(4.4721) = 3.9e-6.'))
    A(example(S10, 'Union bound against the exact value', 'Extra example', 'EXTRA EXAMPLE',
              'Three-message set of section 9, message $s_1$, with $a=\\sqrt{T/N_0}$.',
              [('a', 'Compare the union bound $2Q(a)$ with the exact $2Q(a)-Q^2(a)$.'), ('b', 'Check two SNRs.')], 'ab', 'SOLUTION',
              step(1, r"2Q(a)-\big[2Q(a)-Q^2(a)\big]=Q^2(a)", 'the overlap $P(A_{12}\\cap A_{13})$ counted twice', 40, 0)
              + step(2, r"a=2:\ \ 0.0455\ \text{vs}\ 0.0450", 'high SNR: the overlap is negligible', 40)
              + step(3, r"a=0.5:\ \ 0.617\ \text{vs}\ 0.522", 'low SNR: the bound is loose', 40),
              'Extra example, added. Q(2) = 0.02275, Q(0.5) = 0.3085.'))
    A(summary(S10, 'Union bound',
              [('Pairwise', r"P(s_k\to s_j)=Q\big(\sqrt{d_{kj}^2/2N_0}\big)"),
               ('Union bound', r"P_e\le\tfrac1M\textstyle\sum_k\sum_{j\ne k}Q\big(\sqrt{d_{kj}^2/2N_0}\big)\le(M-1)Q\big(\sqrt{d_{\min}^2/2N_0}\big)"),
               ('Intelligent', r"P(e\mid s_k)\le\textstyle\sum_{j\in N_{\mathrm{ML}}(k)}Q\big(\sqrt{d_{kj}^2/2N_0}\big)"),
               ('Nearest neighbour', r"P_e\approx\bar N_{d_{\min}}Q\big(\sqrt{d_{\min}^2/2N_0}\big)")],
              'read the union bound as the error probability; it is only an upper bound, and at low SNR it can even exceed 1.',
              'Summary of section 10.'))
    A(summary('Chapter summary', 'Chapter 9A',
              [('Signal vector', r"s_{ik}=\int_0^T s_i(t)\psi_k(t)\,dt,\ \ E_i=\lVert\bar s_i\rVert^2"),
               ('Vector channel', r"\bar r=\bar s_i+\bar n,\ \ n_k\sim\mathcal N(0,N_0/2)"),
               ('MAP receiver', r"\hat s=\arg\max\{\bar r\cdot\bar s_i+\tfrac{N_0}{2}\ln P(s_i)-\tfrac{E_i}{2}\}"),
               ('Performance', r"P_e\approx\bar N_{d_{\min}}Q\big(\sqrt{d_{\min}^2/2N_0}\big)\ \ \text{(equal priors, high SNR)}")],
              'treat $P_e$ as a property of the waveforms; with the optimum receiver, for a given $N_0$ and given priors, it depends only on the geometry of the constellation.',
              'Chapter summary. Deck 9B applies these results to BPSK, BFSK, BASK, M-PSK, M-FSK, M-ASK and M-QAM.', gap=8))
    return out
