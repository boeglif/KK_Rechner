def ja_nein_abfragen(frage):
    """Prüft, ob der Benutzer y oder n eingibt."""

    antwort = input(frage).strip().lower()

    while antwort != "y" and antwort != "n":
        print("Fehler: Bitte y oder n eingeben.")
        antwort = input(frage).strip().lower()

    return antwort

def auswahl_abfragen(frage, maximum):
    """Prüft, ob die eingegebene Nummer im gültigen Bereich liegt."""
    while True:
        antwort = input(frage).strip()

        if antwort.isdecimal():
            nummer = int(antwort)

            if 1 <= nummer <= maximum:
                return nummer

        print(f"Fehler: Bitte eine Zahl zwischen 1 und {maximum} eingeben.")