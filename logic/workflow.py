from logic.calculations import calculate_altersklasse, get_top5_praemien, get_list_versicherungen
from logic.household import personendaten_aktualisieren, person_loeschen, ersatzperson_erfassen
from user_interface.input import (abfrage_name, abfrage_alter, choose_franchise, choose_versicherung, 
                                  aenderung_abfragen, aktion_abfragen, personen_auswaehlen,
                                  personendaten_abfragen, loeschen_bestaetigen)
from user_interface.output import format_top5_praemien, zeige_zusammenfassung, haushalt_anzeigen


def versicherung_waehlen(praemien, plz, alter):
    """Story 3-5: Zeigt die Top 5 an, lässt Franchise und Versicherung wählen
    und gibt Franchise, Versicherung und Monatsprämie zurück."""
    altersklasse = calculate_altersklasse(alter)
    top5 = get_top5_praemien(praemien, plz, altersklasse)
    format_top5_praemien(top5)

    franchise = choose_franchise(top5)
    versicherungen = get_list_versicherungen(top5, franchise)
    versicherung = choose_versicherung(versicherungen)
    praemie = top5[franchise][versicherungen.index(versicherung)][1]

    return franchise, versicherung, praemie


def personen_erfassen(praemien, plz, haushalt):
    """Story 2-7: Erfasst so lange Personen, bis der Benutzer n eingibt."""
    add_people = "y"
    while add_people == "y":

        #Story 2
        abfrage_name(haushalt["namen"])
        abfrage_alter(haushalt["alter"])

        #Story 3, 4, 5
        franchise, versicherung, praemie = versicherung_waehlen(praemien, plz, haushalt["alter"][-1])
        haushalt["franchisen"].append(franchise)
        haushalt["versicherungen"].append(versicherung)
        haushalt["praemien"].append(praemie)

        #Story 6
        zeige_zusammenfassung(
            haushalt["namen"][-1],
            haushalt["alter"][-1],
            haushalt["franchisen"][-1],
            haushalt["versicherungen"][-1],
            haushalt["praemien"][-1]
        )

        #Story 7
        add_people = input("Wollen Sie mehr Personen hinzufügen? y/n ")
        while add_people != "y" and add_people != "n":
            print("Fehler: Bitte y oder n eingeben.")
            add_people = input("Wollen Sie mehr Personen hinzufügen? y/n ")


def person_aendern(praemien, plz, haushalt):
    """Story 9: Name, Alter und Versicherung einer Person neu erfassen."""
    person_index = personen_auswaehlen(haushalt["namen"])
    neuer_name, neues_alter = personendaten_abfragen(haushalt["namen"], person_index,
                                                     abfrage_name, abfrage_alter)
    neue_franchise, neue_versicherung, neue_praemie = versicherung_waehlen(praemien, plz, neues_alter)

    personendaten_aktualisieren(
        person_index, haushalt,
        neuer_name, neues_alter, neue_franchise, neue_versicherung, neue_praemie)


def person_entfernen(praemien, plz, haushalt):
    """Story 10: Person nach Bestätigung löschen.
    Ist der Haushalt danach leer, wird eine neue Person erfasst."""
    person_index = personen_auswaehlen(haushalt["namen"])
    name = haushalt["namen"][person_index]
    bestaetigung = loeschen_bestaetigen(name)

    if bestaetigung == "y":
        person_loeschen(person_index, haushalt)
        if len(haushalt["namen"]) == 0:
            ersatzperson_erfassen(
                praemien, plz, haushalt,
                abfrage_name, abfrage_alter, calculate_altersklasse,
                get_top5_praemien, format_top5_praemien, choose_franchise,
                get_list_versicherungen, choose_versicherung)


def haushalt_bearbeiten(praemien, plz, haushalt):
    """Story 9-11: Fragt so lange nach Änderungen, bis der Benutzer n eingibt,
    und zeigt nach jeder Änderung die aktualisierte Haushaltsübersicht."""
    while aenderung_abfragen() == "y":
        print("1. Angaben ändern")
        print("2. Angaben löschen")
        auswahl = aktion_abfragen()

        if auswahl == "1":
            person_aendern(praemien, plz, haushalt)
            haushalt_anzeigen(plz, haushalt)

        elif auswahl == "2":
            person_entfernen(praemien, plz, haushalt)
            haushalt_anzeigen(plz, haushalt)