# CinemaDesk – Kinoticket-Buchungssystem
---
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
 
---
#### US-01: Show the pizza menu

**As a** customer, **I want** to see a numbered list of all available pizzas with their size and price, **so that** I can decide what to order.

**Acceptance criteria**
- The menu is displayed when the staff member selects option `1` ("Show menu") in the main menu.
- The menu is also displayed automatically before a new order is started (option `2`).
- Each pizza is shown on its own line in the format `<No>. <Name> (<Size>) - CHF <Price>`, e.g., `1. Margherita (Medium) - CHF 12.50`.
- The numbering starts at `1` and follows the order of the lines in `menu.txt`.
- All prices are displayed with exactly two decimal places.
- *Given* `menu.txt` contains the five pizzas listed above, *when* the menu is displayed, *then* exactly five numbered lines are shown, from `1. Margherita (Medium) - CHF 12.50` to `5. Diavola (Large) - CHF 17.50`.

---

#### US-02: Maintain the menu in a file

**As an** owner, **I want** the menu to be read from the text file `menu.txt`, **so that** I can change pizzas and prices without changing the program code.

**Acceptance criteria**
- The application reads `menu.txt` at startup.
- Each line has the format `Name;Size;Price` (three fields separated by `;`), e.g., `Margherita;Medium;12.50`.
- *Given* the owner adds the line `Quattro Formaggi;Large;18.00` to `menu.txt`, *when* the application is restarted and the menu is displayed, *then* `6. Quattro Formaggi (Large) - CHF 18.00` appears as the last line of the menu.
- *Given* `menu.txt` contains the line `Calzone;Large;abc`, *when* the menu is loaded, *then* the warning `⚠️ Skipping invalid line: Calzone;Large;abc` is displayed, the line is not added to the menu, and all valid lines are still loaded.
- *Given* a line in `menu.txt` does not contain exactly three fields (e.g., `Marinara;Small`), *when* the menu is loaded, *then* that line is not added to the menu and the application does not crash.
- *Given* `menu.txt` does not exist, *when* the application starts, *then* a new `menu.txt` is created containing the three starter pizzas Margherita (Medium, 12.50), Salami (Large, 15.00), and Funghi (Small, 9.00), and these three pizzas are displayed in the menu.

---

#### US-03: Order pizzas with a quantity

**As a** customer, **I want** to order several pieces of the same pizza and see the total price for each item, **so that** I know how much each item of my order costs.

**Acceptance criteria**
- The staff member selects a pizza by entering its menu number.
- After selecting a pizza, the staff member enters a quantity (a whole number).
- Each selected pizza has a unit price taken from the menu.
- The system multiplies the unit price by the quantity to calculate the item total.
- The item total is displayed with two decimal places, e.g., `2x Margherita (Medium) - CHF 25.00`.
- *Given* a pizza with a unit price of CHF 12.50 and a quantity of 2, *when* the item total is calculated, *then* the result is CHF 25.00.
- *Given* a pizza with a unit price of CHF 17.50 and a quantity of 3, *when* the item total is calculated, *then* the result is CHF 52.50.
- *Given* a quantity of 0 or smaller (e.g., `0` or `-2`), *when* the item total is calculated, *then* the result is always CHF 0.00 (the calculation never returns a negative amount).
- Entering `done` instead of a pizza number finishes the order.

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


**Use cases:**
- Show Menu (from `menu.txt`)
- Create Order (choose pizzas)
- Show Current Order and Total
- Print Invoice (to `invoice_xxx.txt`)

---

## ✅ Project Requirements

Each app must meet the following three criteria in order to be accepted (see also the official project guidelines PDF on Moodle):

1. Interactive app (console input)
2. Data validation (input checking)
3. File processing (read/write)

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


### 2. Data Validation

The application validates all user input to ensure data integrity and a smooth user experience. This is implemented in `main-invoice.py` as follows:

- **Menu selection:** When the user enters a pizza number, the program checks if the input is a digit and within the valid menu range:
	```python
	if not choice.isdigit() or not (1 <= int(choice) <= len(menu)):
			print("⚠️ Invalid choice.")
			continue
	```
	This ensures only valid menu items can be ordered.

- **Quantity input:** After a pizza is selected, the program asks for the quantity until a whole number of at least 1 is entered:
	```python
	if not quantity.isdigit() or int(quantity) < 1:
			print("⚠️ Invalid quantity.")
			continue
	```
	This rejects `0`, negative numbers, decimal numbers, and text.

- **Menu file validation:** When reading the menu file, the program checks for valid price values and skips invalid lines:
	```python
	try:
			menu.append({"name": name, "size": size, "price": float(price)})
	except ValueError:
			print(f"⚠️ Skipping invalid line: {line.strip()}")
	```

- **Main menu options:** The main menu checks for valid options and handles invalid choices gracefully:
	```python
	else:
			print("⚠️ Invalid choice.")
	```

These checks prevent crashes and guide the user to provide correct input, matching the validation requirements described in the project guidelines.

---

---


### 3. File Processing

The application reads and writes data using files:

- **Input file:** `menu.txt` — Contains the pizza menu, one item per line in the format `PizzaName;Size;Price`.
	- Example:
		```
		Margherita;Medium;12.50
		Salami;Large;15.00
		Funghi;Small;9.00
		```
	- The application reads this file at startup to display available pizzas.

- **Output file:** `invoice_001.txt` (and similar) — Generated when an order is completed. Contains a summary of the order, including items, quantities, prices, discounts, and totals.
	- Example:
		```
		🍕 PIZZA RP INVOICE
		---------------------
		3x Diavola (Large) - CHF 52.50
		---------------------
		Discount: 10% discount (-CHF 5.25)
		TOTAL: CHF 47.25
		```
		- The output file serves as a record for both the user and the pizzeria, ensuring accuracy and transparency.

## ⚙️ Implementation

### Technology
- Python 3.x
- Environment: GitHub Codespaces
- No external libraries

### 📂 Repository Structure
```text
PizzaRP/
├── main.py             # main program logic (console application)
├── menu.txt            # pizza menu (input data file)
├── invoice_001.txt     # example of a generated invoice (output file)
├── docs/               # optional screenshots or project documentation
└── README.md           # project description and milestones
```

### How to Run
> 🚧 Adjust if needed.
1. Open the repository in **GitHub Codespaces**
2. Open the **Terminal**
3. Run:
	```bash
	python3 main.py
	```

### Libraries Used

- `os`: Used for file and path operations, such as checking if the menu file exists and creating new files.
- `glob`: Used to find all invoice files matching a pattern (e.g., `invoice_*.txt`) to determine the next invoice number.

These libraries are part of the Python standard library, so no external installation is required. They were chosen for their simplicity and effectiveness in handling file management tasks in a console application.


## 👥 Team & Contributions

> 🚧 Fill in the names of all team members and describe their individual contributions below. Each student should be responsible for at least one part of the project.

| Name       | Contribution                                 |
|------------|----------------------------------------------|
| Student A  | Menu reading (file input) and displaying menu|
| Student B  | Order logic and data validation              |
| Student C  | Invoice generation (file output) and slides  |
