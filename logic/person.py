from user_interface.input import abfrage_name, abfrage_alter
from logic.insurance_selection import versicherung_auswaehlen

def person_erfassen(
    praemien, plz, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen):
    """Erfasst eine neue Person und speichert ihre Angaben im Haushalt."""

    abfrage_name(namen_personen)
    abfrage_alter(alter_personen)

    franchise, versicherung, praemie = versicherung_auswaehlen(
        praemien, plz, alter_personen[-1])
    franchisen_personen.append(franchise)
    versicherungen_personen.append(versicherung)
    praemien_personen.append(praemie)