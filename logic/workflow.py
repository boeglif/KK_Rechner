from logic.calculations import calculate_age_group, get_top5_premiums, get_insurer_names
from logic.household import update_person_data, remove_person_data, register_replacement_person
from user_interface.input import (ask_name, ask_age, choose_deductible, choose_insurer, 
                                  ask_for_changes, ask_action, select_person,
                                  ask_person_data, confirm_deletion)
from user_interface.output import show_top5_premiums, show_summary, show_household, show_title


def select_insurance(premium_data, zip_code, age):
    """Story 3-5: Zeigt die Top 5 an, lässt Franchise und Versicherung wählen
    und gibt Franchise, Versicherung und Monatsprämie zurück."""
    age_group = calculate_age_group(age)
    top5 = get_top5_premiums(premium_data, zip_code, age_group)
    show_title("Die 5 günstigsten Angebote")
    show_top5_premiums(top5)

    deductible = choose_deductible(top5)
    insurers = get_insurer_names(top5, deductible)
    insurer = choose_insurer(insurers)
    premium = top5[deductible][insurers.index(insurer)][1]

    return deductible, insurer, premium


def register_persons(premium_data, zip_code, household):
    """Story 2-7: Erfasst so lange Personen, bis der Benutzer n eingibt."""
    add_more = "y"
    while add_more == "y":
        show_title("Person erfassen")

        #Story 2
        ask_name(household["names"])
        ask_age(household["ages"])

        #Story 3, 4, 5
        deductible, insurer, premium = select_insurance(premium_data, zip_code, household["ages"][-1])
        household["deductibles"].append(deductible)
        household["insurers"].append(insurer)
        household["premiums"].append(premium)

        #Story 6
        show_summary(
            household["names"][-1],
            household["ages"][-1],
            household["deductibles"][-1],
            household["insurers"][-1],
            household["premiums"][-1]
        )

        #Story 7
        add_more = input("Wollen Sie mehr Personen hinzufügen? (y/n)\n> ").strip().lower()
        while add_more != "y" and add_more != "n":
            print("Fehler: Bitte y oder n eingeben.")
            add_more = input("Wollen Sie mehr Personen hinzufügen? (y/n)\n> ").strip().lower()


def edit_person(premium_data, zip_code, household):
    """Story 9: Name, Alter und Versicherung einer Person neu erfassen."""
    person_index = select_person(household["names"])
    new_name, new_age = ask_person_data(household["names"], person_index,
                                        ask_name, ask_age)
    new_deductible, new_insurer, new_premium = select_insurance(premium_data, zip_code, new_age)

    update_person_data(
        person_index, household,
        new_name, new_age, new_deductible, new_insurer, new_premium)


def delete_person(premium_data, zip_code, household):
    """Story 10: Person nach Bestätigung löschen.
    Ist der Haushalt danach leer, wird eine neue Person erfasst."""
    person_index = select_person(household["names"])
    name = household["names"][person_index]
    confirmation = confirm_deletion(name)

    if confirmation == "y":
        remove_person_data(person_index, household)
        print(f"{name} wurde aus dem Haushalt gelöscht.")
        print()
        if len(household["names"]) == 0:
            register_replacement_person(
                premium_data, zip_code, household,
                ask_name, ask_age, select_insurance)
    else:
        print(f"Löschen abgebrochen. {name} wurde nicht entfernt.")
        print()


def edit_household(premium_data, zip_code, household):
    """Story 9-11: Fragt so lange nach Änderungen, bis der Benutzer n eingibt,
    und zeigt nach jeder Änderung die aktualisierte Haushaltsübersicht."""
    while ask_for_changes() == "y":
        show_title("Haushalt bearbeiten")
        print("1. Angaben ändern")
        print("2. Angaben löschen")
        choice = ask_action()

        if choice == "1":
            edit_person(premium_data, zip_code, household)
            show_household(zip_code, household)

        elif choice == "2":
            delete_person(premium_data, zip_code, household)
            show_household(zip_code, household)