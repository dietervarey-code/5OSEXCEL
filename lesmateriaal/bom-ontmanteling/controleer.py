# -*- coding: utf-8 -*-
"""Kijkt na of de dossiers, het werkboek, de pagina en de documenten passen.

Het eigenaardige van deze bundel is dat één verkeerd getal meteen de hele
les stuk maakt: dan klopt de code niet, gaat de attrappe af en staat er een
klas te kijken. Daarom wordt hier vooral nagegaan dat

  1. elk dossier ÉÉN antwoord heeft en geen tweede lezing toelaat;
  2. de code in de webpagina dezelfde is als die uit de gegevens;
  3. de code NERGENS leesbaar staat waar een leerling kan kijken.
"""
import collections
import datetime
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from docx import Document
from openpyxl import load_workbook

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, bestand):
    s = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


g = laad('g', 'gegevens.py')
a = laad('a', 'antwoorden.py')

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
#  1. de dossiers
# ======================================================================
eis(len(a.DOSSIERS) == g.AANTAL_CIJFERS,
    f'{len(a.DOSSIERS)} dossiers voor {g.AANTAL_CIJFERS} cijfers')
for d in a.DOSSIERS:
    eis(isinstance(d['cijfer'], int) and 0 <= d['cijfer'] <= 9,
        f"dossier {d['nr']}: {d['cijfer']!r} is geen cijfer van 0 tot 9")
    eis(d['vraag'].strip().endswith('.'), f"dossier {d['nr']}: de vraag "
        'eindigt niet op een punt')
    eis(f"cijfer {d['nr']}" in d['vraag'].lower(),
        f"dossier {d['nr']}: in de vraag staat niet welk cijfer eruit komt")
    eis(len(d['valkuil']) > 40, f"dossier {d['nr']}: de valkuil is te vaag")
    eis(d['formule'].startswith('='), f"dossier {d['nr']}: geen formule")
    eis(',' not in d['formule'].replace(',0"', '"'),
        f"dossier {d['nr']}: {d['formule']} gebruikt een komma waar een "
        'puntkomma hoort')
    GETELD['dossiers nagekeken'] += 1

# ---- dossier 1: geen enkele meting op de grens, en een echte spreiding
eis(not [m for m in g.D1_METINGEN if m[2] == g.D1_GRENS],
    f'er ligt een meting precies op {g.D1_GRENS} — dan is "meer dan" niet '
    'eenduidig en geeft >= een ander antwoord')
eis(0 < a.CIJFER1 < len(g.D1_METINGEN),
    'alle of geen enkele sensor staat boven de grens')
# Een meting VLAK onder de grens hoort er juist te zijn: wie op het oog
# telt, rekent die mee en krijgt een ander cijfer. Wat niet mag, is een
# meting die zo dicht ligt dat ze na afronding op de grens valt.
_vlak_onder = [m for m in g.D1_METINGEN
               if 0 < g.D1_GRENS - m[2] <= 0.6]
eis(_vlak_onder,
    'geen enkele meting ligt vlak onder de grens — dan kan je ze ook op het '
    'oog tellen en is AANTAL.ALS overbodig')
_te_dicht = [m for m in g.D1_METINGEN if 0 < abs(m[2] - g.D1_GRENS) < 0.05]
eis(not _te_dicht,
    f'deze metingen vallen na afronding op de grens zelf: {_te_dicht}')

# ---- dossier 2: de opzoeking moet eenduidig zijn
eis(len({o[0] for o in g.D2_ONDERDELEN}) == len(g.D2_ONDERDELEN),
    'twee onderdelen heten hetzelfde')
eis(len({o[1] for o in g.D2_ONDERDELEN}) == len(g.D2_ONDERDELEN),
    'twee onderdelen hebben hetzelfde serienummer')
_namen = [o[0] for o in g.D2_ONDERDELEN]
eis(_namen != sorted(_namen),
    'de onderdelenlijst staat op alfabetische volgorde — dan is VERT.ZOEKEN '
    'niet nodig')
_buren = [g.D2_ONDERDELEN[i][1][-1]
          for i, o in enumerate(g.D2_ONDERDELEN) if o[0] == g.D2_ZOEK]
_index = _namen.index(g.D2_ZOEK)
for _stap in (-1, 1):
    _j = _index + _stap
    if 0 <= _j < len(g.D2_ONDERDELEN):
        eis(g.D2_ONDERDELEN[_j][1][-1] != str(a.CIJFER2),
            f'de rij naast {g.D2_ZOEK} eindigt op hetzelfde cijfer — dan '
            'merkt niemand dat hij de verkeerde rij las')

# ---- dossier 3: het totaal moet uit méér dan één rij komen
eis(len(g.D3_LOGBOEK) >= 10, 'het logboek is te kort om te moeten optellen')
eis(len({r[2] % 10 for r in g.D3_LOGBOEK}) > 4,
    'te veel regels eindigen op hetzelfde cijfer')
eis(g.D3_LOGBOEK[-1][2] % 10 != a.CIJFER3,
    'de laatste regel eindigt toevallig op het antwoord — dan lijkt het of '
    'je alleen de laatste rij moet lezen')

# ---- dossier 4: één melding met die prioriteit, en niet de eerste
_hoog = [i for i, m in enumerate(g.D4_MELDINGEN) if m[2] == g.D4_PRIORITEIT]
eis(len(_hoog) == 1,
    f'{len(_hoog)} meldingen hebben prioriteit {g.D4_PRIORITEIT}')
eis(_hoog and _hoog[0] != 0,
    f'de melding met {g.D4_PRIORITEIT} staat bovenaan — dan pakt iedereen '
    'per ongeluk de juiste')
eis(len({m[1] for m in g.D4_MELDINGEN}) == len(g.D4_MELDINGEN),
    'twee meldingen hebben dezelfde code')
for _m, _c, _p in g.D4_MELDINGEN:
    eis(re.fullmatch(r'[A-Z]+-\d[A-Z]\d-[A-Z]+', _c),
        f'de code {_c} heeft niet de vorm van de andere — dan werkt één '
        'formule niet voor alle rijen')

# ---- dossier 5: er moet een weekend in de periode zitten
_dagen = (g.D5_EINDE - g.D5_START).days + 1
eis(_dagen > a.CIJFER5,
    'er zit geen weekend in de periode — dan is NETTO.WERKDAGEN hetzelfde '
    'als aftrekken')
eis(g.D5_START < g.D5_EINDE, 'de startdatum ligt na de einddatum')
eis(g.D5_START.isoweekday() <= 5 and g.D5_EINDE.isoweekday() <= 5,
    'de start- of einddatum valt in het weekend — dat maakt het antwoord '
    'onnodig betwistbaar')

# ---- dossier 6: tellen op het oog mag niet werken
eis(a.D6_MARGE >= 25,
    f'het verschil met de tweede zone is maar {a.D6_MARGE} kilo')
eis(a.D6_RITTEN_PER_ZONE.most_common(1)[0][0] != a.CIJFER6,
    'de winnende zone heeft ook de meeste ritten')
eis(max(g.D6_RITTEN, key=lambda r: r[2])[1] != a.CIJFER6,
    'de zwaarste rit ligt in de winnende zone')
eis(len({z for _r, z, _k in g.D6_RITTEN}) >= 5,
    'er zijn te weinig zones om een draaitabel zinvol te maken')
eis(len(g.D6_RITTEN) >= 20, 'te weinig ritten om te moeten optellen')

# ---- de code zelf
eis(len(a.CODE) == g.AANTAL_CIJFERS, f'de code is {len(a.CODE)} cijfers lang')
eis(a.CODE.isdigit(), f'de code {a.CODE!r} bevat iets anders dan cijfers')
eis(len(set(a.CODE)) >= 4, 'te weinig verschillende cijfers in de code')
eis(a.CONTROLESOM == sum(int(c) for c in a.CODE), 'de controlesom klopt niet')
for _wanneer, _hint in a.HINTS:
    eis(a.CODE not in _hint, f'de hint "{_hint}" geeft de hele code weg')
eis(len(a.HINTS) >= 2, 'er is maar één hint voor als het stroef loopt')

# ======================================================================
#  2. het werkboek
# ======================================================================
PAD = os.path.join(HIER, g.STARTBESTAND)
if not eis(os.path.exists(PAD),
           f'{g.STARTBESTAND} bestaat niet — draai eerst '
           'maak-startbestand.py'):
    pass
else:
    wb = load_workbook(PAD)
    bladen = [g.D1_BLAD, g.D2_BLAD, g.D3_BLAD, g.D4_BLAD, g.D5_BLAD,
              g.D6_BLAD, g.CODE_BLAD]
    for blad in ['Start'] + bladen:
        eis(blad in wb.sheetnames, f'het blad {blad} ontbreekt')

    for ws in wb.worksheets:
        formules = [c.coordinate for rij in ws.iter_rows() for c in rij
                    if isinstance(c.value, str) and c.value.startswith('=')]
        eis(not formules, f'{ws.title}: er staan al formules in ({formules[:3]})')
        eis(not list(ws.merged_cells.ranges),
            f'{ws.title}: samengevoegde cellen maken het rekenen lastig')

    # de antwoordcel staat op ELK dossierblad leeg, en op dezelfde plaats
    for d in a.DOSSIERS:
        if d['blad'] not in wb.sheetnames:
            continue
        ws = wb[d['blad']]
        eis(ws[g.ANTWOORDCEL].value is None,
            f"{d['blad']} {g.ANTWOORDCEL}: er staat al een antwoord in")
        eis(ws[g.VRAAGCEL].value == d['vraag'],
            f"{d['blad']} {g.VRAAGCEL}: de vraag wijkt af van de opdracht")
        eis(d['functie'] in str(ws[g.TIPCEL].value),
            f"{d['blad']} {g.TIPCEL}: de tip noemt de functie niet")
        GETELD['vraagbladen nagekeken'] += 1

    # de gegevens zelf, cel per cel
    def kijk_lijst(blad, koppen, rijen):
        ws = wb[blad]
        for i, titel in enumerate(koppen, start=1):
            eis(ws.cell(row=1, column=i).value == titel,
                f'{blad}: koprij verschilt in kolom {i}')
        for r, rij in enumerate(rijen, start=2):
            for k, waarde in enumerate(rij, start=1):
                gevonden = ws.cell(row=r, column=k).value
                if isinstance(waarde, datetime.date):
                    gevonden = gevonden.date() if gevonden else gevonden
                eis(gevonden == waarde,
                    f'{blad} rij {r} kolom {k}: {gevonden!r} in plaats van '
                    f'{waarde!r}')
                GETELD['gegevenscellen nagekeken'] += 1
        # niets onder de lijst
        eis(ws.cell(row=len(rijen) + 2, column=1).value is None,
            f'{blad}: er staat iets onder de lijst')

    kijk_lijst(g.D1_BLAD, g.D1_KOP, [list(m) for m in g.D1_METINGEN])
    kijk_lijst(g.D2_BLAD, g.D2_KOP, [list(o) for o in g.D2_ONDERDELEN])
    kijk_lijst(g.D3_BLAD, g.D3_KOP, [list(r) for r in g.D3_LOGBOEK])
    kijk_lijst(g.D4_BLAD, g.D4_KOP, [list(m) for m in g.D4_MELDINGEN])
    kijk_lijst(g.D6_BLAD, g.D6_KOP, [list(r) for r in g.D6_RITTEN])

    ws = wb[g.D5_BLAD]
    eis(ws['B2'].value.date() == g.D5_START if ws['B2'].value else False,
        f'{g.D5_BLAD}: de startdatum klopt niet')
    eis(ws['B3'].value.date() == g.D5_EINDE if ws['B3'].value else False,
        f'{g.D5_BLAD}: de einddatum klopt niet')

    # het codeblad staat helemaal leeg
    ws = wb[g.CODE_BLAD]
    for rij in range(2, 2 + len(a.DOSSIERS)):
        eis(ws.cell(row=rij, column=3).value is None,
            f'{g.CODE_BLAD} rij {rij}: er staat al een cijfer')
        GETELD['lege cijfercellen'] += 1
    _alles = ' '.join(str(c.value) for rij in ws.iter_rows() for c in rij
                      if c.value is not None)
    eis(a.CODE not in _alles, f'{g.CODE_BLAD}: de code staat erin')

    # nergens in het hele werkboek mag de code of een antwoord staan
    for ws in wb.worksheets:
        tekst = ' '.join(str(c.value) for rij in ws.iter_rows() for c in rij
                         if c.value is not None)
        eis(a.CODE not in tekst, f'{ws.title}: de code staat op dit blad')
        for d in a.DOSSIERS:
            eis(d['uitleg'] not in tekst,
                f"{ws.title}: het antwoord van dossier {d['nr']} staat erin")

# ======================================================================
#  3. de webpagina
# ======================================================================
PAD_HTML = os.path.join(HIER, g.PAGINA)
if not eis(os.path.exists(PAD_HTML),
           f'{g.PAGINA} bestaat niet — draai eerst maak-pagina.py'):
    pass
else:
    html = open(PAD_HTML, encoding='utf-8').read()
    eis(a.CODE not in html,
        'DE CODE STAAT LEESBAAR IN DE PAGINA — met Ctrl+U heeft de eerste '
        'de beste hem')
    eis(str(a.CODE_SLEUTEL) in html,
        'het kengetal van de code staat niet in de pagina; dan gaat geen '
        'enkele code open')
    eis('__' not in html.replace('__proto__', ''),
        'er staat nog een plaatshouder (__…__) in de pagina')
    for stuk in ('id="start"', 'id="ontmantel"', 'id="klok"', 'id="opnieuw"',
                 'id="geluid"', 'id="instel"', 'id="vuur"'):
        eis(stuk in html, f'de pagina mist {stuk}')
    eis(f'<title>{g.PAGINA_TITEL}</title>' in html,
        'de pagina heeft niet de juiste titel')
    eis('AudioContext' in html, 'de pagina maakt geen geluid')
    eis('http://' not in html, 'de pagina laadt iets over een onbeveiligde '
                               'verbinding')
    _externe = re.findall(r'https://([a-z0-9.-]+)/', html)
    eis(set(_externe) <= {'fonts.googleapis.com', 'fonts.gstatic.com'},
        f'de pagina hangt aan meer dan de lettertypes vast: {set(_externe)} '
        '— dan doet ze het niet zonder internet')
    eis(str(g.PAGINA_MINUTEN) in html, 'de minuten staan niet in de pagina')
    GETELD['stukken van de pagina nagekeken'] += 7

    # werkt het kengetal in de browser hetzelfde als in Python?
    if shutil.which('node'):
        script = (
            'var h=2166136261;var t=process.argv[1];'
            'for(var i=0;i<t.length;i++){h=Math.imul(h^t.charCodeAt(i),'
            '16777619)>>>0;}console.log(h>>>0);')
        uit = subprocess.run(['node', '-e', script, a.CODE],
                             capture_output=True, text=True, timeout=30)
        eis(uit.returncode == 0 and uit.stdout.strip() == str(a.CODE_SLEUTEL),
            f'de browser rekent een ander kengetal uit ({uit.stdout.strip()}) '
            f'dan Python ({a.CODE_SLEUTEL}) — dan gaat de juiste code niet '
            'open')
        GETELD['kengetal in de browser nagerekend'] += 1

# ======================================================================
#  4. de documenten
# ======================================================================
for naam in (g.OPDRACHTBUNDEL, g.SLEUTELBUNDEL):
    eis(os.path.exists(os.path.join(HIER, naam)),
        f'{naam} bestaat niet — draai eerst maak-documenten.py')

pad = os.path.join(HIER, g.OPDRACHTBUNDEL)
if os.path.exists(pad):
    tekst = doc_tekst(pad)
    eis(a.CODE not in tekst, 'DE CODE STAAT IN DE OPDRACHT')
    for d in a.DOSSIERS:
        eis(d['uitleg'] not in tekst,
            f"de opdracht verklapt het antwoord van dossier {d['nr']}")
        eis(d['valkuil'] not in tekst,
            f"de opdracht geeft de valkuil van dossier {d['nr']} weg — die "
            'hoort alleen in de sleutel')
        eis(d['vraag'] in tekst, f"dossier {d['nr']} staat niet in de opdracht")
        eis(d['blad'] in tekst, f"het blad {d['blad']} wordt niet genoemd")
        eis(d['formule'] not in tekst,
            f"de opdracht geeft de formule van dossier {d['nr']} kant en "
            'klaar')
        GETELD['dossiers in de opdracht'] += 1
    eis(str(a.CONTROLESOM) not in tekst,
        'de controlesom staat in de opdracht — die is voor de leerkracht')
    eis(g.STARTBESTAND in tekst, 'de opdracht noemt het werkboek niet')
    eis(g.ANTWOORDCEL in tekst, 'de opdracht zegt niet waar het antwoord moet')

pad = os.path.join(HIER, g.SLEUTELBUNDEL)
if os.path.exists(pad):
    tekst = doc_tekst(pad)
    eis('  '.join(a.CODE) in tekst or a.CODE in tekst,
        'de sleutel noemt de code niet')
    eis(str(a.CONTROLESOM) in tekst, 'de sleutel noemt de controlesom niet')
    for d in a.DOSSIERS:
        eis(d['uitleg'] in tekst,
            f"de sleutel legt dossier {d['nr']} niet uit")
        eis(d['formule'] in tekst,
            f"de sleutel geeft de formule van dossier {d['nr']} niet")
        GETELD['dossiers in de sleutel'] += 1
    for _wanneer, hint in a.HINTS:
        eis(hint in tekst, f'de hint {hint!r} staat niet in de sleutel')
    eis(g.PAGINA in tekst, 'de sleutel zegt niet welke pagina je moet openen')

# ======================================================================
#  5. de tijd
# ======================================================================
eis(g.MINUTEN_OEFENEN + g.MINUTEN_ONTMANTELEN == 50,
    f'{g.MINUTEN_OEFENEN} + {g.MINUTEN_ONTMANTELEN} minuten past niet in '
    'één lesuur van 50 minuten')
eis(g.MINUTEN_OEFENEN // len(a.DOSSIERS) >= 5,
    f'{g.MINUTEN_OEFENEN // len(a.DOSSIERS)} minuten per dossier is te krap')
eis(g.PAGINA_MINUTEN == g.MINUTEN_ONTMANTELEN,
    'de klok op de pagina staat anders dan de tijd in de opdracht')
eis(0 < g.STRAF_SECONDEN <= 60,
    'de straf voor een foute code is geen halve minuut maar '
    f'{g.STRAF_SECONDEN} seconden')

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
print(f'alles past bij elkaar. De code is {a.CODE}.')
