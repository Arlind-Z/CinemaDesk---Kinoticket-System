#### US-01: Vorstellungen aus einer Datei laden

**Als** Kinomitarbeiter **möchte ich** das Vorstellungsangebot aus der Datei `movies.txt` laden, **damit** ich das Kinoprogramm ohne Änderungen am Python-Code verwalten kann.

**Akzeptanzkriterien**

- Die Vorstellungen werden beim Start des Hauptprogramms aus `movies.txt` geladen. Die Datei wird im selben Ordner wie `catalog.py` gesucht.
- Jede Vorstellung steht auf einer eigenen Zeile und enthält acht durch Semikolons getrennte Angaben: Vorstellungs-ID, Filmtitel, Saal, Startzeit, Format, Basispreis, Sitzplatzanzahl und bereits verkaufte Plätze.
- Mit den mitgelieferten Daten werden fünf Vorstellungen geladen: drei in 2D und zwei in 3D.
- Leere Zeilen werden ignoriert.
- Fehlt die Datei, erscheint eine verständliche Meldung. Die Vorstellungsliste bleibt leer und das Hauptprogramm kann weiter bedient werden.

**Beispiel einer gültigen Datenzeile**

```text
V001;Avatar;4;20:00;3D;18.50;50;20
```

Die Zeile beschreibt die Vorstellung `V001` für Avatar in Saal 4 um 20:00 Uhr in 3D. Der Basispreis beträgt CHF 18.50. Von insgesamt 50 Plätzen sind im Ausgangsdatensatz 20 bereits belegt. Ohne zusätzliche Käufe oder Warenkorbtickets bleiben somit 30 Plätze frei.

**Umsetzung:** `load_movies()` liest die Datei zeilenweise ein und lässt jede Datenzeile durch `parse_movie_line()` prüfen. Gültige Vorstellungen werden als Dictionaries in einer Liste gespeichert. Ein Dictionary ordnet Feldnamen wie `title` oder `capacity` den passenden Werten zu. Die Liste wird an das Hauptprogramm übergeben.

---

#### US-02: Fehlerhafte Vorstellungsdaten erkennen

**Als** System **möchte ich** fehlerhafte oder unvollständige Datensätze beim Dateieinlesen abfangen, überspringen und auf der Konsole melden, **damit** eine ungültige Datenzeile das Laden der übrigen Vorstellungen nicht verhindert.

**Akzeptanzkriterien**

- Eine Datenzeile muss genau acht Felder enthalten. Vorstellungs-ID und Filmtitel dürfen nicht leer sein.
- Saalnummer, Sitzplatzanzahl und bereits verkaufte Plätze müssen ganze Zahlen sein. Der Basispreis muss eine endliche Zahl ab CHF 0.00 sein.
- Nur die Säle 1 bis 5 sind erlaubt. Säle 1 bis 3 erlauben ausschliesslich 2D, Säle 4 und 5 ausschliesslich 3D.
- Jeder Saal muss genau 50 Sitzplätze haben. Die bereits verkauften Plätze müssen zwischen 0 und 50 liegen.
- Die Startzeit muss eine gültige Uhrzeit sein und wird einheitlich als `HH:MM` gespeichert, zum Beispiel `09:00`.
- Eine Vorstellungs-ID darf nur einmal geladen werden. Dabei gelten beispielsweise `v001` und `V001` als dieselbe ID. Bei einer Wiederholung bleibt die zuerst geladene gültige Vorstellung erhalten.
- Eine ungültige Zeile wird mit Zeilennummer und Fehlergrund gemeldet und übersprungen. Weitere gültige Zeilen werden weiterhin geladen.
- *Gegeben* eine Vorstellung mit Saal 1 und Format 3D, *wenn* die Datei geladen wird, *dann* wird diese Zeile abgewiesen, weil Saal 1 nur 2D erlaubt.

**Umsetzung:** `parse_movie_line()` trennt die Felder, wandelt Zahlen um und prüft die Werte. Bei ungültigen Angaben meldet die Funktion einen `ValueError`. `load_movies()` fängt diesen Fehler ab, zeigt die Meldung und fährt mit der nächsten Zeile fort. Die Prüfung auf bereits vorhandene IDs erfolgt zusätzlich in `load_movies()`.

---

#### US-03: Neue Vorstellungen erfassen und speichern

**Als** Kinomanager **möchte ich** über ein konsolenbasiertes Admin-Menü neue Vorstellungen erfassen und dauerhaft in `movies.txt` speichern, **damit** ich das Kinoprogramm während der Programmnutzung ergänzen kann.

**Akzeptanzkriterien**

- Die Programmverwaltung ist über Menüpunkt `6` im Hauptmenü erreichbar. Mit `1` wird eine neue Vorstellung erfasst; mit `2` geht es zurück zum Hauptmenü.
- Abgefragt werden eine neue Vorstellungs-ID, Filmtitel, Saal, Startzeit, Format, Basispreis und Sitzplatzanzahl. Die ID wird manuell vergeben, zum Beispiel `V006`.
- Eine neue Vorstellung beginnt automatisch mit null verkauften Tickets.
- Für die Eingaben gelten dieselben Prüfregeln wie beim Laden aus der Datei. Eine bereits vorhandene Vorstellungs-ID wird abgewiesen.
- Bei ungültigen Angaben wird eine verständliche Fehlermeldung angezeigt. Danach wird die vollständige Erfassung wiederholt; der ungültige Datensatz wird nicht gespeichert.
- Eine gültige Vorstellung wird als neue Zeile an `movies.txt` angehängt. Bereits vorhandene Vorstellungen bleiben erhalten.
- Nach erfolgreichem Speichern wird die Vorstellung auch zur laufenden Liste hinzugefügt. Sie ist sofort für Buchungen verfügbar und bleibt nach einem Neustart vorhanden.
- Kann die Vorstellung nicht gespeichert werden, erscheint eine Fehlermeldung. Die laufende Vorstellungsliste wird nicht ergänzt.
- *Gegeben* eine noch nicht verwendete ID `V006` mit Saal 2, Format 2D, gültiger Uhrzeit, gültigem Preis und 50 Plätzen, *wenn* die Erfassung erfolgreich gespeichert wird, *dann* ist `V006` sofort und nach einem Neustart verfügbar.

**Umsetzung:** `admin_menu()` steuert die Programmverwaltung. `add_movie()` sammelt die Eingaben, prüft sie über `parse_movie_line()` und kontrolliert die ID auf Eindeutigkeit. `save_movie()` hängt die geprüfte Vorstellung an die Datei an. Erst nach erfolgreichem Speichern wird auch die Liste im laufenden Programm ergänzt.

---
