# -*- coding: utf-8 -*-
"""Rekent de quiz en het scorebord uit, en legt de koppelingen vast.

Twee dingen staan hier:

  1. DE KOPPELINGSKAART. Per dia, per knop: waar die knop naartoe moet
     springen. Dat is de sleutel van de PowerPointkant, en het is ook wat
     `controleer.py` in het startbestand naleest.

  2. HET SCOREBORD, cel per cel uitgerekend, plus de formule die in die cel
     hoort. Zo kunnen de opdracht, de sleutel en de controle nooit uit
     elkaar lopen.
"""
import collections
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
#  de vragen
# ====================================================================
class Vraag:
    def __init__(self, nr, ruw):
        self.nr = nr
        self.vraag, self.keuzes, self.juist, self.punten, self.gaat_over = ruw
        self.juist_nr = g.LETTERS.index(self.juist)       # 0, 1 of 2
        self.juiste_tekst = self.keuzes[self.juist_nr]
        self.vraagdia = g.vraagdia(nr)
        self.juistdia = g.juistdia(nr)

    def rij(self):
        return [self.nr, self.vraag] + list(self.keuzes) + [self.juist,
                                                            self.punten]

    def keuze(self, letter):
        return self.keuzes[g.LETTERS.index(letter)]


VRAGEN = [Vraag(i, r) for i, r in enumerate(g.VRAGEN_RUW, start=1)]
AANTAL_VRAGEN = len(VRAGEN)
TOTAAL_PUNTEN = sum(v.punten for v in VRAGEN)
assert len({v.vraag for v in VRAGEN}) == AANTAL_VRAGEN, 'twee dezelfde vragen'
for v in VRAGEN:
    assert len(v.keuzes) == len(g.LETTERS), f'vraag {v.nr}: geen drie keuzes'
    assert len(set(v.keuzes)) == len(v.keuzes), f'vraag {v.nr}: dubbele keuze'


def vraag(nr):
    return VRAGEN[nr - 1]


# ====================================================================
#  de koppelingskaart — waar elke knop naartoe springt
# ====================================================================
# soort: 'dia' (naar een vast dianummer) of 'sprong' (relatief)
# vorm: hoe de knop heet in het pptx-bestand, zodat de controle hem
#       terugvindt en de leerling een zinnige naam ziet in het
#       selectiedeelvenster
Knop = collections.namedtuple('Knop', 'dia knop vorm soort doel waarom')

KOPPELINGEN = []
KOPPELINGEN.append(Knop(g.TITELDIA, g.KNOP_START, 'knop-start',
                        'dia', g.REGELDIA,
                        'de show start bij de spelregels'))
KOPPELINGEN.append(Knop(g.REGELDIA, g.KNOP_START, 'knop-start-quiz',
                        'dia', g.vraagdia(1),
                        'en dan naar de eerste vraag'))
for v in VRAGEN:
    for letter in g.LETTERS:
        if letter == v.juist:
            KOPPELINGEN.append(Knop(
                v.vraagdia, letter, f'knop-{letter}', 'dia', v.juistdia,
                f'{letter} is juist, dus naar de juist-dia van vraag {v.nr}'))
        else:
            KOPPELINGEN.append(Knop(
                v.vraagdia, letter, f'knop-{letter}', 'dia', g.FOUTDIA(),
                f'{letter} is fout, dus naar de ene fout-dia'))
    volgende = (vraag(v.nr + 1).vraagdia if v.nr < AANTAL_VRAGEN
                else g.EINDDIA())
    KOPPELINGEN.append(Knop(
        v.juistdia, g.KNOP_JUIST, 'knop-volgende', 'dia', volgende,
        'naar de volgende vraag' if v.nr < AANTAL_VRAGEN else 'naar de einddia'))
KOPPELINGEN.append(Knop(
    g.FOUTDIA(), g.KNOP_FOUT, 'knop-opnieuw', 'sprong', g.SPRONG_LAATST,
    'terug naar de vraag waar de speler vandaan kwam — DAAROM is één '
    'fout-dia genoeg'))
KOPPELINGEN.append(Knop(
    g.EINDDIA(), g.KNOP_OPNIEUW, 'knop-nogeens', 'sprong', g.SPRONG_EERSTE,
    'terug naar de titeldia'))
assert len({(k.dia, k.vorm) for k in KOPPELINGEN}) == len(KOPPELINGEN), (
    'twee knoppen op dezelfde dia hebben dezelfde vormnaam')

AANTAL_KOPPELINGEN = len(KOPPELINGEN)
KOPPELINGEN_PER_DIA = collections.defaultdict(list)
for k in KOPPELINGEN:
    KOPPELINGEN_PER_DIA[k.dia].append(k)

# precies één dia springt relatief, en dat is de fout-dia
_relatief = [k for k in KOPPELINGEN if k.soort == 'sprong']
assert {k.doel for k in _relatief} == {g.SPRONG_LAATST, g.SPRONG_EERSTE}, (
    'de relatieve sprongen zijn niet die twee')
# de fout-dia wordt door elke vraag gebruikt
_naar_fout = [k for k in KOPPELINGEN if k.doel == g.FOUTDIA()]
assert len(_naar_fout) == AANTAL_VRAGEN * 2, (
    'niet elke foute knop gaat naar de fout-dia')

# wat er al in het startbestand zit, en wat zij moeten maken
KLAAR_IN_BESTAND = [k for k in KOPPELINGEN
                    if k.dia in (g.TITELDIA, g.REGELDIA,
                                 g.vraagdia(g.VOORBEELDVRAAG),
                                 g.juistdia(g.VOORBEELDVRAAG))]
TEMAKEN_KOPPELINGEN = [k for k in KOPPELINGEN if k not in KLAAR_IN_BESTAND]
assert len(TEMAKEN_KOPPELINGEN) == AANTAL_KOPPELINGEN - len(KLAAR_IN_BESTAND)


def knopnaam(dia, knop):
    """Hoe de vorm van deze knop heet in het pptx-bestand."""
    return _een([k.vorm for k in KOPPELINGEN
                 if k.dia == dia and k.knop == knop],
                f'de knop {knop!r} op dia {dia}')


def koppelingen_van_vraag(nr):
    """De vier knoppen die bij vraag nr horen: A, B, C en Volgende vraag."""
    return [k for k in KOPPELINGEN
            if k.dia in (vraag(nr).vraagdia, vraag(nr).juistdia)]


# ====================================================================
#  het scorebord
# ====================================================================
class Speler:
    def __init__(self, i, ruw):
        self.rij_nr = g.SCORE_START + i
        self.naam, self.letters = ruw
        self.punten = [v.punten if self.letters[v.nr - 1] == v.juist
                       else g.PUNTEN_LEEG for v in VRAGEN]
        self.totaal = sum(self.punten)
        self.aantal_juist = sum(1 for p in self.punten if p > 0)

    def juist_op(self, nr):
        return self.letters[nr - 1] == vraag(nr).juist


SPELERS = [Speler(i, r) for i, r in enumerate(g.SPELERS_RUW)]
AANTAL_SPELERS = len(SPELERS)
SCORE_EIND = g.SCORE_START + AANTAL_SPELERS - 1
for s in SPELERS:
    assert len(s.letters) == AANTAL_VRAGEN, f'{s.naam}: niet zes letters'
    assert all(l in g.LETTERS for l in s.letters), f'{s.naam}: rare letter'

# de rangorde zoals RANG.GELIJK ze geeft: 1 plus het aantal hogere scores
TOTALEN = [s.totaal for s in SPELERS]
RANG = {s.naam: 1 + sum(1 for t in TOTALEN if t > s.totaal) for s in SPELERS}
HOOGSTE = max(TOTALEN)
# een controlegetal dat de uitslag NIET verklapt: de som van alle scores
TOTAAL_ALLE = sum(TOTALEN)
WINNAAR = _een([s for s in SPELERS if s.totaal == HOOGSTE], 'de winnaar')

# per vraag: hoeveel spelers hadden hem juist
JUIST_PER_VRAAG = {v.nr: sum(1 for s in SPELERS if s.juist_op(v.nr))
                   for v in VRAGEN}
VRAAG_IEDEREEN = _een([nr for nr, n in JUIST_PER_VRAAG.items()
                       if n == AANTAL_SPELERS],
                      'de vraag die iedereen juist had')
_minste = min(JUIST_PER_VRAAG.values())
VRAAG_MOEILIJKST = _een([nr for nr, n in JUIST_PER_VRAAG.items()
                         if n == _minste], 'de moeilijkste vraag')

# de gelijke stand in het midden: dat is de les van RANG
_gedeeld = sorted(t for t, n in collections.Counter(TOTALEN).items() if n > 1)
GELIJKE_SCORE = _een(_gedeeld, 'de gelijke stand')
GELIJKE_SPELERS = [s.naam for s in SPELERS if s.totaal == GELIJKE_SCORE]
RANG_GELIJK = RANG[GELIJKE_SPELERS[0]]
assert len(GELIJKE_SPELERS) == 2, (
    'de vraag in de opdracht gaat over TWEE spelers die gelijk eindigen')
# twee spelers op plaats 4 betekent: de volgende staat op 6, en plaats 5
# bestaat niet. Dat is precies wat RANG doet, en wat ze moeten zien.
RANG_ONTBREEKT = RANG_GELIJK + 1
assert RANG_ONTBREEKT not in RANG.values(), (
    f'plaats {RANG_ONTBREEKT} komt wél voor — dan is de les van RANG weg')

# ---- de lessen van het scorebord moeten overeind blijven
assert RANG[WINNAAR.naam] == 1 and list(RANG.values()).count(1) == 1, (
    'er is geen eenduidige winnaar')
assert WINNAAR.totaal < TOTAAL_PUNTEN, (
    'de winnaar heeft alles juist — dan valt er over de moeilijkste vraag '
    'niets te zeggen')
assert min(s.totaal for s in SPELERS) > 0, 'iemand staat op nul'
assert 1 < RANG_GELIJK < AANTAL_SPELERS, (
    'de gelijke stand staat aan de kop of aan de staart')
assert JUIST_PER_VRAAG[VRAAG_MOEILIJKST] == 1, (
    'de moeilijkste vraag heeft niet precies één juist antwoord')
# aantal juist en rangorde mogen NIET hetzelfde zeggen
_top2 = sorted(SPELERS, key=lambda s: -s.totaal)[:2]
assert _top2[0].aantal_juist == _top2[1].aantal_juist, (
    'de eerste twee hebben niet even veel juist — dan mist de les dat '
    'aantal juist iets anders is dan punten')
assert WINNAAR.rij_nr not in (g.SCORE_START, SCORE_EIND), (
    'de winnaar staat op de eerste of de laatste rij')

# ====================================================================
#  de formules die de leerling maakt
# ====================================================================
VRAAGBEREIK = (f'{g.VRAAG_BLAD}!$A${g.VRAAG_START}:'
               f'${kl(len(g.VRAAG_KOP))}${g.VRAAG_EIND}')
KOL_JUIST_IN_VRAGEN = g.VRAAG_KOP.index('Juist') + 1
KOL_PUNTEN_IN_VRAGEN = g.VRAAG_KOP.index('Punten') + 1
_L1 = kl(g.KOL_LETTER1)
_L6 = kl(g.KOL_LETTER1 + AANTAL_VRAGEN - 1)
_P1 = kl(g.KOL_PUNTEN1)
_P6 = kl(g.KOL_PUNTEN1 + AANTAL_VRAGEN - 1)
_N = kl(g.KOL_TOTAAL)


def formule_juist(kolom):
    """Rij 2: de juiste letter ophalen uit het blad Vragen."""
    return (f'=VERT.ZOEKEN({kl(kolom)}${g.RIJ_NUMMER};{VRAAGBEREIK};'
            f'{KOL_JUIST_IN_VRAGEN};ONWAAR)')


def formule_punten(kolom):
    """Rij 3: de punten van die vraag ophalen."""
    return (f'=VERT.ZOEKEN({kl(kolom)}${g.RIJ_NUMMER};{VRAAGBEREIK};'
            f'{KOL_PUNTEN_IN_VRAGEN};ONWAAR)')


def formule_p(kolom_punten, rij):
    """De punten van één speler op één vraag."""
    letterkolom = kl(kolom_punten - AANTAL_VRAGEN)
    return (f'=ALS({letterkolom}{rij}={letterkolom}${g.RIJ_JUIST};'
            f'{letterkolom}${g.RIJ_PUNTEN};0)')


def formule_totaal(rij):
    return f'=SOM({_P1}{rij}:{_P6}{rij})'


def formule_aantal(rij):
    return f'=AANTAL.ALS({_P1}{rij}:{_P6}{rij};">0")'


def formule_rang(rij):
    return (f'=RANG.GELIJK({_N}{rij};${_N}${g.SCORE_START}:'
            f'${_N}${SCORE_EIND})')


FORMULE_WINNAAR = (
    f'=INDEX({g.SCORE_BLAD}!$A${g.SCORE_START}:$A${SCORE_EIND};'
    f'VERGELIJKEN(MAX({g.SCORE_BLAD}!${_N}${g.SCORE_START}:'
    f'${_N}${SCORE_EIND});{g.SCORE_BLAD}!${_N}${g.SCORE_START}:'
    f'${_N}${SCORE_EIND};0))')

# welke formule hoort in welke cel? Dit is de volledige sleutel.
CELLEN = {}
for _k in range(g.KOL_LETTER1, g.KOL_LETTER1 + AANTAL_VRAGEN):
    CELLEN[f'{kl(_k)}{g.RIJ_JUIST}'] = formule_juist(_k)
    CELLEN[f'{kl(_k)}{g.RIJ_PUNTEN}'] = formule_punten(_k)
for _s in SPELERS:
    for _k in range(g.KOL_PUNTEN1, g.KOL_PUNTEN1 + AANTAL_VRAGEN):
        CELLEN[f'{kl(_k)}{_s.rij_nr}'] = formule_p(_k, _s.rij_nr)
    CELLEN[f'{kl(g.KOL_TOTAAL)}{_s.rij_nr}'] = formule_totaal(_s.rij_nr)
    CELLEN[f'{kl(g.KOL_AANTAL)}{_s.rij_nr}'] = formule_aantal(_s.rij_nr)
    CELLEN[f'{kl(g.KOL_RANG)}{_s.rij_nr}'] = formule_rang(_s.rij_nr)

# de waarde die in elke cel hoort als de formule klopt
WAARDEN = {}
for _k in range(g.KOL_LETTER1, g.KOL_LETTER1 + AANTAL_VRAGEN):
    _v = vraag(_k - g.KOL_LETTER1 + 1)
    WAARDEN[f'{kl(_k)}{g.RIJ_JUIST}'] = _v.juist
    WAARDEN[f'{kl(_k)}{g.RIJ_PUNTEN}'] = _v.punten
for _s in SPELERS:
    for _i, _p in enumerate(_s.punten):
        WAARDEN[f'{kl(g.KOL_PUNTEN1 + _i)}{_s.rij_nr}'] = _p
    WAARDEN[f'{kl(g.KOL_TOTAAL)}{_s.rij_nr}'] = _s.totaal
    WAARDEN[f'{kl(g.KOL_AANTAL)}{_s.rij_nr}'] = _s.aantal_juist
    WAARDEN[f'{kl(g.KOL_RANG)}{_s.rij_nr}'] = RANG[_s.naam]
assert set(CELLEN) == set(WAARDEN), 'formules en waarden dekken niet dezelfde cellen'

AANTAL_CELLEN = len(CELLEN)

# ====================================================================
#  het antwoordblad
# ====================================================================
UITSLAG = {
    'winnaar': WINNAAR.naam,
    'hoogste': HOOGSTE,
    'vraag_iedereen': VRAAG_IEDEREEN,
    'vraag_moeilijkst': VRAAG_MOEILIJKST,
    'rang_gelijk': RANG_GELIJK,
    'rang_ontbreekt': RANG_ONTBREEKT,
}
ANTWOORDBLAD = [(vraag_tekst, UITSLAG[sleutel])
                for vraag_tekst, sleutel in g.UITSLAG_VRAGEN]
UITSLAG_KOP = ["Vraag", "Antwoord"]
UITSLAG_KOPRIJ = 1
UITSLAG_START = UITSLAG_KOPRIJ + 1
UITSLAG_EIND = UITSLAG_START + len(ANTWOORDBLAD) - 1
assert all(a != '' and a is not None for _v, a in ANTWOORDBLAD), 'leeg antwoord'


def _tabel(koppen, rijen):
    breed = [max([len(str(k))] + [len(str(r[i])) for r in rijen])
             for i, k in enumerate(koppen)]
    lijn = '  '.join(str(k).ljust(breed[i]) for i, k in enumerate(koppen))
    uit = [lijn, '-' * len(lijn)]
    for r in rijen:
        uit.append('  '.join(str(w).ljust(breed[i]) for i, w in enumerate(r)))
    return '\n'.join(uit)


if __name__ == '__main__':
    print('=' * 100); print(g.TITEL); print('=' * 100)

    print('\n--- de zes vragen --------------------------------------------')
    for v in VRAGEN:
        print(f'\nvraag {v.nr}  ({v.punten} pt, dia {v.vraagdia}, '
              f'juist-dia {v.juistdia})  [{v.gaat_over}]')
        print(f'  {v.vraag}')
        for letter, keuze in zip(g.LETTERS, v.keuzes):
            vink = '  <= JUIST' if letter == v.juist else ''
            print(f'    {letter}. {keuze}{vink}')
        if vink:
            pass
    print(f'\n{AANTAL_VRAGEN} vragen, {TOTAAL_PUNTEN} punten te verdienen')

    print('\n--- de koppelingskaart ---------------------------------------')
    print(_tabel(['Dia', 'Knop', 'Springt naar', 'Waarom'],
                 [[k.dia, k.knop,
                   f'dia {k.doel}' if k.soort == 'dia' else k.doel,
                   k.waarom] for k in KOPPELINGEN]))
    print(f'\n{AANTAL_KOPPELINGEN} koppelingen, waarvan '
          f'{len(KLAAR_IN_BESTAND)} al in het startbestand en '
          f'{len(TEMAKEN_KOPPELINGEN)} te maken')

    print('\n--- het scorebord --------------------------------------------')
    print(_tabel(['Rij', 'Speler'] + [f'V{v.nr}' for v in VRAGEN]
                 + [f'P{v.nr}' for v in VRAGEN]
                 + ['Totaal', 'Juist', 'Rang'],
                 [[s.rij_nr, s.naam] + list(s.letters) + list(s.punten)
                  + [s.totaal, s.aantal_juist, RANG[s.naam]]
                  for s in SPELERS]))
    print(f'\nrij {g.RIJ_NUMMER}: het vraagnummer (staat klaar)')
    print(f'rij {g.RIJ_JUIST}: ' + '  '.join(
        f'{kl(g.KOL_LETTER1 + i)}{g.RIJ_JUIST}={v.juist}'
        for i, v in enumerate(VRAGEN)))
    print(f'rij {g.RIJ_PUNTEN}: ' + '  '.join(
        f'{kl(g.KOL_LETTER1 + i)}{g.RIJ_PUNTEN}={v.punten}'
        for i, v in enumerate(VRAGEN)))

    print('\n--- de formules ----------------------------------------------')
    for cel in [f'{_L1}{g.RIJ_JUIST}', f'{_L1}{g.RIJ_PUNTEN}',
                f'{_P1}{g.SCORE_START}', f'{_N}{g.SCORE_START}',
                f'{kl(g.KOL_AANTAL)}{g.SCORE_START}',
                f'{kl(g.KOL_RANG)}{g.SCORE_START}']:
        print(f'  {cel:>4}  {CELLEN[cel]}')
    print(f'\n  uitdaging, de winnaar op naam:\n        {FORMULE_WINNAAR}')
    print(f'\n{AANTAL_CELLEN} cellen met een formule')

    print('\n--- de uitslag -----------------------------------------------')
    print(_tabel(['Vraag', 'Antwoord'], ANTWOORDBLAD))
    print(f'\njuist per vraag: ' + '  '.join(
        f'v{nr}={n}/{AANTAL_SPELERS}' for nr, n in JUIST_PER_VRAAG.items()))
    print(f'gelijke stand: {" en ".join(GELIJKE_SPELERS)} met '
          f'{GELIJKE_SCORE} punten, samen op plaats {RANG_GELIJK}; '
          f'plaats {RANG_ONTBREEKT} komt niet voor')
