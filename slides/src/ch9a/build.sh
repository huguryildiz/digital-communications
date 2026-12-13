#!/bin/sh
# Rebuild the Chapter 9A deck: ./build.sh [convert]   (run from slides/src/ch9a)
set -e
cd "$(dirname "$0")"; python3 make.py
cd ../..
cat src/tedu.head.html src/light.css.html src/hybrid.css.html src/acad.css.html src/ch9a/part*.body.html > src/c9a.body.html
python3 assemble.py src/c9a "EE 413 · Ch. 9A" >/dev/null
python3 inline.py out/c9a.html >/dev/null
./prev.sh c9a
if [ "$1" = convert ]; then
 rm -rf out/c9a_slides
 python3 conv/build_slides.py out/c9a_slides --deck out/c9a.html --title "EE 413 · Ch. 9A · Signal Space and Optimum Receivers" --prefix c9a --svgpath --theme tedu --light --acad --foot "EE 413 · Digital Communications" || \
 python3 conv/build_slides.py out/c9a_slides --deck out/c9a.html --title "EE 413 · Ch. 9A · Signal Space and Optimum Receivers" --prefix c9a --svgpath --theme tedu --light --acad --foot "EE 413 · Digital Communications"
 echo "slides: $(ls out/c9a_slides/project/slides | wc -l)  drawings used: $(grep -oh 'project/ds/figs/assets/[0-9a-f]*\.svg' out/c9a_slides/project/slides/*.html | sort -u | wc -l)"
fi
