import sys
from logic.data_import import load_premiums
from logic.household import create_household
from logic.receipt import create_receipt, save_receipt
from user_interface.input import ask_zip_code
from user_interface.output import show_household, show_title
from logic.workflow import register_persons, edit_household

#Alle Prämien laden
premium_data = load_premiums("data/praemien_2027.csv")
if premium_data is None:
     print("Das Programm wird jetzt beendet.")
     sys.exit()

try:

     #Story 1: Postleitzahl abfragen
     show_title("Postleitzahl")
     zip_code = ask_zip_code(premium_data)
     household = create_household()

     #Story 2-7: Personen erfassen
     register_persons(premium_data, zip_code, household)

     #Story 8: Haushaltsübersicht
     show_household(zip_code, household)

     #Story 9, 10, 11: Angaben ändern oder löschen
     edit_household(premium_data, zip_code, household)

     #Story 12: Quittung
     show_title("Quittung")
     receipt_text = create_receipt(zip_code, household)
     print(receipt_text)
     save_receipt(receipt_text)
     
except (KeyboardInterrupt, EOFError):
     print("\n Das Programm wurde abgebrochen")