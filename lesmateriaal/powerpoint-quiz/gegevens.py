# -*- coding: utf-8 -*-
"""De gegevens van de quizbundel. Alles komt hiervandaan.

De quiz is een PowerPointshow die zichzelf bestuurt: je kan er alleen door
met de knoppen. Het scorebord is een Excelblad.

Eén ding hier is belangrijker dan de rest: DIAORDE. De volgorde waarin de
dia's in het bestand staan is NIET de volgorde van het spel. De fout-dia
staat achteraan en wordt het meest bezocht. Die twee niet door elkaar halen
is de hele bundel.
"""
import sys

sys.dont_write_bytecode = True

TITEL = "PowerPoint en Excel — bouw je eigen quizshow"
ONDERTITEL = "Een show die zichzelf bestuurt, en een scorebord dat rekent"
SHOW = "DE GROTE OFFICEQUIZ"
LESUREN = 3
MINUTEN_PER_LESUUR = 50

PRESENTATIE = "quiz-startbestand.pptx"
WERKBOEK = "quiz-scorebord.xlsx"
THEORIEBUNDEL = "quiz-theorie.docx"
OPDRACHTBUNDEL = "quiz-opdracht.docx"
SLEUTELBUNDEL = "quiz-lerarensleutel.docx"

# ====================================================================
#  de zes vragen
# ====================================================================
# (vraag, [A, B, C], juiste letter, punten, waar het over gaat)
VRAGEN_RUW = [
    ("Wat doet VERT.ZOEKEN?",
     ["Het zoekt in de eerste kolom en geeft iets uit dezelfde rij.",
      "Het sorteert een lijst van klein naar groot, van boven naar onder.",
      "Het telt hoeveel keer een bepaalde waarde in een lijst voorkomt."],
     "A", 10, "VERT.ZOEKEN"),
    ("Je maakt etiketten in Word. Wanneer klik je op Etiketten bijwerken?",
     ["Meteen, nog voor je het eerste etiket opmaakt.",
      "Na Voltooien en samenvoegen.",
      "Pas als het eerste etiket volledig klaar en opgemaakt is."],
     "C", 10, "etiketten samenvoegen"),
    ("In een Excelcel staat € 45,00. Je voegt die cel samen in een "
     "Wordbrief. Wat staat er in de brief?",
     ["€ 45,00, net zoals in Excel.",
      "45, zonder euroteken.",
      "Een foutmelding."],
     "B", 15, "opmaak is geen inhoud"),
    ("Wat heeft een draaitabel nodig om te kunnen werken?",
     ["Een koprij, en geen lege kolommen of rijen in de lijst.",
      "Minstens één grafiek op hetzelfde blad.",
      "Een lijst die al gesorteerd is."],
     "A", 10, "draaitabellen"),
    ("Waarom zet je de datum in een brief met een tabstop rechts, en niet "
     "met spaties?",
     ["Omdat spaties niet toegelaten zijn in Word.",
      "Omdat het sneller typt.",
      "Omdat de datum bij een langere naam weer scheef staat."],
     "C", 15, "tabstops"),
    ("Wat doet een slicer bij een draaitabel?",
     ["Hij verwijdert rijen uit de lijst.",
      "Hij filtert de draaitabel, en de draaigrafiek beweegt mee.",
      "Hij maakt de tabel breder."],
     "B", 20, "slicers"),
]
LETTERS = ["A", "B", "C"]

VRAAG_BLAD = "Vragen"
VRAAG_KOP = ["Nr", "Vraag", "A", "B", "C", "Juist", "Punten"]
VRAAG_KOPRIJ = 1
VRAAG_START = VRAAG_KOPRIJ + 1
VRAAG_EIND = VRAAG_START + len(VRAGEN_RUW) - 1

# ====================================================================
#  de dia's
# ====================================================================
# De show telt 3 + 2 per vraag dia's:
#   1  de titeldia met de startknop
#   2  de spelregels
#   dan per vraag: de vraagdia en de juist-dia
#   dan de fout-dia (ÉÉN voor alle vragen samen)
#   dan de einddia
TITELDIA = 1
REGELDIA = 2
EERSTE_VRAAGDIA = 3


def vraagdia(nr):
    """Het dianummer van de vraagdia van vraag nr (1 tot 6)."""
    return EERSTE_VRAAGDIA + (nr - 1) * 2


def juistdia(nr):
    """Het dianummer van de juist-dia van vraag nr."""
    return vraagdia(nr) + 1


def FOUTDIA():
    return EERSTE_VRAAGDIA + len(VRAGEN_RUW) * 2


def EINDDIA():
    return FOUTDIA() + 1


AANTAL_DIAS = EERSTE_VRAAGDIA + len(VRAGEN_RUW) * 2 + 1

# welke dia's staan al volledig klaar in het startbestand, met hun
# koppelingen erin? Vraag 1 is het uitgewerkte voorbeeld.
VOORBEELDVRAAG = 1
# vraag 2 doen ze in stap 1, vraag 3 tot 6 in stap 3
STAP1_VRAAG = 2
STAP3_VRAGEN = [3, 4, 5, 6]

KNOP_JUIST = "Volgende vraag"
KNOP_FOUT = "Probeer opnieuw"
KNOP_START = "START"
KNOP_OPNIEUW = "Nog eens spelen"
SPRONG_LAATST = "lastslideviewed"
SPRONG_EERSTE = "firstslide"

SPELREGELS = [
    "Je klikt op A, B of C.",
    "Juist? Dan ga je naar de volgende vraag.",
    "Fout? Dan kom je bij deze vraag terug.",
    "Klikken náást een knop doet niets. Dat is met opzet.",
]

# ====================================================================
#  het scorebord
# ====================================================================
SCORE_BLAD = "Scorebord"
# Boven de letterkolommen staan drie rijen. Rij 1 staat klaar; rij 2 en 3
# halen ze met VERT.ZOEKEN uit het blad Vragen. Daarna pas de koprij.
RIJ_NUMMER = 1          # het vraagnummer, staat klaar
RIJ_JUIST = 2           # de juiste letter    <- VERT.ZOEKEN
RIJ_PUNTEN = 3          # de punten           <- VERT.ZOEKEN
SCORE_KOPRIJ = 4
SCORE_START = SCORE_KOPRIJ + 1

# de kolommen: eerst de gegeven letters, dan de punten, dan de uitslag
KOL_SPELER = 1
KOL_LETTER1 = 2                                    # B tot G
KOL_PUNTEN1 = KOL_LETTER1 + len(VRAGEN_RUW)        # H tot M
KOL_TOTAAL = KOL_PUNTEN1 + len(VRAGEN_RUW)         # N
KOL_AANTAL = KOL_TOTAAL + 1                        # O
KOL_RANG = KOL_TOTAAL + 2                          # P

# (speler, de zes gegeven letters)
# Ze staan NIET op volgorde van score: de winnaar staat op rij zes van de
# acht. Wie de rangorde met het oog wil doen in plaats van met RANG, gaat de
# bok in.
SPELERS_RUW = [
    ("Amber",  ["A", "C", "B", "A", "C", "C"]),
    ("Yusuf",  ["A", "B", "B", "A", "C", "A"]),
    ("Lotte",  ["A", "C", "B", "A", "A", "B"]),
    ("Milan",  ["A", "C", "B", "A", "B", "C"]),
    ("Fien",   ["A", "C", "A", "A", "B", "A"]),
    ("Rayan",  ["B", "C", "B", "A", "A", "C"]),
    ("Noor",   ["A", "C", "C", "A", "C", "A"]),
    ("Thibo",  ["C", "A", "B", "A", "A", "C"]),
]

PUNTEN_LEEG = 0        # wat er in de puntenkolom staat bij een fout antwoord

# de kolomtitels van het scorebord
SCORE_KOP = (["Speler"]
             + [f"V{i}" for i in range(1, len(VRAGEN_RUW) + 1)]
             + [f"P{i}" for i in range(1, len(VRAGEN_RUW) + 1)]
             + ["Totaal", "Aantal juist", "Rang"])

# welke kolommen de leerling zelf maakt, en met wat
TEMAKEN = {
    'juist': "de juiste letter per vraag, uit het blad Vragen",
    'punten': "de punten per vraag, uit het blad Vragen",
    'P': "de punten die deze speler op deze vraag haalde",
    'Totaal': "de som van de zes puntenkolommen",
    'Aantal juist': "op hoeveel vragen deze speler punten haalde",
    'Rang': "de plaats in de eindstand",
}

# ====================================================================
#  wat ze met de pen invullen, in de opdrachtbundel zelf
# ====================================================================
# stap 1: het proefje met vraag 2. (wat je doet, wat je moet noteren)
TEST_STAP1 = [
    "Je klikt op de JUISTE knop. Waar kom je terecht?",
    "Je klikt op de EERSTE foute knop. Waar kom je terecht?",
    "En dan op " + KNOP_FOUT + ". Waar kom je terecht?",
    "Je klikt op de TWEEDE foute knop en dan weer op " + KNOP_FOUT + ". "
    "En nu?",
]
TEST_STAP1_KOP = ["Wat je doet", "Op welke dia kom je? (nummer en titel)"]

# stap 5: het testverslag van de quiz van je buur
TEST_STAP5 = [
    "Kan je vooruit zonder te antwoorden? (klik vijf keer naast een knop)",
    "Brengt elk fout antwoord je terug bij DEZELFDE vraag?",
    "Wordt er een vraag overgeslagen als je alles juist speelt?",
    "Werkt de knop op de einddia?",
]
TEST_STAP5_KOP = ["Wat je nakijkt", "Ja / nee", "Wat er misging"]

UITSLAG_BLAD = "Uitslag"
UITSLAG_VRAGEN = [
    ("Wie wint de quiz?", 'winnaar'),
    ("Hoeveel punten heeft de winnaar?", 'hoogste'),
    ("Welke vraag had iedereen juist?", 'vraag_iedereen'),
    ("Welke vraag had bijna niemand juist?", 'vraag_moeilijkst'),
    ("Twee spelers eindigen gelijk. Welke plaats krijgen ze van RANG?",
     'rang_gelijk'),
    ("Welke plaats komt daardoor niet voor in de kolom Rang?",
     'rang_ontbreekt'),
]
