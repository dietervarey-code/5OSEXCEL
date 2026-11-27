# -*- coding: utf-8 -*-
"""De presentatieopdracht: één A4 met de opdracht en de beoordelingsmatrix.

Klein gehouden met opzet. Eén bladzijde, één tabel, geen bijlagen. Wat er
niet op past, hoort er niet op.
"""
import sys

sys.dont_write_bytecode = True

TITEL = "Presentatie — jouw Excelonderwerp in het bedrijfsleven"
DOCUMENT = "presentatie-opdracht.docx"

LESUREN_VOORBEREIDEN = "1 à 2"
MINUTEN_PRESENTEREN = 5
PER_GROEPJE = 2
TOTAAL = 20

# ====================================================================
#  de onderwerpen
# ====================================================================
# Alles wat ze dit trimester gezien hebben. Eén per groepje, zodat de klas
# samen het hele trimester nog eens overloopt.
ONDERWERPEN = [
    "VERT.ZOEKEN",
    "Draaitabel en draaigrafiek",
    "ALS, AANTAL.ALS en SOM.ALS",
    "Tekstfuncties: LINKS, RECHTS, DEEL en VIND.ALLES",
    "Datumfuncties: NETTO.WERKDAGEN en WEEKDAG",
    "Samenvoegen: een Excellijst en een Wordbrief",
    "Etiketten en enveloppen uit één lijst",
    "Voorwaardelijke opmaak en slicers",
    "RANG.GELIJK en een scorebord",
    "TEKST, en waarom opmaak niet meereist naar Word",
]

# ====================================================================
#  de drie toepassingen
# ====================================================================
TOEPASSINGEN = [
    ("Een bedrijf dat je kent",
     "Noem één bedrijf of één soort bedrijf en zeg waar ze dit gebruiken. "
     "Niet 'overal' — één concreet geval."),
    ("Een ander soort bedrijf",
     "Dezelfde functie, maar ergens anders: een winkel, een ziekenhuis, een "
     "transportfirma, een club. Wat is er daar anders aan?"),
    ("Je eigen les",
     "Waar heb JIJ het gebruikt? Toon je eigen bestand op het scherm, en "
     "hou het logboekje hieronder bij terwijl je werkt."),
]

LOGBOEK_KOP = ["Les", "In welk bestand", "Wat je ermee deed"]
LOGBOEK_RIJEN = 4
LOGBOEK_HOOGTE_CM = 0.85

# ====================================================================
#  de matrix
# ====================================================================
# (criterium, punten, wat we willen zien, wat punten kost)
MATRIX = [
    ("Je legt de functie uit", 5,
     "Wat ze doet, wat je typt, en wat eruit komt. Eén voorbeeld op het "
     "scherm.",
     "Enkel voorlezen wat op de slide staat."),
    ("Drie toepassingen", 5,
     "Drie keer, elk in een ander verband, en telkens: waarom is dit hier "
     "handig?",
     "Twee toepassingen, of drie keer hetzelfde in andere woorden."),
    ("Je eigen bestand en je logboek", 4,
     "Je opent je eigen bestand en toont wat je gemaakt hebt. Het logboek "
     "is ingevuld.",
     "Een schermafdruk van iemand anders, of een leeg logboek."),
    ("Presenteren", 4,
     "Verstaanbaar, rechtstaand, en je kijkt naar de klas.",
     "Van je blad lezen, of met je rug naar de klas."),
    ("Tijd en afspraken", 2,
     f"Ongeveer {MINUTEN_PRESENTEREN} minuten, en je bestand staat klaar "
     f"voor je begint.",
     "Drie minuten zoeken naar je bestand."),
]
