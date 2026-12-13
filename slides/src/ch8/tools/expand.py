"""Expand shorthand tokens in a chapter part file, in place: @H{sec|title|sub}, @OP{n|title|chip;chip}, @EX{label}, @SOL{label}."""
import re, sys
CRUMB = 'EE 413 &nbsp;|&nbsp; Ch. 8 &nbsp;|&nbsp; Baseband Transmission of Digital Signals'
RULE = '<svg class="rule" width="1664" height="8" aria-label="Title rule"><rect y="3" width="1664" height="2" fill="#D5D9E6"/><rect width="180" height="8" fill="#C8102E"/></svg>'
BOOK = '<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#1C2A5E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-label="Open book icon" style="flex:none"><path d="M3 5.5C5.5 4.5 8.5 4.5 12 6c3.5-1.5 6.5-1.5 9-.5V19c-2.5-1-5.5-1-9 .5-3.5-1.5-6.5-1.5-9-.5z"/><path d="M12 6v13.5"/></svg>'
CHECK = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#C8102E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-label="Check icon"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/></svg>'
def H(m):
    p = m.group(1).split('|')
    sub = f'<p class="st">{p[2]}</p>' if len(p) > 2 and p[2] else ''
    return f'<div class="hd"><div class="crumb"><p>{CRUMB}</p><p class="eb">{p[0]}</p></div><h2>{p[1]}</h2>{sub}{RULE}</div>'
def OP(m):
    n, t, chips = m.group(1).split('|')
    gv = ''.join(f'<span class="gv">{c}</span>' for c in chips.split(';'))
    return (f'<div class="hd"><p class="eb" style="display:none">{t}</p></div>\n <div style="flex:1;display:grid;grid-template-columns:1fr auto;align-items:center">\n  <div>\n'
            f'   <p class="op-eb">CHAPTER 8 &nbsp;•&nbsp; Baseband Transmission of Digital Signals</p>\n'
            f'   <svg width="180" height="8" aria-label="Accent rule" style="display:block;margin:36px 0 48px"><rect width="180" height="8" fill="#C8102E"/></svg>\n'
            f'   <p class="op-n">Section {n}</p>\n   <p class="op-t" style="margin-top:20px">{t}</p>\n   <div class="gvs" style="margin-top:44px">{gv}</div>\n  </div>\n  <p class="bignum">{n}</p>\n </div>')
for f in sys.argv[1:]:
    s = open(f).read()
    s = re.sub(r'@H\{([^}]*)\}', H, s)
    s = re.sub(r'@OP\{([^}]*)\}', OP, s)
    s = re.sub(r'@EX\{([^}]*)\}', lambda m: f'<div class="ph">{BOOK}<p class="gt">{m.group(1)}</p></div>', s)
    s = re.sub(r'@SOL\{([^}]*)\}', lambda m: f'<div class="srow">{CHECK}<p>{m.group(1)}</p></div>', s)
    open(f, 'w').write(s)
