# CinemaDesk – Kinoticket-Buchungssystem

CinemaDesk ist ein Kassenprogramm für ein Kino. Es läuft in der Konsole und ist in Python geschrieben. Das Programm zeigt die Vorstellungen an, verkauft Tickets, berechnet den Preis automatisch und speichert für jeden Kauf eine Quittung.

Projektarbeit im Modul **Grundlagen Programmieren**, FHNW, HS26.

---

## 📝 Analyse

### Problem
An der Kinokasse muss es kurz vor Filmbeginn oft schnell gehen. Das Personal muss in kurzer Zeit den passenden Film auswählen, unterschiedliche Ticketpreise (Erwachsene, Studierende, Kinder) abrechnen und Rabattaktionen prüfen.

Wenn das manuell geschieht, führt das leicht zu Rechenfehlern, falschen Rabatten und langen Wartezeiten für die Kunden.

### Szenario
Eine Familie kommt an die Kinokasse und möchte Tickets für eine Vorstellung kaufen. Der Kassierer sieht im Programm alle Vorstellungen mit freien Plätzen und Preisen. Er gibt die Anzahl Erwachsene, Studierende und Kinder ein. Das Programm berechnet den Preis inklusive aller Rabatte, zeigt eine Preisübersicht und speichert nach der Bestätigung eine Quittung. Am Abend wertet der Kinobetreiber den Tagesumsatz aus. Neue Vorstellungen erfasst der Kinomanager direkt im Programm.

### 👤 Benutzerrollen
 
| Rolle | Beschreibung |
|------|-------------|
| **Kunde** | Kauft Tickets und möchte den richtigen Preis inklusive Rabatten bezahlen. |
| **Kassierer** | Bedient das Programm an der Kasse: erfasst Tickets, korrigiert den Warenkorb und schliesst den Kauf ab. |
| **Kinomitarbeiter / Kinomanager** | Pflegt das Vorstellungsangebot in `movies.txt` und über die Programmverwaltung. |
| **Kinobetreiber** | Wertet die Verkäufe eines Tages aus (Tickets und Umsatz). |

### 📖 User Stories
 
Aufbau: **Als** \<Rolle\> **möchte ich** \<Funktion\>, **um / damit** \<Nutzen\>.
 
Alle Preise sind in Schweizer Franken (CHF). Die Beispiele verwenden folgende Preisregeln:
 
| Regel | Wert |
|---|---|
| Erwachsene | Basispreis der Vorstellung |
| 3D-Aufpreis | + CHF 3.00 pro Ticket (wird vor dem Kategorienrabatt addiert) |
| Kind | − 30 % |
| Student | − 15 % |
| Gruppenrabatt | − 10 % auf die Zwischensumme einer Vorstellung ab 5 Tickets |
| Promo-Code | − 10 % auf den Betrag nach dem Gruppenrabatt (ein Code pro Kauf) |
| MWST | 8.1 %, im Endbetrag enthalten |
 
Vorstellungen aus `movies.txt`:
 
| ID | Film | Saal | Startzeit | Format | Basispreis |
|---|---|---:|---|---|---:|
| V001 | Avatar | 4 | 20:00 | 3D | CHF 18.50 |
| V002 | Der König der Löwen | 1 | 18:00 | 2D | CHF 12.00 |
| V003 | Interstellar | 2 | 19:30 | 2D | CHF 15.00 |
| V004 | Inception | 3 | 21:00 | 2D | CHF 14.00 |
| V005 | Avatar 2 | 5 | 20:30 | 3D | CHF 18.50 |
 
---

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

#### US-04: Vorstellungen übersichtlich anzeigen

**Als** Kassierer **möchte ich** eine nummerierte Liste aller Vorstellungen mit Filmtitel, Saal, Startzeit, Format, Kategoriepreisen und freien Sitzplätzen sehen, **damit** ich Kunden über das Angebot und die Verfügbarkeit informieren kann.

**Akzeptanzkriterien**

- Die Vorstellungsliste wird automatisch angezeigt, wenn im Hauptmenü `1` („Tickets buchen“) ausgewählt wird.
- Die Nummerierung beginnt bei 1 und entspricht der Reihenfolge der geladenen Vorstellungen. Die eindeutige Vorstellungs-ID bleibt intern erhalten.
- Jede Vorstellung zeigt Filmtitel, Saal, Startzeit, Format (`2D` oder `3D`) und freie Sitzplätze.
- Die Ticketkategorien werden als Erwachsene (E), Studierende (S) und Kinder (K) mit ihren Einzelpreisen angezeigt.
- Die Preise werden über `pricing.py` berechnet und mit zwei Nachkommastellen in CHF ausgegeben.
- Die Einzelpreise enthalten den 3D-Zuschlag, falls zutreffend, und den jeweiligen Kategorienrabatt. Gruppenrabatt und Promo-Code werden erst bei der Abrechnung berücksichtigt.
- *Gegeben* Avatar mit Basispreis CHF 18.50 und Format `3D`, *wenn* die Vorstellung angezeigt wird, *dann* erscheinen die Preise CHF 21.50 für Erwachsene, CHF 18.27 für Studierende und CHF 15.05 für Kinder.
- *Gegeben* 50 Sitzplätze, 20 verkaufte Tickets und vier Tickets derselben Vorstellung im Warenkorb, *wenn* die Liste angezeigt wird, *dann* erscheinen 26 freie Plätze.
- Sind keine Vorstellungen vorhanden, erscheint „Keine Vorstellungen vorhanden.“.

---

#### US-05: Tickets zum Warenkorb hinzufügen

**Als** Kassierer **möchte ich** für eine Vorstellung Tickets unterschiedlicher Kategorien und Mengen zum Warenkorb hinzufügen, **damit** ich die Bestellung eines Kunden in einem Buchungsvorgang erfassen kann.

**Akzeptanzkriterien**

- Der Kassierer wählt eine Vorstellung über ihre angezeigte Nummer aus.
- Danach wird die Anzahl für Erwachsene, Studierende und Kinder einzeln abgefragt. Mehrere Kategorien können gemeinsam gebucht werden.
- Pro Kategorie sind nur ganze, nicht negative Zahlen erlaubt. Die Anzahl `0` bedeutet, dass keine Tickets dieser Kategorie hinzugefügt werden.
- Text, leere Eingaben und Dezimalzahlen werden mit „Bitte eine ganze Zahl eingeben.“ abgelehnt und erneut abgefragt.
- Ungültige Vorstellungsnummern und negative Ticketmengen werden mit einer verständlichen Meldung abgelehnt.
- Die Gesamtmenge darf die verfügbaren Sitzplätze nicht überschreiten. Bereits im Warenkorb enthaltene Tickets derselben Vorstellung werden berücksichtigt.
- *Gegeben* 30 freie Plätze, *wenn* zwei Erwachsenentickets und ein Kinderticket gewählt werden, *dann* entstehen zwei Warenkorbpositionen mit insgesamt drei Tickets. Für weitere Buchungen bleiben 27 Plätze verfügbar.
- *Gegeben* eine ausverkaufte Vorstellung, *wenn* sie ausgewählt wird, *dann* erscheint „Keine freien Plätze vorhanden.“ und der Warenkorb bleibt unverändert.
- Werden für alle drei Kategorien `0` Tickets eingegeben, erscheint „Keine Tickets gewählt.“ und der Warenkorb bleibt unverändert.
- Nach einer erfolgreichen Buchung erscheint „Tickets zum Warenkorb hinzugefügt.“ und der aktuelle Warenkorb wird angezeigt.

---

#### US-06: Warenkorb prüfen und Positionen entfernen

**Als** Kassierer **möchte ich** den aktuellen Warenkorb einsehen und einzelne Positionen entfernen können, **damit** ich Fehlbuchungen vor dem Kaufabschluss korrigieren kann.

**Akzeptanzkriterien**

- Der Warenkorb kann über Menüpunkt `2` („Warenkorb anzeigen“) aufgerufen werden und wird vor dem Kaufabschluss angezeigt.
- Jede Position zeigt eine fortlaufende Nummer, Vorstellungs-ID, Filmtitel, ausgeschriebene Kategorie mit Kürzel, Ticketanzahl, Einzelpreis und Positionsbetrag.
- Einzelpreise und Positionsbeträge werden mit zwei Nachkommastellen in CHF angezeigt. Der Positionsbetrag entspricht Einzelpreis × Ticketanzahl, vor Gruppenrabatt und Promo-Code.
- Über Menüpunkt `3` („Position entfernen“) wird zuerst der aktuelle Warenkorb angezeigt und danach eine Positionsnummer abgefragt.
- Beim Entfernen werden sämtliche Tickets der ausgewählten Position aus dem Warenkorb gelöscht.
- Text, leere Eingaben, Dezimalzahlen und nicht vorhandene Positionsnummern werden abgelehnt. Die Eingabe wird erneut abgefragt.
- Nach dem Entfernen wird der aktualisierte Warenkorb angezeigt. Die verbleibenden Positionen werden ab `1` neu nummeriert.
- *Gegeben* drei Positionen für Erwachsene, Studierende und Kinder, *wenn* Position `2` entfernt wird, *dann* bleiben die Erwachsenen- und Kinderposition mit den neuen Nummern `1` und `2` erhalten.
- Entfernte Tickets belegen keine Plätze mehr im Warenkorb und stehen für weitere Buchungen wieder zur Verfügung.
- Bei einem leeren Warenkorb erscheint „Der Warenkorb ist leer.“. Dies gilt auch nach dem Entfernen der letzten Position.

---

#### US-07: Preis pro Ticket berechnen

**Als** Kunde **möchte ich** automatische Nachlässe nach Kategorie (Kind: −30 %, Student: −15 %) sowie Aufpreise für 3D-Vorstellungen (+ CHF 3.00) erhalten, **um** den tarifgerechten Endpreis pro Ticket zu bezahlen.

**Akzeptanzkriterien** (Basispreis CHF 15.00)
- Zuerst wird der 3D-Aufpreis addiert, danach der Kategorienrabatt abgezogen.
- Der Ticketpreis wird mit `round(…, 2)` auf zwei Dezimalstellen gerundet.

| Kategorie | 2D | 3D |
|---|---:|---:|
| Erwachsener | CHF 15.00 | CHF 18.00 |
| Kind | CHF 10.50 | CHF 12.60 |
| Student | CHF 12.75 | CHF 15.30 |

- *Gegeben* ein Basispreis von CHF 0.00, *wenn* ein Kinderticket berechnet wird, *dann* ist der Preis CHF 0.00.
- Bei der Auswahl der Vorstellung werden die Preise aller drei Kategorien angezeigt.

---

#### US-08: Gruppenrabatt ab 5 Tickets
 
**Als** Gruppe **möchte ich** ab einer Buchung von mindestens 5 Tickets automatisch einen Rabatt von 10 % auf die Zwischensumme erhalten, **um** von Gruppenkonditionen zu profitieren.
 
**Akzeptanzkriterien**
- Die Tickets werden pro Vorstellung gezählt, über alle Kategorien.
- Ab 5 Tickets derselben Vorstellung gibt es 10 % auf die Zwischensumme dieser Vorstellung.
- *Gegeben* 5 Kindertickets für eine 3D-Vorstellung (Basispreis CHF 15.00), *dann* ist die Zwischensumme CHF 63.00 und der Gruppenrabatt CHF 6.30.
- *Gegeben* 3 Erwachsene und 2 Kinder für dieselbe 2D-Vorstellung (Basispreis CHF 15.00), *dann* ist die Zwischensumme CHF 66.00 und der Gruppenrabatt CHF 6.60.
- *Gegeben* nur 4 Tickets, *dann* gibt es keinen Gruppenrabatt (CHF 0.00).
- *Gegeben* je 3 Tickets für zwei verschiedene Vorstellungen, *dann* gibt es keinen Gruppenrabatt (CHF 0.00).
- Vor dem Kauf zeigt die Preisübersicht Zwischensumme, Gruppenrabatt und Endbetrag, z. B. für 2 Erwachsene, 1 Student und 2 Kinder bei „Der König der Löwen“ (2D, CHF 12.00):
```
--- Preisuebersicht ---
Zwischensumme: CHF 51.00
Gruppenrabatt: - CHF 5.10
Endbetrag: CHF 45.90
```

---

#### US-09: Promo-Code einlösen
 
**Als** Kunde **möchte ich** an der Kasse einen Promo-Code eingeben können, der gegen eine externe Datei (`promo_codes.txt`) validiert und vom Gesamtbetrag abgezogen wird.
 
**Akzeptanzkriterien**
- Gültige Codes stehen in `promo_codes.txt`, ein Code pro Zeile. Leere Zeilen werden übersprungen.
- Gross- und Kleinschreibung sowie Leerzeichen spielen keine Rolle (`kino10` gilt wie `KINO10`).
- Pro Kauf gilt ein Promo-Code: 10 % auf den Betrag nach dem Gruppenrabatt.
- *Gegeben* ein ungültiger Code, *dann* erscheint „Ungueltiger Promo-Code. Bitte erneut eingeben.“ und der Code wird erneut abgefragt.
- *Gegeben* nur Enter ohne Eingabe, *dann* wird ohne Promo-Code weitergemacht.
- Fehlt `promo_codes.txt`, stürzt das Programm nicht ab; es gibt dann keine gültigen Codes.
- *Gegeben* 5 Kindertickets 3D (Basispreis CHF 15.00) und der Code `KINO10`, *dann* gilt: CHF 63.00 − 6.30 (Gruppenrabatt) = CHF 56.70 − 5.67 (Promo-Code) = **CHF 51.03**.
- Der Promo-Rabatt erscheint in der Preisübersicht, z. B. `Promo-Code KINO10: - CHF 4.59`.

---

#### US-10: Quittung speichern

Als **Kunde** möchte ich nach einem erfolgreichen Kauf eine Quittung mit fortlaufender Buchungsnummer erhalten, damit ich einen Kaufbeleg habe.

**Akzeptanzkriterien**
- Die Quittung wird als TXT-Datei in dem Ordner gespeichert, aus dem das Programm gestartet wurde.
- Der Dateiname enthält das Kaufdatum und die Buchungsnummer, zum Beispiel '2026-10-15_Receipt_0001.txt'.
- Im leeren Ordner beginnt die Nummerierung bei '0001'. Sind bereits Quittungen vorhanden, erhält der nächste erfolgreiche Kauf die höchste gefundene Buchungsnummer plus eins.
- Die Quittung enthält Ticketkategorien, Mengen, Einzelpreise, Positionsbeträge, gewährte Rabatte und den Gesamtbetrag.

---

#### US-11: Enthaltene Mehrwertsteuer ausweisen

Als *Kassierer* möchte ich die im Endbetrag enthaltene MWST auf der Quittung und in der Konsole sehen, damit ich dem Kunden die Zusammensetzung das Betrags erklären kann.

**Akzeptanzkriterien**
- Das Programm rechnet die enthaltene MWST mit dem Projektsatz von 8,1% aus dem Endbetrag nach Rabatten heraus.
- Bei einem Endbetrag von CHF 36.00 zeigt das Programm CHF 2.70 enthaltene MWST auf der Quittung und in der Konsole an.

---

#### US-12: Tagesabschluss anzeigen

Als *Kinobetreiber* möchte ich die Anzahl verkaufter Tickets und den Umsatz für ein ausgewähltes Kaufdatum sehen, damit ich die Tagesverkäufe nachvollziehen kann. 

*Akzeptanzkriterien*

- Das Kaufdatum wird im Format 'JJJJ-MM-TT' eingeben.
- Das Programm liest die Quittungen im aktuellen Arbeitsordner und summiert die Ticketanzahl und den Umsatz der Belege mit dem gewählten Kaufdatum.
- Enthalten zwei Belege am gewählten Datum zusammen 5 Tickets und CHF 60.00 Umsatz, zeigt die Konsole genau diese Werte. Belege anderer Tage werden nicht mitgezählt.

---

## ✅ Projektanforderungen

Die Anwendung erfüllt die drei Pflichtkriterien der Projektrichtlinien:

1. Interaktive App (Eingaben über die Konsole)
2. Datenvalidierung (Eingaben auf Datentyp und Format prüfen)
3. Dateiverarbeitung (Daten aus Dateien lesen und in Dateien schreiben)

---

### 1. Interaktive App (Konsoleneingabe)
 
Das Programm wird über das Hauptmenü in `main.py` bedient. Über dem Menü steht immer der aktuelle Warenkorb mit dem Zwischenstand (bei leerem Warenkorb: `Warenkorb: leer`):
 
```
=== CinemaDesk ===
Warenkorb: Erw. 2 | Stud. 1 | Kind 2
Zwischenstand: CHF 45.90
1. Tickets buchen
2. Warenkorb anzeigen
3. Position entfernen
4. Kauf abschliessen
5. Tagesabschluss
6. Programmverwaltung
7. Beenden
Auswahl:
```
 
| Menüpunkt | Was passiert | Funktion |
|---|---|---|
| 1. Tickets buchen | Vorstellung wählen, Anzahl Erwachsene, Studierende und Kinder eingeben | `booking.book_tickets` |
| 2. Warenkorb anzeigen | alle Positionen mit Einzelpreis und Positionsbetrag | `booking.show_cart` |
| 3. Position entfernen | eine Position über ihre Nummer löschen | `booking.remove_from_cart` |
| 4. Kauf abschliessen | Warenkorb, Promo-Code, Preisübersicht, Bestätigung, Quittung | `finish_purchase.finish_purchase` |
| 5. Tagesabschluss | Tickets und Umsatz eines Datums | `export.show_daily_report` |
| 6. Programmverwaltung | neue Vorstellung erfassen | `catalog.admin_menu` |
| 7. Beenden | Programm beenden | – |
 
---

### 2. Datenvalidierung

Ungültige Eingaben führen nicht zum Absturz. Das Programm meldet den Fehler und fragt erneut oder bricht den Schritt ab.

| Eingabe | Prüfung | Modul |
|---|---|---|
| Menüauswahl | nur 1 bis 7, sonst „Ungueltige Auswahl.“ | `main.py` |
| Vorstellung | ganze Zahl von 1 bis zur Anzahl Vorstellungen | `booking.py` |
| Anzahl Tickets | ganze Zahl, nicht negativ, nicht mehr als freie Plätze; bei 0 Tickets „Keine Tickets gewählt.“ | `booking.py` |
| Positionsnummer | ganze Zahl einer vorhandenen Position | `booking.py` |
| Promo-Code | nur Codes aus `promo_codes.txt` oder Enter für keinen Code | `pricing.py` |
| Kaufbestätigung | nur „ja“ oder „nein“ | `finish_purchase.py` |
| Kauf mit leerem Warenkorb | Meldung „Der Warenkorb ist leer.“, nichts wird gespeichert | `finish_purchase.py` |
| Zeilen in `movies.txt` | fehlerhafte oder unvollständige Zeilen werden mit Zeilennummer gemeldet und übersprungen, z. B. falsche Feldanzahl, Uhrzeit nicht im Format HH:MM, Saal nicht 1 bis 5, falsches Format für den Saal (Säle 1–3 nur 2D, Säle 4–5 nur 3D), nicht genau 50 Sitzplätze | `catalog.py` |
| Neue Vorstellung | dieselben Prüfungen wie beim Laden; eine ID darf nur einmal vorkommen | `catalog.py` |
| Datum im Tagesabschluss | wird nicht auf das Format geprüft; ein ungültiges Datum ergibt 0 Tickets und CHF 0.00 | `export.py` |

---

### 3. Dateiverarbeitung

| Datei | Lesen / Schreiben | Modul | Inhalt |
|---|---|---|---|
| `movies.txt` | lesen, neue Zeilen anhängen | `catalog.py` | eine Vorstellung pro Zeile |
| `promo_codes.txt` | lesen | `pricing.py` | ein gültiger Promo-Code pro Zeile |
| `JJJJ-MM-TT_Receipt_NNNN.txt` | schreiben und lesen | `export.py` | eine Quittung pro Kauf |

**`movies.txt`**: eine Vorstellung pro Zeile, Felder mit `;` getrennt (ID; Titel; Saal; Startzeit; Format; Basispreis; Sitzplätze; bereits verkauft). Alle Vorstellungen stehen in der Tabelle unter „User Stories“.
```
V001;Avatar;4;20:00;3D;18.50;50;20
```

**`promo_codes.txt`**
```
KINO10
WINTER10
```

**Quittung**, z. B. `2026-12-02_Receipt_0001.txt`:
```
CinemaDesk - Quittung
Buchungsnummer: 0001
Kaufdatum: 2026-12-02

V002 |  2 x Erwachsener à CHF 12.00 = CHF 24.00
V002 |  1 x Student à CHF 10.20 = CHF 10.20
 Studentenrabatt: 15% bereits enthalten
V002 |  2 x Kind à CHF 8.40 = CHF 16.80
 Kinderrabatt: 30% bereits enthalten

Anzahl Tickets: 5
Zwischensumme: CHF 51.00
Gruppenrabatt: -CHF 5.10
Promo-Rabatt: - CHF 4.59
Gesamtbetrag: CHF 41.31
Enthaltene MWST 8.1%: CHF 3.10
```

Die Quittungen werden auch gelesen:
- ihre Dateinamen für die nächste Buchungsnummer
- ihr Inhalt für den Tagesabschluss (Kaufdatum, Anzahl Tickets, Gesamtbetrag)
- beim Programmstart, damit die verkauften Plätze nach einem Neustart stimmen (`finish_purchase.add_saved_sales`)

Fehlt eine Datei, stürzt das Programm nicht ab: Ohne `movies.txt` erscheint eine Meldung und es gibt keine Vorstellungen, ohne `promo_codes.txt` gibt es keine gültigen Codes. Kann eine Quittung nicht gespeichert werden, bleibt der Warenkorb erhalten.

---

## ⚙️ Umsetzung

### Technologie
- Python 3, entwickelt in VS Code bzw. GitHub Codespaces
- keine externen Bibliotheken, nur Module der Python-Standardbibliothek:
	- `datetime`: Uhrzeit der Vorstellungen prüfen (`catalog.py`), Kaufdatum der Quittung (`export.py`)
	- `pathlib`: Pfad zu `movies.txt` (`catalog.py`), Quittungen finden und speichern (`export.py`)
	- `math.isfinite`: Basispreis prüfen (`catalog.py`)
	- `tempfile`: temporärer Ordner für den Quittungstest (`test_export.py`)

### 📂 Projektstruktur
```text
CinemaDesk---Kinoticket-System/
├── main.py              # Hauptmenü, startet das Programm
├── catalog.py           # Vorstellungen laden, prüfen und erfassen (US-01 bis US-03)
├── booking.py           # Vorstellungen anzeigen, Warenkorb (US-04 bis US-06)
├── pricing.py           # Ticketpreis, Gruppenrabatt, Promo-Code (US-07 bis US-09)
├── finish_purchase.py   # Kaufabschluss, verkaufte Plätze nach Neustart
├── export.py            # Quittung, MWST, Tagesabschluss (US-10 bis US-12)
├── movies.txt           # Vorstellungen (Eingabe- und Ausgabedatei)
├── promo_codes.txt      # gültige Promo-Codes (Eingabedatei)
├── test_pricing.py      # Tests zu pricing.py
├── test_booking.py      # Tests zu booking.py
├── test_export.py       # Tests zu export.py
├── .gitignore           # schliesst u. a. Quittungsdateien vom Upload aus
└── README.md            # Projektdokumentation und User Stories
```

### ▶️ How to Run
1. Repository klonen oder in **GitHub Codespaces** öffnen.
2. Im Projektordner ein **Terminal** öffnen.
3. Programm starten:
	- Windows: `py main.py`
	- macOS, Linux, Codespaces: `python3 main.py`
4. Beispiel für einen Kauf:
	- `1` → Vorstellung `2` → Anzahl Erwachsene `2`, Studierende `1`, Kinder `2`
	- `4` → Promo-Code eingeben (z. B. `KINO10`) oder nur Enter → Preisübersicht → `ja`
	- Die Quittung wird im Projektordner gespeichert.
5. Tests ausführen (Windows `py`, sonst `python3`):
	```bash
	python3 test_pricing.py
	python3 test_booking.py
	python3 test_export.py
	```
 
---

## 👥 Team und Beiträge

| Name | Module und Dateien | User Stories |
|------------|----------------------------------------------|---|
| Armend Selmani | `catalog.py`, `movies.txt` | US-01 bis US-03 |
| Samet Durak | `booking.py`, `test_booking.py` | US-04 bis US-06 |
| Arlind Ziberi | `pricing.py`, `test_pricing.py`, `promo_codes.txt`, `main.py`, `finish_purchase.py` | US-07 bis US-09, Hauptmenü, Kaufabschluss |
| Hasan Gashi | `export.py`, `test_export.py` | US-10 bis US-12 |

Die einzelnen Beiträge sind in den Commits und Pull Requests auf GitHub nachvollziehbar.

---

## 📚 Quellen und Hilfsmittel

- [PizzaRP-Referenzprojekt](https://github.com/Python-Foundations-Programming/PizzaRP-Pizzeria-Reference-Project): Vorlage für den Aufbau dieser Dokumentation
- Unterrichtsfolien und Notebooks Grundlagen Programmieren
- Projektrichtlinien HS26, Bewertungsraster, Designempfehlungen und PEP-8-Kurzleitfaden des Moduls
- Ergänzend wurde KI-Unterstützung bei beim Debugging sowie bei Erklärungen von Codes und der Strukturierung der Dokumentation genutzt.
