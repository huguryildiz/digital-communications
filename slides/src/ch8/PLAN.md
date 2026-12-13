# Chapter 8 deck plan · Baseband Transmission of Digital Signals

One line per slide: kind · title · what the student learns. Kinds: cover, contents, opener (section title), teach, derive (a derivation step), figure, example (source example), extra (added worked example), summary.

## Front

- cover · EE 413 · Ch. 8 · Baseband Transmission of Digital Signals
- contents · the ten sections

## 1 Additive Gaussian noise (S2, N13)

- opener · Additive Gaussian noise
- figure · Pulses buried in noise · a polar NRZ waveform with three noise levels; noise hides the bits
- teach · The additive white Gaussian noise model · x(t) = g(t) + w(t); what additive, white and Gaussian mean; PSD N0/2
- extra · Sample SNR of the noisy waveforms · A²/σ² for σ = 0.1, 0.5, 1 in dB
- extra · Noise power in a band · power = ∫PSD df = N0 B for white noise through an ideal low-pass filter
- summary · Additive Gaussian noise

## 2 The matched filter (S3–S13, N13–N16)

- opener · The matched filter
- teach · Receiver model · block diagram, x(t) = g(t) + w(t), one sample per bit
- teach · Signal part and noise part · y = g0 + n by linearity of convolution
- teach · Peak pulse SNR · definition and the aim: choose h(t) to maximize it
- derive · Signal power at t = T · G0 = GH, inverse transform, |g0(T)|²
- teach · White noise · R_w = (N0/2)δ, S_w = N0/2, N0 = kTe
- derive · Noise power at the filter output · S_N = (N0/2)|H|², E[n²] = ∫S_N df
- teach · The optimization problem · SNR as a functional of H
- teach · Schwarz inequality · statement and equality condition
- derive · Schwarz inequality (1/2) · expand ∫|φ1 − λφ2*|² ≥ 0
- derive · Schwarz inequality (2/2) · choose λ = c/b, equality case
- derive · Bound on the numerator · apply with φ1 = H, φ2 = G e^{j2πfT}
- derive · Maximum output SNR · bound 2E/N0, equality when H = kG*e^{−j2πfT}
- derive · Impulse response (1/2) · G*(f) = G(−f) for a real pulse
- derive · Impulse response (2/2) · h(t) = k g(T − t), the matched filter
- example · Filter matched to a ramp (1/3) · h(t) by reversal and shift
- example · Filter matched to a ramp (2/3) · output by the convolution integral, 0 ≤ t ≤ T
- example · Filter matched to a ramp (3/3) · peak A²T/3 equals the pulse energy, shape for T ≤ t ≤ 2T
- derive · Properties (1/2) · g0(T) = kE, E[n²] = k²N0E/2
- derive · Properties (2/2) · (SNR)o = 2E/N0, gain k cancels, E/N0 has no unit
- extra · Rectangular pulse · triangular output, numeric SNR in dB
- extra · A filter that is not matched · ramp into an integrator, 1.25 dB loss, below the bound
- extra · Same energy, same SNR · rectangle and ramp of equal energy
- summary · The matched filter

## 3 Matched-filter demodulator (S14–S18, N16–N17)

- opener · Matched-filter demodulator
- teach · One-dimensional signals · s_m(t) = s_m ψ(t), unit-energy ψ, polar NRZ points ±A√Tb
- derive · Output of the matched filter · signal and noise parts
- derive · Sampling at Tb · y = s_m + n
- figure · Matched-filter outputs for single bits · polar NRZ and Manchester
- example · A ten-bit sequence (1/2) · waveforms, noisy input and filter output
- example · A ten-bit sequence (2/2) · reading the bits from the samples
- extra · Numbers for polar NRZ · s_m, Eb and their units
- extra · Manchester basis · unit energy and the value at Tb/2
- summary · Matched-filter demodulator

## 4 Correlator demodulator (S19–S20, N17)

- opener · Correlator demodulator
- teach · Two receivers, one number · block diagrams
- derive · Correlator output · y(Tb) = s_m + n, same as the matched filter
- extra · Rectangular basis · the two outputs agree at every t (special case)
- extra · Ramp basis · the outputs differ before Tb and agree at Tb
- summary · Correlator demodulator

## 5 Probability of error (S21–S34, N18–N22)

- opener · Probability of error
- teach · The noise sample · y = s_m + n, mean of n
- derive · Variance of the noise sample (1/2) · double integral with R_w
- derive · Variance of the noise sample (2/2) · sifting, σ² = N0/2
- teach · Conditional densities · y ~ N(s_m, N0/2), figure
- teach · Decision device · threshold rule, two error events
- derive · Conditional error probabilities · tail integrals, figure
- derive · Average probability of error · total probability
- derive · Optimum threshold (1/3) · Leibniz rule from the fundamental theorem of calculus
- derive · Optimum threshold (2/3) · ratio of Gaussians, exponent algebra
- derive · Optimum threshold (3/3) · λ_opt, minimum check
- figure · Threshold and priors · three prior pairs
- teach · The Q-function · definition, figures
- derive · Properties of Q · symmetry, Φ, Chernoff bound
- derive · Tail of any Gaussian · P(Y > y) = Q((y − μ)/σ) by change of variable
- derive · Equal priors · λ = 0, Eb = A²Tb
- derive · Error given s0 · Q(√(2Eb/N0))
- derive · Error given s1 and the average · Pe = Q(√(2Eb/N0))
- figure · Error-probability curve · Pe against Eb/N0 in dB
- example · Unequal priors (1/3) · optimum threshold
- example · Unequal priors (2/3) · error given s0
- example · Unequal priors (3/3) · error given s1, average, comparison with λ = 0
- extra · Reading the curve · Pe at 0 dB and 10 dB
- extra · Required Eb/N0 · 9.59 dB for 10⁻⁵, received power
- extra · Limit cases · Eb/N0 → 0, Chernoff bound, extreme priors
- summary · Probability of error

## 6 Intersymbol interference (S35–S37, N23–N24)

- opener · Intersymbol interference
- teach · A band-limited channel · system diagram
- teach · Overall pulse shape · s(t), y(t), μp = g∗h∗c
- derive · Samples of the received signal · desired term, ISI, noise
- figure · How ISI forms · dispersion and overlap
- extra · A pulse with two side samples · best and worst sample values
- extra · ISI and noise together · Q(0.6/σ) against Q(1/σ)
- summary · Intersymbol interference

## 7 Eye diagram (S38–S41, N24, N27)

- opener · Eye diagram
- teach · Forming the eye · eight 3-bit patterns overlaid
- teach · Reading the eye · width, height, slope, zero-crossing spread
- figure · Roll-off and noise · eyes for α = 0, 0.5, 1, noise-free and noisy
- extra · Eye of the two-side-sample pulse · opening 0.6
- extra · Timing offset · worst-case ISI at 0.1 Tb for α = 0, 0.5, 1
- summary · Eye diagram

## 8 Nyquist criterion (S42–S43, N25)

- opener · Nyquist criterion for distortionless transmission
- teach · Time-domain condition · p(kTb) = δ_k gives zero ISI
- derive · Sampled pulse · impulse-train sampling recalled
- derive · Frequency-domain condition · Σ P(f − nRb) = Tb
- extra · Rectangular pulse · both forms checked at f = 0 and f = Rb/2
- extra · Triangular pulse · sum of shifted sinc² at f = Rb/2
- extra · A pulse that fails · P_δ(f) = 1 + 0.4cos(2πfTb)
- summary · Nyquist criterion

## 9 Ideal Nyquist channel (S44–S45, N25–N26)

- opener · Ideal Nyquist channel
- teach · Rectangular spectrum · P(f), Nyquist bandwidth, shifted copies tile
- derive · Sinc pulse · inverse transform, zeros at kTb
- teach · Why it is impractical · sharp edges, slow decay, timing
- extra · Bandwidth and bit rate · Rb = 2W
- extra · A small timing error · ISI sum grows without bound
- summary · Ideal Nyquist channel

## 10 Raised-cosine spectrum (S46–S48, N26–N27)

- opener · Raised-cosine spectrum
- teach · Definition · P(f) in three bands, roll-off factor
- teach · Bandwidth · B_T = (1 + α)W, excess bandwidth αW
- teach · The pulse · formula, figures, faster decay
- derive · Pulse derivation (1/4) · rectangle convolved with a half cosine
- derive · Pulse derivation (2/4) · the convolution gives P(f)
- derive · Pulse derivation (3/4) · product in time, integral of the cosine
- derive · Pulse derivation (4/4) · result
- derive · Nyquist check · copies add to Tb
- teach · Practical filters · FIR, square-root raised cosine at both ends
- extra · Bandwidth for a given rate · α = 0.25
- extra · Rate for a given bandwidth · α = 0, 0.6, 1
- extra · Special values · α = 1 at Tb/2, α = 0 reduces to sinc, SRRC at W
- summary · Raised-cosine spectrum
