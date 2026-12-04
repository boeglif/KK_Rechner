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


def haushalt_anzeigen(plz, haushalt):
    """Zeigt die Haushaltsübersicht mit PLZ, Versicherungen und Gesamtkosten."""
    

    print("\n--- Haushaltsübersicht ---")
    print("\nPLZ:", plz)
    
    for i in range(len(haushalt["namen"])):
        print()
        print("Name:", haushalt["namen"][i])
        print("Alter:", haushalt["alter"][i], "Jahre")
        print("Franchise: CHF", haushalt["franchisen"][i])
        print("Versicherung:", haushalt["versicherungen"][i])
        print(f"Monatliche Prämie: CHF {haushalt['praemien'][i]:.2f}")

    gesamtkosten = gesamtkosten_berechnen(haushalt["praemien"])
    print()
    print(f"Gesamtkosten pro Monat: CHF {gesamtkosten:.2f}")