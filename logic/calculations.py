def calculate_altersklasse(alter_person):
    """ Rechnet das Alter in eine Altersklasse um """
    if 18 < alter_person <= 25:
        altersklasse = "19-25"
    elif alter_person > 25:
        altersklasse = "26-120"
    return altersklasse


def get_top5_praemien(praemien, plz, altersklasse):
    """ Holt die günstigsten 5 Prämien """
    top5_praemien = {}
    for franchise in [300, 2500]:
        key = (plz, altersklasse, franchise)
        angebote = praemien.get(key, [])
        top5_praemien[franchise] = angebote[:5]
    return top5_praemien


def get_list_versicherungen(top5, chosen_franchise):
    """ Erstellt eine Liste der top5 Versicherungen der gewählten Franchise """
    versicherungen = []
    for versicherung, praemie in top5[chosen_franchise]:
        versicherungen.append(versicherung)
    return versicherungen


def gesamtkosten_berechnen(praemien_personen):
    """Berechnet die Summe der Monatsprämien aller Personen."""
    gesamtkosten = 0

    for praemie in praemien_personen:
        gesamtkosten = gesamtkosten + praemie

    return gesamtkosten