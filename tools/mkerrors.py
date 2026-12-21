#!/usr/bin/env python3
# "The most common mistakes in machine design exercises": the slips that the 544 test cases found in Luigi's own
# hand solutions, grouped by kind, with what they change and how to catch them. One page per language:
#   /it/errori-esercizi-costruzione-di-macchine/   /machine-design-calculation-mistakes/
# Run after mkguides.py: python3 tools/mkerrors.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkguides import STYLE, GEAR, L, SITE, TALLY, ROOT, updated, updline

PATH = {'en': 'machine-design-calculation-mistakes/', 'it': 'it/errori-esercizi-costruzione-di-macchine/'}
PUB = '2026-12-06'
UPD = updated('tools/mkerrors.py')

# (title, items [(exercise, what happened, effect)], how to catch it, link [(text, href)])
GROUPS = {
 'it': [
  ('Reazioni vincolari con i bracci sbagliati', [
    ('Albero, 14 giugno 2005', 'Reazioni dei cuscinetti calcolate con i bracci sbagliati.', 'R<sub>C</sub> = 14 859 N invece di 18 810 N (−21 %). Il cuscinetto 6009 resta comunque adeguato.'),
    ('Albero, 7 gennaio 2005', 'Reazioni sbagliate, insieme a due coefficienti (vedi sotto).', 'Cambia la conclusione: con i valori giusti il cuscinetto 61902 non basta.'),
    ('Albero, 4 febbraio 2019 (variante)', 'Nel momento verticale in C il contributo della reazione in A è sottratto invece che sommato.', 'M<sub>f</sub> in C vale circa 1920 N·m, non 1160. Il diametro scelto regge lo stesso.')],
   'Prima di andare avanti controlla l\'equilibrio: la somma delle reazioni deve uguagliare la somma dei carichi, e il momento attorno a un cuscinetto deve dare l\'altra reazione. Agli appoggi di estremità il momento flettente deve tornare a zero.',
   [('Guida al dimensionamento degli alberi', '/it/dimensionamento-albero/')]),
  ('Coefficienti letti dai diagrammi, o ricopiati male', [
    ('Albero, 9 dicembre 2002', 'Coefficiente b₂ dichiarato 0,85 ma usato 0,78 nel conto.', 'Risultato diverso da quello dichiarato: chi rilegge non può capire quale dei due valori è giusto.'),
    ('Albero, 13 gennaio 2006', 'Coefficiente b₁ scritto 0,76 ma usato 0,83.', 'Il coefficiente di sicurezza a fatica cambia secondo quale dei due valori è giusto: va scelto uno e usato sempre.'),
    ('Albero, 7 gennaio 2005', 'b₂ = 0,97 invece di 0,87, e 1/1,5 scritto 0,7 invece di 0,67.', 'Insieme alle reazioni sbagliate cambia la scelta del cuscinetto.'),
    ('Albero, 11 gennaio 2010', 'K<sub>t</sub> letto alto sul diagramma.', 'Compensa per caso un altro errore (M<sub>f</sub> in C calcolato con 0,68·M<sub>t</sub> invece di 0,72·M<sub>t</sub>): risultato quasi giusto per due errori opposti.'),
    ('Ruote dentate, più temi', 'Fattore di Lewis y letto un po\' basso: 0,32 a z = 18, dove il diagramma dà 0,341.', 'La tensione di Lewis viene sovrastimata di circa il 7 %: errore dal lato della sicurezza, ma il dimensionamento esce più pesante.')],
   'Scrivi il valore letto accanto al punto del diagramma e da lì in poi riusa sempre quello. Un valore scritto in un passaggio e uno diverso usato nel successivo è la svista più frequente di tutta la raccolta.',
   [('Guida al dimensionamento degli alberi', '/it/dimensionamento-albero/'), ('Guida al calcolo delle ruote dentate', '/it/calcolo-ruote-dentate/')]),
  ('Conti e trascrizioni', [
    ('Ruote dentate, 5 febbraio 2019', 'Potenza ricavata 85 kW.', 'Con i dati del tema vale 95,5 kW.'),
    ('Ruote dentate, 6 febbraio 2018', 'Momento massimo a Lewis 4250 N·m.', 'Con y = 0,38 viene 4750 N·m.'),
    ('Albero, 13 gennaio 2006', 'Momento motore 234 N·m.', 'Con potenza e giri del tema vale 224 N·m.'),
    ('Albero, 11 aprile 2003', 'Nel momento verticale in B c\'è 0,0133 al posto di 0,0183.', '161 invece di 163 N·m: effetto trascurabile.'),
    ('Albero, 20 settembre 2004', 'M<sub>f</sub> in C (caso I) scritto 379,5 invece di 479,5 N·m.', 'Nessun effetto: la sezione critica è un\'altra.'),
    ('Albero, 18 gennaio 2023 (Manson)', 'Usato 0,25 invece di 1 − 0,74 = 0,26.', '182 946 cicli (406,5 h) invece di 188 600 (419 h).'),
    ('Albero, 11 gennaio 2010', 'Conversione della durata in ore.', '427·10⁶ giri a 210 giri/min sono 33 900 h.')],
   'Calcola subito M = P/ω e tienilo in evidenza per tutto il tema. A ogni risultato chiediti se l\'ordine di grandezza è plausibile e, per le durate, rifai la conversione giri → ore in una riga a parte.',
   [('Prova il tema dell\'11 aprile 2003 nel calcolatore', '/app.html?demo=shaftExam&lang=it')]),
  ('La grandezza sbagliata nella formula giusta', [
    ('Albero, 9 dicembre 2002', 'Nel termine di torsione della retta di Goodman usato σ<sub>s</sub> (snervamento) al posto di σ<sub>R</sub> (rottura).', 'La parte media della sollecitazione pesa più del dovuto.'),
    ('Bulloni, 24 febbraio 2005', 'Attrito sotto la testa con il diametro medio (D<sub>c</sub> + d<sub>nocciolo</sub>)/2 invece di (D<sub>c</sub> + d)/2, e fattore del filetto arrotondato.', 'Coppia di serraggio 505 N·m invece di 495.'),
    ('Giunto a flange con 16 viti M14', 'Nella parte con il carico esterno il carico è diviso per 10 viti invece che per 16.', 'Precarico 41 208 N invece di 40 812 N (con anche il fattore 0,21 al posto di 0,214).'),
    ('Morsa, 2 febbraio 2015', 'Forza nella vite calcolata come 80 MPa × area della vite (33 238 N).', 'La forza da usare è quella di serraggio sul pezzo: 80 000 N.')],
   'Prima di sostituire i numeri chiediti cosa rappresenta ogni simbolo nel disegno: quante viti ci sono, di quale diametro si parla, quale tensione limite va in quale termine.',
   [('Guida al dimensionamento dei bulloni', '/it/calcolo-bulloni/'), ('Prova il giunto a flange del 2 febbraio 2021', '/app.html?demo=boltsExam&lang=it')]),
  ('Dati che non tornano tra loro', [
    ('Bulloni, coperchio di un serbatoio', 'Area equivalente e rapporto delle rigidezze non coerenti con i dati (1,33·10⁻³ m² contro 1,95·10⁻³ m²).', 'I risultati finali (P<sub>am</sub> = 86 858 N, p = 4,9 MPa) sono comunque corretti.')],
   'Quando un passaggio intermedio non torna ma il risultato sì, segnalo: all\'orale è meglio saper spiegare da dove viene ogni numero.',
   []),
 ],
 'en': [
  ('Bearing reactions with the wrong lever arms', [
    ('Shaft, 14 June 2005', 'Bearing reactions computed with the wrong lever arms.', 'R<sub>C</sub> = 14 859 N instead of 18 810 N (−21 %). The 6009 bearing is still adequate.'),
    ('Shaft, 7 January 2005', 'Wrong reactions, together with two factors (see below).', 'The conclusion changes: with the right values the 61902 bearing is not enough.'),
    ('Shaft, 4 February 2019 (variant)', 'In the vertical moment at C the contribution of reaction A is subtracted instead of added.', 'M<sub>b</sub> at C is about 1920 N·m, not 1160. The chosen diameter still holds.')],
   'Check equilibrium before going on: the reactions must add up to the loads, and the moment about one bearing must give the other reaction. At end supports the bending moment must go back to zero.',
   [('Shaft design guide', '/shaft-calculator/')]),
  ('Factors read from charts, or copied wrong', [
    ('Shaft, 9 December 2002', 'Factor b₂ stated as 0.85 but 0.78 used in the calculation.', 'The result differs from the stated one: a reader cannot tell which of the two values is right.'),
    ('Shaft, 13 January 2006', 'Factor b₁ written 0.76 but 0.83 used.', 'The fatigue safety factor depends on which of the two values is right: pick one and always use it.'),
    ('Shaft, 7 January 2005', 'b₂ = 0.97 instead of 0.87, and 1/1.5 written as 0.7 instead of 0.67.', 'Together with the wrong reactions, the bearing choice changes.'),
    ('Shaft, 11 January 2010', 'K<sub>t</sub> read high on the chart.', 'It happens to cancel another slip (M<sub>b</sub> at C computed with 0.68·M<sub>t</sub> instead of 0.72·M<sub>t</sub>): an almost right result from two opposite mistakes.'),
    ('Gears, several exams', 'Lewis factor y read slightly low: 0.32 at z = 18, where the chart gives 0.341.', 'The Lewis stress is overestimated by about 7 %: on the safe side, but the design comes out heavier.')],
   'Write the value you read next to the point on the chart and reuse exactly that from then on. A value written in one step and a different one used in the next is the most frequent slip of the whole set.',
   [('Shaft design guide', '/shaft-calculator/'), ('Gear calculator guide', '/gear-calculator/')]),
  ('Arithmetic and copying', [
    ('Gears, 5 February 2019', 'Power worked out as 85 kW.', 'With the exam data it is 95.5 kW.'),
    ('Gears, 6 February 2018', 'Maximum torque from Lewis 4250 N·m.', 'With y = 0.38 it is 4750 N·m.'),
    ('Shaft, 13 January 2006', 'Motor torque 234 N·m.', 'With the power and speed of the exam it is 224 N·m.'),
    ('Shaft, 11 April 2003', 'In the vertical moment at B, 0.0133 instead of 0.0183.', '161 instead of 163 N·m: negligible.'),
    ('Shaft, 20 September 2004', 'M<sub>b</sub> at C (case I) written 379.5 instead of 479.5 N·m.', 'No effect: the critical section is another one.'),
    ('Shaft, 18 January 2023 (Manson)', '0.25 used instead of 1 − 0.74 = 0.26.', '182 946 cycles (406.5 h) instead of 188 600 (419 h).'),
    ('Shaft, 11 January 2010', 'Life converted into hours.', '427·10⁶ revolutions at 210 rpm are 33 900 h.')],
   'Work out M = P/ω first and keep it in sight for the whole problem. At every result ask whether the order of magnitude makes sense and, for life, redo the revolutions → hours conversion on a separate line.',
   [('Try the 11 April 2003 exam in the calculator', '/app.html?demo=shaftExam&lang=en')]),
  ('The wrong quantity in the right formula', [
    ('Shaft, 9 December 2002', 'In the torsion term of the Goodman line, σ<sub>y</sub> (yield) used instead of σ<sub>UTS</sub> (ultimate).', 'The mean stress counts more than it should.'),
    ('Bolts, 24 February 2005', 'Under-head friction with the mean diameter (D<sub>c</sub> + d<sub>core</sub>)/2 instead of (D<sub>c</sub> + d)/2, and a rounded thread factor.', 'Tightening torque 505 N·m instead of 495.'),
    ('Flange joint with 16 M14 bolts', 'In the part with the external load, the load is divided by 10 bolts instead of 16.', 'Preload 41 208 N instead of 40 812 N (with the factor 0.21 instead of 0.214 too).'),
    ('Vise, 2 February 2015', 'Screw force computed as 80 MPa × screw area (33 238 N).', 'The force to use is the clamping force on the part: 80 000 N.')],
   'Before putting numbers in, ask what each symbol stands for in the drawing: how many bolts there are, which diameter it is, which limit stress goes into which term.',
   [('Bolted joint guide', '/bolted-joint-calculator/'), ('Try the flange coupling of 2 February 2021', '/app.html?demo=boltsExam&lang=en')]),
  ('Data that do not agree with each other', [
    ('Bolts, pressure vessel cover', 'Equivalent area and stiffness ratio not consistent with the data (1.33·10⁻³ m² against 1.95·10⁻³ m²).', 'The final results (P<sub>am</sub> = 86 858 N, p = 4.9 MPa) are still right.')],
   'When an intermediate step does not add up but the result does, note it: at the oral exam it is better to be able to explain where every number comes from.',
   []),
 ]}

TXT = {
 'it': dict(title='Gli errori più comuni negli esercizi di Costruzione di Macchine (e come trovarli)',
   desc='Sviste vere trovate in 16 esercizi rifacendo al calcolatore i miei esercizi svolti di Costruzione di Macchine: reazioni con i bracci sbagliati, coefficienti letti dai diagrammi, conti, formule con la grandezza sbagliata. Cosa cambiano e come accorgersene.',
   meta='Sviste vere trovate in 16 esercizi svolti di Costruzione di Macchine: bracci sbagliati, coefficienti letti male, conti. Cosa cambiano e come accorgersene.',   # search results snippet, up to 155 characters
   h1='Gli errori più comuni negli esercizi di Costruzione di Macchine',
   lead='Per controllare Torsio ho rifatto al calcolatore i temi d\'esame e gli esercizi che avevo risolto a mano: alberi, ruote dentate, bulloni. Il confronto ha trovato <b>sviste in 16 delle mie soluzioni</b>. Sono gli errori tipici di chi prepara l\'esame, quindi li ho raccolti qui: cosa è successo, quanto cambia il risultato e il controllo che l\'avrebbe evitato.',
   by='Luigi Frassi', pub='Pubblicato il', sumH='In breve',
   summary=['In un caso la svista <b>ribalta la conclusione</b>: il cuscinetto scelto non basta (7 gennaio 2005). Negli altri il risultato si sposta poco, fino a circa il 20 %, o per niente.',
            'Le sviste più frequenti non sono di teoria ma di <b>trascrizione</b>: un valore letto in un passaggio e un altro usato nel successivo.',
            'Due errori opposti possono dare un risultato quasi giusto (11 gennaio 2010): un risultato che torna non dimostra che il procedimento sia giusto.'],
   colEx='Esercizio', colWhat='Cosa è successo', colEff='Cosa cambia', check='Come accorgersene',
   listH='Controlli da fare prima di consegnare',
   checklist=['Equilibrio: somma delle reazioni = somma dei carichi; momento nullo agli appoggi di estremità.',
              'Coppia: M = P/ω calcolata una volta e riusata.',
              'Coefficienti: ogni valore letto da un diagramma scritto una volta sola e riusato identico.',
              'Simboli: quante viti, quale diametro, quale tensione limite in quale termine.',
              'Ordini di grandezza e unità, in particolare nella conversione giri → ore.'],
   toolH='Controllare un esercizio con Torsio',
   tool='Torsio rifà lo stesso procedimento del corso e scrive una relazione in PDF con ogni formula e i numeri sostituiti. Confrontandola riga per riga con la tua soluzione trovi il primo passaggio in cui i numeri divergono. Gratuito, senza registrazione.',
   method='Come sono stati trovati: i 544 casi di prova del calcolatore, descritti nella pagina del metodo.',
   open='Apri il calcolatore', methodlink='Metodo e validazione'),
 'en': dict(title='The most common mistakes in machine design exercises (and how to catch them)',
   desc='Real slips found in 16 exercises by re-solving my machine design exercises with a calculator: reactions with the wrong lever arms, factors read from charts, arithmetic, the wrong quantity in a formula. What they change and how to catch them.',
   meta='Real slips found in 16 solved machine design exercises: wrong lever arms, misread chart factors, arithmetic. What they change and how to catch them.',   # search results snippet, up to 155 characters
   h1='The most common mistakes in machine design exercises',
   lead='To check Torsio I re-solved with the calculator the exam problems and exercises I had solved by hand: shafts, gears, bolted joints. The comparison found <b>slips in 16 of my own solutions</b>. They are the typical mistakes made while preparing the exam, so here they are: what happened, how much the result changes, and the check that would have caught it.',
   by='Luigi Frassi', pub='Published on', sumH='In short',
   summary=['In one case the slip <b>overturns the conclusion</b>: the chosen bearing is not enough (7 January 2005). In the others the result moves a little, up to about 20 %, or not at all.',
            'The most frequent slips are not about theory but <b>copying</b>: one value read in a step and another used in the next.',
            'Two opposite mistakes can give an almost right result (11 January 2010): a result that matches does not prove the method is right.'],
   colEx='Exercise', colWhat='What happened', colEff='What it changes', check='How to catch it',
   listH='Checks before handing in',
   checklist=['Equilibrium: reactions add up to the loads; zero moment at end supports.',
              'Torque: M = P/ω worked out once and reused.',
              'Factors: every value read from a chart written once and reused exactly.',
              'Symbols: how many bolts, which diameter, which limit stress in which term.',
              'Orders of magnitude and units, especially in the revolutions → hours conversion.'],
   toolH='Checking an exercise with Torsio',
   tool='Torsio follows the same method as the course and writes a PDF report with every formula and the numbers substituted. Comparing it line by line with your solution, you find the first step where the numbers part ways. Free, no sign-up.',
   method='How they were found: the 544 test cases of the calculator, described on the method page.',
   open='Open the calculator', methodlink='Method and validation'),
}

def mkpage(lang):
    d, t, en = TXT[lang], L[lang], lang == 'en'
    url, alt = SITE + '/' + PATH[lang], SITE + '/' + PATH['it' if en else 'en']
    home, meth = ('/' if en else '/it/'), ('/metodo.html' if en else '/it/metodo.html')
    app = f'/app.html?lang={lang}'
    secs = ''
    for i, (h, items, chk, links) in enumerate(GROUPS[lang], 1):
        rows = ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in items)
        lk = ' · '.join(f'<a href="{u}">{x} →</a>' for x, u in links)
        secs += (f'<section><div class="wrap"><h2>{i}. {h}</h2><div class="scroll"><table class="err"><thead><tr><th>{d["colEx"]}</th><th>{d["colWhat"]}</th><th>{d["colEff"]}</th></tr></thead>'
                 f'<tbody>{rows}</tbody></table></div><div class="chk"><b>{d["check"]}</b><p>{chk}</p></div>' + (f'<p>{lk}</p>' if lk else '') + '</div></section>')
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': d['h1'], 'description': d['desc'], 'inLanguage': lang, 'url': url,
          'author': {'@type': 'Person', 'name': 'Luigi Frassi'}, 'publisher': {'@type': 'Organization', 'name': 'Torsio Engineering', 'url': SITE},
          'datePublished': PUB, 'dateModified': max(PUB, UPD.isoformat()), 'image': SITE + '/vendor/brand/og-image.png'}
    from mkguides import datetxt
    import datetime
    pub = datetxt(datetime.date.fromisoformat(PUB), lang)
    h = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{d['title']} — Torsio</title>
  <meta name="description" content="{d['meta']}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="{lang}" href="{url}">
  <link rel="alternate" hreflang="{'it' if en else 'en'}" href="{alt}">
  <link rel="alternate" hreflang="x-default" href="{SITE}/{PATH['en']}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Torsio Engineering">
  <meta property="og:title" content="{d['title']}">
  <meta property="og:description" content="{d['desc']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/vendor/brand/og-image.png">
  <meta property="og:locale" content="{'en_US' if en else 'it_IT'}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/vendor/brand/torsio-mark.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta name="theme-color" content="#f1efea">
  <link rel="stylesheet" href="/vendor/fonts/fonts.css">
{STYLE}    .err {{ width: 100%; max-width: 62rem; border-collapse: collapse; background: var(--sheet); border: 1px solid var(--line); font-size: 15px; }}
    .err th, .err td {{ text-align: left; vertical-align: top; padding: 10px 12px; border-bottom: 1px solid var(--line); }}
    .err thead th {{ font-weight: 700; border-bottom: 2px solid var(--ink); }}
    .err tbody th {{ font-weight: 500; color: var(--ink-2); width: 22%; }} .err td:last-child {{ color: var(--blue); }}
    .chk {{ max-width: var(--measure); margin-top: 16px; padding: 14px 16px; border-left: 3px solid #e8b321; background: var(--sheet); }}
    .chk p {{ margin: 6px 0 0; }}
    .byline {{ font-size: 14px; color: var(--ink-2); margin-top: 14px; }}
    @media (max-width: 760px) {{ .err {{ min-width: 640px; }} }}
  </style>
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="guide">
  <div class="wrap">
    <div class="top">
      <a class="brand" href="{home}"><img src="/vendor/brand/torsio-mark.svg" alt=""><b><span class="wm-sr">Torsio</span><span aria-hidden="true">T{GEAR}rsio</span></b><span>Engineering</span></a>
      <nav class="nav" aria-label="{'Navigation' if en else 'Navigazione'}">
        <span class="links"><a href="{home}">{t['home']}</a><a href="{meth}">{t['method']}</a><a href="/{PATH['it' if en else 'en']}" hreflang="{'it' if en else 'en'}">{t['langname']}</a></span>
        <a class="btn go small" href="{app}">{t['open']}</a>
      </nav>
    </div>
    <header class="page-head">
      <h1>{d['h1']}</h1>
      <p class="lead">{d['lead']}</p>
      <p class="byline">{d['by']} · {d['pub']} <time datetime="{PUB}">{pub}</time></p>
      {updline(UPD, lang) if UPD > datetime.date.fromisoformat(PUB) else ''}
    </header>
  </div>
  <section><div class="wrap"><h2>{d['sumH']}</h2><ul>{''.join(f'<li>{x}</li>' for x in d['summary'])}</ul></div></section>
  {secs}
  <section><div class="wrap"><h2>{d['listH']}</h2><ol style="max-width:var(--measure);padding-left:22px">{''.join(f'<li style="margin-bottom:6px">{x}</li>' for x in d['checklist'])}</ol></div></section>
  <section><div class="wrap"><h2>{d['toolH']}</h2><p>{d['tool']}</p><div class="acts"><a class="btn go" href="{app}">{d['open']} →</a><a class="btn plain" href="{meth}">{d['methodlink']}</a></div>
    <p class="muted" style="margin-top:16px">{d['method']}</p></div></section>
  <div class="wrap">
    <footer>
      <span>Torsio Engineering · {t['by']}</span>
      <span><a href="{meth}">{t['method']}</a> · <a href="{'/novita.html' if en else '/it/novita.html'}">{t['news']}</a> · <a href="{'/privacy.html' if en else '/it/privacy.html'}">{t['privacy']}</a> · <a href="{TALLY}?module=contact&lang={lang}" target="_blank" rel="noopener">{t['contact']}</a> · <a href="mailto:info@torsio.app">info@torsio.app</a> · <a href="https://github.com/Luigi-Frassi/torsio-engineering" target="_blank" rel="noopener">{t['src']}</a></span>
    </footer>
  </div>
  <script>try {{ localStorage.setItem('torsioLang', '{lang}'); }} catch (e) {{ /* private mode */ }}</script>
  <script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
  <script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''
    out = os.path.join(ROOT, PATH[lang], 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(h)
    return PATH[lang]

if __name__ == '__main__':
    print(mkpage('en'), mkpage('it'))
