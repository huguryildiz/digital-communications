"""Write slides/src/ch10/part0N.body.html from the part modules. Run: python3 build.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import lib, p1
parts = [p1]
try:
    import p2; parts.append(p2)
    import p3; parts.append(p3)
except ImportError:
    pass
out = pathlib.Path(__file__).resolve().parent.parent
for k, p in enumerate(parts, 1):
    lib.SLIDES.clear()
    p.build()
    (out / f'part{k:02d}.body.html').write_text('\n'.join(lib.SLIDES))
    print(f'part{k:02d}', len(lib.SLIDES), 'slides')
import json
(out / 'gen' / 'tex_all.json').write_text(json.dumps(sorted(set(lib.TEX_ALL))))
