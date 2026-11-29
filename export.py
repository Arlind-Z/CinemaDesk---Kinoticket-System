from datetime import date
from pathlib import Path

import pricing 

TAX_RATE = 0.081  # MWST von 8,1% für die Schweiz


def get_next_booking_number(folder='.'):
    nums = []

    for receipt in Path(folder).glob("Receipt *.txt"):
        number_text = receipt.stem.removeprefix("Receipt ")
        if receipt.is_file() and number_text.isdecimal():
            nums.append(int(number_text))

    return max(nums, default=0) + 1  # Gibt die nächste Buchungsnummer zurück, die um 1 höher ist als die höchste gefundene Nummer

def format_chf(amount):
    """Formatiert einen Betrag in Schweizer Franken (CHF) mit zwei Dezimalstellen."""
    return f"CHF {amount:.2f}"  # Gibt den Betrag als String mit zwei Dezimalstellen und "CHF" zurück.

def save_receipt(booking_number, cart, summary):
    titel = "CinemaDesk - Quittung"  # Titel der Quittung
    filename = f"Receipt {booking_number}.txt"  # Erstellt den Dateinamen der Buchungsnummer.
    purchase_date = date.today().isoformat() # Gibt das heutige Datum im ISO-Format zurück (YYYY-MM-DD)
    lines = [
        titel,
        f"Buchungsnummer: {booking_number}",
        f"Kaufdatum: {purchase_date}", 
        "",
    ]

    ticket_count = 0 # Zählt die Gesamtanzahl der Tickets im Warenkorb
    for item in cart:
        quantity = item["quantity"]  # Anzahl der Tickets
        ticket_count = ticket_count + quantity  # Addiert die Anzahl der Tickets zur Gesamtanzahl
        show_id = item["show_id"]  # ID der Vorstellung
        category = item["category"]  # Kategorie des Tickets

        unit_price = pricing.calculate_ticket_price(
            item["base_price"],
            category,
            item["movie_format"],
        )
        line_total = pricing.calculate_line_total(item) # Berechnet den Gesamtpreis für die Zeile (Anzahl * Einzelpreis)

        lines.append(
            f"{show_id} |  {quantity} x {category} "
            f"à {format_chf(unit_price)} = {format_chf(line_total)}"
        )  # Fügt die Zeile mit den Ticketdetails hinzu

    lines.append("")  # Fügt eine leere Zeile hinzu
    lines.append(f"Anzahl Tickets: {ticket_count}")  # Fügt die Gesamtanzahl der Tickets hinzu
    lines.append(f"Gesamtbetrag: {format_chf(summary['total'])}")  # Fügt die Gesamtbetrag-Zeile hinzu

    tax_amount = calculate_tax(summary['total'], TAX_RATE) # Berechnet den Steuerbetrag basierend auf dem Gesamtbetrag und dem Steuersatz
    tax_line = f"Enthaltene MWST: {format_chf(tax_amount)}"  # Erstellt die Zeile für die enthaltene Mehrwertsteuer
    lines.append(tax_line)  # Fügt die Steuerzeile hinzu

    try:
        with open(filename, "x", encoding="utf-8") as receipt:
            for line in lines:
                receipt.write(line + "\n")  # Schreibt jede Zeile in die Datei
    except OSError as error:
        print(f"Quittung konnte nicht gespeichert werden: {error}")
        return None

    print(f"Gesamtbetrag: {format_chf(summary['total'])}")  # Gibt den Gesamtbetrag auf der Konsole aus
    print(tax_line)  # Gibt die Steuerzeile auf der Konsole aus
    return filename  # Gibt den Dateinamen der gespeicherten Quittung zurück

def calculate_tax(total, tax_rate):
    """Berechnet die Steuer für einen gegebenen Betrag."""
    net_amount = total / (1 + tax_rate)  # Berechnet den Nettobetrag vor Steuern
    tax_amount = total - net_amount  # Berechnet den Steuerbetrag
    return round(tax_amount, 2)  # Gibt den Steuerbetrag auf zwei Dezimalstellen gerundet zurück.

def calculate_daily_report(selected_date, folder="."): 
    total_tickets = 0  # Zählt die Gesamtanzahl der Tickets für den ausgewählten Tag
    total_revenue = 0.0  # Zählt den Gesamtumsatz für den ausgewählten Tag

    for path in Path(folder).glob("Receipt *.txt"):
        purchase_date = None  # Initialisiert das Kaufdatum
        ticket_count = None  # Initialisiert die Anzahl der Tickets
        purchase_total = None  # Initialisiert den Gesamtbetrag

        with open(path, "r", encoding="utf-8") as receipt:
            for line in receipt:
                if line.startswith("Kaufdatum:"):
                    purchase_date = line.removeprefix("Kaufdatum: ").strip()  # Extrahiert das Kaufdatum aus der Zeile
                elif line.startswith("Anzahl Tickets:"):  # Extrahiert die Anzahl der Tickets aus der Zeile
                    ticket_count = int(
                        line.removeprefix("Anzahl Tickets: ").strip()
                    )
                elif line.startswith("Gesamtbetrag: CHF "):  # Extrahiert den Gesamtbetrag aus der Zeile
                    purchase_total = float(
                        line.removeprefix("Gesamtbetrag: CHF ").strip()
                    )

        if (
            purchase_date == selected_date  # Überprüft, ob das Kaufdatum mit dem ausgewählten Datum übereinstimmt
            and ticket_count is not None  # Überprüft, ob die Anzahl der Tickets gültig ist
            and purchase_total is not None  # Überprüft, ob der Gesamtbetrag gültig ist
        ):
            total_tickets = ticket_count + total_tickets  # Addiert die Anzahl der Tickets zum Gesamtzähler  
            total_revenue = purchase_total + total_revenue  # Addiert den Gesamtbetrag zum Gesamtumsatz

    return total_tickets, round(total_revenue, 2)  # Gibt die Gesamtanzahl der Tickets und den Gesamtumsatz für den ausgewählten Tag zurück    
