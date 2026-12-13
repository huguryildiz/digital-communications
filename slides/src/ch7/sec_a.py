"""Cover, contents, Section 1 (why digital, A/D conversion) and Section 2 (sampling theorem)."""
import math
from lib import *

st = Steps()
EB1, EB2 = 'Digital Communication and A/D Conversion', 'The Sampling Theorem'


# ---------------------------------------------------------------- figures
def fig_repeater():
    bits = [1, 0, 1, 1, 0, 1, 0, 0]
    W, H = 900, 560
    noise = lambda t: 0.33 * math.sin(37.1 * t) + 0.22 * math.sin(91.7 * t + 1) + 0.15 * math.sin(171.3 * t + 2)
    lvl = lambda t: (1 if bits[min(int(t), 7)] else -1)
    parts = []
    rows = [('sent', lambda t: lvl(t), BLUE), ('received: noisy', lambda t: 0.8 * lvl(t) + noise(t), GREY), ('regenerated', lambda t: lvl(math.floor(t) + 0.5), GREEN)]
    for i, (name, f, c) in enumerate(rows):
        p = Plot(40, 50 + i * 180, 780, 110, (0, 8), (-1.6, 2.3), xname='*t*' if i == 2 else '', xt=[(k, '') for k in range(9)])
        if i == 1:
            p.hline(0, color=RED, dash='10 8', width=2.5)
            p.text(8, 0.2, 'threshold', 22, 'end', RED)
        p.path([(k / 60, f(k / 60)) for k in range(481)] if i == 1 else
               sum([[(k, lvl(k + .5)), (k + 1, lvl(k + .5))] for k in range(8)], []), color=c, width=3.5)
        p.text(0.05, 2.15, name, 24, 'start', c, dx=14, weight=600)
        if i == 0:
            for k, b in enumerate(bits): p.text(k + .5, 1.25, str(b), 24, color=NAVY, weight=700)
        parts.append(p.svg())
    return svg(W, H, ''.join(parts), 'Sent polar bit pattern 1 0 1 1 0 1 0 0; the received copy carries noise; a repeater compares it with a zero threshold and sends a clean copy of the same bits', scale=0.86)


def fig_adc():
    W, H = 1660, 460
    s = ''
    s += lab(70, 120, '*m*(*t*)', 32)
    s += wire(110, 110, 250, 110)
    for i, (n, x) in enumerate([('Sampler', 250), ('Quantizer', 650), ('Encoder', 1050)]):
        s += box(x, 60, 260, 100, n, 34)
        if i < 2: s += wire(x + 260, 110, x + 400, 110)
    s += wire(1310, 110, 1440, 110)
    s += lab(1550, 122, '1 0 1 1 1 1 …', 34, color=NAVY, weight=700)
    # mini plots under the boxes
    f = lambda t: 1.1 * math.sin(2 * math.pi * t / 6) + 0.5 * math.sin(2 * math.pi * t / 2.6 + 0.4)
    p = Plot(250, 240, 260, 130, (0, 6), (-2, 2))
    p.curve(f, 0, 6, color=BLUE)
    for k in range(13): p.stem(k * 0.5, f(k * 0.5), r=5, width=2.5)
    p2 = Plot(650, 240, 260, 130, (0, 6), (-2, 2))
    for v in [-1.5, -0.5, 0.5, 1.5]: p2.hline(v, color='#C9CEDD', dash='4 4', width=1.5)
    for k in range(13):
        q = max(-1.5, min(1.5, math.floor(f(k * .5)) + 0.5))
        p2.stem(k * 0.5, q, color='#7A2D9C', r=5, width=2.5)
    s += p.svg() + p2.svg()
    s += lab(380, 430, 'discrete in time', 26, color=BLUE) + lab(780, 430, 'discrete in amplitude', 26, color=BLUE) + lab(1180, 430, '*R* bits per sample', 26, color=BLUE)
    s += lab(1180, 300, '10 · 11 · 11 · 10 …', 26, color=NAVY) + lab(1180, 340, '(00, 01, 10, 11 from the lowest level up)', 20, color=GREY)
    return svg(W, H, s, 'Analog-to-digital conversion: sampler, quantizer and encoder in a chain; under them a sampled signal, the same samples rounded to four levels, and the bit words')


def tri(W=1):
    return lambda f: max(0.0, 1 - abs(f) / W)


def fig_impulse_train():
    g = lambda t: 1.0 + 0.45 * math.sin(2 * math.pi * t / 7 + 0.6) + 0.25 * math.sin(2 * math.pi * t / 3.1)
    parts = []
    p = Plot(30, 60, 440, 240, (-4.5, 4.5), (0, 1.9), xname='*t*', yname='*g*(*t*)')
    p.curve(g, -4.5, 4.5, color=BLUE)
    p2 = Plot(560, 60, 440, 240, (-4.5, 4.5), (0, 1.9), xname='*t*', yname='*p*(*t*)', xt=[(-2, '−2*T*_{*s*}'), (0, '0'), (2, '2*T*_{*s*}')])
    for k in range(-4, 5): p2.impulse(k, 1.0, color=NAVY)
    p3 = Plot(1090, 60, 440, 240, (-4.5, 4.5), (0, 1.9), xname='*t*', yname='*g*_{δ}(*t*)', xt=[(-2, '−2*T*_{*s*}'), (0, '0'), (2, '2*T*_{*s*}')])
    p3.curve(g, -4.5, 4.5, color='#C9CEDD', width=2, dash='8 6')
    for k in range(-4, 5): p3.impulse(k, g(k))
    s = p.svg() + p2.svg() + p3.svg() + lab(515, 190, '×', 56, color=RED) + lab(1045, 190, '=', 56, color=RED)
    return svg(1580, 360, s, 'A smooth signal g(t) times a train of unit impulses spaced Ts apart gives impulses whose weights are the samples g(nTs)')


def fig_cases():
    rows = [(3, 'Case I: *f*_{*s*} = 3*W*  (replicas apart)'), (2, 'Case II: *f*_{*s*} = 2*W*  (replicas touch)'), (1.5, 'Case III: *f*_{*s*} = 1.5*W*  (replicas overlap)')]
    parts = []
    for i, (fs, name) in enumerate(rows):
        y0 = 40 + i * 250
        xt = [(k * fs, ('0' if k == 0 else f'{k*fs:g}'.replace('-', '−') + '*W*')) for k in range(-2, 3)]
        p = Plot(40, y0 + 40, 1500, 150, (-6.6, 6.6), (0, 1.25), xname='*f*', xt=xt)
        for k in range(-4, 5):
            c = k * fs
            if fs < 2 and k != 4:
                a, b = c + fs - 1, c + 1   # overlap with the next replica
                if b > a: p.area(lambda f, c=c: min(tri()(f - c), tri()(f - c - fs)), a, b, color=PALE)
            p.curve(lambda f, c=c: tri()(f - c), c - 1, c + 1, n=4, color=BLUE if k == 0 else '#6C8FD0', width=3.5 if k == 0 else 2.5)
        p.text(-6.6, 1.25, name, 26, 'start', NAVY, weight=600)
        p.text(0, 1.06, '*f*_{*s*}*G*(0)', 22, color=BLUE)
        if fs < 2:
            p.text(0.75, 0.5, 'aliasing', 24, 'start', RED, weight=600, dx=40)
        parts.append(p.svg())
    return svg(1620, 790, ''.join(parts), 'Spectrum of the sampled signal for fs = 3W, 2W and 1.5W: triangle replicas spaced fs apart; at 1.5W neighbouring replicas overlap and the overlap is shaded', scale=0.72)


def fig_lpf():
    p = Plot(40, 70, 1300, 260, (-5, 5), (0, 1.35), xname='*f*', xt=[(-3, '−*f*_{*s*}'), (-2, '−(*f*_{*s*}−*W*)'), (-1, '−*W*'), (0, '0'), (1, '*W*'), (2, '*f*_{*s*}−*W*'), (3, '*f*_{*s*}')])
    for k in range(-2, 3):
        p.curve(lambda f, c=3 * k: tri()(f - c), 3 * k - 1, 3 * k + 1, n=4, color=BLUE if k == 0 else '#6C8FD0', width=3.5 if k == 0 else 2.5)
    p.area(lambda f: 1.15, -2, 2, color='#F6E3A1', opacity=0.25)
    p.path([(-5, 0), (-2, 0), (-2, 0.5), (-1, 1.15), (1, 1.15), (2, 0.5), (2, 0), (5, 0)], color=RED, width=3)
    p.path([(-1, 1.15), (-1, 0)], color=RED, width=2, dash='6 5')
    p.path([(1, 1.15), (1, 0)], color=RED, width=2, dash='6 5')
    p.text(1.6, 1.2, '*H*(*f*)', 28, 'start', RED, weight=600)
    p.text(0, 1.22, 'gain *T*_{*s*}', 24, color=RED)
    p.text(-1.5, 0.75, 'free', 22, color=RED); p.text(1.5, 0.75, 'free', 22, color=RED)
    return svg(1440, 380, p.svg(), 'Low-pass filter H(f) over the sampled spectrum for fs > 2W: flat gain Ts for |f| < W, zero for |f| ≥ fs − W, any shape in between', scale=0.95)


def fig_sinc_h():
    p = Plot(70, 60, 790, 300, (-3.3, 3.3), (-0.35, 1.15), xname='*t*', yname='*h*(*t*)',
             xt=[(k, ('0' if k == 0 else ('−' if k < 0 else '') + f'{abs(k)}/(2*W*)')) for k in (-3, -2, -1, 0, 1, 2, 3)], yt=[(1, '1')], xaxis_at=-0.35, yaxis_at=-3.3)
    p.hline(0, color='#9AA3BD', dash='', width=1.5)
    p.curve(lambda t: sinc(t), -3.3, 3.3, n=600)
    for k in (-3, -2, -1, 1, 2, 3): p.dot(k, 0, RED, 6)
    return svg(940, 420, p.svg(), 'Impulse response h(t) = sinc(2Wt): value 1 at t = 0 and zero at every nonzero multiple of 1/(2W)', scale=0.9)


def g_bl(t):
    """A band-limited test signal with highest frequency 14 Hz (W = 20 Hz)."""
    return 0.55 * math.cos(2 * math.pi * 6 * t) + 0.35 * math.sin(2 * math.pi * 14 * t + 0.5)


def fig_interp():
    Ts = 0.025
    p = Plot(80, 60, 1000, 440, (0, 0.25), (-1.05, 1.05), xname='*t* (s)', yname='', xt=[(k * 0.05, f'{k*0.05:.2f}') for k in range(6)], yt=[(-1, '−1'), (0, '0'), (1, '1')], xaxis_at=-1.05)
    p.hline(0, color='#9AA3BD', dash='', width=1.5)
    for n in range(0, 11):
        v = g_bl(n * Ts)
        p.curve(lambda t, n=n, v=v: v * sinc((t - n * Ts) / Ts), 0, 0.25, n=300, color='#9AA3BD', width=1.8, dash='7 6')
    p.curve(lambda t: sum(g_bl(n * Ts) * sinc((t - n * Ts) / Ts) for n in range(-200, 211)), 0, 0.25, n=500, color=BLUE, width=4)
    for n in range(0, 11): p.dot(n * Ts, g_bl(n * Ts), RED, 8)
    s = p.svg()
    s += lab(100, 590, 'samples *g*(*nT*_{*s*})', 26, 'start', RED, 600) + lab(420, 590, 'weighted sincs (dashed)', 26, 'start', '#6B7390', 600) + lab(760, 590, 'their sum = *g*(*t*)', 26, 'start', BLUE, 600)
    return svg(1180, 610, s, 'Sinc interpolation of a band-limited signal sampled every 0.025 s: each sample scales a sinc centred on it; the sum of the dashed sincs is the smooth blue signal', scale=0.95)


def fig_ex1b():
    p = Plot(40, 70, 1280, 220, (-140, 140), (0, 1.3), xname='*f* (kHz)', xt=[(v, str(v).replace('-', '−')) for v in (-90, -40, 0, 40, 50, 90)])
    for k in (-1, 0, 1):
        c = 90 * k
        p.curve(lambda f, c=c: tri(40)(f - c), c - 40, c + 40, n=4, color=BLUE if k == 0 else '#6C8FD0', width=3.5 if k == 0 else 2.5)
    p.raw(f'<line x1="{p.X(40):.1f}" x2="{p.X(50):.1f}" y1="{p.Y(0.35):.1f}" y2="{p.Y(0.35):.1f}" stroke="{RED}" stroke-width="3"/>')
    p.text(45, 0.45, '10', 24, color=RED, weight=600)
    p.text(45, 0.7, 'guard', 24, color=RED, weight=600)
    return svg(1480, 340, p.svg(), 'Replicas of a 40 kHz spectrum spaced 90 kHz apart leave a 10 kHz guard band between 40 and 50 kHz', scale=0.64)


def fig_ex1c():
    p = Plot(40, 60, 1000, 200, (-100, 100), (0, 1.2), xname='*f* (kHz)', yname='*Y*(*f*)', xt=[(v, str(v).replace('-', '−')) for v in (-80, -40, 0, 40, 80)], yt=[(0.5, '½*X*(0)')])
    for c in (-40, 40): p.curve(lambda f, c=c: 0.5 * tri(40)(f - c), c - 40, c + 40, n=4, color=BLUE)
    p.text(80, 0.25, 'highest: 80 kHz', 24, 'start', RED, dx=10, weight=600)
    return svg(1300, 300, p.svg(), 'Spectrum Y(f): two half-height copies of X(f) centred at ±40 kHz, together spanning −80 to 80 kHz', scale=0.68)


def fig_ex1c_sampled():
    p = Plot(40, 70, 1500, 230, (-260, 260), (0, 1.2), xname='*f* (kHz)', yname='*Y*_{δ}(*f*)',
             xt=[(v, str(v).replace('-', '−')) for v in (-240, -160, -80, 0, 80, 160, 240)])
    for k in (-1, 0, 1):
        for c in (-40, 40):
            cc = 160 * k + c
            lo, hi = max(cc - 40, -260), min(cc + 40, 260)
            p.curve(lambda f, cc=cc: 0.5 * tri(40)(f - cc), lo, hi, n=4, color=BLUE if k == 0 else '#6C8FD0', width=3.5 if k == 0 else 2.5)
    for v in (-80, 80): p.vline(v, color=RED, dash='6 5', width=2)
    p.text(0, 0.75, 'copy at 0', 24, 'start', BLUE, dx=14, weight=600)
    p.text(160, 0.75, 'copy at 160', 24, color='#6C8FD0', weight=600)
    return svg(1720, 340, p.svg(), 'Sampled spectrum of y(t) at 160 kHz: the two-lobe spectrum from −80 to 80 kHz repeats every 160 kHz, and neighbouring copies touch at ±80 kHz', scale=0.95)


def fig_alias():
    p = Plot(70, 60, 1100, 300, (0, 1.0), (-1.2, 1.2), xname='*t* (ms)', xt=[(k * 0.1, f'{k*0.1:.1f}') for k in range(11)], yt=[(-1, '−1'), (1, '1')], xaxis_at=-1.2)
    p.hline(0, color='#9AA3BD', dash='', width=1.5)
    p.curve(lambda t: math.cos(2 * math.pi * 7 * t), 0, 1, n=700, color=BLUE, width=2.5)
    p.curve(lambda t: math.cos(2 * math.pi * 3 * t), 0, 1, n=400, color=RED, width=3.5, dash='12 7')
    for n in range(11): p.dot(n * 0.1, math.cos(2 * math.pi * 0.7 * n), NAVY, 9)
    s = p.svg() + lab(80, 440, '7 kHz tone', 28, 'start', BLUE, 600) + lab(330, 440, '3 kHz tone (dashed)', 28, 'start', RED, 600) + lab(680, 440, 'samples at 10 kHz', 28, 'start', NAVY, 600)
    return svg(1320, 460, s, 'A 7 kHz cosine and a 3 kHz cosine pass through the same samples taken every 0.1 ms', scale=0.62)


def fig_edge():
    parts = []
    for i, (f, name) in enumerate([(lambda t: math.cos(math.pi * t), 'cos(2π*Wt*)'), (lambda t: math.sin(math.pi * t), 'sin(2π*Wt*)')]):
        p = Plot(60 + 700 * i, 70, 560, 220, (0, 6), (-1.25, 1.25), xname='*t*', xt=[(k, '') for k in range(7)], yt=[(-1, '−1'), (1, '1')])
        p.curve(f, 0, 6, n=400, color=BLUE)
        for k in range(7): p.stem(k, f(k) if abs(f(k)) > 1e-9 else 0.0001, r=8)
        p.text(0, 1.35, name, 28, 'start', BLUE, weight=600)
        parts.append(p.svg())
    return svg(1400, 330, ''.join(parts), 'Tones at exactly f0 = W sampled at fs = 2W: the cosine gives samples +1, −1, +1, …; the sine gives all-zero samples', scale=0.66)


# ---------------------------------------------------------------- slides
def build():
    out = []
    # cover and contents
    out.append('''<section class="slide cover" data-p="">
 <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center">
  <div>
   <p class="cv-eb">EE 413 &nbsp;•&nbsp; Digital Communications</p>
   <svg width="200" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 52px"><rect width="200" height="8" fill="#C8102E"/></svg>
   <p class="cv-ch">CHAPTER 7</p>
   <p class="cv-t" style="margin-top:18px">The Transition from<br>Analog to Digital</p>
  </div>
  <p class="bignum">7</p>
 </div>
 <div class="cv-band"><p><b>Dr. Huseyin Ugur Yildiz</b> &nbsp;·&nbsp; sampling, quantization, PCM and line codes</p></div>
 <aside>Cover of the Chapter 7 deck.</aside>
</section>
''')
    toc = ['Digital Communication and A/D Conversion', 'The Sampling Theorem', 'Quantization', 'Quantization Noise and SQNR',
           'Non-Uniform Quantization', 'Pulse Code Modulation', 'Line Codes', 'Image Quantization']
    left = ''.join(f'<p><b>{i+1}</b>{t}</p>' for i, t in enumerate(toc[:4]))
    right = ''.join(f'<p><b>{i+5}</b>{t}</p>' for i, t in enumerate(toc[4:]))
    out.append(slide('Contents', 'What this chapter covers', f'<div class="stage"><div class="toc" style="display:grid;grid-template-columns:1fr 1fr;gap:0 80px"><div>{left}</div><div>{right}</div></div></div>', aside='Sections of Chapter 7, in the order of the lecture slides.'))

    # ---------------- Section 1
    out.append(opener(1, 'Digital Communication and A/D Conversion'))
    li = lambda t: f'<p class="li f"><span class="sq">■</span><span>{t}</span></p>'
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 800px;gap:50px;align-items:center"><div>'
            + li('<b>Noise does not pile up.</b> A repeater decides each bit and sends a clean copy.')
            + li('<b>Errors can be corrected.</b> Channel coding adds check bits to catch and fix errors.')
            + li('<b>One format for all sources.</b> Speech, music, video and data all become bits.')
            + li('<b>Cheap processing.</b> Processors and FPGAs handle bits in small, low-cost circuits.')
            + li('<b>Flexible.</b> Compression, encryption and control are added in software.')
            + '</div>' + f'<div class="f">{fig_repeater()}</div></div>'
            + '<p class="ann f" style="margin-top:10px">The price: often more bandwidth than the analog signal, and the receiver must keep bit timing.</p></div>')
    out.append(slide(EB1, 'Advantages of digital communication', body, aside='Slide 2. Learns: why systems convert analog signals to bits; the regenerating repeater.', k=0.9))

    body = ('<div class="stage"><p class="lead">An analog signal is continuous in <b>time</b> and in <b>amplitude</b>. Bits are neither. Three blocks remove the two kinds of continuity.</p>'
            f'<div class="f" style="margin-top:30px">{fig_adc()}</div>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:40px;margin-top:6px">'
            '<p class="ann">Sampling: keep values at times <span class="m">nT_s</span>, fast enough (Section 2): a pulse-amplitude modulation (PAM) signal.</p>'
            '<p class="ann">Quantization: round each value to one of <span class="m">L</span> levels (Sections 3–5).</p>'
            '<p class="ann">Encoding: write each level as a word of <span class="m">R</span> bits, with <span class="m">2^R\\ge L</span> (Section 6).</p></div></div>')
    out.append(slide(EB1, 'Analog-to-digital conversion in three steps', body, aside='Slide 3, notes p. 2. Learns: the sampler–quantizer–encoder chain and what each block removes.', k=0.95))

    st.reset()
    sol = (solhead() + st('2^R\\ge L\\ \\Rightarrow\\ R_{\\min}=\\lceil\\log_2 L\\rceil', 'R bits give 2 × 2 × … × 2 = 2^R different words; each level needs its own word', frag=True, gap=0)
           + st('2^9=512<1000\\le 1024=2^{10}\\ \\Rightarrow\\ \\R{R=10}', 'R must be a whole number, so round log₂1000 ≈ 9.97 up')
           + st('8000\\ \\tfrac{\\text{samples}}{\\text{s}}\\times 10\\ \\tfrac{\\text{bits}}{\\text{sample}}=\\R{80\\,000\\ \\text{bits/s}}', 'multiply the two rates; the units sample cancel', size=36))
    out.append(example(EB1, 'Bits per sample and bits per second', 'Extra example', 'EXTRA EXAMPLE',
                       'A sensor signal is sampled 8000 times per second. The quantizer must provide at least 1000 distinct levels.',
                       [('a', 'How many bits per sample are needed?', True), ('b', 'What bit rate does the encoder produce?', True)], sol))

    st.reset()
    sol = (solhead() + st('L=2^8=\\R{256},\\qquad L=2^{16}=\\R{65\\,536}', 'every one of the 2^R words names a level', gap=0)
           + st('\\frac{65\\,536}{256}=2^{8}=256', 'eight more bits: 256 times as many levels')
           + st('R=1:\\ L=2^1=\\R{2},\\quad R_b=1\\cdot f_s=\\R{f_s}', 'limit case: one bit tells only above or below a threshold')
           + '<p class="ann f" style="margin-top:16px">Each added bit doubles the number of levels and adds <span class="m">f_s</span> bits/s to the bit rate.</p>')
    out.append(example(EB1, 'Word length and number of levels', 'Extra example · limit case', 'EXTRA EXAMPLE',
                       'An encoder writes every sample as a word of <i>R</i> bits and uses all 2<sup><i>R</i></sup> words.',
                       [('a', 'How many levels do 8-bit and 16-bit words give?', True), ('b', 'By what factor does the second exceed the first?', True), ('c', 'What happens for <i>R</i> = 1?', True)], sol))

    out.append(summary_slide(EB1, 'Why digital, and the A/D chain', [
        ('Digital advantage', '<p class="lead" style="font-size:34px">A repeater regenerates bits, so noise does not add up from hop to hop.</p>'),
        ('A/D chain', M('m(t)\\to\\text{sample}\\to\\text{quantize}\\to\\text{encode}', 40)),
        ('Levels and bits', M('2^R\\ge L,\\qquad R_{\\min}=\\lceil\\log_2 L\\rceil', 44)),
        ('Bit rate', M('R_b=R\\,f_s\\ \\ \\text{bits/s}', 44))],
        'use <span class="m">R=\\log_2 L</span> without rounding up; a word has a whole number of bits.'))

    # ---------------- Section 2
    out.append(opener(2, 'The Sampling Theorem'))
    body = ('<div class="stage"><p class="lead">We want to keep only the values <span class="m">g(nT_s)</span> and still lose nothing. To study this, model sampling as a product with a train of impulses.</p>'
            f'<div class="f" style="margin-top:30px">{fig_impulse_train()}</div>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:10px">'
            f'{M("p(t)=\\sum_{n=-\\infty}^{\\infty}\\delta(t-nT_s)", 44)}'
            '<div><p class="ann"><span class="m">T_s</span>: sampling period (s)</p><p class="ann"><span class="m">f_s=1/T_s</span>: sampling frequency (Hz)</p></div></div></div>')
    out.append(slide(EB2, 'Impulse-train sampling', body, aside='Slide 4, notes p. 2. Learns: the ideal sampler as g(t) times an impulse train; Ts and fs.'))

    st.reset()
    body = ('<div class="stage">'
            + st('g_\\delta(t)=g(t)\\,p(t)', 'definition of the ideal sampled signal', gap=0)
            + st('=g(t)\\sum_{n=-\\infty}^{\\infty}\\delta(t-nT_s)=\\sum_{n=-\\infty}^{\\infty}g(t)\\,\\delta(t-nT_s)', 'insert p(t); g(t) does not depend on n, so it moves inside the sum')
            + st('g(t)\\,\\delta(t-t_0)=g(t_0)\\,\\delta(t-t_0)', 'sampling property: an impulse only sees the value at its own time')
            + st('\\R{g_\\delta(t)=\\sum_{n=-\\infty}^{\\infty}g(nT_s)\\,\\delta(t-nT_s)}', 'apply step 3 with t₀ = nTs to every term')
            + '</div>')
    out.append(slide(EB2, 'The sampled signal as weighted impulses', body, st='Derivation', aside='Slide 4, notes p. 2. Learns: the sampled signal is a train of impulses weighted by the samples.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:38px">The impulse train is periodic, so its transform comes from its Fourier series.</p>'
            + st('p(t)=\\sum_{k=-\\infty}^{\\infty}a_k\\,e^{\\,j2\\pi k f_s t}', 'Fourier series of a signal with period Ts', gap=14, size=40)
            + st('a_k=\\frac{1}{T_s}\\int_{-T_s/2}^{T_s/2}\\delta(t)\\,e^{-j2\\pi k f_s t}\\,dt=\\frac{1}{T_s}e^{0}=\\frac{1}{T_s}', 'coefficient formula over one period; only δ(t) lies inside; sifting property', gap=18, size=40)
            + st('e^{\\,j2\\pi f_0t}\\ \\longleftrightarrow\\ \\delta(f-f_0)', 'transform pair from Fourier analysis', gap=18, size=40)
            + st('\\R{P(f)=\\frac{1}{T_s}\\sum_{k=-\\infty}^{\\infty}\\delta(f-kf_s)}', 'transform the series term by term with step 3, f₀ = k fs', gap=18, size=40)
            + '</div>')
    out.append(slide(EB2, 'Fourier transform of the impulse train', body, st='Derivation', aside='Slide 5, notes p. 2. Learns: an impulse train in time is an impulse train in frequency, spacing fs, weight 1/Ts.', k=0.9))

    st.reset()
    body = ('<div class="stage">'
            + st('g_\\delta(t)=g(t)\\,p(t)\\ \\longleftrightarrow\\ G_\\delta(f)=G(f)*P(f)', 'multiplication in time is convolution in frequency', gap=0)
            + st('G_\\delta(f)=\\frac{1}{T_s}\\sum_{n=-\\infty}^{\\infty}G(f)*\\delta(f-nf_s)', 'insert P(f); convolution is linear, so it goes inside the sum')
            + st('G(f)*\\delta(f-nf_s)=\\int_{-\\infty}^{\\infty}G(\\theta)\\,\\delta(f-nf_s-\\theta)\\,d\\theta', 'convolution integral, with θ as the dummy variable')
            + '</div>')
    out.append(slide(EB2, 'Spectrum of the sampled signal', body, st='Derivation · part 1', aside='Slide 6, notes p. 2–3. Learns: convolution with P(f).'))
    body = ('<div class="stage">'
            + st('\\delta(f-nf_s-\\theta)=\\delta\\big(\\theta-(f-nf_s)\\big)', 'the impulse is even: δ(x) = δ(−x)', gap=0)
            + st('\\int_{-\\infty}^{\\infty}G(\\theta)\\,\\delta\\big(\\theta-(f-nf_s)\\big)\\,d\\theta=G(f-nf_s)', 'sifting property: the integral picks the value at θ = f − n fs')
            + st('G_\\delta(f)=\\frac{1}{T_s}\\sum_{n=-\\infty}^{\\infty}G(f-nf_s)', 'put step 5 back into step 2')
            + '<div class="f" style="margin-top:24px;display:flex;gap:40px;align-items:center">' + result('G_\\delta(f)=f_s\\sum_{n=-\\infty}^{\\infty}G(f-nf_s)', 44, frag=False)
            + '<p class="ann">copies of <span class="m">G(f)</span>, scaled by <span class="m">f_s</span>,<br>centred at every multiple of <span class="m">f_s</span></p></div></div>')
    out.append(slide(EB2, 'Spectrum of the sampled signal', body, st='Derivation · part 2', aside='Slide 6, notes p. 3. Learns: sampling repeats the spectrum every fs.'))

    body = ('<div class="stage"><p class="lead">Let <span class="m">g(t)</span> be <span class="term">strictly band-limited</span> to <span class="m">W</span>: <span class="m">G(f)=0</span> for <span class="m">|f|\\ge W</span>. Where do the copies land?</p>'
            f'<div class="f" style="margin-top:14px">{fig_cases()}</div></div>')
    out.append(slide(EB2, 'Three sampling rates', body, aside='Slides 7–8, notes p. 3. Learns: oversampling, Nyquist-rate sampling and aliasing seen in the spectrum.'))

    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 1fr;gap:34px">'
            + note('Case I · f<sub>s</sub> &gt; 2W', 'Oversampling. The copies are apart. A gap of <span class="m">f_s-2W</span> separates them.', frag=False)
            + note('Case II · f<sub>s</sub> = 2W', 'Nyquist-rate sampling. The copies just touch at <span class="m">\\pm W</span>.', frag=True)
            + note('Case III · f<sub>s</sub> &lt; 2W', 'Undersampling. For a spectrum that fills the band, the copies overlap and add. This is <b>aliasing</b>: high frequencies fold onto low ones.', frag=True, green=True)
            + note('Nyquist rate', '<span class="m">f_s=2W</span>, twice the highest frequency. Its period <span class="m">1/(2W)</span> is the Nyquist interval.', frag=True, green=True)
            + '</div><p class="lead f" style="margin-top:34px">After aliasing, <span class="m">G(f)</span> can no longer be cut out of <span class="m">G_\\delta(f)</span>: the original signal is lost.</p></div>')
    out.append(slide(EB2, 'Oversampling, Nyquist rate and aliasing', body, aside='Slides 7–8, notes p. 3. Learns: names of the three cases; why aliasing cannot be undone.'))

    body = ('<div class="stage"><p class="lead">To recover <span class="m">g(t)</span>, keep the copy at <span class="m">f=0</span> and remove the others with a low-pass filter.</p>'
            f'<div class="f" style="margin-top:20px">{fig_lpf()}</div>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;margin-top:6px">'
            + M('H(f)=\\begin{cases}T_s, & |f|<W\\\\ 0, & |f|\\ge f_s-W\\end{cases}', 44)
            + '<p class="ann">The gain <span class="m">T_s=1/f_s</span> cancels the factor <span class="m">f_s</span>, so <span class="m">G_\\delta(f)H(f)=G(f)</span>. At <span class="m">f_s=2W</span> the band edges meet: the filter must be ideal.</p></div></div>')
    out.append(slide(EB2, 'Reconstruction with a low-pass filter', body, aside='Slide 9, notes p. 3. Learns: the reconstruction filter, its gain Ts and its free transition band.'))

    st.reset()
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 820px;gap:30px;align-items:center"><div>'
            + st('h(t)=\\int_{-W}^{W}\\frac{1}{2W}\\,e^{\\,j2\\pi f t}\\,df', 'inverse transform of H(f) for fs = 2W, so Ts = 1/(2W)', gap=0, size=42)
            + st('=\\frac{1}{2W}\\cdot\\frac{e^{\\,j2\\pi Wt}-e^{-j2\\pi Wt}}{j2\\pi t}', 'antiderivative of e^{j2πft} in f, at f = W and f = −W', size=42)
            + st('=\\frac{1}{2W}\\cdot\\frac{\\sin(2\\pi Wt)}{\\pi t}=\\frac{\\sin(2\\pi Wt)}{2\\pi Wt}', 'Euler: e^{jx} − e^{−jx} = 2j sin x', size=42)
            + st('\\R{h(t)=\\operatorname{sinc}(2Wt)},\\quad \\operatorname{sinc}(x)=\\frac{\\sin(\\pi x)}{\\pi x}', 'definition of sinc with x = 2Wt; steps 2–3 need t ≠ 0', size=42)
            + st('h(0)=\\int_{-W}^{W}\\frac{1}{2W}\\,df=1=\\operatorname{sinc}(0)', 'at t = 0 integrate directly; sinc(0) = 1 by its limit', size=42)
            + f'</div><div class="f">{fig_sinc_h()}</div></div></div>')
    out.append(slide(EB2, 'Impulse response of the ideal low-pass filter', body, st='Derivation', aside='Slide 10, notes p. 3. Learns: h(t) = sinc(2Wt), and its zeros at multiples of 1/(2W).', k=0.72))

    st.reset()
    body = ('<div class="stage">'
            + st('G_r(f)=G_\\delta(f)H(f)\\ \\longleftrightarrow\\ g_r(t)=g_\\delta(t)*h(t)', 'the filter output; product in frequency is convolution in time', gap=0)
            + st('g_r(t)=\\int_{-\\infty}^{\\infty}\\sum_{n}g(nT_s)\\,\\delta(\\tau-nT_s)\\,\\operatorname{sinc}\\big(2W(t-\\tau)\\big)\\,d\\tau', 'convolution integral with g_δ from the earlier derivation')
            + st('=\\sum_{n}g(nT_s)\\int_{-\\infty}^{\\infty}\\operatorname{sinc}\\big(2W(t-\\tau)\\big)\\,\\delta(\\tau-nT_s)\\,d\\tau', 'the samples are numbers; swap the sum and the integral')
            + '</div>')
    out.append(slide(EB2, 'Rebuilding g(t) from its samples', body, st='Derivation · part 1', aside='Slides 10–11, notes p. 3–4. Learns: the filter output as a convolution.'))
    body = ('<div class="stage">'
            + st('\\int_{-\\infty}^{\\infty}\\operatorname{sinc}\\big(2W(t-\\tau)\\big)\\,\\delta(\\tau-nT_s)\\,d\\tau=\\operatorname{sinc}\\big(2W(t-nT_s)\\big)', 'sifting property at τ = nTs', gap=0, size=40)
            + st('g_r(t)=\\sum_{n=-\\infty}^{\\infty}g(nT_s)\\,\\operatorname{sinc}\\big(2W(t-nT_s)\\big)', 'step 4 inside step 3', gap=20, size=40)
            + st('2W\\,nT_s=2W\\cdot\\frac{n}{2W}=n', 'at the Nyquist rate Ts = 1/(2W)', gap=20, size=40)
            + '<div class="f" style="margin-top:24px">' + result('g(t)=\\sum_{n=-\\infty}^{\\infty}g\\!\\left(\\frac{n}{2W}\\right)\\operatorname{sinc}(2Wt-n)', 46, frag=False) + '</div></div>')
    out.append(slide(EB2, 'Rebuilding g(t) from its samples', body, st='Derivation · part 2', aside='Slide 11, notes p. 4. Learns: the interpolation formula.', k=0.9))

    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1140px 1fr;gap:30px;align-items:center">'
            f'<div>{fig_interp()}</div><div>'
            '<p class="lead" style="font-size:36px">Here <span class="m">W=20</span> Hz, so <span class="m">T_s=1/(2W)=0.025</span> s.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:24px">The weighted sinc of sample <span class="m">n</span> equals <span class="m">g(nT_s)</span> at <span class="m">t=nT_s</span> and 0 at every other sample time.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:24px">So the sum passes through every sample, and between samples the sincs fill in the smooth curve.</p>'
            '</div></div></div>')
    out.append(slide(EB2, 'Sinc interpolation', body, aside='Slide 12, notes p. 4. Learns: what the interpolation formula does, on a plotted example (signal with 6 Hz and 14 Hz terms).'))

    body = ('<div class="stage" style="align-items:flex-start">'
            + note('Sampling theorem', 'A signal with <span class="m">G(f)=0</span> for <span class="m">|f|\\ge W</span> is fully described by its samples taken at <span class="m">f_s\\ge 2W</span>. A low-pass filter, or the sinc sum, gives it back exactly.', frag=False, style='width:1500px')
            + '<p class="lead f" style="margin-top:44px">If <span class="m">f_s&lt;2W</span>, exact recovery is no longer guaranteed: for a spectrum that fills the band, the copies overlap (aliasing), and no filter can undo it.</p>'
            + '<p class="lead f" style="margin-top:24px">Real systems sample faster than <span class="m">2W</span>, so that a practical filter fits in the gap between the copies.</p></div>')
    out.append(slide(EB2, 'The sampling theorem', body, aside='Slide 12, notes p. 4. Learns: the theorem in one statement and why practice oversamples.'))

    # Example 1
    stmt = 'A baseband signal <i>x</i>(<i>t</i>) has a bandwidth of 40 kHz: its highest frequency is 40 kHz.'
    qs = [('a', 'Find the Nyquist sampling rate.', True), ('b', 'A guard band of 10 kHz is placed between the spectral copies. Find the minimum sampling rate.', True),
          ('c', 'Let <i>y</i>(<i>t</i>) = <i>x</i>(<i>t</i>) cos(80000π<i>t</i>). Find the Nyquist rate of <i>y</i>(<i>t</i>).', False)]
    st.reset()
    sol = (solhead('SOLUTION (a), (b)') + st('f_s=2W=2(40\\ \\text{kHz})=\\R{80\\ \\text{kHz}}', 'Nyquist rate: twice the highest frequency', gap=0, size=42)
           + st('f_s-W=W+10\\ \\text{kHz}', 'the next copy starts at fs − W; it must sit 10 kHz above W', size=42)
           + st('f_s=2(40)+10=\\R{90\\ \\text{kHz}}', 'solve step 2 for fs', size=42)
           + f'<div class="f" style="margin-top:12px">{fig_ex1b()}</div>')
    out.append(example(EB2, 'Sampling rates and a guard band', 'Example 1 · parts (a) and (b)', 'EXAMPLE', stmt, qs, sol))
    qs2 = [(a, b, not c) for a, b, c in qs]
    st.reset()
    sol = (solhead('SOLUTION (c)') + st('\\cos(2\\pi f_ct)=\\tfrac12 e^{\\,j2\\pi f_ct}+\\tfrac12 e^{-j2\\pi f_ct},\\quad f_c=40\\ \\text{kHz}', 'Euler; 80000π t = 2π(40 000)t', gap=0, size=40)
           + st('Y(f)=\\tfrac12X(f-f_c)+\\tfrac12X(f+f_c)', 'multiplying by e^{j2πfct} shifts the spectrum by fc', size=40)
           + f'<div class="f" style="margin-top:12px">{fig_ex1c()}</div>'
           + st('f_{\\max}=f_c+W=80\\ \\text{kHz}\\ \\Rightarrow\\ f_s=\\R{160\\ \\text{kHz}}', 'highest frequency of Y, then the Nyquist rate', size=40))
    out.append(example(EB2, 'Sampling rates and a guard band', 'Example 1 · part (c)', 'EXAMPLE', stmt, qs2, sol))
    body = ('<div class="stage"><p class="lead">Sampled at <span class="m">f_s=160</span> kHz, the spectrum of <span class="m">y(t)</span> repeats every 160 kHz.</p>'
            f'<div class="f" style="margin-top:24px">{fig_ex1c_sampled()}</div>'
            '<p class="lead f" style="margin-top:20px">Neighbouring copies just touch at <span class="m">\\pm80</span> kHz: this is Case II, Nyquist-rate sampling.</p></div>')
    out.append(slide(EB2, 'Sampling rates and a guard band', body, st='Example 1 · part (c), the sampled spectrum', aside='Slide 14, notes p. 4. Learns: the sampled spectrum of y(t) at 160 kHz.'))

    # extra examples
    st.reset()
    sol = (solhead() + st('\\cos\\!\\left(2\\pi\\,7000\\,\\tfrac{n}{10\\,000}\\right)=\\cos(2\\pi\\,0.7\\,n)', 'sample at t = n/fs', gap=0, size=38)
           + st('=\\cos(2\\pi n-2\\pi\\,0.3\\,n)=\\cos(2\\pi\\,0.3\\,n)', 'cos(2πn − x) = cos x for every integer n', size=38, gap=16)
           + st('=\\cos\\!\\left(2\\pi\\,3000\\,\\tfrac{n}{10\\,000}\\right)\\ \\Rightarrow\\ \\R{3\\ \\text{kHz}}', 'the same samples as a 3 kHz tone', size=38, gap=16)
           + f'<div class="f" style="margin-top:8px">{fig_alias()}</div>')
    stmt = ('A tone cos(2π·7000<i>t</i>) is sampled at <i>f<sub>s</sub></i> = 10 kHz, below its Nyquist rate of 14 kHz. '
            'The samples go to an ideal low-pass filter with gain <i>T<sub>s</sub></i> and cutoff 5 kHz.')
    qs = [('a', 'Which lower frequency gives the same samples?', True), ('b', 'What does the filter output?', False)]
    out.append(example(EB2, 'Aliasing of a tone', 'Extra example · part (a)', 'EXTRA EXAMPLE', stmt, qs, sol))
    st.reset()
    sol = (solhead('SOLUTION (b)') + st('\\cos(2\\pi f_0t)\\ \\longleftrightarrow\\ \\tfrac12\\delta(f-f_0)+\\tfrac12\\delta(f+f_0),\\quad f_0=7\\ \\text{kHz}', 'spectrum of the tone: two lines', gap=0, size=36)
           + st('G_\\delta(f)=f_s\\sum_n \\tfrac12\\big[\\delta(f-7-10n)+\\delta(f+7-10n)\\big]', 'sampling copies the lines every fs = 10 kHz (f in kHz)', size=34)
           + st('|f|&lt;5:\\quad f=7-10=-3,\\quad f=-7+10=3', 'only n = ±1 puts a line inside the passband', size=36)
           + st('T_s\\cdot f_s\\cdot\\tfrac12\\big[\\delta(f-3)+\\delta(f+3)\\big]\\ \\Rightarrow\\ \\R{\\cos(2\\pi\\,3000\\,t)}', 'gain Ts cancels fs; two half-lines at ±3 kHz are a cosine', size=36)
           + '<p class="ann f" style="margin-top:16px">The output is the 3 kHz alias, not the 7 kHz tone that was sent.</p>')
    out.append(example(EB2, 'Aliasing of a tone', 'Extra example · part (b)', 'EXTRA EXAMPLE', stmt, [(a, b, not c) for a, b, c in qs], sol, k=0.95))

    st.reset()
    sol = (solhead() + st('\\operatorname{sinc}(at)\\ \\longleftrightarrow\\ \\frac{1}{a}\\operatorname{rect}\\!\\left(\\frac{f}{a}\\right),\\quad a=200', 'transform pair; rect(u) = 1 for |u| < ½', gap=0, size=40)
           + st('|f|<100\\ \\Rightarrow\\ W=100\\ \\text{Hz},\\ f_s=\\R{200\\ \\text{Hz}}', 'the rect has width a = 200 Hz, half on each side', size=40)
           + st('g^2(t)\\ \\longleftrightarrow\\ G(f)*G(f)', 'product in time is convolution in frequency', size=40)
           + st('W=100+100=200\\ \\text{Hz}\\ \\Rightarrow\\ f_s=\\R{400\\ \\text{Hz}}', 'G * G is nonzero for |f| < 100 + 100: the half-widths add', size=40))
    out.append(example(EB2, 'Nyquist rate of a squared signal', 'Extra example', 'EXTRA EXAMPLE',
                       'Let <i>g</i>(<i>t</i>) = sinc(200<i>t</i>), with sinc(<i>x</i>) = sin(π<i>x</i>)/(π<i>x</i>).',
                       [('a', 'Find the Nyquist rate of <i>g</i>(<i>t</i>).', True), ('b', 'Find the Nyquist rate of <i>g</i><sup>2</sup>(<i>t</i>).', True)], sol))

    st.reset()
    sol = (solhead() + st('\\cos\\!\\left(2\\pi W\\tfrac{n}{2W}\\right)=\\cos(\\pi n)=(-1)^n', 'sample times t = n/(2W)', gap=0, size=40)
           + st('\\sin\\!\\left(2\\pi W\\tfrac{n}{2W}\\right)=\\sin(\\pi n)=0', 'every sample of the sine is zero', size=40)
           + f'<div class="f" style="margin-top:8px">{fig_edge()}</div>'
           + '<p class="ann f" style="margin-top:4px">The sine is lost. A tone at <i>f</i><sub>0</sub> needs <span class="m">f_s&gt;2f_0</span>; the theorem asks for no content at <span class="m">|f|=W</span>.</p>')
    out.append(example(EB2, 'A tone at the band edge', 'Extra example · limit case', 'EXTRA EXAMPLE',
                       'Sample cos(2π<i>W</i><i>t</i>) and sin(2π<i>W</i><i>t</i>) at exactly <i>f<sub>s</sub></i> = 2<i>W</i>.',
                       [('a', 'Find the samples of each tone.', True), ('b', 'Can both tones be recovered?', True)], sol))

    out.append(summary_slide(EB2, 'Sampling and reconstruction', [
        ('Sampled spectrum', M('G_\\delta(f)=f_s\\sum_n G(f-nf_s)', 42)),
        ('Nyquist rate', M('f_s\\ge 2W\\quad(\\text{no aliasing})', 42)),
        ('Ideal filter at f<sub>s</sub> = 2W', M('h(t)=\\operatorname{sinc}(2Wt)', 42)),
        ('Interpolation at f<sub>s</sub> = 2W', M('g(t)=\\sum_n g\\!\\left(\\tfrac{n}{2W}\\right)\\operatorname{sinc}(2Wt-n)', 40))],
        'use the bandwidth of the message for a modulated signal; the highest frequency is <span class="m">f_c+W</span>, not <span class="m">W</span>.'))
    return out
