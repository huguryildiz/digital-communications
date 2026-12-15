# Chapter 7 · slide plan

One row per slide, in deck order. Kind: cover, opener, teaching, example or summary.

| # | Kind | Title | What the student learns |
| --- | --- | --- | --- |
| 1 | cover | The Transition fromAnalog to Digital |  |
| 2 | teaching | What this chapter covers |  |
| 3 | opener | Digital Communication and A/D Conversion | Start of the section. |
| 4 | teaching | Advantages of digital communication | why systems convert analog signals to bits; the regenerating repeater. |
| 5 | teaching | Analog-to-digital conversion in three steps | the sampler–quantizer–encoder chain and what each block removes. |
| 6 | example | Bits per sample and bits per second · Extra example | Worked solution: (a) How many bits per sample are needed?; (b) What bit rate does the encoder produce? |
| 7 | example | Word length and number of levels · Extra example · limit case | Worked solution: (a) How many levels do 8-bit and 16-bit words give?; (b) By what factor does the second exceed the first?; (c) What happens for R=1? |
| 8 | summary | Summary · Why digital, and the A/D chain | The key results of the section, one per card, and one common mistake. |
| 9 | opener | The Sampling Theorem | Start of the section. |
| 10 | teaching | Impulse-train sampling | the ideal sampler as g(t) times an impulse train; Ts and fs. |
| 11 | teaching | The sampled signal as weighted impulses · Derivation | the sampled signal is a train of impulses weighted by the samples. |
| 12 | teaching | Fourier transform of the impulse train · Derivation | an impulse train in time is an impulse train in frequency, spacing fs, weight 1/Ts. |
| 13 | teaching | Spectrum of the sampled signal · Derivation · part 1 | convolution with P(f). |
| 14 | teaching | Spectrum of the sampled signal · Derivation · part 2 | sampling repeats the spectrum every fs. |
| 15 | teaching | Three sampling rates | oversampling, Nyquist-rate sampling and aliasing seen in the spectrum. |
| 16 | teaching | Oversampling, Nyquist rate and aliasing | names of the three cases; why aliasing cannot be undone. |
| 17 | teaching | Reconstruction with a low-pass filter | the reconstruction filter, its gain Ts and its free transition band. |
| 18 | teaching | Impulse response of the ideal low-pass filter · Derivation | h(t) = sinc(2Wt), and its zeros at multiples of 1/(2W). |
| 19 | teaching | Rebuilding g(t) from its samples · Derivation · part 1 | the filter output as a convolution. |
| 20 | teaching | Rebuilding g(t) from its samples · Derivation · part 2 | the interpolation formula. |
| 21 | teaching | Sinc interpolation | what the interpolation formula does, on a plotted example (signal with 6 Hz and 14 Hz terms). |
| 22 | teaching | The sampling theorem | the theorem in one statement and why practice oversamples. |
| 23 | example | Sampling rates and a guard band · Example 1 · parts (a) and (b) | Worked solution: (a) Find the Nyquist sampling rate.; (b) A guard band of 10 kHz is placed between the spectral copies. Find the minimum sampling rate. |
| 24 | example | Sampling rates and a guard band · Example 1 · part (c) | Worked solution: (c) Let y(t)=x(t)\cos(80000\pi t). Find the Nyquist rate of y(t). |
| 25 | teaching | Sampling rates and a guard band · Example 1 · part (c), the sampled spectrum | the sampled spectrum of y(t) at 160 kHz. |
| 26 | example | Aliasing of a tone · Extra example · part (a) | Worked solution: (a) Which lower frequency gives the same samples? |
| 27 | example | Aliasing of a tone · Extra example · part (b) | Worked solution: (b) What does the filter output? |
| 28 | example | Nyquist rate of a squared signal · Extra example | Worked solution: (a) Find the Nyquist rate of g(t).; (b) Find the Nyquist rate of g^2(t). |
| 29 | example | A tone at the band edge · Extra example · limit case | Worked solution: (a) Find the samples of each tone.; (b) Can both tones be recovered? |
| 30 | summary | Summary · Sampling and reconstruction | The key results of the section, one per card, and one common mistake. |
| 31 | opener | Quantization | Start of the section. |
| 32 | teaching | Rounding samples to a finite set of levels | what a quantizer does to each sample. |
| 33 | teaching | Uniform and non-uniform quantizers | the two families and the names level, boundary, cell, L and Δ. |
| 34 | teaching | Midrise and midtread quantizers | the two uniform staircases and where zero sits in each. |
| 35 | teaching | The quantizer function | the staircase as a function, and a formula that finds the level of any input. |
| 36 | teaching | The best quantizer for a given density | the design question and the error D written cell by cell. |
| 37 | teaching | Lloyd–Max conditions | the two necessary conditions of an optimal scalar quantizer. |
| 38 | teaching | Midpoint condition · Derivation | where the midpoint rule comes from. |
| 39 | teaching | Centroid condition · Derivation | the level is the conditional mean of its cell. |
| 40 | example | Lloyd–Max for a flat density · Extra example · special case, part (a) | Worked solution: (a) Find the centroid of a cell (a,b] inside [-1,1]. |
| 41 | example | Lloyd–Max for a flat density · Extra example · special case, part (b) | Worked solution: (b) Check that the uniform midrise quantizer meets both Lloyd–Max conditions. |
| 42 | example | Midrise or midtread for a quiet input · Extra example | Worked solution: (a) Find the midrise and the midtread outputs.; (b) Compare the errors for m=0.3.; (c) Which suits a channel that is mostly silent? |
| 43 | summary | Summary · Quantizers and the Lloyd–Max conditions | The key results of the section, one per card, and one common mistake. |
| 44 | opener | Quantization Noise and SQNR | Start of the section. |
| 45 | teaching | Quantization noise | the noise q = m − ℚ(m) and its sawtooth shape. |
| 46 | teaching | Mean-square error and zero-mean noise | D as an integral; zero mean needs symmetry of both density and quantizer. |
| 47 | teaching | Step size of a uniform quantizer | Δ = 2m_max/L and why the noise is bounded by Δ/2. |
| 48 | teaching | The uniform noise model · Derivation | the uniform-noise model and the noise power Δ²/12. |
| 49 | teaching | Signal-to-quantization-noise ratio · Derivation | SQNR in terms of the signal power, the range and the number of bits. |
| 50 | teaching | SQNR in decibels · Derivation | the 6 dB-per-bit rule. |
| 51 | teaching | SQNR of a random variable and of a signal | SQNR with expectations and with time averages. |
| 52 | teaching | SQNR of a quantized sinusoid · Example 2 · the signals | what 3-bit and 4-bit quantization do to a sine. |
| 53 | example | SQNR of a quantized sinusoid · Example 2 · part (a) | Worked solution: (a) Find the average power of m(t). |
| 54 | example | SQNR of a quantized sinusoid · Example 2 · parts (b) and (c) | Worked solution: (b) Find \Delta and the SQNR in dB for 3 bits per sample.; (c) Repeat for 4 bits per sample. |
| 55 | example | SQNR for a uniform input · Example 3 · part (a) | Worked solution: (a) Find the signal power and the step size. |
| 56 | example | SQNR for a uniform input · Example 3 · part (b), a check | Worked solution: (b) Find the SQNR in dB. |
| 57 | teaching | SQNR of a Gaussian source · Example 4 · the quantizer | the quantizer of Example 4 over the Gaussian density. |
| 58 | example | SQNR of a Gaussian source · Example 4 · part (a) | Worked solution: (a) Find the signal power and the density of one sample. |
| 59 | example | SQNR of a Gaussian source · Example 4 · part (b), one cell | Worked solution: (b) Find the noise power E[(X-\mathbb{Q}(X))^2]. |
| 60 | example | SQNR of a Gaussian source · Example 4 · part (b), one cell | Worked solution: (b) Find the noise power E[(X-\mathbb{Q}(X))^2]. |
| 61 | example | SQNR of a Gaussian source · Example 4 · parts (b) and (c) | Worked solution: (b) Find the noise power E[(X-\mathbb{Q}(X))^2].; (c) Find the SQNR in dB. |
| 62 | example | How many bits for a target SQNR · Extra example | Worked solution: (a) Find the SQNR with 16 bits per sample.; (b) Find the fewest bits that give \text{SQNR}\ge40 dB. |
| 63 | example | Better levels for the Gaussian source · Extra example · part (a) | Worked solution: (a) Find the new levels. |
| 64 | example | Better levels for the Gaussian source · Extra example · part (b), the formula | Worked solution: (b) Find the new noise power and SQNR. |
| 65 | example | Better levels for the Gaussian source · Extra example · part (b), the numbers | Worked solution: (b) Find the new noise power and SQNR. |
| 66 | example | Better levels for the Gaussian source · Extra example · part (c) | Worked solution: (c) Is the midpoint condition still met? |
| 67 | summary | Summary · Quantization noise and SQNR | The key results of the section, one per card, and one common mistake. |
| 68 | opener | Non-Uniform Quantization | Start of the section. |
| 69 | teaching | Problems with uniform quantization | why a fixed step treats small signals badly. |
| 70 | teaching | Companding | the compander as compressor, uniform quantizer and expander. |
| 71 | teaching | The μ-law compressor | the μ-law curve and the role of μ. |
| 72 | teaching | The A-law compressor | the A-law curve, its two pieces and A = 87.6. |
| 73 | teaching | The resulting non-uniform quantizers | what the compander does to the staircase, plotted for both laws. |
| 74 | teaching | The μ-law expander · Derivation | inverting the μ-law curve. |
| 75 | teaching | The A-law expander · Derivation | inverting the A-law curve piece by piece. |
| 76 | teaching | Small inputs: the gain near zero · Derivation | why companding helps quiet signals, as a number. |
| 77 | teaching | Large inputs: an SQNR independent of level · Derivation · part 1 | the log curve makes noise proportional to signal. |
| 78 | teaching | Large inputs: μ-law against A-law · Derivation · part 2 | why both laws give nearly the same SQNR, with numbers. |
| 79 | teaching | SQNR against input level | companding trades a little peak SQNR for a flat SQNR. |
| 80 | teaching | Where the two laws are used | the standard parameters and where each law is used. |
| 81 | example | Compressing two samples · Extra example · part (a) | Worked solution: (a) Compress m=0.01 and m=0.5 with the μ-law. |
| 82 | example | Compressing two samples · Extra example · parts (b) and (c) | Worked solution: (b) Expand the first result back.; (c) Compress m=0.01 with the A-law. |
| 83 | example | Smallest and largest step of an 8-bit μ-law quantizer · Extra example · part (a) | Worked solution: (a) Find the input step size near m=0. |
| 84 | example | Smallest and largest step of an 8-bit μ-law quantizer · Extra example · parts (b) and (c) | Worked solution: (b) Find the input step size near |m|=1.; (c) Compare the two, and with a uniform 8-bit quantizer. |
| 85 | summary | Summary · Companding | The key results of the section, one per card, and one common mistake. |
| 86 | opener | Pulse Code Modulation | Start of the section. |
| 87 | teaching | The PCM encoder and the bit rate | PCM and R_b = R fs. The sources write the bits per sample as v; here R, as in Section 4. |
| 88 | teaching | Natural binary and Gray codes | the two codes for 16 levels. Gray codes are not unique; this is the reflected one. |
| 89 | teaching | From natural binary to Gray code | how to build the Gray word. |
| 90 | example | Bit errors and level errors · Extra example | Worked solution: (a) Noise moves a sample from level 7 to level 8. How many bits differ in each code?; (b) A single bit error hits the first bit of natural binary. How far does level 3 move? |
| 91 | example | Bit rates of telephone and CD audio · Extra example · limit case | Worked solution: (a) Find the telephone bit rate.; (b) Find the CD bit rate and the storage for one hour.; (c) Find the telephone bit rate with 1 bit per sample. |
| 92 | example | Designing a PCM link · Extra example | Worked solution: (a) Find the sampling rate.; (b) Find the bits per sample and the bit rate. |
| 93 | summary | Summary · PCM | The key results of the section, one per card, and one common mistake. |
| 94 | opener | Line Codes | Start of the section. |
| 95 | teaching | Five line codes | what a line code is; the five codes drawn for one bit pattern. |
| 96 | teaching | The rules of the five codes | the mapping rule of each code. Manchester convention: 1 = high then low. |
| 97 | teaching | Spectrum of polar NRZ · Derivation · part 1 | autocorrelation of a random binary wave. |
| 98 | teaching | Spectrum of polar NRZ · Derivation · part 2 | the polar NRZ PSD from the triangle autocorrelation. |
| 99 | teaching | The pulse rule · Derivation · part 1 | the PSD of a random pulse train with uncorrelated symbols. Check: polar NRZ, P = A Tb sinc(fTb), σ² = 1. |
| 100 | teaching | The pulse rule · Derivation · part 2 | the PSD with correlated symbols, used for AMI. |
| 101 | teaching | Spectrum of Manchester code · Derivation | Manchester PSD from the pulse transform. |
| 102 | teaching | Spectra of the unipolar codes · Derivation · part 1 | a nonzero mean adds spectral lines. |
| 103 | teaching | Spectra of the unipolar codes · Derivation · part 2 | unipolar NRZ and RZ spectra; the clock line of RZ. |
| 104 | teaching | Spectrum of bipolar RZ (AMI) · Derivation | correlated symbols shape the spectrum; AMI has no DC. |
| 105 | teaching | The five spectra compared | DC, bandwidth and clock content of each code. |
| 106 | teaching | Strengths and weaknesses | a comparison table, written from the spectra above. |
| 107 | teaching | Signal droop | why low-frequency content is a problem on AC-coupled links. |
| 108 | teaching | Sampling, quantizing and line coding a pulse · Example 5 · the quantizer | the input–output staircase and codes used in Example 5. |
| 109 | example | Sampling, quantizing and line coding a pulse · Example 5 · part (a) | Worked solution: (a) Find the samples. |
| 110 | example | Sampling, quantizing and line coding a pulse · Example 5 · part (b) | Worked solution: (b) Quantize and encode them. |
| 111 | example | Sampling, quantizing and line coding a pulse · Example 5 · part (c) | Worked solution: (c) Draw the polar NRZ waveform. |
| 112 | example | AMI and Manchester waveforms · Extra example | Worked solution: (a) Draw the AMI and the Manchester waveforms.; (b) Show that both have zero average over the 8 bits. |
| 113 | example | Bandwidth of the line codes · Extra example | Worked solution: (a) Find this bandwidth for each of the five codes. |
| 114 | summary | Summary · Line codes | The key results of the section, one per card, and one common mistake. |
| 115 | opener | Image Quantization | Start of the section. |
| 116 | teaching | Fewer grey levels | the visible effect of coarse quantization; own synthetic image. |
| 117 | teaching | The pixel quantizer | the pixel quantizer as a shifted midrise quantizer; storage saving. |
| 118 | example | The top pixel value · Extra example · limit case | Worked solution: (a) Apply the formula to the brightest pixel, x=255.; (b) What goes wrong, and how is it fixed? |
| 119 | example | Three bits per pixel · Extra example | Worked solution: (a) Find the number of levels and the step q.; (b) Find the storage in bits.; (c) Quantize the pixel 100 and bound the error. |
| 120 | summary | Summary · Image quantization | The key results of the section, one per card, and one common mistake. |
| 121 | summary | Summary · The transition from analog to digital | The key results of the section, one per card, and one common mistake. |
