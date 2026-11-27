# Presentatie — jouw Excelonderwerp in het bedrijfsleven

**Eén A4, 20 punten, 1 à 2 lesuren voorbereiden, 5 minuten presenteren.**
Elk groepje van twee krijgt één functie of techniek van dit trimester en
toont drie toepassingen: twee uit het bedrijfsleven en één uit de eigen
lessen, met het eigen bestand op het scherm.

## Wat je uitdeelt

Eén bestand: `presentatie-opdracht.docx`. Eén bladzijde, met de opdracht,
het logboekje, de lijst met onderwerpen en de beoordelingsmatrix erop. Er
is geen aparte sleutel — er valt niets na te rekenen.

## Hoe het in elkaar zit

| Deel | Waarom |
|---|---|
| Drie toepassingen | Twee uit het bedrijfsleven, één uit hun eigen les. Die derde is het punt van de opdracht: ze moeten hun eigen werk kunnen tonen en uitleggen. |
| Het logboekje | Vier regels: welke les, welk bestand, wat deden ze ermee. Ze vullen dat in **tijdens** de lessen, niet achteraf. Zonder logboek is de derde toepassing een praatje. |
| Tien onderwerpen | Eén per groepje, allemaal uit dit trimester. Bij tien groepjes loopt de klas samen het hele trimester nog eens af. |
| De matrix | Vijf criteria, 20 punten, met per criterium ook **wat punten kost**. Dat laatste scheelt discussie achteraf. |

14 van de 20 punten staan op de inhoud, 6 op de vorm (presenteren, tijd en
afspraken). `controleer.py` eist dat die verhouding zo blijft.

## Dingen die je zelf nog moet doen

- **De onderwerpen verdelen.** De lijst staat op het blad; wie welk
  onderwerp krijgt, beslis jij. Trekken uit een hoed werkt, maar geef het
  moeilijkste (samenvoegen, TEKST) aan een groepje dat het aankan.
- **Het logboek aankondigen vóór de lessen beginnen.** Anders vullen ze het
  de avond voor de presentatie in uit het hoofd, en dan is het waardeloos.

## Opnieuw bouwen

```bash
pip install python-docx
python3 maak-document.py
python3 controleer.py
```

`controleer.py` kijkt na dat de matrix optelt tot 20, dat geen enkel
criterium vaag is, dat de drie toepassingen er nog zijn (waaronder die over
hun eigen werk), dat alles uit `gegevens.py` ook echt op het blad staat, dat
de tabellen hun kolombreedtes vasthouden — en, met LibreOffice erbij, dat
het **op één bladzijde past**. Dat laatste is de enige controle die er echt
toe doet: een A4 wordt vanzelf twee A4's.

Getest met acht ingespoten fouten: punten die niet optellen, te veel punten
op de vorm, een criterium als "Goed gedaan", een matrix van acht rijen, een
derde toepassing zonder eigen werk, te weinig onderwerpen, een blad dat
overloopt naar een tweede bladzijde, en tabellen die hun kolommen weer zelf
mogen herverdelen. Alle acht worden gevangen.
