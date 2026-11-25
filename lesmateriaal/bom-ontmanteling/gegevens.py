# -*- coding: utf-8 -*-
"""De gegevens van de ontmantelingsopdracht. Alles komt hiervandaan.

Zes dossiers, elk goed voor ÉÉN cijfer van de toegangscode. De code zelf
staat nergens in dit bestand: die wordt in antwoorden.py uit de gegevens
gerekend. Verander je hier één getal, dan verandert de code mee — en de
webpagina ook, want die krijgt haar code uit dezelfde bron.

Drie regels die deze bundel bij elkaar houden:
  1. elk antwoord is een geheel getal van 0 tot 9;
  2. elk antwoord is ONBETWISTBAAR — geen enkele meting ligt precies op de
     grens, geen twee zones delen de hoogste plaats;
  3. een verkeerd afgelezen rij geeft een ANDER cijfer. Anders merkt niemand
     dat er verkeerd gelezen is.
"""
import datetime
import sys

sys.dont_write_bytecode = True

TITEL = "Operatie Nachtuil — kraak de code"
ONDERTITEL = "Zes dossiers, zes cijfers, tien minuten"
OPERATIE = "NACHTUIL"
VERHAAL = (
    "Je zit bij de ontmijningsdienst. Dit is een OEFENING: het toestel in "
    "lokaal 5 is een oefenattrappe van de school, met een lampje en een "
    "luidspreker. Er zit geen springstof in, wel een tijdklok."
)

LESUREN = 1
MINUTEN_OEFENEN = 40
MINUTEN_ONTMANTELEN = 10

STARTBESTAND = "bom-startbestand.xlsx"
OPDRACHTBUNDEL = "bom-opdracht.docx"
SLEUTELBUNDEL = "bom-lerarensleutel.docx"
PAGINA = "bom.html"

# ====================================================================
#  dossier 1 — de warmtesensoren        (AANTAL.ALS)
# ====================================================================
D1_BLAD = "1 Sensoren"
D1_KOP = ["Sensor", "Zone", "Temperatuur"]
D1_GRENS = 40.0
D1_METINGEN = [
    ("S-01", "noord", 38.4), ("S-02", "noord", 41.2), ("S-03", "noord", 39.9),
    ("S-04", "noord", 42.7), ("S-05", "oost", 37.1), ("S-06", "oost", 40.6),
    ("S-07", "oost", 36.8), ("S-08", "oost", 43.1), ("S-09", "zuid", 38.9),
    ("S-10", "zuid", 39.2), ("S-11", "zuid", 41.8), ("S-12", "zuid", 35.4),
    ("S-13", "west", 37.6), ("S-14", "west", 44.0), ("S-15", "west", 38.1),
    ("S-16", "west", 39.7), ("S-17", "kelder", 36.2), ("S-18", "kelder", 39.3),
    ("S-19", "kelder", 37.9), ("S-20", "kelder", 38.6), ("S-21", "dak", 35.9),
    ("S-22", "dak", 39.4), ("S-23", "dak", 42.2), ("S-24", "dak", 36.5),
]
D1_VRAAG = (f"Hoeveel sensoren meten MEER dan {D1_GRENS} graden? "
            "Dat aantal is cijfer 1.")

# ====================================================================
#  dossier 2 — de onderdelenlijst       (VERT.ZOEKEN + RECHTS)
# ====================================================================
D2_BLAD = "2 Onderdelen"
D2_KOP = ["Onderdeel", "Serienummer", "Leverancier", "Jaar"]
D2_ZOEK = "Ontsteker"
D2_ONDERDELEN = [
    ("Behuizing", "K-3074", "Vermeulen nv", 2019),
    ("Drukschakelaar", "K-5512", "Hendriks bvba", 2021),
    ("Ontsteker", "K-4821", "Vermeulen nv", 2020),
    ("Klemmenblok", "K-2965", "Tielens nv", 2018),
    ("Tijdklok", "K-7338", "Hendriks bvba", 2022),
    ("Voeding", "K-1407", "Tielens nv", 2020),
    ("Antenne", "K-6250", "Vermeulen nv", 2023),
    ("Zoemer", "K-8193", "Hendriks bvba", 2019),
    ("Relais", "K-3586", "Tielens nv", 2021),
    ("Printplaat", "K-9024", "Vermeulen nv", 2022),
    ("Batterijhouder", "K-4679", "Hendriks bvba", 2018),
    ("Draadboom", "K-5742", "Tielens nv", 2023),
]
D2_VRAAG = (f"Zoek het onderdeel {D2_ZOEK} op. Het LAATSTE cijfer van zijn "
            "serienummer is cijfer 2.")

# ====================================================================
#  dossier 3 — het logboek              (SOM + het laatste cijfer)
# ====================================================================
D3_BLAD = "3 Logboek"
D3_KOP = ["Datum", "Ploeg", "Minuten"]
D3_LOGBOEK = [
    (datetime.date(2027, 2, 1), "Alfa", 86),
    (datetime.date(2027, 2, 2), "Bravo", 74),
    (datetime.date(2027, 2, 3), "Alfa", 112),
    (datetime.date(2027, 2, 4), "Charlie", 59),
    (datetime.date(2027, 2, 5), "Bravo", 93),
    (datetime.date(2027, 2, 8), "Alfa", 68),
    (datetime.date(2027, 2, 9), "Charlie", 127),
    (datetime.date(2027, 2, 10), "Bravo", 45),
    (datetime.date(2027, 2, 11), "Alfa", 81),
    (datetime.date(2027, 2, 12), "Charlie", 96),
    (datetime.date(2027, 2, 15), "Bravo", 63),
    (datetime.date(2027, 2, 16), "Alfa", 108),
    (datetime.date(2027, 2, 17), "Charlie", 72),
    (datetime.date(2027, 2, 18), "Bravo", 54),
    (datetime.date(2027, 2, 19), "Alfa", 89),
    (datetime.date(2027, 2, 22), "Charlie", 117),
    (datetime.date(2027, 2, 23), "Bravo", 66),
    (datetime.date(2027, 2, 24), "Alfa", 78),
    (datetime.date(2027, 2, 25), "Charlie", 51),
    (datetime.date(2027, 2, 26), "Bravo", 94),
]
D3_VRAAG = ("Tel alle minuten op. Het LAATSTE cijfer van dat totaal is "
            "cijfer 3.")

# ====================================================================
#  dossier 4 — de meldingen             (tekstfuncties)
# ====================================================================
D4_BLAD = "4 Meldingen"
D4_KOP = ["Melding", "Code", "Prioriteit"]
D4_PRIORITEIT = "HOOG"
D4_MELDINGEN = [
    ("Trilling aan de oostmuur", "NU-3F7-TANGO", "laag"),
    ("Deur niet vergrendeld", "NU-5K1-SIERRA", "midden"),
    ("Rooksensor afgegaan", "NU-8T2-ZULU", "HOOG"),
    ("Stroompiek op groep 3", "NU-2R9-VICTOR", "midden"),
    ("Camera 4 offline", "NU-6W4-ECHO", "laag"),
    ("Deurbel defect", "NU-9B6-ROMEO", "laag"),
    ("Water in de kelder", "NU-1M5-PAPA", "midden"),
    ("Hek open gevonden", "NU-7H3-LIMA", "laag"),
]
D4_VRAAG = (f"Neem de melding met prioriteit {D4_PRIORITEIT}. Haal uit haar "
            "code het MIDDELSTE blok (tussen de twee streepjes) en neem "
            "daarvan het EERSTE teken. Dat is cijfer 4.")

# ====================================================================
#  dossier 5 — de planning              (NETTO.WERKDAGEN)
# ====================================================================
D5_BLAD = "5 Planning"
D5_START = datetime.date(2027, 3, 1)
D5_EINDE = datetime.date(2027, 3, 11)
D5_VRAAG = ("Hoeveel WERKDAGEN liggen er tussen de startdatum en de "
            "einddatum, allebei meegeteld en zonder feestdagen? Dat aantal "
            "is cijfer 5.")

# ====================================================================
#  dossier 6 — de transporten           (draaitabel of SOM.ALS)
# ====================================================================
D6_BLAD = "6 Transporten"
D6_KOP = ["Rit", "Zone", "Kilo"]
# Met opzet zo gelegd dat tellen op het oog NIET lukt: zone 1 heeft de
# meeste ritten en wint niet, zone 3 heeft de zwaarste rit en wint niet.
# Het verschil tussen de eerste en de tweede is 55 kilo — genoeg om
# onbetwistbaar te zijn, te weinig om te gokken.
D6_RITTEN = [
    ("R-101", 3, 310), ("R-102", 1, 160), ("R-103", 6, 205),
    ("R-104", 2, 290), ("R-105", 1, 150), ("R-106", 3, 275),
    ("R-107", 6, 190), ("R-108", 5, 225), ("R-109", 1, 175),
    ("R-110", 4, 245), ("R-111", 6, 230), ("R-112", 2, 260),
    ("R-113", 3, 240), ("R-114", 1, 165), ("R-115", 5, 210),
    ("R-116", 6, 215), ("R-117", 4, 235), ("R-118", 1, 155),
    ("R-119", 3, 180), ("R-120", 2, 270), ("R-121", 6, 220),
    ("R-122", 5, 220), ("R-123", 1, 170), ("R-124", 4, 250),
]
D6_VRAAG = ("Welke zone heeft in het totaal de MEESTE kilo vervoerd? Het "
            "nummer van die zone is cijfer 6.")

# ====================================================================
#  het codeblad
# ====================================================================
# Op ELK dossierblad staat het antwoord op dezelfde plaats. Dat scheelt
# gezoek, en de controle kan er zo bij.
ANTWOORDCEL = "H2"
VRAAGCEL = "F2"
TIPCEL = "F4"
TITELCEL = "F1"

CODE_BLAD = "Code"
CODE_KOP = ["Dossier", "Waar het over gaat", "Jouw cijfer"]
CODE_RIJ_SAMEN = "De code"
AANTAL_CIJFERS = 6

# ====================================================================
#  de webpagina
# ====================================================================
PAGINA_TITEL = "Operatie Nachtuil"
PAGINA_MINUTEN = MINUTEN_ONTMANTELEN
PAGINA_POGINGEN = 3          # na hoeveel foute codes de klok extra straft
STRAF_SECONDEN = 30          # hoeveel tijd een foute code kost
