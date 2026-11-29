import main
import pricing

# ---------- Uebergabe Warenkorb an pricing.py ----------

movies = [
    {"id": "V001", "title": "Avatar", "hall": 4, "time": "20:00",
     "format": "3D", "base_price": 15.00, "capacity": 50, "sold": 0},
    {"id": "V002", "title": "Wicked", "hall": 1, "time": "18:00",
     "format": "2D", "base_price": 15.00, "capacity": 50, "sold": 0},
]

cart = [
    {"movie_id": "V001", "category": "K", "quantity": 5},
]

pricing_cart = main.create_pricing_cart(cart, movies)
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
pricing_cart = main.create_pricing_cart(cart, movies)
assert pricing_cart[0]["category"] == "Erwachsener"
assert pricing_cart[1]["category"] == "Student"
assert pricing_cart[1]["movie_format"] == "2D"

assert main.create_pricing_cart([], movies) == []

print("Tests main.py bestanden.")
