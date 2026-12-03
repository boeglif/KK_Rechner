def abfrage_plz(praemien):
    """ Fragt die plz ab. """
    while True:
            plz = input("Wie lautet Ihre Postleitzahl? ")
            if len(plz) != 4 or not plz.isdigit():
                print("Fehler: Die Postleitzahl muss aus genau 4 Zahlen bestehen.")
            elif (int(plz), "19-25", 300) not in praemien:
                print("Fehler: Ungültige Postleitzahl.")
            else:
                break
    print("Postleitzahl:", plz)
    return int(plz)


def abfrage_name(namen_personen):
    """ Fragt den Namen einer Person ab und gibt eine Liste zurück."""
    while True:
        name = input("Wie ist der Name der Person? ").strip().title()
        if name == "":
            print("Fehler: Bitte geben Sie einen Namen ein.")
        elif name in namen_personen:
            print("Fehler: Dieser Name wurde bereits vergeben.")
        else:
            namen_personen.append(name)
            break
    print("Name:", namen_personen[-1])
    return namen_personen


def abfrage_alter(alter_personen):
    """ Fragt das Alter einer Person ab und gibt eine Liste zurück. """
    while True:
        alter = input("Wie alt ist die Person? ")
        if not alter.isdigit():
            print("Fehler: Bitte geben Sie eine ganze Zahl ein.")
        elif int(alter) < 19 or int(alter) > 120:
            print("Fehler: Das Alter muss zwischen 19 und 120 Jahre liegen.")
        else:
            alter_personen.append(int(alter))
            break
    print("Alter:", alter_personen)
    return alter_personen


def choose_franchise(top5):
    """ Fragt die Franchise ab und erstellt chosen_franchise """
    while True:
        try:
            chosen_franchise = int(input("Welche Franchise möchten Sie? 300/2500: "))
        except ValueError:
            print("Ungültige Eingabe: Bitte 300 oder 2500 eingeben.")
            continue
        if chosen_franchise in top5:
            break
        else:
            print("Ungültige Franchise: Bitte 300 oder 2500 eingeben.")
    print(f"Sie haben erfolgreich die Franchise {chosen_franchise} ausgewählt.")
    return chosen_franchise


def choose_versicherung(versicherungen):
    """ Fragt die Versicherung ab """
    versicherungen_klein = []
    for versicherung in versicherungen:
        versicherungen_klein.append(versicherung.lower())

    chosen_versicherung = input("Welche der 5 Versicherungen möchten Sie? ").strip().lower()
    while chosen_versicherung not in versicherungen_klein:
        print("Ungültige Versicherung. Bitte geben Sie eine der 5 günstigsten Versicherungen an. ")
        chosen_versicherung = input("Welche der 5 Versicherungen möchten Sie? ").strip().lower()

    position = versicherungen_klein.index(chosen_versicherung)
    chosen_versicherung = versicherungen[position]
    
    print(f"Sie haben erfolgreich {chosen_versicherung} ausgewählt.")
    return chosen_versicherung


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


def loeschen_bestaetigen(name):
    """Fragt, ob die ausgewählte Person gelöscht werden soll."""
    antwort = input(f"Möchten Sie {name} wirklich löschen? y/n: ").strip().lower()

    while antwort != "y" and antwort != "n":
        antwort = input("Bitte y oder n eingeben: ").strip().lower()

    return antwort