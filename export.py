"""Speichert Cinema-Quittungen und wertet den Tagesumsatz aus."""

from datetime import date
from pathlib import Path

import pricing 

TAX_RATE = 0.081  # MWST von 8,1% für die Schweiz
RECEIPT_PATTERN = "Receipt *.txt"


def get_next_booking_number(folder='.'):
    """Ermittelt die nächste Buchungsnummer im Quittungsordenr."""
    nums = []

    for receipt_path in Path(folder).glob(RECEIPT_PATTERN):
        number_text = receipt_path.stem.removeprefix("Receipt ")
        if receipt_path.is_file() and number_text.isdecimal():
            nums.append(int(number_text))

    # Ohne vorhandene Quittungen startet die Nummerierung bei 1.
    return max(nums, default=0) + 1


def format_chf(amount):
    """Formatiert einen CHF-Betrag mit zwei Dezimalstellen."""
    return f"CHF {amount:.2f}"


def calculate_tax(total, tax_rate):
    """Berechnet die im Gesamtbetrag enthaltene Mehrwertsteuer."""
    net_amount = total / (1 + tax_rate)
    tax_amount = total - net_amount 
    return round(tax_amount, 2)


def save_receipt(booking_number, cart, summary, folder="."):
    """Speichert die Quittung und gibt den Dateinamen zurück."""
    titel = "CinemaDesk - Quittung" 
    filename = f"Receipt {booking_number}.txt"
    path = Path(folder) / filename
    purchase_date = date.today().isoformat()
    lines = [
        titel,
        f"Buchungsnummer: {booking_number}",
        f"Kaufdatum: {purchase_date}", 
        "",
    ]

    ticket_count = 0
    for item in cart:
        quantity = item["quantity"] 
        show_id = item["show_id"] 
        category = item["category"]
        ticket_count += quantity

        unit_price = pricing.calculate_ticket_price(
            item["base_price"],
            category,
            item["movie_format"],
        )
        line_total = pricing.calculate_line_total(item)
        lines.append(
            f"{show_id} |  {quantity} x {category} "
            f"à {format_chf(unit_price)} = {format_chf(line_total)}"
        )

    total = summary["total"]
    total_line = f"Gesamtbetrag: {format_chf(total)}"
    tax_amount = calculate_tax(total, TAX_RATE)
    tax_line = f"Enthaltene MWST: {format_chf(tax_amount)}"

    lines.append("")
    lines.append(f"Anzahl Tickets: {ticket_count}")
    lines.append(total_line)
    lines.append(tax_line)

    try:
        # Der Modus x schützt eine bereits vorhandene Quittung.
        with open(path, "x", encoding="utf-8") as receipt_file:
            for line in lines:
                receipt_file.write(line + "\n")
    except OSError as error:
        print(f"Quittung konnte nicht gespeichert werden: {error}")
        return None

    print(total_line)
    print(tax_line)
    return filename


def calculate_daily_report(selected_date, folder="."):
    """Gibt Ticketzahl und Umsatz für das gewählte Kaufdatum zurück.""" 
    total_tickets = 0
    total_revenue = 0.0

    for receipt_path in Path(folder).glob(RECEIPT_PATTERN):
        # None bedeutet, dass der Wert noch nicht eingelesen wurde.
        purchase_date = None
        ticket_count = None
        purchase_total = None

        try:
            with open(receipt_path, "r", encoding="utf-8") as receipt_file:
                for line in receipt_file:
                    if line.startswith("Kaufdatum:"):
                        date_text = line.removeprefix("Kaufdatum: ")
                        purchase_date = date_text.strip()
                    elif line.startswith("Anzahl Tickets:"):
                        count_text = line.removeprefix("Anzahl Tickets: ")
                        ticket_count = int(count_text.strip())
                    elif line.startswith("Gesamtbetrag: CHF"):
                        total_text = line.removeprefix("Gesamtbetrag: CHF")
                        purchase_total = float(total_text.strip())
        except (OSError, ValueError) as error:
            print(f"Quittung {receipt_path.name} nicht lesbar: {error}")
            continue     
                
        if (
            purchase_date == selected_date
            and ticket_count is not None
            and purchase_total is not None
        ):
            total_tickets += ticket_count 
            total_revenue += purchase_total
  
    return total_tickets, round(total_revenue, 2)
