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

Kinds: C cover, T contents, O section opener, D teaching or derivation, E source example, X extra example, S summary. The list matches the built deck.

1. C · cover
2. T · What this chapter covers
3. O · 1 Why Signal Space
4. D · Two waveforms for one bit
5. D · Two matched filters
6. D · Baseband and bandpass signals
7. D · Quadrature and complex-envelope forms
8. X · One bandpass signal in three forms
9. X · The quadrant of the phase
10. S · Summary
11. O · 2 Vectors and Orthonormal Bases
12. D · Vectors in an N-dimensional space
13. D · Orthonormal basis vectors
14. D · Orthonormal functions
15. D · Projection of a signal onto the basis
16. D · Key property: inner products carry over
17. D · Energy is the squared length
18. D · Basis functions for a signal set
19. D · Synthesizer and analyzer
20. E · Example 1 · four rectangular waveforms
21. E · Example 1 · basis by inspection
22. X · Inner product and energy two ways
23. X · A signal outside the span
24. S · Summary
25. O · 3 Constellation, Energy and Distance
26. D · Constellation diagram
27. D · Energy and squared Euclidean distance
28. E · Example 2 · four carrier waveforms
29. E · Example 2 · the basis is orthogonal
30. E · Example 2 · unit energy and constellation
31. D · Same geometry, different waveforms
32. X · Distances in QPSK
33. X · Average energy of an unequal-energy set
34. S · Summary
35. O · 4 Gram–Schmidt Procedure
36. D · Aim and idea
37. D · Steps 1 and 2
38. D · Why the residual is orthogonal
39. D · Step k and the stopping rule
40. E · Example 3 · three rectangular pulses
41. E · Example 3 · steps 1 and 2
42. E · Example 3 · step 3 and constellation
43. E · Home exercise · eight carrier phases
44. E · 8-PSK · step 1
45. E · 8-PSK · step 2
46. E · 8-PSK · step 3 and constellation
47. D · The basis is not unique
48. X · Example 3 in reverse order
49. X · Example 3 in reverse order
50. X · A pulse and a ramp
51. S · Summary
52. O · 5 Optimum Receiver in AWGN
53. D · System model
54. D · Correlator outputs
55. D · Mean and correlation of the noise coordinates
56. D · The noise outside the signal space
57. D · The vector channel
58. D · Uncorrelated jointly Gaussian coordinates are independent
59. D · Joint PDF of the noise vector
60. X · Noise vector probabilities
61. X · Correlating with an unnormalized waveform
62. S · Summary
63. O · 6 MAP, ML and Minimum-Distance Rules
64. D · Aim and the posterior probability
65. D · MAP rule
66. D · ML rule and the likelihood function
67. D · Log-likelihood and distance
68. D · MAP rule in distance form
69. D · Minimum distance in pictures
70. X · MAP and ML disagree
71. X · Minimum-distance decision in two dimensions
72. S · Summary
73. O · 7 Receiver Structures
74. D · Expanding the distance
75. D · Correlation metric and bias
76. D · Method I · demodulator, then detector
77. D · Method II · integrated demodulator and detector
78. D · Matched-filter form of the receivers
79. E · Example 4 · MAP receiver for Example 1
80. E · Example 4 · the two receivers
81. E · Example 4 · receiver diagrams
82. E · Example 5 · two ramp pulses
83. E · Example 5 · energies and the ML receiver
84. E · Example 5 · the test statistic
85. E · Example 5 · noise variance
86. E · Example 5 · error probability
87. X · Example 5 with numbers
88. X · Unequal energies change the bias
89. S · Summary
90. O · 8 Decision Regions
91. D · Decision regions
92. D · Binary transmission: the threshold
93. D · Equal priors: perpendicular bisectors
94. D · Regions of four-point sets
95. E · Binary decisions with numbers
96. E · Binary decisions with unequal priors
97. X · Three levels, unequal priors
98. S · Summary
99. O · 9 Error Probability from Decision Regions
100. D · Correct decisions and errors
101. D · Binary case: correct decisions
102. D · Binary case: error probability
103. D · What the error probability depends on
104. D · General expression for the error probability
105. E · Three messages
106. E · Three messages · basis and regions
107. E · Three messages · error probability of s₁
108. E · Three messages · the most vulnerable message
109. X · MAP threshold against the midpoint
110. X · Energy needed for a target error rate
111. S · Summary
112. O · 10 Union Bound
113. D · Error events and the union inequality
114. D · Pairwise error probability
115. D · Union bound
116. D · Intelligent union bound and nearest neighbours
117. E · Example 6 · four points on a square
118. E · Example 6 · general union bound
119. E · Example 6 · tighter bounds
120. X · Union bound for 8-PSK
121. X · Union bound against the exact value
122. S · Summary
123. S · Summary (chapter)
