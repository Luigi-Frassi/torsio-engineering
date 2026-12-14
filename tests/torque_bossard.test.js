// External check of modules/core/torque-core.js (VDI 2230 preload and tightening torque) against an independent
// printed table: Bossard F.053–F.054 (VDI 2230, 2015 edition), transcribed into tests/data/bossard-f053-f054.json.
// A value passes when it equals the printed one within the printed precision (half of its last digit) plus 1 % (rounding of the head data in the catalogue).
// Run: node tests/torque_bossard.test.js
const fs = require('fs'), path = require('path'), vm = require('vm');
const ctx = { Math, Number, String }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'modules', 'core', 'torque-core.js'), 'utf8'), ctx);
const { cells } = JSON.parse(fs.readFileSync(path.join(__dirname, 'data', 'bossard-f053-f054.json'), 'utf8'));
const calc = vm.runInContext('vdiTightening', ctx);
// Printed value that does not follow its own row: M4 10.9 at µ 0.12 reads 4.6 N·m between 3.9 (µ 0.10) and 4.8
// (µ 0.14), while 12.9 in the same row is 5.1 (×1.17 → 4.4). The formula gives 4.35.
const MISPRINT = { 'M4|0.12|10.9|MA': 4.6 };
const half = v => { const s = String(v), dec = s.includes('.') ? s.split('.')[1].length : 0; return 0.5 * Math.pow(10, -dec) + 1e-9; };
const ok = (x, ref) => Math.abs(x - ref) <= half(ref) + 0.01 * ref;
let n = 0, bad = 0, skipped = 0;
for (const [size, mu, cls, FMref, MAref] of cells) {
  const r = calc(size, cls, mu), FM = r.FM / 1000;
  for (const [what, x, ref] of [['FM', FM, FMref], ['MA', r.MA, MAref]]) {
    if (MISPRINT[`${size}|${mu}|${cls}|${what}`] === ref) { skipped++; continue; }
    n++;
    if (!ok(x, ref)) { bad++; console.log(`DIFF ${size} ${cls} µ ${mu} ${what}: Bossard ${ref}, Torsio ${x.toFixed(2)}`); }
  }
}
console.log(`${n - bad}/${n} valori uguali alla tabella Bossard (VDI 2230), ${skipped} refuso del catalogo escluso`);
process.exit(bad ? 1 : 0);
