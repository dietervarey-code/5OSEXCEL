# -*- coding: utf-8 -*-
"""Het theorieboekje van de quizbundel: twaalf fiches.

Eigen nummering, van 1 tot 12. Dit is een ander vak dan de samenvoegbundels
(PowerPoint in plaats van Word), dus een eigen boekje met een eigen reeks.
Waar een Excelfunctie terugkomt die ze al kennen, verwijst de fiche naar
excel-functiebladen.docx in plaats van ze te herhalen.

De lintnamen zijn die van het Nederlandstalige PowerPoint en Excel
(Microsoft 365 en 2021).
"""
import sys

sys.dont_write_bytecode = True

FUNCTIEBOEKJE = "excel-functiebladen.docx"
FICHE_START = 1

DELEN = ["De knoppen", "De show dichtzetten", "Het scorebord"]

FICHES = [
    # ======================================= deel 1 — de knoppen
    dict(
        deel="De knoppen", naam="Een knop maken",
        wat="Een vorm met tekst erin. Dat is alles wat een knop is.",
        stappen=[
            'Invoegen, Vormen, kies de afgeronde rechthoek.',
            'Sleep hem op de dia. Hou hem groot genoeg: een knop die je met '
            'de muis moet zoeken, is een slechte knop.',
            'Typ meteen de tekst — je hoeft niet eerst te klikken. Begin met '
            'de letter: "A", dan de keuze erachter.',
            'Eén knop klaar? Kopieer hem (Ctrl+C, Ctrl+V) voor de twee '
            'andere. Dan staan ze zeker even groot.',
            'Zet ze netjes onder elkaar: selecteer de drie, Vormopmaak, '
            'Uitlijnen, Links uitlijnen, en dan Verticaal verdelen.',
        ],
        uitleg=[
            'Een knop is geen apart soort object. Het is een vorm, en elke '
            'vorm kan een koppeling krijgen. Een afbeelding of een tekstvak '
            'kan dat ook.',
            'Maak de drie knoppen even groot en even breed. Een quiz waarin '
            'de knoppen dansen van dia tot dia ziet slordig uit, en de '
            'speler moet elke keer opnieuw zoeken.',
        ],
        weten=['Hou je Shift in terwijl je sleept, dan blijft de vorm recht.',
               'Met de pijltjestoetsen verschuif je een geselecteerde vorm '
               'per stapje. Met Ctrl erbij per punt — dat is fijner dan '
               'slepen.'],
        fout='De tekst náást de knop zetten in een eigen tekstvak. Dan werkt '
             'de knop alleen als je precies op de vorm klikt en niet op de '
             'tekst. Typ de tekst IN de vorm.',
    ),
    dict(
        deel="De knoppen", naam="Een koppeling naar een dia",
        wat="Op deze knop klikken brengt de speler naar een dia die jij "
            "kiest.",
        stappen=[
            'Klik de vorm aan, zodat hij geselecteerd is (één keer klikken, '
            'niet in de tekst).',
            'Invoegen, Koppeling (of rechtsklikken, Koppeling).',
            'Kies links Plaats in dit document.',
            'Kies in de lijst de dia waar deze knop naartoe moet. Rechts zie '
            'je een voorbeeldje — kijk daarnaar, de titels lijken op elkaar.',
            'OK. Test meteen met Shift+F5.',
        ],
        uitleg=[
            'Een koppeling hoort bij de VORM, niet bij de dia. Drie knoppen '
            'op dezelfde dia kunnen dus naar drie verschillende plaatsen '
            'springen. Dat is precies wat een quiz nodig heeft.',
            'In de lijst Plaats in dit document staan ook Volgende dia en '
            'Vorige dia. Die zien er handig uit en zijn het niet: zet je '
            'later een dia tussen, dan springt je knop ergens anders naartoe '
            'dan je dacht. Kies de dia bij naam.',
        ],
        voorbeeld=dict(
            koppen=['Knop', 'Koppeling naar', 'Waarom'],
            rijen=[['A (het juiste antwoord)', 'de juist-dia van die vraag',
                    'de speler mag door'],
                   ['B', 'de fout-dia', 'één dia voor alle foute antwoorden'],
                   ['C', 'de fout-dia', 'dezelfde dia, dezelfde koppeling']]),
        fout='Vergeten te testen. Een koppeling die naar de verkeerde dia '
             'wijst, ziet in de bewerkweergave precies hetzelfde uit als een '
             'juiste. Je ziet het alleen in de diavoorstelling.',
    ),
    dict(
        deel="De knoppen", naam="Laatst bekeken dia",
        wat="Een knop die terugspringt naar waar de speler vandaan kwam, "
            "waar dat ook was.",
        stappen=[
            'Klik de knop Probeer opnieuw op de fout-dia aan.',
            'Invoegen, Actie (niet Koppeling — dit staat ernaast).',
            'Tabblad Muisklik, Hyperlink naar.',
            'Kies in de lijst Laatst bekeken dia.',
            'OK.',
        ],
        uitleg=[
            'Dit is de truc waardoor je ÉÉN fout-dia nodig hebt in plaats '
            'van zes. De knop weet niet waar hij naartoe moet, en dat is net '
            'goed: hij gaat terug naar de dia waar de speler het laatst was. '
            'Kwam de speler van vraag 4, dan gaat hij terug naar vraag 4.',
            'Zonder deze truc moet je per vraag een eigen fout-dia maken, '
            'elk met een eigen terugknop. Dat werkt ook, maar het zijn zes '
            'dia\'s en zes koppelingen meer, en bij elke verandering zes keer '
            'werk.',
        ],
        weten=['Actie en Koppeling doen bijna hetzelfde. Actie kan iets meer: '
               'Laatst bekeken dia, een geluid bij de klik, en Markeren bij '
               'klikken.',
               'In dezelfde lijst staat ook Voorstelling beëindigen. Dat is '
               'een nette knop voor je einddia.'],
        fout='Op de fout-dia een koppeling naar een vaste dia zetten. Dan '
             'komt een speler die bij vraag 5 de bal missloeg, terug bij '
             'vraag 1 — en dat merkt niemand bij het testen, want bij vraag '
             '1 lijkt het te werken.',
    ),
    dict(
        deel="De knoppen", naam="Een dia dupliceren",
        wat="Een kopie van een dia maken, met alles erop.",
        stappen=[
            'Rechtsklik op de dia in de lijst links, Dia dupliceren '
            '(of Ctrl+D).',
            'Pas de tekst aan: de vraag, de drie keuzes.',
            'Loop daarna ELKE knop na en zet zijn koppeling goed.',
        ],
        uitleg=[
            'Dupliceren is de snelste manier om een quiz te bouwen: één '
            'vraagdia goed maken en dan vijf keer kopiëren.',
            'Maar de koppelingen gaan mee. De kopie van vraag 1 heeft nog de '
            'knoppen van vraag 1, en die wijzen naar de juist-dia van vraag '
            '1. Je nieuwe vraag 2 stuurt de speler dus terug naar vraag 1 — '
            'en dat voelt in de voorstelling aan als een quiz die blijft '
            'hangen.',
        ],
        weten=['De fout-knoppen zijn de uitzondering: die wijzen allemaal '
               'naar dezelfde fout-dia, dus die mag je laten staan na het '
               'dupliceren. Alleen de knop van het JUISTE antwoord en de '
               'knop Volgende vraag moeten telkens opnieuw.'],
        fout='Dupliceren en de koppelingen niet nakijken. Dit is de meest '
             'gemaakte fout van de hele opdracht, en je ziet hem alleen door '
             'de quiz echt te spelen.',
    ),
    # ======================================= deel 2 — dichtzetten
    dict(
        deel="De show dichtzetten", naam="De muisklik uitzetten",
        wat="Klikken náást een knop mag niets doen. Anders is je quiz stuk.",
        stappen=[
            'Tabblad Overgangen.',
            'Kijk helemaal rechts bij Volgende dia.',
            'Vink Bij muisklik UIT. Laat Na zoveel seconden ook uit.',
            'Klik op Toepassen op alles. Nu geldt het voor elke dia.',
            'Test: start de voorstelling en klik midden op de dia. Er mag '
            'niets gebeuren.',
        ],
        uitleg=[
            'PowerPoint is gemaakt om te presenteren, en in een presentatie '
            'ga je vooruit door te klikken. In een quiz is dat juist de '
            'ramp: de speler klikt ergens naast een knop en staat zonder te '
            'antwoorden op de volgende dia. Of erger: op de juist-dia, bij '
            'een vraag die hij niet beantwoord heeft.',
            'Met Bij muisklik uit kan er nog maar één ding vooruit brengen: '
            'een knop met een koppeling. Dat is de bedoeling.',
        ],
        weten=['De pijltjestoetsen, de spatiebalk, Enter en Page Down werken '
               'nog wel. Wil je die ook dicht, gebruik dan de kioskmodus '
               '(volgende fiche).',
               'Esc stopt de voorstelling altijd. Dat blijft zo, en dat is '
               'maar goed ook.'],
        fout='Het op één dia uitzetten en Toepassen op alles vergeten. Dan '
             'werkt je eerste vraag netjes en de rest niet.',
    ),
    dict(
        deel="De show dichtzetten", naam="De kioskmodus",
        wat="De voorstelling helemaal dichtzetten: alleen de knoppen werken.",
        stappen=[
            'Tabblad Dia-voorstelling, Dia-voorstelling instellen.',
            'Kies bij Type presentatie: Bekeken bij een stand '
            '(volledig scherm).',
            'OK.',
        ],
        uitleg=[
            'In de kioskmodus doen de spatiebalk, Enter en de pijltjes niets '
            'meer. Er is geen weg vooruit behalve je eigen knoppen. Zo staat '
            'een quiz op een beurs of in een gang: iemand kan ermee spelen '
            'en niets stukmaken.',
            'Dit is de stevigste oplossing, maar hij is onverbiddelijk: heb '
            'je ergens een knop vergeten, dan zit de speler muurvast. Zet de '
            'muisklik eerst uit, test de hele quiz, en zet daarna pas de '
            'kiosk aan.',
        ],
        weten=['Esc stopt de voorstelling ook in kioskmodus.',
               'Een dia die je NIET in de voorstelling wil (bv. een '
               'werkblaadje voor jezelf) hoef je niet te verwijderen: '
               'rechtsklik op de dia, Dia verbergen. Een gewone koppeling '
               'kan er wel nog naartoe springen.'],
        fout='De kiosk aanzetten voor je getest hebt. Mis je één koppeling, '
             'dan kan je in de voorstelling niet meer verder en lijkt het of '
             'je hele quiz kapot is.',
    ),
    dict(
        deel="De show dichtzetten", naam="Alle vraagdia's hetzelfde",
        wat="Eén keer opmaken in plaats van zes keer, en zes keer hetzelfde.",
        stappen=[
            'Maak je eerste vraagdia helemaal af: de kleuren, de plaats van '
            'de vraag, de drie knoppen, de lettergrootte.',
            'Dupliceer die dia voor elke volgende vraag (Ctrl+D).',
            'Wil je iets veranderen aan ALLE dia\'s tegelijk — bijvoorbeeld '
            'de achtergrondkleur — dan ga je naar Beeld, Diamodel en pas je '
            'het daar aan.',
        ],
        uitleg=[
            'Een quiz met zes vragen die er zes keer een beetje anders '
            'uitzien, leest moeilijker dan een quiz die zes keer identiek is. '
            'De speler moet dan elke keer opnieuw zoeken waar de knoppen '
            'staan.',
            'Dupliceren geeft je dat gratis: de knoppen staan op de pixel '
            'dezelfde plaats. Zelf zes keer een vorm slepen, lukt nooit even '
            'precies.',
        ],
        weten=['In het Diamodel verander je de letter, de kleuren en de '
               'achtergrond van alle dia\'s met die indeling in één keer. '
               'Alles wat je op een gewone dia zet, geldt alleen voor die '
               'dia.'],
        fout='Elke vraagdia van nul maken. Dat is drie keer zoveel werk en '
             'het resultaat is slechter.',
    ),
    dict(
        deel="De show dichtzetten", naam="Testen",
        wat="Een quiz die je niet gespeeld hebt, werkt niet. Altijd.",
        stappen=[
            'F5 start de voorstelling vanaf dia 1.',
            'Shift+F5 start vanaf de dia waar je nu staat. Dat is degene die '
            'je het meest nodig hebt.',
            'Esc stopt.',
            'Speel de quiz één keer helemaal juist: elke vraag goed.',
            'Speel hem daarna nog een keer en klik ALLEEN op foute '
            'antwoorden. Kom je elke keer terug bij de vraag waar je was?',
        ],
        uitleg=[
            'De twee rondes zijn niet hetzelfde. In de eerste test je de '
            'juiste knoppen en de knoppen Volgende vraag. In de tweede test '
            'je de twaalf foute knoppen en de fout-dia. Precies die twaalf '
            'vergeet iedereen.',
            'Een koppeling naar de verkeerde dia is in de bewerkweergave '
            'onzichtbaar. Testen is niet "nog even nakijken": het is de '
            'enige manier om het te zien.',
        ],
        fout='Alleen de juiste antwoorden testen. Dan werkt je quiz voor '
             'niemand behalve voor jou.',
    ),
    # ======================================= deel 3 — het scorebord
    dict(
        deel="Het scorebord", naam="Het juiste antwoord ophalen",
        wat="VERT.ZOEKEN haalt per vraag de juiste letter en de punten uit "
            "het blad Vragen.",
        formule='=VERT.ZOEKEN(B$1;Vragen!$A$2:$G$7;6;ONWAAR)',
        stappen=[
            'In B1 tot G1 staat het vraagnummer: 1 tot 6. Dat staat klaar.',
            'In B2 komt de juiste letter van vraag 1. Zoek het vraagnummer '
            'van die kolom op in het blad Vragen.',
            'De kolom Juist is de ZESDE kolom van het bereik, de kolom '
            'Punten de zevende.',
            'Zet ONWAAR achteraan. Je zoekt een exacte waarde.',
            'Sleep de formule van B2 naar G2 door.',
        ],
        uitleg=[
            'Je kan de juiste letters ook met de hand intypen. Doe dat niet: '
            'verander je later een vraag, dan rekent je scorebord nog met '
            'het oude antwoord en zie je het niet.',
            'Het bereik moet met dollartekens: $A$2:$G$7. Anders schuift het '
            'mee als je de formule doorsleept en zoekt Excel in een bereik '
            'dat naast de tabel ligt.',
        ],
        weten=[f'De volledige fiche van VERT.ZOEKEN staat in '
               f'{FUNCTIEBOEKJE}. Hier staat alleen wat je in dit scorebord '
               f'nodig hebt.'],
        fout='Het dollarteken in het bereik vergeten. De eerste kolom lijkt '
             'dan te werken en vanaf de derde komt er #N/B.',
    ),
    dict(
        deel="Het scorebord", naam="B1, B$1 of $B$1",
        wat="Het dollarteken bepaalt wat er gebeurt als je een formule "
            "doorsleept.",
        formule='=ALS(B5=B$2;B$3;0)',
        stappen=[
            'In H5 komen de punten die Amber op vraag 1 haalde.',
            'Vergelijk haar letter (B5) met de juiste letter. Die staat in '
            'B2 — maar als je naar beneden sleept, moet hij in B2 BLIJVEN '
            'staan. Dus B$2.',
            'Klopt het, dan de punten uit B3. Om dezelfde reden: B$3.',
            'Klopt het niet, dan 0.',
            'Sleep H5 naar rechts tot M5, en dan alles naar beneden tot rij '
            '12. In één beweging: selecteer H5, sleep naar M5, en sleep die '
            'zes cellen samen naar beneden.',
        ],
        uitleg=[
            'Een dollarteken zet iets vast. $ vóór de letter zet de kolom '
            'vast, $ vóór het cijfer de rij.',
            'Hier moet de KOLOM meeschuiven (van B naar C naar D, want vraag '
            '1, 2, 3) en de RIJ vast blijven (rij 2 is de juiste letter, '
            'altijd). Dat is dus B$2: kolom los, rij vast.',
            'Schrijf je B2 zonder dollar, dan kijkt de formule in rij 3 als '
            'je hem één rij naar beneden sleept, en in rij 4 bij de '
            'volgende. Je ziet geen foutmelding — alleen verkeerde punten. '
            'Dat is het gevaarlijkste soort fout.',
        ],
        voorbeeld=dict(
            koppen=['Je typt', 'Sleep je naar beneden', 'Sleep je naar rechts'],
            rijen=[['B2', 'wordt B3, B4, …  (fout)', 'wordt C2, D2, …'],
                   ['B$2', 'blijft B$2  (juist)', 'wordt C$2, D$2 (juist)'],
                   ['$B$2', 'blijft $B$2', 'blijft $B$2  (fout)']]),
        weten=['F4 zet de dollartekens voor je. Klik in de formule op de '
               'celverwijzing en druk F4: je gaat van B2 naar $B$2 naar B$2 '
               'naar $B2 en terug.'],
        fout='Overal $B$2 zetten "om zeker te zijn". Dan werkt kolom H en '
             'staan er in I tot M de punten van vraag 1.',
    ),
    dict(
        deel="Het scorebord", naam="RANG.GELIJK",
        wat="Geeft de plaats van een score in de hele lijst. 1 is de hoogste.",
        formule='=RANG.GELIJK(N5;$N$5:$N$12)',
        stappen=[
            'In P5 komt de plaats van Amber.',
            'Eerst de score van wie je wil weten: N5.',
            'Dan de hele lijst scores, met dollartekens: $N$5:$N$12. Die '
            'lijst mag niet meeschuiven.',
            'Sleep naar beneden tot P12.',
        ],
        uitleg=[
            'RANG.GELIJK kijkt hoeveel scores er hóger zijn en telt er één '
            'bij. Je hoeft dus niets te sorteren — de spelers mogen in '
            'willekeurige orde staan, en dat doen ze hier ook.',
            'Twee gelijke scores krijgen dezelfde plaats. Staan er twee op '
            'plaats 4, dan komt de volgende op plaats 6 en bestaat plaats 5 '
            'niet. Dat is geen fout: dat is hoe een rangschikking werkt. In '
            'de sport zie je hetzelfde.',
            'Een derde argument mag: 0 of niets betekent hoogste eerst, 1 '
            'betekent laagste eerst. Voor een quiz laat je het weg.',
        ],
        weten=['In oudere Excelversies heet de functie RANG. Die werkt nog, '
               'maar RANG.GELIJK is de nieuwe naam en doet hetzelfde.',
               'RANG.GEM geeft bij een gelijke stand het gemiddelde van de '
               'plaatsen: twee keer 4,5 in plaats van twee keer 4.'],
        fout='Het bereik zonder dollartekens. Dan kijkt rij 6 naar N6:N13, '
             'rij 7 naar N7:N14, en krijgt bijna iedereen plaats 1.',
    ),
    dict(
        deel="Het scorebord", naam="Tellen en de winnaar noemen",
        wat="AANTAL.ALS telt hoeveel vragen juist waren. INDEX en "
            "VERGELIJKEN halen de naam van de winnaar op.",
        formule='=AANTAL.ALS(H5:M5;">0")',
        stappen=[
            'In O5 komt op hoeveel vragen Amber punten haalde.',
            'Tel in H5:M5 de cellen die groter zijn dan nul. De voorwaarde '
            'komt tussen aanhalingstekens: ">0".',
            'Voor de uitdaging: de naam van de winnaar. MAX geeft de hoogste '
            'score, VERGELIJKEN zegt op de hoeveelste rij die staat, en '
            'INDEX haalt de naam van die rij.',
        ],
        uitleg=[
            'Aantal juist en het totaal zeggen niet hetzelfde. Wie zes '
            'makkelijke vragen juist heeft, kan minder punten hebben dan wie '
            'er vier moeilijke juist heeft. Kijk in je eigen scorebord: dat '
            'gebeurt hier echt.',
            'VERT.ZOEKEN kan de winnaar niet geven. Het zoekt in de EERSTE '
            'kolom van je bereik en kijkt dan naar rechts — maar de score '
            'staat rechts van de naam, dus je zou naar links moeten kijken. '
            'Daarvoor bestaat INDEX met VERGELIJKEN.',
        ],
        voorbeeld=dict(
            koppen=['Wat je wil', 'Formule'],
            rijen=[['het hoogste aantal punten', '=MAX(N5:N12)'],
                   ['op de hoeveelste rij dat staat',
                    '=VERGELIJKEN(MAX(N5:N12);N5:N12;0)'],
                   ['de naam op die rij',
                    '=INDEX(A5:A12;VERGELIJKEN(MAX(N5:N12);N5:N12;0))']]),
        weten=[f'AANTAL.ALS staat ook in {FUNCTIEBOEKJE}.',
               'Eindigen er twee gelijk aan de kop, dan geeft deze formule de '
               'bovenste van de twee. Voor een quiz met één winnaar is dat '
               'genoeg.'],
        fout='De aanhalingstekens rond ">0" vergeten. Excel begrijpt de '
             'voorwaarde dan niet en geeft 0.',
    ),
]


def nummer(index):
    """De index in FICHES -> het fichenummer zoals het in het boekje staat."""
    return FICHE_START + index


def op_naam(naam):
    for i, kaart in enumerate(FICHES):
        if kaart['naam'] == naam:
            return nummer(i)
    raise KeyError(f'fiche {naam!r} bestaat niet — de fiches heten: '
                   f'{[k["naam"] for k in FICHES]}')


LAATSTE = nummer(len(FICHES) - 1)

if __name__ == '__main__':
    deel = None
    for i, k in enumerate(FICHES):
        if k['deel'] != deel:
            deel = k['deel']
            print(f'\n{deel}')
        print(f'  fiche {nummer(i):>2}. {k["naam"]}')
    print(f'\n{len(FICHES)} fiches, {FICHE_START} tot {LAATSTE}')
