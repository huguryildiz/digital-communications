# EE 413 slides · chapter map

This file says which source pages belong to each chapter. A chapter session reads it before it writes slides.

- **Slide pages** (`S`) are PDF page numbers in `source/slides/EE413-CHn.pdf`.
- **Note pages** (`N`) are PDF page numbers in the handwritten lecture notes (80 pages; page 1 is the cover).
- **Weeks** come from the lecture labels in the notes, written `W4L1` for week 4, lecture 1. A label can sit in the middle of a page, so neighbouring lectures share pages.
- Chapter titles follow the slide PDFs. The sources head the course "Communication Systems II"; the decks use "EE 413 · Digital Communications".

The slide PDF sets the section order. Where a topic is only in the notes, the notes set its place.

## Overview

| Ch. | Title | Slide pages | Note pages | Weeks |
| --- | --- | --- | --- | --- |
| 7 | The Transition from Analog to Digital | 1–37 (38 blank) | 2–12 | W1L1 – W3L2 |
| 8 | Baseband Transmission of Digital Signals | 1–48 (49 blank) | 13–27 | W4L1 – W6L2 |
| 9A | Bandpass Transmission: Signal Space and Optimum Receivers | 1–64 | 28–51 | W7L1 – W10L1 |
| 9B | Bandpass Transmission: Digital Modulation Methods | 65–101 (102 blank) | 51–66 | W10L1 – W10L2 |
| 10 | An Introduction to Information Theory | 1–22 (23 blank) | 67–80 | W11L1 – W14L2 |

The lab labels (W4L2, W8L2, W11L2, W14L2) and the probability review quiz (W3L2) carry no lecture content.

Chapter 9 is split into two decks, 9A and 9B, because of its size. Chapter 10 has a second half (note pages 74–80) that has no slide pages.

## Chapter 7 · The Transition from Analog to Digital

| Section | S | N | Week |
| --- | --- | --- | --- |
| Why digital; analog-to-digital conversion | 2–3 | 2 | W1L1 |
| Sampling theorem, aliasing, reconstruction, sinc interpolation | 4–12 | 2–4 | W1L1 |
| Quantization: uniform, midrise and midtread, Lloyd–Max conditions | 15–17 | 5 | W1L2 |
| Quantization noise and SQNR | 18–22 | 6–7 | W1L2 – W2L1 |
| Non-uniform quantization, companding, μ-law and A-law | 29–33 | 9–10 | W2L2 – W3L1 |
| Pulse code modulation, natural binary and Gray codes | 34 | 10 | W3L1 |
| Line codes | 35 | 11–12 | W3L1 |
| Image (vector) quantization | 37 | 12 | W3L1 |

**Examples.** All are solved on the slide pages as well as in the notes.

| Topic | S | N |
| --- | --- | --- |
| Sampling rates, guard band, modulated signal | 13–14 | 4 |
| SQNR of a quantized sinusoid with 3 and 4 bits | 23–24 | 7 |
| SQNR of a uniformly distributed input | 25–26 | 8 |
| SQNR of a Gaussian process with a given quantizer | 27–28 | 8–9 |
| Sample, quantize and line-code a sinc pulse | 36 | 12 |

**Stated without proof in both sources**

- Impulse response of the ideal low-pass filter (the inverse transform is quoted)
- Lloyd–Max optimality conditions
- Uniform model for the quantization noise
- μ-law and A-law compression formulas, and the claim that the two give nearly the same SQNR
- Properties of the line codes

**Only in the slides**

- List of advantages of digital communication (S2)
- SQNR of a deterministic signal as a time average (S22)
- Second Lloyd–Max condition, the centroid condition (S17); the notes give the midpoint condition alone (N5)

**Only in the notes**

- Zero mean of the quantization noise, shown from a zero-mean input (N6)
- Expander formulas of the two companding laws (N9)
- Power spectral densities of the line codes, with outside references (N11)
- Table of advantages and disadvantages of the line codes, signal drooping (N12)
- Image quantization formula (N12)

**Needs from earlier courses:** Fourier transform and series, convolution, sifting property, Parseval's relation; random variables (expectation, uniform and Gaussian densities); autocorrelation and power spectral density.

## Chapter 8 · Baseband Transmission of Digital Signals

| Section | S | N | Week |
| --- | --- | --- | --- |
| Additive Gaussian noise | 2 | 13 | W4L1 |
| Matched filter: peak pulse SNR, Schwarz inequality, optimum filter | 3–11 | 13–15 | W4L1 |
| Properties of the matched filter, E/N0 | 12–13 | 15–16 | W4L1 |
| Matched-filter demodulator | 14–18 | 16–17 | W5L1 |
| Correlator demodulator | 19–20 | 17 | W5L1 |
| Error probability: noise variance, optimum threshold, Q-function | 21–31 | 18–21 | W5L2 |
| Intersymbol interference | 35–37 | 23–24 | W6L1 |
| Eye diagram | 38–41 | 24, 27 | W6L1 – W6L2 |
| Nyquist criterion for distortionless transmission | 42–43 | 25 | W6L1 |
| Ideal Nyquist channel | 44–45 | 25–26 | W6L1 |
| Raised cosine spectrum, square-root raised cosine | 46–48 | 26–27 | W6L2 |

**Examples.** All are solved on the slide pages as well as in the notes.

| Topic | S | N |
| --- | --- | --- |
| Filter matched to a ramp pulse, and its output | 10–11 | — (slides only) |
| Matched-filter outputs for polar NRZ and Manchester pulses | 17–18 | 16–17 |
| Binary antipodal signals with unequal priors: threshold and error probability | 32–34 | 22 |

**Stated without proof in both sources**

- White-noise autocorrelation and spectrum; output spectrum of an LTI filter
- Schwarz inequality, Leibniz integral rule, Parseval's relation
- Filtered noise sample is Gaussian
- Chernoff bound and symmetry of the Q-function
- Inverse transform of the raised cosine spectrum (the notes point to a textbook problem)

**Only in the slides:** the ramp-pulse matched-filter example (S10–11), the oscilloscope picture of an eye diagram (S40).

**Only in the notes:** the change of variables that turns the error integral into the Q-function, step by step (N20–21).

**Needs from earlier chapters:** Chapter 7 line codes (polar NRZ, Manchester) and impulse-train sampling; Gaussian variables, white noise, total probability.

## Chapter 9 · Bandpass Transmission of Digital Signals

Chapter 9 makes two decks, 9A and 9B. Each is built in its own session, with `9a` or `9b` in place of the chapter number. Both read the slide file `EE413-CH9.pdf`. Note page 51 holds the end of 9A and the start of 9B. Deck 9B uses the results of 9A, so build 9A first.

## Chapter 9A · Signal Space and Optimum Receivers

Title `EE 413 · Ch. 9A · Signal Space and Optimum Receivers`. Folder `src/ch9a/`, figure code `src/c9a.figs.js`, output `out/c9a…`. Slides 1–64, note pages 28–51, W7L1 – W10L1.

| Section | S | N | Week |
| --- | --- | --- | --- |
| Why signal space | 2–3 | 28 | W7L1 |
| Vectors, orthonormal basis, basis of a signal set | 4–8 | 29–30 | W7L1 |
| Constellation diagram, energy and distance | 11–12 | 31 | W7L1 |
| Gram–Schmidt procedure | 16–18 | 33, 36 | W7L2 |
| Optimum receiver in AWGN, noise vector | 23–28 | 37–38 | W7L2 – W8L1 |
| MAP, ML and minimum-distance rules | 29–34 | 38–40 | W8L1 |
| Receiver structures (two methods) | 35–38 | 40–42 | W9L1 |
| Decision regions | 47–50 | 43–45 | W9L1 |
| Error probability from decision regions, general expression | 51–56 | 45–46, 49 | W9L2 |
| Union bound, intelligent union bound, nearest neighbour | 57–61 | 49–51 | W9L2 – W10L1 |

**Examples posed on the slides**

| Topic | S | N | Solved |
| --- | --- | --- | --- |
| Basis of four rectangular waveforms, by inspection | 9–10 | 31 | both |
| Basis of four carrier waveforms (QPSK) | 13–15 | 32 | both |
| Gram–Schmidt on three rectangular pulses | 19–21 | 34 | both |
| Home exercise: Gram–Schmidt on eight carrier signals (8-PSK) | 22 | 35–36 | **notes only** (the slide shows the constellation) |
| MAP receiver for the four rectangular waveforms | 39–41 | 41–42 | both |
| Optimum receiver and error probability for two ramp pulses | 42–46 | 42–43 | both; one of the two conditional probabilities is left to the reader |
| Three bounds for a four-point square constellation | 62–64 | 57–58 | both |

**Stated without proof in both sources**

- Gram–Schmidt residual is orthogonal to the earlier basis functions; dimension is at most the number of signals
- Noise outside the signal space is irrelevant to the decision
- Uncorrelated jointly Gaussian variables are independent
- MAP rule minimizes the error probability
- Decision boundaries are perpendicular bisectors
- Union-of-events inequality; nearest neighbour approximation

**Only in the slides**

- Comparison plot of the three bounds (S64)

**Only in the notes**

- Magnitude-phase, quadrature and complex-envelope forms of a bandpass signal (N28)
- Basis is not unique; effect of signal order in Gram–Schmidt (N36)
- Numeric decision-region examples with equal and unequal priors (N44)
- Three-message problem: dimension, basis, decision regions, error probability per message (N46–49)

**Needs from earlier chapters:** Chapter 8 matched filter and correlator, noise variance N0/2, Q-function, optimum threshold. Also vector inner products, Bayes' rule, multivariate Gaussian density.

## Chapter 9B · Digital Modulation Methods

Title `EE 413 · Ch. 9B · Digital Modulation Methods`. Folder `src/ch9b/`, figure code `src/c9b.figs.js`, output `out/c9b…`. Slides 65–101, note pages 51–66, W10L1 – W10L2.

| Section | S | N | Week |
| --- | --- | --- | --- |
| Binary modulation: BPSK, BFSK, BASK, comparison | 65–72 | 51–55 | W10L1 |
| M-ary transmission | 73 | 55–56 | W10L1 |
| M-PSK | 74–78 | 56–58 | W10L1 |
| M-FSK | 79–81 | 58–59 | W10L1 |
| M-ASK | 82–88 | 59–61 | W10L2 |
| M-QAM | 89–96 | 61–64 | W10L2 |
| Comparison, symbol and bit error rate, simulations | 97–101 | 64–66 | W10L2 |

**Examples posed on the slides**

| Topic | S | N | Solved |
| --- | --- | --- | --- |
| 4-ASK error probability | 88 | 60 | both |
| 16-QAM error probability | 96 | 64 | both |

The slide examples are solved in both sources.

**Stated without proof in both sources**

- Orthogonality condition for the FSK frequencies ("show it" in the notes)
- Sum formulas used in the average-energy derivations
- Bit error rate formulas for Gray coding

**Only in the slides:** nothing of substance.

**Only in the notes**

- Error probability derivations for BPSK, BFSK and BASK, with decision regions (N52–55); the slides give the results
- Transmitter and receiver block diagrams of BPSK and BFSK (N52, N54); coherent and non-coherent detection (N55)
- The 3-FSK case (N59)
- 4-ASK conditional error probabilities point by point (N60)
- Average energy of 4-QAM and 16-QAM point by point (N63)
- M-QAM error probability as two independent √M-ary PAM decisions (N63–64); the slides derive it by counting neighbours (S93–94), so both derivations go in
- Bandwidth efficiency of M-ary schemes and the trade-off with energy (N65)

**Needs from earlier chapters:** deck 9A (signal space, decision regions, union bound and nearest neighbour approximation); Chapter 8 Q-function and noise variance; Chapter 7 bits per sample.

## Chapter 10 · An Introduction to Information Theory

| Section | S | N | Week |
| --- | --- | --- | --- |
| What information theory is, discrete memoryless source | 2–3 | 67 | W11L1 |
| Self-information | 4 | 67–68 | W11L1 |
| Entropy, extension of a source | 5–7 | 68–69 | W11L1 |
| Source-coding theorem, average codeword length, efficiency | 8–11 | 69–70 | W11L1 |
| Lossless compression, prefix codes | 12–14 | 70–71 | W11L1 – W12L1 |
| Kraft inequality | 15–16 | 71 | W12L1 |
| Bounds for prefix codes | 17–18 | 72 | W12L1 |
| Huffman coding, variance of codeword length | 19–22 | 72–73 | W12L1 |
| Lempel–Ziv algorithm | — | 74 | W12L2 |
| Discrete memoryless channels, binary symmetric channel | — | 75 | W12L2 |
| Conditional entropy, mutual information, joint entropy | — | 75–77 | W12L2 – W13L1 |
| Channel capacity | — | 77–80 | W13L1 – W13L2 |
| Shannon's capacity law, channel-coding theorem, Shannon limit, bandwidth-efficiency diagram | — | 80 | W14L1 |

**Examples**

| Topic | S | N |
| --- | --- | --- |
| Entropy of a three-symbol source and of its second extension | 6–7 | 68–69 |
| Prefix test, decoding and Kraft inequality for three codes | 12–16 | 71 |
| Two Huffman codes of a five-symbol source, and their variances | 20–22 | 73 |
| Binary symmetric channel: output probabilities, capacity | — | 75, 77–78 |
| Z-channel: capacity and the input distribution that reaches it | — | 79–80 |

The slide examples are solved in both sources.

**Stated without proof in both sources**

- Entropy bounds (the maximum is evaluated at equal probabilities, not proved to be the maximum)
- Entropy of an extended source
- Source-coding theorem, Kraft inequality, prefix-code bounds (only the dyadic case is shown), optimality of Huffman codes

**Stated without proof in the notes (not in the slides):** non-negativity of mutual information (only symmetry is shown), the joint entropy identity, the channel-coding theorem, the capacity law.

**Only in the slides:** nothing of substance.

**Only in the notes:** everything from the Lempel–Ziv algorithm onwards (N74–80).

**Needs from earlier chapters:** Chapter 7 bits per sample; Chapter 9 M-ary error curves and bandwidth efficiency (for the last diagram); probability mass functions, conditional probability, Bayes' rule.

## Cautions for chapter sessions

- Several pages in both sources paste textbook figures, textbook problems, a standard test photograph and an instrument photograph. Redraw figures from formulas, restate problems in your own words, and use your own image and no product photograph.
- "Stated without proof" and "only in" come from a page-by-page reading for this map. Confirm each item when you read the chapter in full.
- Part files of a chapter join in name order. Use `part01`, `part02`, … when a chapter has more than nine.
- A deck holds at most 512 files, and each drawing is one file. Watch this limit in the large decks.
