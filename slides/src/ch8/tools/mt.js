// Turn display formulas that conv.js can set as text into inline text lines. Usage: node mt.js conv.js part.html...
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8');
const a = src.indexOf('const esc'), b = src.indexOf('/* ---------- DOM classification');
const code = src.slice(a, src.indexOf('\n', a)) + '\n' + src.slice(src.indexOf('const GR'), b) + '\nmodule.exports=tex2u;';
const m = {exports: {}}; new Function('module', code)(m); const tex2u = m.exports;
const unesc = t => t.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
let tot = 0, conv = 0;
for (const f of process.argv.slice(3)) {
  let s = fs.readFileSync(f, 'utf8');
  s = s.replace(/<div class="M( f)?" style="font-size:(\d+)px;margin:[^"]*">([^<]*)<\/div>/g, (all, fr, fs_, tex) => {
    tot++; let r = null; try { r = tex2u(unesc(tex)); } catch (e) {}
    if (r == null) return all; conv++;
    return `<p class="Mt${fr || ''}" style="font-size:${fs_}px;margin:0;text-align:left;line-height:1.5;white-space:nowrap"><span class="m">${tex}</span></p>`;
  });
  if (process.env.WRITE) fs.writeFileSync(f, s);
}
console.log(conv, 'of', tot, 'convertible');
