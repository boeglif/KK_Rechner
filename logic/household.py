def create_household():
    """ Erstellt ein Dictionary für den Haushalt. Es gibt je eine Liste pro Personenangabe """
    return {"names": [], "ages": [], "deductibles": [], "insurers": [], "premiums": []}

def update_person_data(person_index, household,
    new_name, new_age, new_deductible, new_insurer, new_premium):
    
    """Ersetzt die Angaben der ausgewählten Person in den Listen."""
    household["names"][person_index] = new_name
    household["ages"][person_index] = new_age
    household["deductibles"][person_index] = new_deductible
    household["insurers"][person_index] = new_insurer
    household["premiums"][person_index] = new_premium

def remove_person_data(
    person_index, household):
    """Entfernt die ausgewählte Person aus allen fünf Listen."""
    del household["names"][person_index]
    del household["ages"][person_index]
    del household["deductibles"][person_index]
    del household["insurers"][person_index]
    del household["premiums"][person_index]

def register_replacement_person(
    premium_data, zip_code, household,
    ask_name, ask_age, select_insurance):
    """Erfasst eine neue Person, wenn der Haushalt leer ist."""
    print("Der Haushalt ist leer. Bitte erfassen Sie eine neue Person.")
    print()

    name = ask_name([])[-1]
    age = ask_age([])[-1]

    deductible, insurer, premium = select_insurance(
        premium_data, zip_code, age)

    household["names"].append(name)
    household["ages"].append(age)
    household["deductibles"].append(deductible)
    household["insurers"].append(insurer)
    household["premiums"].append(premium)