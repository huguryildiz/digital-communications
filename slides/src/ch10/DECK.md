# EE 413 · Ch. 10 · An Introduction to Information Theory

Published Claude Slides deck for this chapter.

| Field | Value |
| --- | --- |
| Slug | `6d639176-7160-41d5-942b-5a07c7b09798` |
| Version | `1797191003-da8c` |
| URL | https://claude.ai/artifact/EWTHJd6TJ1jWrx5J5VN8fy |
| Slides | 134 |
| Files | 449 (deck.json, deck.css, 134 slide pages, 313 drawings) |
| Logo | asset `/_blob/9ab1a62ce6c87549857b0937afa2842a`, cover only |

## How it is built

1. `python3 gen/build.py` writes the three `part0N.body.html` files from `gen/p1.py`–`gen/p3.py`
   and lists every display formula in `gen/tex_all.json`. When formulas change, run
   `node src/ch10/gen/tex_check.js conv/conv.js src/ch10/gen/tex_all.json src/ch10/gen/tex_ok.json`
   from `slides/` and build again: formulas `conv.js` can set as text stay text, the rest become
   drawings (this keeps the deck under the 512-file limit).
2. The shared pipeline in `slides/` concatenates them into `src/c10.body.html`, assembles and
   inlines `out/c10.html`.
3. `conv/build_slides.py` converts `out/c10.html` into the Claude Slides files in
   `out/c10_slides/`.
4. The cover gets the logo as an `<img>` pointing at the logo asset, then the files are published
   in patch batches of at most 256 files.

Source errors found while building the deck are listed in `NOTE_ERRORS.md`.
