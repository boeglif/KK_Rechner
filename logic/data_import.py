import csv

#praemien_2027 in ein dict einlesen
def load_premiums(path):
    premium_data = {}
    try:
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                key = (int(row["plz"]), row["altersklasse"], int(row["franchise"]))
                premium_data.setdefault(key, []).append((row["versicherer"], float(row["praemie_monat"])))
    except FileNotFoundError:
        print("Fehler: Die Prämiendatei konnte nicht gefunden werden.")
        return None
    except KeyError as error:
        print(f"Fehler: In der CSV-Datei fehlt die Spalte {error}.")
        return None
    except ValueError as error:
        print(f"Fehler: Die CSV-Datei enthält einen ungültigen Wert: {error}.")
        return None
    except TypeError:
        print("Fehler: In einer Zeile der CSV-Datei fehlen Werte.")
        return None
    if len(premium_data) == 0:
        print("Fehler: Die CSV-Datei enthält keine gültigen Prämien.")
        return None
    return premium_data