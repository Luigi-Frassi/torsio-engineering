#!/usr/bin/env python3
# Printable tightening torque chart (VDI 2230), A4 landscape, page 1 tightening torques, page 2 assembly preloads:
#   samples/tightening-torque-chart-en.pdf   samples/tightening-torque-chart-it.pdf
# Numbers from modules/core/torque-core.js through tools/torque-data.js (needs node), checked against the Bossard
# tables F.053–F.054 by tests/torque_bossard.test.js. Run from anywhere: python3 tools/mktorque.py
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkguides import ROOT, GEAR, updated, datetxt
from mkchart import CSS, render_pdfs

D = json.loads(subprocess.run(['node', os.path.join(ROOT, 'tools', 'torque-data.js')], capture_output=True, text=True, check=True).stdout)
UPD = updated('tools/mktorque.py', 'tools/torque-data.js', 'modules/core/torque-core.js')
OUT = {'en': 'samples/tightening-torque-chart-en.pdf', 'it': 'samples/tightening-torque-chart-it.pdf'}
LINK = {'en': 'torsio.app/bolted-joint-calculator', 'it': 'torsio.app/it/calcolo-bulloni'}

T = {
 'en': dict(title='Tightening torque chart', p1='Maximum tightening torque M<sub>A</sub> [N·m]', p2='Maximum assembly preload F<sub>M</sub> [kN]',
            size='Thread', pitch='P [mm]', area='A<sub>s</sub> [mm²]', mu='Friction µ<sub>K</sub> = µ<sub>G</sub> =', cls='class',
            unit='Metric coarse thread, VDI 2230 (2015): preload at 90 % of the minimum yield strength R<sub>p0.2</sub> (ISO 898-1) under tension and thread torsion, then the torque that gives it. '
                 'Hexagon head ISO 4014/4017 or socket head ISO 4762, clearance hole ISO 273 medium, same friction in the thread and under the head.',
            how='Pick the column of the <b>lowest friction that can occur</b> (first assembly, lubricated or coated parts): a torque taken from too high a friction overloads the bolt. '
                'These are maximum values with no safety factor: with a torque wrench the real preload can be as low as F<sub>M</sub>/α<sub>A</sub> (α<sub>A</sub> ≈ 1.6–2).',
            note='Preload at another value: M<sub>A</sub> scales with F<sub>M</sub> in the same row. Not for stainless steel, reduced-head or flanged bolts, studs or fine threads.',
            src='Computed by Torsio Engineering with the VDI 2230 formulas. Checked cell by cell against the Bossard tables F.053–F.054 (407 values: largest gap 1 %, 2 % on M4 where the catalogue prints one decimal; one misprint in the catalogue, M4 10.9 µ 0.12). '
                'Torsio\'s bolted joint calculator uses the textbook method: same torque within 2 % for the same preload, but the preload is sized for the joint.',
            page='Page', of='of', upd='Updated', hint='Calculator, preload and number of bolts:'),
 'it': dict(title='Tabella delle coppie di serraggio', p1='Coppia di serraggio massima M<sub>A</sub> [N·m]', p2='Precarico massimo di montaggio F<sub>M</sub> [kN]',
            size='Filetto', pitch='P [mm]', area='A<sub>s</sub> [mm²]', mu='Attrito µ<sub>K</sub> = µ<sub>G</sub> =', cls='classe',
            unit='Filettatura metrica a passo grosso, VDI 2230 (2015): precarico al 90 % dello snervamento minimo R<sub>p0,2</sub> (ISO 898-1) con trazione e torsione del filetto, poi la coppia che lo dà. '
                 'Vite a testa esagonale ISO 4014/4017 o cilindrica ISO 4762, foro di passaggio ISO 273 serie media, stesso attrito nel filetto e sotto la testa.',
            how='Scegli la colonna del <b>più basso attrito che può presentarsi</b> (primo montaggio, pezzi lubrificati o rivestiti): una coppia presa da un attrito troppo alto sovraccarica la vite. '
                'Sono valori massimi senza coefficiente di sicurezza: con una chiave dinamometrica il precarico reale può scendere fino a F<sub>M</sub>/α<sub>A</sub> (α<sub>A</sub> ≈ 1,6–2).',
            note='Per un precarico diverso, M<sub>A</sub> è proporzionale a F<sub>M</sub> sulla stessa riga. Non vale per viti inox, a testa ribassata o flangiate, prigionieri e passo fine.',
            src='Calcolata da Torsio Engineering con le formule della VDI 2230. Confrontata cella per cella con le tabelle Bossard F.053–F.054 (407 valori: scarto massimo 1 %, 2 % sull\'M4 dove il catalogo stampa un decimale; un refuso nel catalogo, M4 10.9 µ 0,12). '
                'Il calcolatore dei bulloni di Torsio usa il metodo del corso: a parità di precarico la coppia coincide entro il 2 %, ma il precarico è dimensionato sul giunto.',
            page='Pagina', of='di', upd='Aggiornata il', hint='Calcolatore, precarico e numero di viti:')}

def fmt(v, lang):
    t = f'{v:.1f}' if v < 100 else f'{v:.0f}'
    return t.replace('.', ',') if lang == 'it' else t

def sheet(which, lang, no):
    t = T[lang]; k = 1 if which == 'MA' else 0
    mus = [f'{m:.2f}'.replace('.', ',' if lang == 'it' else '.') for m in D['mu']]
    h1 = f'<th class="sz" rowspan="2">{t["size"]}</th><th class="ex" rowspan="2">{t["pitch"]}</th><th class="ex" rowspan="2">{t["area"]}</th>' + \
         ''.join(f'<th colspan="3" class="mu">µ = {m}</th>' for i, m in enumerate(mus))
    h2 = ''.join(f'<th class="{"gs" if j == 0 else ""}">{c}</th>' for i in range(len(mus)) for j, c in enumerate(D['classes']))
    body = ''
    for r in D['rows']:
        cells = ''.join(f'<td class="{"gs" if j == 0 else ""}">{fmt(r["v"][i][j][k], lang)}</td>'
                        for i in range(len(mus)) for j in range(len(D['classes'])))
        body += f'<tr><th class="sz">{r["size"]}</th><td class="ex">{fmt(r["P"], lang) if r["P"] < 1 else (f"{r["P"]:g}".replace(".", ",") if lang == "it" else f"{r["P"]:g}")}</td><td class="ex">{fmt(r["As"], lang)}</td>{cells}</tr>'
    return f'''<section class="sheet">
  <header><div class="brand"><img src="/vendor/brand/torsio-mark.svg" alt=""><span class="wm">T{GEAR}rsio</span><span class="eng">Engineering</span></div>
    <div class="ttl"><h1>{t["title"]}</h1><h2>{t["p1"] if which == "MA" else t["p2"]}</h2></div></header>
  <p class="unit">{t["unit"]}</p>
  <table class="tq"><thead><tr>{h1}</tr><tr>{h2}</tr></thead><tbody>{body}</tbody></table>
  <div class="how"><p>{t["how"]}</p><p>{t["note"]}</p></div>
  <footer><p>{t["hint"]} <b class="nw">{LINK[lang]}</b></p><p class="src">{t["src"]}</p>
    <p class="pg">{t["upd"]} {datetxt(UPD, lang)} · {t["page"]} {no} {t["of"]} 2</p></footer>
</section>'''

EXTRA = '''
table.tq { font-size: 8.4pt; flex: 0 0 auto; }
table.tq td, table.tq tbody th { height: 6.55mm; }
table.tq thead th { height: 5.2mm; font-size: 8pt; }
table.tq thead tr:first-child th.mu { font-size: 8.6pt; }
table.tq th.ex, table.tq td.ex { width: 13mm; color: #5b5750; font-family: "IBM Plex Mono", monospace; }
table.tq thead th.ex { color: #fff; font-family: "Archivo", Arial, sans-serif; font-size: 7.4pt; }
table.tq .gs { border-left: 0.6mm solid #22211f; }
table.tq thead .gs { border-left-color: #fff; }
.how { margin-top: 2.4mm; font-size: 8pt; border-left: 1.2mm solid #e8b321; padding: 1mm 0 1mm 3mm; background: #fbfaf7; }
.how p { margin: 0.6mm 0; }
'''

def html(lang):
    return f'''<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"><title>{T[lang]["title"]} — Torsio</title>
<link rel="stylesheet" href="/vendor/fonts/fonts.css"><style>{CSS}{EXTRA}</style></head>
<body>{sheet("MA", lang, 1)}{sheet("FM", lang, 2)}</body></html>'''

if __name__ == '__main__':
    render_pdfs([(html(lang), OUT[lang]) for lang in ('en', 'it')])
