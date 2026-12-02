def gesamtkosten_berechnen(praemien_personen):
    """Berechnet die Summe der Monatsprämien aller Personen."""
    gesamtkosten = 0

    for praemie in praemien_personen:
        gesamtkosten = gesamtkosten + praemie

    return gesamtkosten
    
    

def haushalt_anzeigen(plz,namen_personen,alter_personen,franchisen_personen,
    versicherungen_personen,
    praemien_personen):
    """Zeigt die Haushaltsübersicht mit PLZ, Versicherungen und Gesamtkosten."""
    

    print("\n--- Haushaltsübersicht ---")
    print("\nPLZ:", plz)
    
    for i in range(len(namen_personen)):
        print()
        print("Name:", namen_personen[i])
        print("Alter:", alter_personen[i], "Jahre")
        print("Franchise: CHF", franchisen_personen[i])
        print("Versicherung:", versicherungen_personen[i])
        print(f"Monatliche Prämie: CHF {praemien_personen[i]:.2f}")

    gesamtkosten = gesamtkosten_berechnen(praemien_personen)
    print()
    print(f"Gesamtkosten pro Monat: CHF {gesamtkosten:.2f}")
    
    
    
def quittung_erstellen(
    plz, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen):
    """Erstellt den Text für die Quittung."""
    zeilen = ["--- Quittung ---", f"PLZ: {plz}"]

    for i in range(len(namen_personen)):
        zeilen.append("")
        zeilen.append(f"Name: {namen_personen[i]}")
        zeilen.append(f"Alter: {alter_personen[i]} Jahre")
        zeilen.append(f"Franchise: CHF {franchisen_personen[i]}")
        zeilen.append(f"Versicherung: {versicherungen_personen[i]}")
        zeilen.append(f"Monatliche Prämie: CHF {praemien_personen[i]:.2f}")

    gesamtkosten = gesamtkosten_berechnen(praemien_personen)
    zeilen.append("")
    zeilen.append(f"Gesamtkosten pro Monat: CHF {gesamtkosten:.2f}")

    return "\n".join(zeilen)

def quittung_speichern(quittung):
    """Speichert den Quittungstext als Textdatei."""
    with open("quittung.txt", "w", encoding="utf-8") as datei:
        datei.write(quittung)
