def personen_auswaehlen(namen_personen):
    """Zeigt die Personen nummeriert an und gibt den gewünschten Listenindex zurück"""
    print("Welche Person möchten Sie auswählen?")

    for i in range(len(namen_personen)):
        print(i + 1, namen_personen[i])

    while True:
        nummer = input ("Nummer der Person: ").strip()
        if nummer.isdecimal() and 1 <= int(nummer) <= len(namen_personen):
            return int(nummer) -1

        print("Fehler: Bitte eine Nummer aus der Liste eingeben.")
        
def angabe_auswaehlen(name):
    """Fragt, welche Angabe geändert werden soll"""
    print("Ausgewählte Person:", name )
    print("1. Name ändern")
    print("2. Alter ändern")
    print("3. Versicherung ändern")
    
    feld = input(" Bitte 1, 2 oder 3 eingeben: ").strip()
    
    while feld not in ("1", "2", "3"):
        print("Bitte 1, 2 oder 3 eingeben. ")
        feld = input("Bitte 1, 2 oder 3 eingben:").strip()

    return feld
        