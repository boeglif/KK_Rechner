from logic.calculations import calculate_total_costs

LINE_WIDTH = 70

def show_title(title):
    """ Zeigt einen Abschnittstitel """
    print()
    print("=" * LINE_WIDTH)
    print(title.upper().center(LINE_WIDTH))
    print("=" * LINE_WIDTH)

def show_top5_premiums(top5):
    """ Gibt die Top5 Prämien formatiert wieder """
    for deductible in top5:
        print(f"---------- Franchise {deductible} ----------")
        for insurer, premium in top5[deductible]:
            print(f"{insurer:<22}CHF {premium:.2f}")
        print()


def show_summary(name, age, deductible, insurer, premium):
    """Zeigt eine Zusammenfassung der ausgewählten Person und Versicherung."""

    show_title("Zusammenfassung")
    print("Name:", name)
    print("Alter:", age, "Jahre")
    print("Franchise: CHF", deductible)
    print("Versicherung:", insurer)
    print(f"Monatliche Prämie: CHF {premium:.2f}")
    print("-" * LINE_WIDTH)


def show_household(zip_code, household):
    """Zeigt die Haushaltsübersicht in Tabellenform."""

    show_title("Haushaltsübersicht")
    print("\nPLZ:", zip_code)
    print()

    print(f"{'Nr.':<5}{'Name':<16}{'Alter':<7}"
          f"{'Franchise':<12}{'Versicherung':<20}{'Prämie'}")
    print("-" * LINE_WIDTH)

    for i in range(len(household["names"])):
        print(f"{i + 1:<5}"
              f"{household['names'][i]:<16}"
              f"{household['ages'][i]:<7}"
              f"CHF {household['deductibles'][i]:<8}"
              f"{household['insurers'][i]:<20}"
              f"CHF {household['premiums'][i]:.2f}")

    total_costs = calculate_total_costs(household["premiums"])

    print("-" * LINE_WIDTH)
    print(f"Gesamtkosten pro Monat: CHF {total_costs:.2f}")
    print("=" * LINE_WIDTH)