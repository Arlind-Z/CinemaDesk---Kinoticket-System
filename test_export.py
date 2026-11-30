from datetime import date
from tempfile import TemporaryDirectory

from export import calculate_daily_report, format_chf
from export import get_next_booking_number, save_receipt

cart = [
    {
        "show_id": 2,
        "quantity": 2,
        "category": "Kind",
        "base_price": 15.00,
        "movie_format": "2D",
    },
    {
        "show_id": 2,
        "quantity": 1,
        "category": "Erwachsener",
        "base_price": 15.00,
        "movie_format": "2D",
    },
]

summary = {"total": 36.00}
with TemporaryDirectory() as test_folder:
    booking_number = get_next_booking_number(folder=test_folder)
    filename = save_receipt(booking_number, cart, summary, folder=test_folder)

    if filename is not None:
        print(f"Quittung erfolgreich gespeichert: {filename}")

        today = date.today().isoformat()
        tickets, revenue = calculate_daily_report(today, folder=test_folder)
        print(f"Tickets heute: {tickets}")
        print(f"Umsatz heute: {format_chf(revenue)}") 