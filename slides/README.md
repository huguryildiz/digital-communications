# EE 413 lecture slides

These are the sources of the EE 413 · Digital Communications lecture slides. Each chapter of the course (7 to 10) has one deck, except Chapter 9, which has two (9A and 9B). The decks are published as Claude Slides artifacts. A one-slide index deck links to all of them.

The published artifact is the copy students open. This folder is the master copy: change a slide here, rebuild, and publish a new version of the same artifact so that its link stays the same.

[CHAPTER_MAP.md](CHAPTER_MAP.md) says which source pages belong to each chapter.

## Layout

| Path | What it holds |
| --- | --- |
| `src/chN/part*.body.html` | The slides of one chapter, split into parts that join in name order (`part01`, `part02`, …) |
| `src/cN.figs.js` | Figure code for one chapter (optional) |
| `src/chN/PLAN.md`, `src/chN/DECK.md` | The slide plan of a chapter, and the link and version of its published deck |
| `src/tedu.head.html`, `src/*.css.html` | Fonts and the shared look (light, hybrid pen colours, academic style) |
| `src/tedu-logo.png` | University logo used on the covers |
| `assemble.py`, `inline.py`, `template_*.html` | Join a chapter into one HTML deck and inline its assets |
| `toprint.py`, `prev.sh`, `sheet.sh`, `shot.sh` | Render a deck to PDF, contact sheets or single-slide screenshots for checking |
| `conv/build_slides.py` | Convert a built HTML deck into the files of a Claude Slides artifact |
| `hub/project/` | The index deck: `deck.json`, `deck.css` and its single slide |

`inline.py` takes KaTeX from `../build/src/`, so a built page needs no network for the mathematics.

Generated files (`out/`, `src/cN.body.html`) are not tracked. The `NOTE_ERRORS.md` files, which list errors found in the course sources, are kept locally and not tracked.

## Scope

A deck transfers the course's own lecture notes into this format. Errors in the notes are corrected and logged in `NOTE_ERRORS.md`, and figures are redrawn. A deck adds no worked example, derivation, proof or topic that the notes do not contain; a result the notes state without proof stays without proof. A notes page is split over several slides only when it does not fit on one.

Each chapter meets two targets, measured again after every change to its deck:

- Content: at least 75 % of the content slides (all slides except the cover, contents, section openers and summaries) have a direct counterpart on a notes page.
- Coverage: every notes page in the chapter's range has at least one slide.

## Writing rules

The sources under `../source/` and the handwritten notes are private. Write every slide in your own words and redraw every figure. Copy no sentence, table or image from a source or from the textbook.

The decks write symbols as the course site does. One difference is deliberate: a vector carries an overbar in the decks ($\bar s$), as in the handwritten notes, and is bold on the course site ($\mathbf s$). Both mean the same vector; do not align them.

The deck title is `EE 413 · Ch. N · <Title>`. The footer is `EE 413 · Digital Communications`. The logo is on the cover only.

## Build one chapter

Run from this folder. Replace `7` with the chapter.

```bash
cat src/tedu.head.html src/light.css.html src/hybrid.css.html src/acad.css.html src/ch7/part*.body.html > src/c7.body.html
python3 assemble.py src/c7 "EE 413 · Ch. 7"
python3 inline.py out/c7.html
./prev.sh c7
python3 conv/build_slides.py out/c7_slides --deck out/c7.html --title "EE 413 · Ch. 7 · <Title>" --prefix c7 --svgpath --theme tedu --light --acad --foot "EE 413 · Digital Communications"
```

`prev.sh` prints the deck to PDF in a temporary folder; `./sheet.sh c7 1 9` then makes a 3×3 contact sheet of slides 1 to 9. Check for overflow below y ≈ 950, overlapping boxes, KaTeX errors and unreadable figures. `./shot.sh out/c7.html 3` takes a screenshot of one slide.

`build_slides.py` writes `project/deck.json`, `project/deck.css` and `project/slides/*.html` under the output folder, and the drawings as SVG files. Publish only the files that changed, in patch mode, to the existing artifact. A deck holds at most 512 files.

The drawings land in `svg/`, but slides refer to them as `project/ds/figs/assets/<name>.svg`: copy them there before publishing. The source cover has no logo; upload `src/tedu-logo.png` to the artifact and add it (`<img src="/_blob/<id>">`, top right) to the converted cover slide each time it is republished.

A transient Chrome failure in `build_slides.py` goes away on a retry.
