import sys
from logic.data_import import lade_praemien
from logic.household import haushalt_erstellen
from logic.receipt import quittung_erstellen, quittung_speichern
from user_interface.input import abfrage_plz
from user_interface.output import haushalt_anzeigen
from logic.workflow import personen_erfassen, haushalt_bearbeiten

#Alle Prämien laden
praemien = lade_praemien("data/praemien_2027.csv")
if praemien is None:
     print("Das Programm wird jetzt beendet.")
     sys.exit()

#Story 1: Postleitzahl abfragen
plz = abfrage_plz(praemien)
haushalt = haushalt_erstellen()

#Story 2-7: Personen erfassen
personen_erfassen(praemien, plz, haushalt)

#Story 8: Haushaltsübersicht
haushalt_anzeigen(plz, haushalt)

#Story 9, 10, 11: Angaben ändern oder löschen
haushalt_bearbeiten(praemien, plz, haushalt)

#Story 12: Quittung
quittung = quittung_erstellen(
    plz, haushalt)
print(quittung)
quittung_speichern(quittung)  