def ja_nein_abfragen(frage):
    """Prüft, ob der Benutzer y oder n eingibt."""

    antwort = input(frage).strip().lower()

    while antwort != "y" and antwort != "n":
        print("Fehler: Bitte y oder n eingeben.")
        antwort = input(frage).strip().lower()

    return antwort