from logic.calculations import calculate_total_costs

def create_receipt(zip_code, household):
    """Erstellt den Text für die Quittung."""
    lines = ["--- Quittung ---", f"PLZ: {zip_code}"]

    for i in range(len(household["names"])):
        lines.append("")
        lines.append(f"Name: {household['names'][i]}")
        lines.append(f"Alter: {household['ages'][i]} Jahre")
        lines.append(f"Franchise: CHF {household['deductibles'][i]}")
        lines.append(f"Versicherung: {household['insurers'][i]}")
        lines.append(f"Monatliche Prämie: CHF {household['premiums'][i]:.2f}")

    total_costs = calculate_total_costs(household["premiums"])
    lines.append("")
    lines.append(f"Gesamtkosten pro Monat: CHF {total_costs:.2f}")

    return "\n".join(lines)


def save_receipt(receipt_text):
    """Speichert den Quittungstext als Textdatei."""
    try:
        with open("quittung.txt", "w", encoding="utf-8") as file:
            file.write(receipt_text)
    except OSError:
        print("Fehler: Die Quittung konnte nicht gespeichert werden.")