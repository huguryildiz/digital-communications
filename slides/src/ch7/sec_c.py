"""Section 5 (non-uniform quantization, companding) and Section 6 (pulse code modulation)."""
import math
import numpy as np
from lib import *

st = Steps()
EB5, EB6 = 'Non-Uniform Quantization', 'Pulse Code Modulation'
LN = math.log


def mu_c(m, mu):
    return math.copysign(LN(1 + mu * abs(m)) / LN(1 + mu), m) if mu > 0 else m


def a_c(m, A):
    x = abs(m)
    y = A * x / (1 + LN(A)) if x <= 1 / A else (1 + LN(A * x)) / (1 + LN(A))
    return math.copysign(y, m)


def mu_e(v, mu):
    return math.copysign(((1 + mu) ** abs(v) - 1) / mu, v)


def a_e(v, A):
    y, c = abs(v), 1 + LN(A)
    x = y * c / A if y <= 1 / c else math.exp(y * c - 1) / A
    return math.copysign(x, v)


# ---------------------------------------------------------------- figures
def fig_speech_pdf():
    f = lambda x: 2.2 * math.exp(-abs(x) / 0.22) / (2 * 0.22) / 5
    p = Plot(60, 70, 1000, 300, (-1.05, 1.05), (0, 1.15), xname='*m*', yname='*f*_{*M*}(*m*)', xt=[(-1, '−1'), (0, '0'), (1, '1')])
    for k in range(-4, 5): p.vline(k * 0.25, color=NAVY, dash='', width=2, y0=0, y1=1.05)
    p.area(f, -0.25, 0.25, color=PALE)
    p.vline(0, color=NAVY, dash='', width=2, y0=0, y1=1.05)
    p.curve(f, -1.05, 1.05, n=600, color=BLUE)
    p.text(0.27, 0.95, 'most samples fall in the two middle cells', 24, 'start', RED, dx=8, weight=600)
    p.text(0.76, 0.35, 'outer cells:', 24, 'start', GREY, dx=6, weight=600)
    p.text(0.76, 0.25, 'rarely used', 24, 'start', GREY, dx=6, weight=600)
    return svg(1120, 420, p.svg(), 'A speech-like density peaked at zero over a uniform quantizer with eight cells: most samples fall in the two middle cells; the outer cells are rarely used', scale=0.85)


def fig_compander():
    s = lab(60, 108, '*m*(*t*)', 32) + wire(110, 98, 220, 98)
    for x, n in ((220, 'Compressor'), (560, 'Uniform quantizer'), (960, 'Expander')):
        s += box(x, 48, 300 if x == 560 else 250, 100, n, 30)
    s += wire(470, 98, 560, 98) + wire(860, 98, 960, 98) + wire(1210, 98, 1320, 98) + lab(1380, 108, '*m*(*t*)', 32) + lab(1363, 84, '^', 28)
    s += lab(345, 200, 'boosts small amplitudes', 26, color=BLUE) + lab(1085, 200, 'undoes the boost', 26, color=BLUE)
    return svg(1460, 230, s, 'Compander: compressor, then uniform quantizer, then expander', scale=1)


def fig_curves(kind):
    p = Plot(80, 60, 560, 460, (0, 1.05), (0, 1.05), xname='|*m*|', yname='|*v*|', xt=[(k / 5, f'{k/5:.1f}') for k in range(1, 6)], yt=[(k / 5, f'{k/5:.1f}') for k in range(1, 6)], grid=True)
    if kind == 'mu':
        vals = [(0, '*μ* = 0'), (5, '*μ* = 5'), (100, '*μ* = 100'), (255, '*μ* = 255')]
        f = mu_c
    else:
        vals = [(1, '*A* = 1'), (2, '*A* = 2'), (87.6, '*A* = 87.6'), (100, '*A* = 100')]
        f = a_c
    cols = [GREY, BLUE, NAVY, RED]
    dashes = [None, None, None, '10 6'] if kind == 'A' else [None] * 4
    for (v, t), c, d in zip(vals, cols, dashes):
        p.curve(lambda m: f(m, v), 0, 1, n=600, color=c, width=3, dash=d)
    # legend in the empty lower-right corner, below every curve
    for i, ((v, t), c, d) in enumerate(zip(vals, cols, dashes)):
        y = 0.36 - i * 0.085
        p.path([(0.56, y), (0.66, y)], color=c, width=3.5, dash=d)
        p.text(0.68, y, t, 22, 'start', c, dy=8, weight=700)
    return svg(760, 580, p.svg(), ('μ-law' if kind == 'mu' else 'A-law') + ' compressor curves for four parameter values; larger values bend the curve up more near zero', scale=0.88)


def fig_nonuni():
    parts = []
    for i, (name, f, e) in enumerate([('μ-law, *μ* = 255', lambda m: mu_c(m, 255), lambda v: mu_e(v, 255)), ('A-law, *A* = 87.6', lambda m: a_c(m, 87.6), lambda v: a_e(v, 87.6))]):
        L = 16
        def q(x, f=f, e=e):
            v = f(x / 10)
            k = min(L - 1, max(0, math.floor((v + 1) / (2 / L))))
            return 10 * e(-1 + (k + 0.5) * 2 / L)
        p = Plot(70 + 680 * i, 100, 540, 440, (-10.5, 10.5), (-10.5, 10.5), xname='*m*', yname='ℚ(*m*)', xt=[(k, str(k).replace('-', '−')) for k in (-10, -5, 5, 10)], yt=[(k, str(k).replace('-', '−')) for k in (-10, -5, 5, 10)], grid=True)
        pts, prev = [], None
        for j in range(6001):
            x = -10 + 20 * j / 6000; y = q(x)
            if prev is not None and abs(y - prev) > 1e-9: pts.append((x, prev))
            pts.append((x, y)); prev = y
        p.path(pts, color=BLUE, width=3)
        p.text(-10.5, 14.2, name + ' · 16 levels', 26, 'start', NAVY, weight=700)
        parts.append(p.svg())
    return svg(1360, 600, ''.join(parts), 'Non-uniform staircases with 16 levels on [−10, 10] for μ = 255 and A = 87.6: steps are short near zero and long near the ends', scale=0.86)


def sqnr_curves():
    """SQNR (dB) of a sine of amplitude a on [-1, 1], 8-bit quantizers: uniform, mu-law, A-law."""
    L, n = 256, 20000
    t = (np.arange(n) + 0.5) / n
    s = np.sin(2 * np.pi * t)
    dbs = np.linspace(-50, 0, 51)
    vmu = np.vectorize(lambda m: mu_c(m, 255)); emu = np.vectorize(lambda v: mu_e(v, 255))
    va = np.vectorize(lambda m: a_c(m, 87.6)); ea = np.vectorize(lambda v: a_e(v, 87.6))
    def uq(v):
        k = np.clip(np.floor((v + 1) / (2 / L)), 0, L - 1)
        return -1 + (k + 0.5) * 2 / L
    out = {'uni': [], 'mu': [], 'A': []}
    for d in dbs:
        x = 10 ** (d / 20) * s
        P = np.mean(x ** 2)
        out['uni'].append(10 * np.log10(P / np.mean((x - uq(x)) ** 2)))
        out['mu'].append(10 * np.log10(P / np.mean((x - emu(uq(vmu(x)))) ** 2)))
        out['A'].append(10 * np.log10(P / np.mean((x - ea(uq(va(x)))) ** 2)))
    return dbs, out


def fig_sqnr():
    dbs, o = sqnr_curves()
    p = Plot(90, 60, 1000, 420, (-50, 0), (0, 55), xname='amplitude (dB)', yname='SQNR (dB)', xt=[(v, str(v).replace('-', '−')) for v in range(-50, 1, 10)], yt=[(v, str(v)) for v in range(10, 51, 10)], grid=True)
    for k, c, w in (('uni', GREY, 3.5), ('mu', BLUE, 3.5), ('A', RED, 3)):
        p.path(list(zip(dbs, o[k])), color=c, width=w, dash='10 6' if k == 'A' else None)
    s = p.svg() + lab(1150, 120, 'uniform, 8 bits', 26, 'start', GREY, 700) + lab(1150, 170, 'μ-law, μ = 255', 26, 'start', BLUE, 700) + lab(1150, 220, 'A-law, A = 87.6 (dashed)', 26, 'start', RED, 700)
    return svg(1500, 540, s, 'SQNR of a sine against its amplitude for 8-bit quantizers: the uniform curve falls 10 dB per 10 dB of amplitude; the μ-law and A-law curves stay near 38 dB over a wide range', scale=0.9), o


# ---------------------------------------------------------------- slides
def build():
    out = []
    out.append(opener(5, 'Non-Uniform Quantization'))
    st.reset()
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:950px 1fr;gap:40px;align-items:center">'
            f'<div>{fig_speech_pdf()}</div><div>'
            '<p class="lead" style="font-size:36px">In speech, small amplitudes are far more likely than large ones.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:20px">A uniform quantizer spends most of its levels on amplitudes that rarely occur.</p></div></div>'
            + st('A\\to\\tfrac A2:\\ P_M\\to\\tfrac{P_M}{4}\\ \\Rightarrow\\ \\text{SQNR}_{\\text{dB}}\\ \\text{drops by}\\ 10\\log_{10}4=6.02\\ \\text{dB}', 'uniform quantizer: $\\Delta$ is fixed, so the noise power $\\Delta^2/12$ stays and only $P_M$ changes', gap=26, size=40)
            + '<p class="ann f" style="margin-top:14px">This holds while the step is small against the signal and nothing overloads. Quiet talkers get a poor SQNR; we want one that does not depend on the signal level.</p></div>')
    out.append(slide(EB5, 'Problems with uniform quantization', body, aside='Slide 29, notes p. 9. Learns: why a fixed step treats small signals badly.'))

    body = ('<div class="stage"><p class="lead"><span class="term">Non-uniform quantization</span> uses steps of different sizes; for speech, short near zero and long at large amplitudes.</p>'
            '<p class="lead f" style="margin-top:20px"><b>Companding</b> (<b>compress</b>ing + ex<b>panding</b>) builds one: bend, quantize uniformly, bend back.</p>'
            f'<div class="f" style="margin-top:14px">{fig_compander()}</div>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:30px">'
            + note('Compressor', 'High gain for weak inputs, low gain for strong ones.', frag=False)
            + note('Expander', 'The inverse curve undoes the compressor: output = input + a small quantization error.', frag=False, green=True)
            + '</div></div>')
    out.append(slide(EB5, 'Companding', body, aside='Slide 30, notes p. 9. Learns: the compander as compressor, uniform quantizer and expander.', k=0.9))

    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 680px;gap:40px;align-items:center"><div>'
            '<p class="lead" style="font-size:36px">Inputs are scaled to <span class="m">|m|\\le1</span>. The sign of <span class="m">m</span> is kept; the curve acts on <span class="m">|m|</span>.</p>'
            + M('|v|=\\frac{\\ln(1+\\mu|m|)}{\\ln(1+\\mu)}', 56, 'margin:30px 0', cls='f')
            + '<p class="lead f" style="font-size:36px">As <span class="m">\\mu\\to0</span> the ratio tends to <span class="m">|m|</span>: a straight line, a uniform quantizer. Larger <span class="m">\\mu</span> lifts small inputs more.</p>'
            + '<p class="ann f" style="margin-top:20px">Standard value: <span class="m">\\mu=255</span>.</p>'
            f'</div><div class="f">{fig_curves("mu")}</div></div></div>')
    out.append(slide(EB5, 'The μ-law compressor', body, aside='Slides 31–32, notes p. 9. Learns: the μ-law curve and the role of μ.'))

    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 680px;gap:40px;align-items:center"><div>'
            '<p class="lead" style="font-size:36px">A straight segment near zero, a logarithm above <span class="m">|m|=1/A</span>:</p>'
            + M('|v|=\\begin{cases}\\dfrac{A|m|}{1+\\ln A}, & 0\\le|m|\\le\\dfrac1A\\\\[3mm] \\dfrac{1+\\ln(A|m|)}{1+\\ln A}, & \\dfrac1A\\le|m|\\le1\\end{cases}', 46, 'margin:30px 0', cls='f')
            + '<p class="lead f" style="font-size:36px">Both pieces give <span class="m">1/(1+\\ln A)</span> at <span class="m">|m|=1/A</span>, so the curve is continuous. <span class="m">A=1</span> is a straight line.</p>'
            + '<p class="ann f" style="margin-top:20px">Standard value: <span class="m">A=87.6</span>.</p>'
            f'</div><div class="f">{fig_curves("A")}</div></div></div>')
    out.append(slide(EB5, 'The A-law compressor', body, aside='Slide 32, notes p. 9. Learns: the A-law curve, its two pieces and A = 87.6.'))

    body = ('<div class="stage">' + f'<div>{fig_nonuni()}</div>'
            '<p class="lead f" style="font-size:36px;margin-top:6px">Overall, compressor + uniform quantizer + expander is a non-uniform staircase: short steps for small inputs, long steps for large ones.</p></div>')
    out.append(slide(EB5, 'The resulting non-uniform quantizers', body, aside='Slide 31, notes p. 9. Learns: what the compander does to the staircase, plotted for both laws.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:36px">The expander undoes the compressor: solve <span class="m">|v|=\\ln(1+\\mu|m|)/\\ln(1+\\mu)</span> for <span class="m">|m|</span>.</p>'
            + st('|v|\\ln(1+\\mu)=\\ln(1+\\mu|m|)', 'multiply both sides by $\\ln(1+\\mu)$', gap=26)
            + st('(1+\\mu)^{|v|}=1+\\mu|m|', 'exponentiate both sides: $e^{a\\ln b}=b^a$')
            + st('\\R{|m|=\\frac{(1+\\mu)^{|v|}-1}{\\mu}}', 'subtract 1, divide by $\\mu$; the sign of $m$ is the sign of $v$')
            + '<p class="ann f" style="margin-top:20px">Check: <span class="m">|v|=0\\Rightarrow|m|=0</span> and <span class="m">|v|=1\\Rightarrow|m|=\\mu/\\mu=1</span>.</p></div>')
    out.append(slide(EB5, 'The μ-law expander', body, st='Derivation', aside='Notes p. 9 (expander formulas are only in the notes). Learns: inverting the μ-law curve.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:36px">Invert each piece of the A-law curve. The pieces meet at <span class="m">|v|=1/(1+\\ln A)</span>.</p>'
            + st('|v|=\\frac{A|m|}{1+\\ln A}\\ \\Rightarrow\\ \\R{|m|=\\frac{|v|(1+\\ln A)}{A}},\\quad |v|\\le\\frac{1}{1+\\ln A}', 'first piece: solve the straight line for $|m|$', gap=26, size=42)
            + st('|v|(1+\\ln A)=1+\\ln(A|m|)', 'second piece: multiply by $1+\\ln A$', size=42)
            + st('\\ln(A|m|)=|v|(1+\\ln A)-1', 'subtract 1', size=42)
            + st('\\R{|m|=\\frac{e^{\\,|v|(1+\\ln A)-1}}{A}},\\quad \\frac{1}{1+\\ln A}\\le|v|\\le1', 'exponentiate, divide by $A$', size=42)
            + '</div>')
    out.append(slide(EB5, 'The A-law expander', body, st='Derivation', aside='Notes p. 9. Learns: inverting the A-law curve piece by piece.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:36px">For a small step, a uniform step <span class="m">\\Delta</span> in <span class="m">v</span> is about <span class="m">\\Delta/(dv/dm)</span> in <span class="m">m</span>. Near zero the compressor is steep, so the steps there are fine.</p>'
            + st('\\frac{d|v|}{d|m|}=\\frac{\\mu}{(1+\\mu|m|)\\ln(1+\\mu)}\\ \\xrightarrow{|m|\\to0}\\ \\frac{\\mu}{\\ln(1+\\mu)}=\\frac{255}{5.545}=46.0', 'derivative of $\\ln(1+\\mu|m|)$; $\\mu=255$', gap=24, size=40)
            + st('\\frac{d|v|}{d|m|}\\Big|_{0}=\\frac{A}{1+\\ln A}=\\frac{87.6}{5.473}=16.0', 'A-law: slope of the straight piece', size=40)
            + st('20\\log_{10}46.0\\approx\\R{33.3\\ \\text{dB}},\\qquad 20\\log_{10}16.0\\approx\\R{24.1\\ \\text{dB}}', 'the step shrinks by the slope, the noise power by its square', size=40)
            + '<p class="ann f" style="margin-top:16px">In the small-step model, small inputs gain about 33 dB (μ-law) and 24 dB (A-law) of SQNR over a uniform quantizer with the same bits.</p></div>')
    out.append(slide(EB5, 'Small inputs: the gain near zero', body, st='Derivation', aside='Derivation added. Learns: why companding helps quiet signals, as a number.'))

    st.reset()
    body = ('<div class="stage">'
            + st('\\mu|m|\\gg1:\\ \\ |v|\\approx\\frac{\\ln(\\mu|m|)}{\\ln(1+\\mu)},\\qquad \\frac{d|v|}{d|m|}\\approx\\frac{1}{|m|\\ln(1+\\mu)}', 'drop the 1 inside the log; derivative of $\\ln|m|$ is $1/|m|$', gap=0, size=40)
            + st('\\Delta_m\\approx\\frac{\\Delta}{d|v|/d|m|}=\\Delta\\,|m|\\ln(1+\\mu)', 'local step in $m$: it grows in proportion to $|m|$', size=40)
            + st('E[Q^2]\\approx E\\!\\left[\\frac{\\Delta_m^2}{12}\\right]=\\frac{\\Delta^2\\ln^2(1+\\mu)}{12}\\,E[M^2]', 'uniform noise within each local step, averaged over $M$', size=40)
            + st('\\text{SQNR}=\\frac{E[M^2]}{E[Q^2]}\\approx\\frac{12}{\\Delta^2\\ln^2(1+\\mu)}=\\frac{3L^2}{\\ln^2(1+\\mu)}', '$E[M^2]$ cancels; $\\Delta=2/L$ on $[-1,1]$', size=40)
            + '<p class="ann f" style="margin-top:14px">The signal power cancels: while most of the input lies on the log part and the steps are small, the SQNR does not depend on the input level.</p></div>')
    out.append(slide(EB5, 'Large inputs: an SQNR independent of level', body, st='Derivation · part 1', aside='Derivation added. Learns: the log curve makes noise proportional to signal.', k=0.83))
    st_ = st('\\mu=255,\\ L=256:\\ 10\\log_{10}\\frac{3(256)^2}{(\\ln256)^2}=\\R{38.06\\ \\text{dB}}', 'μ-law, 8 bits: $\\ln256=5.545$', gap=0, size=42)
    body = ('<div class="stage">' + st_
            + st('\\text{A-law: }\\frac{d|v|}{d|m|}=\\frac{1}{|m|(1+\\ln A)}\\ \\Rightarrow\\ \\text{SQNR}=\\frac{3L^2}{(1+\\ln A)^2}', 'same steps with the log piece of the A-law', size=42)
            + st('A=87.6,\\ L=256:\\ 10\\log_{10}\\frac{3(256)^2}{(5.473)^2}=\\R{38.17\\ \\text{dB}}', '$1+\\ln87.6=5.473$', size=42)
            + '<p class="lead f" style="margin-top:30px">The constants <span class="m">\\ln(1+\\mu)=5.545</span> and <span class="m">1+\\ln A=5.473</span> are almost equal. So the two laws give <b>nearly the same SQNR</b>.</p></div>')
    out.append(slide(EB5, 'Large inputs: μ-law against A-law', body, st='Derivation · part 2', aside='Slide 33, notes p. 10. Learns: why both laws give nearly the same SQNR, with numbers.'))

    fig, o = fig_sqnr()
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1380px 1fr;gap:20px;align-items:center">'
            f'<div>{fig}</div><div></div></div>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:6px">'
            f'<p class="ann">Input: a sine, amplitude in dB relative to full scale, 8 bits. Uniform: {o["uni"][-1]:.1f} dB at full scale, then about 10 dB lost for every 10 dB of quieter input.</p>'
            f'<p class="ann">Companded: about 38 dB from −30 dB to full scale ({o["mu"][-1]:.1f} dB μ, {o["A"][-1]:.1f} dB A), and still {o["mu"][10]:.1f} dB (μ) at −40 dB.</p></div></div>')
    out.append(slide(EB5, 'SQNR against input level', body, aside=f'Computed figure (sine input, 8 bits). Replaces the speech-clip comparison of slide 33. Learns: companding trades a little peak SQNR for a flat SQNR.'))

    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 1fr;gap:40px">'
            + note('μ-law · $\\mu=255$', 'North America and Japan (T1 telephone systems).', frag=False)
            + note('A-law · $A=87.6$', 'Europe and most other countries (E1 telephone systems).', frag=False, green=True)
            + '</div><p class="lead f" style="margin-top:40px">Both are used with 8 bits per sample in digital telephony.</p>'
            '<p class="lead f" style="margin-top:20px">38.06 dB and 38.17 dB are large-input model values. In the lecture test on a recorded speech segment with 8 bits, the measured SQNR is 17.69 dB (μ-law) and 17.70 dB (A-law): again almost equal.</p></div>')
    out.append(slide(EB5, 'Where the two laws are used', body, aside='Slides 32–33, notes p. 9–10. Learns: the standard parameters and where each law is used.'))

    st.reset()
    stmt = 'Use the μ-law with $\\mu=255$ and the A-law with $A=87.6$, on inputs scaled to $|m|\\le1$.'
    qs = [('a', 'Compress $m=0.01$ and $m=0.5$ with the μ-law.', True), ('b', 'Expand the first result back.', False), ('c', 'Compress $m=0.01$ with the A-law.', False)]
    sol = (solhead('SOLUTION (a)') + st('|v|=\\frac{\\ln(1+255\\cdot0.01)}{\\ln256}=\\frac{\\ln3.55}{\\ln256}=\\frac{1.267}{5.545}=\\R{0.228}', 'μ-law, $m=0.01$', gap=0, size=36)
           + st('|v|=\\frac{\\ln(1+255\\cdot0.5)}{\\ln256}=\\frac{4.856}{5.545}=\\R{0.876}', 'μ-law, $m=0.5$', size=36)
           + '<p class="ann f" style="margin-top:16px">The input 0.01 is 1% of positive full scale, but its output is 23% of it.</p>')
    out.append(example(EB5, 'Compressing two samples', 'Extra example · part (a)', 'EXTRA EXAMPLE', stmt, qs, sol))
    st.reset()
    sol = (solhead('SOLUTION (b), (c)') + st('|m|=\\frac{256^{0.228}-1}{255}=\\frac{3.54-1}{255}=0.0100\\ \\checkmark', 'μ-law expander with $|v|=0.228$', gap=0)
           + st('\\frac{1}{A}=\\frac{1}{87.6}=0.0114\\ \\ge\\ 0.01', 'A-law: $m=0.01$ lies on the straight piece')
           + st('|v|=\\frac{87.6(0.01)}{1+\\ln87.6}=\\frac{0.876}{5.473}=\\R{0.160}', 'straight piece of the A-law')
           + '<p class="ann f" style="margin-top:16px">An input at 1% of positive full scale uses 23% (μ) or 16% (A) of it after compression.</p>')
    out.append(example(EB5, 'Compressing two samples', 'Extra example · parts (b) and (c)', 'EXTRA EXAMPLE', stmt, [('a', qs[0][1], False), ('b', qs[1][1], True), ('c', qs[2][1], True)], sol))

    st.reset()
    stmt = 'An 8-bit μ-law compander ($\\mu=255$) splits the compressed axis $-1\\le v\\le1$ into 256 equal cells, so its positive cells end at $v=j/128$.'
    qs = [('a', 'Find the input step size near $m=0$.', True), ('b', 'Find the input step size near $|m|=1$.', False), ('c', 'Compare the two, and with a uniform 8-bit quantizer.', False)]
    sol = (solhead('SOLUTION (a)') + st('\\Delta=\\frac{2}{256}=\\frac{1}{128}=0.00781', 'uniform step on the compressed axis', gap=0)
           + st('\\Delta_m\\approx\\frac{\\Delta}{d|v|/d|m|}=\\frac{0.00781}{46.0}=1.70\\times10^{-4}', 'local estimate with the slope 46.0 at zero')
           + st('\\Delta_m=\\frac{256^{1/128}-1}{255}=\\frac{2^{1/16}-1}{255}=\\R{1.736\\times10^{-4}}', 'exact: expand the first cell edge $v=1/128$')
           + '<p class="ann f" style="margin-top:16px">The local estimate is about 2% below the exact first cell.</p>')
    out.append(example(EB5, 'Smallest and largest step of an 8-bit μ-law quantizer', 'Extra example · part (a)', 'EXTRA EXAMPLE', stmt, qs, sol))
    st.reset()
    sol = (solhead('SOLUTION (b), (c)') + st('\\frac{d|v|}{d|m|}\\Big|_{1}=\\frac{255}{256(5.545)}=0.180\\ \\Rightarrow\\ \\Delta_m\\approx0.0435', 'local estimate at full scale', gap=0, size=36)
           + st('\\Delta_m=1-\\frac{256^{127/128}-1}{255}=1-\\frac{245.15-1}{255}=\\R{0.0426}', 'exact: the last cell runs from $v=127/128$ to 1', size=36)
           + st('\\frac{0.0426}{1.736\\times10^{-4}}=\\R{245}', 'largest over smallest step', size=36)
           + '<p class="ann f" style="margin-top:12px">A uniform 8-bit quantizer uses 0.00781 everywhere: the limit $\\mu\\to0$, where the slope is 1. μ-law trades a step 5.4 times longer at full scale for one 45 times shorter near zero.</p>')
    out.append(example(EB5, 'Smallest and largest step of an 8-bit μ-law quantizer', 'Extra example · parts (b) and (c)', 'EXTRA EXAMPLE', stmt, [('a', qs[0][1], False), ('b', qs[1][1], True), ('c', qs[2][1], True)], sol))

    out.append(summary_slide(EB5, 'Companding', [
        ('μ-law', M('|v|=\\frac{\\ln(1+\\mu|m|)}{\\ln(1+\\mu)}', 40)),
        ('μ-law expander', M('|m|=\\frac{(1+\\mu)^{|v|}-1}{\\mu}', 40)),
        ('Large-input SQNR', M('\\frac{3L^2}{\\ln^2(1+\\mu)}\\approx\\frac{3L^2}{(1+\\ln A)^2}', 38)),
        ('8 bits', '<p class="lead" style="font-size:34px">$\\approx38$ dB over a wide range of levels; both laws nearly equal.</p>')],
        'quantize without expanding at the receiver; the output is then the compressed curve, not the signal.'))

    # ---------------- Section 6
    out.append(opener(6, 'Pulse Code Modulation'))
    s = lab(40, 112, '*x*(*t*)', 32) + wire(90, 100, 200, 100)
    for x, n in ((200, 'Sampler'), (560, 'Quantizer'), (920, 'Encoder')):
        s += box(x, 50, 230, 100, n, 32)
    s += wire(430, 100, 560, 100) + wire(790, 100, 920, 100) + wire(1150, 100, 1270, 100)
    s += lab(495, 84, '{*x*_{*n*}}', 28, color=BLUE) + lab(855, 84, '{*x*_{*n*}}', 28, color=BLUE) + lab(851, 64, '^', 24, color=BLUE) + lab(1360, 112, '0 1 1 0 …', 32, color=NAVY, weight=700)
    pcm = svg(1460, 180, s, 'PCM transmitter: sampler, quantizer and encoder; samples x_n, quantized samples x̂_n, then bits')
    st.reset()
    body = ('<div class="stage">' + pcm
            + '<p class="lead f" style="margin-top:20px"><span class="term">Pulse code modulation</span> (PCM) sends each quantized sample as a binary word. The encoder gives each of the <span class="m">L\\le2^R</span> levels its own <span class="m">R</span>-bit word.</p>'
            + st('R_b=R\\,f_s', '$R$ bits for every sample, $f_s$ samples every second', gap=26)
            + st('\\left[\\frac{\\text{bits}}{\\text{sample}}\\right]\\times\\left[\\frac{\\text{samples}}{\\text{s}}\\right]=\\left[\\frac{\\text{bits}}{\\text{s}}\\right]', 'check the units: sample cancels')
            + '</div>')
    out.append(slide(EB6, 'The PCM encoder and the bit rate', body, aside='Slide 34, notes p. 10. Learns: PCM and R_b = R fs. The sources write the bits per sample as v; here R, as in Section 4.'))

    rows = ''.join(f'<tr><td>{k}</td><td>{k:04b}</td><td>{(k ^ (k >> 1)):04b}</td></tr>' for k in range(16))
    t1 = ''.join(f'<tr><td>{k}</td><td>{k:04b}</td><td>{(k ^ (k >> 1)):04b}</td></tr>' for k in range(8))
    t2 = ''.join(f'<tr><td>{k}</td><td>{k:04b}</td><td>{(k ^ (k >> 1)):04b}</td></tr>' for k in range(8, 16))
    th = '<tr><th>level</th><th>natural</th><th>Gray</th></tr>'
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 860px;gap:50px;align-items:center"><div>'
            '<p class="lead" style="font-size:36px"><span class="term">Natural binary code</span>: number the levels 0 to <span class="m">L-1</span> from the lowest up, and write each number in binary.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:26px"><span class="term">Gray code</span>: neighbouring levels differ in exactly one bit.</p>'
            '<p class="ann f" style="margin-top:26px">From level 7 to level 8: natural binary changes all four bits (0111 → 1000); Gray code changes one (0100 → 1100).</p></div>'
            f'<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:30px"><table class="tbl" style="font-size:30px">{th}{t1}</table><table class="tbl" style="font-size:30px">{th}{t2}</table></div></div></div>')
    out.append(slide(EB6, 'Natural binary and Gray codes', body, aside='Slide 34, notes p. 10. Learns: the two codes for 16 levels. Gray codes are not unique; this is the reflected one.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:36px">Write the natural binary word as <span class="m">b_1b_2\\cdots b_R</span>, with <span class="m">b_1</span> the most significant bit. The Gray word <span class="m">g_1g_2\\cdots g_R</span> is</p>'
            + M('g_1=b_1,\\qquad g_i=b_{i-1}\\oplus b_i\\quad(i=2,\\ldots,R)', 48, 'margin:24px 0', cls='f')
            + '<p class="ann f">$\\oplus$ is exclusive OR: 0 if the two bits are equal, 1 if they differ.</p>'
            + st('11=1011_2:\\ g_1=1,\\ g_2=1\\oplus0=1,\\ g_3=0\\oplus1=1,\\ g_4=1\\oplus1=0', 'apply the rule bit by bit', gap=26, size=42)
            + st('\\R{\\text{Gray}(11)=1110}', 'matches row 11 of the table', size=42)
            + '</div>')
    out.append(slide(EB6, 'From natural binary to Gray code', body, aside='Rule added (the sources give only the table). Learns: how to build the Gray word.'))

    st.reset()
    sol = (solhead() + st('\\text{noise moves level }7\\text{ to level }8', 'analog noise before the quantizer pushes the sample across one boundary', gap=0, size=40)
           + st('\\text{natural: }0111\\to1000:\\ \\R{4\\ \\text{bits differ}}', 'compare the words bit by bit', size=40)
           + st('\\text{Gray: }0100\\to1100:\\ \\R{1\\ \\text{bit differs}}', 'neighbours differ in one bit', size=40)
           + st('\\text{one bit error in }b_1:\\ 0011\\,(3)\\to1011\\,(11)', 'the reverse view: one wrong bit of natural binary', size=40)
           + '<p class="ann f" style="margin-top:12px">A wrong first bit moves the natural-binary level by $L/2=8$. Gray code keeps a neighbouring-level change to one bit, but a single bit error can still move far: Gray 0000 → 1000 is level 0 → 15.</p>')
    out.append(example(EB6, 'Bit errors and level errors', 'Extra example', 'EXTRA EXAMPLE',
                       'A 16-level PCM system uses 4-bit words.',
                       [('a', 'Noise moves a sample from level 7 to level 8. How many bits differ in each code?', True), ('b', 'A single bit error hits the first bit of natural binary. How far does level 3 move?', True)], sol, k=0.94))

    st.reset()
    sol = (solhead() + st('R_b=8\\ \\tfrac{\\text{bits}}{\\text{sample}}\\times8000\\ \\tfrac{\\text{samples}}{\\text{s}}=\\R{64\\ \\text{kb/s}}', 'telephone: $R_b=Rf_s$', gap=0, size=40)
           + st('R_b=2\\times16\\times44\\,100=\\R{1.411\\ \\text{Mb/s}}', 'CD: two channels, each $Rf_s$', size=40)
           + st('\\frac{1.411\\times10^6\\times3600}{8\\times10^6}=635\\ \\text{MB per hour}', 'bits per hour, then $8\\times10^6$ bits per MB', size=40)
           + st('R=1:\\ R_b=1\\times8000=\\R{8\\ \\text{kb/s}}=f_s', 'limit case: two levels, one bit per sample', size=40))
    out.append(example(EB6, 'Bit rates of telephone and CD audio', 'Extra example · limit case', 'EXTRA EXAMPLE',
                       'Telephone speech: 8000 samples/s, 8 bits per sample. CD audio: two channels, 44 100 samples/s each, 16 bits per sample.',
                       [('a', 'Find the telephone bit rate.', True), ('b', 'Find the CD bit rate and the storage for one hour.', True), ('c', 'Find the telephone bit rate with 1 bit per sample.', True)], sol))

    st.reset()
    sol = (solhead() + st('f_s=1.25\\times2W=1.25\\times8\\ \\text{kHz}=10\\ \\text{kHz}', 'Nyquist rate $2W=8$ kHz, plus 25%', gap=0, size=40)
           + st('1.76+6.02R\\ge40\\ \\Rightarrow\\ R=7', 'full-load sine, uniform-noise model (earlier example)', size=40)
           + st('R_b=7\\times10\\,000=\\R{70\\ \\text{kb/s}}', '$R_b=Rf_s$', size=40)
           + st('\\text{SQNR}=1.76+6.02(7)=43.9\\ \\text{dB}\\ \\checkmark', 'check: 6 bits would give 37.9 dB, too low', size=40))
    out.append(example(EB6, 'Designing a PCM link', 'Extra example', 'EXTRA EXAMPLE',
                       'A signal of bandwidth 4 kHz is sampled 25% above its Nyquist rate. A uniform quantizer must give $\\text{SQNR}\\ge40$ dB for a full-load sinusoid.',
                       [('a', 'Find the sampling rate.', True), ('b', 'Find the bits per sample and the bit rate.', True)], sol))

    out.append(summary_slide(EB6, 'PCM', [
        ('Levels and bits', M('2^R\\ge L', 44)),
        ('Bit rate', M('R_b=R\\,f_s\\ \\ \\text{bits/s}', 44)),
        ('Gray code', M('g_1=b_1,\\ \\ g_i=b_{i-1}\\oplus b_i', 42)),
        ('Why Gray', '<p class="lead" style="font-size:34px">A move to a neighbouring level changes one bit, not up to $R$.</p>')],
        'use the Nyquist rate <span class="m">2W</span> as <span class="m">f_s</span> when the system samples faster; <span class="m">R_b</span> uses the actual <span class="m">f_s</span>.'))
    return out
