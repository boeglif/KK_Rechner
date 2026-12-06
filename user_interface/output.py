from logic.calculations import calculate_total_costs

def show_top5_premiums(top5):
    """ Gibt die Top5 Prämien formatiert wieder """
    for deductible in top5:
        print(f"---------- Franchise {deductible} ----------")
        for insurer, premium in top5[deductible]:
            print(f"{insurer:<22}CHF {premium:.2f}")
        print()


def show_summary(name, age, deductible, insurer, premium):
    """Zeigt eine Zusammenfassung der ausgewählten Person und Versicherung."""

    print("\n---------- Zusammenfassung ----------")
    print("Name:", name)
    print("Alter:", age, "Jahre")
    print("Franchise: CHF", deductible)
    print("Versicherung:", insurer)
    print(f"Monatliche Prämie: CHF {premium:.2f}")
    print("------------------------------------")


def show_household(zip_code, household):
    """Zeigt die Haushaltsübersicht mit PLZ, Versicherungen und Gesamtkosten."""

    print("\n========== HAUSHALTSÜBERSICHT ==========")
    print("\nPLZ:", zip_code)

    for i in range(len(household["names"])):
        print()
        print(f"--- Person {i + 1}: {household['names'][i]} ---")
        print("Alter:             ", household["ages"][i], "Jahre")
        print("Franchise:         CHF", household["deductibles"][i])
        print("Versicherung:     ", household["insurers"][i])
        print(f"Monatliche Prämie: CHF {household['premiums'][i]:.2f}")

    total_costs = calculate_total_costs(household["premiums"])

    print("\n========================================")
    print(f"Gesamtkosten pro Monat: CHF {total_costs:.2f}")
    print("========================================")