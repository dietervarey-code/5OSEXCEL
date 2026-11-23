# -*- coding: utf-8 -*-
"""Bouwt de drie documenten van de quizbundel.

  quiz-opdracht.docx          de vijf stappen
  quiz-theorie.docx           de twaalf fiches
  quiz-lerarensleutel.docx    de koppelingskaart, het scorebord en de uitslag

De koppelingskaart staat NIET in de opdracht. Welke knop naar welke dia
springt, is precies wat ze moeten uitzoeken; alleen vraag 1 staat
uitgewerkt, als voorbeeld.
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

OPDRACHT = os.path.join(HIER, g.OPDRACHTBUNDEL)
THEORIE = os.path.join(HIER, g.THEORIEBUNDEL)
SLEUTEL = os.path.join(HIER, g.SLEUTELBUNDEL)
ANTW_KOLOM = 'B'

BLAUW = RGBColor(0x1F, 0x38, 0x64)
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


def fiche_index(doc, waar):
    """Het lijstje waarmee je een fiche in het theorieboekje terugvindt."""
    alinea(doc, waar, vetgedrukt=True, na=6)
    rijen = []
    for deel in f.DELEN:
        stukken = [f"{f.nummer(i)} {kaart['naam']}"
                   for i, kaart in enumerate(f.FICHES)
                   if kaart['deel'] == deel]
        rijen.append([deel, '   ·   '.join(stukken)])
    tabel(doc, ['Deel', 'Fiches'], rijen, breedtes=[4.4, 12.0])


def punten_tabel(doc):
    tabel(doc, ['Stap', 'Wat je doet', 'Waar', 'Min', 'Fiches', 'Pt'],
          [[stap['nr'], stap['titel'], stap['waar'], stap['minuten'],
            ', '.join(str(n) for n in stap['fiches']), o.punten_van(stap)]
           for stap in o.STAPPEN]
          + [['', 'Samen', '', o.MINUTEN, '', o.TOTAAL]],
          breedtes=[1.3, 5.6, 2.6, 1.3, 3.4, 1.2])


def dianaam(nr):
    """Hoe de dia heet in het venster Plaats in dit document."""
    if nr == g.TITELDIA:
        return g.SHOW
    if nr == g.REGELDIA:
        return 'Zo speel je'
    if nr == g.FOUTDIA():
        return 'Helaas'
    if nr == g.EINDDIA():
        return 'Uitgespeeld'
    for v in a.VRAGEN:
        if nr == v.vraagdia:
            return f'Vraag {v.nr}'
        if nr == v.juistdia:
            return f'Juist — vraag {v.nr}'
    raise KeyError(f'dia {nr} bestaat niet')


def doel_tekst(k):
    if k.soort == 'dia':
        return f'dia {k.doel} — {dianaam(k.doel)}'
    return ('Laatst bekeken dia' if k.doel == g.SPRONG_LAATST
            else 'Eerste dia')


def koppelingstabel(doc, koppelingen, breedtes=(2.4, 5.4, 8.6)):
    tabel(doc, ['Op dia', 'Klik je deze knop aan', 'Koppeling naar'],
          [[f'{k.dia} — {dianaam(k.dia)}', k.knop, doel_tekst(k)]
           for k in koppelingen], breedtes=list(breedtes))


def fiche_uit(doc, nummer, kaart):
    kop(doc, f"Fiche {nummer}.  {kaart['naam']}", 1)
    alinea(doc, kaart['wat'], schuin=True, kleur=GRIJS, na=8)
    if kaart.get('formule'):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(10)
        vast(p, kaart['formule'])
    if kaart.get('stappen'):
        kop(doc, 'Zo doe je het', 2, GRIJS)
        for i, stap in enumerate(kaart['stappen'], 1):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(3)
            p.add_run(f'{i}.  ').bold = True
            zin(p, stap)
        doc.add_paragraph()
    if kaart.get('uitleg'):
        kop(doc, 'Waarom', 2, GRIJS)
        for regel in kaart['uitleg']:
            alinea(doc, regel, na=4)
        doc.add_paragraph()
    if kaart.get('voorbeeld'):
        v = kaart['voorbeeld']
        kop(doc, 'Voorbeeld', 2, GRIJS)
        tabel(doc, v['koppen'], v['rijen'], 'Light List Accent 1')
    if kaart.get('weten'):
        kader(doc, 'Ook goed om te weten', kaart['weten'], GRIJS)
    kader(doc, 'De fout die iedereen maakt', [kaart['fout']], ORANJE)


# ====================================================================
#  1. de opdracht
# ====================================================================
doc = Document()
opzet(doc)
kop(doc, g.TITEL, 0)
alinea(doc, g.ONDERTITEL, schuin=True, kleur=GRIJS, na=4)
alinea(doc, 'Naam: ......................................    Klas: ..........',
       na=14)

alinea(doc,
       f'Je bouwt {g.SHOW}: een PowerPoint waar je alleen met de knoppen '
       f'door kan. Juist antwoord? Door naar de volgende vraag. Fout? Terug '
       f'naar waar je was. Daarna maak je in Excel het scorebord dat de '
       f'punten telt en de rangorde geeft.', na=8)
alinea(doc,
       f'{o.MINUTEN} minuten ({o.LESUREN} lesuren), vijf stappen, '
       f'{o.TOTAAL} punten. Er staan nog {o.PUNTEN_BONUS} bonuspunten op het '
       f'einde.', na=8)

kader(doc, 'Wat je krijgt', [
    f'{g.PRESENTATIE} — de show met {g.AANTAL_DIAS} dia\'s. Alle dia\'s, '
    f'alle teksten en alle knoppen staan er al in.',
    f'{g.WERKBOEK} — de zes vragen, en acht spelers met hun antwoorden.',
    f'{g.THEORIEBUNDEL} — {len(f.FICHES)} fiches. Daar staat hoe alles werkt.',
], BLAUW)

kader(doc, 'Wat je NIET zelf moet maken', [
    'De dia\'s. Die staan er alle ' + str(g.AANTAL_DIAS) + ', met hun titel.',
    'De knoppen. Die staan er ook al, op elke vraagdia op dezelfde plaats.',
    'De vragen en de antwoorden. Die staan in de show én in het Excelbestand.',
    'De namen van de spelers en hun antwoorden. Die staan klaar.',
    'WAT JIJ MAAKT ZIJN DE KOPPELINGEN: welke knop naar welke dia springt. '
    'En in Excel: vijf formules.',
], ORANJE)

kader(doc, 'Welke letter is juist?', [
    f'Dat lees je op het blad {g.VRAAG_BLAD} van {g.WERKBOEK}, in de kolom '
    f'Juist. Je moet het dus niet raden — en je moet het ook niet onthouden: '
    f'als jij de quiz bouwt, mag jij de antwoorden kennen.',
    'De speler ziet dat blad niet. Die moet het weten.',
], GRIJS)

fiche_index(doc, f'Waar staat wat in {g.THEORIEBUNDEL}?')
punten_tabel(doc)
alinea(doc, 'De bonus staat achteraan en telt bovenop je punten.',
       schuin=True, kleur=GRIJS, na=10)

for stap in o.STAPPEN:
    paginaeinde(doc)
    kop(doc, f"Stap {stap['nr']} — {stap['titel']}", 1)
    alinea(doc,
           f"{stap['waar']}  ·  {stap['minuten']} minuten  ·  "
           f"{o.punten_van(stap)} punten  ·  fiche "
           + ', '.join(str(n) for n in stap['fiches']),
           schuin=True, kleur=GRIJS, na=8)
    for regel in stap['inleiding']:
        alinea(doc, regel, na=5)
    doc.add_paragraph()

    kop(doc, 'Wat je doet', 2, GRIJS)
    tabel(doc, ['Wat', 'Hoe precies', 'Pt'],
          [[naam, hoe, punten] for naam, hoe, punten in stap['werk']],
          breedtes=[4.6, 10.4, 1.4])

    # ---- het voorbeeld, per stap iets anders
    if stap['nr'] == 1:
        kop(doc, f'Zo is vraag {g.VOORBEELDVRAAG} bedraad (je voorbeeld)',
            2, GRIJS)
        koppelingstabel(doc, a.koppelingen_van_vraag(g.VOORBEELDVRAAG))
        alinea(doc, 'Vier koppelingen per vraag: drie op de vraagdia en één '
                    'op de juist-dia. Voor elke volgende vraag is het '
                    'precies hetzelfde rijtje, met andere dianummers.',
               schuin=True, kleur=GRIJS, na=10)
    if stap['nr'] == 1:
        kop(doc, 'Vul in terwijl je test', 2, GRIJS)
        tabel(doc, g.TEST_STAP1_KOP, [[wat, ''] for wat in g.TEST_STAP1],
              'Table Grid', breedtes=[8.4, 8.0])
    if stap['nr'] == 3:
        kop(doc, 'De dianummers die je nodig hebt', 2, GRIJS)
        tabel(doc, ['Vraag', 'Vraagdia', 'Juist-dia', 'Juiste knop',
                    'De twee foute knoppen gaan naar'],
              [[v.nr, f'{v.vraagdia} — {dianaam(v.vraagdia)}',
                f'{v.juistdia} — {dianaam(v.juistdia)}', v.juist,
                f'dia {g.FOUTDIA()}'] for v in a.VRAGEN
               if v.nr in g.STAP3_VRAGEN],
              breedtes=[1.4, 4.2, 4.6, 2.4, 3.8])
    if stap['nr'] == 4:
        kop(doc, 'Wat er in de eerste cel van elke kolom hoort te staan',
            2, GRIJS)
        voorbeeldcellen = [
            (f'{kl(g.KOL_LETTER1)}{g.RIJ_JUIST}',
             'de juiste letter van vraag 1, opgehaald uit het blad '
             + g.VRAAG_BLAD),
            (f'{kl(g.KOL_LETTER1)}{g.RIJ_PUNTEN}',
             'de punten van vraag 1, uit hetzelfde blad'),
            (f'{kl(g.KOL_PUNTEN1)}{g.SCORE_START}',
             f'de punten die {a.SPELERS[0].naam} op vraag 1 haalde'),
            (f'{kl(g.KOL_TOTAAL)}{g.SCORE_START}',
             f'het totaal van {a.SPELERS[0].naam}'),
            (f'{kl(g.KOL_AANTAL)}{g.SCORE_START}',
             f'op hoeveel vragen {a.SPELERS[0].naam} punten haalde'),
            (f'{kl(g.KOL_RANG)}{g.SCORE_START}',
             f'de plaats van {a.SPELERS[0].naam} in de eindstand'),
        ]
        tabel(doc, ['Cel', 'Wat erin komt', 'Als het klopt staat er'],
              [[cel, wat, a.WAARDEN[cel]] for cel, wat in voorbeeldcellen],
              breedtes=[1.8, 9.8, 4.8], vaste_kolommen=(0,))
        alinea(doc, 'Klopt de eerste cel, sleep dan door. Kijk daarna of de '
                    'LAATSTE cel van die kolom ook klopt — daar zie je of je '
                    'dollartekens goed staan.',
               schuin=True, kleur=GRIJS, na=10)

    if stap['nr'] == 5:
        kop(doc, 'Je testverslag van de quiz van je buur', 2, GRIJS)
        alinea(doc, 'Naam van je buur: '
                    '......................................',
               schuin=True, kleur=GRIJS, na=6)
        tabel(doc, g.TEST_STAP5_KOP,
              [[wat, '', ''] for wat in g.TEST_STAP5],
              'Table Grid', breedtes=[7.4, 2.2, 6.8])

    vragen = o.vragen_van(stap)
    if vragen:
        kop(doc, f'Op het blad {g.UITSLAG_BLAD}', 2, GRIJS)
        tabel(doc, ['Cel', 'Vraag', 'Pt'],
              [[f'{ANTW_KOLOM}{rij}', vraag, 1] for rij, vraag, _a in vragen],
              breedtes=[1.6, 13.4, 1.4])

    kader(doc, 'Je stap is af als…', [stap['klaar'], '',
                                      'CONTROLE  ·  ' + stap['controle']],
          GROEN)
    kader(doc, 'Loop je vast?', stap['vast'], ORANJE)

paginaeinde(doc)
kop(doc, 'Helemaal klaar?', 1)
alinea(doc, 'Loop dit lijstje af met de quiz in de diavoorstelling, niet in '
            'de bewerkweergave.', schuin=True, kleur=GRIJS, na=8)
for regel in [
    'Je kan de quiz van begin tot eind uitspelen zonder één keer naast een '
    'knop te moeten klikken.',
    'Klikken naast een knop doet niets.',
    f'Elk van de {a.AANTAL_VRAGEN * 2} foute knoppen brengt je naar de '
    f'fout-dia, en Probeer opnieuw brengt je terug bij de juiste vraag.',
    'Geen enkele vraag wordt overgeslagen.',
    'Op de einddia kan je opnieuw beginnen.',
    f'In het scorebord rekenen alle {a.AANTAL_CELLEN} cellen, en de laatste '
    f'rij klopt even goed als de eerste.',
    f'De {len(a.ANTWOORDBLAD)} vragen op het blad {g.UITSLAG_BLAD} zijn '
    f'ingevuld.',
]:
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    zin(p, regel)
doc.add_paragraph()

kop(doc, f'Bonus ({o.PUNTEN_BONUS} punten)', 1)
tabel(doc, ['Bonus', 'Wat je doet', 'Fiches', 'Pt'],
      [[b['naam'], b['hoe'], ', '.join(str(n) for n in b['fiches']),
        b['punten']] for b in o.BONUS],
      breedtes=[3.4, 9.6, 1.8, 1.4])

kader(doc, 'Wat je aflevert', [f'{naam} — {wat}' for naam, wat in o.LEVERING]
      + ['Zet je eigen naam in de bestandsnaam. Twee bestanden die allebei '
         'quiz.pptx heten, zijn één bestand.'], BLAUW)
paginanummers(doc, g.SHOW)
doc.save(OPDRACHT)
print('geschreven:', OPDRACHT)


# ====================================================================
#  2. het theorieboekje
# ====================================================================
doc = Document()
opzet(doc)
kop(doc, 'Een quizshow bouwen — de fiches', 0)
alinea(doc, f'PowerPoint en Excel  ·  {len(f.FICHES)} fiches  ·  hoort bij '
            f'{g.OPDRACHTBUNDEL}', schuin=True, kleur=GRIJS, na=12)
fiche_index(doc, 'Zoek je iets? Hier staat het.')
alinea(doc, f'Komt er een Excelfunctie voor die je al kent, dan staat de '
            f'volledige uitleg in {f.FUNCTIEBOEKJE}. Hier staat alleen wat '
            f'je in dit scorebord nodig hebt.', schuin=True, kleur=GRIJS,
       na=10)

deel_nu = None
for i, kaart in enumerate(f.FICHES):
    if kaart['deel'] != deel_nu:
        deel_nu = kaart['deel']
        paginaeinde(doc)
        kop(doc, deel_nu, 0)
    else:
        paginaeinde(doc)
    fiche_uit(doc, f.nummer(i), kaart)
paginanummers(doc, 'Een quizshow bouwen')
doc.save(THEORIE)
print('geschreven:', THEORIE)


# ====================================================================
#  3. de lerarensleutel
# ====================================================================
doc = Document()
opzet(doc)
kop(doc, g.TITEL + ' — sleutel', 0)
alinea(doc, f'{o.MINUTEN} minuten  ·  {o.TOTAAL} punten  ·  '
            f'{o.PUNTEN_BONUS} bonus  ·  niet uitdelen',
       schuin=True, kleur=GRIJS, na=12)

kader(doc, 'In één alinea', [
    f'Ze bouwen een quizshow van {g.AANTAL_DIAS} dia\'s waarin alleen de '
    f'knoppen werken, en een scorebord dat de punten telt. De dia\'s, de '
    f'knoppen en de vragen staan klaar; zij leggen de '
    f'{a.AANTAL_KOPPELINGEN - len(a.KLAAR_IN_BESTAND)} koppelingen die er '
    f'nog niet in zitten, en schrijven vijf formules.',
    f'Van de {o.TOTAAL} punten staan er {o.PUNTEN_POWERPOINT} op '
    f'PowerPoint, {o.PUNTEN_EXCEL} op Excel en {o.TOTAAL - o.PUNTEN_POWERPOINT - o.PUNTEN_EXCEL} '
    f'op de laatste stap, waarin ze elkaars quiz testen.',
], BLAUW)

kop(doc, 'De drie dingen die je klassikaal moet voordoen', 1)
kader(doc, '', [
    '1.  EEN KOPPELING LEGGEN. Klik de vorm aan — op de rand, niet in de '
    'tekst — Invoegen, Koppeling, Plaats in dit document, kies de dia. Doe '
    'het één keer op het scherm. Daarna kunnen ze het.',
    '2.  LAATST BEKEKEN DIA. Dit is het enige echte idee van de hele '
    'bundel: omdat die knop niet weet waar hij naartoe gaat, volstaat ÉÉN '
    f'fout-dia voor alle {a.AANTAL_VRAGEN} vragen. Laat zien wat er gebeurt '
    'als je er wél een vast dianummer in zet: dan komt iedereen bij vraag 1 '
    'terecht, en bij vraag 1 lijkt het te werken.',
    '3.  DE MUISKLIK UIT. Start een quiz en klik vijf keer naast de '
    'knoppen: je staat aan het einde zonder één vraag beantwoord te hebben. '
    'Zet dan Overgangen, Bij muisklik uit, Toepassen op alles. Dertig '
    'seconden werk, en het is het verschil tussen een quiz en een '
    'diavoorstelling.',
], ORANJE)

kop(doc, 'De koppelingskaart', 1)
alinea(doc, f'Alle {a.AANTAL_KOPPELINGEN} koppelingen. De eerste '
            f'{len(a.KLAAR_IN_BESTAND)} staan al in het startbestand; de '
            f'andere {len(a.TEMAKEN_KOPPELINGEN)} maken zij.',
       schuin=True, kleur=GRIJS, na=8)
tabel(doc, ['Op dia', 'Knop', 'Springt naar', 'Klaar?'],
      [[f'{k.dia} — {dianaam(k.dia)}', k.knop, doel_tekst(k),
        'staat klaar' if k in a.KLAAR_IN_BESTAND else 'zij']
       for k in a.KOPPELINGEN],
      breedtes=[4.0, 3.6, 6.6, 2.2])

kop(doc, f'Het proefje van stap 1 (vraag {g.STAP1_VRAAG})', 2, GRIJS)
_v2 = a.vraag(g.STAP1_VRAAG)
tabel(doc, g.TEST_STAP1_KOP,
      list(zip(g.TEST_STAP1,
               [f'dia {_v2.juistdia} — {dianaam(_v2.juistdia)}',
                f'dia {g.FOUTDIA()} — {dianaam(g.FOUTDIA())}',
                f'dia {_v2.vraagdia} — {dianaam(_v2.vraagdia)}, dus terug '
                f'bij vraag {g.STAP1_VRAAG}',
                f'weer dia {_v2.vraagdia}. Laatst bekeken dia weet van '
                f'welke vraag je komt'])),
      breedtes=[7.4, 9.0])

paginaeinde(doc)
kop(doc, 'Het scorebord', 1)
alinea(doc, f'De vijf formules. Elke formule gaat één keer getypt en dan '
            f'doorgesleept; samen vullen ze {a.AANTAL_CELLEN} cellen.',
       schuin=True, kleur=GRIJS, na=8)
tabel(doc, ['Cel', 'Formule', 'Geeft', 'Slepen'],
      [[f'{kl(g.KOL_LETTER1)}{g.RIJ_JUIST}',
        a.CELLEN[f'{kl(g.KOL_LETTER1)}{g.RIJ_JUIST}'],
        a.WAARDEN[f'{kl(g.KOL_LETTER1)}{g.RIJ_JUIST}'], 'naar rechts'],
       [f'{kl(g.KOL_LETTER1)}{g.RIJ_PUNTEN}',
        a.CELLEN[f'{kl(g.KOL_LETTER1)}{g.RIJ_PUNTEN}'],
        a.WAARDEN[f'{kl(g.KOL_LETTER1)}{g.RIJ_PUNTEN}'], 'naar rechts'],
       [f'{kl(g.KOL_PUNTEN1)}{g.SCORE_START}',
        a.CELLEN[f'{kl(g.KOL_PUNTEN1)}{g.SCORE_START}'],
        a.WAARDEN[f'{kl(g.KOL_PUNTEN1)}{g.SCORE_START}'],
        'rechts én naar beneden'],
       [f'{kl(g.KOL_TOTAAL)}{g.SCORE_START}',
        a.CELLEN[f'{kl(g.KOL_TOTAAL)}{g.SCORE_START}'],
        a.WAARDEN[f'{kl(g.KOL_TOTAAL)}{g.SCORE_START}'], 'naar beneden'],
       [f'{kl(g.KOL_AANTAL)}{g.SCORE_START}',
        a.CELLEN[f'{kl(g.KOL_AANTAL)}{g.SCORE_START}'],
        a.WAARDEN[f'{kl(g.KOL_AANTAL)}{g.SCORE_START}'], 'naar beneden'],
       [f'{kl(g.KOL_RANG)}{g.SCORE_START}',
        a.CELLEN[f'{kl(g.KOL_RANG)}{g.SCORE_START}'],
        a.WAARDEN[f'{kl(g.KOL_RANG)}{g.SCORE_START}'], 'naar beneden'],
       ['bonus', a.FORMULE_WINNAAR, a.WINNAAR.naam, '—']],
      breedtes=[1.6, 9.0, 2.2, 3.6], vaste_kolommen=(0, 1))

kop(doc, 'De volledige eindstand', 2, GRIJS)
tabel(doc, ['Rij', 'Speler'] + [f'V{v.nr}' for v in a.VRAGEN]
      + [f'P{v.nr}' for v in a.VRAGEN] + ['Totaal', 'Juist', 'Rang'],
      [[s.rij_nr, s.naam] + list(s.letters) + list(s.punten)
       + [s.totaal, s.aantal_juist, a.RANG[s.naam]] for s in a.SPELERS],
      breedtes=[1.0, 2.4] + [0.7] * (a.AANTAL_VRAGEN * 2) + [1.4, 1.2, 1.1])

kop(doc, f'Het blad {g.UITSLAG_BLAD}', 2, GRIJS)
tabel(doc, ['Cel', 'Vraag', 'Antwoord'],
      [[f'{ANTW_KOLOM}{a.UITSLAG_START + i}', vraag, antwoord]
       for i, (vraag, antwoord) in enumerate(a.ANTWOORDBLAD)],
      breedtes=[1.6, 10.4, 4.4])

kader(doc, 'Twee dingen die ze hier leren en die niet in de vragen staan', [
    f'Aantal juist en punten zeggen niet hetzelfde. {a.SPELERS[0].naam} en '
    f'{a.WINNAAR.naam} hebben allebei {a.WINNAAR.aantal_juist} vragen juist, '
    f'maar {a.WINNAAR.naam} wint met {a.WINNAAR.totaal} tegen '
    f'{a.SPELERS[0].totaal}. Wie de moeilijke vraag pakt, wint.',
    f'Bij een gelijke stand geeft RANG twee keer dezelfde plaats en slaat '
    f'de volgende over. {" en ".join(a.GELIJKE_SPELERS)} staan allebei op '
    f'{a.RANG_GELIJK}; plaats {a.RANG_ONTBREEKT} bestaat niet. Dat is geen '
    f'fout in hun formule — dat is hoe een rangschikking werkt.',
], BLAUW)

paginaeinde(doc)
kop(doc, 'Nakijken', 1)
kader(doc, 'De quiz: twee minuten per leerling', [
    'Een koppeling naar de verkeerde dia is in de bewerkweergave '
    'onzichtbaar. Je ziet het alleen door te spelen, en dat hoeft niet lang '
    'te duren.',
    'RONDE 1 — speel alles juist. Je moet in zes klikken bij de einddia '
    'staan, en onderweg elke vraag één keer zien. Zie je een vraag twee '
    'keer of sla je er een over, dan wijst een knop Volgende vraag naar de '
    'verkeerde dia.',
    f'RONDE 2 — speel alles fout. Je moet {a.AANTAL_VRAGEN} keer op de '
    f'fout-dia komen en telkens terugkeren naar DEZELFDE vraag. Kom je '
    f'ergens anders uit, dan staat er op de fout-dia een koppeling naar een '
    f'vast dianummer in plaats van naar Laatst bekeken dia.',
    'RONDE 3 — klik vijf keer naast een knop. Er mag niets gebeuren.',
], GROEN)

kader(doc, 'Het scorebord: kijk naar de LAATSTE rij', [
    f'De eerste rij klopt bijna altijd. De fouten met dollartekens zie je '
    f'pas onderaan: kijk naar rij {a.SCORE_EIND}.',
    f'Staat er bij iedereen plaats 1, dan staat het bereik van RANG.GELIJK '
    f'zonder dollartekens.',
    f'Staan in de kolommen {kl(g.KOL_PUNTEN1 + 1)} tot '
    f'{kl(g.KOL_PUNTEN1 + a.AANTAL_VRAGEN - 1)} dezelfde getallen als in '
    f'{kl(g.KOL_PUNTEN1)}, dan hebben ze $B$2 getypt in plaats van B$2.',
    'Getallen met de hand ingetypt in plaats van een formule? Klik in de '
    'cel en kijk naar de formulebalk, of zet Formules, Formules weergeven '
    'aan (Ctrl+`). Dan zie je in één oogopslag welke cellen leeg van formule '
    'zijn.',
], ORANJE)

kop(doc, 'Hoeveel tijd echt?', 1)
kader(doc, '', [
    f'Op papier {o.MINUTEN} minuten, dus {o.LESUREN} lesuren. Met een groep '
    f'die PowerPoint nog nooit anders dan als diavoorstelling gebruikt '
    f'heeft, reken je er vier.',
    'Stap 1 duurt langer dan de 25 minuten die er staan — niet door de '
    'koppelingen, maar doordat ze eerst willen spelen. Laat dat gebeuren, '
    'het is de motivatie van de hele les.',
    'Stap 2 is het snelste kwartier van het jaar: één vinkje. Sla het niet '
    'over, want zonder dat vinkje is hun quiz in twee klikken uitgespeeld.',
    'Stap 4 is het uur dat je kan laten vallen als het krap wordt. De '
    'PowerPointkant staat op zichzelf, en het scorebord kan ook een week '
    'later.',
    'Stap 5 kost meer tijd dan je denkt en levert het meeste op. Twee '
    'leerlingen die elkaars quiz stukspelen, vinden meer fouten dan jij in '
    'een halve avond verbeteren.',
], BLAUW)

kop(doc, 'Waarom de vragen over de leerstof gaan', 1)
alinea(doc,
       'De zes vragen gaan over wat ze dit trimester gezien hebben: '
       + ', '.join(v.gaat_over for v in a.VRAGEN) + '. Dat is geen '
       'toevalligheid. Wie de quiz bouwt, leest elke vraag en elk antwoord '
       'drie keer — bij het bedraden, bij het testen, en als zijn buur hem '
       'speelt. Het is de enige herhalingsoefening die ze uit zichzelf twee '
       'keer doen.', na=8)
alinea(doc,
       'Willen ze eigen vragen (de bonus), laat ze dan begaan. De twee '
       'eigen vragen mogen over om het even wat gaan — de koppelingen zijn '
       'dezelfde, en dat is wat je quoteert.', na=8)
paginanummers(doc, 'Sleutel — ' + g.SHOW)
doc.save(SLEUTEL)
print('geschreven:', SLEUTEL)
