from logic.calculations import calculate_altersklasse, get_top5_praemien, get_list_versicherungen
from user_interface.input import choose_franchise, choose_versicherung
from user_interface.output import format_top5_praemien



def versicherung_auswaehlen(praemien, plz, alter):
    """Ermittelt passende Angebote und ermöglicht die Versicherungsauswahl."""

    altersklasse = calculate_altersklasse(alter)
    top5 = get_top5_praemien(praemien, plz, altersklasse)
    format_top5_praemien(top5)

    franchise = choose_franchise(top5)
    versicherungen = get_list_versicherungen(top5, franchise)
    versicherung = choose_versicherung(versicherungen)

    versicherungs_index = versicherungen.index(versicherung)
    praemie = top5[franchise][versicherungs_index][1]

    return franchise, versicherung, praemie