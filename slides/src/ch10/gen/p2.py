"""Part 2: sections 5-8 (prefix codes, Kraft inequality, bounds, Huffman coding)."""
from lib import *
from figs import *

CODES = {'I': ['0', '1', '00', '11'], 'II': ['0', '10', '110', '111'], 'III': ['0', '01', '011', '0111']}


def tree(name, w=520, h=380):
    return code_tree({S(k): c for k, c in enumerate(CODES[name])}, w, h, label=f'Code tree of Code {name}: ' + ', '.join(CODES[name]))


def build():
    # ---------------- Section 5 ----------------
    opener(5, 'Prefix Codes', ['Lossless compression', 'Prefix condition', 'Code trees', 'Unique decoding'])
    slide('Lossless compression and the prefix condition',
          lead('<span class="term">Lossless data compression:</span> remove redundant information before transmission, so fewer bits per symbol are sent on average and the symbols can still be recovered exactly.', 38) +
          result(r'\text{Prefix code: no codeword is a prefix of another codeword}', 42, 'margin:30px 0;align-self:flex-start') +
          li('A <span class="term">prefix</span> of a codeword is its first few bits: 1, 11 and 110 are prefixes of 110.', 38, True) +
          li('With a prefix code the decoder knows a codeword has ended the moment its last bit arrives. No look-ahead is needed, so a prefix code is also called <b>instantaneous</b>.', 38, True))
    example('Which codes are prefix codes?', 'Example', 'EXAMPLE',
            ['A source has four symbols with the codes below.',
             table(['Symbol', '$p_k$', 'I', 'II', 'III'], [['$s_0$', '0.5', '0', '0', '0'], ['$s_1$', '0.25', '1', '10', '01'],
                                                          ['$s_2$', '0.125', '00', '110', '011'], ['$s_3$', '0.125', '11', '111', '0111']], 28, 'margin:10px 0')],
            [('a', 'Is each code a prefix code?')], {'a'}, 'SOLUTION',
            steps([(r'\text{I: }0\text{ is a prefix of }00,\ 1\text{ of }11', 'Code I is not a prefix code'),
                   (r'\text{II: }0,\ 10,\ 110,\ 111', 'no codeword starts another one: Code II is a prefix code'),
                   (r'\text{III: }0\text{ is a prefix of }01,\ 011,\ 0111', 'Code III is not a prefix code'),
                   (r'\text{only Code II is a prefix code}', 'check every pair: a short codeword against the start of every longer one')], size=38, top=22),
            note='The same table is used again for decoding and for the Kraft inequality.')
    slide('Code trees',
          lead('Draw a codeword as a path from the root: bit 0 goes up, bit 1 goes down. A code is a prefix code when <b>every codeword ends at a leaf</b>.', 36) +
          '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;margin-top:20px">' +
          ''.join(f'<div class="f"><p class="lead" style="font-size:34px;color:#1C2A5E;font-weight:700">Code {n}</p>{tree(n)}<p class="ann" style="font-size:28px">{a}</p></div>'
                  for n, a in (('I', 'codewords 0 and 1 have children: not prefix'), ('II', 'every codeword is a leaf: prefix'),
                               ('III', 'codewords 0, 01, 011 have children: not prefix'))) + '</div>')
    example('Decoding one bit sequence with three codes', 'Example', 'EXAMPLE',
            ['The sequence <b>1011111000</b> is received. Decode it with Codes I, II and III of the table.',
             'I: 0, 1, 00, 11 &nbsp; II: 0, 10, 110, 111 &nbsp; III: 0, 01, 011, 0111'],
            [('a', 'Code I'), ('b', 'Code II'), ('c', 'Code III')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'1|0|11|11|1|0|00\to s_1s_0s_3s_3s_1s_0s_2', 'Code I, one parsing'),
                   (r'1|0|1|1|1|1|1|0|0|0\to s_1s_0s_1s_1s_1s_1s_1s_0s_0s_0', 'another parsing of the same bits: Code I is not uniquely decodable'),
                   (r'10|111|110|0|0\to\R{s_1s_3s_2s_0s_0}', 'Code II: each codeword is recognised as soon as it ends; one answer'),
                   (r'\text{III: no codeword starts with }1', 'Code III cannot have produced this sequence')], size=34, top=16))
    slide('Uniquely decodable is not the same as prefix',
          '<div style="display:grid;grid-template-columns:1fr 600px;gap:50px;align-items:center"><div>' +
          lead('Code III fails the prefix test, yet every bit sequence it produces decodes in one way only: each codeword starts with 0 and holds no other 0.', 36) +
          M(r's_0s_1s_2s_3s_0\to\underbrace{0}_{s_0}\,\underbrace{01}_{s_1}\,\underbrace{011}_{s_2}\,\underbrace{0111}_{s_3}\,\underbrace{0}_{s_0}', 44, 'margin:24px 0', cls='f') +
          lead('A shorter codeword is known to have ended only when the <b>next 0</b> or the end of the message arrives (0111 is complete at once): decoding is unique but delayed.', 36, frag=True) + '</div>' +
          svg(600, 420, '<rect x="10" y="10" width="580" height="400" rx="30" fill="#F5F7FC" stroke="#1C2A5E" stroke-width="3"/>'
              + T(300, 50, 'all codes', 28, color=NAVY, weight=700) + T(300, 82, 'Code I', 26, color=RED)
              + '<rect x="60" y="110" width="480" height="280" rx="26" fill="#E6F0FB" stroke="#1F5FBF" stroke-width="3"/>'
              + T(300, 148, 'uniquely decodable', 28, color=BLUE, weight=700) + T(300, 180, 'Code III', 26, color=RED)
              + '<rect x="120" y="210" width="360" height="160" rx="22" fill="#F1F8F4" stroke="#1E7B4F" stroke-width="3"/>'
              + T(300, 270, 'prefix (instantaneous)', 28, color=GREEN, weight=700) + T(300, 310, 'Code II', 26, color=RED),
              'Nested sets: prefix codes inside uniquely decodable codes inside all codes; Code II, Code III and Code I as examples') + '</div>' +
          tbox('Why prefix codes', 'Every prefix code is uniquely decodable, and it decodes without delay. We use prefix codes from now on.', style='margin-top:26px'))
    example('Testing and using a prefix code', 'Extra example', 'EXTRA EXAMPLE',
            ['A four-symbol source uses the code $s_0=0$, $s_1=10$, $s_2=110$, $s_3=1110$.'],
            [('a', 'Is it a prefix code?'), ('b', 'Decode 1101110010.'), ('c', 'Can a codeword be shortened?')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'0,\ 10,\ 110,\ 1110', 'no codeword is the start of another: prefix code'),
                   (r'110|1110|0|10\to\R{s_2s_3s_0s_1}', 'read bits until a codeword is complete, then start again'),
                   (r'1110\to111', '111 is not a codeword and starts no other one'),
                   (r'0,10,110,111', 'still a prefix code, one bit shorter for $s_3$; this is Code II')], size=40, top=22))
    example('Building a prefix code from a tree', 'Extra example', 'EXTRA EXAMPLE',
            ['A source has probabilities $\\{0.4,\\,0.3,\\,0.15,\\,0.1,\\,0.05\\}$. Give the codewords as the leaves of a tree with lengths 1, 2, 3, 4, 4.'],
            [('a', 'Write the codewords.'), ('b', 'Find $\\bar L$.'), ('c', 'Find $H(S)$ and $\\eta$.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'0,\ 10,\ 110,\ 1110,\ 1111', 'take the upper branch as a leaf at each depth'),
                   (r'\bar L=0.4+0.6+0.45+0.4+0.2=2.05', '$p_kl_k$ for lengths 1, 2, 3, 4, 4; bits/symbol'),
                   (r'H(S)=0.529+0.521+0.411+0.332+0.216', 'terms $-p\\log_2 p$, rounded'),
                   (r'H(S)\approx2.009\ \text{bits/symbol}', 'add'),
                   (r'\eta=2.009/2.05\approx\R{0.980}', 'efficiency')], size=34, top=10))
    summary('Prefix codes',
            [('Prefix condition', r'\text{no codeword starts another}'), ('Tree test', r'\text{every codeword is a leaf}'),
             ('Hierarchy', r'\text{prefix}\subset\text{uniquely decodable}'), ('Decoding', r'\text{prefix}\Rightarrow\text{no delay}')],
            'a code that is not prefix can still be uniquely decodable (Code III); “not prefix” does not mean “not decodable”.')

    # ---------------- Section 6 ----------------
    opener(6, 'The Kraft Inequality', ['A budget for lengths', 'Proof on a tree', 'Existence of a code', 'Proof that length $\\ge$ entropy'])
    slide('The Kraft inequality',
          lead('A DMS has symbols $s_1,\\dots,s_K$ with probabilities $p_1,\\dots,p_K$; the codeword of $s_k$ has $l_k$ bits. For a prefix code the lengths must satisfy', 38) +
          result(r'\sum_{k=1}^{K}2^{-l_k}\le1', 58, 'margin:28px 0;align-self:flex-start') +
          li('Each codeword uses a share $2^{-l_k}$ of a total budget of 1.', 38, True) +
          li('A 1-bit codeword uses half the budget; a 3-bit codeword uses one eighth.', 38, True) +
          li('Short codewords are expensive, so only a few symbols can have them.', 38, True))
    slide('Why the Kraft inequality holds',
          '<div style="display:grid;grid-template-columns:820px 1fr;gap:40px;align-items:center">' + fig_kraft() + '<div>' +
          steps([(r'l_{\max}=\max_kl_k', 'grow the full tree down to depth $l_{\\max}$: $2^{l_{\\max}}$ leaves'),
                 (r'2^{\,l_{\max}-l_k}\ \text{leaves below codeword }k', 'every leaf that starts with codeword $k$'),
                 (r'\sum_k2^{\,l_{\max}-l_k}\le2^{\,l_{\max}}', 'prefix code: no codeword lies below another, so the leaf sets do not overlap'),
                 (r'\R{\sum_k2^{-l_k}\le1}', 'divide by $2^{l_{\\max}}$')], size=36, top=16, first=0) + '</div></div>',
          st='Derivation', note='The tree shows the code 0, 10, 110, 111: its leaves are used exactly once, so the sum is 1.')
    slide('What the inequality does and does not say',
          '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px">' +
          card('Necessary', lead('Every prefix code satisfies it. If the sum exceeds 1, no prefix code has those lengths.', 32), 'card f') +
          card('Enough for existence', lead('If lengths satisfy it, a prefix code with those lengths exists: sort the lengths from shortest to longest and give each the first free node at its depth; the sum $\\le1$ leaves a free node every time.', 32), 'card f') +
          card('Not a test of a given code', lead('A particular code can satisfy the sum and still not be prefix: Code III has sum 0.9375.', 32), 'card f') + '</div>' +
          tbox('In one line', 'Kraft decides which <b>lengths</b> are possible, not whether a <b>given code</b> is prefix.', style='margin-top:36px') +
          ann('The same inequality also holds for every uniquely decodable code (McMillan), so the bound of the next slides covers those codes too.', 30, 'margin-top:26px'))
    example('Kraft sums of Codes I, II and III', 'Example', 'EXAMPLE',
            ['Lengths: Code I 1, 1, 2, 2; Code II 1, 2, 3, 3; Code III 1, 2, 3, 4.'],
            [('a', 'Evaluate $\\sum_k2^{-l_k}$ for each code.'), ('b', 'What can be concluded?')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\text{I: }2^{-1}+2^{-1}+2^{-2}+2^{-2}=1.5>1', 'violates Kraft: no prefix code has these lengths'),
                   (r'\text{II: }2^{-1}+2^{-2}+2^{-3}+2^{-3}=1', 'satisfies Kraft with equality; Code II is prefix'),
                   (r'\text{III: }2^{-1}+2^{-2}+2^{-3}+2^{-4}=0.9375', 'satisfies Kraft'),
                   (r'\text{yet Code III is not prefix}', 'the sum allows a prefix code with lengths 1, 2, 3, 4 (e.g. 0, 10, 110, 1110), not this one')], size=38, top=22))
    slide('Proof of the source-coding theorem',
          lead('For a prefix code with lengths $l_k$, compare $\\bar L$ with $H(S)$ (sums over the symbols with $p_k>0$):', 38) +
          steps([(r'H(S)-\bar L=\sum_kp_k\log_2\frac1{p_k}-\sum_kp_kl_k=\sum_kp_k\log_2\frac{2^{-l_k}}{p_k}', 'write $l_k=-\\log_2 2^{-l_k}$'),
                 (r'\le\frac1{\ln2}\sum_kp_k\Big(\frac{2^{-l_k}}{p_k}-1\Big)', '$\\ln x\\le x-1$ with $x=2^{-l_k}/p_k$'),
                 (r'=\frac1{\ln2}\Big(\sum_k2^{-l_k}-1\Big)\le0', '$\\sum_kp_k=1$, then the Kraft inequality'),
                 (r'\R{\bar L\ge H(S)}', 'equality only when every $x=1$, as $\\ln x=x-1$ only there: $p_k=2^{-l_k}$ for every $k$')], size=36, top=10),
          st='Derivation', note='This completes the proof promised in section 4.')
    example('Lengths that cannot work', 'Extra example', 'EXTRA EXAMPLE',
            ['A designer wants a prefix code for four symbols with lengths 1, 2, 2, 3.'],
            [('a', 'Apply the Kraft inequality.'), ('b', 'Explain the result with the code tree.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'2^{-1}+2^{-2}+2^{-2}+2^{-3}=1.125>1', 'the budget is exceeded'),
                   (r'\text{no prefix code with lengths }1,2,2,3', 'Kraft is necessary'),
                   (r'0\ \Rightarrow\ \text{only }10,\ 11\ \text{remain at depth 2}', 'after 0 the whole upper half of the tree is used'),
                   (r'10,\ 11\ \text{used}\Rightarrow\text{no free node at depth 3}', 'the fourth codeword has nowhere to go')], size=38, top=22))
    example('Constructing a code from lengths', 'Extra example', 'EXTRA EXAMPLE',
            ['Five symbols need lengths 1, 3, 3, 3, 3.'],
            [('a', 'Check the Kraft inequality.'), ('b', 'Construct a prefix code.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'2^{-1}+4\cdot2^{-3}=0.5+0.5=1', 'Kraft holds with equality'),
                   (r'l=1:\ 0', 'first free node at depth 1'),
                   (r'l=3:\ 100,\ 101,\ 110,\ 111', 'the four free nodes at depth 3 below 1'),
                   (r'\{0,100,101,110,111\}', 'every leaf of the depth-3 tree is used once')], size=40, top=22))
    example('A code with a spare leaf', 'Extra example', 'EXTRA EXAMPLE',
            ['Five symbols with probabilities $\\{0.3,\\,0.3,\\,0.2,\\,0.1,\\,0.1\\}$ get the code 00, 01, 100, 101, 110.'],
            [('a', 'Evaluate the Kraft sum.'), ('b', 'Improve the code; find the gain in $\\bar L$.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'2\cdot2^{-2}+3\cdot2^{-3}=0.875<1', 'one eighth of the budget is unused (leaf 111)'),
                   (r'\bar L=0.6(2)+0.4(3)=2.4', 'average length of the given code'),
                   (r'110\to11', '11 is free: no other codeword starts with 11 once 110 is removed'),
                   (r'\bar L=0.6(2)+0.3(3)+0.1(2)=\R{2.3}', 'Kraft sum is now 1; the code saves 0.1 bit per symbol')], size=38, top=22))
    summary('The Kraft inequality',
            [('Kraft', r'\sum_k2^{-l_k}\le1'), ('Meaning', r'\text{lengths share a budget of }1'),
             ('Converse', r'\text{sum}\le1\Rightarrow\text{a prefix code exists}'), ('Consequence', r'\bar L\ge H(S)')],
            'satisfying the Kraft inequality does not make a <b>given</b> code prefix; it only shows that <b>some</b> prefix code has those lengths.')

    # ---------------- Section 7 ----------------
    opener(7, 'Bounds for Prefix Codes', ['Lower and upper bound', 'Shannon lengths', 'Dyadic sources', 'Extended source'])
    slide('How close can a prefix code get to $H(S)$?',
          lead('Every prefix code has $\\bar L\\ge H(S)$. A good choice of lengths also gives an upper bound:', 38) +
          result(r'H(S)\le\bar L<H(S)+1', 56, 'margin:30px 0;align-self:flex-start') +
          li('The left side holds for <b>every</b> prefix code (section 6).', 38, True) +
          li('The right side holds for a well-chosen code, and therefore for the best one.', 38, True) +
          li('A poor code can be as long as we like; the upper bound is about the best code.', 38, True))
    slide('Shannon lengths give the upper bound',
          lead('Code only the symbols with $p_k>0$ (a symbol that never occurs needs no codeword) and choose $l_k=\\lceil\\log_2(1/p_k)\\rceil$, the self-information rounded up.', 36) +
          steps([(r'\log_2\frac1{p_k}\le l_k<\log_2\frac1{p_k}+1', 'rounding up adds less than one bit'),
                 (r'2^{-l_k}\le p_k\ \Rightarrow\ \sum_k2^{-l_k}\le\sum_kp_k=1', 'left inequality; 2^{−x} decreases, so the inequality turns. Kraft holds: a prefix code with these lengths exists'),
                 (r'\bar L=\sum_kp_kl_k<\sum_kp_k\Big(\log_2\frac1{p_k}+1\Big)', 'right inequality, weighted by p_k'),
                 (r'=H(S)+1\ \Rightarrow\ \R{H(S)\le\bar L<H(S)+1}', 'definition of $H(S)$ and $\\sum_kp_k=1$; the left side is section 6')], size=36, top=12),
          st='Derivation')
    slide('Dyadic sources: the code matches the source',
          lead('If every probability is a power of one half, $p_k=2^{-l_k}$, the source is <span class="term">dyadic</span>.', 38) +
          steps([(r'\sum_k2^{-l_k}=\sum_kp_k=1\le1', 'Kraft holds with equality: a prefix code with lengths l_k exists'),
                 (r'\bar L=\sum_kp_kl_k=\sum_k\frac{l_k}{2^{l_k}}', 'average length'),
                 (r'H(S)=\sum_k2^{-l_k}\log_2\big(2^{l_k}\big)=\sum_k\frac{l_k}{2^{l_k}}', 'entropy with $p_k=2^{-l_k}$'),
                 (r'\R{\bar L=H(S)}', 'the two sums are the same: efficiency 1 (for $H(S)>0$)')], size=38, top=12),
          st='Derivation', note='The four-symbol source {1/2, 1/4, 1/8, 1/8} with code 0, 10, 110, 111 is dyadic.')
    slide('Coding blocks brings the length down to $H(S)$',
          '<div style="display:grid;grid-template-columns:1fr 760px;gap:40px;align-items:center"><div>' +
          steps([(r'nH(S)\le\bar L_n<nH(S)+1', 'apply the bound to $S^n$; memoryless source, so its entropy is $nH(S)$'),
                 (r'H(S)\le\frac{\bar L_n}n<H(S)+\frac1n', 'divide by $n$: bits per original symbol'),
                 (r'\lim_{n\to\infty}\frac{\bar L_n}n=\R{H(S)}', 'the gap $1/n$ goes to zero')], size=40, top=24, first=0) +
          ann('$\\bar L_n$ is the average codeword length of the best (Huffman) prefix code for blocks of $n$ symbols. Plot: source $\\{0.7,0.2,0.1\\}$; the approach is not monotone.', 30, 'margin-top:20px') + '</div>' +
          fig_ln_over_n() + '</div>',
          st='Derivation', note='The plotted points are Huffman codes (section 8) for the source {0.7, 0.2, 0.1} and its extensions.')
    example('A Shannon code for the three-symbol source', 'Extra example', 'EXTRA EXAMPLE',
            ['The source $\\{0.7,\\,0.2,\\,0.1\\}$ has $H(S)=1.1568$ bits.'],
            [('a', 'Find the Shannon lengths and check Kraft.'), ('b', 'Find $\\bar L$ and check the bounds.'), ('c', 'Compare with the code 0, 10, 11.')],
            {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'\lceil0.515\rceil=1,\ \lceil2.32\rceil=3,\ \lceil3.32\rceil=4', '$l_k=\\lceil\\log_2(1/p_k)\\rceil$'),
                   (r'2^{-1}+2^{-3}+2^{-4}=0.6875\le1', 'a prefix code exists: 0, 100, 1010'),
                   (r'\bar L=0.7+0.6+0.4=1.7<2.1568', 'inside the bounds $[1.1568,\\ 2.1568)$'),
                   (r'1.3<1.7', 'Shannon lengths guarantee the bound but are not the best code')], size=38, top=20))
    example('A dyadic source at the lower bound', 'Extra example · limit case', 'EXTRA EXAMPLE',
            ['The source $\\{\\tfrac12,\\tfrac14,\\tfrac18,\\tfrac18\\}$ is dyadic.'],
            [('a', 'Find the Shannon lengths.'), ('b', 'Check that $\\bar L=H(S)$.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'l_k=\log_2\tfrac1{p_k}=1,2,3,3', 'no rounding is needed'),
                   (r'\sum_k2^{-l_k}=\tfrac12+\tfrac14+\tfrac18+\tfrac18=1', 'Kraft with equality: code 0, 10, 110, 111'),
                   (r'\bar L=\tfrac12+\tfrac24+\tfrac38+\tfrac38=1.75', 'average length'),
                   (r'H(S)=1.75\Rightarrow\bar L=H(S)\ \checkmark', 'the lower bound is reached, as derived for dyadic sources')], size=40, top=22))
    summary('Bounds for prefix codes',
            [('Best prefix code', r'H(S)\le\bar L<H(S)+1'), ('Shannon lengths', r'l_k=\lceil\log_2(1/p_k)\rceil'),
             ('Dyadic source', r'p_k=2^{-l_k}\Rightarrow\bar L=H(S)'), ('Extension', r'\bar L_n^{\text{best}}/n\to H(S)')],
            'the upper bound $H(S)+1$ is a promise about the <b>best</b> prefix code, not about every prefix code.')

    # ---------------- Section 8 ----------------
    opener(8, 'Huffman Coding', ['Algorithm', 'Worked example', 'Non-uniqueness', 'Variance', 'Optimality'])
    slide('Huffman coding',
          lead('<span class="term">Huffman coding</span> builds a prefix code with the shortest possible average length $\\bar L$ for a given source.', 38) +
          li('Basic idea: a more probable symbol never gets a longer codeword than a less probable one.', 38, True, 'margin-top:20px') +
          li('Simple to run, even on a small microprocessor.', 38, True) +
          li('Used inside JPEG images and MP3 audio, among others.', 38, True) +
          '<p class="lead" style="font-size:38px;margin-top:22px;color:#1C2A5E;font-weight:700">Algorithm</p>' +
          li('<b>1.</b> List the symbols in order of decreasing probability.', 36, True) +
          li('<b>2.</b> Give 0 and 1 to the two least probable entries, merge them into one entry with the sum of their probabilities, and re-sort the list.', 36, True) +
          li('<b>3.</b> Repeat until two entries remain; give them 0 and 1. Read each codeword backwards, from the last stage to the first.', 36, True))
    fig1, code1 = fig_huffman([0.4, 0.2, 0.2, 0.1, 0.1], ['s0', 's1', 's2', 's3', 's4'], True)
    slide('Huffman code for a five-symbol source',
          lead('Source $\\{0.4,\\,0.2,\\,0.2,\\,0.1,\\,0.1\\}$. A merged entry (red) is placed <b>as high as possible</b> among equal probabilities.', 36) +
          '<div style="margin-top:20px">' + fig1 + '</div>' +
          ann('Reading $s_3$: stage IV gives 0, stage III gives 1, stage I gives 0, so $s_3=010$.', 30, 'margin-top:8px'),
          st='Example')
    example('Length, entropy and efficiency', 'Example', 'EXAMPLE',
            ['The Huffman code of the five-symbol source is 00, 10, 11, 010, 011 for probabilities 0.4, 0.2, 0.2, 0.1, 0.1.'],
            [('a', 'Find $\\bar L$.'), ('b', 'Find $H(S)$ and $\\eta$.'), ('c', 'Compare with a 3-bit fixed-length code.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'\bar L=0.8+0.4+0.4+0.3+0.3=2.2', '$p_kl_k$ with lengths 2, 2, 2, 3, 3; bits/symbol'),
                   (r'H(S)\approx0.5288+2(0.4644)+2(0.3322)\approx2.1219', 'terms $-p\\log_2 p$, rounded; bits/symbol'),
                   (r'\eta=\tfrac{2.1219}{2.2}\approx\R{0.965}', '$\\bar L$ exceeds $H(S)$ by only 3.7 %'),
                   (r'1-\tfrac{2.2}{3}\approx\R{26.7\,\%}\ \text{fewer bits}', 'five symbols need 3 bits each in a fixed-length code')], size=34, top=20))
    fig2, code2 = fig_huffman([0.4, 0.2, 0.2, 0.1, 0.1], ['s0', 's1', 's2', 's3', 's4'], False)
    slide('The Huffman code is not unique',
          lead('The 0/1 labels are arbitrary, and a merged entry may tie with another entry. Code B places the merged entry <b>as low as possible</b> (code A, before, as high):', 36) +
          '<div style="margin-top:16px">' + fig2 + '</div>' +
          M(r'\bar L_B=0.4(1)+0.2(2)+0.2(3)+0.1(4)+0.1(4)=2.2=\bar L_A', 40, 'margin-top:4px', cls='f'),
          st='Example')
    slide('Variance of the codeword length',
          lead('Both codes have $\\bar L=2.2$. They differ in how much the codeword length varies:', 38) +
          result(r'\sigma^2=\sum_{k}p_k\,(l_k-\bar L)^2', 46, 'margin:20px 0;align-self:flex-start') +
          steps([(r'\sigma_A^2=0.4(0.2)^2+2(0.2)(0.2)^2+2(0.1)(0.8)^2=\R{0.16}', 'code A, lengths 2, 2, 2, 3, 3; $\\mathrm{bits}^2$'),
                 (r'\sigma_B^2=0.4(1.2)^2+0.2(0.2)^2+0.2(0.8)^2+2(0.1)(1.8)^2=\R{1.36}', 'code B, lengths 1, 2, 3, 4, 4; $\\mathrm{bits}^2$')], size=38, top=20) +
          tbox('Minimum-variance rule', 'Place a merged entry as high as possible. With a small variance the number of bits per symbol fluctuates less, which eases buffering when bits leave at a constant rate.', style='margin-top:24px'))
    slide('Huffman codes are optimal: two facts',
          lead('Order the symbols so that $p_1\\ge p_2\\ge\\dots\\ge p_K$. An optimal prefix code exists with these properties:', 36) +
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:20px"><div class="f">' +
          '<p class="lead" style="font-size:34px;color:#1C2A5E;font-weight:700">' + tx('Fact 1: $p_j>p_k\\Rightarrow l_j\\le l_k$') + '</p>' +
          step(1, r'\Delta\bar L=p_jl_k+p_kl_j-p_jl_j-p_kl_k', 'swap the codewords of s_j and s_k', 34, 14, False) +
          step(2, r'=-(p_j-p_k)(l_j-l_k)<0\ \text{if }l_j>l_k', 'a swap would shorten the code, so an optimal code has $l_j\\le l_k$', 34, 14, False) +
          '</div><div class="f"><p class="lead" style="font-size:34px;color:#1C2A5E;font-weight:700">Fact 2: two longest are siblings</p>' +
          step(3, r'\text{longest codeword has a sibling}', 'otherwise drop its last bit: still prefix, and shorter', 34, 14, False) +
          step(4, r's_{K-1},\,s_K\ \text{at the deepest level}', 'by fact 1 the two least probable can take the deepest leaves; a swap of leaves at equal depth keeps $\\bar L$, so they can be siblings', 34, 14, False) +
          '</div></div>',
          st='Derivation (1/2)')
    slide('Huffman codes are optimal: the merge step',
          steps([(r"p'=p_{K-1}+p_K", 'merge the two least probable symbols into one entry, as Huffman does'),
                 (r"\bar L=\bar L'+p'", 's_{K−1} and s_K have one more bit than the merged entry'),
                 (r"\min\bar L\iff\min\bar L'", "$p'$ does not depend on the code; by facts 1–2 a best tree for $K$ symbols folds into a tree for $K-1$, and any tree for $K-1$ unfolds back, so the best code for $K$ comes from the best for $K-1$"),
                 (r'K=2:\ \{0,1\}\ \text{is optimal}', 'repeat the merge down to two entries; one bit each cannot be improved')], size=36, top=10) +
          tbox('Result', 'Huffman coding gives the smallest $\\bar L$ of all prefix codes for the source; with sections 6 and 7, $H(S)\\le\\bar L_{\\text{Huffman}}<H(S)+1$.', style='margin-top:16px'),
          st='Derivation (2/2)')
    example('Huffman code of a dyadic source', 'Extra example · limit case', 'EXTRA EXAMPLE',
            ['Construct a Huffman code for $s_1,\\dots,s_4$ with probabilities $\\{\\tfrac12,\\tfrac14,\\tfrac18,\\tfrac18\\}$.'],
            [('a', 'Run the algorithm.'), ('b', 'Compare $\\bar L$ with $H(S)$.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\tfrac18+\tfrac18=\tfrac14:\ \{\tfrac12,\tfrac14,\tfrac14\}', 'merge $s_3$ (bit 0) and $s_4$ (bit 1)'),
                   (r'\tfrac14+\tfrac14=\tfrac12:\ \{\tfrac12,\tfrac12\}', 'merge $s_2$ (bit 0) and the entry $\\{s_3,s_4\\}$ (bit 1)'),
                   (r'\tfrac12+\tfrac12=1', '$s_1$ gets 0, the entry $\\{s_2,s_3,s_4\\}$ gets 1'),
                   (r'0,\ 10,\ 110,\ 111', 'read the bits backwards, last merge first'),
                   (r'\bar L=1.75=H(S)\ \text{bits/symbol}', 'a dyadic source: Huffman reaches the entropy exactly')], size=36, top=12))
    fig3, code3 = fig_huffman([0.3, 0.25, 0.15, 0.12, 0.1, 0.08], ['s0', 's1', 's2', 's3', 's4', 's5'], True, 1100, 500)
    slide('Huffman code for six symbols',
          '<div style="display:grid;grid-template-columns:1100px 1fr;gap:30px;align-items:start">' + fig3 + '<div style="margin-top:20px">' +
          M(r'\bar L=0.55(2)+0.45(3)=2.45', 36, cls='f') + ann('two codewords of 2 bits, four of 3 bits', 26) +
          M(r'H(S)=2.422', 36, 'margin-top:20px', cls='f') + ann('sum of $-p\\log_2 p$', 26) +
          M(r'\eta=\tfrac{2.422}{2.45}=\R{0.989}', 36, 'margin-top:20px', cls='f') +
          M(r'\begin{aligned}\textstyle\sum_k2^{-l_k}&=2\cdot\tfrac14+4\cdot\tfrac18\\&=1\end{aligned}', 32, 'margin-top:20px', cls='f') + ann('Kraft with equality: no leaf is wasted', 26) + '</div></div>',
          st='Extra example · source $\\{0.3,0.25,0.15,0.12,0.1,0.08\\}$')
    ext = [('$s_1s_1$', '0.49', '0'), ('$s_1s_2$', '0.14', '100'), ('$s_2s_1$', '0.14', '101'), ('$s_1s_3$', '0.07', '1100'),
           ('$s_3s_1$', '0.07', '1101'), ('$s_2s_2$', '0.04', '1110'), ('$s_3s_2$', '0.02', '11110'), ('$s_2s_3$', '0.02', '111110'), ('$s_3s_3$', '0.01', '111111')]
    example('Huffman coding of the second extension', 'Extra example', 'EXTRA EXAMPLE',
            ['The source $\\{0.7,0.2,0.1\\}$ is coded in blocks of two symbols with a Huffman code for $S^2$.',
             table(['Block', 'Prob.', 'Code', 'Block', 'Prob.', 'Code'], [list(ext[i]) + (list(ext[i + 5]) if i + 5 < 9 else ['', '', '']) for i in range(5)], 22, 'margin-top:4px')],
            [('a', 'Find $\\bar L_2$ and the bits per source symbol.'), ('b', 'Compare with coding single symbols.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\bar L_2=0.49(1)+0.28(3)+0.18(4)+0.02(5)+0.03(6)', 'group codewords of equal length'),
                   (r'=0.49+0.84+0.72+0.10+0.18=2.33', 'bits per block'),
                   (r'\bar L_2/2=1.165', 'bits per source symbol'), (r'\eta=\tfrac{1.1568}{1.165}=\R{0.993}', 'efficiency against $H(S)=1.1568$'),
                   (r'\text{single symbols: }\bar L=1.3,\ \eta=0.890', 'code 0, 10, 11; blocks bring the length close to $H(S)$')], size=34, top=8),
            panel_cls='panel long')
    summary('Huffman coding',
            [('Rule', r'\text{merge the two least probable entries}'), ('Optimality', r'\textstyle\bar L_{\text{H}}=\min_{\text{prefix codes}}\sum_kp_kl_k'),
             ('Bounds', r'H(S)\le\bar L_{\text{H}}<H(S)+1'), ('Variance', r'\sigma^2=\sum_kp_k(l_k-\bar L)^2')],
            'Huffman codes are not unique; different Huffman codes for one source have the same $\\bar L$ but can have different variances.')
