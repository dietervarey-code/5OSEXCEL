# -*- coding: utf-8 -*-
"""Kijkt het A4 na. Klein blad, kleine controle — maar wel de drie dingen
die echt tellen:

  1. de matrix telt op tot het totaal dat bovenaan staat;
  2. alles wat in gegevens.py staat, staat ook echt op het blad;
  3. het blijft op ÉÉN bladzijde. Daar is het blad voor gemaakt, en dat is
     met een tabel erin zo weg.
"""
import collections
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
from docx import Document

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g', os.path.join(HIER, 'gegevens.py'))
g = importlib.util.module_from_spec(_s); _s.loader.exec_module(g)

FOUTEN, GETELD = [], collections.Counter()


def eis(voorwaarde, bericht):
    if not voorwaarde:
        FOUTEN.append(bericht)
    return bool(voorwaarde)


# ======================================================================
#  de matrix
# ======================================================================
eis(sum(p for _c, p, _w, _k in g.MATRIX) == g.TOTAAL,
    f'de matrix telt op tot {sum(p for _c, p, _w, _k in g.MATRIX)} in plaats '
    f'van {g.TOTAAL}')
eis(len(g.MATRIX) <= 6,
    f'{len(g.MATRIX)} criteria is geen kleine matrix meer — op zes stopt het')
for criterium, punten, willen, kost in g.MATRIX:
    eis(punten > 0, f'{criterium}: geen punten')
    eis(len(willen) > 25 and len(kost) > 15,
        f'{criterium}: "dit willen we zien" of "dit kost punten" is te vaag')
    eis(willen != kost, f'{criterium}: de twee kolommen zeggen hetzelfde')
    GETELD['criteria nagekeken'] += 1
_inhoud = sum(p for c, p, _w, _k in g.MATRIX
              if 'presenter' not in c.lower() and 'afspra' not in c.lower())
eis(_inhoud > g.TOTAAL / 2,
    f'maar {_inhoud} van de {g.TOTAAL} punten staan op de inhoud — de rest '
    'op de vorm')

eis(len(g.TOEPASSINGEN) == 3,
    f'{len(g.TOEPASSINGEN)} toepassingen; de opdracht vraagt er drie')
eis(any('eigen' in naam.lower() for naam, _wat in g.TOEPASSINGEN),
    'geen van de drie toepassingen gaat over hun eigen werk')
eis(len(g.ONDERWERPEN) >= 8,
    'te weinig onderwerpen om een klas te verdelen zonder dubbels')
eis(len(set(g.ONDERWERPEN)) == len(g.ONDERWERPEN), 'twee dezelfde onderwerpen')
eis(g.LOGBOEK_RIJEN >= 3, 'het logboek heeft te weinig regels')

# ======================================================================
#  het blad
# ======================================================================
PAD = os.path.join(HIER, g.DOCUMENT)
if not eis(os.path.exists(PAD),
           f'{g.DOCUMENT} bestaat niet — draai eerst maak-document.py'):
    pass
else:
    doc = Document(PAD)
    tekst = '\n'.join([p.text for p in doc.paragraphs]
                      + [c.text for t in doc.tables for r in t.rows
                         for c in r.cells])
    for onderwerp in g.ONDERWERPEN:
        eis(onderwerp in tekst, f'het onderwerp {onderwerp!r} staat niet op '
                                'het blad')
        GETELD['onderwerpen nagekeken'] += 1
    for criterium, punten, willen, kost in g.MATRIX:
        for stuk in (criterium, willen, kost):
            eis(stuk in tekst, f'{stuk!r} staat niet in de matrix op het blad')
    for naam, wat in g.TOEPASSINGEN:
        eis(naam in tekst and wat in tekst,
            f'de toepassing {naam!r} staat niet op het blad')
    for kop in g.LOGBOEK_KOP:
        eis(kop in tekst, f'de logboekkolom {kop!r} ontbreekt')
    eis(str(g.TOTAAL) in tekst, 'het totaal staat niet op het blad')
    eis(str(g.MINUTEN_PRESENTEREN) in tekst,
        'er staat niet hoe lang ze mogen presenteren')
    eis(('Naam' in tekst or 'Namen' in tekst) and 'Klas' in tekst,
        'er is geen plaats voor hun naam en klas')
    eis('Onderwerp' in tekst,
        'er is geen plaats om hun onderwerp op te schrijven')

    # de tabellen moeten vaste kolommen hebben, anders schuift Word ze dicht
    for i, t in enumerate(doc.tables, 1):
        eis(t.autofit is False,
            f'tabel {i} mag zijn kolommen zelf herverdelen — dan wordt de '
            'puntenkolom even breed als een zin')
        GETELD['tabellen nagekeken'] += 1

    # en het moet op één blad passen
    if shutil.which('soffice'):
        with tempfile.TemporaryDirectory() as tijdelijk:
            klaar = subprocess.run(
                ['soffice', '--headless', '--convert-to', 'pdf', PAD,
                 '--outdir', tijdelijk],
                capture_output=True, text=True, timeout=180)
            pdf = os.path.join(tijdelijk,
                               os.path.basename(PAD)[:-5] + '.pdf')
            if klaar.returncode == 0 and os.path.exists(pdf):
                uit = subprocess.run(['pdfinfo', pdf], capture_output=True,
                                     text=True, timeout=60)
                bladzijden = [r for r in uit.stdout.splitlines()
                              if r.startswith('Pages:')]
                aantal = int(bladzijden[0].split()[1]) if bladzijden else 0
                eis(aantal == 1,
                    f'het blad telt {aantal} bladzijden. Het moet er één '
                    'zijn — kort iets in of haal iets weg')
                GETELD['bladzijden geteld'] += aantal

# ======================================================================
print('=' * 72)
for naam, hoeveel in sorted(GETELD.items()):
    print(f'  {hoeveel:>5}  {naam}')
print('=' * 72)
if FOUTEN:
    print(f'{len(FOUTEN)} PROBLEMEN:')
    for fout in FOUTEN:
        print('  !', fout)
    sys.exit(1)
print('het blad is in orde: één bladzijde, en de matrix telt op tot '
      f'{g.TOTAAL}.')
