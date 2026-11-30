"""Speichert Cinema-Quittungen und wertet den Tagesumsatz aus."""

from datetime import date
from pathlib import Path

import pricing 

TAX_RATE = 0.081  # MWST von 8,1% für die Schweiz
RECEIPT_PATTERNS = ("Receipt *.txt", "????-??-??_Receipt_*.txt")

def find_receipts(folder):
    """Findet alle Quittungen im angegebenen Ordner."""
    receipts = []
    for pattern in RECEIPT_PATTERNS:
        for receipt_path in Path(folder).glob(pattern):
            if receipt_path.is_file():
                receipts.append(receipt_path)
    return receipts

def show_daily_report():
    """Fragt  das Kaufdatum und zeigt die Ticketzahl und den Umsatz an diesem Tag an."""
    selected_date = input("Datum (YYYY-MM-DD): ").strip()
    tickets, revenue = calculate_daily_report(selected_date)
    print(f"Tickets: {tickets}")
    print(f"Umsatz: {format_chf(revenue)}")


def get_next_booking_number(folder='.'):
    """Ermittelt die nächste Buchungsnummer im Quittungsordenr."""
    nums = []

    for receipt_path in find_receipts(folder):
        name = receipt_path.stem  # z.B. "2023-10-15_Receipt_0001"
        if name.startswith("Receipt "):
            number_text = name.removeprefix("Receipt ")
        else:
            number_text = name.split("_")[-1]  # z.B. "0001"

        if number_text.isdecimal():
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
    purchase_date = date.today().isoformat()
    filename = f"{purchase_date}_Receipt_{booking_number:04d}.txt"
    path = Path(folder) / filename
    lines = [
        titel,
        f"Buchungsnummer: {booking_number:04d}",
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

        if category == pricing.CATEGORY_CHILD:
            rate = pricing.DISCOUNT_CHILD
            lines.append(f" Kinderrabatt: {rate:.0%} bereits enthalten")
        elif category == pricing.CATEGORY_STUDENT:
            rate = pricing.DISCOUNT_STUDENT
            lines.append(f" Studentenrabatt: {rate:.0%} bereits enthalten")

    total = summary["total"]
    total_line = f"Gesamtbetrag: {format_chf(total)}"
    tax_amount = calculate_tax(total, TAX_RATE)
    tax_line = f"Enthaltene MWST 8.1%: {format_chf(tax_amount)}"

    lines.append("")
    lines.append(f"Anzahl Tickets: {ticket_count}")

    if "subtotal" in summary:
        subtotal = format_chf(summary["subtotal"])
        lines.append(f"Zwischensumme: {subtotal}")

    group_discount = summary.get("group_discount", 0)
    if group_discount > 0:
        lines.append(f"Gruppenrabatt: -{format_chf(group_discount)}")

    promo_discount = summary.get("promo_discount", 0)
    if promo_discount > 0:
        lines.append(f"Promo-Rabatt: - {format_chf(promo_discount)}")
    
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

    for receipt_path in find_receipts(folder):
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

def count_sold_tickets(folder="."):
    """Zählt verkaufte Tickets pro Vorstellung aus den Quittungen."""
    sold_tickets = {}

    for receipt_path in find_receipts(folder):
        with open(receipt_path, "r", encoding="utf-8") as receipt_file:
            for line in receipt_file:
                show_id, separator, ticket_text = line.partition(" | ")
                if not separator:
                    continue  # Überspringe Zeilen ohne '|'

                quantity_text = ticket_text.split(" x ", 1)[0].strip()
                if quantity_text.isdecimal():
                    quantity = int(quantity_text)
                    sold_tickets[show_id] = (
                        sold_tickets.get(show_id, 0) + quantity
                    )

    return sold_tickets