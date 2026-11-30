import booking
import catalog
import export
import pricing

# ---------- Kauf abschliessen ----------

def update_sold_seats(cart, movies):
    """Add the bought tickets to the sold seats of each show."""
    for item in cart:
        for movie in movies:
            if movie["id"] == item["movie_id"]:
                movie["sold"] = movie["sold"] + item["quantity"]


def finish_purchase(cart, movies, valid_codes):
    """Show cart and prices, ask, save receipt. Return True if saved."""
    if cart == []:
        print("Der Warenkorb ist leer.")
        return False

    booking.show_cart(cart, movies)
    pricing_cart = pricing.create_pricing_cart(cart, movies)
    promo_code = pricing.ask_promo_code(valid_codes)
    summary = pricing.calculate_order_summary(pricing_cart, promo_code)
    pricing.show_price_overview(summary)

    answer = input("Kauf abschliessen? (j/n): ").strip().lower()
    while answer != "j" and answer != "n":
        print("Bitte j oder n eingeben.")
        answer = input("Kauf abschliessen? (j/n): ").strip().lower()
    if answer == "n":
        print("Kauf abgebrochen. Der Warenkorb bleibt erhalten.")
        return False

    booking_number = export.get_next_booking_number()
    filename = export.save_receipt(booking_number, pricing_cart, summary)
    if filename is None:
        print("Kauf nicht abgeschlossen. Der Warenkorb bleibt erhalten.")
        return False

    print(f"Quittung gespeichert: {filename}")
    return True


def show_daily_report():
    """Ask for a date and show tickets and revenue of that day."""
    selected_date = input("Datum (JJJJ-MM-TT): ").strip()
    tickets, revenue = export.calculate_daily_report(selected_date)
    print(f"Tickets: {tickets}")
    print(f"Umsatz: CHF {revenue:.2f}")


# ---------- Hauptprogramm ----------

def main():
    """Show the main menu until the user chooses to quit."""
    movies = catalog.load_movies()
    cart = []
    valid_codes = pricing.load_promo_codes(pricing.PROMO_FILE)

    while True:
        print("\n=== CinemaDesk ===")
        pricing.show_cart_status(cart, movies)
        print("1. Tickets buchen")
        print("2. Warenkorb anzeigen")
        print("3. Position entfernen")
        print("4. Kauf abschliessen (Preisuebersicht und Bestaetigung)")
        print("5. Tagesabschluss")
        print("6. Programmverwaltung")
        print("7. Beenden")
        choice = input("Auswahl: ").strip()

        if choice == "1":
            booking.book_tickets(movies, cart)
            booking.show_cart(cart, movies)
        elif choice == "2":
            booking.show_cart(cart, movies)
        elif choice == "3":
            booking.remove_from_cart(cart)
        elif choice == "4":
            if finish_purchase(cart, movies, valid_codes):
                update_sold_seats(cart, movies)
                cart = []
        elif choice == "5":
            show_daily_report()
        elif choice == "6":
            catalog.admin_menu(movies)
        elif choice == "7":
            print("Arrivederci")
            break
        else:
            print("Ungueltige Auswahl.")


if __name__ == "__main__":
    main()
