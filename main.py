import sys
from logic.data_import import lade_praemien
from logic.calculations import calculate_altersklasse, get_top5_praemien, get_list_versicherungen
from logic.person import ersatzperson_erfassen
from logic.household import personendaten_aktualisieren, person_loeschen
from logic.receipt import quittung_erstellen, quittung_speichern
from user_interface.input import abfrage_plz, abfrage_name, abfrage_alter, choose_franchise, choose_versicherung, aenderung_abfragen, aktion_abfragen, personen_auswaehlen, personendaten_abfragen, loeschen_bestaetigen
from user_interface.output import format_top5_praemien, zeige_zusammenfassung, haushalt_anzeigen

#Alle Prämien laden
praemien = lade_praemien("data/praemien_2027.csv")
if praemien is None:
     print("Das Programm wird jetzt beendet.")
     sys.exit()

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

#Story 9, 10, 11
while aenderung_abfragen() == "y":
    print("1. Angaben ändern")
    print("2. Angaben löschen")
    auswahl = aktion_abfragen()
    
    if auswahl == "1":
        person_index = personen_auswaehlen(namen_personen)
        neuer_name, neues_alter = personendaten_abfragen(namen_personen, person_index,abfrage_name, 
                                                         abfrage_alter)
        altersklasse = calculate_altersklasse(neues_alter)
        top5 = get_top5_praemien(praemien, plz, altersklasse)
        format_top5_praemien(top5)
        neue_franchise = choose_franchise(top5)
        
        
        versicherungen = get_list_versicherungen(top5, neue_franchise)
        neue_versicherung = choose_versicherung(versicherungen)
        versicherungs_index = versicherungen.index(neue_versicherung)
        neue_praemie = top5[neue_franchise][versicherungs_index][1]
        
        personendaten_aktualisieren(
            person_index,
            namen_personen, alter_personen, franchisen_personen,
            versicherungen_personen, praemien_personen,
            neuer_name, neues_alter, neue_franchise, neue_versicherung, neue_praemie)
        
        haushalt_anzeigen(
        plz,
        namen_personen, alter_personen,
        franchisen_personen,
        versicherungen_personen,
        praemien_personen)
        
    elif auswahl == "2":
        person_index = personen_auswaehlen(namen_personen)
        name = namen_personen[person_index]
        bestaetigung = loeschen_bestaetigen(name)
        
        if bestaetigung == "y":
            person_loeschen(
                person_index, namen_personen, alter_personen,
                franchisen_personen, versicherungen_personen, praemien_personen)
            if len(namen_personen) == 0:
                    ersatzperson_erfassen(
                    praemien, plz, namen_personen, alter_personen,
                    franchisen_personen, versicherungen_personen, praemien_personen,
                    abfrage_name, abfrage_alter, calculate_altersklasse,
                    get_top5_praemien, format_top5_praemien, choose_franchise,
                    get_list_versicherungen, choose_versicherung )
            
            
            
            haushalt_anzeigen(
                    plz,
                    namen_personen, alter_personen,
                    franchisen_personen,
                    versicherungen_personen,
                    praemien_personen)

#Story 12
quittung = quittung_erstellen(
    plz, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen)
print(quittung)
quittung_speichern(quittung)
            