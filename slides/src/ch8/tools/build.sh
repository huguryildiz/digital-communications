#!/bin/sh
# build chapter 8 deck and preview PDF
cd "$(dirname "$0")/../../.."
python3 src/ch8/tools/expand.py src/ch8/part*.body.html
cat src/tedu.head.html src/light.css.html src/hybrid.css.html src/acad.css.html src/ch8/part*.body.html > src/c8.body.html
python3 assemble.py src/c8 "EE 413 · Ch. 8 · Baseband Transmission of Digital Signals" >/dev/null
python3 inline.py out/c8.html >/dev/null
./prev.sh c8
