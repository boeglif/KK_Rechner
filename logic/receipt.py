from logic.calculations import calculate_total_costs
from user_interface.output import LINE_WIDTH

def create_receipt(zip_code, household):
    """Erstellt den Text für die Quittung in Tabellenform."""
    lines = [
        "=" * LINE_WIDTH,
        "QUITTUNG".center(LINE_WIDTH),
        "=" * LINE_WIDTH,
        "",
        f"PLZ: {zip_code}",
        ""
    ]

    lines.append(f"{'Nr.':<5}{'Name':<16}{'Alter':<7}"
                 f"{'Franchise':<12}{'Versicherung':<20}{'Prämie'}")
    lines.append("-" * 70)

    for i in range(len(household["names"])):
        lines.append(f"{i + 1:<5}"
                     f"{household['names'][i]:<16}"
                     f"{household['ages'][i]:<7}"
                     f"CHF {household['deductibles'][i]:<8}"
                     f"{household['insurers'][i]:<20}"
                     f"CHF {household['premiums'][i]:.2f}")

    total_costs = calculate_total_costs(household["premiums"])

    lines.append("-" * 70)
    lines.append(f"Gesamtkosten pro Monat: CHF {total_costs:.2f}")
    lines.append("=" * 70)

    return "\n".join(lines)


def save_receipt(receipt_text):
    """Speichert den Quittungstext als Textdatei."""
    try:
        with open("quittung.txt", "w", encoding="utf-8") as file:
            file.write(receipt_text)
    except OSError:
        print("Fehler: Die Quittung konnte nicht gespeichert werden.")