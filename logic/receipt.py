from logic.calculations import gesamtkosten_berechnen

def quittung_erstellen(
    plz, haushalt):
    """Erstellt den Text für die Quittung."""
    zeilen = ["--- Quittung ---", f"PLZ: {plz}"]

    for i in range(len(haushalt["namen"])):
        zeilen.append("")
        zeilen.append(f"Name: {haushalt['namen'][i]}")
        zeilen.append(f"Alter: {haushalt['alter']} Jahre")
        zeilen.append(f"Franchise: CHF {haushalt['franchisen'][i]}")
        zeilen.append(f"Versicherung: {haushalt['versicherungen'][i]}")
        zeilen.append(f"Monatliche Prämie: CHF {haushalt['praemien'][i]:.2f}")

    gesamtkosten = gesamtkosten_berechnen(haushalt["praemien"])
    zeilen.append("")
    zeilen.append(f"Gesamtkosten pro Monat: CHF {gesamtkosten:.2f}")

    return "\n".join(zeilen)


def quittung_speichern(quittung):
    """Speichert den Quittungstext als Textdatei."""
    with open("quittung.txt", "w", encoding="utf-8") as datei:
        datei.write(quittung)