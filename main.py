from data.data_import import lade_praemien
from functions import calculate_altersklasse, get_top5_praemien, choose_franchise, get_list_versicherungen, choose_versicherung, abfrage_plz, abfrage_name, abfrage_alter
from formats import format_top5_praemien, zeige_zusammenfassung
from haushalt import haushalt_anzeigen
from personenauswahl import personen_auswaehlen, angabe_auswaehlen
#Alle Prämien laden
praemien = lade_praemien("data/praemien_2027.csv")

#Schlaufe Person hinzufügen
add_people = "y"

#Story 1
plz = abfrage_plz(praemien)

#Leere Listen vergeben
namen_personen = []
alter_personen = []
versicherungen_personen = []
franchisen_personen = []
praemien_personen = []



#Schleife add_people START
while add_people == "y":

    #Story 2
    namen_personen = abfrage_name(namen_personen)
    alter_personen = abfrage_alter(alter_personen)

    #Story 3 & 4 
    altersklasse = calculate_altersklasse(alter_personen[-1])
    top5 = get_top5_praemien(praemien, plz, altersklasse)
    
    
    format_top5_praemien(top5)

    #Story 5

    #Frachise wählen
    chosen_franchise = choose_franchise(top5)
    franchisen_personen.append(chosen_franchise)

    #Versicherung wählen
    versicherungen = get_list_versicherungen(top5, chosen_franchise)
    versicherungen_personen.append(choose_versicherung(versicherungen))
    praemien_personen.append(top5[chosen_franchise][versicherungen.index(versicherungen_personen[-1])][1])

    #Zusammenfassung pro Person
    zeige_zusammenfassung(
        namen_personen[-1],
        alter_personen[-1],
        franchisen_personen[-1],
        versicherungen_personen[-1],
        praemien_personen[-1]
    )

#Schleife add_people ENDE
    add_people = input("Wollen Sie mehr Personen hinzufügen? y/n ")
    while add_people != "y" and add_people != "n":
        print("Fehler: Bitte y oder n eingeben.")
        add_people = input("Wollen Sie mehr Personen hinzufügen? y/n ")

#Story 8
haushalt_anzeigen(
    plz,
    namen_personen,
    alter_personen,
    franchisen_personen,
    versicherungen_personen,
    praemien_personen)

#Story 9
aendern = input("Wollen Sie etwas ändern? y/n: ").strip().lower()

while aendern != "y" and aendern != "n":
    print ("Fehler: Bitte y oder n eingeben.")
    aendern = input("Möchten Sie etwas ändern? y/n: ").strip().lower()

if aendern == "y":
    print("1. Angaben ändern")
    print("2. Angaben löschen")
    auswahl = input( "Bitte 1 oder 2 eingeben: ").strip()
    
    while auswahl != "1" and auswahl != "2":
        print("Fehler: Bitte 1 oder 2 eingeben")
        auswahl = input( "Bitte 1 oder 2 eingeben: ").strip()
    
    person_index = personen_auswaehlen(namen_personen)
    if auswahl == "1":
        feld = angabe_auswaehlen(namen_personen[person_index])