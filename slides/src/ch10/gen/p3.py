"""Part 3: sections 9-13 (Lempel-Ziv, channels, mutual information, capacity, Shannon's capacity law)."""
import math, random
from lib import *
from figs import *


def lz_rate(N, seed=1, p1=0.1):
    """Output bits per input bit of LZ78 with a pointer just wide enough for the current codebook, plus one bit."""
    rnd = random.Random(seed)
    s = ''.join('1' if rnd.random() < p1 else '0' for _ in range(N))
    book = {'': 0}; i = 0; bits = 0
    while i < len(s):
        j = i
        while j < len(s) and s[i:j + 1] in book:
            j += 1
        n = len(book)
        bits += max(1, math.ceil(math.log2(n))) + 1
        book[s[i:j + 1]] = n
        i = j + 1
    return bits / N


def build():
    # ---------------- Section 9 ----------------
    opener(9, 'The Lempel–Ziv Algorithm', ['Unknown statistics', 'Parsing into phrases', 'Pointer and new bit', 'Decoding'])
    slide('Compression without known statistics',
          lead('Static Huffman coding needs the symbol probabilities <b>before</b> coding starts. In practice they are often unknown, and they change from file to file.', 38) +
          lead('The <span class="term">Lempel–Ziv algorithm</span> (here its LZ78 form) learns as it goes:', 38, 'margin-top:26px') +
          li('it cuts the input into <b>phrases</b>, each the shortest string not yet in its codebook;', 38, True, 'margin-top:14px') +
          li('every new phrase is an earlier phrase plus one new bit, the <b>innovation bit</b>;', 38, True) +
          li('it sends the position of the earlier phrase and the new bit.', 38, True) +
          ann('Variants of this idea are used in common file-compression formats such as ZIP.', 30, 'margin-top:24px'))
    rows = [['1', '0', '—', '—'], ['2', '1', '—', '—'], ['3', '00', '1 1', '001 0'], ['4', '01', '1 2', '001 1'], ['5', '011', '4 2', '100 1'],
            ['6', '10', '2 1', '010 0'], ['7', '010', '4 1', '100 0'], ['8', '100', '6 1', '110 0'], ['9', '101', '6 2', '110 1']]
    slide('Parsing and coding a binary sequence',
          lead('Input: <b>000101110010100101</b>. The codebook starts with 0 at position 1 and 1 at position 2.', 36) +
          '<div style="display:grid;grid-template-columns:1fr 640px;gap:50px;margin-top:20px;align-items:start">' +
          table(['Position', 'Phrase', 'Root, bit position', 'Coded block'], rows, 30) + '<div>' +
          lead('<b>Root, bit position:</b> position of the earlier phrase, then the codebook position of the new bit: 1 for bit 0, 2 for bit 1.', 32, frag=True) +
          lead('<b>Coded block:</b> root position in 3 bits, then the new bit itself.', 32, 'margin-top:18px', True) +
          lead('Phrase 011 = phrase 01 (position 4) + bit 1 → 4 2 → 100 1.', 32, 'margin-top:18px', True) +
          ann('A 3-bit pointer reaches positions up to 7; a longer input would need 4-bit pointers to point at phrases 8 and 9.', 28, 'margin-top:18px') + '</div></div>',
          st='Example')
    example('Counting bits and decoding a block', 'Example', 'EXAMPLE',
            ['The 18-bit input 000101110010100101 was coded into the blocks of the table.'],
            [('a', 'How many bits are sent?'), ('b', 'Decode the received block 1101.'), ('c', 'Why is the output longer than the input?')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'7\ \text{blocks}\times(3+1)=28\ \text{bits}', 'roots up to position 6 need 3 bits; 1 innovation bit'),
                   (r'110_2=6\Rightarrow\text{phrase }10', 'the first three bits point to position 6'),
                   (r'10+1=\R{101}', 'append the innovation bit, the last bit of the block'),
                   (r'18\to28', 'a gain needs phrases longer on average than a 4-bit block; here $18/7\\approx2.6$ bits per phrase. Long inputs build long phrases')], size=38, top=22))
    data = [(n, lz_rate(n)) for n in (100, 1000, 10000, 100000, 1000000)]
    slide('Lempel–Ziv on long inputs',
          '<div style="display:grid;grid-template-columns:1fr 760px;gap:40px;align-items:center"><div>' +
          li('With a fixed pointer width, as in the example, every codeword has the <b>same length</b>, which suits synchronous transmission.', 34) +
          li('Practical coders use a fixed pointer, often 12 bits: a codebook of $2^{12}=4096$ phrases.', 34) +
          li('The gain appears for long inputs from a source with repeated patterns. A reported case: 50 KB from a source with $P(0)=0.9$ shrinks to 32 KB, $32/50=64\\,\\%$ of its size.', 34) +
          lead(f'Simulation: a source with $P(1)=0.1$ has $H=0.469$ bit. Output bits per input bit: {data[1][1]:.2f} for $10^3$ bits, {data[3][1]:.2f} for $10^5$, {data[4][1]:.2f} for $10^6$.', 32, 'margin-top:20px', True) +
          '</div>' + fig_lz_rate(760, 450, data) + '</div>',
          note='Simulated with a pointer just wide enough for the current codebook plus one innovation bit; random seed 1.')
    example('Encoding a new sequence', 'Extra example', 'EXTRA EXAMPLE',
            ['Encode <b>0011001010011</b> with the same rules: codebook starts with 0 (position 1) and 1 (position 2); 3-bit pointers.'],
            [('a', 'Parse the input into phrases.'), ('b', 'Write the coded blocks.'), ('c', 'Count the bits.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'00\,|\,11\,|\,001\,|\,01\,|\,0011', 'new phrases at positions 3, 4, 5, 6, 7'),
                   (r'00=(1,0),\ 11=(2,1),\ 001=(3,1)', 'pairs (root position, new bit itself), as in the coded block'),
                   (r'01=(1,1),\ 0011=(5,1)', 'root of 0011 is 001 at position 5'),
                   (r'0010\ 0101\ 0111\ 0011\ 1011', 'pointer in 3 bits, then the bit'),
                   (r'13\to20\ \text{bits}', 'again longer: the input is short')], size=38, top=16))
    example('Decoding Lempel–Ziv blocks', 'Extra example', 'EXTRA EXAMPLE',
            ['Blocks <b>0011 0100 1001</b> arrive (3-bit pointer, then the new bit). The codebook starts with 0 and 1.'],
            [('a', 'Decode the blocks.'), ('b', 'Check by encoding the result again.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'0011:\ 001\to\text{“0”},\ +1\Rightarrow01\ (\text{pos. }3)', 'pointer 1, new bit 1'),
                   (r'0100:\ 010\to\text{“1”},\ +0\Rightarrow10\ (\text{pos. }4)', 'pointer 2, new bit 0'),
                   (r'1001:\ 100\to\text{“10”},\ +1\Rightarrow101\ (\text{pos. }5)', 'pointer 4 refers to the phrase just decoded'),
                   (r'\text{output: }\R{0110101}', 'join the phrases'),
                   (r'01\,|\,10\,|\,101\ \checkmark', 'parsing 0110101 again gives the same phrases and blocks')], size=36, top=16))
    summary('The Lempel–Ziv algorithm',
            [('Idea', r'\text{new phrase}=\text{old phrase}+1\ \text{bit}'), ('Codeword', r'(\text{pointer},\ \text{innovation bit})'),
             ('Statistics', r'\text{not needed in advance}'), ('Output bits per input bit', r'\to H\text{: long input, stationary source}')],
            'a short input can come out <b>longer</b> after Lempel–Ziv coding; the gain needs long inputs.')

    # ---------------- Section 10 ----------------
    opener(10, 'Discrete Memoryless Channels', ['Transition probabilities', 'Channel matrix', 'Output distribution', 'Binary symmetric channel'])
    slide('The discrete memoryless channel',
          fig_dmc() +
          '<div style="margin-top:14px">' +
          li('<span class="term">Discrete:</span> the input $X$ takes $J$ values and the output $Y$ takes $K$ values.', 36, True) +
          li('<span class="term">Memoryless:</span> the current output depends only on the current input, not on earlier ones.', 36, True) +
          li('<span class="term">Transition probabilities:</span> $p(y_k\\mid x_j)=P(Y=y_k\\mid X=x_j)$, with $0\\le p(y_k\\mid x_j)\\le1$.', 36, True) + '</div>',
          note='The output is a noisy version of the input; the transition probabilities describe the noise completely.')
    slide('The channel matrix',
          lead('Collect the transition probabilities in a $J\\times K$ matrix: one row per input, one column per output.', 38) +
          M(r'\mathbf P=\begin{bmatrix}p(y_0|x_0)&p(y_1|x_0)&\cdots&p(y_{K-1}|x_0)\\p(y_0|x_1)&p(y_1|x_1)&\cdots&p(y_{K-1}|x_1)\\\vdots&&&\vdots\\p(y_0|x_{J-1})&p(y_1|x_{J-1})&\cdots&p(y_{K-1}|x_{J-1})\end{bmatrix}', 38, 'margin:20px 0') +
          steps([(r'\sum_{k=0}^{K-1}p(y_k|x_j)=1\quad\text{for every }j', 'given $x_j$, the channel delivers exactly one of the $K$ outputs: each row adds to 1')], size=40, top=10))
    slide('Input, joint and output distributions',
          steps([(r'p(x_j)=P(X=x_j),\quad j=0,\dots,J-1', 'input distribution: the a priori probabilities, chosen by the transmitter'),
                 (r'p(x_j,y_k)=P(Y=y_k|X=x_j)\,P(X=x_j)=p(y_k|x_j)\,p(x_j)', 'joint distribution: definition of conditional probability'),
                 (r'p(y_k)=\sum_{j=0}^{J-1}p(y_k|x_j)\,p(x_j)', 'output distribution: total probability over all inputs')], size=42, top=34),
          note='The channel fixes p(y_k|x_j); the transmitter fixes p(x_j). Section 12 chooses p(x_j) to send the most information.')
    example('The binary symmetric channel', 'Example', 'EXAMPLE',
            ['A binary channel flips each bit with probability $p$ and passes it with probability $1-p$. Inputs are equally likely.',
             fig_bsc(480, 250)],
            [('a', 'Write the channel matrix.'), ('b', 'Find $p(y_0)$ and $p(y_1)$.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\mathbf P=\begin{bmatrix}1-p&p\\p&1-p\end{bmatrix}', 'rows: inputs 0 and 1; columns: outputs 0 and 1'),
                   (r'p(y_0)=(1-p)\tfrac12+p\tfrac12=\R{\tfrac12}', 'total probability'),
                   (r'p(y_1)=p\tfrac12+(1-p)\tfrac12=\R{\tfrac12}', 'total probability; check: the two add to 1')], size=40, top=26))
    example('A binary symmetric channel with unequal inputs', 'Extra example', 'EXTRA EXAMPLE',
            ['A BSC has $p=0.1$. The transmitter sends 0 with probability $q=0.8$.'],
            [('a', 'Find $p(y_0)$ and $p(y_1)$.'), ('b', 'Given $Y=0$, how likely was $X=0$?'), ('c', 'Given $Y=1$, how likely was $X=0$?')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'p(y_0)=0.9(0.8)+0.1(0.2)=0.74', 'total probability'),
                   (r'p(y_1)=1-0.74=0.26', 'complement'),
                   (r'P(x_0|y_0)=\tfrac{0.9(0.8)}{0.74}=\R{0.973}', 'Bayes’ rule'),
                   (r'P(x_0|y_1)=\tfrac{0.1(0.8)}{0.26}=\R{0.308}', 'a received 1 still leaves a 31 % chance that 0 was sent')], size=40, top=22))
    example('The binary erasure channel', 'Extra example', 'EXTRA EXAMPLE',
            ['A bit either arrives correctly or is lost and marked as an erasure $e$, with probability $\\varepsilon=0.2$. Inputs are equally likely.',
             fig_bec(480, 270)],
            [('a', 'Write the channel matrix.'), ('b', 'Find the output distribution.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\mathbf P=\begin{bmatrix}0.8&0.2&0\\0&0.2&0.8\end{bmatrix}', 'columns: outputs 0, $e$, 1; each row adds to 1'),
                   (r'P(Y=0)=0.8(0.5)=0.4', 'only input 0 can give output 0'),
                   (r'P(Y=e)=0.2(0.5)+0.2(0.5)=0.2', 'either input can be erased'),
                   (r'P(Y=1)=0.4;\quad 0.4+0.2+0.4=1\ \checkmark', 'check')], size=40, top=22))
    summary('Discrete memoryless channels',
            [('Transition probability', r'p(y_k|x_j)=P(Y=y_k|X=x_j)'), ('Rows of $\\mathbf P$', r'\textstyle\sum_kp(y_k|x_j)=1'),
             ('Joint', r'p(x_j,y_k)=p(y_k|x_j)p(x_j)'), ('Output', r'\textstyle p(y_k)=\sum_jp(y_k|x_j)p(x_j)')],
            'the rows of the channel matrix add to 1; the columns need not (in the BSC they happen to).')

    # ---------------- Section 11 ----------------
    opener(11, 'Mutual Information', ['Conditional entropy', '$I(X;Y)$', 'Symmetry', 'Non-negativity', 'Joint entropy'])
    slide('Conditional entropy',
          lead('After we see the output $Y=y_k$, some uncertainty about the input remains:', 38) +
          M(r'H(X|Y=y_k)=\sum_{j=0}^{J-1}p(x_j|y_k)\log_2\frac1{p(x_j|y_k)}', 44, 'margin:18px 0') +
          ann('for outputs with $p(y_k)>0$; terms with $p(x_j|y_k)=0$ add nothing', 28, 'margin-top:-8px') +
          lead('This number depends on which $y_k$ arrives. Averaged over the random output, it gives the <span class="term">conditional entropy</span>:', 36, frag=True) +
          steps([(r'H(X|Y)=\sum_{k=0}^{K-1}H(X|Y=y_k)\,p(y_k)', 'average over y_k'),
                 (r'=\sum_{k}\sum_{j}p(x_j|y_k)p(y_k)\log_2\frac1{p(x_j|y_k)}=\R{\sum_k\sum_jp(x_j,y_k)\log_2\frac1{p(x_j|y_k)}}', '$p(x_j|y_k)\\,p(y_k)=p(x_j,y_k)$')], size=38, top=14),
          note='H(X|Y) is the uncertainty about the channel input that remains after the channel output has been observed.')
    slide('Mutual information',
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px">' +
          card('Seen from the input', M(r'I(X;Y)=H(X)-H(X|Y)', 44) + lead('uncertainty about the input that is removed by observing the output', 32, 'margin-top:12px')) +
          card('Seen from the output', M(r'I(Y;X)=H(Y)-H(Y|X)', 44) + lead('uncertainty about the output that is removed by knowing the input', 32, 'margin-top:12px')) + '</div>' +
          '<p class="lead" style="font-size:38px;margin-top:34px;color:#1C2A5E;font-weight:700">Two properties, derived next</p>' +
          li('Symmetry: $I(X;Y)=I(Y;X)$.', 38, True) + li('Non-negativity: $I(X;Y)\\ge0$. Observing the output never adds uncertainty about the input on average.', 38, True))
    slide('Mutual information as one double sum',
          steps([(r'H(X)=\sum_jp(x_j)\log_2\frac1{p(x_j)}\underbrace{\sum_kp(y_k|x_j)}_{=1}', 'insert a sum equal to 1 (rows of the channel matrix)'),
                 (r'=\sum_j\sum_kp(x_j,y_k)\log_2\frac1{p(x_j)}', '$p(y_k|x_j)\\,p(x_j)=p(x_j,y_k)$'),
                 (r'I(X;Y)=\sum_j\sum_kp(x_j,y_k)\Big[\log_2\frac1{p(x_j)}-\log_2\frac1{p(x_j|y_k)}\Big]', 'subtract $H(X|Y)$, found at the start of this section; only pairs with $p(x_j,y_k)>0$ appear, so every log is defined'),
                 (r'\R{I(X;Y)=\sum_j\sum_kp(x_j,y_k)\log_2\frac{p(x_j|y_k)}{p(x_j)}}\quad(\star)', 'difference of logs')], size=34, top=8),
          st='Derivation')
    slide('Mutual information is symmetric',
          steps([(r'I(Y;X)=\sum_j\sum_kp(x_j,y_k)\log_2\frac{p(y_k|x_j)}{p(y_k)}\quad(\star\star)', 'same steps with the roles of $X$ and $Y$ exchanged'),
                 (r'p(x_j,y_k)=p(x_j|y_k)p(y_k)=p(y_k|x_j)p(x_j)', 'two ways to write the joint probability (Bayes’ rule)'),
                 (r'\frac{p(x_j|y_k)}{p(x_j)}=\frac{p(y_k|x_j)}{p(y_k)}', 'divide by $p(x_j)\\,p(y_k)$; only pairs with $p(x_j,y_k)>0$ appear, so both are $>0$'),
                 (r'(\star)=(\star\star)\ \Rightarrow\ \R{I(X;Y)=I(Y;X)}', 'the two sums have the same terms')], size=40, top=24),
          st='Derivation')
    slide('Mutual information is never negative',
          lead('All sums run over the set $A$ of pairs with $p(x_j,y_k)>0$; the other pairs add nothing.', 32) +
          steps([(r'-I(X;Y)=\sum_j\sum_kp(x_j,y_k)\log_2\frac{p(x_j)p(y_k)}{p(x_j,y_k)}', 'flip the fraction in $(\\star)$; $p(x_j|y_k)=p(x_j,y_k)/p(y_k)$'),
                 (r'\le\frac1{\ln2}\sum_j\sum_kp(x_j,y_k)\Big(\frac{p(x_j)p(y_k)}{p(x_j,y_k)}-1\Big)', '$\\ln x\\le x-1$'),
                 (r'=\frac1{\ln2}\Big(\sum_{A}p(x_j)p(y_k)-1\Big)\le0', 'over all pairs the products add to 1, over $A$ to at most 1'),
                 (r'\R{I(X;Y)\ge0},\ \text{equality}\iff p(x_j,y_k)=p(x_j)p(y_k)', 'zero exactly when input and output are independent')], size=36, top=12),
          st='Derivation')
    slide('Joint entropy',
          '<div style="display:grid;grid-template-columns:1fr 760px;gap:30px;align-items:center"><div>' +
          lead('The <span class="term">joint entropy</span> is the average information in learning $X$ and $Y$ together:', 32) +
          M(r'H(X,Y)=\sum_j\sum_kp(x_j,y_k)\log_2\frac1{p(x_j,y_k)}', 38, 'margin-bottom:10px') +
          steps([(r'\log_2\tfrac1{p(x_j,y_k)}=\log_2\tfrac1{p(x_j)}+\log_2\tfrac1{p(y_k|x_j)}', '$p(x_j,y_k)=p(x_j)\\,p(y_k|x_j)$'),
                 (r'H(X,Y)=H(X)+H(Y|X)', 'average both sides over $p(x_j,y_k)$'),
                 (r'\R{H(X,Y)=H(X)+H(Y)-I(X;Y)}', '$H(Y|X)=H(Y)-I(Y;X)$ and symmetry')], size=34, top=14, first=0) + '</div>' +
          fig_venn() + '</div>',
          st='Derivation', note='The circles are areas that add: each identity of this section can be read off the picture.')
    example('Mutual information of a binary symmetric channel', 'Extra example', 'EXTRA EXAMPLE',
            ['A BSC with $p=0.1$ has equally likely inputs.'],
            [('a', 'Find $H(X)$ and $H(X|Y)$.'), ('b', 'Find $I(X;Y)$.'), ('c', 'Check with $H(Y)-H(Y|X)$.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'H(X)=1\ \text{bit}', 'equally likely inputs'),
                   (r'p(x_0|y_0)=\tfrac{0.9(0.5)}{0.5}=0.9', 'Bayes’ rule; likewise $p(x_1|y_1)=0.9$ by symmetry'), (r'H(X|Y)=H(0.1)=0.469', 'each output leaves posteriors 0.9 and 0.1'),
                   (r'I(X;Y)=1-0.469=\R{0.531\ \text{bits}}', 'definition'),
                   (r'H(Y)-H(Y|X)=1-H(0.1)=0.531\ \checkmark', '$p(y_0)=1/2$; each row of $\\mathbf P$ has entropy $H(0.1)$')], size=36, top=12))
    example('All the entropies of one channel', 'Extra example', 'EXTRA EXAMPLE',
            ['A BSC with $p=0.1$ is driven with $q=P(X=0)=0.8$. Give every answer in bits.'],
            [('a', 'Find $H(X)$, $H(Y)$ and $H(Y|X)$.'), ('b', 'Find $I(X;Y)$, $H(X|Y)$, $H(X,Y)$.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'H(X)=H(0.8)=0.722', 'binary entropy of the input'),
                   (r'H(Y)=H(0.74)=0.827', '$p(y_0)=0.74$ from section 10'),
                   (r'H(Y|X)=0.8H(0.1)+0.2H(0.1)=0.469', 'each input sees the same flip probability'),
                   (r'I(X;Y)=0.827-0.469=\R{0.358}', '$H(Y)-H(Y|X)$'), (r'H(X|Y)=0.722-0.358=\R{0.364}', '$H(X)-I(X;Y)$'),
                   (r'H(X,Y)=0.722+0.469=\R{1.191}', 'chain rule $H(X)+H(Y|X)$')], size=34, top=6))
    example('Two limit cases', 'Extra example · limit cases', 'EXTRA EXAMPLE',
            ['Check the definitions on two extreme channels with input entropy $H(X)$.'],
            [('a', 'A noiseless channel: $Y=X$.'), ('b', 'A useless channel: $Y$ independent of $X$ (a BSC with $p=0.5$).')], {'a', 'b'}, 'SOLUTION',
            steps([(r'Y=X\Rightarrow H(X|Y)=0', 'seeing $Y$ fixes $X$: no uncertainty remains'),
                   (r'I(X;Y)=H(X)-0=\R{H(X)}', 'all the input information gets through'),
                   (r'p(x_j|y_k)=p(x_j)\Rightarrow H(X|Y)=H(X)', 'independence: the output says nothing about the input'),
                   (r'I(X;Y)=\R{0}', 'the equality case of non-negativity')], size=40, top=22))
    summary('Mutual information',
            [('Conditional entropy', r'H(X|Y)=\textstyle\sum\sum p(x,y)\log_2\frac1{p(x|y)}'), ('Mutual information', r'I(X;Y)=H(X)-H(X|Y)'),
             ('Properties', r'I(X;Y)=I(Y;X)\ge0'), ('Joint entropy', r'H(X,Y)=H(X)+H(Y)-I(X;Y)')],
            '$I(X;Y)$ is the uncertainty about the input removed by observing the <b>output</b>, not by observing the input.')

    # ---------------- Section 12 ----------------
    opener(12, 'Channel Capacity', ['Maximum mutual information', 'Binary symmetric channel', 'Z-channel', 'Erasure channel'])
    slide('Channel capacity',
          lead('The channel fixes $p(y_k|x_j)$; the transmitter is free to choose $p(x_j)$. <span class="term">Channel capacity</span> is the largest mutual information it can obtain in one use of the channel:', 36) +
          result(r'C=\max_{\{p(x_j)\}}I(X;Y)\quad\text{bits/channel use}', 48, 'margin:24px 0;align-self:flex-start') +
          ann('subject to $p(x_j)\\ge0$ for all $j$ and $\\sum_jp(x_j)=1$', 30) +
          steps([(r'C=\max_{\{p(x_j)\}}\sum_j\sum_kp(y_k|x_j)p(x_j)\log_2\frac{p(y_k|x_j)}{\sum_ip(y_k|x_i)p(x_i)}', 'use $(\\star\\star)$ with $p(x_j,y_k)=p(y_k|x_j)\\,p(x_j)$ and $p(y_k)$ by total probability; terms with $p(x_j,y_k)=0$ are left out')], size=38, top=24),
          note='Capacity depends on the channel only: the maximisation removes the input distribution.')
    example('Capacity of the BSC: equal inputs', 'Example · part (a)', 'EXAMPLE',
            ['Find the mutual information of a BSC with crossover probability $p$.', fig_bsc(480, 240)],
            [('a', 'Equally likely inputs.'), ('b', 'Any input distribution $q$, $1-q$.')], {'a'}, 'SOLUTION (a)',
            steps([(r'p(y_0)=p(y_1)=0.5', 'equally likely inputs, as in section 10'),
                   (r'I=2\cdot0.5(1-p)\log_2\tfrac{1-p}{0.5}+2\cdot0.5\,p\log_2\tfrac{p}{0.5}', 'four terms of $(\\star\\star)$: two with $1-p$, two with $p$'),
                   (r'=(1-p)\big[1+\log_2(1-p)\big]+p\big[1+\log_2p\big]', '$\\log_2(a/0.5)=1+\\log_2a$'),
                   (r'=1+p\log_2p+(1-p)\log_2(1-p)=\R{1-H(p)}', 'collect terms; binary entropy function')], size=36, top=20))
    slide('Capacity of the BSC: the best input',
          '<div style="display:grid;grid-template-columns:1fr 770px;gap:30px;align-items:center"><div>' +
          steps([(r'I(X;Y)=H(Y)-H(Y|X)', 'symmetry of mutual information'),
                 (r'H(Y|X)=q\,H(p)+(1-q)\,H(p)=H(p)', 'each input flips with the same probability $p$'),
                 (r'H(Y)\le1,\ \text{equality at}\ q=\tfrac12', 'binary output; $p(y_0)=q(1-p)+(1-q)p$ equals 1/2 at $q=1/2$, and only there unless $p=1/2$'),
                 (r'\R{C=1-H(p)}\ \text{at}\ q=\tfrac12', 'only $H(Y)$ depends on $q$')], size=36, top=18, first=0) + '</div>' +
          fig_bsc_q() + '</div>',
          st='Example · part (b)', note='Equally likely inputs are the best choice for every p; at p = 0.5 every q gives I = 0, so every q is equally good.')
    slide('Capacity of the BSC against the crossover probability',
          '<div style="display:grid;grid-template-columns:740px 1fr;gap:50px;align-items:center">' + fig_bsc_cap() + '<div>' +
          M(r'C(p)=1-H(p)', 48, 'margin-bottom:26px') +
          li('$p=0.5$: $C=0$. The output is independent of the input: a useless channel.', 34, True) +
          li('$p=0$: $C=1$ bit per use. Each output bit gives the input bit.', 34, True) +
          li('$p=1$: $C=1$ as well. Every bit is flipped, and the receiver flips it back.', 34, True) +
          li('$p=0.1$: $C=0.531$ bit per use.', 34, True) + '</div></div>',
          note='Capacity is a function of the channel parameter p; for each p it is found by choosing q.')
    slide('The BSC over both parameters',
          '<div style="display:grid;grid-template-columns:760px 1fr;gap:40px;align-items:center">' + fig_bsc_p() + '<div>' +
          lead('$I(X;Y)$ depends on the input $q$ and on the channel $p$:', 34) +
          M(r'I(p,q)=H\big(q(1-p)+(1-q)p\big)-H(p)', 36, 'margin:14px 0 18px') +
          li('Against $q$ (fixed $p\\ne0.5$): a hill with its top at $q=\\tfrac12$. The top is the capacity.', 32, True) +
          li('Against $p$ (fixed $q$): a valley, zero at $p=0.5$, highest at $p=0$ and $p=1$.', 32, True) +
          li('The $q=0.5$ curve lies on or above the others for every $p$: it is $C(p)=1-H(p)$.', 32, True) + '</div></div>',
          note='The two families of curves are the two views of one surface I(p, q) over the unit square.')
    example('Capacity of the Z-channel', 'Example (1/3)', 'EXAMPLE',
            ['Input 0 always arrives as 0. Input 1 arrives as 1 or as 0, each with probability 0.5. Let $q=P(X=0)$.', fig_z(480, 240)],
            [('a', 'Find the output distribution.'), ('b', 'Find $I(X;Y)$ as a function of $q$.'), ('c', 'Find the capacity and the best $q$.')], {'a'}, 'SOLUTION (a)',
            steps([(r'P(Y=0)=1\cdot q+0.5(1-q)=0.5(1+q)', 'total probability'),
                   (r'P(Y=1)=0.5(1-q)', 'complement; only input 1 can give output 1'),
                   (r'H(Y|X)=q\cdot0+(1-q)\cdot1=1-q', 'input 0: no uncertainty; input 1: a fair coin, 1 bit')], size=40, top=26),
            note='q here is the probability of sending 0.')
    example('Capacity of the Z-channel', 'Example (2/3)', 'EXAMPLE',
            ['Input 0 always arrives as 0. Input 1 arrives as 1 or as 0, each with probability 0.5. Let $q=P(X=0)$.'],
            [('a', 'Find the output distribution.'), ('b', 'Find $I(X;Y)$ as a function of $q$.'), ('c', 'Find the capacity and the best $q$.')], {'b'}, 'SOLUTION (b)',
            steps([(r'H(Y)=-\tfrac{1+q}2\log_2\tfrac{1+q}2-\tfrac{1-q}2\log_2\tfrac{1-q}2', 'binary entropy of $P(Y=0)=(1+q)/2$'),
                   (r'=1-\tfrac{1+q}2\log_2(1+q)-\tfrac{1-q}2\log_2(1-q)', '$\\log_2(a/2)=\\log_2a-1$, and the weights add to 1'),
                   (r'I=H(Y)-H(Y|X)=H(Y)-(1-q)', 'symmetry of mutual information'),
                   (r'\R{I(q)=q-\tfrac{1+q}2\log_2(1+q)-\tfrac{1-q}2\log_2(1-q)}', 'subtract')], size=36, top=20))
    slide('Check: the Z-channel $I(q)$ from the double sum',
          lead('Put the four transition probabilities into $I=\\sum_j\\sum_kp(y_k|x_j)p(x_j)\\log_2\\frac{p(y_k|x_j)}{p(y_k)}$:', 34) +
          steps([(r'x_0\to y_0:\ q\log_2\tfrac{1}{0.5(1+q)}=q\log_2\tfrac{2}{1+q}', '$p(y_0|x_0)=1$, $P(Y=0)=0.5(1+q)$'),
                 (r'x_0\to y_1:\ 0', '$p(y_1|x_0)=0$: the term is left out'),
                 (r'x_1\to y_0:\ 0.5(1-q)\log_2\tfrac{0.5}{0.5(1+q)}=0.5(1-q)\log_2\tfrac1{1+q}', '$p(y_0|x_1)=0.5$'),
                 (r'x_1\to y_1:\ 0.5(1-q)\log_2\tfrac{0.5}{0.5(1-q)}=0.5(1-q)\log_2\tfrac1{1-q}', '$p(y_1|x_1)=0.5$, $P(Y=1)=0.5(1-q)$'),
                 (r'\R{I(q)=q-\tfrac{1+q}2\log_2(1+q)-\tfrac{1-q}2\log_2(1-q)}', 'add; $\\log_2(2/(1+q))=1-\\log_2(1+q)$; the same $I(q)$ as before')], size=32, top=10),
          st='Example · check of part (b)')
    example('Capacity of the Z-channel', 'Example (3/3)', 'EXAMPLE',
            ['Input 0 always arrives as 0. Input 1 arrives as 1 or as 0, each with probability 0.5. Let $q=P(X=0)$.'],
            [('a', 'Find the output distribution.'), ('b', 'Find $I(X;Y)$ as a function of $q$.'), ('c', 'Find the capacity and the best $q$.')], {'c'}, 'SOLUTION (c)',
            steps([(r'\tfrac{d}{dq}\big[\tfrac{1+q}2\log_2(1+q)\big]=\tfrac12\log_2(1+q)+\tfrac1{2\ln2}', 'product rule; $d/dq\\,\\log_2(1+q)=1/((1+q)\\ln 2)$'),
                   (r'\tfrac{d}{dq}\big[\tfrac{1-q}2\log_2(1-q)\big]=-\tfrac12\log_2(1-q)-\tfrac1{2\ln2}', 'the same rule for the second product'),
                   (r"I'(q)=1-\tfrac12\log_2(1+q)+\tfrac12\log_2(1-q)=0", 'subtract both from $dq/dq=1$; the $1/(2\\ln 2)$ terms cancel'),
                   (r'\log_2\tfrac{1-q}{1+q}=-2\Rightarrow\tfrac{1-q}{1+q}=\tfrac14\Rightarrow q^*=0.6', 'solve'),
                   (r'C=0.6-0.8\log_21.6-0.2\log_20.4=\R{0.3219}', 'evaluate $I$ at $q^*=0.6$; bits per channel use')], size=32, top=10))
    slide('The Z-channel prefers the reliable input',
          '<div style="display:grid;grid-template-columns:740px 1fr;gap:50px;align-items:center">' + fig_z_cap() + '<div>' +
          li('Capacity $C=0.3219$ bit per use at $P(X=0)=0.6$, $P(X=1)=0.4$.', 34, True) +
          li('Input 0 is never corrupted, so it is sent more often than input 1.', 34, True) +
          li("$I'(q)=1+\\tfrac12\\log_2\\tfrac{1-q}{1+q}$ falls steadily from 1 at $q=0$, so its single zero is the maximum.", 34, True) +
          li('Equally likely inputs give $I(0.5)=0.3113$: close to capacity, but below it.', 34, True) + '</div></div>')
    example('Capacity of the binary erasure channel', 'Extra example', 'EXTRA EXAMPLE',
            ['A bit is erased with probability $\\varepsilon$ and otherwise arrives correctly. Let $q=P(X=0)$.'],
            [('a', 'Find $H(X|Y)$.'), ('b', 'Find the capacity.'), ('c', 'Evaluate for $\\varepsilon=0.2$.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'y\in\{0,1\}\Rightarrow H(X|Y=y)=0', 'an unerased output (probability $1-\\varepsilon>0$) gives the input exactly'),
                   (r'y=e\Rightarrow p(x_0|e)=\tfrac{\varepsilon q}{\varepsilon}=q,\ \ H(X|Y=e)=H(X)', 'for $\\varepsilon>0$, Bayes’ rule: an erasure tells nothing new'),
                   (r'H(X|Y)=\varepsilon H(X)\Rightarrow I=(1-\varepsilon)H(X)', 'weight by $P(Y=e)=\\varepsilon$'),
                   (r'C=1-\varepsilon\ \text{at}\ q=\tfrac12;\quad \varepsilon=0.2:\ \R{C=0.8}\ \text{bits/use}', '$H(X)\\le1$ with equality at $q=1/2$; at $\\varepsilon=0$, $C=1$, and at $\\varepsilon=1$, $C=0$ for every $q$')], size=36, top=20))
    example('Capacity numbers for the BSC', 'Extra example', 'EXTRA EXAMPLE',
            ['Use $C=1-H(p)$.'],
            [('a', 'Find $C$ for $p=0.1$ and $p=0.9$.'), ('b', 'Find $C$ for $p=0.01$.'), ('c', 'Check the limit $p\\to0$.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'H(0.1)=H(0.9)=0.469\Rightarrow C=\R{0.531}', '$H(p)=H(1-p)$: both channels have the same capacity'),
                   (r'H(0.01)=0.0664+0.0144=0.0808', '$-0.01\\log_2 0.01-0.99\\log_2 0.99$'),
                   (r'C=1-0.0808=\R{0.919}', 'a 1 % error rate costs about 8 % of the capacity'),
                   (r'p\to0:\ H(p)\to0,\ C\to1', 'a noiseless binary channel carries one bit per use')], size=38, top=22))
    summary('Channel capacity',
            [('Definition', r'C=\max_{p(x)}I(X;Y)'), ('BSC', r'C=1-H(p),\ q=\tfrac12'),
             ('Z-channel, $1\\to0$ w.p. 0.5', r'C=0.3219\ \text{at}\ P(X=0)=0.6'), ('Erasure channel', r'C=1-\varepsilon')],
            'capacity is a maximum over the <b>input distribution</b> for a fixed channel; do not maximise over the channel parameter $p$.')

    # ---------------- Section 13 ----------------
    opener(13, 'Shannon’s Capacity Law', ['Capacity of a band-limited channel', 'Channel-coding theorem', 'Shannon limit', 'Bandwidth efficiency'])
    slide('Information capacity of a band-limited channel',
          lead('A continuous channel has bandwidth $B$ Hz, adds white Gaussian noise of two-sided power spectral density $N_0/2$, and the transmitter has average power $P$. Its capacity is', 36) +
          result(r'C=B\log_2\!\Big(1+\frac{P}{N_0B}\Big)\quad\text{bits/s}', 54, 'margin:26px 0;align-self:flex-start') +
          li('$N_0B$ is the noise power in the band, so $P/(N_0B)$ is the signal-to-noise ratio.', 36, True) +
          li('Power is energy per bit times bits per second: $P=E_bR_b$; at $R_b=C$, $P=E_bC$.', 36, True) +
          ann('This result is also called the Shannon–Hartley law.', 30, 'margin-top:14px'))
    slide('Where the capacity law comes from',
          steps([(r'2B\ \text{samples per second}', 'a signal of bandwidth $B$ is fixed by $2B$ samples per second (sampling theorem)'),
                 (r'\sigma^2=N_0B,\quad \text{received power}=P+N_0B', 'noise power in the band; signal and noise are independent, so powers add'),
                 (r'\#\text{levels}\approx\sqrt{\frac{P+N_0B}{N_0B}}', 'rough picture: amplitudes span about $\\sqrt{P+N_0B}$; noise blurs each level over about $\\sqrt{N_0B}$'),
                 (r'\log_2\sqrt{1+\tfrac{P}{N_0B}}=\tfrac12\log_2\Big(1+\tfrac{P}{N_0B}\Big)\ \text{bits/sample}', 'bits needed to name one distinguishable level'),
                 (r'C=2B\cdot\tfrac12\log_2\Big(1+\tfrac{P}{N_0B}\Big)=\R{B\log_2\Big(1+\tfrac{P}{N_0B}\Big)}', 'bits per sample times samples per second')], size=36, top=14),
          st='Derivation · a heuristic counting argument',
          note='Gaussian noise has no fixed amplitude range, so the level count is only a heuristic. The exact result: each sample carries at most ½ log2(1 + P/(N0 B)) bits of mutual information, and there are 2B samples per second; Shannon reached it by coding long blocks.')
    slide('The channel-coding theorem',
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px">' +
          card('$R_b<C$', lead('Codes exist whose error probability goes to zero as the block length grows: <b>arbitrarily small</b> error.', 34)) +
          card('$R_b>C$', lead('No scheme can make the error probability arbitrarily small.', 34)) + '</div>' +
          '<p class="lead" style="font-size:34px;margin-top:26px;color:#1C2A5E;font-weight:700">' + tx('Why the limit is $C$: counting over $n$ uses of a discrete memoryless channel') + '</p>' +
          steps([(r'\approx2^{nH(Y)}\ \text{typical output words}', 'input words drawn with a fixed distribution; long output words'),
                 (r'\approx2^{nH(Y|X)}\ \text{outputs per input word}', 'the noise spreads each typical input word over this many outputs'),
                 (r'\#\text{input words}\lesssim2^{n[H(Y)-H(Y|X)]}=2^{nI(X;Y)}\le2^{nC}', 'heuristic count for large $n$: the receiver can separate words only if their output sets barely overlap; $C$ in bits per channel use')], size=34, top=14),
          note='For the band-limited channel there are 2B channel uses per second, which turns bits per use into the bits per second of the capacity law.')
    slide('Capacity in terms of $E_b/N_0$',
          lead('Let $\\rho=R_b/B$, the <span class="term">bandwidth efficiency</span> in bits/s/Hz. At the limit $R_b=C$, so $\\rho=C/B$.', 38) +
          steps([(r'\frac CB=\log_2\Big(1+\frac{E_bC}{N_0B}\Big)', 'divide the capacity law by $B$ and use $P=E_bC$'),
                 (r'2^{\rho}=1+\frac{E_b}{N_0}\rho', 'take 2 to the power of both sides'),
                 (r'\R{\frac{E_b}{N_0}=\frac{2^{\rho}-1}{\rho}}', 'solve for E_b/N_0')], size=44, top=28) +
          ann('Every bandwidth efficiency $\\rho$ needs at least this $E_b/N_0$; this is the boundary curve $R_b=C$.', 32, 'margin-top:26px'),
          st='Derivation')
    slide('The Shannon limit',
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:50px"><div>' +
          '<p class="lead" style="font-size:34px;color:#1C2A5E;font-weight:700">' + tx('Smallest $E_b/N_0$ $(B\\to\\infty,\\ \\rho\\to0)$') + '</p>' +
          steps([(r'\lim_{\rho\to0}\frac{2^\rho-1}{\rho}=\lim_{\rho\to0}\frac{2^\rho\ln2}{1}', "$0/0$ form: L'Hôpital's rule; $d/d\\rho\\,2^\\rho=2^\\rho\\ln 2$"),
                 (r'=\ln2\approx0.693', 'set $\\rho=0$; since $2^\\rho\\ge1+\\rho\\ln 2$, $(2^\\rho-1)/\\rho\\ge\\ln 2$: this is the minimum'),
                 (r'10\log_{10}(\ln2)\approx\R{-1.59\ \text{dB}}', 'below this no reliable transmission is possible')], size=36, top=16, first=10) +
          '</div><div><p class="lead" style="font-size:34px;color:#1C2A5E;font-weight:700">' + tx('Largest $C$ for a given $P$') + '</p>' +
          steps([(r'x=\frac P{N_0B}\to0\ \text{as}\ B\to\infty', 'the SNR in a very wide band goes to zero'),
                 (r'\ln(1+x)\approx x\Rightarrow C\approx B\frac{x}{\ln2}', 'first term of the series; $\\log_2=\\ln/\\ln 2$'),
                 (r'C_\infty=\frac P{N_0}\log_2e', '$B$ cancels; $\\ln(1+x)\\le x$, so $C<C_\\infty$ for every $B$: more bandwidth helps less and less')], size=36, top=16, first=10, start=4) + '</div></div>',
          st='Derivation')
    slide('The bandwidth-efficiency diagram',
          '<div style="display:grid;grid-template-columns:1000px 1fr;gap:30px;align-items:center">' + fig_bwe() + '<div>' +
          li('Navy curve: $R_b=C$. Points to its left cannot reach an arbitrarily small error probability.', 30, True) +
          li('Each marker is the $E_b/N_0$ that a modulation needs for symbol error probability $10^{-5}$, with no coding.', 30, True) +
          li('PSK and QAM: $\\rho=\\log_2M$ (ideal Nyquist bandwidth) rises with $M$; they need more $E_b/N_0$.', 30, True) +
          li('FSK: $\\rho=2\\log_2M/M$ (orthogonal tones) is 1 for $M=2,4$, then falls; it needs less $E_b/N_0$.', 30, True) +
          li('ASK: same $\\rho$ as PSK, but more $E_b/N_0$ for $M\\ge4$.', 30, True) + '</div></div>',
          note='Points are computed from the Chapter 9 error-probability expressions; M-FSK is coherent orthogonal signalling.')
    slide('Two ways to approach capacity',
          '<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px">' +
          card('Bandwidth-limited ($\\rho>1$)', lead('Bandwidth is scarce. Raise $E_b/N_0$ and use large $M$-QAM or $M$-PSK: more bits per hertz.', 34), 'card f') +
          card('Power-limited ($\\rho<1$)', lead('Power is scarce. Spend bandwidth: $M$-FSK or strong coding, at low $E_b/N_0$.', 34), 'card f') + '</div>' +
          lead('Moving along the capacity curve trades one resource for the other: more SNR and less bandwidth, or more bandwidth and less SNR.', 36, 'margin-top:30px', True) +
          tbox('Distance to the bound', 'The horizontal gap between a marker and the curve, at the same $\\rho$, is the gap to the Shannon bound. A given code saves its <b>coding gain</b>: uncoded minus coded $E_b/N_0$ at the same error probability and the same net $\\rho$.', style='margin-top:28px'))
    example('Capacity of a telephone channel', 'Extra example', 'EXTRA EXAMPLE',
            ['A telephone line passes $B=3.1$ kHz and has a signal-to-noise ratio of 30 dB.'],
            [('a', 'Convert the SNR.'), ('b', 'Find the capacity.'), ('c', 'Find the bandwidth efficiency.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'10^{30/10}=1000', 'dB to a ratio'),
                   (r'C=3100\log_2(1+1000)', 'capacity law'),
                   (r'=3100\times9.967=\R{30.9\ \text{kb/s}}', '$\\log_2 1001=9.967$'),
                   (r'\rho=C/B=9.97\ \text{bits/s/Hz}', 'deep in the bandwidth-limited region')], size=40, top=22))
    example('How far is 16-QAM from capacity?', 'Extra example', 'EXTRA EXAMPLE',
            ['Use $E_b/N_0=(2^\\rho-1)/\\rho$.'],
            [('a', 'Find the minimum $E_b/N_0$ for $\\rho=1,2,4$.'), ('b', 'Uncoded 16-QAM needs 14.0 dB for symbol error probability $10^{-5}$. Find the gap.')], {'a', 'b'}, 'SOLUTION',
            steps([(r'\rho=1:\ \tfrac{1}{1}=1\to\R{0\ \text{dB}}', 'one bit per second per hertz'),
                   (r'\rho=2:\ \tfrac32=1.5\to\R{1.76\ \text{dB}}', '$10\\log_{10}1.5=1.76\\ \\mathrm{dB}$'),
                   (r'\rho=4:\ \tfrac{15}4=3.75\to\R{5.74\ \text{dB}}', '16-QAM carries 4 bits per symbol; with bandwidth $B=R_s$, $\\rho=4$'),
                   (r'14.0-5.74\approx\R{8.3\ \text{dB}}', 'distance to the Shannon bound: room for channel coding at the same $\\rho$')], size=40, top=22))
    example('More bandwidth, limited gain', 'Extra example · limit case', 'EXTRA EXAMPLE',
            ['A link has $P/N_0=10^4$ Hz.'],
            [('a', 'Find $C$ for $B=10$ kHz.'), ('b', 'Find $C_\\infty$.'), ('c', 'Check the Shannon limit at $C_\\infty$.')], {'a', 'b', 'c'}, 'SOLUTION',
            steps([(r'C=10^4\log_2\big(1+\tfrac{10^4}{10^4}\big)=\R{10\ \text{kb/s}}', '$\\mathrm{SNR}=1$ in this band'),
                   (r'C_\infty=10^4\log_2e=\R{14.4\ \text{kb/s}}', 'infinite bandwidth adds only 44 %'),
                   (r'\tfrac{E_b}{N_0}=\tfrac{P/N_0}{C_\infty}=\tfrac{10^4}{14427}=0.693', '$P=E_bC$'),
                   (r'\approx\ln2,\ \text{i.e.}\ -1.59\ \text{dB}\ \checkmark', 'the Shannon limit')], size=40, top=22))
    summary('Shannon’s capacity law',
            [('Capacity law', r'C=B\log_2\big(1+\tfrac{P}{N_0B}\big)'), ('Coding theorem', r'R_b<C\Rightarrow P_e\to0\ \text{possible}'),
             ('Boundary', r'\tfrac{E_b}{N_0}=\tfrac{2^\rho-1}{\rho}'), ('Shannon limit', r'\tfrac{E_b}{N_0}\ge\ln2\approx0.693\ (-1.59\ \text{dB})')],
            'more bandwidth does not raise capacity without bound: $C\\to(P/N_0)\\log_2e$ as $B\\to\\infty$.')
