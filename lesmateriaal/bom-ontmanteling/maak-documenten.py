# -*- coding: utf-8 -*-
"""Bouwt de twee documenten van de ontmantelingsopdracht.

  bom-opdracht.docx          de zes dossiers, één per bladzijde
  bom-lerarensleutel.docx    de code, de antwoorden, de hints en de timing

De code staat alleen in de sleutel. De opdracht noemt hem nergens, en
controleer.py kijkt dat na.
"""
import importlib.util
import os
import re
import sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_BREAK, WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, bestand):
    s = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


g = laad('g', 'gegevens.py')
a = laad('a', 'antwoorden.py')

OPDRACHT = os.path.join(HIER, g.OPDRACHTBUNDEL)
SLEUTEL = os.path.join(HIER, g.SLEUTELBUNDEL)

BLAUW = RGBColor(0x7A, 0x14, 0x14)
ORANJE = RGBColor(0xB0, 0x4A, 0x00)
GRIJS = RGBColor(0x59, 0x59, 0x59)
GROEN = RGBColor(0x38, 0x76, 0x1D)

FORMULE = re.compile(r'(=[A-Z][A-Z.]*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)'
                     r'(?:&(?:"[^"]*"|[A-Z]+\d+))*'
                     r'|=[A-Z]+\d+(?:&(?:"[^"]*"|[A-Z]+\d+))+)')


def opzet(doc):
    s = doc.styles['Normal']
    s.font.name = 'Calibri'
    s.font.size = Pt(11)
    for sec in doc.sections:
        sec.top_margin = sec.bottom_margin = Cm(1.5)
        sec.left_margin = sec.right_margin = Cm(1.8)


def kop(doc, tekst, niveau=1, kleur=BLAUW):
    p = doc.add_heading(tekst, level=niveau)
    for r in p.runs:
        r.font.color.rgb = kleur
    return p


def zin(p, tekst):
    """Formules in een vaste letter, zodat ze opvallen in lopende tekst."""
    for stuk in FORMULE.split(str(tekst)):
        if not stuk:
            continue
        r = p.add_run(stuk)
        if FORMULE.fullmatch(stuk):
            r.font.name = 'Consolas'
            r.font.size = Pt(10)
    return p


def vast(p, tekst):
    """Een heel stuk in de vaste letter, voor formules en voorbeelden."""
    r = p.add_run(str(tekst))
    r.font.name = 'Consolas'
    r.font.size = Pt(10)
    return r


def alinea(doc, tekst, vetgedrukt=False, schuin=False, kleur=None,
           grootte=None, na=None):
    p = doc.add_paragraph()
    if vetgedrukt or schuin or kleur or grootte:
        r = p.add_run(str(tekst))
        r.bold, r.italic = vetgedrukt, schuin
        if kleur:
            r.font.color.rgb = kleur
        if grootte:
            r.font.size = Pt(grootte)
    else:
        zin(p, tekst)
    if na is not None:
        p.paragraph_format.space_after = Pt(na)
    return p


def kader(doc, titel, regels, kleur=BLAUW):
    t = doc.add_table(rows=1, cols=1)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    c = t.rows[0].cells[0]
    r = c.paragraphs[0].add_run(titel)
    r.bold = True
    r.font.color.rgb = kleur
    for regel in regels:
        pp = c.add_paragraph()
        pp.paragraph_format.space_after = Pt(2)
        zin(pp, regel)
    doc.add_paragraph()
    return t


def tabel(doc, koppen, rijen, stijl='Light Grid Accent 1', breedtes=None,
          vaste_kolommen=()):
    t = doc.add_table(rows=1, cols=len(koppen))
    t.style = stijl
    for i, k in enumerate(koppen):
        t.rows[0].cells[i].paragraphs[0].add_run(str(k)).bold = True
    for rij in rijen:
        cellen = t.add_row().cells
        for i, w in enumerate(rij):
            if i in vaste_kolommen:
                vast(cellen[i].paragraphs[0], w)
            else:
                zin(cellen[i].paragraphs[0], w)
    if breedtes:
        for rij in t.rows:
            for i, b in enumerate(breedtes):
                rij.cells[i].width = Cm(b)
    doc.add_paragraph()
    return t


def paginaeinde(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def veld(alinea, code):
    """Een Word-veld, bijvoorbeeld PAGE. Word vult het zelf in bij het openen."""
    r = alinea.add_run()
    begin = OxmlElement('w:fldChar')
    begin.set(qn('w:fldCharType'), 'begin')
    instructie = OxmlElement('w:instrText')
    instructie.set(qn('xml:space'), 'preserve')
    instructie.text = f' {code} '
    einde = OxmlElement('w:fldChar')
    einde.set(qn('w:fldCharType'), 'end')
    for stuk in (begin, instructie, einde):
        r._r.append(stuk)
    return r


def paginanummers(doc, titel):
    """Onderaan elke pagina: waar je bent, en in welk boekje."""
    for sec in doc.sections:
        p = sec.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(titel + '    ·    blz. ')
        r.font.size = Pt(9)
        r.font.color.rgb = GRIJS
        veld(p, 'PAGE').font.size = Pt(9)
        r = p.add_run(' van ')
        r.font.size = Pt(9)
        r.font.color.rgb = GRIJS
        veld(p, 'NUMPAGES').font.size = Pt(9)
        for run in p.runs:
            run.font.color.rgb = GRIJS
            run.font.size = Pt(9)


def hokje(doc, tekst='CIJFER'):
    """Een kadertje waar het cijfer in komt."""
    t = doc.add_table(rows=1, cols=2)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    links = t.rows[0].cells[0]
    r = links.paragraphs[0].add_run(tekst)
    r.bold = True
    r.font.color.rgb = ORANJE
    links.width = Cm(4.0)
    rechts = t.rows[0].cells[1]
    rechts.width = Cm(3.0)
    p = rechts.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('        ')
    r.font.size = Pt(22)
    doc.add_paragraph()
    return t


# ====================================================================
#  1. de opdracht
# ====================================================================
doc = Document()
opzet(doc)
kop(doc, g.TITEL, 0)
alinea(doc, g.ONDERTITEL, schuin=True, kleur=GRIJS, na=4)
alinea(doc, 'Namen: ...................................................'
            '    Klas: ..........', na=14)

kader(doc, 'De opdracht', [
    g.VERHAAL,
    '',
    f'Op de klok van de attrappe staat een slot met {g.AANTAL_CIJFERS} '
    f'cijfers. De code is in {len(a.DOSSIERS)} stukken uit elkaar gehaald en '
    f'over {len(a.DOSSIERS)} dossiers verspreid — allemaal in '
    f'{g.STARTBESTAND}, elk op een eigen blad. Elk dossier geeft ÉÉN '
    f'cijfer.',
    f'Reken de zes dossiers uit, zet de code samen, en tik hem in op de '
    f'ontmantelingspagina.',
    '',
    'EEN FOUTE CODE LAAT DE ATTRAPPE AFGAAN. Reken dus liever twee keer na '
    'dan één keer te snel.',
], BLAUW)

kader(doc, 'Hoe laat is het?', [
    f'{g.MINUTEN_OEFENEN} minuten voor de dossiers. Dat is '
    f'{g.MINUTEN_OEFENEN // len(a.DOSSIERS)} à '
    f'{g.MINUTEN_OEFENEN // len(a.DOSSIERS) + 1} minuten per dossier.',
    f'Daarna {g.MINUTEN_ONTMANTELEN} minuten om te ontmantelen. Die klok '
    f'loopt zichtbaar af.',
    'Blijf niet plakken op één dossier. Loopt het vast, ga door en kom '
    'terug: vijf cijfers en één gat is beter dan drie cijfers en veel '
    'gepieker.',
], GRIJS)

kop(doc, 'Waar staat wat', 1)
tabel(doc, ['Dossier', 'Blad in het Excelbestand', 'Dit heb je nodig',
            'Cijfer'],
      [[d['nr'], d['blad'], d['functie'], f"cijfer {d['nr']}"]
       for d in a.DOSSIERS],
      breedtes=[1.6, 5.0, 6.4, 3.4])
alinea(doc, f'Op elk blad schrijf je je antwoord in cel {g.ANTWOORDCEL}. Op '
            f'elk blad dezelfde cel, zodat je niets kwijtraakt.',
       schuin=True, kleur=GRIJS, na=10)

for d in a.DOSSIERS:
    paginaeinde(doc)
    kop(doc, f"Dossier {d['nr']} — {d['naam']}", 1)
    alinea(doc, f"Blad {d['blad']}  ·  {d['functie']}  ·  levert cijfer "
                f"{d['nr']}", schuin=True, kleur=GRIJS, na=10)
    alinea(doc, d['vraag'], vetgedrukt=True, na=10)
    kader(doc, 'Wat je ziet op dat blad', [
        {
            1: f"{len(g.D1_METINGEN)} sensoren met hun zone en hun "
               f"temperatuur. De temperaturen staan in kolom C.",
            2: f"{len(g.D2_ONDERDELEN)} onderdelen met hun serienummer. De "
               f"lijst staat NIET op alfabetische volgorde.",
            3: f"{len(g.D3_LOGBOEK)} werkbeurten met hun aantal minuten in "
               f"kolom C.",
            4: f"{len(g.D4_MELDINGEN)} meldingen met een code en een "
               f"prioriteit. Eén melding heeft prioriteit "
               f"{g.D4_PRIORITEIT}.",
            5: "Twee datums: een startdatum en een einddatum. Er zijn geen "
               "feestdagen.",
            6: f"{len(g.D6_RITTEN)} ritten, elk met een zone en een gewicht "
               f"in kilo.",
        }[d['nr']],
        '',
        f"Tip: dit lukt met {d['functie']}.",
    ], GRIJS)
    hokje(doc, f"CIJFER {d['nr']} =")
    alinea(doc, 'Klopt je antwoord? Het is altijd één cijfer van 0 tot 9. '
                'Komt er iets anders uit, dan lees je de verkeerde rij of '
                'de verkeerde kolom.', schuin=True, kleur=GRIJS, na=10)

paginaeinde(doc)
kop(doc, 'De code', 1)
alinea(doc, f'Zet je zes cijfers op het blad {g.CODE_BLAD} en bouw de code '
            f'met &. Dus niet overtypen: laat Excel hem maken.', na=10)
tabel(doc, ['Dossier', 'Waar het over ging', 'Jouw cijfer'],
      [[d['nr'], d['naam'], ''] for d in a.DOSSIERS]
      + [['', 'De code van ' + str(g.AANTAL_CIJFERS) + ' cijfers', '']],
      breedtes=[1.8, 9.0, 5.6])
kader(doc, 'Voor je op Ontmantelen duwt', [
    'Tel je zes cijfers eens op. Je leerkracht weet hoeveel dat moet zijn — '
    'vraag het als je twijfelt. Dat kost je niets.',
    'Een foute code laat de attrappe afgaan EN kost je '
    f'{g.STRAF_SECONDEN} seconden van de klok.',
    'Lees je code nog eens luidop voor terwijl iemand anders meekijkt op het '
    'scherm.',
], ORANJE)
paginanummers(doc, g.TITEL)
doc.save(OPDRACHT)
print('geschreven:', OPDRACHT)


# ====================================================================
#  2. de lerarensleutel
# ====================================================================
doc = Document()
opzet(doc)
kop(doc, g.TITEL + ' — sleutel', 0)
alinea(doc, f'{g.MINUTEN_OEFENEN} + {g.MINUTEN_ONTMANTELEN} minuten  ·  '
            f'niet uitdelen', schuin=True, kleur=GRIJS, na=12)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('DE CODE')
r.bold = True
r.font.size = Pt(13)
r.font.color.rgb = GRIJS
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('  '.join(a.CODE))
r.bold = True
r.font.size = Pt(54)
r.font.name = 'Consolas'
r.font.color.rgb = BLAUW
p.paragraph_format.space_after = Pt(4)
alinea(doc, f'De zes cijfers tellen samen op tot {a.CONTROLESOM}.',
       schuin=True, kleur=GRIJS, na=14)

kader(doc, 'In het kort', [
    f'Zes dossiers, elk één cijfer. {g.MINUTEN_OEFENEN} minuten rekenen, '
    f'{g.MINUTEN_ONTMANTELEN} minuten ontmantelen.',
    f'De pagina {g.PAGINA} open je op de beamer. Een foute code geeft een '
    f'explosie en kost {g.STRAF_SECONDEN} seconden.',
    'Wie ontmantelt, ziet hoeveel tijd er overbleef. Dat is meteen de score '
    'als je een prijsje wil uitdelen.',
], BLAUW)

kop(doc, 'De zes antwoorden', 1)
tabel(doc, ['Nr', 'Dossier', 'Cijfer', 'Formule die het geeft'],
      [[d['nr'], d['naam'], d['cijfer'], d['formule']] for d in a.DOSSIERS],
      breedtes=[1.2, 4.6, 1.6, 9.0], vaste_kolommen=(3,))

for d in a.DOSSIERS:
    kop(doc, f"Dossier {d['nr']} — {d['naam']}", 2, GRIJS)
    alinea(doc, d['uitleg'], na=3)
    alinea(doc, 'Valkuil: ' + d['valkuil'], schuin=True, kleur=ORANJE, na=8)

paginaeinde(doc)
kop(doc, 'Hints, als het stroef loopt', 1)
alinea(doc, 'In deze volgorde geven. De eerste hint kost hen niets en haalt '
            'de meeste fouten eruit.', schuin=True, kleur=GRIJS, na=8)
tabel(doc, ['Wanneer', 'Wat je zegt'],
      [[wanneer, hint] for wanneer, hint in a.HINTS],
      breedtes=[4.4, 11.4])

kop(doc, 'Hoe je het laat lopen', 1)
kader(doc, 'Vooraf — vijf minuten', [
    f'Open {g.PAGINA} op de beamer (dubbelklik volstaat, er is geen '
    f'internet voor nodig) en zet het geluid van de laptop aan.',
    'Klik één keer op Start de klok en meteen daarna op de knop Geluid, om '
    'te horen of de klas het hoort. Druk op F5 om opnieuw te beginnen.',
    'Het geluid start pas bij de eerste klik — dat is een regel van de '
    'browser, niet een fout in de pagina.',
    f'Deel {g.OPDRACHTBUNDEL} en {g.STARTBESTAND} uit. Laat ze in groepjes '
    f'van twee werken: één rekent, één kijkt na.',
], GROEN)
kader(doc, 'Tijdens de 40 minuten', [
    'Laat de pagina dicht of op de titeldia staan. De klok mag nog niet '
    'lopen, anders rekent niemand meer.',
    'Loop rond met de tabel van de zes antwoorden hierboven. Je ziet in één '
    'oogopslag wie een cijfer fout heeft.',
    'Geef hint 1 aan de hele klas tegelijk, niet per groepje. Anders is het '
    'oneerlijk.',
], GRIJS)
kader(doc, 'De laatste 10 minuten', [
    'Iedereen rond het scherm. Eén groepje mag tikken, de rest kijkt mee.',
    'Laat hen de code luidop voorlezen voor ze op Ontmantelen duwen. Dat '
    'vangt de helft van de tikfouten.',
    f'Gaat hij af: niet erg. Ze mogen opnieuw, ze verliezen '
    f'{g.STRAF_SECONDEN} seconden. Dat is net het spannende stuk.',
    'Bij Ontmanteld blijft de resterende tijd staan. Laat verschillende '
    'groepjes na elkaar proberen als je wil vergelijken — druk tussendoor '
    'op F5.',
], ORANJE)

kop(doc, 'De knop Instellingen op de pagina', 1)
alinea(doc, 'Rechtsonder op de pagina staat Instellingen. Daar zet je het '
            'aantal minuten, en je kan er een andere code instellen als je '
            'de gegevens wijzigt. Die blijft op die computer bewaard. De '
            'knop Terug naar de standaardcode zet de code van deze bundel '
            'terug.', na=8)
alinea(doc, f'De code staat niet leesbaar in de broncode van de pagina: wie '
            f'Ctrl+U doet, vindt alleen een kengetal ({a.CODE_SLEUTEL}). Dat '
            f'is geen echte beveiliging, maar het houdt de nieuwsgierige '
            f'tegen.', schuin=True, kleur=GRIJS, na=8)

kader(doc, 'Als er geen beamer of geen geluid is', [
    'Zonder geluid werkt alles gewoon door; de explosie is dan alleen te '
    'zien.',
    'Geen beamer? Zet de pagina open op één laptop vooraan. De cijfers zijn '
    'groot genoeg om er met acht rond te staan.',
    'Je kan de pagina ook op elke leerlingenlaptop openen, maar dan is de '
    'spanning weg. Eén scherm is beter.',
], GRIJS)
paginanummers(doc, 'Sleutel — ' + g.TITEL)
doc.save(SLEUTEL)
print('geschreven:', SLEUTEL)
