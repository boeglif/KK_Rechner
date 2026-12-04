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

def calculate_altersklasse(alter_person):
    """ Rechnet das Alter in eine Altersklasse um """
    if 18 < alter_person <= 25:
        altersklasse = "19-25"
    elif alter_person > 25:
        altersklasse = "26-120"
    return altersklasse

def get_top5_praemien(praemien, plz, altersklasse):
    """ Holt die günstigsten 5 Prämien """
    top5_praemien = {}
    for franchise in [300, 2500]:
        key = (plz, altersklasse, franchise)
        angebote = praemien.get(key, [])
        top5_praemien[franchise] = angebote[:5]
    return top5_praemien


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

def get_list_versicherungen(top5, chosen_franchise):
    """ Erstellt eine Liste der top5 Versicherungen der gewählten Franchise """
    versicherungen = []
    for versicherung, praemie in top5[chosen_franchise]:
        versicherungen.append(versicherung)
    return versicherungen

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