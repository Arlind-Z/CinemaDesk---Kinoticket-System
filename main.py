import booking
import catalog
import export
import finish_purchase
import pricing


# ---------- Hauptprogramm ----------

def main():
    """Show the main menu until the user chooses to quit."""
    movies = catalog.load_movies()
    finish_purchase.add_saved_sales(movies)
    cart = []
    valid_codes = pricing.load_promo_codes(pricing.PROMO_FILE)

    while True:
        print("\n=== CinemaDesk ===")
        pricing.show_cart_status(cart, movies)
        print("1. Tickets buchen")
        print("2. Warenkorb anzeigen")
        print("3. Position entfernen")
        print("4. Kauf abschliessen")
        print("5. Tagesabschluss")
        print("6. Programmverwaltung")
        print("7. Beenden")
        choice = input("Auswahl: ").strip()

        if choice == "1":
            booking.book_tickets(movies, cart)
        elif choice == "2":
            booking.show_cart(cart, movies)
        elif choice == "3":
            booking.remove_from_cart(cart, movies)
        elif choice == "4":
            if finish_purchase.finish_purchase(cart, movies, valid_codes):
                booking.update_sold_seats(cart, movies)
                cart = []
        elif choice == "5":
            export.show_daily_report()
        elif choice == "6":
            catalog.admin_menu(movies)
        elif choice == "7":
            print("Arrivederci")
            break
        else:
            print("Ungueltige Auswahl.")


if __name__ == "__main__":
    main()
