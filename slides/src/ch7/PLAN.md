# Chapter 7 · slide plan

One row per slide, in deck order. Kind: cover, opener, teaching, example or summary.

| # | Kind | Title | What the student learns |
| --- | --- | --- | --- |
| 1 | cover | The Transition fromAnalog to Digital |  |
| 2 | teaching | What this chapter covers |  |
| 3 | opener | Digital Communication and A/D Conversion | Start of the section. |
| 4 | teaching | Advantages of digital communication | why systems convert analog signals to bits; the regenerating repeater. |
| 5 | teaching | Analog-to-digital conversion in three steps | the sampler–quantizer–encoder chain and what each block removes. |
| 6 | summary | Summary · Why digital, and the A/D chain | The key results of the section, one per card, and one common mistake. |
| 7 | opener | The Sampling Theorem | Start of the section. |
| 8 | teaching | Impulse-train sampling | the ideal sampler as g(t) times an impulse train; Ts and fs. |
| 9 | teaching | The sampled signal as weighted impulses · Derivation | the sampled signal is a train of impulses weighted by the samples. |
| 10 | teaching | Fourier transform of the impulse train · Derivation | an impulse train in time is an impulse train in frequency, spacing fs, weight 1/Ts. |
| 11 | teaching | Spectrum of the sampled signal · Derivation · part 1 | convolution with P(f). |
| 12 | teaching | Spectrum of the sampled signal · Derivation · part 2 | sampling repeats the spectrum every fs. |
| 13 | teaching | Three sampling rates | oversampling, Nyquist-rate sampling and aliasing seen in the spectrum. |
| 14 | teaching | Oversampling, Nyquist rate and aliasing | names of the three cases; why aliasing cannot be undone. |
| 15 | teaching | Reconstruction with a low-pass filter | the reconstruction filter, its gain Ts and its free transition band. |
| 16 | teaching | Impulse response of the ideal low-pass filter · Derivation | h(t) = sinc(2Wt), and its zeros at multiples of 1/(2W). |
| 17 | teaching | Rebuilding g(t) from its samples · Derivation · part 1 | the filter output as a convolution. |
| 18 | teaching | Rebuilding g(t) from its samples · Derivation · part 2 | the interpolation formula. |
| 19 | teaching | Sinc interpolation | what the interpolation formula does, on a plotted example (signal with 6 Hz and 14 Hz terms). |
| 20 | teaching | The sampling theorem | the theorem in one statement and why practice oversamples. |
| 21 | example | Sampling rates and a guard band · Example 1 · parts (a) and (b) | Worked solution: (a) Find the Nyquist sampling rate.; (b) A guard band of 10 kHz is placed between the spectral copies. Find the minimum sampling rate. |
| 22 | example | Sampling rates and a guard band · Example 1 · part (c) | Worked solution: (c) Let y(t)=x(t)\cos(80000\pi t). Find the Nyquist rate of y(t). |
| 23 | teaching | Sampling rates and a guard band · Example 1 · part (c), the sampled spectrum | the sampled spectrum of y(t) at 160 kHz. |
| 24 | summary | Summary · Sampling and reconstruction | The key results of the section, one per card, and one common mistake. |
| 25 | opener | Quantization | Start of the section. |
| 26 | teaching | Rounding samples to a finite set of levels | what a quantizer does to each sample. |
| 27 | teaching | Uniform and non-uniform quantizers | the two families and the names level, boundary, cell, L and Δ. |
| 28 | teaching | Midrise and midtread quantizers | the two uniform staircases and where zero sits in each. |
| 29 | teaching | The quantizer function | the staircase as a function, and a formula that finds the level of any input. |
| 30 | teaching | The best quantizer for a given density | the design question and the error D written cell by cell. |
| 31 | teaching | Lloyd–Max conditions | the two necessary conditions of an optimal scalar quantizer. |
| 32 | teaching | Midpoint condition · Derivation | where the midpoint rule comes from. |
| 33 | teaching | Centroid condition · Derivation | the level is the conditional mean of its cell. |
| 34 | summary | Summary · Quantizers and the Lloyd–Max conditions | The key results of the section, one per card, and one common mistake. |
| 35 | opener | Quantization Noise and SQNR | Start of the section. |
| 36 | teaching | Quantization noise | the noise q = m − ℚ(m) and its sawtooth shape. |
| 37 | teaching | Mean-square error and zero-mean noise | D as an integral; zero mean needs symmetry of both density and quantizer. |
| 38 | teaching | Step size of a uniform quantizer | Δ = 2m_max/L and why the noise is bounded by Δ/2. |
| 39 | teaching | The uniform noise model · Derivation | the uniform-noise model and the noise power Δ²/12. |
| 40 | teaching | Signal-to-quantization-noise ratio · Derivation | SQNR in terms of the signal power, the range and the number of bits. |
| 41 | teaching | SQNR in decibels · Derivation | the 6 dB-per-bit rule. |
| 42 | teaching | SQNR of a random variable and of a signal | SQNR with expectations and with time averages. |
| 43 | teaching | SQNR of a quantized sinusoid · Example 2 · the signals | what 3-bit and 4-bit quantization do to a sine. |
| 44 | example | SQNR of a quantized sinusoid · Example 2 · part (a) | Worked solution: (a) Find the average power of m(t). |
| 45 | example | SQNR of a quantized sinusoid · Example 2 · parts (b) and (c) | Worked solution: (b) Find \Delta and the SQNR in dB for 3 bits per sample.; (c) Repeat for 4 bits per sample. |
| 46 | example | SQNR for a uniform input · Example 3 · part (a) | Worked solution: (a) Find the signal power and the step size. |
| 47 | example | SQNR for a uniform input · Example 3 · part (b), a check | Worked solution: (b) Find the SQNR in dB. |
| 48 | teaching | SQNR of a Gaussian source · Example 4 · the quantizer | the quantizer of Example 4 over the Gaussian density. |
| 49 | example | SQNR of a Gaussian source · Example 4 · part (a) | Worked solution: (a) Find the signal power and the density of one sample. |
| 50 | example | SQNR of a Gaussian source · Example 4 · part (b), one cell | Worked solution: (b) Find the noise power E[(X-\mathbb{Q}(X))^2]. |
| 51 | example | SQNR of a Gaussian source · Example 4 · part (b), one cell | Worked solution: (b) Find the noise power E[(X-\mathbb{Q}(X))^2]. |
| 52 | example | SQNR of a Gaussian source · Example 4 · parts (b) and (c) | Worked solution: (b) Find the noise power E[(X-\mathbb{Q}(X))^2].; (c) Find the SQNR in dB. |
| 53 | summary | Summary · Quantization noise and SQNR | The key results of the section, one per card, and one common mistake. |
| 54 | opener | Non-Uniform Quantization | Start of the section. |
| 55 | teaching | Problems with uniform quantization | why a fixed step treats small signals badly. |
| 56 | teaching | Companding | the compander as compressor, uniform quantizer and expander. |
| 57 | teaching | The μ-law compressor | the μ-law curve and the role of μ. |
| 58 | teaching | The A-law compressor | the A-law curve, its two pieces and A = 87.6. |
| 59 | teaching | The resulting non-uniform quantizers | what the compander does to the staircase, plotted for both laws. |
| 60 | teaching | The μ-law expander · Derivation | inverting the μ-law curve. |
| 61 | teaching | The A-law expander · Derivation | inverting the A-law curve piece by piece. |
| 62 | teaching | Small inputs: the gain near zero · Derivation | why companding helps quiet signals, as a number. |
| 63 | teaching | Large inputs: an SQNR independent of level · Derivation · part 1 | the log curve makes noise proportional to signal. |
| 64 | teaching | Large inputs: μ-law against A-law · Derivation · part 2 | why both laws give nearly the same SQNR, with numbers. |
| 65 | teaching | SQNR against input level | companding trades a little peak SQNR for a flat SQNR. |
| 66 | teaching | Where the two laws are used | the standard parameters and where each law is used. |
| 67 | summary | Summary · Companding | The key results of the section, one per card, and one common mistake. |
| 68 | opener | Pulse Code Modulation | Start of the section. |
| 69 | teaching | The PCM encoder and the bit rate | PCM and R_b = R fs. The sources write the bits per sample as v; here R, as in Section 4. |
| 70 | teaching | Natural binary and Gray codes | the two codes for 16 levels. Gray codes are not unique; this is the reflected one. |
| 71 | teaching | From natural binary to Gray code | how to build the Gray word. |
| 72 | summary | Summary · PCM | The key results of the section, one per card, and one common mistake. |
| 73 | opener | Line Codes | Start of the section. |
| 74 | teaching | Five line codes | what a line code is; the five codes drawn for one bit pattern. |
| 75 | teaching | The rules of the five codes | the mapping rule of each code. Manchester convention: 1 = high then low. |
| 76 | teaching | Spectrum of polar NRZ · Derivation · part 1 | autocorrelation of a random binary wave. |
| 77 | teaching | Spectrum of polar NRZ · Derivation · part 2 | the polar NRZ PSD from the triangle autocorrelation. |
| 78 | teaching | The pulse rule · Derivation · part 1 | the PSD of a random pulse train with uncorrelated symbols. Check: polar NRZ, P = A Tb sinc(fTb), σ² = 1. |
| 79 | teaching | The pulse rule · Derivation · part 2 | the PSD with correlated symbols, used for AMI. |
| 80 | teaching | Spectrum of Manchester code · Derivation | Manchester PSD from the pulse transform. |
| 81 | teaching | Spectra of the unipolar codes · Derivation · part 1 | a nonzero mean adds spectral lines. |
| 82 | teaching | Spectra of the unipolar codes · Derivation · part 2 | unipolar NRZ and RZ spectra; the clock line of RZ. |
| 83 | teaching | Spectrum of bipolar RZ (AMI) · Derivation | correlated symbols shape the spectrum; AMI has no DC. |
| 84 | teaching | The five spectra compared | DC, bandwidth and clock content of each code. |
| 85 | teaching | Strengths and weaknesses | a comparison table, written from the spectra above. |
| 86 | teaching | Signal droop | why low-frequency content is a problem on AC-coupled links. |
| 87 | teaching | Sampling, quantizing and line coding a pulse · Example 5 · the quantizer | the input–output staircase and codes used in Example 5. |
| 88 | example | Sampling, quantizing and line coding a pulse · Example 5 · part (a) | Worked solution: (a) Find the samples. |
| 89 | example | Sampling, quantizing and line coding a pulse · Example 5 · part (b) | Worked solution: (b) Quantize and encode them. |
| 90 | example | Sampling, quantizing and line coding a pulse · Example 5 · part (c) | Worked solution: (c) Draw the polar NRZ waveform. |
| 91 | summary | Summary · Line codes | The key results of the section, one per card, and one common mistake. |
| 92 | opener | Image Quantization | Start of the section. |
| 93 | teaching | Fewer grey levels | the visible effect of coarse quantization; own synthetic image. |
| 94 | teaching | The pixel quantizer | the pixel quantizer as a shifted midrise quantizer; storage saving. |
| 95 | summary | Summary · Image quantization | The key results of the section, one per card, and one common mistake. |
| 96 | summary | Summary · The transition from analog to digital | The key results of the section, one per card, and one common mistake. |
