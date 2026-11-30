import pricing

# ---------- User Story 1: Preis pro Ticket ----------

# Basispreis in allen Tests: CHF 15.00

assert pricing.calculate_ticket_price(15.00, "Erwachsener", "2D") == 15.00
assert pricing.calculate_ticket_price(15.00, "Erwachsener", "3D") == 18.00
assert pricing.calculate_ticket_price(15.00, "Kind", "2D") == 10.50
assert pricing.calculate_ticket_price(15.00, "Kind", "3D") == 12.60
assert pricing.calculate_ticket_price(15.00, "Student", "2D") == 12.75
assert pricing.calculate_ticket_price(15.00, "Student", "3D") == 15.30
assert pricing.calculate_ticket_price(0.00, "Kind", "2D") == 0.00

print("Tests User Story 1 bestanden.")

# ---------- User Story 2: Gruppenrabatt ----------

cart_five_children = [
    {"show_id": "V001", "category": "Kind", "quantity": 5,
     "base_price": 15.00, "movie_format": "3D"},
]
assert pricing.calculate_subtotal(cart_five_children) == 63.00
assert pricing.calculate_group_discount(cart_five_children) == 6.30

cart_four = [
    {"show_id": "V001", "category": "Erwachsener", "quantity": 4,
     "base_price": 15.00, "movie_format": "2D"},
]
assert pricing.calculate_group_discount(cart_four) == 0.00

cart_mixed_categories = [
    {"show_id": "V001", "category": "Erwachsener", "quantity": 3,
     "base_price": 15.00, "movie_format": "2D"},
    {"show_id": "V001", "category": "Kind", "quantity": 2,
     "base_price": 15.00, "movie_format": "2D"},
]
assert pricing.calculate_subtotal(cart_mixed_categories) == 66.00
assert pricing.calculate_group_discount(cart_mixed_categories) == 6.60

cart_two_shows = [
    {"show_id": "V001", "category": "Erwachsener", "quantity": 3,
     "base_price": 15.00, "movie_format": "2D"},
    {"show_id": "V002", "category": "Erwachsener", "quantity": 3,
     "base_price": 15.00, "movie_format": "2D"},
]
assert pricing.calculate_group_discount(cart_two_shows) == 0.00

assert pricing.calculate_subtotal([]) == 0.00
assert pricing.calculate_group_discount([]) == 0.00

print("Tests User Story 2 bestanden.")

# ---------- User Story 3: Promo-Code ----------

with open("test_promo_codes.txt", "w", encoding="utf-8") as outfile:
    outfile.write("KINO10\n")
    outfile.write("\n")
    outfile.write("  winter10  \n")

codes = pricing.load_promo_codes("test_promo_codes.txt")
assert codes == ["KINO10", "WINTER10"]
assert pricing.load_promo_codes("gibt_es_nicht.txt") == []

assert pricing.is_valid_promo_code("kino10", codes)
assert pricing.is_valid_promo_code(" KINO10 ", codes)
assert not pricing.is_valid_promo_code("FALSCH", codes)

assert pricing.calculate_promo_discount(56.70) == 5.67

summary = pricing.calculate_order_summary(cart_five_children, "KINO10")
assert summary["subtotal"] == 63.00
assert summary["group_discount"] == 6.30
assert summary["promo_discount"] == 5.67
assert summary["total"] == 51.03

summary = pricing.calculate_order_summary(cart_five_children, "")
assert summary["promo_discount"] == 0.00
assert summary["total"] == 56.70

print("Tests User Story 3 bestanden.")

# ---------- Uebergabe Warenkorb von booking.py ----------

movies = [
    {"id": "V001", "title": "Avatar", "hall": 4, "time": "20:00",
     "format": "3D", "base_price": 15.00, "capacity": 50, "sold": 0},
    {"id": "V002", "title": "Wicked", "hall": 1, "time": "18:00",
     "format": "2D", "base_price": 15.00, "capacity": 50, "sold": 0},
]

cart = [
    {"movie_id": "V001", "category": "K", "quantity": 5},
]

pricing_cart = pricing.create_pricing_cart(cart, movies)
assert pricing_cart == [
    {"show_id": "V001", "category": "Kind", "quantity": 5,
     "base_price": 15.00, "movie_format": "3D"},
]

summary = pricing.calculate_order_summary(pricing_cart, "KINO10")
assert summary["total"] == 51.03

cart = [
    {"movie_id": "V002", "category": "E", "quantity": 1},
    {"movie_id": "V002", "category": "S", "quantity": 2},
]
pricing_cart = pricing.create_pricing_cart(cart, movies)
assert pricing_cart[0]["category"] == "Erwachsener"
assert pricing_cart[1]["category"] == "Student"
assert pricing_cart[1]["movie_format"] == "2D"

assert pricing.create_pricing_cart([], movies) == []

print("Tests Uebergabe Warenkorb bestanden.")

# ---------- Preise fuer die Anzeige (booking.py) ----------

avatar = {"id": "V001", "title": "Avatar", "hall": 4, "time": "20:00",
          "format": "3D", "base_price": 18.50, "capacity": 50, "sold": 20}
prices = pricing.calculate_category_prices(avatar)
assert prices == {"E": 21.50, "S": 18.27, "K": 15.05}

lion_king = {"id": "V002", "title": "Der Koenig der Loewen", "hall": 1,
             "time": "18:00", "format": "2D", "base_price": 12.00,
             "capacity": 50, "sold": 5}
prices = pricing.calculate_category_prices(lion_king)
assert prices == {"E": 12.00, "S": 10.20, "K": 8.40}

print("Tests Preise fuer die Anzeige bestanden.")
