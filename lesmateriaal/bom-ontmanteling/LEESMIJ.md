# Operatie Nachtuil — kraak de code

**Eén lesuur: 40 minuten Excel, 10 minuten ontmantelen.** Zes dossiers
leveren elk één cijfer van een code van zes cijfers. Die code tik je in op
een webpagina met een aflopende klok. Fout ingetikt? Dan gaat het ding af,
met vuur en geluid, en kost het 30 seconden.

**De code is 713896.** Die staat ook in de lerarensleutel, en nergens
anders.

## Wat je uitdeelt

| Bestand | Voor wie | Wanneer |
|---|---|---|
| `bom-startbestand.xlsx` | leerlingen | de eerste 40 minuten |
| `bom-opdracht.docx` | leerlingen | idem |
| `bom.html` | **op de beamer** | de laatste 10 minuten |
| `bom-lerarensleutel.docx` | jou | — |

`bom.html` is één bestand zonder bibliotheken. Dubbelklikken volstaat; er is
geen internet voor nodig. De muziek wordt in de browser zelf gemaakt met de
Web Audio API — een lage drone en een tik die sneller gaat naarmate de klok
zakt, en bij de laatste minuut een schril laagje erbovenop.

## De zes dossiers

| Nr | Dossier | Functie | Cijfer |
|---|---|---|---|
| 1 | De warmtesensoren | `AANTAL.ALS` | 7 |
| 2 | De onderdelenlijst | `VERT.ZOEKEN` + `RECHTS` | 1 |
| 3 | Het logboek | `SOM` | 3 |
| 4 | De meldingen | `DEEL` + `VIND.ALLES` | 8 |
| 5 | De planning | `NETTO.WERKDAGEN` | 9 |
| 6 | De transporten | draaitabel of `SOM.ALS` | 6 |

Zes à zeven minuten per dossier. Eén functie per dossier, allemaal uit het
werk van dit trimester — er zit niets nieuws in. Dat is met opzet: wie moet
leren terwijl de klok loopt, leert niets.

Op elk blad komt het antwoord in **cel H2**. Op elk blad dezelfde cel, zodat
er onderweg niets zoekraakt.

## Elk dossier straft slordig lezen af

Dat is de hele kunst van zo'n code: één verkeerd afgelezen rij moet een
*ander* cijfer geven, anders merkt niemand het tot de boel ontploft.

- Dossier 1 heeft een meting van **39,9** vlak onder de grens van 40,0. Wie
  op het oog telt, rekent die mee en zit ernaast. Geen enkele meting ligt
  precies óp de grens, dus `>` en `>=` geven hetzelfde — daar gaat het niet
  om.
- Dossier 2 staat **niet** op alfabetische volgorde, en de rijen naast de
  Ontsteker eindigen op een ander cijfer.
- Dossier 4 heeft precies één melding met prioriteit HOOG, en die staat
  **niet** bovenaan.
- Dossier 5 bevat een weekend, dus gewoon aftrekken (11) geeft een ander
  antwoord dan `NETTO.WERKDAGEN` (9).
- Dossier 6 is de lastigste: de zone met de **meeste ritten** wint niet, en
  de zone met de **zwaarste rit** wint ook niet. Er moet echt opgeteld
  worden. Het verschil tussen de eerste en de tweede is 55 kilo — genoeg om
  onbetwistbaar te zijn, te weinig om te gokken.

`controleer.py` bewaakt elk van die vijf eigenschappen. Verander je een
getal in `gegevens.py` en breekt er een, dan zegt de controle het.

## De pagina

- Grote klok, zes invulvakjes, knop **Ontmantelen**.
- Foute code → witte flits, vuurbal, schokgolf, vonken en rook op een
  canvas, een lage knal, en het scherm schudt. Daarna mogen ze opnieuw, met
  30 seconden minder.
- Juiste code → de klok stopt en **de resterende tijd blijft staan**. Dat is
  meteen de score als je groepjes tegen elkaar laat spelen en een prijsje
  uitdeelt.
- Tijd op → ook boem.
- Rechtsonder: **Geluid** aan/uit en **Instellingen** (aantal minuten, en een
  andere code instellen als je de gegevens wijzigt). Die instellingen blijven
  op die ene computer bewaard.

Het geluid start pas na de eerste klik. Dat is een regel van de browser, geen
fout in de pagina — klik dus één keer op *Start de klok* voor de les begint
om te horen of de klas het hoort, en druk daarna op F5.

De code staat **niet** leesbaar in de pagina. Wie Ctrl+U doet, vindt alleen
een kengetal (556985625). Dat is geen echte beveiliging — het houdt de
nieuwsgierige tegen, meer niet. Wie de code echt wil kraken met zes cijfers
en tien minuten, heeft pech.

## De hints

In de sleutel staan er drie, in deze volgorde te geven:

1. na 30 minuten: **de zes cijfers tellen samen op tot 34** (kost hen niets
   en haalt de meeste fouten eruit);
2. na 40 minuten: het eerste cijfer is 7;
3. bij de laatste twee minuten: dossier 6 geeft 6.

Geef hint 1 aan de hele klas tegelijk. Per groepje is oneerlijk.

## Hoeveel tijd echt?

Op papier 40 + 10. In de praktijk zijn de eerste vijf minuten weg aan het
verhaal en het geroezemoes, dus reken op **45 minuten rekenen** als je een
trage groep hebt — of laat dossier 2 vallen en geef dat cijfer gratis. Dat
kan: de dossiers staan los van elkaar.

Laat de pagina tijdens het rekenen **dicht**. Staat de klok te lopen, dan
rekent niemand nog.

## Over het verhaal

Het is een oefening met een oefenattrappe van de school: een lampje en een
luidspreker, geen springstof. Dat staat ook zo in de opdracht en op het
startblad. Hou het daarbij — het is een escaperoom, geen nieuwsitem.

## Opnieuw bouwen

```bash
pip install openpyxl python-docx
python3 antwoorden.py          # de zes cijfers, de code en de hints
python3 maak-startbestand.py   # bom-startbestand.xlsx
python3 maak-pagina.py         # bom.html
python3 maak-documenten.py     # opdracht en sleutel
python3 controleer.py
```

De code wordt nergens als tekst bewaard: `antwoorden.py` rekent hem uit de
gegevens, en de pagina krijgt het kengetal uit diezelfde bron. Verander je
één meting, dan verandert de code mee en blijft alles kloppen — ook de
sleutel en de hints.

`controleer.py` kijkt na:

- dat elk dossier precies één antwoord heeft, en dat de vijf valkuilen
  hierboven overeind staan;
- dat het werkboek cel per cel gelijk is aan de gegevens, dat er nog geen
  enkele formule in staat en dat de antwoordcellen leeg zijn;
- dat de code **nergens** staat waar een leerling kan kijken: niet in het
  werkboek, niet in de opdracht, niet in de pagina;
- dat de sleutel hem wél geeft, met elke formule en elke hint;
- dat de pagina alleen aan Google Fonts hangt en verder nergens aan — anders
  doet ze het niet zonder internet;
- en, als `node` op de machine staat, dat de browser **hetzelfde kengetal**
  uitrekent als Python. Dat is de controle die ervoor zorgt dat de juiste
  code morgen echt opengaat.

Getest met **zeventien ingespoten fouten**: een meting precies op de grens,
geen enkele meting vlak onder de grens, twee meldingen met prioriteit HOOG,
die melding bovenaan gezet, een buurrij met hetzelfde eindcijfer, de
onderdelenlijst alfabetisch gesorteerd, een winnende zone die ook de meeste
ritten heeft, een periode zonder weekend, een logboek met te weinig
verschillende eindcijfers, een les die niet in een lesuur past, een klok die
anders staat dan de opdracht, de code leesbaar in de pagina, het kengetal uit
de pagina gehaald, een pagina die aan een CDN hangt, een ingevuld antwoord,
de code op het codeblad, en een gewijzigd getal in het werkboek. Alle
zeventien worden gevangen; vier ervan door een leesbare foutmelding uit
`antwoorden.py` zelf.
