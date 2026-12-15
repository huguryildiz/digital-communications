# Chapter 9A · slide plan

Deck title: `EE 413 · Ch. 9A · Signal Space and Optimum Receivers`. The slides are written by `make.py` in this folder, which writes `part01.body.html` … `part04.body.html`. Edit `make.py`, then run it.

## Notation

Deck 9B uses the same symbols.

| Symbol | Meaning |
| --- | --- |
| $s_i(t)$, $i=1,\dots,M$ | the $M$ transmitted waveforms on $0\le t\le T$; binary sets use $s_0, s_1$ as in the slides |
| $\psi_k(t)$, $k=1,\dots,N$ | orthonormal basis functions; $N\le M$ is the dimension (the slides' letter; the handwritten notes write $\varphi$) |
| $s_{ik}=\int_0^T s_i(t)\psi_k(t)\,dt$ | coordinate $k$ of signal $i$ |
| $\bar s_i=(s_{i1},\dots,s_{iN})$ | signal vector (overbar, as in both sources); likewise $\bar r$, $\bar n$, $\bar x$ |
| $\bar x\cdot\bar y$, $\lVert\bar x\rVert$ | inner product and norm |
| $E_i=\lVert\bar s_i\rVert^2$ | energy of $s_i(t)$; $E_s$ average symbol energy, $E_b$ energy per bit |
| $d_{ij}=\lVert\bar s_i-\bar s_j\rVert$ | Euclidean distance; $d_{\min}$ the smallest one |
| $n(t)$, $S_n(f)=N_0/2$ | white Gaussian noise, two-sided PSD |
| $n_k$, $\bar n$, $n_0(t)$ | noise coordinates, noise vector, part of the noise outside the signal space |
| $r(t)=s_i(t)+n(t)$, $r_k=s_{ik}+n_k$ | received signal and its coordinates; $\bar r=\bar s_i+\bar n$ |
| $n_k\sim\mathcal N(0,N_0/2)$ | each noise coordinate; $\sigma^2=N_0/2$ |
| $P(s_i)$, $P(s_i\mid\bar r)$, $f_{\bar r}(\bar r\mid s_i)$ | prior, posterior, likelihood |
| $\hat s$, $R_i$ | decision and decision region of $s_i$ |
| $\bar r\cdot\bar s_i$, $a_i=\tfrac{N_0}{2}\ln P(s_i)-\tfrac{E_i}{2}$ | correlation metric and its bias term |
| $\mu$, $\lambda^*$ | binary case: distance from the threshold to $s_1$, and the threshold position |
| $Q(x)=\tfrac{1}{\sqrt{2\pi}}\int_x^\infty e^{-t^2/2}\,dt$ | Gaussian tail; $P(\text{error})$ is never written with erfc |
| $P(s_k\to s_j)=Q\!\big(d_{kj}/\sqrt{2N_0}\big)$ | pairwise error probability |
| $N_{\mathrm{ML}}(k)$, $N_{d_{\min}}(k)$, $\bar N_{d_{\min}}$ | neighbours that bound $R_k$; number of neighbours at $d_{\min}$; its average |

The 8-PSK exercise and the binary examples keep the index $0$ where the slides start there ($s_0,\dots,s_7$); their basis is $\psi_1,\psi_2$.

## Slides

Kinds: C cover, T contents, O section opener, D teaching or derivation, E source example, S summary. The list matches the built deck.

1. C · cover
2. T · What this chapter covers
3. O · 1 Why Signal Space
4. D · Two waveforms for one bit
5. D · Two matched filters
6. D · Baseband and bandpass signals
7. D · Quadrature and complex-envelope forms
8. S · Summary
9. O · 2 Vectors and Orthonormal Bases
10. D · Vectors in an N-dimensional space
11. D · Orthonormal basis vectors
12. D · Orthonormal functions
13. D · Projection of a signal onto the basis
14. D · Key property: inner products carry over
15. D · Energy is the squared length
16. D · Basis functions for a signal set
17. D · Synthesizer and analyzer
18. E · Example 1 · four rectangular waveforms
19. E · Example 1 · basis by inspection
20. S · Summary
21. O · 3 Constellation, Energy and Distance
22. D · Constellation diagram
23. D · Energy and squared Euclidean distance
24. E · Example 2 · four carrier waveforms
25. E · Example 2 · the basis is orthogonal
26. E · Example 2 · unit energy and constellation
27. D · Same geometry, different waveforms
28. S · Summary
29. O · 4 Gram–Schmidt Procedure
30. D · Aim and idea
31. D · Steps 1 and 2
32. D · Why the residual is orthogonal
33. D · Step k and the stopping rule
34. E · Example 3 · three rectangular pulses
35. E · Example 3 · steps 1 and 2
36. E · Example 3 · step 3 and constellation
37. E · Home exercise · eight carrier phases
38. E · 8-PSK · step 1
39. E · 8-PSK · step 2
40. E · 8-PSK · step 3 and constellation
41. D · The basis is not unique
42. S · Summary
43. O · 5 Optimum Receiver in AWGN
44. D · System model
45. D · Correlator outputs
46. D · Mean and correlation of the noise coordinates
47. D · The noise outside the signal space
48. D · The vector channel
49. D · Uncorrelated jointly Gaussian coordinates are independent
50. D · Joint PDF of the noise vector
51. S · Summary
52. O · 6 MAP, ML and Minimum-Distance Rules
53. D · Aim and the posterior probability
54. D · MAP rule
55. D · ML rule and the likelihood function
56. D · Log-likelihood and distance
57. D · MAP rule in distance form
58. D · Minimum distance in pictures
59. S · Summary
60. O · 7 Receiver Structures
61. D · Expanding the distance
62. D · Correlation metric and bias
63. D · Method I · demodulator, then detector
64. D · Method II · integrated demodulator and detector
65. D · Matched-filter form of the receivers
66. E · Example 4 · MAP receiver for Example 1
67. E · Example 4 · the two receivers
68. E · Example 4 · receiver diagrams
69. E · Example 5 · two ramp pulses
70. E · Example 5 · energies and the ML receiver
71. E · Example 5 · the test statistic
72. E · Example 5 · noise variance
73. E · Example 5 · error probability
74. S · Summary
75. O · 8 Decision Regions
76. D · Decision regions
77. D · Binary transmission: the threshold
78. D · Equal priors: perpendicular bisectors
79. D · Regions of four-point sets
80. E · Binary decisions with numbers
81. E · Binary decisions with unequal priors
82. S · Summary
83. O · 9 Error Probability from Decision Regions
84. D · Correct decisions and errors
85. D · Binary case: correct decisions
86. D · Binary case: error probability
87. D · What the error probability depends on
88. D · General expression for the error probability
89. E · Three messages
90. E · Three messages · basis and regions
91. E · Three messages · error probability of s₁
92. E · Three messages · the most vulnerable message
93. S · Summary
94. O · 10 Union Bound
95. D · Error events and the union inequality
96. D · Pairwise error probability
97. D · Union bound
98. D · Intelligent union bound and nearest neighbours
99. E · Example 6 · four points on a square
100. E · Example 6 · general union bound
101. E · Example 6 · tighter bounds
102. S · Summary
103. S · Summary (chapter)
