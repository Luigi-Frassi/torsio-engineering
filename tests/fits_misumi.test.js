// External check of the ISO 286 tables of modules/core/fits-core.js against an independent printed table:
// MISUMI technical data, "Tolleranza di dimensione per accoppiamenti di uso comune" (JIS B 0401-2:1998, same values
// as ISO 286-2), transcribed from the PDF into tests/data/misumi-jis-b0401.json (classes Torsio supports only).
// Run: node tests/fits_misumi.test.js
const fs = require('fs'), path = require('path'), vm = require('vm');
const ctx = { Math }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'modules', 'core', 'fits-core.js'), 'utf8'), ctx);
const { cells } = JSON.parse(fs.readFileSync(path.join(__dirname, 'data', 'misumi-jis-b0401.json'), 'utf8'));
const dev = vm.runInContext(`(cls, max) => { const p = parseTolClass(cls), st = findIsoStep(max);
  if (cls[0] === cls[0].toUpperCase()) { const d = holeDeviations(st, p.letter, p.grade); return [d.ES, d.EI]; }
  const d = shaftDeviations(st, p.letter, p.grade); return [d.es, d.ei]; }`, ctx);
let bad = 0;
for (const [cls, max, up, lo] of cells) {
  const [a, b] = dev(cls, max);
  if (a !== up || b !== lo) { bad++; console.log(`DIFF ${cls} fino a ${max} mm: tabella ${up}/${lo}, Torsio ${a}/${b}`); }
}
console.log(`${cells.length - bad}/${cells.length} valori uguali alla tabella JIS B 0401 (Misumi)`);
process.exit(bad ? 1 : 0);
