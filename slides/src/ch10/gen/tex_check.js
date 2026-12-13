// Marks which display formulas conv.js can render as text. Usage: node tex_check.js conv.js tex_all.json tex_ok.json
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8');
const a = src.indexOf('const esc'), b = src.indexOf('/* ---------- DOM classification');
const start = src.indexOf('const SUB');
const code = src.slice(a, src.indexOf('\n', a)) + '\n' + src.slice(src.indexOf('const GR'), b) + '\nmodule.exports=tex2u;';
const m = {exports: {}}; new Function('module', code)(m);
const tex2u = m.exports;
const list = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const out = {}; for (const t of list) { let r = null; try { r = tex2u(t); } catch (e) {} out[t] = r != null; }
fs.writeFileSync(process.argv[4], JSON.stringify(out, null, 0));
console.log(Object.values(out).filter(x => x).length, 'of', list.length, 'convertible');
