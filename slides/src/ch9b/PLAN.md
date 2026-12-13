# Chapter 9B · Digital Modulation Methods · slide plan

Deck title `EE 413 · Ch. 9B · Digital Modulation Methods`. Sources: slide file pages S65–101, note pages N51–66.
Kinds: cover, toc, opener (section opener), recall, concept, figure, derivation (numbered steps), example (problem panel + solution), summary.

Notation: basis functions ψ (as on the slides), signal vectors **s**ᵢ, index i = 1..M, noise PSD N₀/2, Q(x) the Gaussian tail,
d_min, average neighbour count N̄ (written \bar N_{d_{\min}}), E_b, E_s, E_{s,av}, E_{b,av}.

## Part 01 · opening and recall
1. cover — EE 413 · Ch. 9B · Digital Modulation Methods.
2. toc — the seven sections.
3. recall — from 9A: signal vector, ML = minimum distance, noise per coordinate N₀/2, Q(x) definition.
4. recall — from 9A: binary error probability Q(d/√(2N₀)), nearest-neighbour approximation N̄ Q(d_min/√(2N₀)), union bound (M−1)Q(…).
5. opener — Section 1 · Binary modulation.
6. figure — Keying a carrier: one bit stream, amplitude, frequency and phase keyed (S65, N51); ASK/FSK/PSK as special cases of AM/FM/PM.

## Part 02 · BPSK (S66–67, N51–52)
7. concept — BPSK signals s₁, s₀, phase shift π gives a sign change; f_cT_b integer; E_b.
8. figure — BPSK waveform for bits 1 0 1 0.
9. concept — one basis function, vectors ±√E_b, constellation and decision line at 0.
10. derivation — P(e|s₀) and P(e|s₁) from the Gaussian tail (N52), result Q(√(2E_b/N₀)), check with d²/(2N₀).
11. figure — the two conditional densities of r with the threshold and the two error tails.
12. figure — BPSK transmitter (polar NRZ × carrier) and correlator receiver; coherent detection, phase offset θ.
13. example — Extra: BPSK link with amplitude 1 mV, R_b = 1 Mb/s, N₀ = 5·10⁻¹⁴ W/Hz: E_b, E_b/N₀, P_e.
14. example — Extra: E_b/N₀ needed for P_e = 10⁻⁶ (inverse Q), in dB.

## Part 03 · BFSK (S68–69, N52–54)
15. concept — BFSK signals at f₀ and f₁, energy E_b, waveform.
16. derivation — orthogonality of the two tones: product-to-sum, two integrals, spacing 1/T_b (the "show it" of N52).
17. concept — two basis functions, vectors on two axes, d = √(2E_b), decision regions r₁ > r₀.
18. derivation — P(e|s₀): x = n₁ − n₀, mean 0, variance N₀, result Q(√(E_b/N₀)); P(e|s₁) by symmetry; P_e.
19. figure — BFSK transmitter (two tones switched by the bit) and two-correlator receiver.
20. example — Extra: is a tone spacing of 1/(2T_b) enough? and 1/(4T_b)? (orthogonality check).
21. example — Extra: BFSK against BPSK at E_b/N₀ = 10 dB, and the 3 dB rule.

## Part 04 · BASK and comparison (S70–72, N54–55)
22. concept — BASK signals, peak energy E, average E_b = E/2, waveform.
23. concept — one basis function, points 0 and √(2E_b), threshold at the midpoint.
24. derivation — P(e|s₀), P(e|s₁), result Q(√(E_b/N₀)).
25. figure — comparison table d and P_e, and the three curves (BASK and BFSK coincide, 3 dB gap).
26. concept — one rule for all binary schemes: P_e = Q(d/√(2N₀)); coherent vs non-coherent detection (N55).
27. example — Extra: BASK at a fixed peak energy against BPSK (limit case of the general rule).
28. summary — binary modulation.

## Part 05 · M-ary and M-PSK (S73–78, N55–58)
29. opener — Section 2 · M-ary transmission.
30. concept — symbols, M = 2ⁿ, T_s = nT_b, symbol rate R_s, bit rate R_b = R_s log₂M.
31. example — Extra: 16-ary scheme at 12 Mb/s: R_s, T_s, T_b.
32. opener — Section 3 · M-PSK.
33. concept — M-PSK signal set, phases 2π(i−1)/M, E_s, f_cT_s integer.
34. derivation — expand the cosine, two basis functions, signal vector (S75, N56).
35. figure — constellations BPSK, QPSK, 8-PSK, 16-PSK with decision lines and Gray labels.
36. derivation — distance between neighbours by the cosine law and the half-angle identity: d_min = 2√E_s sin(π/M).
37. derivation — nearest-neighbour approximation: N̄ = 2, P_e ≈ 2Q(√(2E_s/N₀) sin(π/M)), SNR/bit form.
38. figure — P_e vs E_b/N₀ for M = 2, 4, 8, 16; what doubling M costs.
39. example — QPSK: union bound, intelligent union bound, nearest-neighbour approximation (N57–58).
40. example — Extra: 8-PSK at E_b/N₀ = 12 dB.
41. example — Extra: the formula at M = 2 and M = 4 (limit cases), factor 2 at M = 2.
42. summary — M-PSK.

## Part 06 · M-FSK (S79–81, N58–59)
43. opener — Section 4 · M-FSK.
44. concept — signal set, f_c = n/(2T_s), tone spacing 1/(2T_s), M basis functions, vectors.
45. derivation — orthogonality of any two tones.
46. figure — 3-FSK constellation in three dimensions, all distances √(2E_s).
47. derivation — N̄ = M−1, P_e ≈ (M−1)Q(√(E_s/N₀)), equal to the union bound; SNR/bit form; 3-FSK case.
48. figure — P_e vs E_b/N₀ for M = 2, 4, 8, 16; bandwidth M/(2T_s).
49. example — Extra: 4-FSK at E_b/N₀ = 8 dB, and M = 2 against BFSK.
50. summary — M-FSK.

## Part 07 · M-ASK (S82–88, N59–61)
51. opener — Section 5 · M-ASK.
52. concept — signal set, amplitudes (2i−1−M)A, one basis function, 4-ASK waveform.
53. figure — 2-, 4- and 8-ASK constellations with Gray labels and decision lines.
54. derivation — average energy (1/2): the three sums.
55. derivation — average energy (2/2): algebra to A²(M²−1)/3.
56. derivation — d_min = 2A, d²_min in terms of E_{s,av}.
57. derivation — outer and inner points, P_e = 2(M−1)/M Q(…), SNR/bit form.
58. example — 4-ASK (1/2): conditional error probabilities point by point (N60).
59. example — 4-ASK (2/2): average, nearest-neighbour approximation, formula (S88, N60).
60. figure — P_e vs E_b/N₀ for M = 2, 4, 8, 16; cost of doubling M.
61. example — Extra: 8-ASK at 15 dB and the M = 2 limit (antipodal = BPSK).
62. summary — M-ASK.

## Part 08 · M-QAM (S89–96, N61–64)
63. opener — Section 6 · M-QAM.
64. concept — signal set, E₀, integer pairs (a_i, b_j), compact form, 4- and 16-QAM lists.
65. figure — 4-, 16-, 64-QAM constellations, Gray labels for 16-QAM, decision lines.
66. derivation — average energy by counting coordinates (S91, N62).
67. derivation — the sum of odd squares (S92, N63).
68. example — E_{s,av} of 4-QAM and 16-QAM point by point (N63).
69. figure — corner, edge and interior points and their neighbour counts (S93).
70. derivation — P_e by counting neighbours, algebra to 4(√M−1)/√M Q(√(2E₀/N₀)) (S94).
71. derivation — replace E₀ by E_{s,av}; SNR/bit form; M = 4 equals QPSK.
72. derivation — second route: two independent √M-ary PAM decisions, P_c = (1−P')², binomial approximation (N63–64).
73. example — 16-QAM: N̄ = 3, d_min, E_{s,av}, P_e two ways (S96, N64).
74. figure — P_e vs E_b/N₀ for M = 4, 16, 64.
75. example — Extra: 16-QAM at 10 dB: exact 1−(1−P')² against 2P'.
76. summary — M-QAM.

## Part 09 · comparison, bit errors, simulations (S97–101, N64–66)
77. opener — Section 7 · Comparing the methods.
78. concept — table of the four symbol error formulas, per symbol and per bit (S97).
79. figure — three panels M = 4, 16, 64, and the E_b/N₀ needed for P_e = 10⁻⁵ (S98).
80. concept — bandwidth efficiency: B, R_b, ρ for PSK/QAM, FSK and PAM (N65).
81. figure — trade-off: ρ against required E_b/N₀ for every scheme (N65 sketch, computed).
82. concept — symbol errors and bit errors, the exact P_b sum (S99, N65).
83. concept — Gray coding and P_b ≈ P_e/log₂M; for orthogonal FSK P_b = (M/2)/(M−1) P_e.
84. example — Extra: QPSK with Gray labels has the BPSK bit error rate; 16-QAM bit error rate.
85. figure — simulated M-PSK constellations, 3 × 3 (S100, N66).
86. figure — simulated M-QAM constellations, 3 × 3 (S101, N66).
87. summary — the chapter in one table.

## Coverage map (source item → slide)
- S65, N51 keying, AM/FM/PM → 6. S66–67, N51–52 BPSK → 7–12. N52 BPSK Tx/Rx, coherent → 12.
- S68–69, N52–54 BFSK incl. orthogonality "show it", Tx/Rx → 15–19. S70–71, N54–55 BASK → 22–24.
- S72, N55 comparison and general rule → 25–26. N55 coherent/non-coherent summary → 26, 28.
- S73, N55–56 M-ary → 30. S74–76, N56 M-PSK → 33–35. S77–78, N57 distance and P_e → 36–38.
- N57–58 QPSK three bounds (also in 9A) → 39. S79–81, N58–59 M-FSK, 3-FSK → 44–48.
- S82–87, N59–61 M-ASK → 52–60. S88, N60 4-ASK example → 58–59.
- S89–95, N61–64 M-QAM, both derivations, energy examples → 64–74. S96, N64 16-QAM example → 73.
- S97–98, N64–65 comparison → 78–79. N65 bandwidth efficiency, PAM, trade-off → 80–81.
- S99, N65 SER and BER → 82–83. S100–101, N66 simulations → 85–86.
