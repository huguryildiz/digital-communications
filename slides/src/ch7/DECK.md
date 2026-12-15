# EE 413 · Ch. 7 · The Transition from Analog to Digital

Published Claude Slides deck for this chapter.

| Field | Value |
| --- | --- |
| Slug | `8b81f833-907a-440d-bf49-a5c28fa3df0b` |
| Version | `1797366263-5056` |
| URL | https://claude.ai/artifact/JEAeMK4KaoSAZ3mV9MxvpS |
| Slides | 121 |
| Files | 463 (deck.json, deck.css, 121 slide pages, 340 drawings) |
| Logo | asset `/_blob/da93029f345467838365f3a15f978e87`, cover only |

## How it is built

1. `python3 src/ch7/make.py` (from `slides/`) writes the nine `part0N.body.html` files and
   `PLAN.md` from `sec_a.py`–`sec_d.py`, and lists every display formula in `tex_all.json`.
   When formulas change, run
   `node src/ch10/gen/tex_check.js conv/conv.js src/ch7/tex_all.json src/ch7/tex_ok.json`
   and run `make.py` again: formulas `conv.js` can set as text stay text, the rest become
   drawings (this keeps the deck under the 512-file limit).
2. The shared pipeline in `slides/` concatenates the parts into `src/c7.body.html`, assembles and
   inlines `out/c7.html`.
3. `conv/build_slides.py` converts `out/c7.html` into the Claude Slides files in
   `out/c7_slides/`; the drawings are copied from `svg/` to `project/ds/figs/assets/`.
4. The cover gets the logo as an `<img>` pointing at the logo asset, then the files are published
   in patch batches of at most 256 files.

Source errors found while building the deck are listed in `NOTE_ERRORS.md`.
