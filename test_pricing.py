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
