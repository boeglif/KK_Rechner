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
        
        
        

        