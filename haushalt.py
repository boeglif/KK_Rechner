def gesamtkosten_berechnen(praemien_personen):
    """Berechnet die Summe der Monatsprämien aller Personen."""
    gesamtkosten = 0

    for praemie in praemien_personen:
        gesamtkosten = gesamtkosten + praemie

    return gesamtkosten
    
    

def haushalt_anzeigen(plz_personen,namen_personen,alter_personen,franchisen_personen,
    versicherungen_personen,
    praemien_personen):
    """Zeigt die Haushaltsübersicht mit PLZ, Versicherungen und Gesamtkosten."""
    
    print()
    print("--- Haushaltsübersicht ---")
    for i in range(len(namen_personen)):
        print()
        print("Name:", namen_personen[i])
        print("PLZ:", plz_personen[i])
        print("Alter:", alter_personen[i], "Jahre")
        print("Franchise: CHF", franchisen_personen[i])
        print("Versicherung:", versicherungen_personen[i])
        print(f"Monatliche Prämie: CHF {praemien_personen[i]:.2f}")

    gesamtkosten = gesamtkosten_berechnen(praemien_personen)
    print()
    print(f"Gesamtkosten pro Monat: CHF {gesamtkosten:.2f}")
    
    
    



