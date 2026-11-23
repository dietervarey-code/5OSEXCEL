# -*- coding: utf-8 -*-
"""Bouwt quiz-startbestand.pptx: de quizshow zoals de leerling hem krijgt.

Wat er al in zit:
  - alle 16 dia's, met een echte TITEL (dat is wat het venster "Plaats in
    dit document" laat zien — zonder titels staat er alleen "Dia 7" en kan
    je de juiste dia niet kiezen)
  - alle knoppen, op de pixel dezelfde plaats op elke vraagdia
  - de koppelingen van de titeldia, de spelregels en vraag 1

Wat er met opzet NIET in zit:
  - de koppelingen van vraag 2 tot 6, van de fout-dia en van de einddia
  - de uitgezette muisklik. Klikken naast een knop brengt je dus nog
    vooruit, en dat is stap 2 van de opdracht.

In de notities van elke dia staat wat er nog moet gebeuren. Notities zijn
tijdens de voorstelling niet te zien.
"""
import importlib.util
import os
import sys
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, bestand):
    s = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


g = laad('g', 'gegevens.py')
a = laad('a', 'antwoorden.py')

UIT = os.path.join(HIER, g.PRESENTATIE)

DONKER = RGBColor(0x1F, 0x38, 0x64)
DONKERDER = RGBColor(0x14, 0x25, 0x43)
KNOP = RGBColor(0x2E, 0x74, 0xB5)
GROEN = RGBColor(0x38, 0x76, 0x1D)
ORANJE = RGBColor(0xB0, 0x4A, 0x00)
WIT = RGBColor(0xFF, 0xFF, 0xFF)
ZACHT = RGBColor(0xD6, 0xE4, 0xF0)

BREED = Inches(13.333)
HOOG = Inches(7.5)


# ====================================================================
#  hulpjes
# ====================================================================
def nieuwe_dia(prs, titel, achtergrond=DONKER, titelkleur=WIT,
               titelgrootte=28, midden=False):
    """Een dia met een echte titel.

    De titel is geen versiering: het venster "Plaats in dit document"
    noemt elke dia bij haar titel. Zonder titel staat er "Dia 7" en kan
    je de juiste dia niet aanklikken.
    """
    dia = prs.slides.add_slide(prs.slide_layouts[5])
    dia.background.fill.solid()
    dia.background.fill.fore_color.rgb = achtergrond
    kop = dia.shapes.title
    kop.left = Inches(0.7)
    kop.top = Inches(2.1) if midden else Inches(0.35)
    kop.width = BREED - Inches(1.4)
    kop.height = Inches(1.5) if midden else Inches(1.0)
    kop.text_frame.text = titel
    p = kop.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER if midden else PP_ALIGN.LEFT
    p.runs[0].font.size = Pt(titelgrootte)
    p.runs[0].font.bold = True
    p.runs[0].font.color.rgb = titelkleur
    return dia


def tekstvak(dia, tekst, links, boven, breedte, hoogte, grootte=20,
             kleur=WIT, vetgedrukt=False, uitlijning=PP_ALIGN.LEFT,
             schuin=False):
    vak = dia.shapes.add_textbox(links, boven, breedte, hoogte)
    tf = vak.text_frame
    tf.word_wrap = True
    for i, regel in enumerate(tekst if isinstance(tekst, list) else [tekst]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = uitlijning
        r = p.add_run(); r.text = regel
        r.font.size = Pt(grootte)
        r.font.bold = vetgedrukt
        r.font.italic = schuin
        r.font.color.rgb = kleur
        p.space_after = Pt(6)
    return vak


def knop(dia, tekst, links, boven, breedte, hoogte, naam,
         vulling=KNOP, grootte=18, uitlijning=PP_ALIGN.LEFT):
    vorm = dia.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                links, boven, breedte, hoogte)
    vorm.name = naam
    vorm.fill.solid()
    vorm.fill.fore_color.rgb = vulling
    vorm.line.color.rgb = WIT
    vorm.line.width = Pt(1.25)
    vorm.shadow.inherit = False
    tf = vorm.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left, tf.margin_right = Inches(0.25), Inches(0.25)
    p = tf.paragraphs[0]
    p.alignment = uitlijning
    r = p.add_run(); r.text = tekst
    r.font.size = Pt(grootte)
    r.font.bold = True
    r.font.color.rgb = WIT
    return vorm


def sprong(vorm, jump):
    """Een relatieve sprong, zoals PowerPoint ze zelf schrijft.

    python-pptx kan alleen naar een vaste dia koppelen. 'Laatst bekeken
    dia' en 'Eerste dia' zijn acties, en die zetten we in de XML zelf:
    precies hetzelfde als Invoegen, Actie, Hyperlink naar.
    """
    cNvPr = vorm._element._nvXxPr.cNvPr
    for oud in cNvPr.findall(qn('a:hlinkClick')):
        cNvPr.remove(oud)
    hl = cNvPr.makeelement(qn('a:hlinkClick'), {
        qn('r:id'): '', 'action': f'ppaction://hlinkshowjump?jump={jump}'})
    cNvPr.insert(0, hl)
    return hl


def notitie(dia, regels):
    dia.notes_slide.notes_text_frame.text = '\n'.join(regels)


# ====================================================================
#  de dia's
# ====================================================================
prs = Presentation()
prs.slide_width, prs.slide_height = BREED, HOOG

dias = {}            # dianummer -> dia
knoppen = {}         # (dianummer, knopnaam) -> vorm

# ---------------------------------------------------- 1. de titeldia
dia = nieuwe_dia(prs, g.SHOW, DONKERDER, titelgrootte=54, midden=True)
dias[g.TITELDIA] = dia
tekstvak(dia, f'{len(g.VRAGEN_RUW)} vragen  ·  {a.TOTAAL_PUNTEN} punten',
         Inches(0.9), Inches(3.5), BREED - Inches(1.8), Inches(0.8),
         grootte=24, kleur=ZACHT, uitlijning=PP_ALIGN.CENTER)
knoppen[(g.TITELDIA, g.KNOP_START)] = knop(
    dia, g.KNOP_START, (BREED - Inches(3)) / 2, Inches(4.8), Inches(3),
    Inches(0.9), a.knopnaam(g.TITELDIA, g.KNOP_START), GROEN, grootte=24,
    uitlijning=PP_ALIGN.CENTER)
notitie(dia, ['Deze dia is klaar.',
              f'De knop {g.KNOP_START} is al gekoppeld aan dia '
              f'{g.REGELDIA} (de spelregels).'])

# ---------------------------------------------------- 2. de spelregels
dia = nieuwe_dia(prs, 'Zo speel je')
dias[g.REGELDIA] = dia
tekstvak(dia, [f'•  {r}' for r in g.SPELREGELS], Inches(1.2), Inches(1.9),
         BREED - Inches(2.4), Inches(3.0), grootte=22, kleur=ZACHT)
knoppen[(g.REGELDIA, g.KNOP_START)] = knop(
    dia, 'Start de quiz', (BREED - Inches(3.6)) / 2, Inches(5.4),
    Inches(3.6), Inches(0.9), a.knopnaam(g.REGELDIA, g.KNOP_START),
    GROEN, grootte=22,
    uitlijning=PP_ALIGN.CENTER)
notitie(dia, ['Deze dia is klaar.',
              f'De knop is al gekoppeld aan dia {g.vraagdia(1)}, de eerste '
              f'vraag.'])

# ---------------------------------------------------- de vragen
KNOP_LINKS = Inches(1.2)
KNOP_BREED = BREED - Inches(2.4)
KNOP_HOOG = Inches(0.95)
KNOP_BOVEN = [Inches(3.3), Inches(4.45), Inches(5.6)]

for v in a.VRAGEN:
    # ---- de vraagdia
    dia = nieuwe_dia(prs, f'Vraag {v.nr}')
    dias[v.vraagdia] = dia
    tekstvak(dia, f'{v.punten} punten', BREED - Inches(3.2), Inches(0.45),
             Inches(2.5), Inches(0.6), grootte=18, kleur=ZACHT,
             uitlijning=PP_ALIGN.RIGHT)
    tekstvak(dia, v.vraag, Inches(1.2), Inches(1.5), BREED - Inches(2.4),
             Inches(1.6), grootte=26, vetgedrukt=True)
    for i, (letter, keuze) in enumerate(zip(g.LETTERS, v.keuzes)):
        knoppen[(v.vraagdia, letter)] = knop(
            dia, f'{letter}    {keuze}', KNOP_LINKS, KNOP_BOVEN[i],
            KNOP_BREED, KNOP_HOOG,
            a.knopnaam(v.vraagdia, letter))
    if v.nr == g.VOORBEELDVRAAG:
        notitie(dia, [
            'DIT IS HET VOORBEELD. Deze dia is helemaal bedraad.',
            f'Knop {v.juist} (het juiste antwoord) gaat naar dia '
            f'{v.juistdia}.',
            f'De twee andere knoppen gaan allebei naar dia {g.FOUTDIA()}, '
            f'de ene fout-dia.',
            'Kijk hoe het gedaan is: klik een knop aan en kies Invoegen, '
            'Koppeling.'])
    else:
        notitie(dia, [
            'TE DOEN — drie koppelingen:',
            f'  knop {v.juist} (juist)  ->  dia {v.juistdia}',
            '  de twee andere knoppen  ->  dia ' + str(g.FOUTDIA()),
            'Test met Shift+F5.'])

    # ---- de juist-dia
    dia = nieuwe_dia(prs, f'Juist — vraag {v.nr}', GROEN)
    dias[v.juistdia] = dia
    tekstvak(dia, 'JUIST!', Inches(1.2), Inches(1.6), BREED - Inches(2.4),
             Inches(1.2), grootte=48, vetgedrukt=True)
    tekstvak(dia, [v.juiste_tekst, f'+{v.punten} punten'],
             Inches(1.2), Inches(2.9), BREED - Inches(2.4), Inches(1.8),
             grootte=22, kleur=WIT)
    volgende = (a.vraag(v.nr + 1).vraagdia if v.nr < a.AANTAL_VRAGEN
                else g.EINDDIA())
    knoppen[(v.juistdia, g.KNOP_JUIST)] = knop(
        dia,
        g.KNOP_JUIST if v.nr < a.AANTAL_VRAGEN else 'Naar het einde',
        (BREED - Inches(4.2)) / 2, Inches(5.4), Inches(4.2), Inches(0.9),
        a.knopnaam(v.juistdia, g.KNOP_JUIST), DONKER, grootte=22,
        uitlijning=PP_ALIGN.CENTER)
    if v.nr == g.VOORBEELDVRAAG:
        notitie(dia, ['DIT IS HET VOORBEELD. Deze dia is klaar.',
                      f'De knop gaat naar dia {volgende}: de VRAAGDIA van '
                      f'vraag {v.nr + 1}, niet de juist-dia ervan.'])
    else:
        notitie(dia, ['TE DOEN — één koppeling:',
                      f'  de knop  ->  dia {volgende}'
                      + ('' if v.nr < a.AANTAL_VRAGEN else '  (de einddia)'),
                      'Let op: naar de VRAAGDIA van de volgende vraag, niet '
                      'naar de juist-dia ervan.'])

# ---------------------------------------------------- de fout-dia
dia = nieuwe_dia(prs, 'Helaas', ORANJE)
dias[g.FOUTDIA()] = dia
tekstvak(dia, 'Dat was het niet.', Inches(1.2), Inches(1.8),
         BREED - Inches(2.4), Inches(1.2), grootte=44, vetgedrukt=True)
tekstvak(dia, 'Klik hieronder en probeer het nog eens. Je komt terug bij de '
              'vraag waar je was.',
         Inches(1.2), Inches(3.1), BREED - Inches(2.4), Inches(1.2),
         grootte=22, kleur=WIT)
knoppen[(g.FOUTDIA(), g.KNOP_FOUT)] = knop(
    dia, g.KNOP_FOUT, (BREED - Inches(4.2)) / 2, Inches(5.4), Inches(4.2),
    Inches(0.9), a.knopnaam(g.FOUTDIA(), g.KNOP_FOUT), DONKER, grootte=22,
    uitlijning=PP_ALIGN.CENTER)
notitie(dia, [
    'TE DOEN — één koppeling, en niet naar een dianummer:',
    '  Invoegen, Actie, Hyperlink naar, Laatst bekeken dia.',
    'Daarom is deze ENE dia genoeg voor alle zes de vragen.',
    'Zet je hier een koppeling naar een vaste dia, dan komt iedereen bij '
    'die ene vraag terecht.'])

# ---------------------------------------------------- de einddia
dia = nieuwe_dia(prs, 'Uitgespeeld', DONKERDER)
dias[g.EINDDIA()] = dia
tekstvak(dia, 'Uitgespeeld!', Inches(1.2), Inches(1.9), BREED - Inches(2.4),
         Inches(1.3), grootte=48, vetgedrukt=True,
         uitlijning=PP_ALIGN.CENTER)
tekstvak(dia, f'Je hebt alle {len(g.VRAGEN_RUW)} vragen juist. Dat zijn '
              f'{a.TOTAAL_PUNTEN} punten.',
         Inches(1.2), Inches(3.2), BREED - Inches(2.4), Inches(1.0),
         grootte=24, kleur=ZACHT, uitlijning=PP_ALIGN.CENTER)
knoppen[(g.EINDDIA(), g.KNOP_OPNIEUW)] = knop(
    dia, g.KNOP_OPNIEUW, (BREED - Inches(4.2)) / 2, Inches(5.4),
    Inches(4.2), Inches(0.9), a.knopnaam(g.EINDDIA(), g.KNOP_OPNIEUW),
    GROEN, grootte=22,
    uitlijning=PP_ALIGN.CENTER)
notitie(dia, ['TE DOEN — één koppeling:',
               '  Invoegen, Actie, Hyperlink naar, Eerste dia.',
               f'(Of een gewone koppeling naar dia {g.TITELDIA}.)'])

assert len(dias) == g.AANTAL_DIAS, (
    f'{len(dias)} dia\'s in plaats van {g.AANTAL_DIAS}')

# ====================================================================
#  de koppelingen die al klaar staan
# ====================================================================
gelegd = 0
for k in a.KLAAR_IN_BESTAND:
    vorm = knoppen[(k.dia, k.knop)]
    if k.soort == 'dia':
        vorm.click_action.target_slide = dias[k.doel]
    else:
        sprong(vorm, k.doel)
    gelegd += 1

prs.save(UIT)
print('geschreven:', UIT)
print(f'  {len(dias)} dia\'s, {len(knoppen)} knoppen')
print(f'  {gelegd} koppelingen staan klaar, '
      f'{len(a.TEMAKEN_KOPPELINGEN)} moeten ze zelf maken')
for nr in sorted(dias):
    kop = dias[nr].shapes.title.text_frame.text
    hier = [k.knop for k in a.KOPPELINGEN_PER_DIA[nr]]
    print(f'  dia {nr:>2}  {kop:<18} knoppen: {", ".join(hier)}')
