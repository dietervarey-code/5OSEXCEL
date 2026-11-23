# -*- coding: utf-8 -*-
"""Bouwt quiz-scorebord.xlsx: het Excelbestand van de quizbundel.

Vier bladen:
  Start      wat waar staat
  Vragen     de zes vragen, helemaal klaar — hier rekent niets
  Scorebord  acht spelers met hun antwoorden; de puntenkolommen zijn LEEG
  Uitslag    zes vragen over de eindstand, met lege antwoordcellen

Wat de leerling maakt, staat met een oranje schuine kop. Wat zwart is,
staat klaar.
"""
import importlib.util
import os
import sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as kl

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, bestand):
    s = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


g = laad('g', 'gegevens.py')
a = laad('a', 'antwoorden.py')
o = laad('o', 'oefeningen.py')
f = laad('f', 'fiches.py')

UIT = os.path.join(HIER, g.WERKBOEK)

KOP = Font(bold=True, color='FFFFFF')
KOPVULLING = PatternFill('solid', fgColor='1F3864')
TEMAKEN = Font(bold=True, italic=True, color='FFFFFF')
TEMAKENVULLING = PatternFill('solid', fgColor='B04A00')
VAST = PatternFill('solid', fgColor='EDEDED')
TITEL = Font(bold=True, size=13, color='1F3864')
SCHUIN = Font(italic=True, color='595959')
LETTERVET = Font(bold=True)
MIDDEN = Alignment(horizontal='center')
WIKKEL = Alignment(wrap_text=True, vertical='top')
RAND = Border(*[Side(style='thin', color='BFBFBF')] * 4)

wb = Workbook()

# ====================================================================
#  Start
# ====================================================================
ws = wb.active
ws.title = "Start"
ws.column_dimensions['A'].width = 100
regels = [
    (g.TITEL, TITEL),
    (g.ONDERTITEL, SCHUIN),
    ('', None),
    (f'Dit bestand hoort bij {g.PRESENTATIE} en bij '
     f'{g.OPDRACHTBUNDEL}.', None),
    ('', None),
    ('Blad Vragen', LETTERVET),
    (f'   De {a.AANTAL_VRAGEN} vragen van de quiz, met het juiste antwoord '
     f'en de punten. Dit blad staat volledig klaar.', None),
    (f'   Je verandert er niets aan — tenzij je de bonus doet en eigen '
     f'vragen toevoegt.', None),
    ('', None),
    ('Blad Scorebord', LETTERVET),
    (f'   {a.AANTAL_SPELERS} spelers, en de letters die ze geantwoord '
     f'hebben. Dat staat klaar.', None),
    (f'   De oranje kolommen maak jij: de punten per vraag, het totaal, het '
     f'aantal juist en de rang.', None),
    (f'   Rij {g.RIJ_JUIST} en rij {g.RIJ_PUNTEN} maak jij ook, met '
     f'VERT.ZOEKEN uit het blad Vragen.', None),
    ('', None),
    ('Blad Uitslag', LETTERVET),
    (f'   {len(a.ANTWOORDBLAD)} vragen over de eindstand. Je antwoord komt '
     f'in de oranje kolom. Eén punt per vraag.', None),
    ('', None),
    ('Let op de dollartekens', LETTERVET),
    ('   Alle formules van dit scorebord sleep je door. Vergeet je een '
     'dollarteken, dan krijg je GEEN foutmelding —', None),
    ('   alleen verkeerde punten. Kijk altijd na of de eerste en de laatste '
     'cel van een kolom allebei kloppen.', None),
]
for i, (tekst, stijl) in enumerate(regels, start=1):
    c = ws.cell(row=i, column=1, value=tekst or None)
    if stijl:
        c.font = stijl
ws.sheet_view.showGridLines = False

# ====================================================================
#  Vragen — staat helemaal klaar
# ====================================================================
ws = wb.create_sheet(g.VRAAG_BLAD)
for i, titel in enumerate(g.VRAAG_KOP, start=1):
    c = ws.cell(row=g.VRAAG_KOPRIJ, column=i, value=titel)
    c.font, c.fill, c.alignment = KOP, KOPVULLING, MIDDEN
for i, v in enumerate(a.VRAGEN):
    for k, waarde in enumerate(v.rij(), start=1):
        c = ws.cell(row=g.VRAAG_START + i, column=k, value=waarde)
        c.alignment = WIKKEL
        c.border = RAND
        if g.VRAAG_KOP[k - 1] in ('Nr', 'Juist', 'Punten'):
            c.alignment = MIDDEN
        if g.VRAAG_KOP[k - 1] == 'Juist':
            c.font = LETTERVET
for kolom, breedte in zip('ABCDEFG', [5, 52, 38, 38, 38, 8, 9]):
    ws.column_dimensions[kolom].width = breedte
for rij in range(g.VRAAG_START, g.VRAAG_EIND + 1):
    ws.row_dimensions[rij].height = 46
ws.freeze_panes = f'C{g.VRAAG_START}'

# ====================================================================
#  Scorebord
# ====================================================================
ws = wb.create_sheet(g.SCORE_BLAD)

# rij 1: de vraagnummers, boven de letterkolommen. Staat klaar.
c = ws.cell(row=g.RIJ_NUMMER, column=g.KOL_SPELER, value='Vraagnummer')
c.font = SCHUIN
for i, v in enumerate(a.VRAGEN):
    c = ws.cell(row=g.RIJ_NUMMER, column=g.KOL_LETTER1 + i, value=v.nr)
    c.font, c.alignment, c.fill = LETTERVET, MIDDEN, VAST

# rij 2 en 3: maken zij, met VERT.ZOEKEN
for rij, titel in ((g.RIJ_JUIST, 'Juist antwoord'),
                   (g.RIJ_PUNTEN, 'Punten per vraag')):
    c = ws.cell(row=rij, column=g.KOL_SPELER, value=titel)
    c.font, c.fill, c.alignment = TEMAKEN, TEMAKENVULLING, Alignment(
        horizontal='right')
    for i in range(a.AANTAL_VRAGEN):
        ws.cell(row=rij, column=g.KOL_LETTER1 + i).border = RAND

# de koprij
for i, titel in enumerate(g.SCORE_KOP, start=1):
    c = ws.cell(row=g.SCORE_KOPRIJ, column=i, value=titel)
    c.alignment = MIDDEN
    if i >= g.KOL_PUNTEN1:
        c.font, c.fill = TEMAKEN, TEMAKENVULLING      # dit maken zij
    else:
        c.font, c.fill = KOP, KOPVULLING

# de spelers: naam en letters staan klaar, de rest is leeg
for s in a.SPELERS:
    c = ws.cell(row=s.rij_nr, column=g.KOL_SPELER, value=s.naam)
    c.border = RAND
    for i, letter in enumerate(s.letters):
        c = ws.cell(row=s.rij_nr, column=g.KOL_LETTER1 + i, value=letter)
        c.alignment, c.border = MIDDEN, RAND
    for i in range(a.AANTAL_VRAGEN + 3):
        c = ws.cell(row=s.rij_nr, column=g.KOL_PUNTEN1 + i)
        c.alignment, c.border = MIDDEN, RAND

ws.column_dimensions['A'].width = 17
for i in range(a.AANTAL_VRAGEN * 2):
    ws.column_dimensions[kl(g.KOL_LETTER1 + i)].width = 5
for kol in (g.KOL_TOTAAL, g.KOL_AANTAL, g.KOL_RANG):
    ws.column_dimensions[kl(kol)].width = 13
ws.freeze_panes = f'B{g.SCORE_START}'

# ====================================================================
#  Uitslag
# ====================================================================
ws = wb.create_sheet(g.UITSLAG_BLAD)
for i, titel in enumerate(a.UITSLAG_KOP, start=1):
    c = ws.cell(row=a.UITSLAG_KOPRIJ, column=i, value=titel)
    c.alignment = MIDDEN
    if titel == 'Antwoord':
        c.font, c.fill = TEMAKEN, TEMAKENVULLING
    else:
        c.font, c.fill = KOP, KOPVULLING
for i, (vraag, _antwoord) in enumerate(a.ANTWOORDBLAD):
    rij = a.UITSLAG_START + i
    c = ws.cell(row=rij, column=1, value=vraag)
    c.alignment, c.border = WIKKEL, RAND
    ws.cell(row=rij, column=2).border = RAND
rij = a.UITSLAG_EIND + 2
c = ws.cell(row=rij, column=1,
            value='BONUS — de naam van de winnaar met een formule '
                  '(INDEX en VERGELIJKEN)')
c.font = SCHUIN
ws.cell(row=rij, column=2).border = RAND
ws.column_dimensions['A'].width = 66
ws.column_dimensions['B'].width = 22
for r in range(a.UITSLAG_START, a.UITSLAG_EIND + 1):
    ws.row_dimensions[r].height = 30

wb.save(UIT)
print('geschreven:', UIT)
for ws in wb.worksheets:
    gevuld = sum(1 for rij in ws.iter_rows() for c in rij if c.value is not None)
    print(f'  {ws.title:<12} {gevuld:>4} gevulde cellen   '
          f'{ws.dimensions}')
