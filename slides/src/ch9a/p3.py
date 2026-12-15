"""Part 3: sections 6-7 (MAP, ML and minimum-distance rules; receiver structures)."""
from lib import *

S6, S7 = 'MAP, ML and Minimum-Distance Rules', 'Receiver Structures'


def fig_distance():
    a = Ax(70, 40, 400, 320, (-.2, 3.2), (-.2, 2.6))
    s = a.axes('ψ_1', 'ψ_2', (), ())
    r, si = (1.0, 2.2), (2.6, 1.0)
    s += line(*a.P(0, 0), *a.P(*r), RED, 4, arrow=True) + T(a.X(.4), a.Y(1.2), 'r̄', 32, 'end', RED)
    s += line(*a.P(0, 0), *a.P(*si), BLUE, 4, arrow=True) + T(a.X(1.6), a.Y(.45) + 30, 's̄_i', 32, 'middle', BLUE)
    s += path([a.P(*r), a.P(*si), a.P(si[0], r[1])], GREY, 2, fill='#F6E3A1', close=True)
    s += line(*a.P(*r), *a.P(*si), GREEN, 4) + T(a.X(1.8) - 14, a.Y(1.38) - 10, 'D', 30, 'end', GREEN)
    s += T(a.X(1.8), a.Y(2.2) - 12, 's_{i1} − r_1', 26, 'middle', INK) + T(a.X(2.6) + 10, a.Y(1.65), 'r_2 − s_{i2}', 26, 'start', INK)
    s += dot(*a.P(*r), 10, RED) + dot(*a.P(*si), 10)
    return svg(620, 430, 'Received point r and message point s_i; the green side D of the right triangle is their distance, with legs s_i1 − r1 and r2 − s_i2', s, top=-30)


def fig_min_dist(r=(0.3, -0.8)):
    a = Ax(60, 40, 260, 260, (-1.6, 1.6), (-1.6, 1.6))
    s = a.axes('ψ_1', 'ψ_2', [(1, '1'), (-1, '−1')], [(1, '1'), (-1, '−1')])
    pts = [(1, 1, 's̄_1'), (1, -1, 's̄_2'), (-1, 1, 's̄_3'), (-1, -1, 's̄_4')]
    for u, v, nm in pts:
        s += line(*a.P(*r), *a.P(u, v), GREEN if nm == 's̄_2' else PALE, 4 if nm == 's̄_2' else 2.5, dash=None if nm == 's̄_2' else '8 6')
    for u, v, nm in pts:
        s += dot(*a.P(u, v), 13) + T(a.X(u) + (16 if u > 0 else -16), a.Y(v) - 18, nm, 30, 'start' if u > 0 else 'end', BLUE)
    s += dot(*a.P(*r), 11, RED) + T(a.X(r[0]) - 14, a.Y(r[1]) + 6, 'r̄', 32, 'end', RED)
    return svg(400, 350, 'Received point r = (0.3, −0.8) and the four points of Example 1; the shortest distance (green) is to s2', s, top=-10, style='width:320px;height:280px')


def fig_five():
    """Five minimum-distance decisions for four points on the axes."""
    pts = [(1, 0, 's̄_1'), (0, 1, 's̄_2'), (-1, 0, 's̄_3'), (0, -1, 's̄_4')]
    obs = [((0.25, 0.85), 'ŝ = s_2'), ((-0.7, 0.35), 'ŝ = s_3'), ((0.7, -0.15), 'ŝ = s_1'), ((-0.25, -0.75), 'ŝ = s_4'), ((0, 0), 'tie: any of the four')]
    s = ''
    for k, (r, res) in enumerate(obs):
        a = Ax(20 + 330 * k, 30, 260, 260, (-1.4, 1.4), (-1.4, 1.4))
        s += a.axes('ψ_1', 'ψ_2', (), (), size=22, lsize=24, ext=14)
        for u, v, nm in pts:
            s += dot(*a.P(u, v), 9) + T(a.X(u) + (14 if u >= 0 else -14), a.Y(v) + (-12 if v >= 0 else 30), nm, 22, 'start' if u >= 0 else 'end', BLUE)
        s += dot(*a.P(*r), 8, RED) + T(a.X(r[0]) - 12 if r[1] < -.5 else a.X(r[0]) + 12, a.Y(r[1]) + 24, 'r̄', 24, 'end' if r[1] < -.5 else 'start', RED)
        s += T(a.X(0), 340, res, 26, 'middle', RED, weight=600)
    return svg(1660, 360, 'Four points on the axes and five received points; each decision is the closest point; at the origin all four distances are 1, a tie', s)


def fig_method(kind, ref=None, comp=None, bias=None, outl=None):
    """Generic MAP receiver; kind 1: basis correlators + compute r.s_i; kind 2: correlate with s_i; kind 3: matched filters s_i(T - t)."""
    s = line(20, 200, 60, 200) + T(20, 186, 'r(t)', 28, 'start') + line(60, 60, 60, 340)
    ref = ref or (['ψ_1(t)', 'ψ_N(t)'] if kind == 1 else ['s_1(t)', 's_M(t)'])
    for k, y in enumerate([60, 340]):
        if kind == 3:
            # matched filter, then a sampler at t = T
            s += line(60, y, 120, y, arrow=True)
            s += f'<rect x="120" y="{y - 28}" width="130" height="56" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>' + T(185, y + 9, ['s_1(T − t)', 's_M(T − t)'][k], 22)
            # sampler switch closing at t = T
            s += line(250, y, 266, y) + line(266, y, 290, y - 14) + dot(292, y, 4, INK) + line(292, y, 300, y)
            s += T(280, y - 24, 't = T', 20)
            continue
        s += line(60, y, 110, y, arrow=True) + mult(130, y)
        s += line(130, y - 60, 130, y - 20, arrow=True) + T(130, y - 70, ref[k], 26)
        s += line(150, y, 190, y, arrow=True)
        s += f'<rect x="190" y="{y - 28}" width="110" height="56" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>' + T(245, y + 9, '∫₀ᵀ( )dt', 24)
    if not comp:
        s += T(130, 210, '⋮', 32)
    if kind == 1:
        s += line(300, 60, 360, 60, arrow=True) + line(300, 340, 360, 340, arrow=True)
        s += T(330, 48, 'r_1', 26) + T(330, 328, 'r_N' if not comp else 'r_2', 26)
        s += f'<rect x="360" y="30" width="150" height="340" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
        lines = comp or ['compute', 'r̄ · s̄_i', 'i = 1…M']
        for j, tx in enumerate(lines):
            s += T(435, 209 - 19 * (len(lines) - 1) + 38 * j, tx, 26)
        x0 = 510
    else:
        x0 = 300
    for k, y in enumerate([80, 320]):
        nm = (outl or ['1', 'M'])[k]
        s += line(x0, y, x0 + 80, y, arrow=True) + T(x0 + 40, y - 12, f'r̄·s̄_{nm}', 24) + adder(x0 + 100, y)
        s += line(x0 + 100, y + 60, x0 + 100, y + 20, arrow=True) + T(x0 + 100, y + 84, (bias or [f'a_{nm}'] * 2)[k], 22 if bias else 26)
        s += line(x0 + 120, y, x0 + 180, y, arrow=True)
    s += T(x0 + 100, 210, '⋮', 32)
    s += f'<rect x="{x0 + 180}" y="40" width="130" height="320" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
    s += T(x0 + 245, 180, 'select', 26) + T(x0 + 245, 214, 'the', 26) + T(x0 + 245, 248, 'largest', 26)
    s += line(x0 + 310, 200, x0 + 360, 200, arrow=True) + T(x0 + 368, 210, 'ŝ', 30, 'start')
    w = x0 + 400
    lab_ = 'Method I: correlators with the N basis functions give r1 to rN; a block computes r·s_i; each gets its bias a_i; the largest is selected' if kind == 1 else \
        'Method II: M correlators with the waveforms s_i(t) give r·s_i directly; each gets its bias a_i; the largest is selected'
    if kind == 3:
        lab_ = 'Method II with matched filters: filters s_i(T - t) sampled at t = T give r·s_i; each gets its bias a_i; the largest is selected'
    return svg(w, 470, lab_, s, top=-40)


def fig_ramps():
    s = wave_panel(60, 60, 280, 170, [], (0, 1.3), (-.2, 1.3), 's_1(t)', [(1, 'T')], [(1, 'A')])
    a = Ax(60, 60, 280, 170, (0, 1.3), (-.2, 1.3))
    s += path([a.P(0, 0), a.P(1, 1), a.P(1, 0)], BLUE, 4)
    s += wave_panel(470, 60, 280, 170, [], (0, 1.3), (-.2, 1.3), 's_2(t)', [(1, 'T')], [(1, 'A')])
    b = Ax(470, 60, 280, 170, (0, 1.3), (-.2, 1.3))
    s += path([b.P(0, 0), b.P(0, 1), b.P(1, 0)], RED, 4)
    return svg(840, 280, 'Two ramps on 0 to T: s1 rises from 0 to A; s2 falls from A to 0', s, top=10)


def fig_ml2():
    s = line(20, 160, 70, 160) + T(20, 146, 'r(t)', 28, 'start') + line(70, 60, 70, 260)
    for k, y in enumerate([60, 260]):
        nm = ['1', '2'][k]
        s += line(70, y, 120, y, arrow=True) + mult(140, y)
        s += line(140, y + (-60 if k == 0 else 60), 140, y + (-20 if k == 0 else 20), arrow=True)
        s += T(140, y + (-70 if k == 0 else 92), f's_{nm}(t)', 26)
        s += line(160, y, 200, y, arrow=True)
        s += f'<rect x="200" y="{y - 28}" width="110" height="56" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>' + T(255, y + 9, '∫₀ᵀ( )dt', 24)
        s += line(310, y, 400, y, arrow=True) + T(355, y - 12, f'r̄·s̄_{nm}', 24)
    s += f'<rect x="400" y="30" width="140" height="260" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/>'
    s += T(470, 150, 'select', 26) + T(470, 184, 'the larger', 26)
    s += line(540, 160, 590, 160, arrow=True) + T(598, 170, 'ŝ', 30, 'start')
    return svg(640, 400, 'ML receiver for two equal-energy, equally likely signals: correlate r(t) with s1 and with s2 and pick the larger output', s, top=-40)


def build():
    out = []
    A = out.append
    # ===== Section 6 =====
    A(opener(6, S6, ['Posterior probability', 'MAP rule', 'ML rule', 'Minimum distance'],
             'Decision rules: MAP, ML and minimum-distance detection.'))
    A(slide(S6, 'Aim and the posterior probability', f'''
  {lead('<span class="term">Aim:</span> in each symbol interval, decide which signal was sent from $\\bar r$, so that the probability of an error is as small as possible.', 'font-size:38px')}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:24px">
   <div>{ul(['$P(s_i\\mid\\bar r)$: <span class="term">posterior</span> probability that $s_i$ was sent, given $\\bar r$.',
          '$P(s_i)$: <span class="term">prior</span> probability that $s_i$ is sent.',
          'Example: $P(\\text{“0”}\\mid\\bar r)=0.8$ and $P(\\text{“1”}\\mid\\bar r)=0.2$: “0” is more likely to have been sent.'], 36)}</div>
   <div class="f">{lead('Bayes’ rule; $\\bar r$ is continuous, so it enters through its density:', 'font-size:36px')}
    {M(r"P(s_i\mid\bar r)=\frac{P(s_i)\,f_{\bar r}(\bar r\mid s_i)}{f_{\bar r}(\bar r)}", 50, 'result', 'margin-top:16px;display:inline-block')}
    {ann('$f(\\bar r\\mid s_i)$ is the likelihood function; deciding $s_i$ is wrong with probability $1-P(s_i\\mid\\bar r)$', 'margin-top:10px')}</div>
  </div>''', note='Posterior and prior probabilities; Bayes rule with a density.'))
    A(slide(S6, 'MAP rule', f'''
  {lead('<span class="term">Maximum a posteriori (MAP)</span>: choose the signal with the largest posterior probability.', 'font-size:38px')}
  {step(1, r"\frac{P(s_k)f_{\bar r}(\bar r\mid s_k)}{\cancel{f_{\bar r}(\bar r)}}\ \underset{s_i}{\overset{s_k}{\gtrless}}\ \frac{P(s_i)f_{\bar r}(\bar r\mid s_i)}{\cancel{f_{\bar r}(\bar r)}}\quad\forall i\neq k", 'Bayes rule; the denominator is the same for every signal', 40)}
  {step(2, r"\R{\hat s=\arg\max_{s_i}\ P(s_i)\,f_{\bar r}(\bar r\mid s_i)}", 'MAP rule', 44)}
  <div class="f" style="margin-top:20px">{tbox('Why MAP minimizes the error probability', M(r"P(C)=\int P\big(\hat s(\bar r)\mid\bar r\big)\,f_{\bar r}(\bar r)\,d\bar r", 40)
      + ann('$f(\\bar r)\\ge0$ does not depend on the rule, so $P(C)$ is largest when the integrand is largest at every $\\bar r$: choose the largest posterior'))}</div>''',
            note='MAP rule; optimality shown with the total-probability integral (both sources state it without proof).'))
    A(slide(S6, 'ML rule and the likelihood function', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:56px">
   <div>{sub('Maximum likelihood (ML)')}
    {lead('If $P(s_1)=P(s_2)=\\dots=P(s_M)=1/M$, the prior is the same factor on both sides:', 'font-size:34px')}
    {M(r"\R{f_{\bar r}(\bar r\mid s_k)\ \underset{s_i}{\overset{s_k}{\gtrless}}\ f_{\bar r}(\bar r\mid s_i)}", 44, style='margin-top:14px')}
   </div>
   <div class="f">{sub('Statistics of $r_k$ when $s_i$ is sent')}
    {step(1, r"E[r_k\mid s_i]=s_{ik}+\underbrace{E[n_k]}_{\B{0}}=s_{ik}", '$r_k=s_{ik}+n_k$, and $s_{ik}$ is deterministic', 38, 4)}
    {step(2, r"\mathrm{Var}(r_k\mid s_i)=\mathrm{Var}(n_k)=\frac{N_0}{2}", '$\\mathrm{Var}(X+b)=\\mathrm{Var}(X)$ for a constant $b$', 38)}
   </div>
  </div>
  <div class="f" style="margin-top:20px">{step(3, r"f_{\bar r}(\bar r\mid s_i)=\prod_{k=1}^N\frac{1}{\sqrt{\pi N_0}}e^{-(r_k-s_{ik})^2/N_0}=(\pi N_0)^{-N/2}\exp\!\Big(-\sum_{k=1}^N\frac{(r_k-s_{ik})^2}{N_0}\Big)", 'independent Gaussian coordinates, mean $s_{ik}$, variance $N_0/2$', 38, 0)}</div>''',
            note='ML rule; mean, variance and conditional PDF of the observation vector.'))
    A(slide(S6, 'Log-likelihood and distance', f'''
  <div style="display:grid;grid-template-columns:1fr 620px;gap:30px;align-items:center">
   <div>
    {step(1, r"\ln f_{\bar r}(\bar r\mid s_i)=\underbrace{-\tfrac N2\ln(\pi N_0)}_{\B{\text{same for all } i}}-\frac{1}{N_0}\sum_{k=1}^N(r_k-s_{ik})^2", 'take $\\ln$ of both sides; $\\ln$ is increasing, so the order of the likelihoods is kept', 38, 0)}
    {step(2, r"\sum_{k=1}^N(r_k-s_{ik})^2=\lVert\bar r-\bar s_i\rVert^2=D^2(\bar r,\bar s_i)", 'squared Euclidean distance between $\\bar r$ and $\\bar s_i$', 38)}
    {step(3, r"\R{\ln f_{\bar r}(\bar r\mid s_i)=\text{const}-\frac{1}{N_0}\lVert\bar r-\bar s_i\rVert^2}", 'a larger likelihood means a smaller distance', 38)}
   </div>
   <div class="f">{fig_distance()}</div>
  </div>''', note='Log-likelihood function in terms of the squared distance.'))
    A(slide(S6, 'MAP rule in distance form', f'''
  {step(1, r"\hat s=\arg\max_{s_i}\ \ln\!\big[f_{\bar r}(\bar r\mid s_i)P(s_i)\big]=\arg\max_{s_i}\Big\{-\frac{1}{N_0}\lVert\bar r-\bar s_i\rVert^2+\ln P(s_i)\Big\}", '$\\ln$ of the MAP product; drop the constant term', 40, 0)}
  {step(2, r"\R{\hat s=\arg\min_{s_i}\Big\{\lVert\bar r-\bar s_i\rVert^2-N_0\ln P(s_i)\Big\}}", 'multiply by $-N_0<0$: the $\\arg\\max$ becomes an $\\arg\\min$', 44)}
  {step(3, r"P(s_i)=\tfrac1M\ \Rightarrow\ \R{\hat s=\arg\min_{s_i}\lVert\bar r-\bar s_i\rVert^2}", 'equal priors: $-N_0\\ln(1/M)$ is the same for every $i$ (ML)', 44)}
  <div class="f" style="margin-top:20px">{tbox('Minimum-distance detection', lead('The ML detector chooses the message point <b>closest</b> to the received point.', 'font-size:36px'))}</div>''',
            note='MAP and ML rules as distance rules.'))
    A(slide(S6, 'Minimum distance in pictures', f'''
  {lead('Four equally likely points on the axes; five received points. Each decision is the closest message point.', 'font-size:36px')}
  <div style="margin-top:20px">{fig_five()}</div>
  {ann('the four points lie at distance 1 from the origin, so at the origin all four distances equal 1: a tie. A tie has probability zero, so any of the four may be chosen.', 'margin-top:10px')}''',
            note='Minimum-distance decisions for five received points, including a tie.'))
    A(example(S6, 'MAP and ML disagree', 'Extra example', 'EXTRA EXAMPLE',
              'One dimension: $s_0=-1$, $s_1=+1$, $N_0=1$, $P(s_0)=0.7$, $P(s_1)=0.3$. The receiver observes $r=0.2$.',
              [('a', 'Find the ML decision.'), ('b', 'Find the MAP decision.'), ('c', 'Find the MAP threshold.')], 'abc', 'SOLUTION',
              step(1, r"|r-s_1|=0.8<|r-s_0|=1.2\ \Rightarrow\ \R{\text{ML: } s_1}", 'closest point', 40, 0)
              + step(2, r"\begin{aligned}s_0&:\ 1.44-\ln0.7=1.797\\ s_1&:\ 0.64-\ln0.3=1.844\end{aligned}\ \Rightarrow\ \R{\text{MAP: } s_0}", 'metric $D^2-N_0\\ln P$; the smaller one wins', 40)
              + step(3, r"(r+1)^2-(r-1)^2=4r=\ln\tfrac{0.7}{0.3}\Rightarrow r^*=0.212", 'equal metrics; $r=0.2<0.212$ lies on the $s_0$ side ✓', 38),
              'Extra example, added. ln 0.7 = −0.357, ln 0.3 = −1.204, ln(7/3)/4 = 0.212.', panel_w=560))
    A(example(S6, 'Minimum-distance decision in two dimensions', 'Extra example', 'EXTRA EXAMPLE',
              'Equally likely signals of Example 1: $(1,1)$, $(1,-1)$, $(-1,1)$, $(-1,-1)$. The receiver observes $\\bar r=(0.3,-0.8)$.',
              [('a', 'Find the four squared distances.'), ('b', 'Decide.')], 'ab', 'SOLUTION',
              step(1, r"\begin{aligned}\lVert\bar r-\bar s_1\rVert^2&=0.7^2+1.8^2=3.73\\ \lVert\bar r-\bar s_2\rVert^2&=0.7^2+0.2^2=0.53\\ \lVert\bar r-\bar s_3\rVert^2&=1.3^2+1.8^2=4.93\\ \lVert\bar r-\bar s_4\rVert^2&=1.3^2+0.2^2=1.73\end{aligned}", '$D^2=(r_1-s_{i1})^2+(r_2-s_{i2})^2$', 34, 0)
              + step(2, r"\R{\hat s=s_2}", 'smallest distance; the signs of $r_1$ and $r_2$ point to the same quadrant', 36),
              'Extra example, added.', extra_panel=f'<div style="margin-top:14px">{fig_min_dist()}</div>', panel_w=600))
    A(summary(S6, 'Decision rules',
              [('MAP', r"\hat s=\arg\max P(s_i)f_{\bar r}(\bar r\mid s_i)"),
               ('MAP, distance form', r"\hat s=\arg\min\{\lVert\bar r-\bar s_i\rVert^2-N_0\ln P(s_i)\}"),
               ('ML (equal priors)', r"\hat s=\arg\min\lVert\bar r-\bar s_i\rVert^2"),
               ('Likelihood', r"f_{\bar r}(\bar r\mid s_i)=(\pi N_0)^{-N/2}e^{-\lVert\bar r-\bar s_i\rVert^2/N_0}")],
              'use the closest point when the priors differ; with unequal priors the term $-N_0\\ln P(s_i)$ moves the decision toward the likelier signal.',
              'Summary of section 6.'))

    # ===== Section 7 =====
    A(opener(7, S7, ['Correlation metric', 'Method I', 'Method II', 'Two worked receivers'],
             'Receiver structures from the MAP rule; Examples 4 and 5.'))
    A(slide(S7, 'Expanding the distance', f'''
  {step(1, r"\lVert\bar r-\bar s_i\rVert^2=\sum_k(r_k-s_{ik})^2=\underbrace{\sum_k r_k^2}_{\B{\lVert\bar r\rVert^2}}-2\underbrace{\sum_k r_ks_{ik}}_{\B{\bar r\cdot\bar s_i}}+\underbrace{\sum_k s_{ik}^2}_{\B{\lVert\bar s_i\rVert^2=E_i}}", 'expand the square', 40, 0)}
  {step(2, r"\hat s=\arg\max_{s_i}\Big\{-\lVert\bar r\rVert^2+2\,\bar r\cdot\bar s_i-E_i+N_0\ln P(s_i)\Big\}", 'MAP in distance form, with the sign flipped ($\\arg\\min$ of $-x$ is $\\arg\\max$ of $x$)', 40)}
  {step(3, r"\R{\hat s=\arg\max_{s_i}\Big\{\bar r\cdot\bar s_i+\underbrace{\tfrac{N_0}{2}\ln P(s_i)-\tfrac{E_i}{2}}_{\B{a_i}}\Big\}}", '$\\lVert\\bar r\\rVert^2$ is common to all $M$ decisions: drop it; then divide by 2', 42)}''',
            note='Correlation form of the MAP rule.'))
    A(slide(S7, 'Correlation metric and bias', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px">
   {card('Correlation metric', M(r"\bar r\cdot\bar s_i=\int_0^T r(t)\,s_i(t)\,dt", 40) + ann('key property: $r(t)=\\sum_k r_k\\psi_k(t)+n_0(t)$, and $n_0(t)$ is orthogonal to $s_i(t)$, so $\\int r(t)s_i(t)\\,dt=\\sum_k r_ks_{ik}$'))}
   {card('Bias', M(r"a_i=\frac{N_0}{2}\ln P(s_i)-\frac{E_i}{2}", 40) + ann('energy penalty and prior reward'))}
  </div>
  <div class="f" style="margin-top:30px">{ul(['Select the largest correlation metric plus bias.',
     'Equal energies: $E_i/2$ is common, so it can be ignored.',
     'Equal priors <b>and</b> equal energies: $a_i$ is common, so the receiver picks the largest correlation.'], 38)}</div>''',
            note='Interpretation of the correlation metric and of the bias term.'))
    A(slide(S7, 'Method I · demodulator, then detector', f'''
  <div style="display:grid;grid-template-columns:960px 1fr;gap:40px;align-items:center">
   <div>{fig_method(1)}</div>
   <div>{ul(['<b>Demodulator:</b> $N$ correlators give $\\bar r$.', '<b>Detector:</b> form $\\bar r\\cdot\\bar s_i+a_i$ for every $i$ and select the largest.'], 36)}
    <div class="f" style="margin-top:20px">{tbox('Matched-filter version', lead('A filter $h_k(t)=\\psi_k(T-t)$ sampled at $t=T$ gives the same $r_k$ (Chapter 8).', 'font-size:32px'))}</div></div>
  </div>''', note='Method I: signal demodulator (correlator or matched-filter bank) followed by a detector.'))
    A(slide(S7, 'Method II · integrated demodulator and detector', f'''
  <div style="display:grid;grid-template-columns:760px 1fr;gap:40px;align-items:center">
   <div>{fig_method(2)}</div>
   <div>{ul(['Correlate $r(t)$ with each waveform $s_i(t)$: this gives $\\bar r\\cdot\\bar s_i$ directly.', '$M$ correlators instead of $N$, but no vector arithmetic.'], 36)}
    <div class="f" style="margin-top:20px">{tbox('Same decision', lead('Methods I and II compute the same metric, so they perform identically. Matched filters $s_i(T-t)$ may replace the correlators.', 'font-size:32px'))}</div></div>
  </div>''', note='Method II: one correlator (or matched filter) per signal waveform.'))
    A(slide(S7, 'Matched-filter form of the receivers', f'''
  <div style="display:grid;grid-template-columns:760px 1fr;gap:40px;align-items:center">
   <div>{fig_method(3)}</div>
   <div>
    {step(1, r"y_i(t)=\int r(\tau)\,s_i\big(T-(t-\tau)\big)\,d\tau", 'filter $h_i(t)=s_i(T-t)$: convolution', 36, 0)}
    {step(2, r"y_i(T)=\int_0^T r(\tau)s_i(\tau)\,d\tau=\R{\bar r\cdot\bar s_i}", 'sample at $t=T$: the correlator output', 36)}
    {ann('Method I uses filters $\\psi_k(T-t)$ in the same way to give $r_k$', 'margin-top:14px')}
   </div>
  </div>''', note='Matched-filter bank: same outputs as the correlators at t = T.'))
    A(slide(S7, 'Example 4 · MAP receiver for Example 1', f'''
  {lead('For the four signals of Example 1, with priors $P(s_i)$, determine the optimal MAP receiver.', 'font-size:40px')}
  <div class="f" style="margin-top:24px">
   {step(1, r"E_1=E_2=E_3=E_4=2\ \Rightarrow\ a_i=\tfrac{N_0}{2}\ln P(s_i)-\cancel{\tfrac{E_i}{2}}", 'equal energies: drop $E_i/2$, it is the same for every signal', 42, 0)}
   {step(2, r"\begin{aligned}\bar r\cdot\bar s_1&=r_1+r_2, & \bar r\cdot\bar s_2&=r_1-r_2\\ \bar r\cdot\bar s_3&=-r_1+r_2, & \bar r\cdot\bar s_4&=-r_1-r_2\end{aligned}", '$\\bar r\\cdot\\bar s_i=r_1s_{i1}+r_2s_{i2}$ with $\\bar s_i=(\\pm1,\\pm1)$', 42)}
   {step(3, r"\R{\hat s=\arg\max\big\{\bar r\cdot\bar s_i+\tfrac{N_0}{2}\ln P(s_i)\big\}}", 'choose the largest of the four sums', 42)}
  </div>''', st='Problem and solution', cls='tint', note='Example 4.'))
    A(slide(S7, 'Example 4 · the two receivers', f'''
  <div>{sub('Method I: two correlators')}{lead('Correlate with $\\psi_1$ and $\\psi_2$, then form $\\pm r_1\\pm r_2$:', 'font-size:32px')}
    {M(r"\begin{aligned}\hat s=\arg\max\{&r_1+r_2+\tfrac{N_0}{2}\ln P(s_1),\ r_1-r_2+\tfrac{N_0}{2}\ln P(s_2),\\ &-r_1+r_2+\tfrac{N_0}{2}\ln P(s_3),\ -r_1-r_2+\tfrac{N_0}{2}\ln P(s_4)\}\end{aligned}", 32, style='margin-top:8px')}</div>
  <div style="display:grid;grid-template-columns:1fr;gap:0">
   <div class="f" style="margin-top:18px">{sub('Method II: four correlators')}{lead('Correlate with $s_1(t),\\dots,s_4(t)$ and add $\\tfrac{N_0}{2}\\ln P(s_i)$ to each output.', 'font-size:32px')}
    {ann('two correlators instead of four: Method I uses fewer correlators when $N<M$', 'margin-top:16px')}</div>
  </div>
  <div class="f" style="margin-top:24px">{tbox('Check with the extra example of section 6', lead('Equal priors, $\\bar r=(0.3,-0.8)$: the sums are $-0.5,\\ 1.1,\\ {-}1.1,\\ 0.5$. The largest is $\\bar r\\cdot\\bar s_2=1.1$, so $\\hat s=s_2$, as minimum distance gave.', 'font-size:32px'))}</div>''',
            st='Solution', cls='tint', note='Example 4: receiver structures and a numeric check.'))
    A(slide(S7, 'Example 4 · receiver diagrams', f'''
  <div style="display:grid;grid-template-columns:910px 700px;gap:54px;align-items:start">
   <div>{sub('Method I')}{fig_method(1, ['ψ_1(t)', 'ψ_2(t)'], ['compute', 'r_1 + r_2', 'r_1 − r_2', '−r_1 + r_2', '−r_1 − r_2'], ['(N₀/2) ln P(s_1)', '(N₀/2) ln P(s_4)'], ['1', '4'])}</div>
   <div class="f">{sub('Method II')}{fig_method(2, ['s_1(t)', 's_4(t)'], None, ['(N₀/2) ln P(s_1)', '(N₀/2) ln P(s_4)'], ['1', '4'])}</div>
  </div>
  {ann('equal energies: each bias is $(N_0/2)\\ln P(s_i)$ alone; the dots stand for $s_2$ and $s_3$', 'margin-top:8px')}''',
            st='Solution', cls='tint', note='Example 4: the two MAP receivers drawn out.'))
    A(slide(S7, 'Example 5 · two ramp pulses', f'''
  <div style="display:grid;grid-template-columns:840px 1fr;gap:40px;align-items:center">
   <div>{fig_ramps()}</div>
   <div>{M(r"\begin{aligned}s_1(t)&=\tfrac{A}{T}t,\\ s_2(t)&=A\big(1-\tfrac tT\big),\end{aligned}\quad 0\le t<T", 40)}</div>
  </div>
  {lead('Two equally likely messages are sent over an AWGN channel with PSD $N_0/2$.', 'font-size:38px;margin-top:20px')}
  {ul(['(a) Determine the structure of the optimal receiver.', '(b) Determine the probability of error.'], 38)}''',
            st='Problem', cls='tint', note='Example 5, a textbook-type problem restated.'))
    A(slide(S7, 'Example 5 · energies and the ML receiver', f'''
  <div style="display:grid;grid-template-columns:1fr 640px;gap:30px;align-items:center">
   <div>
    {step(1, r"E_1=\int_0^T\frac{A^2t^2}{T^2}dt=\frac{A^2T}{3},\qquad E_2=\int_0^TA^2\Big(1-\frac tT\Big)^2dt=\frac{A^2T}{3}", 'equal energies', 38, 0)}
    {step(2, r"\int_0^T r(t)s_1(t)\,dt\ \underset{s_2}{\overset{s_1}{\gtrless}}\ \int_0^T r(t)s_2(t)\,dt", 'equal priors and energies: the bias $a_i$ is common, compare correlations', 38)}
    {step(3, r"\R{\int_0^T r(t)\big[s_1(t)-s_2(t)\big]dt\ \underset{s_2}{\overset{s_1}{\gtrless}}\ 0}", 'one correlator with $s_1-s_2$ is enough', 38)}
   </div>
   <div class="f" style="margin-top:120px">{fig_ml2()}</div>
  </div>''', st='Solution (1/4)', cls='tint', note='Example 5: ML receiver.'))
    A(slide(S7, 'Example 5 · the test statistic', f'''
  {step(4, r"\int_0^T r(t)\,(s_1(t)-s_2(t))\,dt=\underbrace{\int_0^T s_1(t)\big(s_1(t)-s_2(t)\big)\,dt}_{\B{\text{signal part}}}+\underbrace{\int_0^T n(t)\,(s_1(t)-s_2(t))\,dt}_{\B{n}}", 'if $s_1$ is sent, $r(t)=s_1(t)+n(t)$', 40, 0)}
  {step(5, r"\int_0^T\frac{At}{T}\Big(\frac{2At}{T}-A\Big)dt=A^2T\int_0^1(2u^2-u)\,du=A^2T\Big(\frac23-\frac12\Big)=\R{\frac{A^2T}{6}}", '$s_1(t)-s_2(t)=2At/T-A$; substitute $u=t/T$, $dt=T\\,du$', 40)}
  {step(6, r"\R{\frac{A^2T}{6}+n\ \underset{s_2}{\overset{s_1}{\gtrless}}\ 0}", 'the receiver decides $s_1$ when this is positive', 42)}''',
            st='Solution (2/4)', cls='tint', note='Example 5: test statistic when s1 is sent.'))
    A(slide(S7, 'Example 5 · noise variance', f'''
  {step(7, r"\sigma_n^2=E[n^2]=\int_0^T\!\!\int_0^T\underbrace{E[n(\tau)n(u)]}_{\B{\frac{N_0}{2}\delta(\tau-u)}}\big[s_1(\tau)-s_2(\tau)\big]\big[s_1(u)-s_2(u)\big]d\tau\,du", '$n$ is zero-mean Gaussian', 38, 0)}
  {step(8, r"=\frac{N_0}{2}\int_0^T\big[s_1(t)-s_2(t)\big]^2dt=\frac{N_0}{2}A^2T\int_0^1(2x-1)^2dx", 'sifting, then $x=t/T$', 40)}
  {step(9, r"=\frac{N_0}{2}\cdot\frac{A^2T}{3}=\R{\frac{N_0A^2T}{6}}", '$\\int_0^1(2x-1)^2\\,dx=1/3$; the same as $N_0E/2$ with $E=\\int(s_1(t)-s_2(t))^2\\,dt$', 40)}''',
            st='Solution (3/4)', cls='tint', note='Example 5: variance of the noise term.'))
    A(slide(S7, 'Example 5 · error probability', f'''
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:44px">
   <div>
    {step(10, r"P(e\mid s_1)=P\Big(n<-\frac{A^2T}{6}\Big)", 'decide $s_2$ when the statistic is negative', 38, 0)}
    {step(11, r"=Q\Big(\frac{A^2T/6}{\sqrt{N_0A^2T/6}}\Big)=\R{Q\Big(\sqrt{\frac{A^2T}{6N_0}}\Big)}", '$P(X<-x)=Q(x/\\sigma)$ for $X\\sim\\mathcal N(0,\\sigma^2)$; simplify', 36)}
   </div>
   <div class="f">
    {step(12, r"\int_0^T s_2(t)\big(s_1(t)-s_2(t)\big)\,dt=-\frac{A^2T}{6}", 'if $s_2$ is sent: $A^2T\\int_0^1(1-u)(2u-1)\\,du$, the sign flips', 36, 0)}
    {step(13, r"P(e\mid s_2)=P\Big(n>\frac{A^2T}{6}\Big)=Q\Big(\sqrt{\frac{A^2T}{6N_0}}\Big)", 'symmetry of the zero-mean Gaussian', 34)}
   </div>
  </div>
  <div class="f" style="margin-top:22px">{M(r"P_e=\tfrac12P(e\mid s_1)+\tfrac12P(e\mid s_2)=\R{Q\Big(\sqrt{\frac{A^2T}{6N_0}}\Big)}", 46, 'result', 'display:inline-block')}{ann('total probability with equal priors 1/2')}</div>''',
            st='Solution (4/4)', cls='tint', note='Example 5: conditional and average error probabilities. The case s2 is completed here.'))
    A(example(S7, 'Example 5 with numbers', 'Extra example', 'EXTRA EXAMPLE',
              'In Example 5 take $A=1$ V, $T=1$ ms and $N_0=10^{-4}$ W/Hz (energies per 1 Ω).',
              [('a', 'Find $P_e$.'), ('b', 'Find $T$ for $P_e=10^{-3}$.'), ('c', 'Check with distance.')], 'abc', 'SOLUTION',
              step(1, r"\frac{A^2T}{6N_0}=\frac{10^{-3}}{6\times10^{-4}}=1.667,\quad P_e=Q(1.291)=\R{0.098}", '$A^2T=10^{-3}\\,\\mathrm{J}$', 38, 0)
              + step(2, r"Q(x)=10^{-3}\Rightarrow x=3.090,\quad T=\frac{6N_0x^2}{A^2}=\R{5.73\ \text{ms}}", 'invert $Q$, then solve $x^2=A^2T/(6N_0)$ for $T$', 38)
              + step(3, r"\begin{aligned}d^2&=\int(s_1(t)-s_2(t))^2dt=\frac{A^2T}{3}\\&\Rightarrow Q\Big(\sqrt{\tfrac{d^2}{2N_0}}\Big)=Q\Big(\sqrt{\tfrac{A^2T}{6N_0}}\Big)\ \checkmark\end{aligned}", 'the same $Q$ argument, from the distance alone (section 9)', 36),
              'Extra example, added. Q(1.291) = 0.0984.', panel_w=520))
    A(example(S7, 'Unequal energies change the bias', 'Extra example', 'EXTRA EXAMPLE',
              'Equally likely, one-dimensional: $\\bar s_1=(1)$, $\\bar s_2=(3)$. The receiver observes $r=1.8$.',
              [('a', 'Decide with the correlation metric plus bias.'), ('b', 'Check with minimum distance.')], 'ab', 'SOLUTION',
              step(1, r"a_1=-\tfrac12,\quad a_2=-\tfrac92", '$a_i=-E_i/2$; the prior term is common', 40, 0)
              + step(2, r"\begin{aligned}r\,s_1+a_1&=1.8-0.5=1.3\\ r\,s_2+a_2&=5.4-4.5=0.9\end{aligned}\ \Rightarrow\ \R{\hat s=s_1}", 'largest metric plus bias', 40)
              + step(3, r"|r-1|=0.8<|r-3|=1.2\ \checkmark", 'closest point agrees; without the bias the receiver would pick $s_2$ ($5.4>1.8$)', 40),
              'Extra example, added.'))
    A(summary(S7, 'Receiver structures',
              [('MAP, correlation form', r"\hat s=\arg\max\{\bar r\cdot\bar s_i+a_i\}"),
               ('Bias', r"a_i=\tfrac{N_0}{2}\ln P(s_i)-\tfrac{E_i}{2}"),
               ('Correlation', r"\bar r\cdot\bar s_i=\int_0^T r(t)s_i(t)\,dt"),
               ('Example 5', r"P_e=Q\big(\sqrt{A^2T/6N_0}\big)")],
              'drop $E_i/2$ when the energies differ; the largest correlation alone then favours the high-energy signal.',
              'Summary of section 7.'))
    return out
