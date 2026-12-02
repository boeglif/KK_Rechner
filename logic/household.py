def personendaten_aktualisieren(person_index,namen_personen, alter_personen, franchisen_personen,
    versicherungen_personen, praemien_personen,
    neuer_name, neues_alter, neue_franchise, neue_versicherung, neue_praemie):
    
    """Ersetzt die Angaben der ausgewählten Person in den Listen."""
    namen_personen[person_index] = neuer_name
    alter_personen[person_index] = neues_alter
    franchisen_personen[person_index] = neue_franchise
    versicherungen_personen[person_index] = neue_versicherung
    praemien_personen[person_index] = neue_praemie


def person_loeschen(
    person_index, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen):
    """Entfernt die ausgewählte Person aus allen fünf Listen."""
    del namen_personen[person_index]
    del alter_personen[person_index]
    del franchisen_personen[person_index]
    del versicherungen_personen[person_index]
    del praemien_personen[person_index]