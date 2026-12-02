def aenderung_abfragen():
    """Fragt,ob Benutzer etwas ändern möchte"""
    while True:
        antwort = input("Wollen Sie etwas ändern? y/n: ").strip().lower()
        
        if antwort in ("y", "n"):
            return antwort
        
        print("Fehler: Bitte y oder n eingeben.")
        
def aktion_abfragen():
    """Fragt, welche Aktion der Benutzer gewählt hat."""
    while True:
        auswahl = input("Bitte 1 oder 2 eingeben: ").strip()

        if auswahl in ("1", "2"):
            return auswahl

        print("Fehler: Bitte 1 oder 2 eingeben.")


def personen_auswaehlen(namen_personen):
    """Zeigt die Personen nummeriert an und gibt den gewünschten Listenindex zurück"""
    print("Welche Person möchten Sie auswählen?")

    for i in range(len(namen_personen)):
        print(f"{i + 1}. {namen_personen[i]}")

    while True:
        nummer = input("Nummer der Person: ").strip()
        
        if nummer.isdecimal():
            person_nummer = int(nummer)
            
            if 1 <= person_nummer <= len(namen_personen):
                return person_nummer -1
        print("Fehler: Bitte eine Nummer aus der Liste eingeben")


def personendaten_abfragen(namen_personen, person_index, abfrage_name, abfrage_alter):
    """Fragt den neuen Namen und das neue Alter der ausgewählten Person ab."""
    andere_namen = namen_personen.copy()
    del andere_namen[person_index]

    neuer_name = abfrage_name(andere_namen)[-1]
    neues_alter = abfrage_alter([])[-1]

    return neuer_name, neues_alter
        
def personendaten_aktualisieren(person_index,namen_personen, alter_personen, franchisen_personen,
    versicherungen_personen, praemien_personen,
    neuer_name, neues_alter, neue_franchise, neue_versicherung, neue_praemie):
    
    """Ersetzt die Angaben der ausgewählten Person in den Listen."""
    namen_personen[person_index] = neuer_name
    alter_personen[person_index] = neues_alter
    franchisen_personen[person_index] = neue_franchise
    versicherungen_personen[person_index] = neue_versicherung
    praemien_personen[person_index] = neue_praemie       
    
def loeschen_bestaetigen(name):
    """Fragt, ob die ausgewählte Person gelöscht werden soll."""
    antwort = input(f"Möchten Sie {name} wirklich löschen? y/n: ").strip().lower()

    while antwort != "y" and antwort != "n":
        antwort = input("Bitte y oder n eingeben: ").strip().lower()

    return antwort    

def person_loeschen(
    person_index, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen):
    """Entfernt die ausgewählte Person aus allen fünf Listen."""
    del namen_personen[person_index]
    del alter_personen[person_index]
    del franchisen_personen[person_index]
    del versicherungen_personen[person_index]
    del praemien_personen[person_index]

def person_loeschen(
    person_index, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen):
    """Entfernt die ausgewählte Person aus allen fünf Listen."""
    del namen_personen[person_index]
    del alter_personen[person_index]
    del franchisen_personen[person_index]
    del versicherungen_personen[person_index]
    del praemien_personen[person_index]     
    
def ersatzperson_erfassen(
    praemien, plz, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen,
    abfrage_name, abfrage_alter, calculate_altersklasse,
    get_top5_praemien, format_top5_praemien, choose_franchise,
    get_list_versicherungen, choose_versicherung):
    """Erfasst eine neue Person, wenn der Haushalt leer ist."""
    print("Der Haushalt ist leer. Bitte erfassen Sie eine neue Person.")

    name = abfrage_name([])[-1]
    alter = abfrage_alter([])[-1]

    altersklasse = calculate_altersklasse(alter)
    top5 = get_top5_praemien(praemien, plz, altersklasse)
    format_top5_praemien(top5)

    franchise = choose_franchise(top5)
    versicherungen = get_list_versicherungen(top5, franchise)
    versicherung = choose_versicherung(versicherungen)
    versicherungs_index = versicherungen.index(versicherung)
    praemie = top5[franchise][versicherungs_index][1]

    namen_personen.append(name)
    alter_personen.append(alter)
    franchisen_personen.append(franchise)
    versicherungen_personen.append(versicherung)
    praemien_personen.append(praemie)