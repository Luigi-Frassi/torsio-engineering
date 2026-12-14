#!/usr/bin/env python3
# Printable ISO 286 fits chart, A4 landscape, one page of hole classes and one of shaft classes:
#   samples/iso-286-fits-chart-en.pdf   samples/iso-286-fits-chart-it.pdf
# The numbers come from modules/core/fits-core.js through tools/chart-data.js (needs node), the same code as the
# calculator. No HTML page is published: the PDF is made from a temporary page with Playwright (Chromium).
# Run from anywhere: python3 tools/mkchart.py
import json, os, subprocess, sys, threading, functools, http.server, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkguides import ROOT, GEAR, updated, datetxt

D = json.loads(subprocess.run(['node', os.path.join(ROOT, 'tools', 'chart-data.js')], capture_output=True, text=True, check=True).stdout)
UPD = updated('tools/mkchart.py', 'tools/chart-data.js', 'modules/core/fits-core.js')
OUT = {'en': 'samples/iso-286-fits-chart-en.pdf', 'it': 'samples/iso-286-fits-chart-it.pdf'}

T = {
 'en': dict(title='ISO 286 fits chart', holes='Hole tolerance classes', shafts='Shaft tolerance classes', size='Size [mm]',
            over='over', upto='to', unit='Upper / lower deviation in µm (1 µm = 0.001 mm), ISO 286-2, sizes from 1 to 500 mm. Holes in capitals, shafts in lower case.',
            hint='Most used: hole basis H7 with g6 (running), h6 (sliding), k6 (keyed hub), p6 (press fit). Any other class, size or fit:',
            src='Computed by Torsio Engineering with the same code as the calculator. Checked cell by cell against an independent printed table (JIS B 0401, same values as ISO 286-2: 1,226 values, all equal). For critical parts check against the standard.',
            page='Page', of='of', upd='Updated'),
 'it': dict(title='Tabella ISO 286 degli accoppiamenti', holes='Classi di tolleranza dei fori', shafts='Classi di tolleranza degli alberi', size='Diametro [mm]',
            over='oltre', upto='a', unit='Scostamento superiore / inferiore in µm (1 µm = 0,001 mm), ISO 286-2, diametri da 1 a 500 mm. Fori in maiuscolo, alberi in minuscolo.',
            hint='I più usati: foro base H7 con g6 (rotante), h6 (scorrevole), k6 (mozzo con linguetta), p6 (forzato). Per qualsiasi altra classe, diametro o accoppiamento:',
            src='Calcolata da Torsio Engineering con lo stesso codice del calcolatore. Confrontata cella per cella con una tabella stampata indipendente (JIS B 0401, stessi valori della ISO 286-2: 1226 valori, tutti uguali). Per i pezzi critici verifica sulla norma.',
            page='Pagina', of='di', upd='Aggiornata il')}
LINK = {'en': 'torsio.app/iso-fits-calculator', 'it': 'torsio.app/it/tolleranze-accoppiamenti-iso'}
MARK = {'H7', 'h6'}   # columns shaded

def n(v, lang):
    t = f'{v:+g}' if v else '0'
    t = t.replace('-', '−')
    return t.replace('.', ',') if lang == 'it' else t

def cell(hi, lo, lang):
    if hi == -lo and hi: return f'<td class="js">±{n(hi, lang)[1:]}</td>'
    return f'<td><b>{n(hi, lang)}</b><i>{n(lo, lang)}</i></td>'

def sheet(kind, lang, no):
    t = T[lang]; names = D['holes'] if kind == 'hole' else D['shafts']; vals = D[kind]
    head = f'<th class="sz">{t["size"]}</th>' + ''.join(f'<th{" class=m" if c in MARK else ""}>{c}</th>' for c in names)
    body = ''
    for r, row in zip(D['rows'], vals):
        lab = f'≤ {r["max"]}' if r['min'] == 0 else f'{r["min"]}–{r["max"]}'
        cells = ''.join(cell(hi, lo, lang).replace('<td', '<td class="m"', 1) if c in MARK and hi != -lo else cell(hi, lo, lang)
                        for c, (hi, lo) in zip(names, row))
        body += f'<tr><th class="sz">{lab}</th>{cells}</tr>'
    return f'''<section class="sheet">
  <header><div class="brand"><img src="/vendor/brand/torsio-mark.svg" alt=""><span class="wm">T{GEAR}rsio</span><span class="eng">Engineering</span></div>
    <div class="ttl"><h1>{t["title"]}</h1><h2>{t["holes"] if kind == "hole" else t["shafts"]}</h2></div></header>
  <p class="unit">{t["unit"]}</p>
  <table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>
  <footer><p>{t["hint"]} <b class="nw">{LINK[lang]}</b></p><p class="src">{t["src"]}</p>
    <p class="pg">{t["upd"]} {datetxt(UPD, lang)} · {t["page"]} {no} {t["of"]} 2</p></footer>
</section>'''

CSS = '''
@page { size: A4 landscape; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; color: #22211f; font-family: "Archivo", Arial, sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.sheet { width: 297mm; height: 210mm; padding: 9mm 10mm 7mm; display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }
.sheet:last-child { page-break-after: auto; }
header { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2px solid #22211f; padding-bottom: 2.2mm; }
.brand { display: flex; align-items: center; gap: 2mm; }
.brand img { width: 7mm; height: 7mm; }
.wm { font-weight: 800; font-size: 15pt; letter-spacing: -0.01em; display: inline-flex; align-items: center; }
.wm .gear-o { width: 0.62em; height: 0.62em; margin: 0 0.015em 0 0.05em; position: relative; top: 0.01em; }
.eng { color: #5b5750; font-size: 10pt; margin-left: 0.5mm; }
.ttl { text-align: right; }
h1 { font-size: 15pt; margin: 0; font-weight: 800; font-stretch: 92%; }
h2 { font-size: 10pt; margin: 0.6mm 0 0; font-weight: 500; color: #21497f; }
.unit { font-size: 7.6pt; color: #5b5750; margin: 1.6mm 0 1.6mm; }
table { width: 100%; border-collapse: collapse; table-layout: fixed; font-family: "IBM Plex Mono", monospace; font-size: 6.9pt; font-variant-numeric: tabular-nums; flex: 1; }
th, td { border: 0.25mm solid #d6d1c6; text-align: center; padding: 0 0.4mm; line-height: 1.12; }
thead th { font-family: "Archivo", Arial, sans-serif; font-weight: 800; font-size: 8.6pt; background: #22211f; color: #fff; border-color: #22211f; height: 6mm; }
thead th.m { background: #21497f; border-color: #21497f; }
th.sz { width: 15mm; text-align: left; padding-left: 1.2mm; font-family: "Archivo", Arial, sans-serif; }
tbody th.sz { font-weight: 600; font-size: 7.4pt; background: #f1efea; }
tbody tr:nth-child(even) td { background: #faf9f6; }
tbody tr:nth-child(even) td.m, td.m { background: #eaf0f7; }
td b, td i { display: block; font-weight: 500; font-style: normal; }
td i { color: #5b5750; }
td.js { color: #22211f; }
footer { margin-top: 2mm; font-size: 7.4pt; color: #22211f; display: grid; grid-template-columns: 1fr auto; column-gap: 6mm; }
footer p { margin: 0.4mm 0 0; } .nw { white-space: nowrap; }
footer .src { color: #5b5750; grid-column: 1; }
footer .pg { grid-column: 2; grid-row: 1 / span 2; align-self: end; color: #5b5750; white-space: nowrap; }
'''

def html(lang):
    return f'''<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"><title>{T[lang]["title"]} — Torsio</title>
<link rel="stylesheet" href="/vendor/fonts/fonts.css"><style>{CSS}</style></head>
<body>{sheet("hole", lang, 1)}{sheet("shaft", lang, 2)}</body></html>'''

def main():
    from playwright.sync_api import sync_playwright
    tmp = tempfile.mkdtemp()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    handler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for lang in ('en', 'it'):
            name = f'_chart-{lang}.html'
            src = os.path.join(ROOT, name)          # served from the repo root for the fonts, deleted right after
            open(src, 'w').write(html(lang))
            try:
                pg.goto(f'http://127.0.0.1:{port}/{name}'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
                pg.pdf(path=os.path.join(ROOT, OUT[lang]), prefer_css_page_size=True, print_background=True)
                if '--png' in sys.argv:
                    pg.set_viewport_size({'width': 1123, 'height': 794 * 2}); pg.screenshot(path=os.path.join(tmp, f'chart-{lang}.png'), full_page=True)
            finally:
                os.remove(src)
            print(OUT[lang])
        b.close()
    srv.shutdown()
    if '--png' in sys.argv: print(tmp)

if __name__ == '__main__':
    main()
