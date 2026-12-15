"""Part 1: cover, contents, sections 1-3 (why signal space; vectors and bases; constellation, energy, distance)."""
from lib import *

S1, S2, S3 = 'Why Signal Space', 'Vectors and Orthonormal Bases', 'Constellation, Energy and Distance'


# ---------- drawings ----------
def fig_two_waves():
    s = wave_panel(70, 60, 330, 220, [(0, .5, 1), (.5, 1, -1)], (0, 1.15), (-1.3, 1.3), 's_0(t)',
                   [(.5, ''), (1, '')], [(1, 'A'), (-1, '−A')])
    s += wave_panel(560, 60, 330, 220, [(0, .25, -1), (.25, .75, 1), (.75, 1, -1)], (0, 1.15), (-1.3, 1.3), 's_1(t)',
                    [(.25, ''), (.75, ''), (1, '')], [(1, 'A'), (-1, '−A')], RED)
    # tick labels set just right of the jumps, clear of the vertical edges
    a0, a1 = Ax(70, 60, 330, 220, (0, 1.15), (-1.3, 1.3)), Ax(560, 60, 330, 220, (0, 1.15), (-1.3, 1.3))
    for ax_, ticks in ((a0, [(.5, 'T/2'), (1, 'T')]), (a1, [(.25, 'T/4'), (.75, '3T/4'), (1, 'T')])):
        for u, t in ticks:
            s += T(ax_.X(u) + 8, ax_.Y(0) - 12, t, 26, 'start')
    return svg(980, 330, 's0(t) is A on the first half of the bit and −A on the second; s1(t) is −A, then A from T/4 to 3T/4, then −A', s, top=10)


def fig_two_mf():
    b = [(250, 20, 300, 90, 'filter matched|to s_0(t)'), (250, 170, 300, 90, 'filter matched|to s_1(t)')]
    w = [((40, 140), (180, 140), False), ((180, 65), (180, 215), False), ((180, 65), (250, 65), True), ((180, 215), (250, 215), True),
         ((550, 65), (660, 65), True), ((550, 215), (660, 215), True)]
    l = [(40, 125, 'r(t)', 30, 'start'), (672, 75, 'output 0', 28, 'start'), (672, 225, 'output 1', 28, 'start')]
    return svg(800, 280, 'The received signal feeds two filters, one matched to s0(t) and one matched to s1(t)', blocks(b, w, l))


def fig_vec2d():
    a = Ax(60, 30, 420, 360, (-1.6, 3.6), (-0.6, 3.6))
    s = a.axes('', '', [(1, '1'), (2, '2'), (3, '3')], [(1, '1'), (2, '2'), (3, '3')], yright=True)
    s += line(*a.P(0, 0), *a.P(3, 1), BLUE, 4, arrow=True) + T(a.X(3) + 10, a.Y(1) + 8, 'ā = (3, 1)', 32, 'start', BLUE)
    s += line(*a.P(0, 0), *a.P(-1, 3), RED, 4, arrow=True) + T(a.X(-1) - 6, a.Y(3) - 28, 'b̄ = (−1, 3)', 32, 'middle', RED)
    s += line(*a.P(0, 0), *a.P(1, 0), INK, 5, arrow=True) + T(a.X(.5), a.Y(0) + 34, 'ē_1', 28)
    s += line(*a.P(0, 0), *a.P(0, 1), INK, 5, arrow=True) + T(a.X(0) + 42, a.Y(.5), 'ē_2', 28, 'start')
    p = [a.P(.25 * 3 / 3.16, .25 * 1 / 3.16), a.P(.25 * 3 / 3.16 - .25 / 3.16, .25 / 3.16 + .75 / 3.16), a.P(-.25 / 3.16, .75 / 3.16)]
    s += path(p, INK, 2)
    return svg(620, 420, 'Vector a = (3, 1) in blue and vector b = (−1, 3) in red meet at a right angle; e1 and e2 are the unit basis vectors', s)


def fig_synth():
    s = ''
    ys = [70, 170, 320]
    for k, y in enumerate(ys):
        s += mult(150, y)
        nm = ['1', '2', 'N'][k]
        s += line(40, y, 130, y, arrow=True) + T(32, y + 10, f's_{{i{nm}}}', 28, 'end')
        s += line(150, y + 70, 150, y + 20, arrow=True) + T(162, y + 66, f'ψ_{nm}(t)', 26, 'start')
        s += line(170, y, 330, 195, arrow=True)
    s += T(150, 255, '⋮', 34)
    s += adder(350, 195) + line(370, 195, 450, 195, arrow=True) + T(460, 205, 's_i(t)', 30, 'start')
    return svg(560, 430, 'Synthesizer: each coordinate s_ik multiplies its basis function psi_k(t) and an adder sums the products into s_i(t)', s)


def fig_analyzer():
    s = line(20, 195, 70, 195) + T(20, 180, 's_i(t)', 28, 'start') + line(70, 70, 70, 320)
    ys = [70, 170, 320]
    for k, y in enumerate(ys):
        nm = ['1', '2', 'N'][k]
        s += line(70, y, 140, y, arrow=True) + mult(160, y)
        s += line(160, y + 70, 160, y + 20, arrow=True) + T(172, y + 66, f'ψ_{nm}(t)', 26, 'start')
        s += line(180, y, 230, y, arrow=True)
        s += f'<rect x="230" y="{y - 32}" width="120" height="64" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
        s += T(290, y + 10, '∫₀ᵀ ( ) dt', 26)
        s += line(350, y, 420, y, arrow=True) + T(430, y + 10, f's_{{i{nm}}}', 28, 'start')
    s += T(160, 255, '⋮', 34)
    return svg(520, 430, 'Analyzer: s_i(t) is multiplied by each basis function and integrated over one symbol to give the coordinates s_i1 to s_iN', s)


EX1 = [[(0, 2, 1)], [(0, 1, 1), (1, 2, -1)], [(0, 1, -1), (1, 2, 1)], [(0, 2, -1)]]


def fig_ex1_waves(w=1500):
    s = ''
    pw = (w - 60) / 4
    for k, sg in enumerate(EX1):
        s += wave_panel(50 + k * pw, 70, pw - 110, 180, sg, (0, 2.25), (-1.4, 1.4), f's_{k + 1}(t)',
                        [(1, '1'), (2, '2')], [(1, '1'), (-1, '−1')])
    return svg(w, 310, 'Four waveforms on 0 to 2: s1 = 1; s2 = 1 then −1; s3 = −1 then 1; s4 = −1', s, top=10)


def fig_ex1_basis():
    s = wave_panel(50, 60, 250, 170, [(0, 1, 1)], (0, 2.3), (-.3, 1.3), 'ψ_1(t)', [(1, '1'), (2, '2')], [(1, '1')], RED)
    s += wave_panel(420, 60, 250, 170, [(1, 2, 1)], (0, 2.3), (-.3, 1.3), 'ψ_2(t)', [(1, '1'), (2, '2')], [(1, '1')], RED)
    s = s.replace(f'{0:.1f}', f'{0:.1f}')
    return svg(760, 280, 'Basis psi1(t) = 1 on 0 to 1 and psi2(t) = 1 on 1 to 2, zero elsewhere', s, top=10)


def constellation(points, rng=1.6, size=460, lab_off=None, extra='', ticks=((1, '1'), (-1, '−1')), xl='ψ_1', yl='ψ_2', label='constellation'):
    a = Ax(70, 50, size - 140, size - 140, (-rng, rng), (-rng, rng))
    s = a.axes(xl, yl, ticks, ticks)
    s += extra.replace('AX', '')
    for k, (u, v, nm) in enumerate(points):
        s += dot(*a.P(u, v), 13, BLUE)
        dx, dy = (lab_off[k] if lab_off else (18 if u >= 0 else -18, -18))
        s += T(a.X(u) + dx, a.Y(v) + dy, nm, 32, 'start' if dx > 0 else 'end', BLUE)
    return a, s


def fig_ex1_const():
    a = Ax(70, 50, 320, 320, (-1.6, 1.6), (-1.6, 1.6))
    ex = line(*a.P(0, 0), *a.P(1, 1), RED, 3, arrow=True) + T(a.X(1) + 16, a.Y(.45), '‖s̄_1‖ = √2', 28, 'start', RED)
    ex += line(*a.P(-1, -1), *a.P(1, 1), GREEN, 2.5, dash='10 7') + T(a.X(-.3), a.Y(.2), 'd_{14}', 28, 'end', GREEN)
    for u, v in [(1, 1), (-1, 1), (1, -1), (-1, -1)]:
        # guides stop 52 px short of the axes so they miss the tick labels
        sy = 1 if v < 0 else -1
        sx = 1 if u > 0 else -1
        ex += line(*a.P(u, v), a.X(u), a.Y(0) + sy * 52, GREY, 2, '6 6') + line(*a.P(u, v), a.X(0) + sx * 52, a.Y(v), GREY, 2, '6 6')
    _, s = constellation([(1, 1, 's̄_1'), (1, -1, 's̄_2'), (-1, 1, 's̄_3'), (-1, -1, 's̄_4')], extra=ex,
                         lab_off=[(16, -16), (16, 40), (-16, -16), (-16, 40)])
    return svg(540, 440, 'Constellation of Example 1: points (1,1), (1,−1), (−1,1), (−1,−1); the energy of s1 is the squared length 2; d14 joins s1 and s4', s, top=-10)


def fig_qpsk():
    _, s = constellation([(-1, 1, 's̄_1'), (1, 1, 's̄_2'), (-1, -1, 's̄_3'), (1, -1, 's̄_4')],
                         lab_off=[(-16, -16), (16, -16), (-16, 40), (16, 40)])
    return svg(470, 440, 'QPSK constellation: s1 at (−1, 1), s2 at (1, 1), s3 at (−1, −1), s4 at (1, −1)', s, top=-10)


def fig_projection():
    a = Ax(80, 40, 420, 280, (0, 2.3), (-.2, 2.3))
    s = a.axes('t', '', [(1, '1'), (2, '2')], [(.5, '1/2'), (1.5, '3/2'), (2, '2')])
    s += a.curve(lambda t: t, 0, 2, 2, BLUE) + T(a.X(1.95) + 4, a.Y(2) - 8, 'x(t)', 30, 'end', BLUE)
    s += path([a.P(0, 0), a.P(0, .5), a.P(1, .5), a.P(1, 1.5), a.P(2, 1.5), a.P(2, 0)], RED, 4, dash='12 7')
    s += T(a.X(1.55), a.Y(1.5) + 36, 'x̂(t)', 30, 'middle', RED)
    return svg(600, 360, 'The ramp x(t) = t on 0 to 2 in blue and its projection, the staircase 1/2 then 3/2, dashed red', s, style='width:450px;height:270px')


# ---------- slides ----------
def build():
    out = []
    A = out.append
    A('''<section class="slide cover" data-p="">
 <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center">
  <div>
   <p class="cv-eb">EE 413 &nbsp;•&nbsp; Digital Communications</p>
   <svg width="200" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 52px"><rect width="200" height="8" fill="#C8102E"/></svg>
   <p class="cv-ch">CHAPTER 9A</p>
   <p class="cv-t" style="margin-top:18px">Signal Space and<br>Optimum Receivers</p>
  </div>
  <p class="bignum">9A</p>
 </div>
 <div class="cv-band"><p><b>Dr. Huseyin Ugur Yildiz</b> &nbsp;·&nbsp; Bandpass transmission of digital signals, part A</p></div>
 <aside>Cover of the Chapter 9A deck.</aside>
</section>
''')
    toc = ['Why Signal Space', 'Vectors and Orthonormal Bases', 'Constellation, Energy and Distance', 'Gram–Schmidt Procedure',
           'Optimum Receiver in AWGN', 'MAP, ML and Minimum-Distance Rules', 'Receiver Structures', 'Decision Regions',
           'Error Probability from Decision Regions', 'Union Bound']
    c1 = ''.join(f'<p><b>{k + 1}</b>{t}</p>' for k, t in enumerate(toc[:5]))
    c2 = ''.join(f'<p><b>{k + 6}</b>{t}</p>' for k, t in enumerate(toc[5:]))
    A(slide('Contents', 'What this chapter covers',
            f'<div class="toc" style="display:grid;grid-template-columns:1fr 1fr;gap:0 80px"><div>{c1}</div><div>{c2}</div></div>',
            note='Sections of Chapter 9A.'))

    # ===== Section 1 =====
    A(opener(1, S1, ['Two waveforms for one bit', 'Baseband and bandpass', 'Three forms of a bandpass signal'],
             'Motivation: binary waveforms that one basis function cannot describe; bandpass signal forms.'))
    A(slide(S1, 'Two waveforms for one bit', f'''
  <div style="display:grid;grid-template-columns:980px 1fr;gap:40px;align-items:center">
   <div>{lead('Bit “0” is sent as $s_0(t)$ and bit “1” as $s_1(t)$, each lasting $T$ seconds.')}
    <div style="margin-top:20px">{fig_two_waves()}</div></div>
   <div>
    {step(1, r"\begin{aligned}&\int_0^T s_0(t)s_1(t)\,dt\\&\quad=\tfrac{A^2T}{4}(-1+1-1+1)=0\end{aligned}", 'four quarters of the bit; the signs of the products alternate', 36, 0)}
    {step(2, r"s_1(t)\neq c\,s_0(t)\ \text{for every } c", 'the two waveforms are orthogonal, so neither is a scaled copy of the other', 40)}
   </div>
  </div>
  <div class="f" style="margin-top:30px">{tbox('Question', lead('One basis function $\\psi(t)$ cannot describe both waveforms. What are the decision variables, where is the optimum threshold, and what is the error probability?', 'font-size:36px'))}</div>''',
            note='Two orthogonal binary waveforms. A one-dimensional description (Chapter 8) is not enough.'))
    A(slide(S1, 'Two matched filters', f'''
  <div style="display:grid;grid-template-columns:800px 1fr;gap:60px;align-items:center">
   <div>{fig_two_mf()}</div>
   <div>{ul(['Chapter 8: a filter matched to a pulse gives the largest SNR at its output.',
            'Here we use one matched filter per waveform, so the receiver has <b>two outputs</b>.',
            'We need a way to see both outputs at once: a picture of the signals as <b>points</b>.'], 38)}</div>
  </div>
  <div class="f" style="margin-top:36px">{tbox('Idea', lead('Signal space: write every waveform as a vector of a few numbers. Energy becomes squared length, and the effect of noise becomes a distance problem.', 'font-size:36px'))}</div>''',
            note='Recall from Chapter 8: the matched filter maximises the output SNR at the sampling instant.'))
    A(slide(S1, 'Baseband and bandpass signals', f'''
  {ul(['A <span class="term">baseband</span> signal is the message as the source produces it. Its spectrum sits near $f=0$.',
       'A <span class="term">bandpass</span> (passband) signal is the message after it modulates a carrier of frequency $f_c$. Its bandwidth is usually small compared with $f_c$.'], 40)}
  <div class="f" style="margin-top:24px">{tbox('Form 1 · magnitude and phase', M(r"s(t)=\underbrace{a(t)}_{\B{\text{magnitude}}}\cos\!\big(2\pi f_ct+\underbrace{\theta(t)}_{\B{\text{phase}}}\big)", 48))}</div>
  <div class="f" style="margin-top:24px">{lead('Two more forms follow from this one by a trigonometric identity and by Euler’s formula.', 'font-size:38px')}</div>''',
            note='Bandpass signal: carrier frequency much larger than the bandwidth.'))
    A(slide(S1, 'Quadrature and complex-envelope forms', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:60px">
   <div>
    {sub('Form 2 · quadrature')}
    {step(1, r"\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta", 'identity, with $\\alpha=2\\pi f_ct$ and $\\beta=\\theta(t)$', 38, 10)}
    {step(2, r"s(t)=\R{x_I(t)}\cos(2\pi f_ct)-\R{x_Q(t)}\sin(2\pi f_ct)", 'multiply by $a(t)$', 38)}
    {step(3, r"\begin{aligned}x_I&=a\cos\theta,\quad x_Q=a\sin\theta\\ a&=\sqrt{x_I^2+x_Q^2},\quad \theta=\angle(x_I+jx_Q)\end{aligned}", 'in-phase and quadrature components, and back', 38)}
   </div>
   <div>
    {sub('Form 3 · complex envelope')}
    {step(4, r"\tilde x(t)=x_I(t)+j\,x_Q(t)", 'complex envelope of $s(t)$', 38, 10)}
    {step(5, r"\begin{aligned}\tilde x\,e^{j2\pi f_ct}&=(x_I+jx_Q)(\cos+j\sin)\\ \operatorname{Re}\{\cdot\}&=x_I\cos-x_Q\sin\end{aligned}", "Euler's formula, keep the real part", 38)}
    {step(6, r"s(t)=\R{\operatorname{Re}\{\tilde x(t)\,e^{j2\pi f_ct}\}}", 'same signal as forms 1 and 2', 38)}
   </div>
  </div>''', note='The three forms describe the same bandpass signal. Signal space, next, is a more convenient way to study modulation schemes.'))
    A(example(S1, 'One bandpass signal in three forms', 'Extra example', 'EXTRA EXAMPLE',
              'A bandpass signal is $s(t)=3\\cos(2\\pi f_ct)-4\\sin(2\\pi f_ct)$.',
              [('a', 'Find $x_I$, $x_Q$ and the complex envelope.'), ('b', 'Write $s(t)$ in magnitude–phase form and check it.')], 'ab', 'SOLUTION',
              step(1, r"x_I=3,\qquad x_Q=4", 'match with $x_I\\cos-x_Q\\sin$: the minus sign belongs to the form', 42, 0)
              + step(2, r"\tilde x=3+j4", '$x_I+jx_Q$', 42)
              + step(3, r"a=\sqrt{3^2+4^2}=\R{5},\quad \theta=\tan^{-1}\tfrac43=\R{53.13^\circ}", '$x_I>0$ and $x_Q>0$, so the angle is in the first quadrant', 42)
              + step(4, r"5\cos 53.13^\circ=3.00\ \checkmark,\quad 5\sin 53.13^\circ=4.00\ \checkmark", 'check: $s(t)=5\\cos(2\\pi f_ct+53.13^\\circ)$', 42),
              'Extra example, added.', panel_w=560))
    A(example(S1, 'The quadrant of the phase', 'Extra example', 'EXTRA EXAMPLE',
              'A bandpass signal is $s(t)=-\\cos(2\\pi f_ct)-\\sqrt3\\,\\sin(2\\pi f_ct)$.',
              [('a', 'Find $a$ and $\\theta$.'), ('b', 'Check the result.')], 'ab', 'SOLUTION',
              step(1, r"x_I=-1,\qquad x_Q=\sqrt3", 'match with $x_I\\cos-x_Q\\sin$', 36, 0)
              + step(2, r"a=\sqrt{1+3}=\R{2}", 'magnitude', 36)
              + step(3, r"\tan^{-1}\tfrac{\sqrt3}{-1}=-60^\circ\ \text{(wrong quadrant)}", '$x_I<0$: the calculator angle points the wrong way', 36)
              + step(4, r"\theta=180^\circ-60^\circ=\R{120^\circ}", '$x_I+jx_Q$ lies in the second quadrant', 36)
              + step(5, r"2\cos120^\circ=-1\ \checkmark,\quad 2\sin120^\circ=\sqrt3\ \checkmark", 'check against $x_I$ and $x_Q$', 36),
              'Extra example, added.'))
    A(summary(S1, 'Why signal space',
              [('Orthogonal waveforms', r"s_0,s_1\neq0,\ \int_0^T s_0(t)s_1(t)\,dt=0\Rightarrow N=2"),
               ('Magnitude–phase', r"s=a\cos(2\pi f_ct+\theta)"),
               ('Quadrature', r"s=x_I\cos(2\pi f_ct)-x_Q\sin(2\pi f_ct)"),
               ('Complex envelope', r"s=\operatorname{Re}\{(x_I+jx_Q)e^{j2\pi f_ct}\}")],
              'take $\\theta=\\tan^{-1}(x_Q/x_I)$ when $x_I<0$; add $180^\\circ$, since the angle of $x_I+jx_Q$ sets the quadrant.',
              'Summary of section 1.'))

    # ===== Section 2 =====
    A(opener(2, S2, ['Inner product and norm', 'Orthonormal functions', 'Projection', 'Synthesizer and analyzer'],
             'Vectors, orthonormal bases, projection of a signal, basis of a signal set, Example 1.'))
    A(slide(S2, 'Vectors in an $N$-dimensional space', f'''
  <div style="display:grid;grid-template-columns:1fr 620px;gap:40px;align-items:center">
   <div>
    {lead('Take $N$ orthonormal basis vectors $\\bar e_1,\\dots,\\bar e_N$. Any vector is a weighted sum of them:', 'font-size:38px')}
    {M(r"\bar a=\sum_{i=1}^{N}a_i\bar e_i\ \longrightarrow\ \bar a=(a_1,a_2,\dots,a_N)", 44, style='margin:12px 0 18px 30px')}
    {lead('<span class="term">Dimension</span> $N$: the smallest number of vectors that can describe every vector of the space.', 'font-size:36px')}
    <div class="f" style="margin-top:20px">{M(r"\begin{aligned}\text{inner product: }&\ \bar a\cdot\bar b=\sum_{i=1}^N a_ib_i\\ \text{norm: }&\ \lVert\bar a\rVert=\sqrt{\bar a\cdot\bar a}=\sqrt{\textstyle\sum_i a_i^2}\end{aligned}", 42, style='margin-left:30px')}</div>
    <div class="f" style="margin-top:16px">{lead('$\\bar a$ and $\\bar b$ are <span class="term">orthogonal</span> if $\\bar a\\cdot\\bar b=0$.', 'font-size:38px')}</div>
   </div>
   <div class="f">{fig_vec2d()}{ann('$(3)(-1)+(1)(3)=0$: a right angle', 'text-align:center')}</div>
  </div>''', note='Vector space basics, recalled.'))
    A(slide(S2, 'Orthonormal basis vectors', f'''
  {lead('A set of vectors is <span class="term">orthonormal</span> if the vectors are mutually orthogonal and each has unit norm.', 'font-size:40px')}
  <div class="f" style="margin-top:30px">{tbox('Basis vectors $\\{\\bar e_1,\\dots,\\bar e_N\\}$ are chosen so that', ul([
      'every vector $\\bar a$ is a linear combination of them;',
      'each is orthogonal to all others: $\\bar e_i\\cdot\\bar e_j=0$ for $i\\neq j$;',
      'each is normalized: $\\lVert\\bar e_i\\rVert=1$.'], 38))}</div>
  <div class="f" style="margin-top:30px">{lead('A set with all three properties is a <span class="term">complete orthonormal basis</span>.', 'font-size:40px')}</div>''',
            note='Orthonormal basis of a vector space.'))
    A(slide(S2, 'Orthonormal functions', f'''
  {lead('Signals behave like vectors once the inner product is an integral. A set $\\{\\psi_k(t)\\}_{k=1}^N$ is <span class="term">orthogonal</span> if', 'font-size:40px')}
  {M(r"\int_{-\infty}^{\infty}\psi_j(t)\,\psi_k(t)\,dt=\begin{cases}c_j, & j=k\\ 0, & j\neq k\end{cases}", 50, 'result', 'margin:20px 0 0;display:inline-block')}
  {ann('$j\\neq k$: the inner product is zero, as for two vectors at 90°', 'margin:10px 0 0')}
  <div class="f" style="margin-top:30px">{lead('If every $c_j=1$, the set is <span class="term">orthonormal</span>: each basis function has <b>unit energy</b>,', 'font-size:40px')}
   {M(r"\int_{-\infty}^{\infty}\psi_k^2(t)\,dt=1 .", 46, style='margin:14px 0 0 30px')}</div>''',
            note='Orthogonal and orthonormal sets of functions.'))
    A(slide(S2, 'Projection of a signal onto the basis', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:start">
   <div>
    {lead('Suppose $x(t)$ can be written with an orthonormal basis:', 'font-size:38px')}
    {M(r"x(t)=\sum_{k=1}^N x_k\psi_k(t)", 44, 'result', 'margin-top:16px;display:inline-block')}
    {M(r"\bar x=(x_1,\dots,x_N)", 42, style='margin:14px 0 0 30px')}
    {lead('$x_k$ is the <span class="term">projection</span> of $x(t)$ on $\\psi_k(t)$. How do we find it?', 'font-size:36px;margin-top:22px')}
   </div>
   <div>
    {step(1, r"\int x(t)\,\psi_j(t)\,dt=\int\Big(\sum_k x_k\psi_k(t)\Big)\psi_j(t)\,dt", 'multiply both sides by $\\psi_j(t)$ and integrate', 34, 0)}
    {step(2, r"=\sum_k x_k\underbrace{\int\psi_k(t)\psi_j(t)\,dt}_{\B{1\ \text{if}\ k=j,\ 0\ \text{else}}}", 'swap the sum and the integral', 40)}
    {step(3, r"\R{x_j=\int_{-\infty}^{\infty}x(t)\,\psi_j(t)\,dt}", 'only the term $k=j$ survives (orthonormality)', 42)}
   </div>
  </div>''', note='Derivation of the projection formula, added.'))
    A(slide(S2, 'Key property: inner products carry over', f'''
  {lead('Let $x(t)=\\sum_k x_k\\psi_k(t)$ and $y(t)=\\sum_j y_j\\psi_j(t)$ with the same orthonormal basis. Then the integral of their product equals the inner product of their vectors.', 'font-size:31px')}
  {step(1, r"\int x(t)y(t)\,dt=\int\Big(\sum_{k=1}^N x_k\psi_k(t)\Big)\Big(\sum_{j=1}^N y_j\psi_j(t)\Big)dt", 'substitute both expansions', 33)}
  {step(2, r"=\sum_{k=1}^N\sum_{j=1}^N x_ky_j\underbrace{\int\psi_k(t)\psi_j(t)\,dt}_{\B{1\ \text{if}\ j=k,\ 0\ \text{else}}}", 'move the constants out of the integral', 33)}
  {step(3, r"=\sum_{k=1}^N x_ky_k=\R{\bar x\cdot\bar y}", 'only $j=k$ survives', 35)}''',
            note='Key property: the time-domain inner product equals the vector inner product.'))
    A(slide(S2, 'Energy is the squared length', f'''
  {lead('Put $y(t)=x(t)$ in the key property.', 'font-size:35px')}
  {step(1, r"E_x=\int_{-\infty}^{\infty}x^2(t)\,dt", 'energy of a real signal', 36)}
  {step(2, r"=\bar x\cdot\bar x", 'key property with $y=x$', 36)}
  {step(3, r"=\sum_{k=1}^N x_k^2=\R{\lVert\bar x\rVert^2}", 'definition of the norm', 36)}
  <div class="f" style="margin-top:18px">{tbox('Meaning', lead('An integral over time becomes a sum of $N$ squares. We compute energies from coordinates, not from waveforms.', 'font-size:32px'))}</div>''',
            note='Energy equals the squared norm of the signal vector.'))
    A(slide(S2, 'Basis functions for a signal set', f'''
  {lead('Take $M$ signals (the $M$-ary symbols) $s_i(t)$, $i=1,\\dots,M$, each with finite energy: $\\int s_i^2(t)\\,dt<\\infty$.', 'font-size:38px')}
  <div class="f" style="margin-top:22px">{lead('Each one is a weighted sum of $N$ orthonormal functions:', 'font-size:38px')}
   {M(r"s_i(t)=\sum_{j=1}^{N}s_{ij}\,\psi_j(t),\quad i\in\{1,\dots,M\},\ 0\le t\le T", 46, 'result', 'margin-top:14px;display:inline-block')}</div>
  <div class="f" style="margin-top:22px">{M(r"s_{ij}=\int_0^T s_i(t)\,\psi_j(t)\,dt,\qquad \bar s_i=(s_{i1},s_{i2},\dots,s_{iN})", 44)}
   {ann('coordinates by the projection formula; the integral runs over one symbol interval')}</div>
  <div class="f" style="margin-top:22px">{lead('$N\\le M$ is the <span class="term">dimension</span> of the signal space. Each signal is now a list of $N$ numbers.', 'font-size:38px')}</div>''',
            note='Signal set, coordinates and dimension.'))
    A(slide(S2, 'Synthesizer and analyzer', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:start">
   <div>{sub('Synthesizer: vector → waveform')}{fig_synth()}
    {ann('transmitter: weight each basis function by a coordinate and add')}</div>
   <div class="f">{sub('Analyzer: waveform → vector')}{fig_analyzer()}
    {ann('receiver: one correlator per basis function gives one coordinate')}</div>
  </div>''', note='Synthesizer and analyzer. Once the basis is built, only N numbers describe each symbol.'))
    A(slide(S2, 'Example 1 · four rectangular waveforms', f'''
  {lead('Determine an orthonormal basis for the signal set below.', 'font-size:40px')}
  <div style="margin-top:20px">{fig_ex1_waves()}</div>
  {ann('all four waveforms are piecewise constant on the intervals $[0,1)$ and $[1,2)$', 'margin-top:12px')}''',
            st='Problem', cls='tint', note='Example 1.'))
    A(slide(S2, 'Example 1 · basis by inspection', f'''
  <div style="display:grid;grid-template-columns:760px 1fr;gap:50px;align-items:start">
   <div>{fig_ex1_basis()}
    {step(1, r"\int\psi_1^2(t)\,dt=\int\psi_2^2(t)\,dt=1", 'each pulse has height 1 and width 1: unit energy', 40, 10)}
    {step(2, r"\int\psi_1(t)\psi_2(t)\,dt=0", 'the two pulses never overlap: orthogonal', 40)}
   </div>
   <div>
    {step(3, r"\begin{aligned}s_1(t)&=\psi_1(t)+\psi_2(t)\\ s_2(t)&=\psi_1(t)-\psi_2(t)\\ s_3(t)&=-\psi_1(t)+\psi_2(t)\\ s_4(t)&=-\psi_1(t)-\psi_2(t)\end{aligned}", 'read each waveform interval by interval', 40, 0)}
    {step(4, r"\begin{aligned}\bar s_1&=(1,1) & \bar s_2&=(1,-1)\\ \bar s_3&=(-1,1) & \bar s_4&=(-1,-1)\end{aligned}", 'coordinates are the weights', 40)}
    {step(5, r"\R{M=4,\quad N=2}", 'four signals live in a two-dimensional space', 42)}
   </div>
  </div>''', st='Solution', cls='tint', note='Example 1, solution.'))
    A(example(S2, 'Inner product and energy two ways', 'Extra example', 'EXTRA EXAMPLE',
              'Use the basis of Example 1. Let $x(t)=2\\psi_1(t)-\\psi_2(t)$ and $y(t)=\\psi_1(t)+3\\psi_2(t)$.',
              [('a', 'Find $\\int x(t)y(t)\\,dt$ from the vectors.'), ('b', 'Check it with the waveforms.'), ('c', 'Find $E_x$ both ways.')], 'abc', 'SOLUTION',
              step(1, r"\bar x\cdot\bar y=(2)(1)+(-1)(3)=\R{-1}", 'key property', 36, 0)
              + step(2, r"\begin{aligned}x&=2,\ y=1 \text{ on } [0,1)\\ x&=-1,\ y=3 \text{ on } [1,2)\end{aligned}", 'read the waveforms from the pulses', 35)
              + step(3, r"\int xy\,dt=(2)(1)(1)+(-1)(3)(1)=-1\ \checkmark", 'height $\\times$ height $\\times$ width, per interval', 35)
              + step(4, r"E_x=2^2+(-1)^2=\R{5}=\int x^2(t)\,dt=4+1\ \checkmark", 'squared length, then the integral', 35),
              'Extra example, added.'))
    A(example(S2, 'A signal outside the span', 'Extra example', 'EXTRA EXAMPLE',
              'Project $x(t)=t$, $0\\le t\\le2$, onto the basis of Example 1.',
              [('a', 'Find $x_1$, $x_2$.'), ('b', 'Compare $\\lVert\\bar x\\rVert^2$ with $E_x$.'), ('c', 'Explain the gap.')], 'abc', 'SOLUTION',
              step(1, r"x_1=\int_0^1 t\,dt=\tfrac12,\quad x_2=\int_1^2 t\,dt=\tfrac32", 'projection formula', 35, 0)
              + step(2, r"\lVert\bar x\rVert^2=\tfrac14+\tfrac94=\tfrac52,\quad E_x=\int_0^2t^2dt=\tfrac83", 'the two numbers differ', 35)
              + step(3, r"\tfrac83-\tfrac52=\tfrac16=\int_0^1(t-\tfrac12)^2dt+\int_1^2(t-\tfrac32)^2dt", 'energy of the residual $x-\\hat x$: $1/12+1/12$', 34)
              + step(4, r"\R{x(t)\notin\text{span}\{\psi_1,\psi_2\}}", 'the projection keeps only the part inside the space', 35),
              'Extra example, added. The residual is orthogonal to both basis functions; the same idea removes most of the noise later.',
              extra_panel=f'<div style="margin-top:20px">{fig_projection()}</div>'))
    A(summary(S2, 'Vectors and orthonormal bases',
              [('Orthonormal', r"\int\psi_j(t)\psi_k(t)\,dt=\begin{cases}1,&j=k\\0,&j\ne k\end{cases}"),
               ('Projection', r"x_k=\int x(t)\psi_k(t)\,dt"),
               ('Key property', r"\int x(t)y(t)\,dt=\bar x\cdot\bar y"),
               ('Energy', r"E_x=\lVert\bar x\rVert^2=\textstyle\sum_k x_k^2")],
              'apply $E_x=\\lVert\\bar x\\rVert^2$ only to a signal inside the span of the basis; outside it, the coordinates miss the residual energy.',
              'Summary of section 2.', gap=8))

    # ===== Section 3 =====
    A(opener(3, S3, ['Constellation diagram', 'Energy from coordinates', 'Euclidean distance', 'QPSK'],
             'Constellation, energy and distance; Example 2 (QPSK).'))
    A(slide(S3, 'Constellation diagram', f'''
  <div style="display:grid;grid-template-columns:1fr 470px;gap:50px;align-items:center">
   <div>
    {lead('A <span class="term">constellation diagram</span> draws a digital modulation scheme in its signal space: one point $\\bar s_i$ per symbol.', 'font-size:40px')}
    <div class="f" style="margin-top:26px">{ul(['Example 1: $\\psi_1(t)$ and $\\psi_2(t)$ are orthogonal, so their axes meet at a right angle.',
       'All four points have the same energy: $\\lVert\\bar s_i\\rVert^2=1^2+1^2=2$.',
       'The distance between two points will decide how often noise confuses them.'], 36)}</div>
   </div>
   <div>{fig_ex1_const()}</div>
  </div>''', note='Constellation of Example 1.'))
    A(slide(S3, 'Energy and squared Euclidean distance', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:56px">
   <div>{sub('Energy of a symbol')}
    {step(1, r"\begin{aligned}E_i&=\int_0^T s_i^2(t)\,dt\\&=\int\Big(\sum_j s_{ij}\psi_j(t)\Big)\Big(\sum_k s_{ik}\psi_k(t)\Big)dt\end{aligned}", 'expand both factors', 36, 10)}
    {step(2, r"\begin{aligned}&=\sum_j\sum_k s_{ij}s_{ik}\int\psi_j(t)\psi_k(t)\,dt\\&=\R{\sum_{j=1}^N s_{ij}^2=\lVert\bar s_i\rVert^2}\end{aligned}", 'orthonormality keeps $j=k$', 36)}
   </div>
   <div>{sub('Distance between two symbols')}
    {step(3, r"s_i(t)-s_k(t)=\sum_j(s_{ij}-s_{kj})\psi_j(t)", 'the difference has the vector $\\bar s_i-\\bar s_k$', 36, 10)}
    {step(4, r"d_{ik}^2=\int(s_i(t)-s_k(t))^2dt=\R{\lVert\bar s_i-\bar s_k\rVert^2}", 'energy result applied to the difference', 36)}
    {step(5, r"d_{14}^2=(1+1)^2+(1+1)^2=8", 'Example 1: $\\bar s_1=(1,1)$, $\\bar s_4=(-1,-1)$', 36)}
   </div>
  </div>''', note='Energy (the squared L2 norm) and squared Euclidean distance, derived.'))
    A(slide(S3, 'Example 2 · four carrier waveforms', f'''
  {lead('For $0\\le t\\le T$, with $f_cT$ an integer, consider', 'font-size:40px')}
  {M(r"\begin{aligned}s_1(t)&=-\sqrt{2/T}\cos(2\pi f_ct)+\sqrt{2/T}\sin(2\pi f_ct)\\ s_2(t)&=\phantom{-}\sqrt{2/T}\cos(2\pi f_ct)+\sqrt{2/T}\sin(2\pi f_ct)\\ s_3(t)&=-\sqrt{2/T}\cos(2\pi f_ct)-\sqrt{2/T}\sin(2\pi f_ct)\\ s_4(t)&=\phantom{-}\sqrt{2/T}\cos(2\pi f_ct)-\sqrt{2/T}\sin(2\pi f_ct)\end{aligned}", 46, style='margin:22px 0 0 40px')}
  {lead('Determine the orthonormal basis and plot the signal constellation.', 'font-size:40px;margin-top:26px')}''',
            st='Problem', cls='tint', note='Example 2.'))
    A(slide(S3, 'Example 2 · the basis is orthogonal', f'''
  {lead('By inspection: $\\psi_1(t)=\\sqrt{2/T}\\cos(2\\pi f_ct)$ and $\\psi_2(t)=\\sqrt{2/T}\\sin(2\\pi f_ct)$ on $0\\le t\\le T$.', 'font-size:34px')}
  {step(1, r"\int_0^T\psi_1(t)\psi_2(t)\,dt=\frac2T\int_0^T\cos(2\pi f_ct)\sin(2\pi f_ct)\,dt", 'substitute', 36)}
  {step(2, r"=\frac2T\int_0^T\tfrac12\big[\sin(4\pi f_ct)+\sin 0\big]dt", '$\\sin A\\cos B=\\tfrac12[\\sin(A+B)+\\sin(A-B)]$', 36, 16)}
  {step(3, r"=\frac1T\Big[\frac{-\cos(4\pi f_ct)}{4\pi f_c}\Big]_0^T=\frac{1-\cos(4\pi f_cT)}{4\pi f_cT}", 'antiderivative of sin, evaluated at both limits', 36, 16)}
  {step(4, r"=\R{0}", '$f_cT$ is an integer, so $\\cos(4\\pi f_cT)=1$', 36, 16)}''',
            st='Solution (1/2)', cls='tint', note='Example 2: orthogonality of the two carriers.'))
    A(slide(S3, 'Example 2 · unit energy and constellation', f'''
  <div style="display:grid;grid-template-columns:1fr 470px;gap:40px;align-items:start">
   <div>
    {step(5, r"\int_0^T\psi_1^2(t)dt=\frac2T\int_0^T\tfrac12\big[1+\cos(4\pi f_ct)\big]dt", '$\\cos^2x=\\tfrac12(1+\\cos 2x)$', 40, 0)}
    {step(6, r"=1+\frac{\sin(4\pi f_cT)}{4\pi f_cT}=\R{1}", '$\\sin(4\\pi f_cT)=0$ for integer $f_cT$; $\\psi_2$ the same way with $\\sin^2x=\\tfrac12(1-\\cos 2x)$', 40)}
    {step(7, r"\begin{aligned}\bar s_1&=(-1,1) & \bar s_2&=(1,1)\\ \bar s_3&=(-1,-1) & \bar s_4&=(1,-1)\end{aligned}", 'read the weights of $\\psi_1$ and $\\psi_2$', 40)}
    {ann('$N=2$, $M=4$: quadrature phase-shift keying (QPSK), used in many wireless links', 'margin-top:16px')}
   </div>
   <div class="f">{fig_qpsk()}</div>
  </div>''', st='Solution (2/2)', cls='tint', note='Example 2: unit energy, vectors and the QPSK constellation.'))
    A(slide(S3, 'Same geometry, different waveforms', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:56px">
   {card('Example 1', lead('rectangular pulses on $[0,2]$; points $(\\pm1,\\pm1)$', 'font-size:36px'))}
   {card('Example 2', lead('carriers $\\cos$ and $\\sin$ on $[0,T]$; points $(\\pm1,\\pm1)$', 'font-size:36px'))}
  </div>
  <div class="f" style="margin-top:36px">{ul(['Two entirely different signal sets can have the <b>same geometric representation</b>.',
     'The geometry sets the <b>performance</b>: with ML detection in AWGN of a given $N_0$, each pair of points at the same distance has the same pairwise error probability.',
     'The geometry also sets the <b>receiver structure</b>; only the basis functions inside it, and which signal sits at which point, change.'], 40)}</div>''',
            note='Remarks: performance and receiver structure depend on the geometry.'))
    A(example(S3, 'Distances in QPSK', 'Extra example', 'EXTRA EXAMPLE',
              'Use the QPSK set of Example 2.',
              [('a', 'Find $d_{12}$, $d_{13}$, $d_{14}$ and $d_{\\min}$.'), ('b', 'Check $d_{12}$ with the waveforms.')], 'ab', 'SOLUTION',
              step(1, r"d_{12}=\lVert(-2,0)\rVert=2,\quad d_{13}=\lVert(0,2)\rVert=2", 'subtract the vectors', 40, 0)
              + step(2, r"d_{14}=\lVert(-2,2)\rVert=2\sqrt2,\qquad \R{d_{\min}=2}", 'the diagonal pair is farthest', 40)
              + step(3, r"s_1(t)-s_2(t)=-2\sqrt{2/T}\cos(2\pi f_ct)=-2\psi_1(t)", 'the sine parts cancel', 40)
              + step(4, r"\int_0^T(s_1(t)-s_2(t))^2dt=4\int_0^T\psi_1^2(t)\,dt=4=d_{12}^2\ \checkmark", 'unit energy of $\\psi_1$', 38),
              'Extra example, added.', panel_w=560))
    A(example(S3, 'Average energy of an unequal-energy set', 'Extra example', 'EXTRA EXAMPLE',
              'Four equally likely points: $(1,0),\\ (-1,0),\\ (0,2),\\ (0,-2)$.',
              [('a', 'Find each energy and the average energy $E_s$.'), ('b', 'Find $d_{\\min}$.')], 'ab', 'SOLUTION',
              step(1, r"E=1,\ 1,\ 4,\ 4", 'squared length of each point', 42, 0)
              + step(2, r"E_s=\tfrac14(1+1+4+4)=\R{2.5}", 'average over equally likely symbols', 42)
              + step(3, r"\lVert(1,0)-(0,2)\rVert=\sqrt5,\quad \lVert(1,0)-(-1,0)\rVert=2", 'the closest pair lies on the $\\psi_1$ axis', 42)
              + step(4, r"\R{d_{\min}=2}\ \ (\text{the pair }(0,\pm2)\text{ is }4\text{ apart})", 'compare all three kinds of pair', 42),
              'Extra example, added.', panel_w=560))
    A(summary(S3, 'Constellation, energy and distance',
              [('Energy', r"E_i=\lVert\bar s_i\rVert^2=\textstyle\sum_j s_{ij}^2"),
               ('Distance', r"d_{ik}^2=\int(s_i(t)-s_k(t))^2dt=\lVert\bar s_i-\bar s_k\rVert^2"),
               ('QPSK basis', r"\psi_{1,2}(t)=\sqrt{2/T}\,\{\cos,\sin\}(2\pi f_ct)"),
               ('Condition', r"f_cT\in\mathbb Z\ \Rightarrow\ \text{orthonormal}")],
              'drop the factor $\\sqrt{2/T}$ from $\\psi_k$; each basis function then has energy $T/2$, not 1, and every correlator output is scaled by $\\sqrt{T/2}$.',
              'Summary of section 3.'))
    return out
