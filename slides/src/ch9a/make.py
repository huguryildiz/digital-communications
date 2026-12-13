"""Write the Chapter 9A slide parts: python3 make.py (from this folder)."""
import importlib, pathlib, sys
here = pathlib.Path(__file__).parent
sys.path.insert(0, str(here))
for k, mod in enumerate(['p1', 'p2', 'p3', 'p4'], 1):
    if not (here / f'{mod}.py').exists():
        continue
    slides = importlib.import_module(mod).build()
    (here / f'part{k:02d}.body.html').write_text('\n'.join(slides))
    print(f'part{k:02d}: {len(slides)} slides')
