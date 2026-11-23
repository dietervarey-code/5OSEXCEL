# PowerPoint en Excel — bouw je eigen quizshow

**3 lesuren, vijf stappen, 100 punten (+8 bonus).** Ze bouwen een
quizshow van 16 dia's waarin je alleen met de knoppen door kan, en een
scorebord in Excel dat de punten telt en de rangorde geeft.

Dit is de leukste bundel van de reeks en tegelijk de stiekemste: **de zes
quizvragen gaan over de leerstof van dit trimester.** Wie de quiz bouwt,
leest elke vraag en elk antwoord drie keer — bij het bedraden, bij het
testen, en als zijn buur hem speelt. Het is de enige herhalingsoefening die
ze uit zichzelf twee keer doen.

## Wat je uitdeelt

| Bestand | Voor wie | Wanneer |
|---|---|---|
| `quiz-startbestand.pptx` | leerlingen | stap 1, 2, 3 en 5 |
| `quiz-scorebord.xlsx` | leerlingen | stap 4 |
| `quiz-opdracht.docx` | leerlingen | de hele reeks |
| `quiz-theorie.docx` | leerlingen — **12 fiches** | de hele reeks |
| `quiz-lerarensleutel.docx` | jou | — |

`excel-functiebladen.docx` uit `excel-basis` hebben ze erbij nodig voor
`VERT.ZOEKEN` en `AANTAL.ALS`; die worden hier niet herhaald.

## Vier van de vijf soorten? Nee — twee programma's

| Stap | Wat ze doen | Waar | Min | Pt |
|---|---|---|---|---|
| 1 | De motor: vraag 2 bedraden | PowerPoint | 25 | 20 |
| 2 | De muisklik uitzetten | PowerPoint | 15 | 15 |
| 3 | De rest van de quiz, en de ene fout-dia | PowerPoint | 35 | 25 |
| 4 | Het scorebord: vijf formules | Excel | 40 | 25 |
| 5 | Elkaars quiz stukspelen en afleveren | beide | 35 | 15 |

60 punten PowerPoint, 25 Excel, 15 op het testen.

## Wat ze NIET moeten maken

De 16 dia's staan er, met hun titel. De knoppen staan er, op elke vraagdia
op dezelfde plaats. De vragen, de antwoorden, de acht spelers en hun
gegeven letters staan er. **Wat zij maken zijn de 22 koppelingen en vijf
formules.** Alles wat tijd kost zonder iets te leren, is weggenomen.

Vraag 1 staat volledig bedraad in het startbestand, als voorbeeld. In de
**notities** van elke andere dia staat wat er nog moet gebeuren — notities
zie je tijdens de voorstelling niet.

## De drie dingen waar het om draait

1. **Laatst bekeken dia.** Dat is het enige echte idee van de bundel. Omdat
   die knop niet weet waar hij naartoe gaat, volstaat **één** fout-dia voor
   alle zes de vragen. Zet er een vast dianummer in, en iedereen komt bij
   vraag 1 terecht — wat bij het testen van vraag 1 werkt, dus het valt niet
   op.
2. **De muisklik uit** (Overgangen → Bij muisklik uit → Toepassen op alles).
   Zonder dat vinkje is elke quiz in twee klikken uitgespeeld zonder één
   vraag te beantwoorden. Dertig seconden werk, en het verschil tussen een
   quiz en een diavoorstelling.
3. **Dupliceren neemt de koppelingen mee.** Ctrl+D op een vraagdia geeft je
   een kopie met de knoppen van de vórige vraag. Dit is de fout die
   iedereen maakt, en je ziet hem alleen door te spelen.

## Dat de dia's een titel hebben, is geen opmaak

Het venster *Plaats in dit document* noemt elke dia bij haar titel. Zonder
titel staat er alleen "Dia 7" en kunnen ze de juiste dia niet aanklikken.
Daarom heet elke dia iets: `Vraag 4`, `Juist — vraag 4`, `Helaas`,
`Uitgespeeld`. `controleer.py` eist een titel op elke dia én dat er geen
twee hetzelfde heten.

## Het scorebord

Vijf formules, elk één keer getypt en dan doorgesleept — samen 84 cellen.

| Cel | Wat | Nieuw? |
|---|---|---|
| `B2`, `B3` | `VERT.ZOEKEN` haalt de juiste letter en de punten uit het blad Vragen | herhaling |
| `H5` | `=ALS(B5=B$2;B$3;0)` — de punten van één speler op één vraag | **het dollarteken** |
| `N5` | `SOM` | herhaling |
| `O5` | `=AANTAL.ALS(H5:M5;">0")` | herhaling |
| `P5` | `=RANG.GELIJK(N5;$N$5:$N$12)` | **nieuw** |
| bonus | `INDEX` + `VERGELIJKEN` geven de winnaar op naam | **nieuw** |

De echte les zit in `H5`: de kolom moet meeschuiven (B → C → D, want vraag
1, 2, 3) en de rij moet vast blijven (rij 2 is altijd de juiste letter). Dus
`B$2`. Zetten ze `$B$2`, dan geeft elke vraag de punten van vraag 1; zetten
ze `B2`, dan schuift de juiste letter mee naar beneden. **Allebei zonder
foutmelding.** Daarom staat in de opdracht: kijk of de láátste rij ook klopt,
niet alleen de eerste.

## De controlegetallen

| Waar | Moet geven |
|---|---|
| alle acht de spelers samen | 355 punten |
| de winnaar | Lotte, met 65 — en ze staat op rij 7, niet bovenaan |
| gelijke stand | Milan en Noor, allebei 45, allebei plaats 4 |
| plaats 5 | bestaat niet, en dat is juist |
| vraag 4 | had iedereen juist (8/8) |
| vraag 6 | had alleen Lotte juist (1/8) |

Twee dingen zitten er met opzet in. **Aantal juist is niet hetzelfde als
punten**: Amber en Lotte hebben allebei vijf vragen juist, maar Lotte pakte
de vraag van 20 en wint. En **RANG slaat een plaats over** bij een gelijke
stand. Dat laatste wordt elk jaar als een fout gemeld; het staat nu als
vraag op het blad Uitslag, zodat ze het zelf moeten zien.

## Hoeveel lesuren echt?

Op papier **3**. Met een groep die PowerPoint alleen als diavoorstelling
kent, reken je er vier.

Stap 1 duurt langer dan de 25 minuten die er staan, niet door de
koppelingen maar doordat ze eerst willen spelen. Laat dat gebeuren — dat is
de motivatie van de hele les.

Stap 4 is het uur dat je kan laten vallen als het krap wordt: de
PowerPointkant staat op zichzelf en het scorebord kan ook een week later.
Stap 2 laat je niet vallen, want dat is één vinkje.

## Nakijken: twee minuten per leerling

Een koppeling naar de verkeerde dia is in de bewerkweergave onzichtbaar.
Spelen is de enige manier, maar het hoeft niet lang te duren:

1. **Alles juist spelen.** In zes klikken bij de einddia, en elke vraag één
   keer gezien. Een vraag dubbel of overgeslagen betekent een verkeerde
   knop *Volgende vraag*.
2. **Alles fout spelen.** Zes keer op de fout-dia, en telkens terug naar
   dezelfde vraag. Kom je ergens anders uit, dan staat er op de fout-dia
   een vast dianummer in plaats van *Laatst bekeken dia*.
3. **Vijf keer naast een knop klikken.** Er mag niets gebeuren.

Voor het scorebord: kijk naar de **laatste** rij, niet de eerste. En
Ctrl+` (Formules weergeven) laat in één oogopslag zien welke cellen met de
hand ingetypt zijn.

## Over de gegevens

De acht spelers zijn verzonnen; zet er gerust echte klasnamen in, dan is
het scorebord meteen een pak leuker. De vragen gaan over VERT.ZOEKEN,
etiketten samenvoegen, opmaak versus inhoud, draaitabellen, tabstops en
slicers — één vraag per bundel van dit trimester.

## Opnieuw bouwen

```bash
pip install openpyxl python-docx python-pptx
python3 antwoorden.py          # de vragen, de koppelingskaart en het scorebord
python3 oefeningen.py          # de puntentelling
python3 fiches.py              # de inhoud van het theorieboekje
python3 maak-startbestand.py   # quiz-scorebord.xlsx
python3 maak-presentatie.py    # quiz-startbestand.pptx
python3 maak-documenten.py     # de drie documenten
python3 controleer.py
```

`controleer.py` opent het pptx-bestand echt en kijkt twee dingen na die
even belangrijk zijn:

- **staat erin wat erin moet** — de zes koppelingen van het voorbeeld, een
  titel op elke dia (en geen twee dezelfde), knoppen die op elke vraagdia op
  dezelfde plaats staan, notities die zeggen wat er nog moet gebeuren;
- **staat erin wat er NIET in mag** — de 22 koppelingen die hun werk zijn,
  en de uitgezette muisklik. Doe ik per ongeluk hun werk in het
  startbestand, dan is de bundel leeg en zegt de controle dat.

Verder: dat elke dia vanaf de titeldia bereikbaar is (een rondgang door de
koppelingskaart), dat de knop *Volgende vraag* naar de **vraagdia** van de
volgende vraag gaat en niet naar de juist-dia ervan, dat er precies één
knop met *Laatst bekeken dia* is, dat de fout-dia het juiste antwoord niet
verklapt, dat er in het Excelbestand nog geen enkele formule staat, dat de
formules in de fiches dezelfde zijn als die in de sleutel, dat de opdracht
de uitslag niet verklapt (de naam en de score van de winnaar staan er niet
in), en dat elke tabel waar de opdracht naar verwijst ook echt bestaat.

De quiz zelf wordt ook op de les nagekeken: elke letter is ergens het juiste
antwoord (wie overal A klikt, mag niet ver komen), niet elke vraag is
evenveel waard, en het juiste antwoord mag niet veel langer zijn dan de
andere twee — die laatste controle ving vraag 1 van mijn eigen eerste
versie.

Getest met **drieëntwintig ingespoten fouten**: een koppeling die al gelegd
was, een koppeling van het voorbeeld die weg was, de muisklik die al
uitstond, een verschoven knop, een dia zonder titel, een fout-dia die het
antwoord verklapte, een ingevulde formule, een ingevuld antwoord, de knop
*Volgende vraag* naar de juist-dia ernaast, een foute knop met een eigen
dia, een fout-dia met een vast dianummer, vragen die allemaal evenveel
waard waren, overal dezelfde juiste letter, een te lang juist antwoord, een
vraag zonder vraagteken, een scorebord zonder gelijke stand, punten die niet
op 100 kwamen, minuten die niet klopten, een voorschrift "gewoon doen", de
winnaar die in de opdracht stond, een fiche met een formule die nergens
voorkomt, een verdwenen invultabel en een verwijzing naar een werkblad dat
niet bestaat. Alle drieëntwintig worden gevangen; drie ervan door een
leesbare foutmelding uit `antwoorden.py` zelf in plaats van door de checker.
