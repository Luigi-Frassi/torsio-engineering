// Assembly preload and tightening torque of metric coarse-thread bolts by the method of VDI 2230 (2015 edition),
// as used by the fastener catalogues: preload at 90 % of the minimum yield strength Rp0.2 (ISO 898-1) under combined
// tension and thread torsion, then the torque that gives it. Hexagon head bolts ISO 4014/4017 (bearing diameter
// dw min) or socket head ISO 4762, clearance hole ISO 273 medium series, the same friction in the thread and under
// the head (µK = µG). No safety factor, no scatter of the tightening method (αA): these are maximum values.
// Checked against the Bossard tables F.053–F.054 (tests/torque_bossard.test.js). Pure functions, no DOM.

const VDI_SIZES = ['M4', 'M5', 'M6', 'M8', 'M10', 'M12', 'M14', 'M16', 'M18', 'M20', 'M22', 'M24', 'M27', 'M30', 'M33', 'M36', 'M39'];
// Coarse pitch P [mm] (ISO 261), clearance hole dh [mm] (ISO 273, medium), bearing diameter dw min [mm] (ISO 4017)
const VDI_PITCH = { M4: 0.7, M5: 0.8, M6: 1, M8: 1.25, M10: 1.5, M12: 1.75, M14: 2, M16: 2, M18: 2.5, M20: 2.5, M22: 2.5, M24: 3, M27: 3, M30: 3.5, M33: 3.5, M36: 4, M39: 4 };
const VDI_DH = { M4: 4.5, M5: 5.5, M6: 6.6, M8: 9, M10: 11, M12: 13.5, M14: 15.5, M16: 17.5, M18: 20, M20: 22, M22: 24, M24: 26, M27: 30, M30: 33, M33: 36, M36: 39, M39: 42 };
const VDI_DW = { M4: 5.88, M5: 6.88, M6: 8.88, M8: 11.63, M10: 14.63, M12: 16.63, M14: 19.37, M16: 22.49, M18: 25.34, M20: 28.19, M22: 31.71, M24: 33.61, M27: 38.0, M30: 42.75, M33: 46.55, M36: 51.11, M39: 55.86 };
const VDI_CLASSES = ['8.8', '10.9', '12.9'];

// Minimum yield strength Rp0.2 [MPa], ISO 898-1 (8.8: 640 up to M16, 660 above)
function vdiRp(cls, d) {
  if (cls === '8.8') return d <= 16 ? 640 : 660;
  return { '10.9': 940, '12.9': 1100 }[cls];
}

// Thread geometry [mm]: pitch diameter d2, minor diameter d3, stress diameter ds, stress area As [mm²]
function vdiThread(size) {
  const d = Number(String(size).slice(1)), P = VDI_PITCH[size];
  const d2 = d - 0.649519 * P, d3 = d - 1.226869 * P, ds = (d2 + d3) / 2;
  return { d, P, d2, d3, ds, As: Math.PI / 4 * ds * ds };
}

// Maximum assembly preload FM [N] and tightening torque MA [N·m] for a size, class and friction µ (µK = µG)
function vdiTightening(size, cls, mu, nu = 0.9) {
  const t = vdiThread(size);
  if (!VDI_PITCH[size] || !vdiRp(cls, t.d) || !(mu > 0)) return null;
  const k = 1.5 * t.d2 / t.ds * (t.P / (Math.PI * t.d2) + 1.155 * mu);
  const FM = t.As * nu * vdiRp(cls, t.d) / Math.sqrt(1 + 3 * k * k);
  const Dkm = (VDI_DW[size] + VDI_DH[size]) / 2;
  const MA = FM * (0.16 * t.P + 0.58 * t.d2 * mu + Dkm / 2 * mu) / 1000;
  return { FM, MA, As: t.As, d2: t.d2, Dkm };
}
