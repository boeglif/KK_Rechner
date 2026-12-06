def calculate_age_group(age):
    """ Rechnet das Alter in eine Altersklasse um """
    if 19 <= age <= 25:
        age_group = "19-25"
    elif 26 <= age <= 120:
        age_group = "26-120"
    else:
        raise ValueError ("Ungültiges Alter: {age}. Bitte ein Alter zwischen zwischen 19 und 120 eingeben.")
    return age_group


def get_top5_premiums(premium_data, zip_code, age_group):
    """ Holt die günstigsten 5 Prämien """
    top5 = {}
    for deductible in [300, 2500]:
        key = (zip_code, age_group, deductible)
        offers = premium_data.get(key, [])
        top5[deductible] = offers[:5]
    return top5


def get_insurer_names(top5, chosen_deductible):
    """ Erstellt eine Liste der top5 Versicherungen der gewählten Franchise """
    insurers = []
    for insurer, premium in top5[chosen_deductible]:
        insurers.append(insurer)
    return insurers


def calculate_total_costs(monthly_premiums):
    """Berechnet die Summe der Monatsprämien aller Personen."""
    total_costs = 0

    for premium in monthly_premiums:
        total_costs = total_costs + premium

    return total_costs