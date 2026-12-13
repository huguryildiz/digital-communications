"""Chapter 10 figures, drawn from formulas as inline SVG."""
import math
from lib import *

log2 = math.log2


def Hb(p):
    return 0.0 if p <= 0 or p >= 1 else -p * log2(p) - (1 - p) * log2(1 - p)


def fig_selfinfo(w=760, h=500):
    a = Axes(110, 30, w - 150, h - 140, (0, 1), (0, 7))
    o = a.frame([(v / 5, f'{v/5:.1f}') for v in range(6)], [(v, str(v)) for v in range(0, 8)],
                it('p') + sub('k'), it('I') + '(' + it('s') + sub('k') + ') [bits]')
    o += a.curve(lambda p: -log2(p), 0.0078, 1, 300)
    for p in (0.25, 0.5, 1):
        o += a.dot(p, -log2(p))
    o += T(a.X(0.25) + 18, a.Y(2) - 12, '(0.25, 2)', 26, 'start', RED)
    o += T(a.X(0.5) + 14, a.Y(1) - 14, '(0.5, 1)', 26, 'start', RED)
    o += T(a.X(1) - 10, a.Y(0) - 18, '(1, 0)', 26, 'end', RED)
    return svg(w, h, o, 'Self-information -log2 p falls from infinity at p=0 to 0 at p=1; points (0.25,2), (0.5,1), (1,0)')


def fig_lnx(w=700, h=470):
    a = Axes(100, 30, w - 140, h - 140, (0, 3), (-3, 2))
    o = a.frame([(v, str(v)) for v in range(4)], [(v, str(v)) for v in range(-3, 3)], it('x'), '')
    o += a.curve(lambda x: x - 1, 0, 3, 2, RED, 4)
    o += a.curve(lambda x: math.log(x), 0.05, 3, 200, BLUE, 4)
    o += a.dot(1, 0, INK, 8)
    o += T(a.X(2.35), a.Y(1.62), it('x') + ' − 1', 30, 'middle', RED)
    o += T(a.X(2.35), a.Y(0.55), 'ln ' + it('x'), 30, 'middle', BLUE)
    o += T(a.X(1.06), a.Y(-0.45), 'touch at ' + it('x') + ' = 1', 26, 'start')
    return svg(w, h, o, 'ln x lies below the line x-1 and touches it only at x=1')


def fig_hb(w=720, h=480, pts=True):
    a = Axes(110, 30, w - 150, h - 140, (0, 1), (0, 1.1))
    o = a.frame([(v / 5, f'{v/5:.1f}') for v in range(6)], [(v / 5, f'{v/5:.1f}') for v in range(6)],
                it('p'), it('H') + '(' + it('p') + ') [bits]')
    o += a.curve(Hb, 0, 1, 300)
    if pts:
        o += a.dot(0.5, 1) + T(a.X(0.5), a.Y(0.6), 'maximum 1 bit at ' + it('p') + ' = 0.5', 26, 'middle', RED)
        o += a.dot(0, 0) + a.dot(1, 0)
        o += a.dot(0.1, Hb(0.1), NAVY, 7) + T(a.X(0.1) + 14, a.Y(Hb(0.1)) + 8, '0.469', 24, 'start', NAVY)
    return svg(w, h, o, 'Binary entropy H(p): zero at p=0 and p=1, peak of 1 bit at p=0.5')


def fig_chain(w=1664, h=230):
    names = ['Source', 'Source encoder', 'Channel encoder', 'Channel', 'Channel decoder', 'Source decoder', 'User']
    bw, gap = 196, (1664 - 7 * 196) / 6
    o = ''
    for i, n in enumerate(names):
        x = i * (bw + gap)
        fill = '#FFF1A6' if n in ('Source encoder', 'Source decoder') else ('#E6F0FB' if 'hannel' in n and n != 'Channel' else '#F5F7FC')
        o += box(x, 70, bw, 90, '', 24, fill)
        words = n.split(' ')
        if len(words) == 2:
            o += T(x + bw / 2, 108, words[0], 26) + T(x + bw / 2, 140, words[1], 26)
        else:
            o += T(x + bw / 2, 124, n, 26)
        if i < 6:
            o += arrow(x + bw, 115, x + bw + gap, 115)
    o += T(3 * (bw + gap) + bw / 2, 45, 'noise', 26, color=BLUE)
    o += arrow(3 * (bw + gap) + bw / 2, 52, 3 * (bw + gap) + bw / 2, 70, BLUE)
    o += T((bw + gap) + bw / 2, 210, 'removes redundancy', 26, color=RED)
    o += T(2 * (bw + gap) + bw / 2, 210, 'adds redundancy', 26, color=BLUE)
    return svg(w, h, o, 'Communication link: source, source encoder, channel encoder, noisy channel, channel decoder, source decoder, user')


def fig_encoder(w=900, h=150):
    o = box(0, 30, 170, 90, 'DMS', 30) + arrow(170, 75, 330, 75) + T(250, 60, it('s') + sub('k'), 28)
    o += box(330, 30, 220, 90, '', 28) + T(440, 68, 'Source', 28) + T(440, 102, 'encoder', 28)
    o += arrow(550, 75, 710, 75) + T(630, 60, it('b') + sub('k'), 28)
    o += T(720, 70, 'codeword', 28, 'start') + T(720, 104, '(bits)', 26, 'start', BLUE)
    return svg(w, h, o, 'A DMS emits symbol s_k; the source encoder maps it to the binary codeword b_k')


LETTERS = {'E': 12.70, 'T': 9.06, 'A': 8.17, 'O': 7.51, 'I': 6.97, 'N': 6.75, 'S': 6.33, 'H': 6.09, 'R': 5.99, 'D': 4.25,
           'L': 4.03, 'C': 2.78, 'U': 2.76, 'M': 2.41, 'W': 2.36, 'F': 2.23, 'G': 2.02, 'Y': 1.97, 'P': 1.93, 'B': 1.29,
           'V': 0.98, 'K': 0.77, 'J': 0.15, 'X': 0.15, 'Q': 0.10, 'Z': 0.07}


def fig_letters(w=900, h=440):
    tot = sum(LETTERS.values())
    a = Axes(100, 20, w - 130, h - 120, (0, 26), (0, 14))
    o = a.frame([], [(v, f'{v}') for v in (0, 2, 4, 6, 8, 10, 12, 14)], '', 'relative frequency [%]', ylx=40)
    for i, (k, v) in enumerate(LETTERS.items()):
        x0 = a.X(i + 0.15); x1 = a.X(i + 0.85); y = a.Y(100 * v / tot)
        o += f'<rect x="{x0:.1f}" y="{y:.1f}" width="{x1-x0:.1f}" height="{a.Y(0)-y:.1f}" fill="{"#C8102E" if k in "EZ" else "#9DB4DA"}"/>'
        o += T(a.X(i + 0.5), a.Y(0) + 30, k, 22)
    o += T(a.X(13), a.Y(0) + 70, 'letters, most frequent first', 28)
    return svg(w, h, o, 'Relative frequency of English letters, from E (about 12.7 percent) down to Z (under 0.1 percent)')


def fig_kraft(w=820, h=430):
    """Depth-3 tree: codeword 0 blocks 4 leaves, 10 blocks 2, 110 and 111 one each."""
    nodes = ['', '0', '1', '00', '01', '10', '11', '000', '001', '010', '011', '100', '101', '110', '111']
    leaves = [n for n in nodes if len(n) == 3]
    ypos = {n: 30 + i * 52 for i, n in enumerate(leaves)}
    for d in (2, 1, 0):
        for n in nodes:
            if len(n) == d: ypos[n] = (ypos[n + '0'] + ypos[n + '1']) / 2
    X = lambda n: 30 + len(n) * 160
    code = {'0': RED, '10': BLUE, '110': GREEN, '111': GOLD}
    owner = {}
    for n in nodes:
        for c in code:
            if n.startswith(c): owner[n] = c
    o = ''
    for n in nodes:
        if not n: continue
        col = code.get(owner.get(n), INK) if n in owner else INK
        dash = ' stroke-dasharray="8 6"' if (n in owner and n != owner[n]) else ''
        o += f'<line x1="{X(n[:-1])}" y1="{ypos[n[:-1]]:.1f}" x2="{X(n)}" y2="{ypos[n]:.1f}" stroke="{col}" stroke-width="3"{dash}/>'
    for n in nodes:
        if n in code:
            o += f'<circle cx="{X(n)}" cy="{ypos[n]:.1f}" r="11" fill="{code[n]}"/>'
            o += T(X(n), ypos[n] - 18, n, 26, color=code[n], weight=700)
        else:
            o += f'<circle cx="{X(n)}" cy="{ypos[n]:.1f}" r="5" fill="{INK}"/>'
    for n in leaves:
        c = owner[n]
        o += T(X(n) + 22, ypos[n] + 9, n, 24, 'start', code[c])
    o += T(X('000') + 120, ypos['000'] + 9, '2³⁻¹ = 4 leaves', 26, 'start', RED)
    o += T(X('000') + 120, ypos['100'] + 9, '2³⁻² = 2 leaves', 26, 'start', BLUE)
    o += T(X('000') + 120, ypos['110'] + 9, '1 leaf', 26, 'start', GREEN)
    o += T(X('000') + 120, ypos['111'] + 9, '1 leaf', 26, 'start', GOLD)
    return svg(w, h, o, 'Full tree of depth 3 with 8 leaves; codeword 0 covers 4 leaves, 10 covers 2, 110 and 111 one each')


def fig_ln_over_n(w=760, h=470):
    H = 1.1567796494470395
    vals = [1.3, 1.165, 1.17533, 1.1639, 1.16587]
    a = Axes(120, 30, w - 160, h - 140, (0.6, 5.4), (1.0, 2.25))
    o = a.frame([(n, str(n)) for n in range(1, 6)], [(v, f'{v:.2f}') for v in (1.0, 1.25, 1.5, 1.75, 2.0, 2.25)],
                'extension order ' + it('n'), 'bits per source symbol', ylx=30)
    o += f'<polygon points="{" ".join(f"{a.X(n):.1f},{a.Y(min(2.25,H+1/n)):.1f}" for n in [0.6+i*0.04 for i in range(121)])} {a.X(5.4):.1f},{a.Y(H):.1f} {a.X(0.6):.1f},{a.Y(H):.1f}" fill="#E6F0FB" stroke="none"/>'
    o += a.curve(lambda n: H + 1 / n, 0.6, 5.4, 120, BLUE, 3, '10 7')
    o += a.curve(lambda n: H, 0.6, 5.4, 2, RED, 3)
    o += a.poly([(n + 1, v) for n, v in enumerate(vals)], NAVY, 3)
    for n, v in enumerate(vals):
        o += a.dot(n + 1, v, NAVY, 8)
    o += T(a.X(5.3), a.Y(H) + 34, it('H') + '(' + it('S') + ') = 1.157', 26, 'end', RED)
    o += T(a.X(1.35), a.Y(H + 1 / 1.35) - 8, it('H') + '(' + it('S') + ') + 1/' + it('n'), 26, 'start', BLUE)
    o += T(a.X(1) + 16, a.Y(1.3) - 12, '1.300', 24, 'start', NAVY)
    o += T(a.X(2), a.Y(1.165) - 16, '1.165', 24, 'middle', NAVY)
    return svg(w, h, o, 'Huffman average length per source symbol L_n/n for n=1..5 stays between H and H+1/n and approaches 1.157')


def huff_stages(probs, names, high=True):
    """Huffman reduction stages; returns list of stages, each a list of (prob, node) sorted descending.
    high=True places a combined node above equal probabilities."""
    stage = sorted([(p, (n,)) for p, n in zip(probs, names)], key=lambda t: -t[0])
    out = [stage]
    while len(stage) > 2:
        a, b = stage[-2], stage[-1]
        new = (round(a[0] + b[0], 10), a[1] + b[1])
        rest = stage[:-2]
        k = 0
        while k < len(rest) and (rest[k][0] > new[0] + 1e-12 or (not high and abs(rest[k][0] - new[0]) < 1e-12)):
            k += 1
        stage = rest[:k] + [new] + rest[k:]
        out.append(stage)
    return out


def huff_codes(stages):
    """Codewords from stages: the last two entries of each stage get 0 (upper) and 1 (lower)."""
    code = {m: '' for p, n in stages[0] for m in n}
    for st in stages:
        a, b = st[-2], st[-1]
        for n in a[1]: code[n] = '0' + code[n]
        for n in b[1]: code[n] = '1' + code[n]
    return code


def fig_huffman(probs, names, high=True, w=1100, h=430):
    stages = huff_stages(probs, names, high)
    code = huff_codes(stages)
    x0, dy, y0 = 60, 74, 40
    dx = min(205, (w - x0 - 330) / (len(stages) - 1))   # leave room for the code table
    o = ''
    pos = []
    for s, st in enumerate(stages):
        pos.append({n: (x0 + s * dx, y0 + i * dy) for i, (p, n) in enumerate(st)})
    for s, st in enumerate(stages):
        o += T(x0 + s * dx + 10, 20, f'Stage {["I","II","III","IV","V","VI"][s]}', 24, color=NAVY, weight=700)
        for i, (p, n) in enumerate(st):
            x, y = pos[s][n]
            col = RED if len(n) > 1 else INK
            o += T(x + 10, y + 34, f'{p:g}', 28, color=col)
        if s + 1 < len(stages):
            nxt = pos[s + 1]
            for i, (p, n) in enumerate(st[:-2]):
                x, y = pos[s][n]; X2, Y2 = nxt[n]
                o += arrow(x + 50, y + 25, X2 - 34, Y2 + 25, INK, 2)
            a, b = st[-2], st[-1]
            xa, ya = pos[s][a[1]]; xb, yb = pos[s][b[1]]
            mx = xa + 78
            merged = a[1] + b[1]
            X2, Y2 = nxt[merged]
            o += f'<polyline points="{xa+50},{ya+25} {mx},{ya+25} {mx},{yb+25} {xb+50},{yb+25}" fill="none" stroke="{RED}" stroke-width="2.5"/>'
            o += T(mx + 12, ya + 22, '0', 24, 'start', BLUE) + T(mx + 12, yb + 40, '1', 24, 'start', BLUE)
            o += arrow(mx, (ya + yb) / 2 + 25, X2 - 34, Y2 + 25, RED, 2)
        else:
            # last stage: the two remaining entries take the first bit
            a, b = st[-2], st[-1]
            xa, ya = pos[s][a[1]]; xb, yb = pos[s][b[1]]
            mx = xa + 78
            o += f'<polyline points="{xa+50},{ya+25} {mx},{ya+25} {mx},{yb+25} {xb+50},{yb+25}" fill="none" stroke="{RED}" stroke-width="2.5"/>'
            o += T(mx + 12, ya + 22, '0', 24, 'start', BLUE) + T(mx + 12, yb + 40, '1', 24, 'start', BLUE)
    # code table at the right
    tx0 = x0 + (len(stages) - 1) * dx + 120
    o += T(tx0, 20, 'Symbol', 24, 'start', NAVY, 700) + T(tx0 + 100, 20, 'Codeword', 24, 'start', NAVY, 700)
    for i, (p, n) in enumerate(sorted(stages[0], key=lambda t: names.index(t[1][0]))):
        k = names.index(n[0])
        o += T(tx0, y0 + i * dy + 34, S(k), 28, 'start') + T(tx0 + 100, y0 + i * dy + 34, code[n[0]], 28, 'start', BLUE)
    lab = 'Huffman reduction stages; ' + ', '.join(f'{names[i]}={code[(names[i])]}' for i in range(len(names)))
    return svg(w, h, o, lab), {n: code[n] for n in names}


def channel(xs, ys, edges, w=620, h=380, label='channel'):
    """Channel diagram: inputs xs on the left, outputs ys on the right; edges (i, j, text, t) with label at fraction t."""
    o = ''
    Y = lambda k, n: 50 + k * (h - 100) / max(1, n - 1)
    xl, xr = 120, w - 120
    for i, j, s, t, dy in edges:
        y1, y2 = Y(i, len(xs)), Y(j, len(ys))
        o += arrow(xl, y1, xr - 12, y2, INK, 2.5)
        mx, my = xl + (xr - xl) * t, y1 + (y2 - y1) * t
        o += T(mx, my + dy, s, 28, color=BLUE)
    for k, s in enumerate(xs):
        o += f'<circle cx="{xl}" cy="{Y(k,len(xs)):.1f}" r="8" fill="{INK}"/>' + T(xl - 20, Y(k, len(xs)) + 10, s, 30, 'end')
    for k, s in enumerate(ys):
        o += f'<circle cx="{xr}" cy="{Y(k,len(ys)):.1f}" r="8" fill="{INK}"/>' + T(xr + 20, Y(k, len(ys)) + 10, s, 30, 'start')
    return svg(w, h, o, label)


def X_(k): return it('x') + sub(str(k), 20)


def Y_(k): return it('y') + sub(str(k), 20)


def fig_bsc(w=620, h=360, p='p'):
    q = it(p) if p == 'p' else p
    one = '1 − ' + it('p') if p == 'p' else '1 − ' + p
    return channel([X_(0) + ' = 0', X_(1) + ' = 1'], [Y_(0) + ' = 0', Y_(1) + ' = 1'],
                   [(0, 0, one, 0.5, -14), (1, 1, one, 0.5, 34), (0, 1, q, 0.28, 0), (1, 0, q, 0.28, 30)], w, h,
                   'Binary symmetric channel: each bit passes with probability 1-p and flips with probability p')


def fig_z(w=620, h=360):
    return channel([it('X') + ' = 0', it('X') + ' = 1'], [it('Y') + ' = 0', it('Y') + ' = 1'],
                   [(0, 0, '1', 0.5, -14), (1, 1, '0.5', 0.5, 34), (1, 0, '0.5', 0.62, 0)], w, h,
                   'Z-channel: input 0 always arrives as 0; input 1 arrives as 1 or as 0 with probability 0.5 each')


def fig_bec(w=620, h=380):
    return channel([X_(0) + ' = 0', X_(1) + ' = 1'], [it('y') + ' = 0', it('y') + ' = ' + it('e'), it('y') + ' = 1'],
                   [(0, 0, '1 − ' + it('ε'), 0.5, -14), (1, 2, '1 − ' + it('ε'), 0.5, 34), (0, 1, it('ε'), 0.5, -8), (1, 1, it('ε'), 0.5, 34)],
                   w, h, 'Binary erasure channel: a bit arrives intact with probability 1-epsilon or as an erasure e with probability epsilon')


def fig_dmc(w=1000, h=330):
    o = ''
    for k, s in enumerate([X_(0), X_(1), '⋮', it('x') + sub('J−1', 20)]):
        o += T(110, 60 + k * 70, s, 30)
    for k, s in enumerate([Y_(0), Y_(1), '⋮', it('y') + sub('K−1', 20)]):
        o += T(890, 60 + k * 70, s, 30)
    o += f'<path d="M150 35 q20 0 20 20 v70 q0 20 20 20 q-20 0 -20 20 v70 q0 20 -20 20" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    o += f'<path d="M850 35 q-20 0 -20 20 v70 q0 20 -20 20 q20 0 20 20 v70 q0 20 20 20" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    o += T(230, 152, it('X'), 34) + arrow(260, 145, 380, 145)
    o += box(380, 85, 260, 120, '', 30) + T(510, 155, it('p') + '(' + it('y') + sub('k') + ' | ' + it('x') + sub('j') + ')', 32)
    o += arrow(640, 145, 760, 145) + T(780, 152, it('Y'), 34)
    o += T(110, 320, 'input alphabet', 26, color=BLUE) + T(890, 320, 'output alphabet', 26, color=BLUE)
    o += T(510, 245, 'transition probabilities', 26, color=BLUE)
    return svg(w, h, o, 'Discrete memoryless channel: input X from J symbols, output Y from K symbols, linked by transition probabilities p(y_k|x_j)')


def fig_venn(w=760, h=440):
    o = (f'<circle cx="290" cy="225" r="160" fill="#9DB4DA" fill-opacity="0.45" stroke="{NAVY}" stroke-width="3"/>'
         f'<circle cx="470" cy="225" r="160" fill="#F4B4AD" fill-opacity="0.55" stroke="{RED}" stroke-width="3"/>')
    o += T(215, 233, it('H') + '(' + it('X') + '|' + it('Y') + ')', 28) + T(380, 233, it('I') + '(' + it('X') + ';' + it('Y') + ')', 28, weight=700)
    o += T(548, 233, it('H') + '(' + it('Y') + '|' + it('X') + ')', 28)
    o += T(150, 425, it('H') + '(' + it('X') + ')', 30, color=NAVY) + T(615, 425, it('H') + '(' + it('Y') + ')', 30, color=RED)
    o += f'<path d="M130 52 v-12 h500 v12" fill="none" stroke="{INK}" stroke-width="2.5"/>' + T(380, 30, it('H') + '(' + it('X') + ',' + it('Y') + ')', 28, weight=700)
    return svg(w, h, o, 'Two overlapping circles H(X) and H(Y); the overlap is I(X;Y), the rest H(X|Y) and H(Y|X); the union is H(X,Y)')


def fig_bsc_cap(w=720, h=470):
    a = Axes(110, 30, w - 150, h - 140, (0, 1), (0, 1.1))
    o = a.frame([(v / 5, f'{v/5:.1f}') for v in range(6)], [(v / 5, f'{v/5:.1f}') for v in range(6)],
                'crossover probability ' + it('p'), it('C') + ' [bits/use]')
    o += a.curve(lambda p: 1 - Hb(p), 0, 1, 300)
    o += a.dot(0.5, 0) + T(a.X(0.5), a.Y(0.15), 'useless channel', 26, 'middle', RED)
    o += a.dot(0, 1) + a.dot(1, 1) + a.dot(0.1, 1 - Hb(0.1), NAVY, 7) + T(a.X(0.1) + 14, a.Y(1 - Hb(0.1)) + 6, '0.531', 24, 'start', NAVY)
    return svg(w, h, o, 'BSC capacity 1-H(p): 1 bit at p=0 and p=1, zero at p=0.5')


def fig_bsc_q(w=760, h=470):
    a = Axes(110, 30, w - 270, h - 140, (0, 1), (0, 1.1))
    o = a.frame([(v / 5, f'{v/5:.1f}') for v in range(6)], [(v / 5, f'{v/5:.1f}') for v in range(6)],
                'input probability ' + it('q'), it('I') + '(' + it('X') + ';' + it('Y') + ') [bits]')
    for p, c in ((0.0, NAVY), (0.1, BLUE), (0.25, GREEN), (0.5, RED)):
        o += a.curve(lambda q, p=p: Hb(q * (1 - p) + (1 - q) * p) - Hb(p), 0, 1, 200, c, 4)
        o += T(a.X(1) + 16, a.Y(1 - Hb(p)) + 8 if p < 0.5 else a.Y(0) - 6, it('p') + f' = {p:g}', 26, 'start', c)
    o += f'<line x1="{a.X(0.5)}" y1="{a.y}" x2="{a.X(0.5)}" y2="{a.y+a.h}" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>'
    return svg(w, h, o, 'Mutual information of the BSC against input probability q for p=0, 0.1, 0.25, 0.5; every curve peaks at q=0.5')


def fig_bsc_p(w=760, h=470):
    """BSC mutual information against the crossover probability p for several inputs q."""
    a = Axes(110, 30, w - 270, h - 140, (0, 1), (0, 1.1))
    o = a.frame([(v / 5, f'{v/5:.1f}') for v in range(6)], [(v / 5, f'{v/5:.1f}') for v in range(6)],
                'crossover probability ' + it('p'), it('I') + '(' + it('X') + ';' + it('Y') + ') [bits]')
    for q, c, dy in ((0.5, NAVY, 8), (0.8, BLUE, 8), (0.95, GREEN, 8)):
        o += a.curve(lambda p, q=q: Hb(q * (1 - p) + (1 - q) * p) - Hb(p), 0, 1, 200, c, 4)
        o += T(a.X(1) + 16, a.Y(Hb(q)) + dy, it('q') + f' = {q:g}', 26, 'start', c)
    return svg(w, h, o, 'Mutual information of the BSC against the crossover probability p for q=0.5, 0.8, 0.95; '
               'each curve is 0 at p=0.5 and highest at p=0 and p=1; the q=0.5 curve lies on top and is the capacity 1-H(p)')


def fig_z_cap(w=720, h=470):
    f = lambda q: q - 0.5 * (1 + q) * log2(1 + q) - (0.5 * (1 - q) * log2(1 - q) if q < 1 else 0)
    a = Axes(110, 30, w - 150, h - 140, (0, 1), (0, 0.35))
    o = a.frame([(v / 5, f'{v/5:.1f}') for v in range(6)], [(v / 20, f'{v/20:.2f}') for v in range(8)],
                it('q') + ' = ' + it('P') + '(' + it('X') + ' = 0)', it('I') + '(' + it('X') + ';' + it('Y') + ') [bits]', ylx=24)
    o += a.curve(f, 0, 1, 300)
    o += f'<line x1="{a.X(0.6)}" y1="{a.Y(0.3219):.1f}" x2="{a.X(0.6)}" y2="{a.y+a.h}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 6"/>'
    o += f'<line x1="{a.x}" y1="{a.Y(0.3219):.1f}" x2="{a.X(0.6)}" y2="{a.Y(0.3219):.1f}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 6"/>'
    o += a.dot(0.6, 0.3219) + T(a.X(0.6) + 14, a.Y(0.3219) + 34, '(0.6, 0.3219)', 26, 'start', RED)
    return svg(w, h, o, 'Z-channel mutual information against q; maximum 0.3219 bits at q=0.6')


def Q(x): return 0.5 * math.erfc(x / math.sqrt(2))


def ebno_needed(pe_fn, target=1e-5):
    lo, hi = -5.0, 40.0
    for _ in range(80):
        m = (lo + hi) / 2
        if pe_fn(10 ** (m / 10)) > target: lo = m
        else: hi = m
    return lo


def mod_points():
    pts = {'PSK': [], 'QAM': [], 'ASK': [], 'FSK': []}
    for M in (2, 4, 8, 16, 32, 64):
        k = log2(M)
        psk = (lambda g: Q(math.sqrt(2 * g))) if M == 2 else (lambda g, M=M, k=k: 2 * Q(math.sqrt(2 * k * g) * math.sin(math.pi / M)))
        pts['PSK'].append((M, ebno_needed(psk), k))
        if M in (4, 16, 64):
            qam = lambda g, M=M, k=k: 1 - (1 - 2 * (1 - 1 / math.sqrt(M)) * Q(math.sqrt(3 * k * g / (M - 1)))) ** 2
            pts['QAM'].append((M, ebno_needed(qam), k))
        if M in (2, 4, 8):
            ask = lambda g, M=M, k=k: 2 * (1 - 1 / M) * Q(math.sqrt(6 * k * g / (M * M - 1)))
            pts['ASK'].append((M, ebno_needed(ask), k))

        def fsk(g, M=M, k=k):
            a = math.sqrt(2 * k * g); N = 1600; s = 0; lo, hi = -8, 8; d = (hi - lo) / N
            for i in range(N + 1):
                y = lo + i * d; wgt = 0.5 if i in (0, N) else 1
                s += wgt * (1 - (1 - Q(y + a)) ** (M - 1)) * math.exp(-y * y / 2)
            return s * d / math.sqrt(2 * math.pi)
        pts['FSK'].append((M, ebno_needed(fsk), 2 * k / M))
    return pts


def fig_bwe(w=1000, h=640, pts=None):
    pts = pts or mod_points()
    a = Axes(130, 30, w - 180, h - 140, (-4, 32), (0.1, 10), logy=True)
    o = a.frame([(v, str(v)) for v in (-1.59, 6, 12, 18, 24, 30)] , [(0.1, '0.1'), (0.5, '0.5'), (1, '1'), (2, '2'), (5, '5'), (10, '10')],
                it('E') + sub('b') + '/' + it('N') + sub('0') + ' [dB]', it('R') + sub('b') + '/' + it('B') + ' [bits/s/Hz]', size=24)
    # shade the region beyond capacity
    curve = []
    for i in range(0, 301):
        r = 10 ** (-1 + 2 * i / 300)
        e = 10 * math.log10((2 ** r - 1) / r)
        curve.append((e, r))
    poly = ' '.join(f'{a.X(max(-4, e)):.1f},{a.Y(r):.1f}' for e, r in curve if e <= 32)
    o += f'<polygon points="{a.X(-4):.1f},{a.Y(0.1):.1f} {poly} {a.X(-4):.1f},{a.Y(10):.1f}" fill="#F4B4AD" fill-opacity="0.35"/>'
    o += a.poly([(e, r) for e, r in curve if e <= 32], NAVY, 4)
    o += f'<line x1="{a.X(-1.59):.1f}" y1="{a.y}" x2="{a.X(-1.59):.1f}" y2="{a.y+a.h}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 6"/>'
    o += f'<line x1="{a.x}" y1="{a.Y(1):.1f}" x2="{a.x+a.w}" y2="{a.Y(1):.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 6"/>'
    sty = {'PSK': (BLUE, 'circle'), 'QAM': (RED, 'square'), 'ASK': (GOLD, 'diamond'), 'FSK': (GREEN, 'tri')}

    def mark(kind, x, y, c):
        if kind == 'circle': return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{c}"/>'
        if kind == 'square': return f'<rect x="{x-8:.1f}" y="{y-8:.1f}" width="16" height="16" fill="{c}"/>'
        if kind == 'diamond': return f'<polygon points="{x:.1f},{y-11:.1f} {x+11:.1f},{y:.1f} {x:.1f},{y+11:.1f} {x-11:.1f},{y:.1f}" fill="{c}"/>'
        return f'<polygon points="{x:.1f},{y-11:.1f} {x+10:.1f},{y+8:.1f} {x-10:.1f},{y+8:.1f}" fill="{c}"/>'
    for name, L in pts.items():
        c, kind = sty[name]
        o += a.poly([(e, r) for M, e, r in L], c, 2.5)
        for M, e, r in L:
            o += mark(kind, a.X(e), a.Y(r), c)
            if name == 'ASK' and M > 2:   # ASK sizes below their markers, right
                o += T(a.X(e) + 14, a.Y(r) + 22, f'{M}', 20, 'start', c)
            if name in ('PSK', 'FSK') or (name == 'QAM'):
                if name == 'QAM':
                    o += T(a.X(e) - 14, a.Y(r) - 8, f'{M}', 20, 'end', c)
                elif name == 'PSK' and M == 2:   # shares its point with 2-ASK: one shared label on the left
                    o += T(a.X(e) - 16, a.Y(r) + 6, '2 (PSK, ASK)', 20, 'end', INK)
                else:
                    o += T(a.X(e), a.Y(r) + (-20 if name == 'PSK' else 32), f'{M}', 20, 'middle', c)
    # legend card
    lx, ly = a.X(21.5), a.Y(0.14) - 150
    o += f'<rect x="{lx:.1f}" y="{ly:.1f}" width="240" height="160" fill="#FFFFFF" stroke="{GRID}" stroke-width="2"/>'
    for i, (name, lab) in enumerate((('PSK', 'M-PSK'), ('QAM', 'M-QAM'), ('ASK', 'M-ASK'), ('FSK', 'M-FSK'))):
        c, kind = sty[name]
        o += mark(kind, lx + 30, ly + 30 + i * 34, c) + T(lx + 55, ly + 38 + i * 34, lab, 24, 'start')
    o += T(a.X(-3.6), a.Y(7.2), it('R') + sub('b') + ' > ' + it('C') + ': not achievable', 26, 'start', RED)
    o += T(a.X(-1.3), a.Y(0.115), 'Shannon limit −1.59 dB', 24, 'start', RED)
    o += T(a.X(31.5), a.Y(1) - 12, 'bandwidth-limited', 22, 'end', INK)
    o += T(a.X(31.5), a.Y(1) + 28, 'power-limited', 22, 'end', INK)
    o += T(a.X(4.8), a.Y(3.2), it('R') + sub('b') + ' = ' + it('C'), 26, 'start', NAVY)
    return svg(w, h, o, 'Bandwidth-efficiency plane: capacity boundary R_b=C, Shannon limit at -1.59 dB, and the operating points of M-PSK, M-QAM, M-ASK and M-FSK at symbol error probability 1e-5')


def fig_lz_rate(w=760, h=450, data=None):
    a = Axes(120, 30, w - 160, h - 140, (2, 6), (0.4, 1.0))
    o = a.frame([(v, f'10{"⁰¹²³⁴⁵⁶"[v]}') for v in range(2, 7)], [(v / 10, f'{v/10:.1f}') for v in range(4, 11)],
                'input length ' + it('N') + ' [bits]', 'output bits per input bit', ylx=30)
    o += a.curve(lambda x: 0.469, 2, 6, 2, RED, 3)
    o += T(a.X(5.9), a.Y(0.469) + 32, it('H') + ' = 0.469', 26, 'end', RED)
    o += a.poly([(math.log10(n), r) for n, r in data], NAVY, 3)
    for n, r in data:
        o += a.dot(math.log10(n), r, NAVY, 7)
    return svg(w, h, o, 'Lempel-Ziv output bits per input bit for a source with P(1)=0.1 fall toward the entropy 0.469 as the input grows')
