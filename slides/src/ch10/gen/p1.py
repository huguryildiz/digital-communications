"""Part 1: cover, contents, sections 1-4 (source, self-information, entropy, source-coding theorem)."""
from lib import *
from figs import *


def build():
    SLIDES.append('''<section class="slide cover" data-p="">
 <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center">
  <div>
   <p class="cv-eb">EE 413 &nbsp;•&nbsp; Digital Communications</p>
   <svg width="200" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 52px"><rect width="200" height="8" fill="#C8102E"/></svg>
   <p class="cv-ch">CHAPTER 10</p>
   <p class="cv-t" style="margin-top:18px">An Introduction to<br>Information Theory</p>
  </div>
  <p class="bignum">10</p>
 </div>
 <div class="cv-band"><p><b>Dr. Huseyin Ugur Yildiz</b> &nbsp;·&nbsp; entropy, source coding, channel capacity and the Shannon limit</p></div>
 <aside>Cover of the Chapter 10 deck.</aside>
</section>
''')
    SEC[0] = 'Contents'
    toc1 = ['Information and the Source', 'Self-Information', 'Entropy', 'The Source-Coding Theorem', 'Prefix Codes',
            'The Kraft Inequality', 'Bounds for Prefix Codes']
    toc2 = ['Huffman Coding', 'The Lempel–Ziv Algorithm', 'Discrete Memoryless Channels', 'Mutual Information',
            'Channel Capacity', 'Shannon’s Capacity Law']
    c1 = ''.join(f'<p><b>{i+1}</b>{t}</p>' for i, t in enumerate(toc1))
    c2 = ''.join(f'<p><b>{i+8}</b>{t}</p>' for i, t in enumerate(toc2))
    slide('What this chapter covers',
          f'<div class="toc" style="display:grid;grid-template-columns:1fr 1fr;gap:0 80px">\n<div>{c1}</div><div>{c2}</div></div>',
          note='Sections 1-9 treat the source and how to compress it; sections 10-13 treat the channel and its capacity.')

    # ---------------- Section 1 ----------------
    opener(1, 'Information and the Source', ['Fundamental limits', 'Discrete memoryless source', 'Uncertainty'])
    slide('What information theory studies',
          lead('Information theory describes a communication system with a mathematical model, not with circuits. One example is the additive-noise channel:') +
          M(r'y=\underbrace{x}_{\B{\text{signal}}}+\underbrace{n}_{\B{\text{noise}}}', 52, 'margin:22px 0 10px 40px') +
          lead('It asks for <b>fundamental limits</b>: numbers that no design can beat.', 40) +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:26px">' +
          card('Channel: the largest rate', lead('the highest rate at which information can cross a channel <b>reliably</b>', 36), 'card f') +
          card('Source: the smallest rate', lead('the lowest rate to which information can be compressed and still be <b>recovered</b> with little or no error', 36), 'card f') +
          '</div>' + ann('A third question: how complex are the schemes that reach these limits?', 32, 'margin-top:22px'),
          note='Two limits frame the chapter: compression (sections 2-9) and reliable transmission (sections 10-13).')
    slide('The discrete memoryless source',
          lead('A source emits symbols that we cannot predict, so we model it as a random process.', 40) +
          li('<span class="term">Discrete memoryless source (DMS):</span> a discrete-time, discrete-amplitude random process whose symbols are independent and identically distributed.', 38, style='margin-top:24px') +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:10px">' +
          '<div class="f">' + lead('<span class="term">Source alphabet</span>', 38) + M(r'S=\{s_1,s_2,\dots,s_K\}', 46, 'margin:12px 0 0 30px') + '</div>' +
          '<div class="f">' + lead('<span class="term">Probabilities</span>', 38) + M(r'p_k=P(s_k),\quad \sum_{k=1}^{K}p_k=1', 46, 'margin:12px 0 0 30px') + '</div></div>' +
          tbox('Memoryless', 'The next symbol does not depend on the symbols sent before it.', style='margin-top:34px'),
          note='K is the number of symbols in the alphabet; the probabilities add to one because some symbol is always emitted.')
    slide('Information as a reduction of uncertainty',
          lead('Before a symbol arrives we are uncertain; after it arrives the uncertainty is gone. Information is the uncertainty removed.', 40) +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:34px">' +
          card('Low probability → much information', lead('“Snow in Ankara in July.” We did not expect it, so the message tells us a lot.', 36), 'card f') +
          card('High probability → little information', lead('“The sun rises tomorrow.” We knew it already, so the message tells us almost nothing.', 36), 'card f') +
          '</div>' +
          tbox('Key idea', 'The smaller the probability of an event, the more information its occurrence carries.', style='margin-top:36px'))
    example('A weather source', 'Extra example', 'EXTRA EXAMPLE',
            ['A station reports the weather once a day: sunny with probability 0.6, cloudy 0.3, rain 0.1. Days are independent.'],
            [('a', 'Write the alphabet and check the probabilities.'), ('b', 'Find the probability of the report “sunny, sunny, rain”.'),
             ('c', 'Which report carries the most information?')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'S=\{\text{sun},\text{cloud},\text{rain}\},\ K=3', 'three symbols'),
                   (r'0.6+0.3+0.1=1\ \checkmark', 'the probabilities add to one, as a DMS needs'),
                   (r'P(\text{sun},\text{sun},\text{rain})=0.6\cdot0.6\cdot0.1=\R{0.036}', 'memoryless: independent symbols multiply'),
                   (r'\text{rain},\ p=0.1\ \text{(smallest)}', 'least probable report removes the most uncertainty')], size=40, top=22),
            note='Prepares the measure of information in the next section.')
    summary('The source model',
            [('Discrete memoryless source', r'\text{independent, same distribution}'), ('Alphabet', r'S=\{s_1,\dots,s_K\}'),
             ('Probabilities', r'\textstyle\sum_k p_k=1'), ('Information', r'\text{smaller } p_k\Rightarrow\text{more information}')],
            'a “memoryless” source does not mean equal probabilities; it means independent symbols.')

    # ---------------- Section 2 ----------------
    opener(2, 'Self-Information', ['Requirements', 'Logarithm', 'Units', 'Properties'])
    slide('A measure of information',
          lead('We want a number $I(s_k)$ for the information in symbol $s_k$. It should', 40) +
          li('depend only on the probability $p_k$,', 38, style='margin:18px 0 8px') +
          li('never be negative, and fall as $p_k$ grows,', 38, style='margin:0 0 8px') +
          li('add for independent symbols: $I(s_ks_j)=I(s_k)+I(s_j)$.', 38, style='margin:0 0 16px') +
          steps([(r'f(p_kp_j)=f(p_k)+f(p_j)', 'independent symbols: probabilities multiply, information must add'),
                 (r'\log_a(p_kp_j)=\log_a p_k+\log_a p_j', 'the logarithm turns a product into a sum'),
                 (r'f(p)=-\log_a p', 'base $a>1$ and $0<p\\le1$: the minus sign makes the measure fall as $p$ grows and keeps it $\\ge0$')], size=42, top=20) +
          ann('Any $-c\\log_a p$ with $c>0$ also works; $c$ and the base only fix the unit, so we take $c=1$.', 30, 'margin-top:18px'),
          note='The logarithm is the measure that meets the additivity requirement.')
    slide('Self-information',
          lead('<span class="term">Self-information</span> is the information gained when we observe symbol $s_k$ (base $a>1$, $0<p_k\\le1$):', 40) +
          result(r'I(s_k)=\log_a\!\left(\frac{1}{p_k}\right)=-\log_a p_k', 54, 'margin:26px 0 30px;align-self:flex-start') +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:start">' +
          table(['Base $a$', 'Unit'], [['2', 'bit (binary digit)'], ['3', 'trit'], ['$e$', 'nat'], ['10', 'Hartley']], 32) +
          '<div class="f">' + lead('Communication systems use $a=2$. To change the base:', 36) +
          M(r'\log_a x=\frac{\log_2 x}{\log_2 a}', 46, 'margin-top:18px') + '</div></div>',
          note='From here on log means log2 and information is in bits.')
    slide('Self-information falls as the probability grows',
          '<div style="display:grid;grid-template-columns:780px 1fr;gap:50px;align-items:center">' + fig_selfinfo() +
          '<div>' + M(r'p_k=0.25:\ I=-\log_2 0.25=\R{2\ \text{bits}}', 40, cls='f') +
          M(r'p_k=0.5:\ I=-\log_2 0.5=\R{1\ \text{bit}}', 40, 'margin-top:26px', cls='f') +
          M(r'p_k=1:\ I=-\log_2 1=\R{0\ \text{bits}}', 40, 'margin-top:26px', cls='f') +
          ann('A certain event tells us nothing; a rare event tells us a lot.', 30, 'margin-top:30px') + '</div></div>',
          note='The curve is monotonically decreasing and goes to infinity as p goes to zero.')
    slide('Three properties of self-information',
          steps([(r'0<p_k\le1\ \Rightarrow\ \tfrac1{p_k}\ge1\ \Rightarrow\ \R{I(s_k)\ge0}', 'Property 1: the log of a number $\\ge1$ is $\\ge0$; equality only at $p_k=1$'),
                 (r'p_k<p_j\ \Rightarrow\ \tfrac1{p_k}>\tfrac1{p_j}\ \Rightarrow\ \R{I(s_k)>I(s_j)}', 'Property 2: $\\log_2$ is increasing, so a smaller probability gives more information'),
                 (r'P(s_ks_j)=p_kp_j', 'Property 3: independence makes the joint probability a product'),
                 (r'I(s_ks_j)=-\log_2(p_kp_j)=-\log_2p_k-\log_2p_j=\R{I(s_k)+I(s_j)}', 'Property 3, continued: the log of a product is the sum of logs')], size=42, top=24),
          st='Derivation', note='Each property follows from one fact about the logarithm.')
    example('A deck of cards and a coin', 'Extra example', 'EXTRA EXAMPLE',
            ['One card is drawn from a well-shuffled deck of 52 cards. Separately, a fair coin is tossed.'],
            [('a', 'How much information is in “the card is the ace of spades”?'), ('b', 'How much is in “the card is a spade”?'),
             ('c', 'How much is in “ace of spades and heads”?')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'I=\log_2 52\approx\R{5.70\ \text{bits}}', 'one card in 52: $p=1/52$'),
                   (r'I=\log_2\tfrac{52}{13}=\log_2 4=\R{2\ \text{bits}}', '13 spades: $p=1/4$'),
                   (r'I\approx5.70+1=\R{6.70\ \text{bits}}', 'card and coin are independent: information adds'),
                   (r'\log_2(52\cdot2)=\log_2104\approx6.70\ \checkmark', 'check: one outcome in 104 equally likely pairs')], size=40, top=22))
    example('The same event in four units', 'Extra example', 'EXTRA EXAMPLE',
            ['An event has probability $p=1/8$.'],
            [('a', 'Find its self-information in bits, nats, Hartleys and trits.'), ('b', 'What happens as $p\\to0$ and at $p=1$?')],
            {'a', 'b'}, 'SOLUTION',
            steps([(r'I=\log_2 8=\R{3\ \text{bits}}', 'base 2'),
                   (r'I=\ln 8\approx\R{2.079\ \text{nats}}', 'base $e$'), (r'I=\log_{10}8\approx\R{0.903\ \text{Hartleys}}', 'base 10'),
                   (r'I=\log_3 8=\tfrac{3}{\log_2 3}\approx\R{1.893\ \text{trits}}', 'change of base: divide by $\\log_2 3=1.585$'),
                   (r'p\to0:\ I\to\infty;\qquad p=1:\ I=0', 'limits: a very rare event is very surprising; a sure one not at all')], size=36, top=14))
    summary('Measuring information',
            [('Self-information', r'I(s_k)=-\log_2 p_k'), ('Range', r'I(s_k)\ge0,\ I=0\iff p_k=1'),
             ('Order', r'p_k<p_j\Rightarrow I(s_k)>I(s_j)'), ('Independent symbols', r'I(s_ks_j)=I(s_k)+I(s_j)')],
            'use $\\log_2$, not $\\ln$, when the answer is asked in bits; $\\ln$ gives nats.')

    # ---------------- Section 3 ----------------
    opener(3, 'Entropy', ['Average information', 'Bounds', 'Binary entropy', 'Extended source'])
    slide('Entropy: the average information per symbol',
          lead('Different symbols can carry different amounts of information. The source as a whole is described by the <b>average</b>.', 40) +
          result(r'H(S)=E\big[I(s_k)\big]=\sum_{k=1}^{K}p_k\,I(s_k)=-\sum_{k=1}^{K}p_k\log_2p_k\quad\text{bits/symbol}', 44, 'margin:28px 0 28px') +
          li('<span class="term">Entropy</span> is the uncertainty we have <b>before</b> a symbol arrives.', 38, True) +
          li('In thermodynamics entropy measures disorder; here it measures uncertainty.', 38, True) +
          li('Convention: $0\\log_2 0=0$, because $p\\log_2 p\\to0$ as $p\\to0$.', 38, True),
          note='Entropy is the expected value of the self-information, weighted by how often each symbol occurs.')
    slide('Entropy is never negative',
          lead('The entropy lies between two bounds: $0\\le H(S)\\le\\log_2K$. The lower bound first.', 40) +
          steps([(r'0<p_k\le1\ \Rightarrow\ -\log_2p_k\ge0', 'self-information is never negative'),
                 (r'-p_k\log_2p_k\ge0\ \text{ for every }k', 'a non-negative number times $p_k>0$; a symbol with $p_k=0$ adds $0\\log_20=0$'),
                 (r'H(S)=\sum_k\big(-p_k\log_2p_k\big)\ge0', 'a sum of non-negative terms'),
                 (r'H(S)=0\iff p_k=1\text{ for one }k,\ p_k=0\text{ otherwise}', 'each term vanishes only at $p=0$ or $p=1$: no uncertainty')], size=42, top=24),
          st='Derivation · lower bound')
    slide('Equally likely symbols give $\\log_2K$',
          lead('Put $p_k=1/K$ for every symbol: the case of <b>maximum uncertainty</b>.', 40) +
          steps([(r'H(S)=-\sum_{k=1}^{K}\frac1K\log_2\frac1K', 'definition with $p_k=1/K$'),
                 (r'=\sum_{k=1}^{K}\frac1K\log_2K', '$-\\log_2(1/K)=\\log_2K$'),
                 (r'=K\cdot\frac1K\log_2K=\R{\log_2K}', '$K$ equal terms')], size=40, top=12) +
          ann('This shows the value at equal probabilities. The next two slides show that no other distribution gives more.', 32, 'margin-top:34px'),
          st='Derivation · the equal-probability value')
    slide('A tool: $\\ln x\\le x-1$',
          '<div style="display:grid;grid-template-columns:720px 1fr;gap:50px;align-items:center">' + fig_lnx() + '<div>' +
          steps([(r'g(x)=x-1-\ln x,\quad x>0', 'gap between the line and the curve'),
                 (r"g'(x)=1-\tfrac1x=0\Rightarrow x=1", 'only stationary point'),
                 (r"g''(x)=\tfrac1{x^2}>0", 'so $x=1$ is a minimum'),
                 (r'g(x)\ge g(1)=0\Rightarrow\R{\ln x\le x-1}', 'equality only at $x=1$')], size=38, top=22, first=0) + '</div></div>',
          st='Derivation', note='This inequality gives the upper bound on entropy and, later, the source-coding theorem and the sign of mutual information.')
    slide('No source has more than $\\log_2K$ bits',
          ann('All sums run over the symbols with $p_k>0$; a symbol with $p_k=0$ adds nothing to $H(S)$.', 30, 'margin-bottom:6px') +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px"><div>' + steps([(r'H(S)-\log_2K=\sum_kp_k\log_2\frac1{p_k}-\sum_kp_k\log_2K', 'write $\\log_2K$ as $\\sum_kp_k\\log_2K$, since $\\sum_kp_k=1$'),
                 (r'=\sum_kp_k\log_2\frac1{Kp_k}=\frac1{\ln2}\sum_kp_k\ln\frac1{Kp_k}', 'combine the logs; $\\log_2x=\\ln x/\\ln 2$')], size=32, top=24, first=0) + '</div><div>' + steps([
                 (r'\le\frac1{\ln2}\sum_kp_k\Big(\frac1{Kp_k}-1\Big)', '$\\ln x\\le x-1$ with $x=1/(Kp_k)$'),
                 (r'=\frac1{\ln2}\Big(\sum_k\frac1K-1\Big)\le\frac1{\ln2}(1-1)=0', 'at most $K$ terms of $1/K$, and $\\sum_kp_k=1$')], size=32, top=24, first=0, start=3) + '</div></div>' +
          '<div style="display:flex;gap:40px;align-items:center;margin-top:16px">' + result(r'0\le H(S)\le\log_2K', 42) +
          ann('Equality on the right only when every $p_k>0$ and $1/(Kp_k)=1$, that is $p_k=1/K$ for all $k$.', 30) + '</div>',
          st='Derivation · upper bound')
    slide('The binary entropy function',
          '<div style="display:grid;grid-template-columns:740px 1fr;gap:50px;align-items:center">' + fig_hb() + '<div>' +
          lead('A binary source $S=\\{0,1\\}$ with $P(0)=p$, $P(1)=1-p$ has', 36) +
          M(r'H(p)=-p\log_2p-(1-p)\log_2(1-p)', 40, 'margin:18px 0 24px') +
          li('$p=0$ or $p=1$: no uncertainty, $H=0$.', 34, True) +
          li('$p=0.5$: maximum uncertainty, $H=\\log_22=1$ bit.', 34, True) +
          li('The curve is symmetric about $p=0.5$.', 34, True) +
          li('Marked point: $H(0.1)=0.469$ bit (example at the end of this section).', 34, True) + '</div></div>',
          note='H(p) reappears in the capacity of the binary symmetric channel.')
    example('Entropy of a three-symbol source', 'Example', 'EXAMPLE',
            ['A memoryless source has alphabet $S=\\{s_1,s_2,s_3\\}$ with probabilities $\\{0.7,\\,0.2,\\,0.1\\}$.'],
            [('a', 'Find the entropy of the source.'), ('b', 'Compare it with a fixed-length binary code.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'-0.7\log_20.7=0.3602', 'term of $s_1$'), (r'-0.2\log_20.2=0.4644', 'term of $s_2$'), (r'-0.1\log_20.1=0.3322', 'term of $s_3$'),
                   (r'H(S)=0.3602+0.4644+0.3322=\R{1.1568}', 'add the three terms; unit: bits/symbol'),
                   (r'\text{fixed length: }2\ \text{bits}>1.1568', 'three symbols need 2 bits each (e.g. 01, 10, 11): bits are wasted')], size=38, top=18))
    slide('Extension of a discrete memoryless source',
          lead('We can also code <b>blocks</b> of $n$ source symbols at a time. A block is one symbol of the <span class="term">extended source</span> $S^n$.', 40) +
          li('$S^n$ has $K^n$ distinct symbols.', 38, True, 'margin-top:20px') +
          li('Memoryless: the probability of a block is the product of the symbol probabilities.', 38, True) +
          result(r'H(S^n)=n\,H(S)', 54, 'margin-top:26px;align-self:flex-start') +
          ann('Derivation on the next slide.', 30, 'margin-top:16px'))
    slide('Why $H(S^n)=nH(S)$',
          steps([(r'H(S^2)=-\sum_{i}\sum_{j}p_ip_j\log_2(p_ip_j)', 'block $(s_i,s_j)$ has probability $p_ip_j$; sums over symbols with $p>0$'),
                 (r'=-\sum_i\sum_jp_ip_j\log_2p_i-\sum_i\sum_jp_ip_j\log_2p_j', 'log of a product is a sum'),
                 (r'=-\sum_ip_i\log_2p_i\Big(\sum_jp_j\Big)-\sum_jp_j\log_2p_j\Big(\sum_ip_i\Big)', 'take out the factor that does not depend on the inner index; each bracket is 1'),
                 (r'=H(S)+H(S)=\R{2H(S)}', 'both remaining sums are $H(S)$'),
                 (r'H(S^n)=H(S^{n-1})+H(S)=\dots=\R{nH(S)}', 'a block of $n$ is a block of $n-1$ and one more symbol, independent of it; the same steps apply, so repeat')], size=36, top=6, first=0),
          st='Derivation')
    example('Entropy of the second extension', 'Example', 'EXAMPLE',
            ['Extend the source $\\{0.7,0.2,0.1\\}$ by two and find the entropy of $S^2$.'],
            [('a', 'List the 9 blocks and their probabilities.'), ('b', 'Find $H(S^2)$ and compare with $2H(S)$.')], {'a', 'b'}, 'SOLUTION',
            table(['Block', 'Prob.', 'Block', 'Prob.', 'Block', 'Prob.'],
                  [['$s_1s_1$', '0.49', '$s_2s_1$', '0.14', '$s_3s_1$', '0.07'], ['$s_1s_2$', '0.14', '$s_2s_2$', '0.04', '$s_3s_2$', '0.02'],
                   ['$s_1s_3$', '0.07', '$s_2s_3$', '0.02', '$s_3s_3$', '0.01']], 30, 'margin-bottom:14px') +
            steps([(r'H(S^2)=-\sum_{i=1}^{9}p_i\log_2p_i', 'sum over the 9 blocks of the table'),
                   (r'=\R{2.3136\ \text{bits/block}}=2\times1.1568\ \checkmark', 'equals $2H(S)$, as derived: still 1.1568 bits per source symbol')], size=38, top=16))
    example('Two sources and the entropy bounds', 'Extra example', 'EXTRA EXAMPLE',
            ['Source A is a fair eight-sided die. Source B has four symbols with probabilities $\\{\\tfrac12,\\tfrac14,\\tfrac18,\\tfrac18\\}$.'],
            [('a', 'Find $H$ of source A and compare with $\\log_2K$.'), ('b', 'Find $H$ of source B and compare with $\\log_2K$.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'H_A=-\sum_{k=1}^{8}\tfrac18\log_2\tfrac18=\log_28=\R{3\ \text{bits/symbol}}', 'equal probabilities: the upper bound is reached'),
                   (r'H_B=\tfrac12(1)+\tfrac14(2)+\tfrac18(3)+\tfrac18(3)', '$p_k\\log_2(1/p_k)$ term by term'),
                   (r'=0.5+0.5+0.375+0.375=\R{1.75}', 'add; bits/symbol'),
                   (r'0<1.75<\log_24=2', 'unequal probabilities: strictly between the two bounds')], size=40, top=22))
    example('A biased coin', 'Extra example', 'EXTRA EXAMPLE',
            ['A binary source emits 0 with probability 0.9 and 1 with probability 0.1.'],
            [('a', 'Find its entropy.'), ('b', 'Check the formula at $p=0.5$.'), ('c', 'What does the number mean?')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'H(0.9)=H(0.1)=-0.1\log_20.1-0.9\log_20.9', 'binary entropy with $p=P(0)=0.9$; the curve is symmetric'),
                   (r'=0.3322+0.1368=\R{0.469\ \text{bits/symbol}}', 'evaluate each term'),
                   (r'H(0.5)=-2\cdot0.5\log_20.5=1\ \text{bit}\ \checkmark', 'special case: a fair coin, the maximum'),
                   (r'0.469<0.5', 'under half a bit per symbol; only codes for long blocks get near it, since one symbol alone needs a whole bit')], size=36, top=22))
    summary('Entropy',
            [('Definition', r'H(S)=-\sum_kp_k\log_2p_k'), ('Bounds', r'0\le H(S)\le\log_2K'),
             ('Binary source', r'H(p)=-p\log_2p-(1-p)\log_2(1-p)'), ('Extension', r'H(S^n)=nH(S)')],
            'the maximum $\\log_2K$ needs <b>equal</b> probabilities; any other distribution gives less.')

    # ---------------- Section 4 ----------------
    opener(4, 'The Source-Coding Theorem', ['Source and channel coding', 'Average codeword length', 'Efficiency', 'Length $\\ge$ entropy'])
    slide('Source coding and channel coding',
          fig_chain() +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:30px">' +
          card('Source encoding', lead('uses as few bits as possible for the source symbols', 36), 'card f') +
          card('Channel encoding', lead('adds redundant bits so the receiver can detect and correct channel errors', 36), 'card f') + '</div>' +
          tbox('Needed', 'An efficient source code uses the <b>statistics</b> of the source symbols: known in advance, or learned from the data (section 9).', style='margin-top:30px'),
          note='This chapter first studies the source encoder, then the channel it must cross.')
    slide('Short codewords for frequent symbols',
          '<div style="display:grid;grid-template-columns:920px 1fr;gap:40px;align-items:start">' +
          '<div>' + fig_encoder() + fig_letters(900, 440) + '</div><div style="margin-top:20px">' +
          lead('<span class="term">Variable-length coding:</span> frequent symbols get short codewords, rare symbols long ones.', 36) +
          lead('Morse code does this for letters:', 36, 'margin-top:24px') +
          M(r'\text{E}=\bullet\quad(1\ \text{signal})', 40, 'margin:14px 0 0 20px', cls='f') +
          M(r'\text{Z}=-\,-\bullet\bullet\quad(4\ \text{signals})', 40, 'margin:14px 0 0 20px', cls='f') +
          ann('E is the most frequent letter, Z one of the rarest. A pause separates letters: without it E E (• •) and I (••) would look the same.', 30, 'margin-top:20px') + '</div></div>',
          note='The bar chart uses a widely published table of English letter frequencies.')
    morse = {'A': '•–', 'B': '–•••', 'C': '–•–•', 'D': '–••', 'E': '•', 'F': '••–•', 'G': '––•', 'H': '••••', 'I': '••',
             'J': '•–––', 'K': '–•–', 'L': '•–••', 'M': '––', 'N': '–•', 'O': '–––', 'P': '•––•', 'Q': '––•–', 'R': '•–•',
             'S': '•••', 'T': '–', 'U': '••–', 'V': '•••–', 'W': '•––', 'X': '–••–', 'Y': '–•––', 'Z': '––••'}
    ks = list(morse)
    rows = []
    for r in range(7):
        row = []
        for c in range(4):
            i = c * 7 + r
            row += [f'<b>{ks[i]}</b>', morse[ks[i]]] if i < 26 else ['', '']
        rows.append(row)
    slide('The Morse code',
          '<div style="display:grid;grid-template-columns:1080px 1fr;gap:50px;align-items:start">' +
          table(['Letter', 'Code'] * 4, rows, 34) + '<div>' +
          lead('Count the signals of each letter:', 36) +
          li('E and T, the two most frequent letters, have <b>one</b> signal.', 34, True, 'margin-top:16px') +
          li('A, I, N, M have two; frequent S, R, O have three.', 34, True) +
          li('Rare J, Q, X, Z have <b>four</b>.', 34, True) +
          ann('The code follows the rule “frequent letter, short codeword”, though not exactly: frequent H also has four.', 30, 'margin-top:18px') +
          '</div></div>',
          note='• is a dot (short signal), – a dash (long signal). A pause marks the end of each letter.')
    slide('Average codeword length',
          lead('A source code must be <span class="term">uniquely decodable</span>: the symbols can be recovered exactly from the bit sequence.', 38) +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:26px;align-items:center">' +
          '<div>' + li('$l_k$: number of bits in the codeword of $s_k$', 36) + li('$p_k$: probability of $s_k$', 36) + li('$K$: number of symbols', 36) + '</div>' +
          result(r'\bar L=\sum_{k=1}^{K}p_k\,l_k\quad\text{bits/symbol}', 50) + '</div>' +
          lead('$\\bar L$ is the average number of bits the encoder spends per source symbol.', 38, 'margin-top:30px', True) +
          lead('Goal: make $\\bar L$ small by giving short codewords to symbols that occur often.', 38, 'margin-top:14px', True))
    slide('Coding efficiency',
          lead('Let $L_{\\min}$ be the smallest average number of bits per source symbol that any uniquely decodable code can approach, coding single symbols or long blocks. The <span class="term">coding efficiency</span> is', 40) +
          result(r'\eta=\frac{L_{\min}}{\bar L}', 58, 'margin:28px 0;align-self:flex-start') +
          steps([(r'\bar L\ge L_{\min}\ \Rightarrow\ \eta\le1', 'no code beats the minimum'),
                 (r'\eta\to1', 'the encoder is efficient when $\\eta$ is close to 1')], size=42, top=24) +
          ann('Open question: what is $L_{\\min}$? The source-coding theorem answers it.', 32, 'margin-top:26px'))
    slide('The source-coding theorem',
          lead('Given a DMS of entropy $H(S)$, the average codeword length of <b>any</b> uniquely decodable code satisfies', 40) +
          result(r'\bar L\ \ge\ H(S)', 56, 'margin:20px 0;align-self:flex-start') +
          li('Entropy is the fundamental limit on the average number of bits per source symbol.', 36, True) +
          li('Codes for long blocks reach $\\bar L_n/n<H(S)+1/n$ bits per symbol (section 7), so they come as close to $H(S)$ as we like: $L_{\\min}=H(S)$ and', 36, True) +
          M(r'\eta=\frac{H(S)}{\bar L}', 50, 'margin:10px 0 0 60px', cls='f') +
          ann('The proof needs the Kraft inequality and is given in section 6. A code for single symbols reaches $\\bar L=H(S)$ only when every $p_k$ is a power of 1/2.', 30, 'margin-top:18px'))
    example('Codes for English letters', 'Extra example', 'EXTRA EXAMPLE',
            ['Treat English text as a source of 26 letters with the frequencies in the bar chart.'],
            [('a', 'How many bits does a fixed-length code need?'), ('b', 'What do the entropy and a good letter-by-letter code give?'),
             ('c', 'How can text be coded with about 1.3 bits per letter?')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'2^4=16<26\le32=2^5\Rightarrow\bar L=\R{5\ \text{bits}}', 'smallest power of 2 that covers 26 letters'),
                   (r'H\approx4.17,\quad \bar L_{\text{Huffman}}\approx\R{4.20}\ \text{bits/letter}', 'entropy of the letter frequencies; a Huffman code (section 8) comes close'),
                   (r'\bar L\ge4.17\ \text{for any letter-by-letter code}', 'source-coding theorem, letters treated as independent'),
                   (r'\approx1.3\ \text{bits/letter needs context}', 'letters are not independent (q is followed by u); codes that exploit the dependence between letters can get below 4.17')], size=36, top=18),
            note='The 1.3 bits/letter figure is an estimate of the entropy of English when the dependence between letters is used.')
    slide('A Huffman code for English letters',
          '<div style="display:grid;grid-template-columns:860px 1fr;gap:50px;align-items:start">' +
          table(['Length $l$', 'Letters', 'Total probability'],
                [['3', 'E T', '0.2180'], ['4', 'A O I N S H R', '0.4790'], ['5', 'D L C U M W F', '0.2086'],
                 ['6', 'G Y P B V', '0.0820'], ['7', 'K', '0.0077'], ['9', 'J X Q Z', '0.0047']], 32) +
          '<div>' + steps([(r'\bar L=\sum_l l\cdot P(\text{length }l)', 'group the letters by codeword length'),
                 (r'=3(0.218)+4(0.479)+5(0.2086)+\dots', 'lengths 6, 7, 9 add $0.492+0.054+0.042$'),
                 (r'\bar L\approx\R{4.20\ \text{bits/letter}}', 'sum'),
                 (r'\eta=\tfrac{4.17}{4.20}\approx0.993', '$H\\approx4.17$ bits/letter from the individual letter probabilities')], size=34, top=12) + '</div></div>' +
          ann('Huffman code built from the bar-chart frequencies, scaled to add to 1. Its Kraft sum is exactly 1.', 30, 'margin-top:18px'),
          st='Extra example', note='The letter probabilities are those of the bar chart in this section, divided by their total so that they add to 1.')
    example('Efficiency of two codes', 'Extra example', 'EXTRA EXAMPLE',
            ['The source $\\{0.7,\\,0.2,\\,0.1\\}$ has $H(S)=1.1568$ bits. Two codes are proposed:',
             'Code A: 00, 01, 10.&nbsp;&nbsp; Code B: 0, 10, 11.'],
            [('a', 'Find $\\bar L$ and $\\eta$ of code A.'), ('b', 'Find $\\bar L$ and $\\eta$ of code B.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\bar L_A=2(0.7+0.2+0.1)=2\ \text{bits/symbol}', 'every codeword has 2 bits'),
                   (r'\eta_A=\tfrac{1.1568}{2}\approx\R{0.578}', 'efficiency'),
                   (r'\bar L_B=0.7(1)+0.2(2)+0.1(2)=1.3\ \text{bits/symbol}', 'short codeword for the frequent symbol'),
                   (r'\eta_B=\tfrac{1.1568}{1.3}\approx\R{0.890}', 'much closer to 1')], size=36, top=22))
    example('A code that reaches the entropy', 'Extra example · limit case', 'EXTRA EXAMPLE',
            ['The source $\\{\\tfrac12,\\tfrac14,\\tfrac18,\\tfrac18\\}$ is coded with 0, 10, 110, 111.'],
            [('a', 'Find $\\bar L$.'), ('b', 'Find $\\eta$ and explain the result.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\bar L=\tfrac12(1)+\tfrac14(2)+\tfrac18(3)+\tfrac18(3)=1.75', 'average length'),
                   (r'H(S)=1.75\ \text{bits}', 'computed in section 3'),
                   (r'\eta=\tfrac{1.75}{1.75}=\R{1}', 'the bound of the theorem is met with equality'),
                   (r'l_k=\log_2\tfrac1{p_k}', 'each length equals the self-information; possible because every $p_k$ is a power of 1/2')], size=40, top=22))
    summary('Source coding',
            [('Average length', r'\bar L=\sum_kp_kl_k'), ('Efficiency', r'\eta=H(S)/\bar L\le1'),
             ('Source-coding theorem', r'\bar L\ge H(S)'), ('Design rule', r'\text{frequent symbol}\Rightarrow\text{short codeword}')],
            'an encoder is efficient when $\\eta$ is <b>close to 1</b>; $\\eta\\le1$ holds for every uniquely decodable code.')
