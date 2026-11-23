# -*- coding: utf-8 -*-
"""De vijf stappen van de quizbundel, met de punten erbij.

Drie lesuren, 150 minuten, 100 punten. Twee bonussen bovenop.
De puntentelling staat hier en nergens anders.
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))


def _laad(naam, bestand):
    s = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


g = _laad('g', 'gegevens.py')
a = _laad('a', 'antwoorden.py')
f = _laad('f', 'fiches.py')

PRESENTATIE = g.PRESENTATIE
WERKBOEK = g.WERKBOEK
THEORIEBUNDEL = g.THEORIEBUNDEL

# wat ze afleveren
LEVERING = [
    ("quiz-jouwnaam.pptx", "je quizshow, met alle knoppen werkend"),
    ("scorebord-jouwnaam.xlsx", "het scorebord, met de formules erin"),
]

STAPPEN = [
    dict(
        nr=1, titel="De motor", waar="PowerPoint", minuten=25,
        fiches=[f.op_naam('Een koppeling naar een dia'),
                f.op_naam('Testen')],
        inleiding=[
            f'Open {g.PRESENTATIE}. Er staan {g.AANTAL_DIAS} dia\'s in. '
            f'Vraag 1 is al helemaal bedraad: dat is je voorbeeld. De rest '
            f'moet jij doen.',
            'Speel de quiz eerst één keer met Shift+F5 vanaf dia '
            f'{g.vraagdia(1)}. Klik op het juiste antwoord, en daarna nog '
            'een keer op een fout antwoord. Kijk wat er gebeurt.',
            f'Nu dezelfde vier koppelingen voor vraag {g.STAP1_VRAAG}. De '
            'knoppen staan er al; alleen de koppelingen zitten er niet in.',
        ],
        werk=[
            ("De drie antwoordknoppen van vraag "
             f"{g.STAP1_VRAAG}",
             "Elke knop krijgt een koppeling naar een dia. De knop met het "
             "juiste antwoord gaat naar de juist-dia van die vraag; de twee "
             "andere gaan allebei naar dezelfde fout-dia achteraan.", 9),
            ("De knop Volgende vraag op de juist-dia",
             f"Die springt naar de VRAAGDIA van vraag {g.STAP1_VRAAG + 1}, "
             "niet naar de juist-dia ervan. Anders slaat de speler een vraag "
             "over.", 5),
            ("Getest, en opgeschreven wat je zag",
             "Speel vraag 2 vier keer: juist, fout, terug, en nog eens "
             "fout. Vul de tabel hieronder in met het NUMMER en de TITEL "
             "van de dia waar je telkens uitkomt.", 6),
        ],
        klaar="Vraag 2 werkt: juist brengt je naar de volgende vraag, fout "
              "brengt je terug bij vraag 2.",
        controle="Klik op de foute knop van vraag 2 en dan op Probeer "
                 "opnieuw. Kom je terug bij vraag 2 en niet bij vraag 1?",
        vast=[
            "Je ziet geen Koppeling in het lint? Dan staat je cursor in de "
            "tekst in plaats van op de vorm. Klik één keer op de RAND van de "
            "knop.",
            "De koppeling doet niets in de bewerkweergave. Dat hoort: een "
            "koppeling werkt alleen in de diavoorstelling (F5 of Shift+F5).",
        ],
    ),
    dict(
        nr=2, titel="De muisklik uit", waar="PowerPoint", minuten=15,
        fiches=[f.op_naam('De muisklik uitzetten')],
        inleiding=[
            'Start de quiz en klik eens midden op een vraagdia, naast de '
            'knoppen. Je staat op de volgende dia zonder te antwoorden. Zo '
            'is elke quiz in twee klikken te winnen.',
            'Dat zetten we nu dicht. Het is één vinkje, maar je moet het op '
            'ALLE dia\'s zetten.',
        ],
        werk=[
            ("Bij muisklik uit, op alle dia's",
             "Overgangen, rechts bij Volgende dia: het vinkje Bij muisklik "
             "uit. Dan Toepassen op alles, anders geldt het maar voor één "
             "dia.", 8),
            ("Getest",
             "Start de voorstelling en klik vijf keer midden op de dia, "
             "naast de knoppen. Er mag niets gebeuren.", 4),
            ("De einddia springt terug naar het begin",
             f"De knop {g.KNOP_OPNIEUW} op de laatste dia gaat naar de "
             "eerste dia. Dat kan met een koppeling naar die dia, of met "
             "Actie en Eerste dia.", 3),
        ],
        klaar="Je kan alleen nog vooruit door op een knop te klikken.",
        controle="Klik tien keer snel ergens op de dia. Sta je nog op "
                 "dezelfde vraag?",
        vast=[
            "Het werkt op dia 3 maar niet op dia 5? Dan heb je Toepassen op "
            "alles niet aangeklikt.",
            "De spatiebalk brengt je nog vooruit. Dat hoort: daarvoor is de "
            f"kioskmodus (fiche {f.op_naam('De kioskmodus')}). Die zet je "
            "pas aan als alles getest is.",
        ],
    ),
    dict(
        nr=3, titel="De rest van de quiz", waar="PowerPoint", minuten=35,
        fiches=[f.op_naam('Laatst bekeken dia'),
                f.op_naam('Een dia dupliceren'),
                f.op_naam("Alle vraagdia's hetzelfde")],
        inleiding=[
            f'Nog vier vragen: {", ".join(str(n) for n in g.STAP3_VRAGEN)}. '
            'Dezelfde vier koppelingen per vraag als in stap 1.',
            'En één koppeling die je maar één keer moet maken: de knop op de '
            f'fout-dia. Die springt niet naar een vast dianummer, maar naar '
            f'LAATST BEKEKEN DIA. Daarom heb je één fout-dia nodig in plaats '
            f'van {len(g.VRAGEN_RUW)}.',
        ],
        werk=[
            (f"De vier vragen {g.STAP3_VRAGEN[0]} tot "
             f"{g.STAP3_VRAGEN[-1]} bedraad",
             "Per vraag: drie antwoordknoppen en de knop Volgende vraag. "
             "Vier koppelingen per vraag, zestien in totaal.", 16),
            ("De fout-dia werkt voor elke vraag",
             f"De knop {g.KNOP_FOUT} krijgt via Invoegen, Actie een "
             "koppeling naar Laatst bekeken dia. Niet naar een dianummer.", 5),
            ("De zes vraagdia's zien er hetzelfde uit",
             "Zelfde achtergrond, zelfde lettergrootte, en de drie knoppen "
             "op dezelfde plaats. Dupliceren geeft je dat gratis.", 4),
        ],
        klaar="De hele quiz is van begin tot eind te spelen, en bij elk fout "
              "antwoord kom je terug bij de vraag waar je was.",
        controle="Speel de quiz één keer volledig fout. Je moet zes keer bij "
                 "de juiste vraag terugkomen en nooit vooruitspringen.",
        vast=[
            "Vraag 4 brengt je naar de juist-dia van vraag 3? Dan heb je de "
            "dia gedupliceerd en de koppelingen niet nagekeken. Dat is de "
            "fout die iedereen maakt.",
            "De knop Probeer opnieuw brengt je altijd naar vraag 1? Dan staat "
            "er een koppeling naar dia "
            f"{g.vraagdia(1)} in plaats van naar Laatst bekeken dia.",
        ],
    ),
    dict(
        nr=4, titel="Het scorebord", waar="Excel", minuten=40,
        fiches=[f.op_naam('Het juiste antwoord ophalen'),
                f.op_naam('B1, B$1 of $B$1'),
                f.op_naam('RANG.GELIJK'),
                f.op_naam('Tellen en de winnaar noemen')],
        inleiding=[
            f'Open {g.WERKBOEK}. Op het blad {g.VRAAG_BLAD} staan de zes '
            f'vragen met het juiste antwoord en de punten. Op het blad '
            f'{g.SCORE_BLAD} staan acht spelers met de letters die ze '
            f'geantwoord hebben.',
            'Niets van dat scorebord rekent al. Vijf formules en het staat '
            'er.',
            'Let op de dollartekens. Alle vijf de formules sleep je door, en '
            'vier van de vijf gaan stuk als je het dollarteken vergeet — '
            'zonder foutmelding, met verkeerde punten.',
        ],
        werk=[
            (f"Rij {g.RIJ_JUIST} en {g.RIJ_PUNTEN}: het juiste antwoord en "
             "de punten",
             f"Haal met VERT.ZOEKEN per vraag de juiste letter en de punten "
             f"uit het blad {g.VRAAG_BLAD}. Het vraagnummer staat in rij "
             f"{g.RIJ_NUMMER} en staat klaar.", 5),
            ("De zes puntenkolommen",
             "Per speler, per vraag: heeft hij de juiste letter, dan de "
             "punten van die vraag, anders 0. Eén formule die je naar rechts "
             "én naar beneden sleept.", 6),
            ("De kolom Totaal",
             "Tel de zes puntencellen van die rij op, van de eerste "
             "puntenkolom tot de laatste. Niet de letterkolommen "
             "meetellen.", 3),
            ("De kolom Aantal juist",
             "Op hoeveel van de zes vragen haalde deze speler punten? Tel de "
             "puntencellen die groter zijn dan nul.", 2),
            ("De kolom Rang",
             "De plaats in de eindstand, met RANG.GELIJK. Het bereik met de "
             "scores zet je vast met dollartekens.", 3),
        ],
        vragen=a.ANTWOORDBLAD,
        klaar=f"Alle {a.AANTAL_CELLEN} cellen rekenen, en de zes vragen op "
              f"het blad {g.UITSLAG_BLAD} zijn ingevuld.",
        controle=f"Tel de kolom Totaal eens op, van de eerste speler tot de "
                 f"laatste: dat moet {a.TOTAAL_ALLE} zijn. En niemand mag "
                 f"een plaats hebben die hoger is dan {a.AANTAL_SPELERS}.",
        vast=[
            "#N/B in rij 2? Dan zoekt VERT.ZOEKEN in het verkeerde bereik, "
            "of je vergat ONWAAR.",
            "Iedereen staat op plaats 1? Dan staat het bereik van "
            "RANG.GELIJK zonder dollartekens.",
            "In kolom I tot M staan dezelfde punten als in H? Dan heb je "
            "$B$2 gezet in plaats van B$2.",
        ],
    ),
    dict(
        nr=5, titel="Spelen en afleveren", waar="beide", minuten=35,
        fiches=[f.op_naam('Testen'), f.op_naam('De kioskmodus')],
        inleiding=[
            'Wissel met een klasgenoot. Jij speelt zijn quiz, hij speelt de '
            'jouwe. Een quiz die jij zelf gemaakt hebt, lijkt altijd te '
            'werken — dat is net het probleem.',
            'Speel de quiz van je buur twee keer: één keer alleen juiste '
            'antwoorden, één keer alleen foute. Schrijf op wat niet werkt.',
            'Daarna zet je zijn opmerkingen om in verbeteringen aan je eigen '
            'quiz.',
        ],
        werk=[
            ("Je testverslag van de quiz van je buur",
             f"Vul de tabel hieronder in: {len(g.TEST_STAP5)} dingen "
             "nakijken, en per punt "
             "schrijven wat er misging. Een verslag dat alleen ja zegt, "
             "telt niet — dan heb je niet gezocht.", 6),
            ("De fouten die hij in jouw quiz vond, zijn weg",
             "Los op wat hij gevonden heeft en laat hem het opnieuw "
             "proberen.", 6),
            ("Afgeleverd met de juiste namen",
             "De twee bestanden met jouw naam erin: "
             + " en ".join(n for n, _w in LEVERING) + ".", 3),
        ],
        klaar="Je buur heeft je quiz uitgespeeld zonder vast te lopen en "
              "zonder te kunnen spieken.",
        controle="Zet pas nu de kioskmodus aan, als alles werkt. Loopt je "
                 "quiz dan nog vast, dan mist er een knop.",
        vast=[
            "Je buur loopt vast op een dia zonder knoppen? Dan heb je een "
            "dia gedupliceerd en de knoppen verwijderd in plaats van de "
            "tekst.",
            "Zet de kioskmodus uit als je nog iets moet herstellen. Je kan "
            "hem daarna weer aanzetten.",
        ],
    ),
]

BONUS = [
    dict(naam="Twee eigen vragen",
         hoe="Voeg twee vragen van jezelf toe, over wat je wil. Twee "
             "vraagdia's, twee juist-dia's, acht koppelingen, en de twee "
             "vragen bijgezet op het blad " + g.VRAAG_BLAD + ". Je knoppen "
             "maak je zelf — kopieer er een van een bestaande dia, dan "
             "staan ze even groot.",
         punten=5,
         fiches=[f.op_naam('Een knop maken'),
                 f.op_naam('Een dia dupliceren')]),
    dict(naam="De winnaar op naam",
         hoe="Zet op het blad " + g.UITSLAG_BLAD + " de naam van de winnaar "
             "met een formule in plaats van met de hand. VERT.ZOEKEN kan "
             "dit niet, want de naam staat LINKS van de score — INDEX en "
             "VERGELIJKEN wel.",
         punten=3,
         fiches=[f.op_naam('Tellen en de winnaar noemen')]),
]


def punten_van(stap):
    return (sum(p for _n, _h, p in stap['werk'])
            + len(stap.get('vragen', [])))


TOTAAL = sum(punten_van(s) for s in STAPPEN)
MINUTEN = sum(s['minuten'] for s in STAPPEN)
LESUREN = g.LESUREN
PUNTEN_BONUS = sum(b['punten'] for b in BONUS)
PUNTEN_POWERPOINT = sum(punten_van(s) for s in STAPPEN
                        if s['waar'] == 'PowerPoint')
PUNTEN_EXCEL = sum(punten_van(s) for s in STAPPEN if s['waar'] == 'Excel')


def vragen_van(stap):
    """De vragen van deze stap, met het rijnummer op het blad Uitslag."""
    uit = []
    for i, (vraag, antwoord) in enumerate(stap.get('vragen', [])):
        uit.append((a.UITSLAG_START + i, vraag, antwoord))
    return uit


if __name__ == '__main__':
    print('=' * 104); print(g.TITEL); print('=' * 104)
    for s in STAPPEN:
        fiches = ', '.join(str(n) for n in s['fiches'])
        print(f"stap {s['nr']}  {s['titel']:<24} {s['waar']:<11} "
              f"{s['minuten']:>3} min  fiche {fiches:<12} "
              f"werk {sum(p for _n, _h, p in s['werk']):>2} + vragen "
              f"{len(s.get('vragen', [])):>2} = {punten_van(s):>3}")
    print()
    print(f'{TOTAAL} punten, {MINUTEN} minuten ({MINUTEN / 50:g} lesuren), '
          f'{PUNTEN_BONUS} punten bonus')
    print(f'PowerPoint {PUNTEN_POWERPOINT} pt, Excel {PUNTEN_EXCEL} pt, '
          f'de rest samen {TOTAAL - PUNTEN_POWERPOINT - PUNTEN_EXCEL} pt')
