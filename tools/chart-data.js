// Data for the printable ISO 286 chart (tools/mkchart.py): upper / lower deviations of the most used hole and
// shaft classes on every ISO 286 range up to 500 mm (intermediate ranges included), from modules/core/fits-core.js.
const fs = require('fs'), path = require('path'), vm = require('vm');
const ctx = { Math }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'modules', 'core', 'fits-core.js'), 'utf8'), ctx);
const HOLES = ['C11', 'D9', 'D10', 'E9', 'F7', 'F8', 'G6', 'G7', 'H6', 'H7', 'H8', 'H9', 'H10', 'H11', 'JS6', 'JS7', 'K6', 'K7', 'M7', 'N7', 'P7', 'R7', 'S7'];
const SHAFTS = ['c11', 'd9', 'd10', 'e8', 'e9', 'f6', 'f7', 'g6', 'h5', 'h6', 'h7', 'h8', 'h9', 'h11', 'js6', 'k6', 'm6', 'n6', 'p6', 'r6', 's6'];
console.log(JSON.stringify(vm.runInContext(`(() => {
  const H = ${JSON.stringify(HOLES)}, S = ${JSON.stringify(SHAFTS)};
  const rows = ISO_SUBSTEPS.map((max, i) => ({ min: i ? ISO_SUBSTEPS[i - 1] : 0, max }));
  const dev = (cls, max) => { const p = parseTolClass(cls), st = findIsoStep(max);
    if (cls[0] === cls[0].toUpperCase()) { const d = holeDeviations(st, p.letter, p.grade); return [d.ES, d.EI]; }
    const d = shaftDeviations(st, p.letter, p.grade); return [d.es, d.ei]; };
  return { rows, holes: H, shafts: S,
           hole: rows.map(r => H.map(c => dev(c, r.max))), shaft: rows.map(r => S.map(c => dev(c, r.max))) };
})()`, ctx)));
