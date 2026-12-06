def ask_zip_code(premium_data):
    """ Fragt die plz ab. """
    while True:
            zip_code = input("Wie lautet Ihre Postleitzahl?\n> ").strip()
            if len(zip_code) != 4 or not zip_code.isdecimal():
                print("Fehler: Die Postleitzahl muss aus genau 4 Zahlen bestehen.")
            elif (int(zip_code), "19-25", 300) not in premium_data:
                print("Fehler: Ungültige Postleitzahl.")
            else:
                break
    print("Postleitzahl:", zip_code)
    print()
    return int(zip_code)


def ask_name(names):
    """ Fragt den Namen einer Person ab und gibt eine Liste zurück."""
    while True:
        name = input("Wie ist der Name der Person?\n> ").strip().title()
        if name == "" or name.isdigit():
            print("Fehler: Bitte geben Sie einen Namen ein.")
        elif name in names:
            print("Fehler: Dieser Name wurde bereits vergeben.")
        else:
            names.append(name)
            break
    print("Name:", names[-1])
    print()
    return names


def ask_age(ages):
    """ Fragt das Alter einer Person ab und gibt eine Liste zurück. """
    while True:
        age = input("Wie alt ist die Person?\n> ").strip()
        if not age.isdecimal():
            print("Fehler: Bitte geben Sie eine ganze Zahl ein.")
        elif int(age) < 19 or int(age) > 120:
            print("Fehler: Das Alter muss zwischen 19 und 120 Jahren liegen.")
        else:
            ages.append(int(age))
            break
    print("Alter:", ages[-1])
    print()
    return ages


def choose_deductible(top5):
    """ Fragt die Franchise ab und erstellt chosen_deductible """
    while True:
        try:
            chosen_deductible = int(input("Welche Franchise möchten Sie? (300/2500)\n> "))
        except ValueError:
            print("Fehler: Bitte 300 oder 2500 eingeben.")
            continue
        if chosen_deductible in top5:
            break
        else:
            print("Fehler: Bitte 300 oder 2500 eingeben.")
    print(f"Sie haben erfolgreich die Franchise {chosen_deductible} ausgewählt.")
    print()
    return chosen_deductible


def choose_insurer(insurers):
    """ Fragt die Versicherung ab """
    insurers_lowercase = []
    for insurer in insurers:
        insurers_lowercase.append(insurer.lower())

    chosen_insurer = input("Welche der 5 Versicherungen möchten Sie?\n> ").strip().lower()
    while chosen_insurer not in insurers_lowercase:
        print("Ungültige Versicherung. Bitte geben Sie eine der 5 günstigsten Versicherungen an. ")
        chosen_insurer = input("Welche der 5 Versicherungen möchten Sie?\n> ").strip().lower()

    position = insurers_lowercase.index(chosen_insurer)
    chosen_insurer = insurers[position]
    
    print(f"Sie haben erfolgreich {chosen_insurer} ausgewählt.")
    print()
    return chosen_insurer


def ask_for_changes():
    """Fragt,ob Benutzer etwas ändern möchte"""
    while True:
        answer = input("Wollen Sie etwas ändern? (y/n)\n> ").strip().lower()
        
        if answer in ("y", "n"):
            return answer
        
        print("Fehler: Bitte y oder n eingeben.")


def ask_action():
    """Fragt, welche Aktion der Benutzer gewählt hat."""
    while True:
        choice = input("Bitte 1 oder 2 eingeben:\n> ").strip()

        if choice in ("1", "2"):
            return choice

        print("Fehler: Bitte 1 oder 2 eingeben.")


def select_person(names):
    """Zeigt die Personen nummeriert an und gibt den gewünschten Listenindex zurück"""
    print("Welche Person möchten Sie auswählen?")

    for i in range(len(names)):
        print(f"{i + 1}. {names[i]}")

    while True:
        number_input = input("Nummer der Person:\n> ").strip()
        
        if number_input.isdecimal():
            person_number = int(number_input)
            
            if 1 <= person_number <= len(names):
                return person_number -1
        print("Fehler: Bitte eine Nummer aus der Liste eingeben")


def ask_person_data(names, person_index, ask_name, ask_age):
    """Fragt den neuen Namen und das neue Alter der ausgewählten Person ab."""
    other_names = names.copy()
    del other_names[person_index]

    new_name = ask_name(other_names)[-1]
    new_age = ask_age([])[-1]

    return new_name, new_age


def confirm_deletion(name):
    """Fragt, ob die ausgewählte Person gelöscht werden soll."""
    answer = input(f"Möchten Sie {name} wirklich löschen? (y/n)\n> ").strip().lower()

    while answer != "y" and answer != "n":
        print("Fehler: Bitte y oder n eingeben.")
        answer = input(f"Möchten Sie {name} wirklich löschen? (y/n)\n> ").strip().lower()

    return answer