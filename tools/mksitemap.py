#!/usr/bin/env python3
# Writes sitemap.xml with every public page and its <lastmod> (date of the last commit that changed the page;
# today if it has changes not yet committed). Google ignores changefreq and priority, but uses lastmod.
# Run last, after mklang.py, mkguides.py and mkfits.py: python3 tools/mksitemap.py
import os, subprocess, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://torsio.app'
# Only the pages we want Google to look at first (10/12/2026: the domain has little trust and Google leaves most
# pages "discovered, not indexed"; a short sitemap concentrates the crawl). The other pages stay online and linked.
STATIC = ['index.html', 'it/index.html', 'metodo.html', 'it/metodo.html']
GUIDES = ['shaft-calculator', 'bolted-joint-calculator', 'frame-truss-calculator', 'gear-calculator', 'iso-fits-calculator',
          'it/dimensionamento-albero', 'it/calcolo-bulloni', 'it/calcolo-telaio-traliccio', 'it/calcolo-ruote-dentate',
          'it/tolleranze-accoppiamenti-iso', 'machine-design-calculation-mistakes', 'it/errori-esercizi-costruzione-di-macchine']
FITS_IT = ['h7-g6', 'h7-h6', 'h7-k6', 'h7-p6', 'h7-f7', 'h7-s6']   # the most searched fits, Italian pages only

def files():
    return list(STATIC) + [g + '/index.html' for g in GUIDES] + [f'it/accoppiamenti/{f}/index.html' for f in FITS_IT]

def url(f):
    if f == 'index.html': return SITE + '/'
    return SITE + '/' + (f[:-len('index.html')] if f.endswith('/index.html') else f)

def lastmod(f):
    git = lambda *a: subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True).stdout.strip()
    if git('status', '--porcelain', '--', f): return datetime.date.today().isoformat()
    # Cosmetic commits (logo, styles) do not count as a change of content: message starting with "Logo:" or holding [no-lastmod]
    return git('log', '-1', '--format=%cs', '--invert-grep', '--grep=^Logo:', '--grep=\\[no-lastmod\\]', '--', f) or datetime.date.today().isoformat()

if __name__ == '__main__':
    fs = files()
    missing = [f for f in fs if not os.path.exists(os.path.join(ROOT, f))]
    assert not missing, missing
    body = ''.join(f'  <url><loc>{url(f)}</loc><lastmod>{lastmod(f)}</lastmod></url>\n' for f in fs)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n')
    print(len(fs), 'URLs in sitemap.xml')
