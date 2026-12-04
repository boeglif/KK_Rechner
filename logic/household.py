def haushalt_erstellen():
    """ Erstellt ein Dictionary für den Haushalt. Es gibt je eine Liste pro Personenangabe """
    return {"namen": [], "alter": [], "franchisen": [], "versicherungen": [], "praemien": []}

def personendaten_aktualisieren(person_index, haushalt,
    neuer_name, neues_alter, neue_franchise, neue_versicherung, neue_praemie):
    
    """Ersetzt die Angaben der ausgewählten Person in den Listen."""
    haushalt["namen"][person_index] = neuer_name
    haushalt["alter"][person_index] = neues_alter
    haushalt["franchisen"][person_index] = neue_franchise
    haushalt["versicherungen"][person_index] = neue_versicherung
    haushalt["praemien"][person_index] = neue_praemie

def person_loeschen(
    person_index, haushalt):
    """Entfernt die ausgewählte Person aus allen fünf Listen."""
    del haushalt["namen"][person_index]
    del haushalt["alter"][person_index]
    del haushalt["franchisen"][person_index]
    del haushalt["versicherungen"][person_index]
    del haushalt["praemien"][person_index]

def ersatzperson_erfassen(
    praemien, plz, haushalt,
    abfrage_name, abfrage_alter, calculate_altersklasse,
    get_top5_praemien, format_top5_praemien, choose_franchise,
    get_list_versicherungen, choose_versicherung):
    """Erfasst eine neue Person, wenn der Haushalt leer ist."""
    print("Der Haushalt ist leer. Bitte erfassen Sie eine neue Person.")

    name = abfrage_name([])[-1]
    alter = abfrage_alter([])[-1]

    altersklasse = calculate_altersklasse(alter)
    top5 = get_top5_praemien(praemien, plz, altersklasse)
    format_top5_praemien(top5)

    franchise = choose_franchise(top5)
    versicherungen = get_list_versicherungen(top5, franchise)
    versicherung = choose_versicherung(versicherungen)
    versicherungs_index = versicherungen.index(versicherung)
    praemie = top5[franchise][versicherungs_index][1]

    haushalt["namen"].append(name)
    haushalt["alter"].append(alter)
    haushalt["franchisen"].append(franchise)
    haushalt["versicherungen"].append(versicherung)
    haushalt["praemien"].append(praemie)