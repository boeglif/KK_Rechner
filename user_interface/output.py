from logic.calculations import gesamtkosten_berechnen

def format_top5_praemien(top5):
    """ Gibt die Top5 Prämien formatiert wieder """
    for franchise in top5:
        print(f"---------- Franchise {franchise} ----------")
        for versicherung, praemie in top5[franchise]:
            print(f"{versicherung:<22}CHF {praemie:.2f}")
        print()


def zeige_zusammenfassung(name, alter, franchise, versicherung, praemie):
    """Zeigt eine Zusammenfassung der ausgewählten Person und Versicherung."""

    print("\n---------- Zusammenfassung ----------")
    print("Name:", name)
    print("Alter:", alter, "Jahre")
    print("Franchise: CHF", franchise)
    print("Versicherung:", versicherung)
    print(f"Monatliche Prämie: CHF {praemie:.2f}")
    print("------------------------------------")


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