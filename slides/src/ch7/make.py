"""Write the Chapter 7 part files and PLAN.md from the section modules.
Run from slides/: python3 src/ch7/make.py"""
import importlib, pathlib, re, sys
here = pathlib.Path(__file__).parent
sys.path.insert(0, str(here))
import json, lib                                             # lib collects the display maths
mods = [m for m in ('sec_a', 'sec_b', 'sec_c', 'sec_d') if (here / f'{m}.py').exists()]
slides = []
for name in mods:
    slides += importlib.import_module(name).build()
for f in here.glob('part*.body.html'):
    f.unlink()                                              # old parts
# split into parts at each section opener
parts, cur = [], []
for s in slides:
    if 'class="slide dark"' in s and 'class="op-n"' in s and cur:
        parts.append(cur); cur = []
    cur.append(s)
parts.append(cur)
for i, p in enumerate(parts):
    (here / f'part{i+1:02d}.body.html').write_text(''.join(p))
# PLAN.md: one line per slide (kind, title, what the student learns)
rows = []
for k, s in enumerate(slides, 1):
    cls = re.search(r'class="slide ?([a-z ]*)"', s).group(1)
    kind = 'cover' if 'cover' in cls else 'opener' if 'op-n' in s else 'summary' if '<h2>Summary' in s else 'example' if 'tint' in cls else 'teaching'
    t = re.search(r'<h2>(.*?)</h2>', s) or re.search(r'class="op-t"[^>]*>(.*?)</p>', s) or re.search(r'class="cv-t"[^>]*>(.*?)</p>', s)
    sub = re.search(r'class="st">(.*?)</p>', s)
    a = re.search(r'<aside>(.*?)</aside>', s, re.S).group(1)
    learn = a.split('Learns:')[1].strip() if 'Learns:' in a else ''
    if not learn and kind == 'example':                      # the questions this slide answers
        qs = re.findall(r'<p class="q on">(.*?)</p>', s, re.S)
        learn = 'Worked solution: ' + '; '.join(re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', q)).strip() for q in qs)
    elif not learn and kind == 'opener':
        learn = 'Start of the section.'
    elif not learn and kind == 'summary':
        learn = 'The key results of the section, one per card, and one common mistake.'
    title = re.sub('<[^>]+>', '', t.group(1)) + (f' · {re.sub("<[^>]+>", "", sub.group(1))}' if sub else '')
    rows.append(f'| {k} | {kind} | {title} | {learn} |')
(here / 'PLAN.md').write_text('# Chapter 7 · slide plan\n\nOne row per slide, in deck order. Kind: cover, opener, teaching, example or summary.\n\n'
                              '| # | Kind | Title | What the student learns |\n| --- | --- | --- | --- |\n' + '\n'.join(rows) + '\n')
(here / 'tex_all.json').write_text(json.dumps(sorted(set(lib.TEX_ALL)), ensure_ascii=False))   # display maths, for tex_check.js
print(len(slides), 'slides in', len(parts), 'parts')
