# KK_Rechner

Was macht die Anwendung?
In der Schweiz existieren unzählige Krankenkassen, die je nach Wohnort, Alter und Franchise unterschiedliche Prämien aufweisen. Dabei verliert man schnell den Überblick, vor allem, wenn man in einem Haushalt mit mehreren Personen verschiedenen Alters lebt.
Unsere Anwendung soll dabei helfen, diesen Überblick zu bekommen und gleichzeitig die kostengünstigsten Krankenkasse für jede Person im Haushalt zu finden. Dabei berücksichtigt unserer Rechner den Wohnort, das Alter und die jeweilige Franchise pro Person und berechnet am Ende die Gesamtausgaben für den Haushalt. 

Szenario:
Der Benutzer startet die Anwendung und gibt zuerst die Postleitzahl vom Wohnort ein. Anschliessend wird die erste Person mit Namen und Alter hinzugefügt. Nach der Eingabe der gewünschten Franchise (300 CHF oder 2500 CHF) sucht das Programm von allen erfassten Krankenkassen die 5 kostengünstigsten aus und gibt diese dem Benutzer aus.
Es wird eine der 5 Krankenkassen ausgesucht und eine kurze Übersicht zur Person und der Krankenkassenprämie angezeigt.
Danach kann eine weitere Person hinzugefügt werden und der Prozess ab der Eingabe von Namen und Alter beginnt von vorne. Dieser Prozess kann beliebig oft wiederholt werden, sodass man am Ende von allen Personen die Angaben und Krankenkassenprämien hat. 
Hat man alle Personen hinzugefügt, bekommt man eine Übersicht über alle Personen und hat noch die Mögichkeit, die Angaben zu ändern. 
Sind alle Eingaben korrekt, gibt die Anwendung eine Übersicht in Form einer Textdatei aus.

Benutzer/User
Die Anwendung ist für eine Person geschrieben, welche für sich und alle im Haushalt lebenden Personen die passenden Krankenkassen zu finden und am Ende einen Überblick über die Kosten zu erhalten.

Funktionen

User Stories
1. Als Benutzer möchte ich meine Postleitzahl eingeben, damit ich passende Angebote für meinen Standort erhalte. 
- Die Postleitzahl wird nur einmal für den ganzen Haushalt erfasst.  
- Es wird geprüft, dass die Eingabe aus genau 4 Ziffern besteht. 
- Anschliessend wird geprüft, ob die Postleitzahl in der Prämiendatei vorkommt. 
- Bei ungültigem Format oder fehlendem Eintrag erscheint eine Fehlermeldung und die Eingabe wird erneut verlangt. 

2. Als Benutzer möchte ich eine Person mit Namen und Alter erfassen, damit ich passende Angebote erhalte. 
- Der Name darf nicht leer sein. Weitere Prüfungen gibt es nicht (Story 7 prüft Eindeutigkeit) 
- Das Alter muss eine ganze Zahl (von 18 bis 120) sein. 
- Aus dem Alter wird die Altersgruppe bestimmt und mit der Prämiendatei abgeglichen. 
- Bei ungültigem Namen oder Alter erscheint eine Fehlermeldung und die Eingabe wird erneut verlangt. 

3. Als Benutzer möchte ich die Prämien für die tiefste und die höchste Franchise vergleichen, damit ich die passende Franchise sowie Prämie wählen kann. 
- Nachdem alle vorherigen Eingaben korrekt waren, liest das Programm anhand von Postleitzahl und Altersgruppe die Prämien für die tiefste (CHF 300) und die höchste (CHF 2500) Franchise aus der Prämiendatei.  
- Für beide Franchisen muss mindestens ein Eintrag in der Datei vorhanden sein. 
- Ist kein Eintrag vorhanden, zeigt das Programm eine Fehlermeldung an. 

4. Als Benutzer möchte ich die besten Angebote nach Preis sortiert sehen, damit ich die günstigsten Angebote auf den ersten Blick erkenne. 
- Es werden zwei Listen angezeigt: eine für Franchise CHF 300 und eine für Franchise CHF 2500. 
- Pro Zeile steht links der Name der Versicherung und rechts die monatliche Prämie, mit Rang. 
- Jede Liste zeigt die 5 günstigsten Angebote, die tiefste Prämie zuoberst. 
- Jede Versicherung erscheint pro Liste höchstens einmal, mit ihrer günstigsten Prämie.  
- Bei gleicher Prämie wird alphabetisch nach Versicherungsname sortiert. 

5. Als Benutzer möchte ich für jede Person die passende Versicherung auswählen können, damit sie mir später in der Übersicht angezeigt wird. 
- Nach der Anzeige der Listen wird zuerst die Franchise abgefragt. Akzeptiert werden nur 300 oder 2500. 
- Danach wird der Name der Versicherung abgefragt. Dieser muss mit einer der 5 angezeigten Versicherungen der gewählten Franchise übereinstimmen. 
- Bei ungültiger Franchise oder ungültigem Versicherungsnamen erscheint eine Fehlermeldung und die Eingabe wird erneut verlangt. 

6. Als Benutzer möchte ich nach der Eingabe einer Person eine kurze Zusammenfassung sehen, damit ich meine Angaben kontrollieren kann. 
- Nach der gültigen Versicherungsauswahl zeigt das Programm Name, Alter, gewählte Franchise, Versicherung und monatliche Prämie an.  

7. Als Benutzer möchte ich weitere Personen hinzufügen, damit ich die Prämien aller Personen aus meinem Haushalt vergleichen kann. 
- Nach der Zusammenfassung fragt das Programm, ob eine weitere Person hinzugefügt werden soll (ja/nein). 
- Bei “ja” wird ein Name abgefragt. Ist er bereits vergeben, wird ein eindeutiger Name verlangt. 
- Danach läuft der Ablauf “Person erfassen” weiter (Stories 2 bis 6) 

8. Als Benutzer möchte ich eine Übersicht über alle erfassten Personen mit ihren Angaben sowie einem Total sehen, damit ich einen Überblick über die gesamten Prämienkosten erhalte. 
- Zuoberst steht die Postleitzahl. - Darunter folgt pro Person: Name, Alter, gewählte Franchise, Versicherung und monatliche Prämie. 
- Zuunterst steht das monatliche Total aller Prämien (Berechnung siehe Story 11).

9. Als Benutzer möchte ich Personendaten ändern können, damit ich Fehler korrigieren kann. 
- Nach der Haushaltsübersicht fragt das Programm, ob etwas geändert werden soll (ja/nein). Bei “ja” wählt der Benutzer zwischen “ändern” und “löschen”. - Bei “ändern” erscheint eine nummerierte Liste der Personen. Der Benutzer wählt eine Nummer und dann “Name”, “Alter” oder “Versicherung” - Name: Der neue Name muss eindeutig und nicht leer sein. 
- Alter: Das neue Alter wird wie in Story 2 geprüft. Danach werden FranchiseVergleich, Top 5 und Versicherungsauswahl (Stories 3 bis 5) für die Person neu durchlaufen, da sich die Prämien ändern können. 
- Versicherung: Die Versicherungsauswahl (Story 5) wird erneut durchlaufen. 
- Ungültige Eingaben führen zu einer erneuten Abfrage. 
- Danach erscheint die aktualisierte Haushaltsübersicht. Anschliessend fragt das Programm erneut, ob etwas geändert werden soll. 

10. Als Benutzer möchte ich erfasste Personen aus dem Haushalt entfernen können, damit nur die tatsächlich relevanten Personen in der Übersicht erscheinen. 
- Bei “löschen” (siehe Story 9) erscheint die nummerierte Liste der Personen. Der Benutzer wählt eine Nummer. Bei ungültiger Nummer wird die Eingabe erneut verlangt.  
- Das Löschen wird mit ja/nein bestätigt. Bei “nein” bleiben die Daten unverändert. 

11. Als Benutzer möchte ich nach jeder Änderung die neuen Gesamtkosten sehen, damit ich den Überblick behalte. 
- Das monatliche Total ist die Summe aller aktuell gewählten monatlichen Prämien. 
- Es wird neu berechnet nach jeder Änderung von Versicherung oder Alter (Story 9) und nach jedem Löschen (Story 10) 
- Beispiel: Bei Prämien von CHF 450.00 und CHF 300.00 beträgt das Total CHF 750.00. Wird die erste Prämie auf CHF 400.00 geändert, beträgt das Total neu CHF 700.00. 
- Beträge werden mit zwei Nachkommastellen angezeigt. 

12. Als Benutzer möchte ich zum Abschluss eine Quittung erhalten, damit ich meine Auswahl festhalten kann. 
- Beantwortet der Benutzer die Frage “Etwas ändern?” mit “nein”, gibt das Programm die Quittung aus.  
- Sie enthält Postleitzahl und pro Person Name, Alter, Franchise, Versicherung und monatliche Prämie sowie das monatliche Total. 
- Alle Angaben entsprechen der zuletzt angezeigten Haushaltsübersicht. 
- Die Quittung wird zusätzlich als Textdatei gespeichert (z.B. quittung_2026.txt). 

Voraussetzung zum Starten der Anwendung
1. Interactive App (Console Input)
2. Data Validation (Input Checking)
3. File Processing (Read/Write)

1. Interactive App
Der Benutzer kann über die App...:
...eine Postleitzahl eingeben
...Namen und Alter der Personen erfassen
...Krankenkassenprämien vergleichen
...eine Franchise und Krankenkasse auswählen
...weitere Personen hinzufügen
...Angaben der Personen ändern oder löschen
...die Übersicht über den Haushalt anzeigen
...eine Quittung im Textformat erstellen

2. Data Validation
Die Daten werden geprüft und ungültige Daten werden ausgeschlossen, damit kein Programmfehler oder Falschergebnis entsteht
Dabei werden folgende Angaben geprüft:
Postleitzahl: genau 4 Ziffern und vorhanden in der Prämiendatei
Name: Darf nicht leer sein und muss aus Buchstaben bestehen
Eindeutigkeit: Jeder Name soll nur einmal vorkommen
Alter: muss eine Zahl zwischen 19 und 120 sein
Franchise: entweder muss 300 CHF oder 2500 CHF ausgewählt werden
Versicherung: muss aus den Top 5 Vorschlägen ausgewählt werden
Personenauswahl: muss eine der eingegebenen Personen sein
Bestätigung: bei Ja/Nein Fragen werden nur gültige Antworten akzeptiert

Stimmt die Eingaben nicht mit den Kriterien überein, wird ein Fehler wiedergegeben oder der Benutzer aufgefordert, die Eingaben korrekt zu betätigen. 

3. File Processing
Die Anwendung enthält eine Datei mit allen Krankenkassenprämien von allen Versicherungen, 2 Altersklassen und allen Postleitzahlen der Schweiz. Ausserdem wird dabei noch zwischen der 300 CHF und der 2500 CHF Franchise unterschieden.
Anhand dieser Datei werden die Krankenkassenprämien ausgesucht, welche für die jeweilige Person angepasst sind.
Nach Abschluss der Eingaben und der Bestätigung der korrekten Angaben wird eine Textquittung als Textdatei ausgegeben.
Diese enthält:
Postleitzahl
alle Personen des Haushaltes
die entsprechenden Franchisen
die Versicherungen
die monatlichen Prämien
das monatliche Total der Prämien von allen Personen im Haushalt

Implementation
Technologie
- Python 3.x
- Environement: GitHub Codespaces
- keine externen Bibliotheken vorgesehen

Repository Structure
main.py (Programm Logik)
user_interface (beinhaltet Funktionen, welche für den Input und Output der Anwendung dienen)
logic (beinhaltet Funktionen, welche nicht direkt sichtbar für den Bentzer sind und beispielsweise Berechnungen durchführen, Daten importieren oder die Daten vom Input speichern und weiterverwerten)
data (beinhaltet die .csv Datei mit allen Angaben zu den Prämien der verschiedenen Krankenkassen, abhängig von Franchise, Alter und Wohnort)


How to Run
1. Repository in GitHub Codespace oder einer lokalen Python-Umgebung öffnen.
2. Terminal öffnen
3. folgenden Befehl ausführen:
python3 main.py

Team und Umsetzung
Fabio Bögli:
User Story 1 (US1): Wohnort erfassen
US2: Personen erfassen
US6: Zusammenfassung pro Person
US7: Personen hinzufügen

Joël Roschi:
US3: Franchisen vergleichen
US4: Beste Angebote anzeigen
US5: Versicherung auswählen

Jonas Kayitana:
US8: Haushaltsübersicht
US11: Kosten aktualisieren

Novel Ghebreigziabihier:
Hat das Projekt leider verlassen, bevor er etwas dazu beitragen konnte. Seine Userstories wären folgende gewesen:
US9: Angaben ändern
US10: Personen löschen
US12: Quittung erstellen
Diese wurden mehrheitlich von Jonas Kayitana übernommen