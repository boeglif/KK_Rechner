def ersatzperson_erfassen(
    praemien, plz, namen_personen, alter_personen,
    franchisen_personen, versicherungen_personen, praemien_personen,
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

    namen_personen.append(name)
    alter_personen.append(alter)
    franchisen_personen.append(franchise)
    versicherungen_personen.append(versicherung)
    praemien_personen.append(praemie)