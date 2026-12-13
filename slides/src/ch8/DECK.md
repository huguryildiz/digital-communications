# EE 413 · Ch. 8 · Baseband Transmission of Digital Signals

Published Claude Slides deck for this chapter.

| Field | Value |
| --- | --- |
| Slug | `f727e814-e075-4d51-869f-d0ec943a3bec` |
| Version | `1797176878-9a56` |
| URL | https://claude.ai/artifact/XX9pPPNNM1KwezAwc47Gpj |
| Slides | 119 |
| Files | 510 (deck.json, deck.css, 119 slide pages, 389 drawings) |
| Logo | asset `/_blob/9d35eb00a4f6259961a99a200b6bf361`, cover only |

## How it is built

1. `sh src/ch8/tools/build.sh` (from anywhere) expands the shorthand tokens in the four
   `part0N.body.html` files with `tools/expand.py`, concatenates them into `src/c8.body.html`,
   assembles and inlines `out/c8.html`, and writes the preview PDF. The figures come from
   `src/c8.figs.js`.
2. `conv/build_slides.py out/c8_slides --deck out/c8.html --prefix c8 --svgpath --theme tedu
   --light --acad --foot "EE 413 · Digital Communications"` (with the chapter title as `--title`)
   converts the deck into the Claude Slides files in `out/c8_slides/`. Chrome sometimes exits
   early; run it again.
3. The cover gets the logo as an `<img>` pointing at the logo asset, then the files are published
   in patch batches of at most 256 files.

## Staying under the 512-file limit

Every display formula and every figure that `conv.js` cannot set as text becomes one drawing.
Two measures keep the deck under the limit:

- Display formulas that `conv.js` can set as text are written as `<p class="Mt">` text lines.
  `tools/mt.js` did this rewrite once in the part files
  (`WRITE=1 node src/ch8/tools/mt.js conv/conv.js src/ch8/part*.body.html` from `slides/`);
  run it again after adding new display formulas.
- Related figures share one outer `<svg>` with nested `<svg>` panels (the eye-diagram grid, the
  NRZ/Manchester sequences, the raised-cosine pair), so each group is one drawing.

Source errors found while building the deck are listed in `NOTE_ERRORS.md`.
