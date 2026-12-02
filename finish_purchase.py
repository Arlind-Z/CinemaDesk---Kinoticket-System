import booking
import export
import pricing


# ---------- Kauf abschliessen ----------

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

    answer = input("Kauf abschliessen? (ja/nein): ").strip().lower()
    while answer != "ja" and answer != "nein":
        print("Bitte ja oder nein eingeben.")
        answer = input("Kauf abschliessen? (ja/nein): ").strip().lower()
    if answer == "nein":
        print("Kauf abgebrochen. Der Warenkorb bleibt erhalten.")
        return False

    booking_number = export.get_next_booking_number()
    filename = export.save_receipt(booking_number, pricing_cart, summary)
    if filename is None:
        print("Kauf nicht abgeschlossen. Der Warenkorb bleibt erhalten.")
        return False

    print(f"Quittung gespeichert: {filename}")
    return True


# ---------- Verkaufte Plaetze nach Neustart ----------

def add_saved_sales(movies):
    """Add the tickets from saved receipts to the sold seats."""
    sold_tickets = export.count_sold_tickets()
    for movie in movies:
        if movie["id"] in sold_tickets:
            movie["sold"] = movie["sold"] + sold_tickets[movie["id"]]
