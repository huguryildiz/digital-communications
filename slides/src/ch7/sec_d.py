"""Section 7 (line codes) and Section 8 (image quantization), and the chapter summary."""
import math
from lib import *

st = Steps()
EB7, EB8 = 'Line Codes', 'Image Quantization'
CODES = [('unipolar NRZ', 'unrz'), ('polar NRZ', 'pnrz'), ('unipolar RZ', 'urz'), ('bipolar RZ (AMI)', 'ami'), ('Manchester', 'man')]


def wave(bits, code):
    """Breakpoints (t, level) of a line-coded waveform, amplitude 1, bit time 1."""
    pts, sign = [], 1
    for k, b in enumerate(bits):
        if code == 'unrz': seg = [(k, b), (k + 1, b)]
        elif code == 'pnrz': seg = [(k, 1 if b else -1), (k + 1, 1 if b else -1)]
        elif code == 'urz': seg = [(k, b), (k + .5, b), (k + .5, 0), (k + 1, 0)]
        elif code == 'ami':
            if b: seg = [(k, sign), (k + .5, sign), (k + .5, 0), (k + 1, 0)]; sign = -sign
            else: seg = [(k, 0), (k + 1, 0)]
        else:
            a = 1 if b else -1
            seg = [(k, a), (k + .5, a), (k + .5, -a), (k + 1, -a)]
        if pts and pts[-1][1] != seg[0][1]: pts.append((k, seg[0][1]))
        pts += seg
    return pts


def fig_codes(bits, codes=CODES, w=1100, rowh=150, scale=0.82, label=''):
    n = len(bits)
    s = ''
    for i, (name, c) in enumerate(codes):
        y0 = 70 + i * rowh
        p = Plot(70, y0 + 20, w - 160, rowh - 70, (0, n), (-1.3, 1.3), xname='*t*' if i == len(codes) - 1 else '', xt=[(k, '') for k in range(n + 1)], yt=[(1, '*A*'), (-1, '−*A*')] if c != 'unrz' and c != 'urz' else [(1, '*A*')], tsize=22)
        for k in range(n + 1): p.vline(k, color='#E1E4EE', dash='', width=1.5, y0=-1.3, y1=1.3)
        p.path(wave(bits, c), color=BLUE, width=3.5)
        p.text(0, 1.55, name, 24, 'start', NAVY, dx=26, weight=700)
        if i == len(codes) - 1:
            for k in range(1, n + 1): p.text(k, -1.3, f'{k}*T*_{{*b*}}', 22, dy=30)
        if i == 0:
            for k, b in enumerate(bits): p.text(k + .5, 2.5, str(b), 26, color=RED, weight=700)
        s += p.svg()
    return svg(w, 110 + rowh * len(codes), s, label or 'Line-code waveforms for the bits ' + ' '.join(map(str, bits)), scale=scale)


def psd(code, f):
    """PSD continuous part divided by A^2 Tb, f in units of 1/Tb."""
    sc = lambda x: sinc(x)
    if code == 'unrz': return 0.25 * sc(f) ** 2
    if code == 'pnrz': return sc(f) ** 2
    if code == 'urz': return sc(f / 2) ** 2 / 16
    if code == 'ami': return 0.25 * sc(f / 2) ** 2 * math.sin(math.pi * f) ** 2
    return sc(f / 2) ** 2 * math.sin(math.pi * f / 2) ** 2


def fig_psd():
    p = Plot(90, 60, 1050, 430, (0, 2.05), (0, 1.08), xname='*f* *T*_{*b*}', yname='*S*(*f*) / (*A*^{2}*T*_{*b*})', xt=[(k / 2, f'{k/2:g}') for k in range(1, 5)], yt=[(k / 4, f'{k/4:g}') for k in range(1, 5)], grid=True)
    cols = {'unrz': NAVY, 'pnrz': BLUE, 'urz': GREEN, 'ami': RED, 'man': GOLD}
    for name, c in CODES:
        p.curve(lambda f, c=c: psd(c, f), 0, 2.05, n=500, color=cols[c], width=3.5)
    p.impulse(0.012, 0.6, color=NAVY)
    p.impulse(0.045, 0.3, color=GREEN)
    p.impulse(1.0, 0.25, color=GREEN)
    s = p.svg()
    for i, (name, c) in enumerate(CODES):
        s += lab(1190, 110 + 50 * i, name, 26, 'start', cols[c], 700)
    s += lab(1190, 390, 'arrows: spectral lines of the', 24, 'start', INK) + lab(1190, 425, 'unipolar codes (not to scale)', 24, 'start', INK)
    return svg(1500, 560, s, 'Power spectral densities of five line codes against f Tb from 0 to 2; polar NRZ peaks at 1 at zero frequency; AMI and Manchester are zero at f = 0; unipolar codes carry spectral lines', scale=0.88)


def fig_tri():
    p = Plot(60, 60, 640, 240, (-2, 2), (0, 1.2), xname='*τ*', yname='*R*(*τ*)', xt=[(-1, '−*T*_{*b*}'), (0, '0'), (1, '*T*_{*b*}')], yt=[(1, '*A*^{2}')])
    p.path([(-2, 0), (-1, 0), (0, 1), (1, 0), (2, 0)], color=BLUE)
    return svg(760, 340, p.svg(), 'Autocorrelation of the polar NRZ wave: a triangle of height A squared, zero beyond plus and minus Tb', scale=0.9)


def fig_droop():
    bits = [1, 0, 1, 1, 1, 1, 1, 1, 0, 1]
    tau, dt = 2.5, 0.005
    x = lambda t: bits[min(int(t), len(bits) - 1)]
    pts, y, prev = [], 0.0, 0
    for i in range(int(len(bits) / dt) + 1):
        t = i * dt
        cur = x(t)
        y = y + (cur - prev) - y * dt / tau
        prev = cur
        pts.append((t, y))
    p = Plot(70, 60, 1000, 160, (0, 10), (-0.4, 1.2), xname='', xt=[(k, '') for k in range(11)])
    p.path(wave(bits, 'unrz'), color=BLUE)
    for k, b in enumerate(bits): p.text(k + .5, 1.15, str(b), 24, color=RED, weight=700)
    p.text(0, 1.45, 'sent: unipolar NRZ', 24, 'start', NAVY, weight=700)
    p2 = Plot(70, 330, 1000, 200, (0, 10), (-1, 1.2), xname='*t*', xt=[(k, '') for k in range(11)])
    p2.path(pts, color=RED)
    p2.text(0, 1.45, 'after a series capacitor (AC coupling)', 24, 'start', NAVY, weight=700)
    p2.text(5.5, 0.85, 'the level sags', 24, 'start', RED, weight=600)
    return svg(1160, 590, p.svg() + p2.svg(), 'A unipolar NRZ wave with a long run of ones and its version after AC coupling: during the run the level decays toward zero', scale=0.82)


def fig_ex5():
    m = lambda t: 8 * abs(sinc(t - 2))
    p = Plot(80, 60, 900, 330, (0, 3.75), (0, 8.6), xname='*t* (s)', yname='*m*(*t*)', xt=[(k * .6, f'{k*.6:.1f}') for k in range(7)], yt=[(k, str(k)) for k in (2, 4, 6, 8)], grid=True)
    p.curve(m, 0, 3.7, n=700, color=BLUE)
    for k in range(7):
        t = k * .6; v = m(t); q = max(math.ceil(v), 1) - 0.5
        p.raw(f'<circle cx="{p.X(t):.1f}" cy="{p.Y(q):.1f}" r="13" fill="none" stroke="{GREEN}" stroke-width="3.5"/>')
        p.dot(t, v, RED, 7)
    p.text(3.75, 8.3, 'red: samples', 24, 'end', RED, weight=700)
    p.text(3.75, 7.4, 'green rings: quantized levels', 24, 'end', GREEN, weight=700)
    return svg(1060, 450, p.svg(), 'The pulse m(t) = 8|sinc(t − 2)| from 0 to 3.6 s with seven samples every 0.6 s (red) and their quantized levels (green)', scale=0.8)


def fig_ex5_nrz():
    bits = [int(c) for c in '000001001111110000001']
    p = Plot(70, 50, 1450, 140, (0, 21), (-1.3, 1.3), xname='*t* (s)', xt=[(k, f'{k*0.2:.1f}' if k % 3 == 0 else '') for k in range(22)], yt=[(1, '1'), (-1, '−1')])
    for k in range(0, 22, 3): p.vline(k, color=NAVY, dash='', width=2, y0=-1.3, y1=1.3)
    p.path(wave(bits, 'pnrz'), color=BLUE, width=3.5)
    for k, b in enumerate(bits): p.text(k + .5, 1.45, str(b), 22, color=RED, weight=700)
    return svg(1600, 260, p.svg(), 'Polar NRZ waveform of the 21 bits 000 001 001 111 110 000 001, bit time 0.2 s; thick lines mark the start of each sample word', scale=0.7)


def fig_ex5_io():
    p = Plot(70, 60, 620, 320, (0, 8.4), (0, 8.2), xname='*m*', yname='ℚ(*m*)', xt=[(k, str(k)) for k in range(9)], yt=[(k + .5, f'{k+.5:g}') for k in (0, 3, 7)], grid=True)
    pts = []
    for k in range(8): pts += [(k, k + .5), (k + 1, k + .5)]
    p.path(pts, color=BLUE)
    for k in range(8): p.text(k + .5, k + .5, f'{k:03b}', 20, color=RED, dy=-10, weight=700)
    return svg(800, 430, p.svg(), 'Eight-level uniform quantizer on [0, 8]: output k + 0.5 for k < m ≤ k + 1 (m = 0 joins the lowest cell), with three-bit codes 000 to 111', scale=0.94)


def image(L, n=24, px=10):
    f = lambda x, y: 0.5 + 0.3 * math.sin(2 * math.pi * x / 19 + 0.6) * math.cos(2 * math.pi * y / 23) + 0.2 * math.cos(2 * math.pi * (x + 1.6 * y) / 31)
    s = ''
    for y in range(n):
        row = []
        for x in range(n):
            v = min(255, max(0, round(255 * f(x, y))))
            if L < 256:
                q = 256 / L
                v = min(255, round(math.floor(v / q) * q + q / 2))
            row.append(v)
        x0 = 0
        while x0 < n:
            x1 = x0
            while x1 + 1 < n and row[x1 + 1] == row[x0]: x1 += 1
            g = f'#{row[x0]:02x}{row[x0]:02x}{row[x0]:02x}'
            s += f'<rect x="{x0*px}" y="{y*px}" width="{(x1-x0+1)*px+0.6:.1f}" height="{px+0.6:.1f}" fill="{g}"/>'
            x0 = x1 + 1
    return svg(n * px, n * px, s, f'Synthetic grey-scale image of {n} by {n} pixels quantized to {L} levels', scale=1)


def build():
    out = []
    out.append(opener(7, 'Line Codes'))
    bits = [0, 1, 1, 0, 1, 0, 0, 1]
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:600px 1fr;gap:30px;align-items:center"><div>'
            '<p class="lead" style="font-size:36px"><span class="term">Line coding</span> turns the PCM bits into a waveform that a cable or wire can carry.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:24px">The choice of pulse sets the DC level, the bandwidth and how easily the receiver finds the bit timing.</p>'
            '<p class="ann f" style="margin-top:24px">Wired links such as Ethernet and telephone lines use line codes.</p>'
            f'</div><div class="f">{fig_codes(bits, scale=0.78)}</div></div></div>')
    out.append(slide(EB7, 'Five line codes', body, aside='Slide 35, notes p. 11. Learns: what a line code is; the five codes drawn for one bit pattern.'))

    rows = [('unipolar NRZ', '$+A$ for the whole bit', '0', 'on-off signalling'),
            ('polar NRZ', '$+A$ for the whole bit', '$-A$ for the whole bit', 'antipodal signalling'),
            ('unipolar RZ', '$+A$ for the first half, then 0', '0', 'returns to zero'),
            ('bipolar RZ (AMI)', '$+A$ and $-A$ in turn, first half', '0', 'alternate mark inversion'),
            ('Manchester', '$+A$ then $-A$', '$-A$ then $+A$', 'split phase')]
    tr = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    body = ('<div class="stage"><table class="tbl" style="font-size:34px"><tr><th>code</th><th>bit 1</th><th>bit 0</th><th>also called</th></tr>' + tr + '</table>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:40px">'
            + note('NRZ', 'Non-return-to-zero: the level holds for the whole bit time <span class="m">T_b</span>.', frag=False)
            + note('RZ', 'Return-to-zero: the pulse lasts <span class="m">T_b/2</span>, then the line goes back to 0.', frag=False, green=True) + '</div></div>')
    out.append(slide(EB7, 'The rules of the five codes', body, aside='Slide 35, notes p. 11. Learns: the mapping rule of each code. Manchester convention: 1 = high then low.'))

    st.reset()
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 720px;gap:30px;align-items:center"><div>'
            '<p class="lead" style="font-size:34px">Polar NRZ with independent, equally likely bits sent as <span class="m">\\pm A</span>, and a start time uniform over one bit and independent of the bits. Compare the wave at <span class="m">t</span> and <span class="m">t+\\tau</span>.</p>'
            + st('|\\tau|\\ge T_b:\\ \\ E[s(t)s(t+\\tau)]=E[a_j]E[a_k]=0', 'the two times lie in different bits: independent, each of mean 0', gap=20, size=38)
            + st('|\\tau|&lt;T_b:\\ \\ \\Pr\\{\\text{same bit}\\}=1-\\frac{|\\tau|}{T_b}', 'a bit edge falls between the two times with probability $|\\tau|/T_b$', size=38)
            + st('R(\\tau)=A^2\\left(1-\\frac{|\\tau|}{T_b}\\right)+0', 'same bit: product $A^2$; different bits: mean 0', size=38)
            + f'</div><div class="f">{fig_tri()}</div></div></div>')
    out.append(slide(EB7, 'Spectrum of polar NRZ', body, st='Derivation · part 1', aside='Derivation added; the notes refer to outside texts for the line-code spectra. Learns: autocorrelation of a random binary wave.'))
    body = ('<div class="stage">'
            + st('\\Lambda(\\tau/T_b)\\ \\longleftrightarrow\\ T_b\\operatorname{sinc}^2(fT_b)', 'transform pair: a unit triangle of half-width $T_b$; $\\operatorname{sinc}(x)=\\sin(\\pi x)/(\\pi x)$', gap=0)
            + st('S(f)=\\mathcal F\\{R(\\tau)\\}=A^2\\,T_b\\operatorname{sinc}^2(fT_b)', 'Wiener–Khinchin: the PSD is the transform of the autocorrelation')
            + '<div class="f" style="margin-top:30px">' + result('S_{\\text{polar NRZ}}(f)=A^2T_b\\operatorname{sinc}^2(fT_b)', 50, frag=False) + '</div>'
            + '<p class="lead f" style="margin-top:34px;font-size:36px">The same steps work for any pulse shape. The next two slides do this once, for every code.</p></div>')
    out.append(slide(EB7, 'Spectrum of polar NRZ', body, st='Derivation · part 2', aside='Learns: the polar NRZ PSD from the triangle autocorrelation.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:34px">Let <span class="m">s(t)=\\sum_k a_k\\,p(t-kT_b-\\theta)</span>: symbols <span class="m">a_k</span> with zero mean, uncorrelated, power <span class="m">\\sigma_a^2</span>; start <span class="m">\\theta</span> uniform on <span class="m">[0,T_b)</span> and independent of the symbols.</p>'
            + st('E[s(t)s(t+\\tau)]=\\sigma_a^2\\sum_k E_\\theta\\big[p(t-kT_b-\\theta)\\,p(t+\\tau-kT_b-\\theta)\\big]', '$E[a_ja_k]=0$ for $j\\ne k$: only the terms with $j=k$ survive', gap=20, size=38)
            + st('=\\frac{\\sigma_a^2}{T_b}\\sum_k\\int_0^{T_b}p(u_k)\\,p(u_k+\\tau)\\,d\\theta=\\frac{\\sigma_a^2}{T_b}\\int_{-\\infty}^{\\infty}p(u)\\,p(u+\\tau)\\,du', 'density $1/T_b$; $u_k=t-kT_b-\\theta$; the $k$ intervals tile the whole line', size=38)
            + st('\\int_{-\\infty}^{\\infty}p(u)\\,p(u+\\tau)\\,du\\ \\longleftrightarrow\\ |P(f)|^2', 'transform of the autocorrelation of a real pulse', size=38)
            + '<div class="f" style="margin-top:18px">' + result('S(f)=\\sigma_a^2\\,\\frac{|P(f)|^2}{T_b}', 44, frag=False) + '</div></div>')
    out.append(slide(EB7, 'The pulse rule', body, st='Derivation · part 1', aside='Derivation added. Learns: the PSD of a random pulse train with uncorrelated symbols. Check: polar NRZ, P = A Tb sinc(fTb), σ² = 1.', k=0.8))
    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:34px">If the symbols are correlated, <span class="m">E[a_ja_k]=R_a(k-j)</span> and the pairs <span class="m">j\\ne k</span> stay.</p>'
            + st('R_s(\\tau)=\\frac{1}{T_b}\\sum_n R_a(n)\\,r_p(\\tau-nT_b),\\quad r_p(\\tau)=\\int p(u)\\,p(u+\\tau)\\,du', 'the same steps, now for every pair at distance $n$ bits', gap=20, size=38)
            + st('r_p(\\tau-nT_b)\\ \\longleftrightarrow\\ |P(f)|^2e^{-j2\\pi nfT_b}', 'a time shift multiplies the transform by a phase', size=38)
            + '<div class="f" style="margin-top:18px">' + result('S(f)=\\frac{|P(f)|^2}{T_b}\\sum_n R_a(n)\\,e^{-j2\\pi nfT_b}', 44, frag=False) + '</div>'
            + '<p class="ann f" style="margin-top:20px">Check: zero-mean, uncorrelated symbols keep only <span class="m">R_a(0)=\\sigma_a^2</span>, which gives part 1 again.</p></div>')
    out.append(slide(EB7, 'The pulse rule', body, st='Derivation · part 2', aside='Derivation added. Learns: the PSD with correlated symbols, used for AMI.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:36px">Manchester is polar signalling (<span class="m">\\sigma_a^2=1</span>) with a split pulse: <span class="m">+A</span> on <span class="m">(0,T_b/2)</span>, <span class="m">-A</span> on <span class="m">(T_b/2,T_b)</span>.</p>'
            + st('P(f)=A\\tfrac{T_b}{2}\\operatorname{sinc}\\!\\big(f\\tfrac{T_b}{2}\\big)\\left[e^{-j\\pi fT_b/2}-e^{-j3\\pi fT_b/2}\\right]', 'two half-bit rectangles centred at $T_b/4$ and $3T_b/4$; time shift multiplies by $e^{-j2\\pi ft_0}$', gap=22, size=40)
            + st('\\left|e^{-j\\pi fT_b/2}-e^{-j3\\pi fT_b/2}\\right|=\\left|e^{j\\pi fT_b/2}-e^{-j\\pi fT_b/2}\\right|=2\\left|\\sin\\!\\big(\\tfrac{\\pi fT_b}{2}\\big)\\right|', 'take out $e^{-j\\pi fT_b}$, which has magnitude 1; Euler', size=40)
            + st('S(f)=\\frac{|P(f)|^2}{T_b}=\\R{A^2T_b\\operatorname{sinc}^2\\!\\big(\\tfrac{fT_b}{2}\\big)\\sin^2\\!\\big(\\tfrac{\\pi fT_b}{2}\\big)}', '$|P|^2=A^2(T_b^2/4)\\operatorname{sinc}^2\\cdot4\\sin^2$', size=40)
            + '<p class="ann f" style="margin-top:14px">At <span class="m">f=0</span> the sine is zero: Manchester has no DC component.</p></div>')
    out.append(slide(EB7, 'Spectrum of Manchester code', body, st='Derivation', aside='Learns: Manchester PSD from the pulse transform.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:36px">Unipolar symbols <span class="m">a_k\\in\\{0,1\\}</span> from independent, equally likely bits have mean ½. Split each into its mean and a polar part: <span class="m">a_k=\\tfrac12+\\tfrac12b_k</span>, <span class="m">b_k=\\pm1</span>.</p>'
            + st('s(t)=\\underbrace{\\tfrac12\\textstyle\\sum_kp(t-kT_b)}_{\\text{periodic}}+\\underbrace{\\tfrac12\\textstyle\\sum_kb_k\\,p(t-kT_b)}_{\\text{polar, }\\sigma^2=1/4}', 'insert the split', gap=22, size=40)
            + st('\\text{periodic part: lines at }f=\\tfrac{n}{T_b},\\ \\text{weights }|c_n|^2,\\ c_n=\\tfrac{1}{2T_b}P\\!\\left(\\tfrac{n}{T_b}\\right)', 'Fourier series of a pulse train with period $T_b$', size=40)
            + st('\\text{polar part: }\\tfrac14\\,\\frac{|P(f)|^2}{T_b}', 'the pulse rule with $\\sigma^2=1/4$', size=40)
            + '<p class="ann f" style="margin-top:16px">The two spectra add: the cross terms carry <span class="m">E[b_k]=0</span> and vanish.</p></div>')
    out.append(slide(EB7, 'Spectra of the unipolar codes', body, st='Derivation · part 1', aside='Learns: a nonzero mean adds spectral lines.'))
    st_ = st('\\text{NRZ: }P(n/T_b)=AT_b\\operatorname{sinc}(n)=0\\ (n\\ne0),\\ c_0=\\tfrac A2', 'only the DC line survives', gap=0, size=38)
    body = ('<div class="stage">' + st_
            + '<div class="f">' + result('S_{\\text{U-NRZ}}=\\frac{A^2T_b}{4}\\operatorname{sinc}^2(fT_b)\\left[1+\\frac{\\delta(f)}{T_b}\\right]', 42, 'margin:10px 0 0 70px', frag=False) + '</div>'
            + st('\\text{RZ: }P=A\\tfrac{T_b}{2}\\operatorname{sinc}\\!\\big(\\tfrac{fT_b}{2}\\big)e^{-j\\pi fT_b/2},\\ \\ |c_n|^2=\\tfrac{A^2}{16}\\operatorname{sinc}^2\\!\\big(\\tfrac n2\\big)', 'half-width pulse; the phase drops out of $|P|^2$; lines at $n=0$ and every odd $n$', gap=24, size=38)
            + '<div class="f">' + result('S_{\\text{U-RZ}}=\\frac{A^2T_b}{16}\\operatorname{sinc}^2\\!\\big(\\tfrac{fT_b}{2}\\big)\\left[1+\\frac{1}{T_b}\\sum_n\\delta\\!\\big(f-\\tfrac{n}{T_b}\\big)\\right]', 42, 'margin:10px 0 0 70px', frag=False) + '</div>'
            + '<p class="ann f" style="margin-top:14px">The line at <span class="m">f=1/T_b</span> is a clock tone: the receiver can lock its timing to it.</p></div>')
    out.append(slide(EB7, 'Spectra of the unipolar codes', body, st='Derivation · part 2', aside='Learns: unipolar NRZ and RZ spectra; the clock line of RZ.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:34px">AMI symbols <span class="m">a_k\\in\\{0,\\pm1\\}</span> are correlated, so use part 2 of the pulse rule, <span class="m">S(f)=\\frac{|P(f)|^2}{T_b}\\sum_n R_a(n)\\,e^{-j2\\pi nfT_b}</span>. Bits are independent and equally likely.</p>'
            + st('R_a(0)=E[a_k^2]=\\Pr\\{1\\}=\\tfrac12', 'a 1 gives $a^2=1$, a 0 gives 0', gap=18, size=38)
            + st('R_a(\\pm1)=\\Pr\\{1,1\\}\\cdot(-1)=-\\tfrac14', 'two 1s in a row have opposite signs', size=38)
            + st('R_a(\\pm n)=0,\\ n\\ge2', 'the sign depends on how many 1s lie between: an odd and an even count are equally likely', size=38)
            + st('\\sum_nR_a(n)e^{-j2\\pi nfT_b}=\\tfrac12-\\tfrac12\\cos(2\\pi fT_b)=\\sin^2(\\pi fT_b)', '$e^{jx}+e^{-jx}=2\\cos x$; $1-\\cos2x=2\\sin^2x$', size=38)
            + '<div class="f" style="margin-top:10px">' + result('S_{\\text{AMI}}=\\frac{A^2T_b}{4}\\operatorname{sinc}^2\\!\\big(\\tfrac{fT_b}{2}\\big)\\sin^2(\\pi fT_b)', 36, 'margin-left:70px;padding:12px 36px', frag=False) + '</div></div>')
    out.append(slide(EB7, 'Spectrum of bipolar RZ (AMI)', body, st='Derivation', aside='Learns: correlated symbols shape the spectrum; AMI has no DC.', k=0.86))

    body = ('<div class="stage">' + f'<div>{fig_psd()}</div>'
            '<div class="f" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px;margin-top:6px">'
            '<p class="ann">Unipolar codes waste power in a DC line; polar NRZ is strong near <span class="m">f=0</span>.</p>'
            '<p class="ann">AMI and Manchester are zero at <span class="m">f=0</span>: they pass through transformers.</p>'
            '<p class="ann">Unipolar RZ and Manchester use half-width pulses: first zero at <span class="m">2/T_b</span>. The AMI first zero stays at <span class="m">1/T_b</span>.</p></div></div>')
    out.append(slide(EB7, 'The five spectra compared', body, aside='Notes p. 11 (spectra only in the notes; redrawn from the formulas). Learns: DC, bandwidth and clock content of each code.'))

    rows = [('unipolar NRZ', 'simple; narrow band', 'DC level; signal droop; long runs of equal bits lose timing'),
            ('polar NRZ', 'simple; no DC line', 'strong low frequencies (droop); no clock; no error check'),
            ('unipolar RZ', 'simple; clock line at $1/T_b$', 'twice the bandwidth of NRZ; DC level'),
            ('bipolar RZ (AMI)', 'no DC; many single errors are detected', 'no clock line; long runs of 0s lose timing'),
            ('Manchester', 'no DC; a transition in every bit', 'twice the bandwidth; no error correction')]
    tr = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    body = ('<div class="stage"><table class="tbl" style="font-size:32px"><tr><th>code</th><th>strengths</th><th>weaknesses</th></tr>' + tr + '</table>'
            '<p class="ann f" style="margin-top:30px">AMI detects an error that leaves two marks of the same sign in a row (a code violation). It cannot correct it, and a lost mark shows only at the next mark.</p></div>')
    out.append(slide(EB7, 'Strengths and weaknesses', body, aside='Notes p. 12. Learns: a comparison table, written from the spectra above.'))

    body = ('<div class="stage"><div style="display:grid;grid-template-columns:960px 1fr;gap:40px;align-items:center">'
            f'<div>{fig_droop()}</div><div>'
            '<p class="lead" style="font-size:36px">Many links pass the signal through a series capacitor or a transformer. Both block DC: they act as high-pass filters.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:24px">A long run of equal bits is almost DC, so it sags toward zero: <span class="term">signal droop</span>.</p>'
            '<p class="ann f" style="margin-top:24px">AMI and Manchester have zero PSD at <span class="m">f=0</span> and little power near it, so they droop much less.</p></div></div></div>')
    out.append(slide(EB7, 'Signal droop', body, aside='Notes p. 12. Learns: why low-frequency content is a problem on AC-coupled links.'))

    # Example 5
    stmt = ('The pulse $m(t)=8|\\operatorname{sinc}(t-2)|$ on $0\\le t\\le3.6$ s is sampled every 0.6 s. An 8-level uniform quantizer on $[0,8]$ and natural binary code follow. '
            'The bits are sent with polar NRZ. Here $\\operatorname{sinc}(x)=\\sin(\\pi x)/(\\pi x)$.')
    qs = [('a', 'Find the samples.', True), ('b', 'Quantize and encode them.', False), ('c', 'Draw the polar NRZ waveform.', False)]
    body = ('<div class="stage"><div style="display:grid;grid-template-columns:1fr 760px;gap:40px;align-items:center"><div>'
            '<p class="lead" style="font-size:36px">The quantizer of Example 5: 8 levels on <span class="m">[0,8]</span>, so <span class="m">\\Delta=1</span>.</p>'
            '<p class="lead f" style="font-size:36px;margin-top:24px">Each input in <span class="m">(k,k+1]</span> becomes <span class="m">k+0.5</span> and is sent as the 3-bit binary number <span class="m">k</span>. As in Section 3, the end point <span class="m">m=0</span> joins the lowest cell.</p>'
            f'</div><div class="f">{fig_ex5_io()}</div></div></div>')
    out.append(slide(EB7, 'Sampling, quantizing and line coding a pulse', body, st='Example 5 · the quantizer', aside='Slide 36, notes p. 12. Learns: the input–output staircase and codes used in Example 5.'))
    st.reset()
    sol = (solhead('SOLUTION (a)') + f'<div class="f">{fig_ex5()}</div>'
           + st('m(0.6)=8\\left|\\frac{\\sin(-1.4\\pi)}{-1.4\\pi}\\right|=8\\cdot\\frac{0.951}{4.398}=1.73', 'one sample worked out; $\\sin(1.4\\pi)=-0.951$', gap=4, size=34)
           + '<table class="tbl f" style="font-size:28px;margin-top:10px"><tr><th>$t$ (s)</th><td>0</td><td>0.6</td><td>1.2</td><td>1.8</td><td>2.4</td><td>3.0</td><td>3.6</td></tr>'
             '<tr><th>$m(t)$</th><td>0</td><td>1.73</td><td>1.87</td><td>7.48</td><td>6.05</td><td>0</td><td>1.51</td></tr></table>')
    out.append(example(EB7, 'Sampling, quantizing and line coding a pulse', 'Example 5 · part (a)', 'EXAMPLE', stmt, qs, sol, cols=560, long=True))
    st.reset()
    sol = (solhead('SOLUTION (b)') + '<div style="display:flex;gap:20px;align-items:center"><div>'
           + st('\\Delta=\\frac{8-0}{8}=1', 'range over number of levels', gap=0, size=38)
           + st('k=\\max(\\lceil m\\rceil,1)-1,\\ \\ \\mathbb{Q}=k+0.5', 'cell number; the bottom input 0 joins cell 0', size=38)
           + st('1.73\\to k=2-1=1\\to \\mathbb{Q}=1.5\\to 001', 'example: one sample', size=38)
           + '</div></div>'
           + '<table class="tbl f" style="font-size:28px;margin-top:6px"><tr><th>$m$</th><td>0</td><td>1.73</td><td>1.87</td><td>7.48</td><td>6.05</td><td>0</td><td>1.51</td></tr>'
             '<tr><th>$\\mathbb{Q}$</th><td>0.5</td><td>1.5</td><td>1.5</td><td>7.5</td><td>6.5</td><td>0.5</td><td>1.5</td></tr>'
             '<tr><th>code</th><td>000</td><td>001</td><td>001</td><td>111</td><td>110</td><td>000</td><td>001</td></tr></table>')
    out.append(example(EB7, 'Sampling, quantizing and line coding a pulse', 'Example 5 · part (b)', 'EXAMPLE', stmt, [(a, b, not c) if a != 'c' else (a, b, False) for a, b, c in qs], sol, cols=560, long=True, k=0.84))
    st.reset()
    sol = (solhead('SOLUTION (c)') + st('7\\ \\text{samples}\\times3\\ \\text{bits}=21\\ \\text{bits},\\quad T_b=\\frac{T_s}{3}=\\frac{0.6}{3}=0.2\\ \\text{s}', 'three bits must fit in each sampling period', gap=0, size=38)
           + st('1\\to+1,\\quad 0\\to-1', 'polar NRZ rule, $A=1$', size=38)
           + f'<div class="f" style="margin-top:14px">{fig_ex5_nrz()}</div>')
    out.append(example(EB7, 'Sampling, quantizing and line coding a pulse', 'Example 5 · part (c)', 'EXAMPLE', stmt, [(a, b, a == 'c') for a, b, c in qs], sol, cols=480, long=True))

    st.reset()
    bits2 = [1, 0, 1, 1, 0, 0, 0, 1]
    sol = (solhead() + f'<div class="f">{fig_codes(bits2, codes=[("bipolar RZ (AMI)", "ami"), ("Manchester", "man")], w=1000, rowh=170, scale=0.9)}</div>'
           + st('\\text{AMI: }\\big[(+A)+(-A)+(+A)+(-A)\\big]\\tfrac{T_b}{2}=0', 'four half-bit pulses of alternating sign: their areas cancel', gap=4, size=38)
           + st('\\text{Manchester: }(+A)\\tfrac{T_b}{2}+(-A)\\tfrac{T_b}{2}=0', 'in every bit, so in all 8 bits; $\\text{average}=\\text{area}/8T_b=0$', size=38))
    out.append(example(EB7, 'AMI and Manchester waveforms', 'Extra example', 'EXTRA EXAMPLE',
                       'Send the bits 1 0 1 1 0 0 0 1.',
                       [('a', 'Draw the AMI and the Manchester waveforms.', True), ('b', 'Show that both have zero average over the 8 bits.', True)], sol, k=0.93))

    st.reset()
    sol = (solhead() + st('T_b=\\frac{1}{R_b}=1\\ \\mu\\text{s}', 'bit time', gap=0, size=40)
           + st('\\operatorname{sinc}^2(fT_b)=0\\ \\text{at}\\ f=\\tfrac{1}{T_b}\\ \\Rightarrow\\ \\text{NRZ: }\\R{1\\ \\text{MHz}}', 'first zero of $\\operatorname{sinc}^2$ for the full-width pulse', size=40)
           + st('\\operatorname{sinc}^2\\!\\big(\\tfrac{fT_b}{2}\\big)=0\\ \\text{at}\\ f=\\tfrac{2}{T_b}\\ \\Rightarrow\\ \\R{2\\ \\text{MHz}}', 'unipolar RZ and Manchester: the half-width pulse puts the first zero twice as far out', size=40)
           + st('\\sin^2(\\pi fT_b)=0\\ \\text{at}\\ f=\\tfrac{1}{T_b}\\ \\Rightarrow\\ \\text{AMI: }\\R{1\\ \\text{MHz}}', 'AMI\'s extra factor zeroes it already at $1/T_b$', size=40)
           + '<p class="ann f" style="margin-top:12px">Check at $f=0$: the AMI and Manchester formulas give 0, which matches their zero average.</p>')
    out.append(example(EB7, 'Bandwidth of the line codes', 'Extra example', 'EXTRA EXAMPLE',
                       'Bits are sent at $R_b=1$ Mb/s. Take the bandwidth to be the first zero of the PSD above $f=0$.',
                       [('a', 'Find this bandwidth for each of the five codes.', True)], sol, k=0.9))

    out.append(summary_slide(EB7, 'Line codes', [
        ('Pulse rule (zero-mean, uncorrelated symbols)', M('S(f)=\\sigma_a^2\\,\\frac{|P(f)|^2}{T_b}', 42)),
        ('Polar NRZ', M('A^2T_b\\operatorname{sinc}^2(fT_b)', 42)),
        ('Manchester', M('A^2T_b\\operatorname{sinc}^2\\!\\big(\\tfrac{fT_b}{2}\\big)\\sin^2\\!\\big(\\tfrac{\\pi fT_b}{2}\\big)', 38)),
        ('No DC', '<p class="lead" style="font-size:34px">AMI and Manchester: zero PSD at $f=0$, much less droop.</p>')],
        'apply the pulse rule to AMI or the unipolar codes; their symbols are correlated or have a nonzero mean.'))

    # ---------------- Section 8
    out.append(opener(8, 'Image Quantization'))
    imgs = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{image(L)}<p class="ann" style="font-size:28px">{L} levels{" (8 bits)" if L == 256 else ""}</p></div>' for L in (256, 32, 16, 8, 4, 2))
    body = ('<div class="stage"><p class="lead" style="font-size:36px">An 8-bit grey-scale image stores each pixel as a number from 0 (black) to 255 (white): 8 bits. Fewer levels need fewer bits, but steps appear.</p>'
            f'<div class="f" style="display:flex;gap:30px;margin-top:30px">{imgs}</div>'
            '<p class="ann f" style="margin-top:20px">From 8 levels down, smooth shading turns into flat bands with false edges (false contours).</p></div>')
    out.append(slide(EB8, 'Fewer grey levels', body, aside='Slide 37, notes p. 12. Learns: the visible effect of coarse quantization; own synthetic image.'))

    st.reset()
    body = ('<div class="stage"><p class="lead" style="font-size:36px">Each pixel is rounded on its own, with a uniform midrise rule on <span class="m">[x_{\\min},x_{\\max})</span>. Its cells are closed on the left, <span class="m">[x_{\\min}+kq,\\,x_{\\min}+(k+1)q)</span>:</p>'
            + result('\\mathbb{Q}(x)=\\left\\lfloor\\frac{x-x_{\\min}}{q}\\right\\rfloor q+\\frac q2+x_{\\min},\\qquad q=\\frac{x_{\\max}-x_{\\min}}{L}', 44, 'margin:20px 0', frag=False)
            + st('x_{\\min}=0,\\ x_{\\max}=256,\\ L=4:\\ q=64', '$x_{\\max}=256$ is one past the brightest value 255: the values 0 … 255 fill $[0,256)$', gap=10, size=40)
            + st('\\mathbb{Q}(200)=\\lfloor200/64\\rfloor\\cdot64+32=3\\cdot64+32=\\R{224}', 'cell 3 of 0 … 3', size=40)
            + st('512\\times512\\times2=524\\,288\\ \\text{bits}\\ \\ \\text{vs}\\ \\ 512\\times512\\times8=2\\,097\\,152', 'storage for a $512\\times512$ image: 2 bits instead of 8 per pixel', size=40)
            + '<p class="ann f" style="margin-top:12px">Pixel-by-pixel rounding is scalar quantization; quantizing blocks of pixels together is vector quantization. Coarse quantization is lossy compression; JPEG, for example, quantizes transform coefficients of pixel blocks.</p></div>')
    out.append(slide(EB8, 'The pixel quantizer', body, aside='Notes p. 12 (formula only in the notes). Learns: the pixel quantizer as a shifted midrise quantizer; storage saving.', k=0.92))

    st.reset()
    sol = (solhead() + st('q=\\frac{255-0}{4}=63.75', 'with $x_{\\max}=255$', gap=0, size=40)
           + st('\\left\\lfloor\\frac{255}{63.75}\\right\\rfloor=\\lfloor4\\rfloor=4', 'the brightest pixel falls in cell 4, but cells are 0 … 3', size=40)
           + st('\\mathbb{Q}(255)=4(63.75)+31.9=286.9>255', 'outside the range', size=40)
           + st('k=\\min\\!\\left(\\left\\lfloor\\tfrac{x-x_{\\min}}{q}\\right\\rfloor,\\,L-1\\right)\\ \\Rightarrow\\ \\mathbb{Q}(255)=\\R{223.1}', 'fix: clip the cell number to $L-1$', size=40))
    out.append(example(EB8, 'The top pixel value', 'Extra example · limit case', 'EXTRA EXAMPLE',
                       'Quantize an 8-bit image to $L=4$ levels with $x_{\\min}=0$ and $x_{\\max}=255$.',
                       [('a', 'Apply the formula to the brightest pixel, $x=255$.', True), ('b', 'What goes wrong, and how is it fixed?', True)], sol))

    st.reset()
    sol = (solhead() + st('L=2^3=8,\\quad q=\\frac{256-0}{8}=\\R{32}', '$x_{\\min}=0$, $x_{\\max}=256$', gap=0)
           + st('512\\times512\\times3=\\R{786\\,432\\ \\text{bits}}', 'three bits for each of the 262 144 pixels')
           + st('\\mathbb{Q}(100)=\\lfloor100/32\\rfloor\\cdot32+16=3\\cdot32+16=112', 'cell 3 of 0 … 7')
           + st('|x-\\mathbb{Q}(x)|\\le\\frac q2=\\R{16}', 'the level sits at the centre of a cell of width 32')
           + '<p class="ann f" style="margin-top:16px">3 bits instead of 8 save 62.5% of the storage; the error can reach 16 grey values.</p>')
    out.append(example(EB8, 'Three bits per pixel', 'Extra example', 'EXTRA EXAMPLE',
                       'A $512\\times512$ grey-scale image with values 0 … 255 is stored with 3 bits per pixel.',
                       [('a', 'Find the number of levels and the step $q$.', True), ('b', 'Find the storage in bits.', True), ('c', 'Quantize the pixel 100 and bound the error.', True)], sol))

    out.append(summary_slide(EB8, 'Image quantization', [
        ('Pixel quantizer', M('\\mathbb{Q}(x)=x_{\\min}+q\\big(\\min(\\lfloor (x-x_{\\min})/q\\rfloor,L-1)+\\tfrac12\\big)', 30)),
        ('Step', M('q=(x_{\\max}-x_{\\min})/L', 42)),
        ('Storage', M('N_{\\text{pixels}}\\times\\lceil\\log_2L\\rceil\\ \\text{bits}', 42)),
        ('Effect', '<p class="lead" style="font-size:34px">Few levels: flat bands and false contours.</p>')],
        'let <span class="m">x=x_{\\max}</span> into cell <span class="m">L</span>; clip the cell number to <span class="m">L-1</span>.'))

    out.append(summary_slide('Chapter Summary', 'The transition from analog to digital', [
        ('Sampling', M('\\begin{aligned}&f_s\\ge2W\\\\ &g(t)=\\sum_n g\\!\\left(\\tfrac{n}{2W}\\right)\\operatorname{sinc}(2Wt-n)\\ \\ (f_s=2W)\\end{aligned}', 28)),
        ('Uniform quantization (small $\\Delta$)', M('\\text{SQNR}_{\\text{dB}}\\approx10\\log_{10}\\frac{3P_M}{m_{\\max}^2}+6.02R', 38)),
        ('Companding, 8 bits, large inputs', M('10\\log_{10}\\frac{3L^2}{\\ln^2(1+\\mu)}\\approx38\\ \\text{dB}', 38)),
        ('PCM; line codes (zero-mean, uncorrelated symbols)', M('R_b=Rf_s,\\quad S(f)=\\frac{\\sigma_a^2|P(f)|^2}{T_b}', 32))],
        'treat sampling as the lossy step; sampling at <span class="m">f_s\\ge2W</span> loses nothing, quantizing loses a little.'))
    return out
