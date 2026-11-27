# -*- coding: utf-8 -*-
"""Bouwt presentatie-opdracht.docx: één A4, opdracht plus matrix.

Alles is zo gezet dat het op ÉÉN bladzijde past: smalle marges, een
compacte tabel en geen enkele regel die er niet moet staan. controleer.py
rekent de bladzijden na met LibreOffice, dus als er iets bijkomt dat niet
past, weet je het.
"""
import importlib.util
import os
import sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g', os.path.join(HIER, 'gegevens.py'))
g = importlib.util.module_from_spec(_s); _s.loader.exec_module(g)

UIT = os.path.join(HIER, g.DOCUMENT)

BLAUW = RGBColor(0x1F, 0x38, 0x64)
GRIJS = RGBColor(0x59, 0x59, 0x59)
ORANJE = RGBColor(0xB0, 0x4A, 0x00)

doc = Document()
stijl = doc.styles['Normal']
stijl.font.name = 'Calibri'
stijl.font.size = Pt(9.5)
stijl.paragraph_format.space_after = Pt(3)
for sec in doc.sections:
    sec.top_margin = sec.bottom_margin = Cm(1.1)
    sec.left_margin = sec.right_margin = Cm(1.4)


def regel(tekst, grootte=9.5, vet=False, schuin=False, kleur=None, na=3,
          voor=0, uitlijning=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(na)
    p.paragraph_format.space_before = Pt(voor)
    if uitlijning is not None:
        p.alignment = uitlijning
    r = p.add_run(tekst)
    r.bold, r.italic = vet, schuin
    r.font.size = Pt(grootte)
    if kleur:
        r.font.color.rgb = kleur
    return p


def kopje(tekst, voor=7):
    return regel(tekst, grootte=11, vet=True, kleur=BLAUW, na=2, voor=voor)


def vaste_breedtes(t, breedtes):
    """Word mag de kolommen niet zelf herverdelen.

    Alleen de breedte per cel zetten volstaat niet: de tabel houdt
    daarnaast een eigen kolomraster (tblGrid) bij, en dat blijft op
    gelijke kolommen staan. Zonder dit wordt de puntenkolom even breed
    als een kolom met een hele zin.
    """
    t.autofit = False
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    t._tbl.tblPr.append(layout)
    raster = t._tbl.find(qn('w:tblGrid'))
    for kolom, cm in zip(raster.findall(qn('w:gridCol')), breedtes):
        kolom.set(qn('w:w'), str(int(round(cm * 567))))   # cm -> twips


def tabel(koppen, rijen, breedtes, grootte=9, kopgrootte=9):
    t = doc.add_table(rows=1, cols=len(koppen))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    vaste_breedtes(t, breedtes)
    for i, k in enumerate(koppen):
        c = t.rows[0].cells[i]
        c.paragraphs[0].paragraph_format.space_after = Pt(1)
        r = c.paragraphs[0].add_run(str(k))
        r.bold = True
        r.font.size = Pt(kopgrootte)
        r.font.color.rgb = BLAUW
    for rij in rijen:
        cellen = t.add_row().cells
        for i, w in enumerate(rij):
            p = cellen[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            if isinstance(w, int):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(w))
            r.font.size = Pt(grootte)
    for rij in t.rows:
        for i, b in enumerate(breedtes):
            rij.cells[i].width = Cm(b)
    return t


# ---------------------------------------------------------------- kop
regel(g.TITEL, grootte=16, vet=True, kleur=BLAUW, na=1)
regel(f'{g.LESUREN_VOORBEREIDEN} lesuren voorbereiden  ·  per '
      f'{g.PER_GROEPJE}  ·  {g.MINUTEN_PRESENTEREN} minuten presenteren  ·  '
      f'{g.TOTAAL} punten', schuin=True, kleur=GRIJS, na=5)
regel('Namen: ..............................................     '
      'Klas: ..........     Onderwerp: ..............................'
      '................', na=7)

# ------------------------------------------------------------ opdracht
kopje('De opdracht', voor=0)
regel('Je krijgt één onderwerp uit de lijst hieronder. Je legt in het kort '
      'uit wat die functie doet, en daarna toon je DRIE toepassingen: twee '
      'uit het bedrijfsleven en één uit je eigen lessen. Je eigen bestand '
      'gaat mee op het scherm.')

tabel(['', 'Wat je toont', 'Waar je op let'],
      [[f'{i}.', naam, wat]
       for i, (naam, wat) in enumerate(g.TOEPASSINGEN, 1)],
      [0.7, 4.3, 12.6])

# ------------------------------------------------------------ logboek
kopje('Je logboek — vul dit in tijdens de lessen, niet achteraf')
t = tabel(g.LOGBOEK_KOP,
          [['', '', ''] for _ in range(g.LOGBOEK_RIJEN)],
          [2.4, 5.2, 10.0])
for rij in t.rows[1:]:                    # plaats om met de pen te schrijven
    rij.height = Cm(g.LOGBOEK_HOOGTE_CM)

# --------------------------------------------------------- onderwerpen
kopje('De onderwerpen')
regel('   ·   '.join(g.ONDERWERPEN), grootte=9, kleur=GRIJS, na=4)

# -------------------------------------------------------------- matrix
kopje('Waarop je beoordeeld wordt')
tabel(['Waarop', 'Pt', 'Dit willen we zien', 'Dit kost punten'],
      [[criterium, punten, willen, kost]
       for criterium, punten, willen, kost in g.MATRIX]
      + [['Samen', g.TOTAAL, '', '']],
      [3.9, 0.9, 6.7, 6.1])

regel('Je mag slides maken, maar het hoeft niet. Eén goed Excelbestand dat '
      'je toont en uitlegt, is beter dan tien slides.',
      schuin=True, kleur=ORANJE, na=0)

doc.save(UIT)
print('geschreven:', UIT)
