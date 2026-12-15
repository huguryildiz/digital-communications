"""Part 2: sections 4-5 (Gram-Schmidt procedure; optimum receiver in AWGN)."""
from lib import *

S4, S5 = 'Gram–Schmidt Procedure', 'Optimum Receiver in AWGN'
R2 = math.sqrt(2)


def fig_gs_idea():
    a = Ax(60, 30, 460, 330, (-0.3, 3.4), (-0.3, 2.6))
    s = a.axes('', '', (), ())
    s += line(*a.P(0, 0), *a.P(1, 0), INK, 5, arrow=True) + T(a.X(.5), a.Y(0) + 40, 'ψ_1', 30)
    s += line(*a.P(0, 0), *a.P(2.6, 2), BLUE, 4, arrow=True) + T(a.X(2.6) + 10, a.Y(2) - 8, 's_2', 32, 'start', BLUE)
    s += line(*a.P(0, 0), *a.P(2.6, 0), RED, 4, dash='12 7') + T(a.X(2.0), a.Y(0) + 40, 's_{21} ψ_1', 30, 'middle', RED)
    s += line(*a.P(2.6, 0), *a.P(2.6, 2), GREEN, 4, arrow=True) + T(a.X(2.6) + 14, a.Y(1), 'g_2 = s_2 − s_{21} ψ_1', 30, 'start', GREEN)
    s += path([a.P(2.45, 0), a.P(2.45, .15), a.P(2.6, .15)], INK, 2)
    return svg(860, 400, 'The vector s2 splits into its projection s21 psi1 along psi1 (dashed red) and a residual g2 at a right angle (green)', s)


EX3 = [[(0, 2, 1)], [(2, 3, 1)], [(0, 3, 1)]]


def fig_ex3():
    s = ''
    for k, sg in enumerate(EX3):
        s += wave_panel(50 + k * 470, 60, 340, 170, sg, (0, 3.4), (-.3, 1.4), f's_{k + 1}(t)', [(1, '1'), (2, '2'), (3, '3')], [(1, '1')])
    return svg(1430, 280, 'Three pulses: s1 = 1 on 0 to 2; s2 = 1 on 2 to 3; s3 = 1 on 0 to 3', s, top=10)


def fig_ex3_basis():
    s = wave_panel(90, 70, 300, 170, [(0, 2, 1 / R2)], (0, 3.4), (-.3, 1.4), 'ψ_1(t)', [(1, '1'), (2, '2'), (3, '3')], [(1 / R2, '1/√2'), (1, '1')], RED)
    s += wave_panel(530, 70, 300, 170, [(2, 3, 1)], (0, 3.4), (-.3, 1.4), 'ψ_2(t)', [(1, '1'), (2, '2'), (3, '3')], [(1, '1')], RED)
    return svg(900, 300, 'Basis of Example 3: psi1 = 1/sqrt2 on 0 to 2; psi2 = 1 on 2 to 3', s, top=0)


def fig_ex3_const():
    a = Ax(80, 50, 300, 260, (-.3, 1.9), (-.3, 1.4))
    s = a.axes('ψ_1', 'ψ_2', [(R2, '√2')], [(1, '1')])
    s += line(*a.P(R2, 0), *a.P(R2, 1), GREY, 2, '6 6') + line(*a.P(0, 1), *a.P(R2, 1), GREY, 2, '6 6')
    for u, v, nm, dx, dy in [(R2, 0, 's̄_1', 16, -16), (0, 1, 's̄_2', 16, -16), (R2, 1, 's̄_3', 16, -16)]:
        s += dot(*a.P(u, v), 13) + T(a.X(u) + dx, a.Y(v) + dy, nm, 32, 'start', BLUE)
    return svg(460, 360, 'Constellation of Example 3: s1 = (sqrt2, 0), s2 = (0, 1), s3 = (sqrt2, 1)', s, top=-10)


def fig_8psk():
    a = Ax(80, 50, 360, 360, (-1.45, 1.45), (-1.45, 1.45))
    s = a.axes('ψ_1', 'ψ_2', [], [])
    s += T(a.X(-1.45), a.Y(1.38), 'radius A√(T/2)', 24, 'start', GREY)
    s += f'<circle cx="{a.X(0)}" cy="{a.Y(0)}" r="{a.X(1) - a.X(0):.1f}" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 6"/>'
    for i in range(8):
        u, v = math.cos(math.pi * i / 4), math.sin(math.pi * i / 4)
        s += dot(*a.P(u, v), 12)
        lx, ly = (u * 1.36, v * 1.36) if i % 2 else (u * 1.25 + (.14 if abs(v) > 1e-9 else 0), v * 1.25 + (0 if abs(v) > 1e-9 else .27))
        s += T(a.X(lx), a.Y(ly) + 10, f's̄_{i}', 30, 'middle', BLUE)
    s += line(*a.P(0, 0), *a.P(math.cos(math.pi / 4), math.sin(math.pi / 4)), RED, 3, arrow=True)
    s += T(a.X(.3), a.Y(.12), 'π/4', 26, 'start', RED)
    return svg(540, 480, '8-PSK: eight points equally spaced on a circle of radius A sqrt(T/2), at angles i pi/4', s, top=-10)


def fig_corr_bank(inp='r(t)', outs=('r_1', 'r_2', 'r_N')):
    s = line(20, 195, 70, 195) + T(20, 180, inp, 30, 'start') + line(70, 70, 70, 320)
    for k, y in enumerate([70, 170, 320]):
        nm = ['1', '2', 'N'][k]
        s += line(70, y, 140, y, arrow=True) + mult(160, y)
        s += line(160, y + 70, 160, y + 20, arrow=True) + T(172, y + 66, f'ψ_{nm}(t)', 26, 'start')
        s += line(180, y, 230, y, arrow=True)
        s += f'<rect x="230" y="{y - 32}" width="120" height="64" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
        s += T(290, y + 10, '∫₀ᵀ ( ) dt', 26)
        s += line(350, y, 420, y, arrow=True) + T(430, y + 10, outs[k], 30, 'start')
    s += T(160, 255, '⋮', 34)
    return svg(500, 430, 'Correlator bank: r(t) is multiplied by each basis function and integrated over 0 to T, giving r1 to rN', s)


def fig_vector_channel():
    a = Ax(60, 40, 360, 300, (-.2, 3.2), (-.2, 2.6))
    s = a.axes('ψ_1', 'ψ_2', (), ())
    s += line(*a.P(0, 0), *a.P(2.4, .9), BLUE, 4, arrow=True) + T(a.X(1.5), a.Y(.55) + 34, 's̄_i', 32, 'middle', BLUE)
    s += line(*a.P(2.4, .9), *a.P(1.5, 2.2), GREY, 4, arrow=True) + T(a.X(2.05) + 14, a.Y(1.6), 'n̄', 32, 'start', GREY)
    s += line(*a.P(0, 0), *a.P(1.5, 2.2), RED, 4, arrow=True) + T(a.X(.6), a.Y(1.2), 'r̄', 32, 'end', RED)
    s += dot(*a.P(2.4, .9), 10) + dot(*a.P(1.5, 2.2), 10, RED)
    return svg(500, 380, 'Received vector r = s_i + n: the noise vector moves the message point s_i to the received point r', s)


def fig_contours():
    def panel(x0, rho, title):
        a = Ax(x0, 50, 300, 300, (-3, 3), (-3, 3))
        s = a.axes('n_1', 'n_2', [(-2, '−2'), (2, '2')], [(-2, '−2'), (2, '2')], size=26)
        # contour f = const: n^T C^-1 n = c, C = [[1, rho], [rho, 1]]; principal axes at 45 degrees
        l1, l2 = 1 + rho, 1 - rho
        for c in (0.5, 1.2, 2.0):
            pts = []
            for k in range(121):
                th = 2 * math.pi * k / 120
                u, v = math.sqrt(c * l1) * math.cos(th), math.sqrt(c * l2) * math.sin(th)
                pts.append(a.P((u - v) / R2, (u + v) / R2))
            s += path(pts, BLUE if rho == 0 else RED, 3, close=True)
        s += T(x0 + 150, 410, title, 28, 'middle', INK)
        return s
    s = panel(60, 0, 'uncorrelated: circles') + panel(520, 0.8, 'correlation 0.8: ellipses')
    return svg(920, 430, 'Contours of two zero-mean unit-variance Gaussian densities: circles when uncorrelated, ellipses along the 45 degree line when the correlation coefficient is 0.8', s)


def fig_marginal():
    a = Ax(40, 30, 340, 150, (-3.2, 3.2), (0, 0.45))
    s = a.axes('n_k', '', [(-2, '−2'), (2, '2')], (), size=24, lsize=28)
    s += a.curve(lambda u: math.exp(-u * u / 2) / math.sqrt(2 * math.pi), -3.1, 3.1, color=GREEN)
    s += T(a.X(0.4), a.Y(0.4) - 4, 'f(n_k): N(0, 1)', 26, 'start', GREEN)
    return svg(440, 220, 'Marginal density of n1 or n2: the same N(0, 1) bell curve for the uncorrelated and the correlated pair', s)


def build():
    out = []
    A = out.append
    # ===== Section 4 =====
    A(opener(4, S4, ['Subtract the projection', 'Normalize', 'Skip a zero residual', '8-PSK'],
             'Gram–Schmidt orthogonalization: a basis for an arbitrary signal set.'))
    A(slide(S4, 'Aim and idea', f'''
  <div style="display:grid;grid-template-columns:1fr 860px;gap:40px;align-items:center">
   <div>
    {lead('<span class="term">Aim:</span> find an orthonormal basis $\\{\\psi_1,\\dots,\\psi_N\\}$, $N\\le M$, for any given set $\\{s_1(t),\\dots,s_M(t)\\}$.', 'font-size:38px')}
    <div class="f" style="margin-top:26px">{ul(['The first nonzero signal, normalized, gives the first basis function.',
       'Each next signal: remove the parts that lie along the basis found so far.',
       'What is left is orthogonal to that basis; normalize it.',
       'If nothing is left, the signal adds no new direction.'], 36)}</div>
   </div>
   <div class="f">{fig_gs_idea()}</div>
  </div>''', note='Gram–Schmidt idea, with the projection picture of section 2.'))
    A(slide(S4, 'Steps 1 and 2', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:56px">
   <div>{sub('Step 1 · first basis function')}
    {step(1, r"E_1=\int s_1^2(t)\,dt,\qquad \R{\psi_1(t)=\frac{s_1(t)}{\sqrt{E_1}}}", 'unit energy: divide by the square root of the energy', 40, 6)}
    {step(2, r"s_{11}=\int s_1(t)\psi_1(t)\,dt=\sqrt{E_1}", '$s_1(t)=s_{11}\\psi_1(t)$: the coordinate of $s_1$ on $\\psi_1$', 40)}
   </div>
   <div>{sub('Step 2 · second basis function')}
    {step(3, r"s_{21}=\int s_2(t)\psi_1(t)\,dt", 'correlation of $s_2$ with $\\psi_1$ (its projection)', 40, 6)}
    {step(4, r"g_2(t)=s_2(t)-s_{21}\psi_1(t)", 'subtract the part along $\\psi_1$', 40)}
    {step(5, r"E_{g_2}=\int g_2^2(t)\,dt,\qquad \R{\psi_2(t)=\frac{g_2(t)}{\sqrt{E_{g_2}}}}", 'normalize the residual (if $E_{g_2}=0$, $s_2$ adds no new function)', 40)}
    {step(6, r"s_{22}=\int s_2(t)\psi_2(t)\,dt=\sqrt{E_{g_2}}", 'the coordinate of $s_2$ on $\\psi_2$', 40)}
   </div>
  </div>''', note='Gram–Schmidt steps 1 and 2.'))
    A(slide(S4, 'Why the residual is orthogonal', f'''
  {lead('We claimed that $g_2(t)$ is orthogonal to $\\psi_1(t)$. Check it with one integral.', 'font-size:38px')}
  {step(1, r"\int g_2(t)\psi_1(t)\,dt=\int s_2(t)\psi_1(t)\,dt-s_{21}\int\psi_1^2(t)\,dt", 'substitute $g_2(t)=s_2(t)-s_{21}\\psi_1(t)$; $s_{21}$ is a number', 44)}
  {step(2, r"=s_{21}-s_{21}\cdot 1=\R{0}", 'definition of $s_{21}$ and unit energy of $\\psi_1$', 44)}
  {step(3, r"s_{22}=\int s_2(t)\psi_2(t)\,dt=\int\big(g_2(t)+s_{21}\psi_1(t)\big)\frac{g_2(t)}{\sqrt{E_{g_2}}}dt=\frac{E_{g_2}}{\sqrt{E_{g_2}}}=\R{\sqrt{E_{g_2}}}", 'for $E_{g_2}>0$; the $\\psi_1$ term integrates to zero by step 2', 42)}''',
            note='Orthogonality of the Gram–Schmidt residual, derived.'))
    A(slide(S4, 'Step $k$ and the stopping rule', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:56px">
   <div>{sub('Step $k$ · next basis function')}
    {step(1, r"s_{ki}=\int s_k(t)\psi_i(t)\,dt,\quad i=1,\dots,L", '$L$ basis functions found so far', 38, 6)}
    {step(2, r"g_k(t)=s_k(t)-\sum_{i=1}^{L}s_{ki}\psi_i(t)", 'remove every projection', 38)}
    {step(3, r"E_{g_k}>0:\ \R{\psi_{L+1}=\frac{g_k}{\sqrt{E_{g_k}}}},\ \ L\to L+1", 'normalize; $E_{g_k}=\\int g_k^2(t)\\,dt$', 38)}
   </div>
   <div>{sub('Check and stop')}
    {step(4, r"\begin{aligned}&\int g_k(t)\psi_j(t)\,dt\\&\quad=s_{kj}-\sum_{i\le L}s_{ki}\underbrace{\int\psi_i(t)\psi_j(t)\,dt}_{\B{1\text{ only if } i=j}}=0\end{aligned}", 'for every $j\\le L$, the functions found before step 3: the residual is orthogonal', 36, 6)}
    {step(5, r"g_k(t)=0\ \Rightarrow\ \text{no new basis function}", '$s_k$ is already a combination of earlier $\\psi$’s', 36)}
    {step(6, r"\R{N\le M}", 'each signal adds at most one function', 38)}
   </div>
  </div>''', note='General Gram–Schmidt step; residual orthogonality and dimension bound, derived.'))
    A(slide(S4, 'Example 3 · three rectangular pulses', f'''
  {lead('Use the Gram–Schmidt procedure to find an orthonormal basis for the three signals below. Then draw the signal constellation.', 'font-size:40px')}
  <div style="margin-top:20px">{fig_ex3()}</div>''', st='Problem', cls='tint', note='Example 3.'))
    A(slide(S4, 'Example 3 · steps 1 and 2', f'''
  <div style="display:grid;grid-template-columns:1fr 880px;gap:30px;align-items:start">
   <div style="padding-right:20px">
    {step(1, r"\begin{aligned}&E_1=\int_0^2 1^2\,dt=2\\ &\psi_1(t)=\tfrac{1}{\sqrt2}s_1(t),\quad s_{11}=\sqrt2\end{aligned}", 'step 1: normalize $s_1$', 38, 0)}
    {step(2, r"s_{21}=\int_0^3 s_2(t)\psi_1(t)\,dt=0\ \Rightarrow\ g_2(t)=s_2(t)", '$s_2$ and $\\psi_1$ never overlap', 38)}
    {step(3, r"E_{g_2}=\int_2^3 1^2\,dt=1,\quad \psi_2(t)=s_2(t),\quad s_{22}=1", 'step 2: $g_2$ already has unit energy', 38)}
   </div>
   <div class="f">{fig_ex3_basis()}</div>
  </div>''', st='Solution (1/2)', cls='tint', note='Example 3, steps 1 and 2.'))
    A(slide(S4, 'Example 3 · step 3 and constellation', f'''
  <div style="display:grid;grid-template-columns:1fr 460px;gap:40px;align-items:start">
   <div>
    {step(4, r"s_{31}=\int_0^2 1\cdot\tfrac{1}{\sqrt2}\,dt=\sqrt2,\qquad s_{32}=\int_2^3 1\cdot1\,dt=1", 'projections of $s_3$', 38, 0)}
    {step(5, r"g_3(t)=s_3(t)-\sqrt2\,\psi_1(t)-\psi_2(t)=s_3(t)-s_1(t)-s_2(t)=\R{0}", 'no new basis function: $N=2$', 38)}
    {step(6, r"\bar s_1=(\sqrt2,0),\quad \bar s_2=(0,1),\quad \bar s_3=(\sqrt2,1)", 'coordinates of the three signals', 38)}
   </div>
   <div class="f">{fig_ex3_const()}</div>
  </div>''', st='Solution (2/2)', cls='tint', note='Example 3, step 3 and constellation.'))
    A(slide(S4, 'Home exercise · eight carrier phases', f'''
  {lead('Given', 'font-size:40px')}
  {M(r"s_i(t)=A\cos\!\Big(2\pi f_ct-\frac{\pi}{4}\,i\Big),\qquad i=0,1,\dots,7,\quad 0\le t\le T,\quad f_cT\in\mathbb Z", 46, style='margin:10px 0 0 40px')}
  <div style="margin-top:30px">{ul(['(a) Find the orthonormal basis with the Gram–Schmidt procedure.', '(b) Draw the signal constellation.'], 40)}</div>
  <div class="f" style="margin-top:24px">{tbox('First move', M(r"s_i(t)=A\cos\!\big(\tfrac{\pi}{4}i\big)\cos(2\pi f_ct)+A\sin\!\big(\tfrac{\pi}{4}i\big)\sin(2\pi f_ct)", 44))}
   {ann('$\\cos(\\alpha-\\beta)=\\cos\\alpha\\cos\\beta+\\sin\\alpha\\sin\\beta$: every signal mixes the same two carriers')}</div>''',
            st='Problem', cls='tint', note='Home exercise (8-PSK), solved on the next three slides.'))
    A(slide(S4, '8-PSK · step 1', f'''
  {step(1, r"s_0(t)=A\cos(0)\cos(2\pi f_ct)+A\sin(0)\sin(2\pi f_ct)=A\cos(2\pi f_ct)", '$i=0$ in the expanded form', 42, 0)}
  {step(2, r"E_0=A^2\int_0^T\tfrac12\big[1+\cos(4\pi f_ct)\big]dt=\frac{A^2T}{2}", '$\\cos^2x=\\tfrac12(1+\\cos 2x)$; the cosine integrates to zero since $f_cT$ is an integer', 42)}
  {step(3, r"\R{\psi_1(t)=\frac{s_0(t)}{\sqrt{E_0}}=\sqrt{\tfrac2T}\cos(2\pi f_ct)},\qquad s_{01}=A\sqrt{T/2}", 'normalize', 42)}''',
            st='Solution (1/3)', cls='tint', note='8-PSK, Gram–Schmidt step 1.'))
    A(slide(S4, '8-PSK · step 2', f'''
  {step(4, r"s_1(t)=\tfrac{A}{\sqrt2}\cos(2\pi f_ct)+\tfrac{A}{\sqrt2}\sin(2\pi f_ct)", '$i=1$: $\\cos(\\pi/4)=\\sin(\\pi/4)=1/\\sqrt2$', 40, 0)}
  {step(5, r"s_{11}=\tfrac{A}{\sqrt2}\sqrt{\tfrac2T}\underbrace{\int_0^T\cos^2}_{\B{T/2}}+\tfrac{A}{\sqrt2}\sqrt{\tfrac2T}\underbrace{\int_0^T\sin\cos}_{\B{0}}=\frac{A\sqrt T}{2}", 'project $s_1$ on $\\psi_1$; $\\sin\\cdot\\cos$ integrates to zero (Example 2)', 40, 18)}
  {step(6, r"g_1(t)=s_1(t)-s_{11}\psi_1(t)=\tfrac{A}{\sqrt2}\sin(2\pi f_ct),\qquad E_{g_1}=\tfrac{A^2}{2}\cdot\tfrac T2=\tfrac{A^2T}{4}", 'the cosine part cancels; $\\sin^2$ integrates to $T/2$', 40, 18)}
  {step(7, r"\R{\psi_2(t)=\frac{g_1(t)}{\sqrt{E_{g_1}}}=\sqrt{\tfrac2T}\sin(2\pi f_ct)}", 'normalize', 40, 18)}''',
            st='Solution (2/3)', cls='tint', note='8-PSK, Gram–Schmidt step 2.'))
    A(slide(S4, '8-PSK · step 3 and constellation', f'''
  <div style="display:grid;grid-template-columns:1fr 540px;gap:30px;align-items:start">
   <div>
    {step(8, r"s_i(t)=A\sqrt{\tfrac T2}\Big[\cos\!\big(\tfrac{\pi}{4}i\big)\psi_1(t)+\sin\!\big(\tfrac{\pi}{4}i\big)\psi_2(t)\Big]", 'write both carriers with $\\psi_1$ and $\\psi_2$', 38, 0)}
    {step(9, r"g_i(t)=0\ \text{for } i=2,\dots,7\ \Rightarrow\ \R{N=2,\ M=8}", 'every signal already lies in the plane of $\\psi_1$, $\\psi_2$', 38)}
    {step(10, r"\bar s_i=A\sqrt{\tfrac T2}\Big(\cos\tfrac{\pi i}{4},\,\sin\tfrac{\pi i}{4}\Big),\quad E_i=\frac{A^2T}{2}", 'equal energy: all points on one circle', 38)}
   </div>
   <div class="f">{fig_8psk()}</div>
  </div>''', st='Solution (3/3)', cls='tint', note='8-PSK: two basis functions, eight points on a circle.'))
    A(slide(S4, 'The basis is not unique', f'''
  {ul(['A signal set can have <b>different sets of basis functions</b>.',
       'A change of basis is a <b>rotation</b> (or reflection) of the signal points about the origin.',
       'The <b>order</b> in which the signals enter the procedure can change the basis functions it returns.',
       'Lengths and distances do not change, so the <b>performance</b> of the modulation scheme does not depend on the choice.'], 40, gap=22)}
  <div class="f" style="margin-top:20px">{tbox('Check', lead('The next example runs Example 3 again with the signals in reverse order.', 'font-size:36px'))}</div>''',
            note='Remarks on uniqueness and signal order.'))
    A(example(S4, 'Example 3 in reverse order', 'Extra example · part (a)', 'EXTRA EXAMPLE',
              'Apply the Gram–Schmidt procedure to the signals of Example 3 in the order $s_3$, $s_2$, $s_1$.',
              [('a', 'Find the basis.'), ('b', 'Find the vectors and compare the distances with Example 3.')], 'a', 'SOLUTION (a)',
              step(1, r"E_3=3,\quad \psi_1(t)=\tfrac{1}{\sqrt3}s_3(t),\quad s_{21}=\int_2^3\tfrac{1}{\sqrt3}dt=\tfrac{1}{\sqrt3}", 'start from $s_3$ (height 1 on $[0,3)$)', 34, 0)
              + step(2, r"g_2(t)=s_2(t)-\tfrac13 s_3(t)=\begin{cases}-\tfrac13,&0\le t<2\\ \tfrac23,&2\le t<3\end{cases}", 'remove the part of $s_2$ along $\\psi_1$', 34)
              + step(3, r"E_{g_2}=2\cdot\tfrac19+1\cdot\tfrac49=\tfrac23,\qquad \psi_2(t)=\frac{g_2(t)}{\sqrt{2/3}}", '$\\text{height}^2\\times\\text{width}$ on each interval', 34)
              + step(4, r"g_3(t)=s_1(t)-\tfrac23 s_3(t)+g_2(t)=s_1(t)+s_2(t)-s_3(t)=\R{0}", 'projections of $s_1$: $2/\\sqrt3$ and $-\\sqrt{2/3}$; $N=2$ again', 32),
              'Extra example, added.'))
    A(example(S4, 'Example 3 in reverse order', 'Extra example · part (b)', 'EXTRA EXAMPLE',
              'Apply the Gram–Schmidt procedure to the signals of Example 3 in the order $s_3$, $s_2$, $s_1$.',
              [('a', 'Find the basis.'), ('b', 'Find the vectors and compare the distances with Example 3.')], 'b', 'SOLUTION (b)',
              step(5, r"\bar s_3=(\sqrt3,0),\ \ \bar s_2=\big(\tfrac{1}{\sqrt3},\sqrt{\tfrac23}\big),\ \ \bar s_1=\big(\tfrac{2}{\sqrt3},-\sqrt{\tfrac23}\big)", 'new coordinates: a different basis', 36, 0)
              + step(6, r"d_{12}^2=\tfrac13+\tfrac83=3,\ \ d_{13}^2=\tfrac13+\tfrac23=1,\ \ d_{23}^2=\tfrac43+\tfrac23=2", 'new basis: squared coordinate differences', 36)
              + step(7, r"\bar s_1=(\sqrt2,0),\ \bar s_2=(0,1),\ \bar s_3=(\sqrt2,1):\ \ 3,\ 1,\ 2\ \checkmark", 'Example 3 basis: the same three squared distances', 36)
              + step(8, r"E_1=\tfrac43+\tfrac23=2=(\sqrt2)^2\ \checkmark", 'energies agree as well: only a rotation', 38),
              'Extra example, added.', panel_w=560))
    A(example(S4, 'A pulse and a ramp', 'Extra example', 'EXTRA EXAMPLE',
              'On $0\\le t<1$, let $s_1(t)=1$ and $s_2(t)=t$.',
              [('a', 'Find the basis by Gram–Schmidt.'), ('b', 'Find $\\bar s_2$ and check its energy.')], 'ab', 'SOLUTION',
              step(1, r"E_1=1,\quad \psi_1(t)=1,\quad s_{21}=\int_0^1 t\,dt=\tfrac12", 'step 1, then the projection of $s_2$', 35, 0)
              + step(2, r"g_2(t)=t-\tfrac12,\quad E_{g_2}=\int_0^1\big(t-\tfrac12\big)^2dt=\tfrac1{12}", 'remove the mean value of the ramp', 35)
              + step(3, r"\psi_2(t)=\sqrt{12}\,\big(t-\tfrac12\big),\qquad \bar s_2=\big(\tfrac12,\tfrac{1}{\sqrt{12}}\big)", 'normalize; $s_{22}=\\sqrt{E_{g_2}}$', 35)
              + step(4, r"\lVert\bar s_2\rVert^2=\tfrac14+\tfrac1{12}=\tfrac13=\int_0^1t^2dt\ \checkmark", 'energy check', 35),
              'Extra example, added.'))
    A(summary(S4, 'Gram–Schmidt procedure',
              [('First function', r"\psi_1(t)=s_1(t)/\sqrt{E_1}"),
               ('Residual', r"g_k(t)=s_k(t)-\textstyle\sum_{i\le L}s_{ki}\psi_i(t)"),
               ('Next function', r"\psi_{L+1}(t)=g_k(t)/\sqrt{E_{g_k}}\ \text{if}\ E_{g_k}>0"),
               ('8-PSK', r"N=2:\ \psi_{1,2}(t)=\sqrt{2/T}\{\cos,\sin\}(2\pi f_ct)")],
              'normalize $g_k(t)$ by $E_{g_k}$ instead of $\\sqrt{E_{g_k}}$; the result then has energy $1/E_{g_k}$, not 1.',
              'Summary of section 4.'))

    # ===== Section 5 =====
    A(opener(5, S5, ['System model', 'Correlator outputs', 'Irrelevant noise', 'Noise vector statistics'],
             'Optimum receiver in AWGN: from the waveform channel to a vector channel.'))
    A(slide(S5, 'System model', f'''
  {ul(['The transmitter sends one of $M$ symbols $s_i$, $i=1,\\dots,M$, with prior probability $p_i=P(s_i)$.',
       'Each symbol is a finite-energy waveform $s_i(t)$ on $0\\le t\\le T$, with coordinates $s_{ik}$:'], 38)}
  {M(r"s_i(t)=\sum_{k=1}^N s_{ik}\psi_k(t),\qquad s_{ik}=\int_0^T s_i(t)\psi_k(t)\,dt", 44, 'result', 'display:inline-block;margin:6px 0 20px 40px')}
  <div class="f">{ul(['The channel adds zero-mean white Gaussian noise (AWGN), independent of the symbol sent:'], 38)}
   {M(r"r(t)=s_i(t)+n(t),\qquad S_n(f)=\frac{N_0}{2},\qquad E[n(t)n(u)]=\frac{N_0}{2}\delta(t-u)", 44, style='margin-left:40px')}
   {ann('Chapter 8: a two-sided PSD $N_0/2$ means the autocorrelation is an impulse of weight $N_0/2$', 'margin-left:40px')}</div>''',
            note='Transmitted symbols, priors and the AWGN channel.'))
    A(slide(S5, 'Correlator outputs', f'''
  <div style="display:grid;grid-template-columns:1fr 500px;gap:40px;align-items:start">
   <div>
    {lead('Pass $r(t)$ through the analyzer of section 2: a bank of $N$ correlators.', 'font-size:38px')}
    {step(1, r"r_k=\int_0^T r(t)\psi_k(t)\,dt=\int_0^T\big[s_i(t)+n(t)\big]\psi_k(t)\,dt", 'output of correlator $k$', 40)}
    {step(2, r"=\underbrace{\int_0^T s_i(t)\psi_k(t)\,dt}_{\B{s_{ik}}}+\underbrace{\int_0^T n(t)\,\psi_k(t)\,dt}_{\B{n_k}}=\R{s_{ik}+n_k}", 'split the integral', 40)}
    {step(3, r"\bar r=\bar s_i+\bar n,\qquad \bar n=(n_1,\dots,n_N)", 'collect the $N$ outputs', 40)}
   </div>
   <div>{fig_corr_bank()}</div>
  </div>''', note='Correlator outputs: signal coordinate plus noise coordinate.'))
    A(slide(S5, 'Mean and correlation of the noise coordinates', f'''
  {step(1, r"E[n_k]=E\Big[\int_0^T n(t)\psi_k(t)\,dt\Big]=\int_0^T\underbrace{E[n(t)]}_{\B{0}}\psi_k(t)\,dt=\R{0}", 'expectation and integral swap; the noise has zero mean', 31, 0)}
  {step(2, r"E[n_jn_k]=\int_0^T\!\!\int_0^T E[n(\tau)n(u)]\,\psi_j(\tau)\psi_k(u)\,d\tau\,du", 'write both coordinates as integrals with different dummy variables', 31)}
  {step(3, r"=\frac{N_0}{2}\int_0^T\psi_k(u)\underbrace{\int_0^T\delta(\tau-u)\psi_j(\tau)\,d\tau}_{\B{\psi_j(u)\ \text{(sifting)}}}du=\frac{N_0}{2}\int_0^T\psi_j\psi_k\,du", 'white noise autocorrelation', 31)}
  {step(4, r"E[n_jn_k]=\R{\begin{cases}N_0/2, & j=k\\ 0, & j\neq k\end{cases}}", 'orthonormality of the basis', 31)}''',
            note='Mean and correlation of the noise coordinates.'))
    A(slide(S5, 'The noise outside the signal space', f'''
  {lead('Define $n_0(t)$ as the part of the noise that the correlators cannot see:', 'font-size:30px')}
  {M(r"n(t)=\sum_{k=1}^N n_k\psi_k(t)+n_0(t)\quad\Rightarrow\quad r(t)=\sum_{k=1}^N r_k\psi_k(t)+n_0(t)", 33, style='margin:6px 0 8px 40px')}
  {step(1, r"E[n_0(t)\,n_j]=E[n(t)n_j]-\sum_k\psi_k(t)E[n_kn_j]", 'substitute $n_0(t)=n(t)-\\sum_k n_k\\psi_k(t)$', 31)}
  {step(2, r"=\frac{N_0}{2}\psi_j(t)-\frac{N_0}{2}\psi_j(t)=\R{0}", '$E[n(t)n_j]=(N_0/2)\\psi_j(t)$ by sifting; $E[n_kn_j]$ from the last slide', 31)}
  <div class="f" style="margin-top:20px">{tbox('Result', lead('$n_0(t)$ and the $n_j$ are linear operations on the same Gaussian noise, so they are jointly Gaussian; uncorrelated, they are independent. The noise is independent of the symbol sent. It carries <b>no information</b> about $s_i$: the decision can use $\\bar r$ alone.', 'font-size:30px'))}</div>''',
            note='The noise outside the signal space is irrelevant to the decision; derived (both sources state it).'))
    A(slide(S5, 'The vector channel', f'''
  <div style="display:grid;grid-template-columns:1fr 500px;gap:50px;align-items:center">
   <div>
    {M(r"\bar r=\bar s_i+\bar n", 60, 'result', 'display:inline-block')}
    <div style="margin-top:30px">{ul(['Signal vector $\\bar s_i=(s_{i1},\\dots,s_{iN})$: the message point.',
       'Noise vector $\\bar n=(n_1,\\dots,n_N)$.',
       'Observation vector $\\bar r=(r_1,\\dots,r_N)$: the received point.'], 38)}</div>
    <div class="f" style="margin-top:20px">{lead('The waveform problem is now a problem about <b>points</b>: which message point produced the received point?', 'font-size:36px')}</div>
   </div>
   <div>{fig_vector_channel()}</div>
  </div>''', note='Received point = message point + noise vector.'))
    A(slide(S5, 'Uncorrelated jointly Gaussian coordinates are independent', f'''
  {lead('Each $n_k$ is a linear operation on Gaussian noise, so $\\bar n$ is jointly Gaussian (Chapter 8). Its covariance is $C=\\sigma^2I$ with $\\sigma^2=N_0/2$.', 'font-size:36px')}
  {step(1, r"f_{\bar n}(\bar n)=\frac{1}{(2\pi)^{N/2}|C|^{1/2}}\exp\!\Big(-\tfrac12\bar n^{\mathsf T}C^{-1}\bar n\Big)", 'multivariate Gaussian density, zero mean', 40)}
  {step(2, r"|C|=\sigma^{2N},\ \ C^{-1}=\tfrac{1}{\sigma^2}I\ \Rightarrow\ f_{\bar n}=\frac{1}{(2\pi\sigma^2)^{N/2}}\exp\!\Big(-\sum_{k=1}^N\frac{n_k^2}{2\sigma^2}\Big)", 'diagonal covariance', 40)}
  {step(3, r"=\prod_{k=1}^N\frac{1}{\sqrt{2\pi\sigma^2}}e^{-n_k^2/2\sigma^2}=\R{\prod_{k=1}^N f(n_k)}", 'exponential of a sum is a product: independent, each $\\mathcal N(0,N_0/2)$', 40)}''',
            note='For jointly Gaussian variables, uncorrelated implies independent; derived.'))
    A(slide(S5, 'Joint PDF of the noise vector', f'''
  <div style="display:grid;grid-template-columns:1fr 920px;gap:30px;align-items:center">
   <div style="padding-right:30px">
    {lead('Put $\\sigma^2=N_0/2$, so $2\\sigma^2=N_0$:', 'font-size:38px')}
    {M(r"\begin{aligned}f_{\bar n}(\bar n)&=(\pi N_0)^{-N/2}\\&\quad\times\exp\!\Big(-\frac{\lVert\bar n\rVert^2}{N_0}\Big)\end{aligned}", 42, 'result', 'margin-top:16px')}
    {ann('the density depends on the length of $\\bar n$ only: every direction is equally likely', 'margin-top:12px')}
    <div style="margin-top:10px">{fig_marginal()}</div>
   </div>
   <div class="f">{fig_contours()}
    {ann('both pairs have the same $\\mathcal N(0,1)$ marginals (left); only the joint shape differs', 'text-align:center')}</div>
  </div>''', note='Multivariate normal density of the noise vector. Contours of an uncorrelated and a correlated pair, for comparison.'))
    A(example(S5, 'Noise vector probabilities', 'Extra example', 'EXTRA EXAMPLE',
              'Two-dimensional noise vector with $N_0=2$.',
              [('a', 'Find the variance of $n_1$.'), ('b', 'Find $P(n_1>1)$.'), ('c', 'Find $P(n_1>1,\\ n_2>1)$.')], 'abc', 'SOLUTION',
              step(1, r"\sigma^2=\frac{N_0}{2}=1", 'each coordinate is $\\mathcal N(0,N_0/2)$', 42, 0)
              + step(2, r"P(n_1>1)=Q\Big(\frac{1-0}{1}\Big)=Q(1)=\R{0.1587}", '$P(X>x)=Q((x-\\text{mean})/\\sigma)$', 42)
              + step(3, r"P(n_1>1,\,n_2>1)=Q(1)\,Q(1)=\R{0.0252}", '$n_1$ and $n_2$ are independent: multiply', 42)
              + step(4, r"0.0252<0.1587", 'check: both events together are rarer than one of them', 42),
              'Extra example, added. Q(1) = 0.158655.'))
    A(example(S5, 'Correlating with an unnormalized waveform', 'Extra example', 'EXTRA EXAMPLE',
              'Let $z=\\int_0^T n(t)\\,s(t)\\,dt$, where $s(t)$ has energy $E$ and $n(t)$ is white with PSD $N_0/2$.',
              [('a', 'Find $\\mathrm{Var}(z)$.'), ('b', 'Check the case $E=1$.')], 'ab', 'SOLUTION',
              step(1, r"E[z^2]=\int\!\!\int E[n(\tau)n(u)]\,s(\tau)s(u)\,d\tau\,du", '$z$ has zero mean, so the variance is $E[z^2]$', 40, 0)
              + step(2, r"=\frac{N_0}{2}\int_0^T s^2(u)\,du=\R{\frac{N_0E}{2}}", 'sifting, as for $E[n_jn_k]$', 40)
              + step(3, r"E=1:\ \ \mathrm{Var}(z)=\frac{N_0}{2}\ \checkmark", '$s(t)=\\psi_k(t)$ gives back $\\mathrm{Var}(n_k)$', 40)
              + step(4, r"s\to c\,s:\ \ \mathrm{Var}\to c^2\,\mathrm{Var}", '$\\mathrm{Var}(aX)=a^2\\,\\mathrm{Var}(X)$: scaling the reference scales the noise', 40),
              'Extra example, added. Used again in Example 5.'))
    A(summary(S5, 'Optimum receiver in AWGN',
              [('Correlator output', r"r_k=s_{ik}+n_k,\ \ \bar r=\bar s_i+\bar n"),
               ('Noise coordinates', r"n_k\sim\mathcal N(0,N_0/2)\ \text{independent}"),
               ('Joint PDF', r"f_{\bar n}=(\pi N_0)^{-N/2}e^{-\lVert\bar n\rVert^2/N_0}"),
               ('Irrelevant part', r"n_0(t)\ \text{independent of}\ \bar n,\ s_i")],
              'use $N_0$ as the variance of a noise coordinate; with the two-sided PSD $N_0/2$ the variance is $N_0/2$.',
              'Summary of section 5.'))
    return out
