import csv

#praemien_2027 in ein dict einlesen
def lade_praemien(pfad):
    praemien = {}
    fehlerhafte_zeilen = 0
    try:
        with open(pfad, encoding="utf-8") as f:
            for z in csv.DictReader(f):
                key = (int(z["plz"]), z["altersklasse"], int(z["franchise"]))
                praemien.setdefault(key, []).append((z["versicherer"], float(z["praemie_monat"])))
    except FileNotFoundError:
        print("Fehler: Die Prämiendatei konnte nicht gefunden werden.")
        return None
    except KeyError as fehler:
        print(f"Fehler: In der CSV-Datei fehlt die Spalte {fehler}.")
        return None
    if fehlerhafte_zeilen > 0:
        print("Es wurden {fehlerhafte_zeilen} fehlerhafte Zeile(n) überprungen")
    if len(praemien) == 0:
        print("Fehler: Die Datei enhält keine gültigen Prämien.")
        return None
    return praemien