// Data for the printable tightening torque chart (tools/mktorque.py), from modules/core/torque-core.js.
const fs = require('fs'), path = require('path'), vm = require('vm');
const ctx = { Math, Number, String }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'modules', 'core', 'torque-core.js'), 'utf8'), ctx);
console.log(JSON.stringify(vm.runInContext(`(() => {
  const MU = [0.08, 0.10, 0.12, 0.14];
  return { mu: MU, classes: VDI_CLASSES, rows: VDI_SIZES.map(s => { const t = vdiThread(s);
    return { size: s, P: t.P, As: t.As, Dkm: (VDI_DW[s] + VDI_DH[s]) / 2,
             v: MU.map(m => VDI_CLASSES.map(c => { const r = vdiTightening(s, c, m); return [r.FM / 1000, r.MA]; })) }; }) };
})()`, ctx)));
