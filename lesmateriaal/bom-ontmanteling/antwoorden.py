# -*- coding: utf-8 -*-
"""Rekent de zes cijfers uit, en dus de code.

De code staat NERGENS als tekst geschreven: hij wordt hier uit de gegevens
gerekend, en de webpagina krijgt hem uit ditzelfde bestand. Verander je een
meting in gegevens.py, dan verandert de code mee en blijft alles kloppen.

Elk dossier levert een geheel getal van 0 tot 9, en van elk dossier wordt
hier ook nagegaan dat het antwoord ONBETWISTBAAR is.
"""
import collections
import datetime
import importlib.util
import os
import sys

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('g', os.path.join(HIER, 'gegevens.py'))
g = importlib.util.module_from_spec(_s); _s.loader.exec_module(g)

from openpyxl.utils import get_column_letter as kl


def _een(lijst, wat):
    assert len(lijst) == 1, f'{wat}: {len(lijst)} in plaats van één'
    return lijst[0]


# ====================================================================
#  dossier 1 — de warmtesensoren
# ====================================================================
D1_BOVEN = [m for m in g.D1_METINGEN if m[2] > g.D1_GRENS]
CIJFER1 = len(D1_BOVEN)
assert not [m for m in g.D1_METINGEN if m[2] == g.D1_GRENS], (
    f'er ligt een meting precies op {g.D1_GRENS} — dan is "meer dan" niet '
    'eenduidig')
assert 0 < CIJFER1 <= 9, f'cijfer 1 is {CIJFER1} en past niet in één cijfer'
D1_START = 2
D1_EIND = D1_START + len(g.D1_METINGEN) - 1
# in een Nederlandstalige Excel is de komma het decimaalteken
D1_GRENS_TEKST = str(g.D1_GRENS).replace('.', ',')
D1_FORMULE = f'=AANTAL.ALS(C{D1_START}:C{D1_EIND};">{D1_GRENS_TEKST}")'

# ====================================================================
#  dossier 2 — de onderdelenlijst
# ====================================================================
D2_RIJ = _een([o for o in g.D2_ONDERDELEN if o[0] == g.D2_ZOEK],
              f'het onderdeel {g.D2_ZOEK}')
D2_SERIE = D2_RIJ[1]
CIJFER2 = int(D2_SERIE[-1])
assert len({o[0] for o in g.D2_ONDERDELEN}) == len(g.D2_ONDERDELEN), (
    'twee onderdelen heten hetzelfde — dan weet VERT.ZOEKEN niet welke')
assert len({o[1][-1] for o in g.D2_ONDERDELEN}) > 5, (
    'te veel serienummers eindigen op hetzelfde cijfer; wie de verkeerde '
    'rij leest, moet een ANDER cijfer krijgen')
D2_START = 2
D2_EIND = D2_START + len(g.D2_ONDERDELEN) - 1
D2_FORMULE = (f'=RECHTS(VERT.ZOEKEN("{g.D2_ZOEK}";A{D2_START}:B{D2_EIND};'
              f'2;ONWAAR);1)')

# ====================================================================
#  dossier 3 — het logboek
# ====================================================================
D3_TOTAAL = sum(r[2] for r in g.D3_LOGBOEK)
CIJFER3 = D3_TOTAAL % 10
D3_START = 2
D3_EIND = D3_START + len(g.D3_LOGBOEK) - 1
D3_FORMULE = f'=SOM(C{D3_START}:C{D3_EIND})'
D3_FORMULE_CIJFER = f'=RECHTS(C{D3_EIND + 2};1)'
assert D3_TOTAAL > 999, 'het totaal is te klein om een laatste cijfer te hebben'

# ====================================================================
#  dossier 4 — de meldingen
# ====================================================================
D4_RIJ = _een([m for m in g.D4_MELDINGEN if m[2] == g.D4_PRIORITEIT],
              f'de melding met prioriteit {g.D4_PRIORITEIT}')
D4_CODE = D4_RIJ[1]
D4_MIDDEN = D4_CODE.split('-')[1]
CIJFER4 = int(D4_MIDDEN[0])
assert all(c.count('-') == 2 for _m, c, _p in g.D4_MELDINGEN), (
    'niet elke meldingscode heeft twee streepjes — dan werkt VIND.ALLES niet '
    'overal hetzelfde')
assert len({c.split('-')[1][0] for _m, c, _p in g.D4_MELDINGEN}) > 5, (
    'te veel meldingen beginnen hun middelste blok met hetzelfde cijfer')
D4_START = 2
D4_EIND = D4_START + len(g.D4_MELDINGEN) - 1
D4_RIJNR = D4_START + [m[2] for m in g.D4_MELDINGEN].index(g.D4_PRIORITEIT)
D4_FORMULE = f'=DEEL(B{D4_RIJNR};VIND.ALLES("-";B{D4_RIJNR})+1;1)'

# ====================================================================
#  dossier 5 — de planning
# ====================================================================
def _werkdagen(van, tot):
    """Hetzelfde als NETTO.WERKDAGEN, maar met de hand — ter controle."""
    dag, aantal = van, 0
    while dag <= tot:
        if dag.isoweekday() <= 5:
            aantal += 1
        dag += datetime.timedelta(days=1)
    return aantal


CIJFER5 = _werkdagen(g.D5_START, g.D5_EINDE)
assert 0 < CIJFER5 <= 9, f'cijfer 5 is {CIJFER5} en past niet in één cijfer'
assert (g.D5_EINDE - g.D5_START).days + 1 != CIJFER5, (
    'de periode bevat geen enkel weekend — dan is NETTO.WERKDAGEN hetzelfde '
    'als gewoon aftrekken en leert het niets')
D5_FORMULE = '=NETTO.WERKDAGEN(B2;B3)'

# ====================================================================
#  dossier 6 — de transporten
# ====================================================================
D6_PER_ZONE = collections.Counter()
D6_RITTEN_PER_ZONE = collections.Counter()
for _rit, zone, kilo in g.D6_RITTEN:
    D6_PER_ZONE[zone] += kilo
    D6_RITTEN_PER_ZONE[zone] += 1
D6_HOOGSTE = max(D6_PER_ZONE.values())
CIJFER6 = _een([z for z, k in D6_PER_ZONE.items() if k == D6_HOOGSTE],
               'de zone met het hoogste totaal')
D6_TWEEDE = sorted(D6_PER_ZONE.values())[-2]
D6_MARGE = D6_HOOGSTE - D6_TWEEDE
assert 0 < CIJFER6 <= 9, f'zone {CIJFER6} past niet in één cijfer'
assert D6_MARGE >= 25, (
    f'het verschil met de tweede zone is maar {D6_MARGE} kilo — één '
    'verkeerd gelezen rij draait de uitslag om')
assert D6_RITTEN_PER_ZONE.most_common(1)[0][0] != CIJFER6, (
    'de winnende zone heeft ook de meeste ritten — dan is het te tellen '
    'zonder op te tellen')
assert max(g.D6_RITTEN, key=lambda r: r[2])[1] != CIJFER6, (
    'de zwaarste rit ligt in de winnende zone — dan volstaat het om de '
    'grootste rij te zoeken')
D6_START = 2
D6_EIND = D6_START + len(g.D6_RITTEN) - 1
D6_FORMULE = f'=SOM.ALS(B{D6_START}:B{D6_EIND};{CIJFER6};C{D6_START}:C{D6_EIND})'

# ====================================================================
#  de code
# ====================================================================
CIJFERS = [CIJFER1, CIJFER2, CIJFER3, CIJFER4, CIJFER5, CIJFER6]
assert len(CIJFERS) == g.AANTAL_CIJFERS, 'niet het juiste aantal cijfers'
assert all(isinstance(c, int) and 0 <= c <= 9 for c in CIJFERS), CIJFERS
CODE = ''.join(str(c) for c in CIJFERS)
CONTROLESOM = sum(CIJFERS)

# een code die niemand per ongeluk intikt
assert len(set(CIJFERS)) >= 4, (
    f'{CODE} heeft te weinig verschillende cijfers — dat raadt iemand')
assert CODE != ''.join(str(i) for i in range(1, 7)), 'de code is 123456'
assert CIJFERS != sorted(CIJFERS) and CIJFERS != sorted(CIJFERS, reverse=True), (
    'de cijfers staan op volgorde — dan is de code te raden')

DOSSIERS = [
    dict(nr=1, blad=g.D1_BLAD, naam='De warmtesensoren', cijfer=CIJFER1,
         vraag=g.D1_VRAAG, functie='AANTAL.ALS', formule=D1_FORMULE,
         waar=f'cel {g.ANTWOORDCEL}',
         uitleg=f'{CIJFER1} van de {len(g.D1_METINGEN)} sensoren staan boven '
                f'{str(g.D1_GRENS).replace(".", ",")} graden.',
         valkuil='Wie ">=" gebruikt in plaats van ">" krijgt hier hetzelfde '
                 'getal, want geen enkele meting ligt precies op de grens. '
                 'Wie de komma vergeet in ">40,0" krijgt een foutmelding.'),
    dict(nr=2, blad=g.D2_BLAD, naam='De onderdelenlijst', cijfer=CIJFER2,
         vraag=g.D2_VRAAG, functie='VERT.ZOEKEN + RECHTS', formule=D2_FORMULE,
         waar=f'cel {g.ANTWOORDCEL}',
         uitleg=f'{g.D2_ZOEK} heeft serienummer {D2_SERIE}. Het laatste '
                f'cijfer daarvan is {CIJFER2}.',
         valkuil='De lijst staat niet op alfabetische volgorde. Wie met het '
                 'oog zoekt, pakt makkelijk de rij ernaast — en die geeft '
                 'een ander cijfer.'),
    dict(nr=3, blad=g.D3_BLAD, naam='Het logboek', cijfer=CIJFER3,
         vraag=g.D3_VRAAG, functie='SOM', formule=D3_FORMULE,
         waar=f'cel {g.ANTWOORDCEL}',
         uitleg=f'Het totaal is {D3_TOTAAL} minuten. Het laatste cijfer '
                f'daarvan is {CIJFER3}.',
         valkuil='Het gaat om het laatste cijfer van het TOTAAL, niet van de '
                 'laatste rij.'),
    dict(nr=4, blad=g.D4_BLAD, naam='De meldingen', cijfer=CIJFER4,
         vraag=g.D4_VRAAG, functie='DEEL + VIND.ALLES', formule=D4_FORMULE,
         waar=f'cel {g.ANTWOORDCEL}',
         uitleg=f'De melding met prioriteit {g.D4_PRIORITEIT} heeft code '
                f'{D4_CODE}. Het middelste blok is {D4_MIDDEN}, en het '
                f'eerste teken daarvan is {CIJFER4}.',
         valkuil='Er is maar één melding met HOOG, en die staat niet '
                 'bovenaan. Wie de eerste rij neemt, krijgt een ander '
                 'cijfer.'),
    dict(nr=5, blad=g.D5_BLAD, naam='De planning', cijfer=CIJFER5,
         vraag=g.D5_VRAAG, functie='NETTO.WERKDAGEN', formule=D5_FORMULE,
         waar=f'cel {g.ANTWOORDCEL}',
         uitleg=f'Van {g.D5_START.strftime("%d/%m/%Y")} tot en met '
                f'{g.D5_EINDE.strftime("%d/%m/%Y")} liggen er {CIJFER5} '
                f'werkdagen. De twee zaterdagen en zondagen tellen niet mee.',
         valkuil=f'Gewoon aftrekken geeft '
                 f'{(g.D5_EINDE - g.D5_START).days + 1}, want dan tellen het '
                 f'weekend mee. NETTO.WERKDAGEN telt beide datums wél mee.'),
    dict(nr=6, blad=g.D6_BLAD, naam='De transporten', cijfer=CIJFER6,
         vraag=g.D6_VRAAG, functie='draaitabel of SOM.ALS',
         formule=D6_FORMULE, waar=f'cel {g.ANTWOORDCEL}',
         uitleg=f'Zone {CIJFER6} haalt {D6_HOOGSTE} kilo, zone '
                f'{sorted(D6_PER_ZONE, key=D6_PER_ZONE.get)[-2]} komt op '
                f'{D6_TWEEDE}. Het verschil is {D6_MARGE} kilo.',
         valkuil=f'Zone {D6_RITTEN_PER_ZONE.most_common(1)[0][0]} heeft de '
                 f'meeste ritten en wint niet. De zwaarste rit ligt in zone '
                 f'{max(g.D6_RITTEN, key=lambda r: r[2])[1]} en die wint ook '
                 f'niet. Er moet dus écht opgeteld worden.'),
]
assert [d['cijfer'] for d in DOSSIERS] == CIJFERS, 'de dossiers lopen uiteen'

# ====================================================================
#  de hints die de leerkracht kan geven
# ====================================================================
HINTS = [
    (f'Na {g.MINUTEN_OEFENEN - 10} minuten',
     f'De zes cijfers tellen samen op tot {CONTROLESOM}. Klopt jouw som '
     f'niet, dan zit er ergens een fout.'),
    (f'Na {g.MINUTEN_OEFENEN} minuten',
     f'Het eerste cijfer is {CIJFER1}.'),
    ('Bij de laatste twee minuten',
     f'Dossier {DOSSIERS[-1]["nr"]} geeft {CIJFER6}. '
     'Reken de rest nog eens na.'),
]

# ====================================================================
#  de sleutel voor de webpagina
# ====================================================================
def sleutel(code):
    """Een klein kengetal van de code, zodat hij niet leesbaar in de
    webpagina staat. Dit is geen beveiliging — het houdt alleen tegen dat
    iemand de code met Ctrl+U uit de broncode plukt."""
    h = 2166136261
    for teken in code:
        h = ((h ^ ord(teken)) * 16777619) & 0xFFFFFFFF
    return h


CODE_SLEUTEL = sleutel(CODE)


def _tabel(koppen, rijen):
    breed = [max([len(str(k))] + [len(str(r[i])) for r in rijen])
             for i, k in enumerate(koppen)]
    lijn = '  '.join(str(k).ljust(breed[i]) for i, k in enumerate(koppen))
    uit = [lijn, '-' * len(lijn)]
    for r in rijen:
        uit.append('  '.join(str(w).ljust(breed[i]) for i, w in enumerate(r)))
    return '\n'.join(uit)


if __name__ == '__main__':
    print('=' * 92); print(g.TITEL); print('=' * 92)
    print(_tabel(['Nr', 'Dossier', 'Functie', 'Antwoord', 'Formule'],
                 [[d['nr'], d['naam'], d['functie'], d['cijfer'],
                   d['formule']] for d in DOSSIERS]))
    print()
    print(f'  DE CODE:  {CODE}')
    print(f'  controlesom van de cijfers: {CONTROLESOM}')
    print(f'  sleutel voor de webpagina: {CODE_SLEUTEL}')
    print()
    for wanneer, hint in HINTS:
        print(f'  hint — {wanneer}: {hint}')
    print()
    for d in DOSSIERS:
        print(f'--- dossier {d["nr"]}: {d["naam"]}')
        print(f'    {d["uitleg"]}')
        print(f'    valkuil: {d["valkuil"]}')
