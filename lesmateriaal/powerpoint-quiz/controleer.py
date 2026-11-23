# -*- coding: utf-8 -*-
"""Kijkt na of de gegevens, de show, het scorebord en de documenten passen.

Het bijzondere aan deze bundel is dat de oefening IN een bestand zit: de
koppelingen die er nog niet in zitten, zijn het werk. Deze controle leest
daarom het pptx-bestand echt open en kijkt twee dingen na:

  1. staan de koppelingen die klaar moeten staan er, en wijzen ze juist?
  2. staan de andere er NIET in, en is de muisklik nog niet uitgezet?

Punt 2 is even belangrijk als punt 1. Doe ik per ongeluk het werk van de
leerling in het startbestand, dan is de bundel leeg.
"""
import collections
import importlib.util
import os
import re
import sys
from docx import Document
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter as kl
from pptx import Presentation
from pptx.enum.action import PP_ACTION
from pptx.oxml.ns import qn

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, bestand):
    s = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


g = laad('g', 'gegevens.py')
a = laad('a', 'antwoorden.py')
o = laad('o', 'oefeningen.py')
f = laad('f', 'fiches.py')

FOUTEN, GETELD = [], collections.Counter()


def eis(voorwaarde, bericht):
    if not voorwaarde:
        FOUTEN.append(bericht)
    return bool(voorwaarde)


def doc_tekst(pad):
    doc = Document(pad)
    stukken = [p.text for p in doc.paragraphs]
    for t in doc.tables:
        for rij in t.rows:
            stukken.extend(c.text for c in rij.cells)
    return '\n'.join(stukken)


# ======================================================================
#  1. de vragen
# ======================================================================
for v in a.VRAGEN:
    eis(v.juist in g.LETTERS, f'vraag {v.nr}: {v.juist!r} is geen letter')
    eis(v.punten > 0, f'vraag {v.nr}: geen punten')
    eis(len(v.keuzes) == len(g.LETTERS), f'vraag {v.nr}: geen drie keuzes')
    eis(len(set(v.keuzes)) == 3, f'vraag {v.nr}: twee keer dezelfde keuze')
    eis(v.vraag.endswith('?'), f'vraag {v.nr}: geen vraagteken')
    eis(all(len(k) > 8 for k in v.keuzes),
        f'vraag {v.nr}: een keuze van één woord valt te hard op')
    eis(v.gaat_over, f'vraag {v.nr}: er staat niet over welke leerstof hij gaat')
    GETELD['vragen nagekeken'] += 1

eis(set(v.juist for v in a.VRAGEN) == set(g.LETTERS),
    'niet elke letter is ergens het juiste antwoord — wie overal dezelfde '
    'letter klikt, mag niet ver komen')
eis(len({v.punten for v in a.VRAGEN}) > 1,
    'elke vraag is evenveel waard — dan zegt de rangorde niets meer dan het '
    'aantal juiste antwoorden')
eis(len({v.gaat_over for v in a.VRAGEN}) == a.AANTAL_VRAGEN,
    'twee vragen gaan over dezelfde leerstof')
_lengtes = [len(v.juiste_tekst) for v in a.VRAGEN]
for v in a.VRAGEN:
    _andere = [len(k) for k in v.keuzes if k != v.juiste_tekst]
    eis(len(v.juiste_tekst) <= max(_andere) + 25,
        f'vraag {v.nr}: het juiste antwoord is veel langer dan de andere — '
        'dan is het te raden zonder de leerstof te kennen')

# ======================================================================
#  2. de koppelingskaart
# ======================================================================
ALLE_DIAS = set(range(1, g.AANTAL_DIAS + 1))
eis({k.dia for k in a.KOPPELINGEN} == ALLE_DIAS,
    f'niet elke dia heeft een knop: '
    f'{sorted(ALLE_DIAS - {k.dia for k in a.KOPPELINGEN})} — daar loopt de '
    'speler vast')

for k in a.KOPPELINGEN:
    eis(1 <= k.dia <= g.AANTAL_DIAS, f'koppeling op dia {k.dia}, die niet bestaat')
    if k.soort == 'dia':
        eis(1 <= k.doel <= g.AANTAL_DIAS,
            f'dia {k.dia}, knop {k.knop}: springt naar dia {k.doel}, die '
            'niet bestaat')
        eis(k.doel != k.dia,
            f'dia {k.dia}, knop {k.knop}: springt naar zichzelf')
    else:
        eis(k.doel in (g.SPRONG_LAATST, g.SPRONG_EERSTE),
            f'dia {k.dia}: onbekende sprong {k.doel!r}')
    eis(k.waarom, f'dia {k.dia}, knop {k.knop}: er staat niet waarom')
    GETELD['koppelingen nagekeken'] += 1

# de knop van het juiste antwoord gaat naar de juist-dia, de andere naar
# de ENE fout-dia
for v in a.VRAGEN:
    op_dia = {k.knop: k for k in a.KOPPELINGEN_PER_DIA[v.vraagdia]}
    eis(set(op_dia) == set(g.LETTERS),
        f'vraagdia {v.vraagdia}: de knoppen zijn {sorted(op_dia)}')
    eis(op_dia[v.juist].doel == v.juistdia,
        f'vraag {v.nr}: de juiste knop gaat naar dia {op_dia[v.juist].doel} '
        f'in plaats van naar {v.juistdia}')
    for letter in g.LETTERS:
        if letter != v.juist:
            eis(op_dia[letter].doel == g.FOUTDIA(),
                f'vraag {v.nr}, knop {letter}: gaat naar dia '
                f'{op_dia[letter].doel} in plaats van naar de fout-dia')
    # en de knop op de juist-dia gaat naar de VRAAGDIA van de volgende
    volgende = a.KOPPELINGEN_PER_DIA[v.juistdia][0]
    verwacht = (a.vraag(v.nr + 1).vraagdia if v.nr < a.AANTAL_VRAGEN
                else g.EINDDIA())
    eis(volgende.doel == verwacht,
        f'vraag {v.nr}: de knop {volgende.knop} gaat naar dia '
        f'{volgende.doel} in plaats van naar {verwacht}')
    if v.nr < a.AANTAL_VRAGEN:
        eis(volgende.doel != a.vraag(v.nr + 1).juistdia,
            f'vraag {v.nr}: de knop gaat naar de JUIST-dia van de volgende '
            'vraag — dan slaat de speler die vraag over')

# elke dia moet te bereiken zijn vanaf de titeldia
bereikt, rand = {g.TITELDIA}, [g.TITELDIA]
while rand:
    hier = rand.pop()
    for k in a.KOPPELINGEN_PER_DIA[hier]:
        if k.soort == 'dia' and k.doel not in bereikt:
            bereikt.add(k.doel); rand.append(k.doel)
eis(bereikt == ALLE_DIAS,
    f'deze dia\'s zijn vanaf de titeldia niet te bereiken: '
    f'{sorted(ALLE_DIAS - bereikt)}')

eis(len([k for k in a.KOPPELINGEN if k.doel == g.SPRONG_LAATST]) == 1,
    'er is niet precies één knop met Laatst bekeken dia — net die ene maakt '
    'dat één fout-dia volstaat')
eis(len(a.KLAAR_IN_BESTAND) < len(a.TEMAKEN_KOPPELINGEN),
    f'er staan er al {len(a.KLAAR_IN_BESTAND)} klaar en ze moeten er maar '
    f'{len(a.TEMAKEN_KOPPELINGEN)} maken — dan is het geen opdracht meer')
eis({k.dia for k in a.KLAAR_IN_BESTAND} ==
    {g.TITELDIA, g.REGELDIA, g.vraagdia(g.VOORBEELDVRAAG),
     g.juistdia(g.VOORBEELDVRAAG)},
    'het voorbeeld in het startbestand is niet precies vraag '
    f'{g.VOORBEELDVRAAG}')

# ======================================================================
#  3. de presentatie zelf
# ======================================================================
PAD_PPTX = os.path.join(HIER, g.PRESENTATIE)
if not eis(os.path.exists(PAD_PPTX),
           f'{g.PRESENTATIE} bestaat niet — draai eerst maak-presentatie.py'):
    pass
else:
    prs = Presentation(PAD_PPTX)
    dias = list(prs.slides)
    eis(len(dias) == g.AANTAL_DIAS,
        f'{len(dias)} dia\'s in plaats van {g.AANTAL_DIAS}')

    def nummer_van(dia):
        return dias.index(dia) + 1

    for nr, dia in enumerate(dias, start=1):
        # een echte titel: dat is wat "Plaats in dit document" toont
        kop = dia.shapes.title
        eis(kop is not None and kop.text_frame.text.strip(),
            f'dia {nr} heeft geen titel — in het venster Plaats in dit '
            'document staat er dan alleen "Dia ' + str(nr) + '"')
        eis(dia.has_notes_slide
            and dia.notes_slide.notes_text_frame.text.strip(),
            f'dia {nr} heeft geen notities — daar staat wat er nog moet '
            'gebeuren')
        GETELD["dia's nagekeken"] += 1

    titels = [dia.shapes.title.text_frame.text for dia in dias]
    eis(len(set(titels)) == len(titels),
        f'twee dia\'s hebben dezelfde titel: '
        f'{[t for t, n in collections.Counter(titels).items() if n > 1]} — '
        'dan zijn ze in het koppelvenster niet uit elkaar te houden')

    # de knoppen, en hun koppelingen
    vormen = {}
    for nr, dia in enumerate(dias, start=1):
        for vorm in dia.shapes:
            if vorm.name.startswith('knop-'):
                vormen[(nr, vorm.name)] = vorm
    verwacht = {(k.dia, k.vorm) for k in a.KOPPELINGEN}
    eis(set(vormen) == verwacht,
        f'de knoppen in het bestand komen niet overeen met de kaart. '
        f'te veel: {sorted(set(vormen) - verwacht)}; '
        f'te weinig: {sorted(verwacht - set(vormen))}')

    for k in a.KOPPELINGEN:
        vorm = vormen.get((k.dia, k.vorm))
        if vorm is None:
            continue
        actie = vorm.click_action
        if k in a.KLAAR_IN_BESTAND:
            if k.soort == 'dia':
                eis(actie.action == PP_ACTION.NAMED_SLIDE
                    and nummer_van(actie.target_slide) == k.doel,
                    f'dia {k.dia}, knop {k.knop}: zou naar dia {k.doel} '
                    f'moeten springen maar doet dat niet')
            else:
                eis(actie.action != PP_ACTION.NONE,
                    f'dia {k.dia}, knop {k.knop}: de sprong staat er niet in')
            GETELD['klaargezette koppelingen nagekeken'] += 1
        else:
            eis(actie.action == PP_ACTION.NONE,
                f'dia {k.dia}, knop {k.knop}: er zit AL een koppeling in. '
                'Dat is nu net het werk van de leerling')
            GETELD['open gelaten koppelingen nagekeken'] += 1

    # de knoppen van elke vraagdia staan op dezelfde plaats
    plaatsen = collections.defaultdict(set)
    for v in a.VRAGEN:
        for letter in g.LETTERS:
            vorm = vormen[(v.vraagdia, a.knopnaam(v.vraagdia, letter))]
            plaatsen[letter].add((vorm.left, vorm.top, vorm.width,
                                  vorm.height))
    for letter, plekken in plaatsen.items():
        eis(len(plekken) == 1,
            f'knop {letter} staat niet op elke vraagdia op dezelfde plaats '
            '— dan dansen de knoppen tijdens het spelen')

    # de muisklik mag NOG NIET uitgezet zijn: dat is stap 2
    uitgezet = [nr for nr, dia in enumerate(dias, start=1)
                for tr in dia._element.findall(qn('p:transition'))
                if tr.get('advClick') == '0']
    eis(not uitgezet,
        f'op dia {uitgezet} staat de muisklik al uit — dan is stap 2 van de '
        'opdracht al gedaan')

    # de fout-dia mag het juiste antwoord niet verklappen
    foutdia = dias[g.FOUTDIA() - 1]
    fouttekst = ' '.join(vorm.text_frame.text for vorm in foutdia.shapes
                         if vorm.has_text_frame).lower()
    for v in a.VRAGEN:
        eis(v.juiste_tekst.lower() not in fouttekst,
            f'de fout-dia verklapt het juiste antwoord van vraag {v.nr}')
    eis(str(g.FOUTDIA()) not in fouttekst,
        'op de fout-dia staat een dianummer in de tekst — dat hoort in de '
        'koppeling, niet op het scherm')

    # de notities van een open dia moeten zeggen wat er te doen is
    open_dias = {k.dia for k in a.TEMAKEN_KOPPELINGEN}
    for nr in sorted(open_dias):
        notities = dias[nr - 1].notes_slide.notes_text_frame.text
        eis('TE DOEN' in notities,
            f'dia {nr}: in de notities staat niet wat er nog moet gebeuren')
        GETELD['notities nagekeken'] += 1
    for nr in sorted({k.dia for k in a.KLAAR_IN_BESTAND}):
        notities = dias[nr - 1].notes_slide.notes_text_frame.text
        eis('TE DOEN' not in notities,
            f'dia {nr} staat klaar, maar in de notities staat TE DOEN')

# ======================================================================
#  4. het scorebord
# ======================================================================
PAD_XLSX = os.path.join(HIER, g.WERKBOEK)
if not eis(os.path.exists(PAD_XLSX),
           f'{g.WERKBOEK} bestaat niet — draai eerst maak-startbestand.py'):
    pass
else:
    wb = load_workbook(PAD_XLSX)
    for blad in ('Start', g.VRAAG_BLAD, g.SCORE_BLAD, g.UITSLAG_BLAD):
        eis(blad in wb.sheetnames, f'het blad {blad} ontbreekt')

    # geen enkele formule in het startbestand: alles is hun werk
    for ws in wb.worksheets:
        formules = [c.coordinate for rij in ws.iter_rows() for c in rij
                    if isinstance(c.value, str) and c.value.startswith('=')]
        eis(not formules,
            f'{ws.title}: er staan al formules in ({formules[:3]})')

    ws = wb[g.VRAAG_BLAD]
    for i, titel in enumerate(g.VRAAG_KOP, start=1):
        eis(ws.cell(row=g.VRAAG_KOPRIJ, column=i).value == titel,
            f'{g.VRAAG_BLAD}: koprij verschilt in kolom {kl(i)}')
    for i, v in enumerate(a.VRAGEN):
        for k, waarde in enumerate(v.rij(), start=1):
            gevonden = ws.cell(row=g.VRAAG_START + i, column=k).value
            eis(gevonden == waarde,
                f'{g.VRAAG_BLAD} {kl(k)}{g.VRAAG_START + i}: {gevonden!r} in '
                f'plaats van {waarde!r}')
            GETELD['vraagcellen nagekeken'] += 1

    ws = wb[g.SCORE_BLAD]
    for i, v in enumerate(a.VRAGEN):
        eis(ws.cell(row=g.RIJ_NUMMER, column=g.KOL_LETTER1 + i).value == v.nr,
            f'{g.SCORE_BLAD}: het vraagnummer boven kolom '
            f'{kl(g.KOL_LETTER1 + i)} klopt niet — daar zoekt VERT.ZOEKEN op')
    for i, titel in enumerate(g.SCORE_KOP, start=1):
        eis(ws.cell(row=g.SCORE_KOPRIJ, column=i).value == titel,
            f'{g.SCORE_BLAD}: koprij verschilt in kolom {kl(i)}')
    for s in a.SPELERS:
        eis(ws.cell(row=s.rij_nr, column=g.KOL_SPELER).value == s.naam,
            f'{g.SCORE_BLAD} rij {s.rij_nr}: verkeerde speler')
        for i, letter in enumerate(s.letters):
            eis(ws.cell(row=s.rij_nr,
                        column=g.KOL_LETTER1 + i).value == letter,
                f'{g.SCORE_BLAD} {kl(g.KOL_LETTER1 + i)}{s.rij_nr}: '
                f'verkeerde letter')
            GETELD['antwoordcellen nagekeken'] += 1
    # alles wat zij maken, moet leeg zijn
    for cel in a.CELLEN:
        eis(ws[cel].value is None,
            f'{g.SCORE_BLAD} {cel} is niet leeg — dat is hun werk')
        GETELD['lege cellen nagekeken'] += 1

    ws = wb[g.UITSLAG_BLAD]
    for i, (vraag, _antwoord) in enumerate(a.ANTWOORDBLAD):
        rij = a.UITSLAG_START + i
        eis(ws.cell(row=rij, column=1).value == vraag,
            f'{g.UITSLAG_BLAD} rij {rij}: de vraag wijkt af')
        eis(ws.cell(row=rij, column=2).value is None,
            f'{g.UITSLAG_BLAD} rij {rij}: de antwoordcel is niet leeg')

# ======================================================================
#  5. de formules
# ======================================================================
for cel, formule in a.CELLEN.items():
    eis(formule.startswith('='), f'{cel}: {formule!r} is geen formule')
    eis(';' in formule or formule.count('(') == 1,
        f'{cel}: {formule!r} — een Nederlandstalige Excel scheidt met een '
        'puntkomma')
    eis(',' not in formule.replace('">0"', ''),
        f'{cel}: {formule!r} bevat een komma als scheidingsteken')
    GETELD['formules nagekeken'] += 1

# de dollartekens die de les uitmaken
_p1 = f'{kl(g.KOL_PUNTEN1)}{g.SCORE_START}'
eis(f'${kl(g.KOL_LETTER1)}' not in a.CELLEN[_p1],
    f'{_p1}: de kolom staat vast met een dollarteken — dan geeft elke vraag '
    'dezelfde punten')
eis(f'{g.RIJ_JUIST}' in a.CELLEN[_p1] and '$' in a.CELLEN[_p1],
    f'{_p1}: de rij staat niet vast — dan schuift de juiste letter mee naar '
    'beneden')
_rang = f'{kl(g.KOL_RANG)}{g.SCORE_START}'
eis(a.CELLEN[_rang].count('$') >= 4,
    f'{_rang}: het bereik van RANG.GELIJK staat niet vast')
eis('ONWAAR' in a.CELLEN[f'{kl(g.KOL_LETTER1)}{g.RIJ_JUIST}'],
    'VERT.ZOEKEN zonder ONWAAR geeft hier stilletjes het verkeerde antwoord')

# de fiches moeten dezelfde formules tonen als de sleutel
_in_fiches = {k.get('formule') for k in f.FICHES if k.get('formule')}
for formule in _in_fiches:
    eis(formule in a.CELLEN.values(),
        f'in een fiche staat {formule!r}, en die formule komt in het '
        'scorebord niet voor — dan loopt de theorie uit de pas')
    GETELD['fiche-formules nagekeken'] += 1

# ======================================================================
#  6. de opdracht, de fiches en de punten
# ======================================================================
eis(o.TOTAAL == 100, f'de bundel staat op {o.TOTAAL} punten')
eis(o.MINUTEN == g.LESUREN * g.MINUTEN_PER_LESUUR,
    f'{o.MINUTEN} minuten bij {g.LESUREN} lesuren van '
    f'{g.MINUTEN_PER_LESUUR} minuten')
eis([s['nr'] for s in o.STAPPEN] == list(range(1, len(o.STAPPEN) + 1)),
    'de stappen zijn niet doorlopend genummerd')
eis(o.PUNTEN_BONUS < o.TOTAAL // 5,
    'de bonus weegt te zwaar tegenover de opdracht zelf')

for stap in o.STAPPEN:
    eis(stap['waar'] in ('PowerPoint', 'Excel', 'beide'),
        f"stap {stap['nr']}: {stap['waar']!r}")
    eis(stap['minuten'] >= 10, f"stap {stap['nr']}: te kort")
    eis(stap['werk'], f"stap {stap['nr']}: er valt niets te doen")
    eis(stap['klaar'] and stap['controle'] and stap['vast'],
        f"stap {stap['nr']}: klaar, controle of vast ontbreekt")
    for naam, hoe, punten in stap['werk']:
        eis(punten > 0, f"stap {stap['nr']}: {naam!r} zonder punten")
        eis(len(hoe) > 40,
            f"stap {stap['nr']}: de uitleg bij {naam!r} is te vaag ({hoe!r})")
    for n in stap['fiches']:
        eis(f.FICHE_START <= n <= f.LAATSTE,
            f"stap {stap['nr']}: fiche {n} bestaat niet")
    GETELD['stappen nagekeken'] += 1

verwezen = {n for stap in o.STAPPEN for n in stap['fiches']}
verwezen |= {n for b in o.BONUS for n in b['fiches']}
alle = set(range(f.FICHE_START, f.LAATSTE + 1))
eis(verwezen == alle,
    f'naar deze fiches verwijst niets: {sorted(alle - verwezen)}')
for i, kaart in enumerate(f.FICHES):
    eis(kaart['deel'] in f.DELEN, f"fiche {f.nummer(i)}: onbekend deel")
    eis(kaart.get('wat') and kaart.get('fout'),
        f'fiche {f.nummer(i)} is niet volledig')
    eis(kaart.get('stappen'), f'fiche {f.nummer(i)} zegt niet hoe het moet')
    GETELD['fiches nagekeken'] += 1
volgorde = [k['deel'] for k in f.FICHES]
eis(volgorde == sorted(volgorde, key=f.DELEN.index),
    'de fiches van de delen staan door elkaar')

# geen vraag zonder plaats op het blad Uitslag
eis(sum(len(s.get('vragen', [])) for s in o.STAPPEN) == len(a.ANTWOORDBLAD),
    'niet elke vraag van het blad Uitslag staat bij een stap')

# ======================================================================
#  7. de documenten
# ======================================================================
for naam in (g.OPDRACHTBUNDEL, g.THEORIEBUNDEL, g.SLEUTELBUNDEL):
    eis(os.path.exists(os.path.join(HIER, naam)),
        f'{naam} bestaat niet — draai eerst maak-documenten.py')

pad = os.path.join(HIER, g.OPDRACHTBUNDEL)
if os.path.exists(pad):
    tekst = doc_tekst(pad)
    for naam in (g.PRESENTATIE, g.WERKBOEK, g.THEORIEBUNDEL):
        eis(naam in tekst, f'de opdracht noemt {naam} nergens')
    eis(str(o.TOTAAL) in tekst, 'de opdracht noemt het totaal niet')
    # de antwoorden van het blad Uitslag mogen er niet in staan
    for vraag, antwoord in a.ANTWOORDBLAD:
        if isinstance(antwoord, str):
            eis(antwoord not in tekst,
                f'de opdracht verklapt het antwoord {antwoord!r}')
    eis(str(a.HOOGSTE) not in tekst,
        f'de score van de winnaar ({a.HOOGSTE}) staat in de opdracht')
    eis(a.WINNAAR.naam not in tekst,
        f'de winnaar ({a.WINNAAR.naam}) staat met naam in de opdracht')
    # de invultabellen: alles waar de opdracht naar verwijst, moet er ook
    # echt zijn. Een opdracht die zegt "vul de tabel hieronder in" terwijl
    # die tabel niet bestaat, kost een kwartier klasgeroezemoes.
    for regel in g.TEST_STAP1 + g.TEST_STAP5:
        eis(regel in tekst,
            f'de invulregel {regel!r} staat niet in de opdracht')
        GETELD['invulregels nagekeken'] += 1
    eis(len(g.TEST_STAP1) >= 3,
        'het proefje van stap 1 heeft minder dan drie regels — dan testen '
        'ze de foute knop niet')
    eis(len(g.TEST_STAP5) >= 4,
        'het testverslag van stap 5 heeft minder dan vier regels; de vier '
        'dingen die stukgaan zijn: vooruit zonder te antwoorden, de '
        'terugsprong, een overgeslagen vraag en de einddia')
    for kop_tekst in g.TEST_STAP1_KOP + g.TEST_STAP5_KOP:
        eis(kop_tekst in tekst,
            f'de kolomtitel {kop_tekst!r} van een invultabel ontbreekt')
    eis('werkblad' not in tekst.lower(),
        'de opdracht verwijst naar een werkblad, en dat bestaat in deze '
        'bundel niet')

    # maar de speler van het voorbeeld hoort er juist wel in
    eis(a.SPELERS[0].naam in tekst,
        'de opdracht noemt het voorbeeldlid van het scorebord niet')
    # Welke letter juist is, mag de bouwer weten — dat staat in het blad
    # Vragen. Wat stap 1 moet opleveren, mag er NIET uitgeschreven staan:
    # daar moeten ze het voorbeeld van vraag 1 voor navolgen.
    eis(f'dia {g.juistdia(g.STAP1_VRAAG)}' not in tekst,
        f'de opdracht noemt de juist-dia van vraag {g.STAP1_VRAAG} '
        '(dia ' + str(g.juistdia(g.STAP1_VRAAG)) + ') — dan is stap 1 '
        'overschrijfwerk')
    # voor stap 3 staan de dianummers er juist WEL in, als naslag
    for v in a.VRAGEN:
        if v.nr in g.STAP3_VRAGEN:
            eis(f'{v.vraagdia} — Vraag {v.nr}' in tekst,
                f'de opdracht geeft de vraagdia van vraag {v.nr} niet')
            eis(f'{v.juistdia} — Juist — vraag {v.nr}' in tekst,
                f'de opdracht geeft de juist-dia van vraag {v.nr} niet')
            GETELD['dianummers in de opdracht'] += 1
    GETELD['verwijzingen nagekeken'] += 1

pad = os.path.join(HIER, g.THEORIEBUNDEL)
if os.path.exists(pad):
    tekst = doc_tekst(pad)
    for i, kaart in enumerate(f.FICHES):
        eis(f"Fiche {f.nummer(i)}.  {kaart['naam']}" in tekst,
            f'fiche {f.nummer(i)} staat niet in het boekje')
    eis(f.FUNCTIEBOEKJE in tekst,
        'het theorieboekje verwijst niet naar het functieboekje')

pad = os.path.join(HIER, g.SLEUTELBUNDEL)
if os.path.exists(pad):
    tekst = doc_tekst(pad)
    eis(a.WINNAAR.naam in tekst, 'de sleutel noemt de winnaar niet')
    for k in a.KOPPELINGEN:
        if k.soort == 'dia':
            eis(f'dia {k.doel}' in tekst,
                f'de sleutel geeft de koppeling naar dia {k.doel} niet')
    for cel in (f'{kl(g.KOL_RANG)}{g.SCORE_START}',
                f'{kl(g.KOL_PUNTEN1)}{g.SCORE_START}'):
        eis(a.CELLEN[cel] in tekst,
            f'de formule van {cel} staat niet in de sleutel')
    # het proefje van stap 1 moet in de sleutel uitgeschreven staan
    for regel in g.TEST_STAP1:
        eis(regel in tekst,
            f'de sleutel geeft geen antwoord op {regel!r}')
    _v2 = a.vraag(g.STAP1_VRAAG)
    eis(f'dia {_v2.juistdia}' in tekst,
        f'de sleutel noemt de juist-dia van vraag {g.STAP1_VRAAG} niet')
    GETELD['sleutelregels nagekeken'] += 1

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
print('alles past bij elkaar.')
