# -*- coding: utf-8 -*-
"""Bouwt bom-startbestand.xlsx: zes dossiers en een codeblad.

Elk dossierblad is hetzelfde opgebouwd:
  - kolom A en verder: de gegevens, koprij op rij 1, en niets ertussen
  - kolom F: de vraag en een tip
  - cel H2: hier komt het cijfer. Op ELK blad dezelfde cel.

Tussen de gegevens en de vraag blijft een kolom leeg. Dat is geen opmaak:
zo stopt Ctrl+* (huidig gebied) netjes bij de lijst, en kiest een
draaitabel het juiste brongebied.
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

UIT = os.path.join(HIER, g.STARTBESTAND)

KOP = Font(bold=True, color='FFFFFF')
KOPVULLING = PatternFill('solid', fgColor='7A1414')
TEMAKEN = Font(bold=True, color='FFFFFF')
TEMAKENVULLING = PatternFill('solid', fgColor='B04A00')
TITEL = Font(bold=True, size=13, color='7A1414')
VET = Font(bold=True)
SCHUIN = Font(italic=True, color='595959')
MIDDEN = Alignment(horizontal='center')
WIKKEL = Alignment(wrap_text=True, vertical='top')
RAND = Border(*[Side(style='thin', color='BFBFBF')] * 4)
DIKRAND = Border(*[Side(style='medium', color='B04A00')] * 4)

wb = Workbook()


def dossierblad(dossier, koppen, rijen, breedtes):
    ws = wb.create_sheet(dossier['blad'])
    for i, titel in enumerate(koppen, start=1):
        c = ws.cell(row=1, column=i, value=titel)
        c.font, c.fill, c.alignment = KOP, KOPVULLING, MIDDEN
    for r, rij in enumerate(rijen, start=2):
        for i, waarde in enumerate(rij, start=1):
            c = ws.cell(row=r, column=i, value=waarde)
            c.border = RAND
            if isinstance(waarde, (int, float)):
                c.alignment = MIDDEN
    for kolom, breedte in zip('ABCDE', breedtes):
        ws.column_dimensions[kolom].width = breedte
    vraagblok(ws, dossier)
    return ws


def vraagblok(ws, dossier):
    c = ws[g.TITELCEL]
    c.value = f"DOSSIER {dossier['nr']} — {dossier['naam']}"
    c.font = TITEL
    c = ws[g.VRAAGCEL]
    c.value = dossier['vraag']
    c.alignment = WIKKEL
    c = ws[g.TIPCEL]
    c.value = f"Tip: dit lukt met {dossier['functie']}."
    c.font = SCHUIN
    c.alignment = WIKKEL
    kol = g.ANTWOORDCEL[0]
    rij = int(g.ANTWOORDCEL[1:])
    c = ws.cell(row=rij - 1, column=ord(kol) - 64, value='JOUW CIJFER')
    c.font, c.fill, c.alignment = TEMAKEN, TEMAKENVULLING, MIDDEN
    c = ws[g.ANTWOORDCEL]
    c.border = DIKRAND
    c.alignment = MIDDEN
    c.font = Font(bold=True, size=20, color='B04A00')
    ws.column_dimensions[kol].width = 14
    ws.column_dimensions[g.VRAAGCEL[0]].width = 62
    ws.row_dimensions[int(g.VRAAGCEL[1:])].height = 48
    ws.row_dimensions[int(g.TIPCEL[1:])].height = 30
    ws.row_dimensions[rij].height = 34


# ====================================================================
#  Start
# ====================================================================
ws = wb.active
ws.title = "Start"
ws.column_dimensions['A'].width = 104
regels = [
    (g.TITEL, TITEL),
    (g.ONDERTITEL, SCHUIN),
    ('', None),
    (g.VERHAAL, None),
    ('', None),
    ('Hoe het werkt', VET),
    (f'   Er zijn {len(a.DOSSIERS)} dossiers, elk op een eigen blad. Elk '
     f'dossier geeft ÉÉN cijfer van de code.', None),
    (f'   Schrijf dat cijfer op het blad van dat dossier in cel '
     f'{g.ANTWOORDCEL} — op elk blad dezelfde cel.', None),
    (f'   Zet daarna je zes cijfers op het blad {g.CODE_BLAD} en bouw daar '
     f'de code.', None),
    (f'   Tik de code in op de ontmantelingspagina. EEN FOUTE CODE LAAT DE '
     f'OEFENATTRAPPE AFGAAN.', None),
    ('', None),
    ('Tijd', VET),
    (f'   {g.MINUTEN_OEFENEN} minuten voor de dossiers, '
     f'{g.MINUTEN_ONTMANTELEN} minuten om te ontmantelen.', None),
    (f'   Dat is {g.MINUTEN_OEFENEN // len(a.DOSSIERS)} à '
     f'{g.MINUTEN_OEFENEN // len(a.DOSSIERS) + 1} minuten per dossier. '
     f'Blijf niet plakken: ga verder en kom terug.', None),
    ('', None),
    ('Waar je op moet letten', VET),
    ('   Elk antwoord is één cijfer van 0 tot 9. Komt er iets anders uit, '
     'dan heb je de verkeerde rij of de verkeerde kolom.', None),
    ('   Geen enkel dossier is een strikvraag. Lees de vraag twee keer en '
     'je hebt hem.', None),
]
for i, (tekst, stijl) in enumerate(regels, start=1):
    c = ws.cell(row=i, column=1, value=tekst or None)
    if stijl:
        c.font = stijl
ws.sheet_view.showGridLines = False

# ====================================================================
#  de zes dossiers
# ====================================================================
dossierblad(a.DOSSIERS[0], g.D1_KOP,
            [list(m) for m in g.D1_METINGEN], [10, 10, 14])
dossierblad(a.DOSSIERS[1], g.D2_KOP,
            [list(o) for o in g.D2_ONDERDELEN], [18, 15, 16, 8])
ws = dossierblad(a.DOSSIERS[2], g.D3_KOP,
                 [list(r) for r in g.D3_LOGBOEK], [13, 10, 10])
for rij in range(a.D3_START, a.D3_EIND + 1):
    ws.cell(row=rij, column=1).number_format = 'DD/MM/JJJJ'
dossierblad(a.DOSSIERS[3], g.D4_KOP,
            [list(m) for m in g.D4_MELDINGEN], [30, 16, 12])

# dossier 5 heeft geen lijst maar twee datums
ws = wb.create_sheet(g.D5_BLAD)
ws['A1'] = 'De planning'
ws['A1'].font = TITEL
for rij, (naam, datum) in enumerate(
        [('Startdatum', g.D5_START), ('Einddatum', g.D5_EINDE)], start=2):
    ws.cell(row=rij, column=1, value=naam).font = VET
    c = ws.cell(row=rij, column=2, value=datum)
    c.number_format = 'DD/MM/JJJJ'
    c.border, c.alignment = RAND, MIDDEN
ws['A4'] = 'Feestdagen'
ws['A4'].font = VET
ws['B4'] = 'geen'
ws['B4'].font = SCHUIN
ws.column_dimensions['A'].width = 16
ws.column_dimensions['B'].width = 14
vraagblok(ws, a.DOSSIERS[4])

dossierblad(a.DOSSIERS[5], g.D6_KOP,
            [list(r) for r in g.D6_RITTEN], [10, 8, 10])

# ====================================================================
#  het codeblad
# ====================================================================
ws = wb.create_sheet(g.CODE_BLAD)
for i, titel in enumerate(g.CODE_KOP, start=1):
    c = ws.cell(row=1, column=i, value=titel)
    c.alignment = MIDDEN
    if titel == g.CODE_KOP[-1]:
        c.font, c.fill = TEMAKEN, TEMAKENVULLING
    else:
        c.font, c.fill = KOP, KOPVULLING
for i, d in enumerate(a.DOSSIERS):
    rij = 2 + i
    ws.cell(row=rij, column=1, value=d['nr']).alignment = MIDDEN
    ws.cell(row=rij, column=2, value=f"{d['naam']}  ({d['functie']})")
    c = ws.cell(row=rij, column=3)
    c.border, c.alignment = DIKRAND, MIDDEN
    c.font = Font(bold=True, size=14, color='B04A00')
    for k in (1, 2):
        ws.cell(row=rij, column=k).border = RAND

RIJ_CODE = 2 + len(a.DOSSIERS) + 1
ws.cell(row=RIJ_CODE, column=2, value=g.CODE_RIJ_SAMEN).font = Font(
    bold=True, size=13, color='7A1414')
c = ws.cell(row=RIJ_CODE, column=3)
c.border, c.alignment = DIKRAND, MIDDEN
c.font = Font(bold=True, size=16, color='7A1414')
ws.cell(row=RIJ_CODE + 1, column=2,
        value=f'Bouw de code met & uit de zes cijfers hierboven. '
              f'Dus: =C2&C3&… Typ hem niet over.').font = SCHUIN
ws.cell(row=RIJ_CODE + 3, column=2,
        value='Controle: tel je zes cijfers eens op. Je leerkracht weet '
              'hoeveel dat moet zijn.').font = SCHUIN
c = ws.cell(row=RIJ_CODE + 3, column=3)
c.border, c.alignment = RAND, MIDDEN
ws.column_dimensions['A'].width = 10
ws.column_dimensions['B'].width = 56
ws.column_dimensions['C'].width = 16
ws.sheet_view.showGridLines = False

wb.save(UIT)
print('geschreven:', UIT)
for ws in wb.worksheets:
    gevuld = sum(1 for rij in ws.iter_rows() for c in rij if c.value is not None)
    print(f'  {ws.title:<16} {gevuld:>4} gevulde cellen   {ws.dimensions}')
