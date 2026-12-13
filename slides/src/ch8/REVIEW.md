# Chapter 8 deck — review record

Two outside models reviewed the deck read only: reviewer A (an OpenAI model) and reviewer B (a
Google model). Numbers are slide numbers in the deck. Every finding was checked by hand before it
was fixed or rejected.

## Round 1 (whole deck)

**Reviewer A** — fixed: 4, 5 (wording), 7 (layout), 8, 14 (wording), 21, 24, 26, 28, 29, 35, 37,
38, 44, 47, 48, 49, 51, 53, 55, 59, 61, 67, 69, 70, 71, 73, 76–81, 85, 86, 87, 88, 89, 91, 94, 95,
97, 99, 100, 101, 103, 104, 106, 108, 109, 112, 113, 114, 118. Missing source content added: the
test signal row and the noisy single-bit column of the matched-filter grid, the oscilloscope
readings slide, the SNR 10/30/50 dB eye grid, the passband / transition band / stopband names.

Rejected:

- 5 — "a sample of ideal white noise is ill-defined": the deck keeps the standard undergraduate
  model; only the PSD wording changed.
- 16 — admissibility of H(f): too fine for this course.
- 17, 19 — "almost everywhere" and the φ₂ = 0 case: measure theory beyond the course (the zero
  function case was later added in the final audit).
- 27 — complex k: k is taken real on slide 21, so slide 27 holds.
- 58 — 0 < P(sₘ) < 1: implied by two possible symbols.
- 93 — "almost every f": P(f) is defined for |f| < W on slide 99.
- 111 — the b = ±a special cases: they occur only at t = ±1/(4αW), which slide 112 covers.

**Reviewer B** — fixed: 8, 21, 23, 33, 43, 49, 61, 76, 81, 85, 95, 103, 109; the same missing
content as above. Resolved another way: 4 (T_b undefined) — T_b is now defined on slide 4 instead
of relabelling the ticks.

## Round 2 (changed slides only)

**Reviewer A** — all 9 fixed: 28, 29, 37, 53, 69, 70, 86, 100, 118.
**Reviewer B** — all 6 fixed: 28, 29, 53, 85, 86, 109.

## Final audit (every slide against both sources)

**Reviewer A** — fixed: 17 and 19 (equality condition and the zero function in the Schwarz
inequality), 69 and 70 (rounding of the Q arguments, side note), 90, 109 (value of the raised
cosine at the band edge for α = 0), 114 (side note). Noted only, no change: 14 (ideal white noise,
a modelling remark), 87 (the α = 0 noise-free eye shape cannot be checked against the source
picture), 89 (long sums, correct when checked by hand).

**Reviewer B** — no slide errors; one cosmetic remark on slide 69 (3 vs 4 decimals), already
covered by the reviewer A fix.

Source errors found in this audit are listed in `NOTE_ERRORS.md`.
