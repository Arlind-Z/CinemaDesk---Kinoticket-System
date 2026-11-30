from booking import find_movie, add_to_cart, get_available_seats
from booking import update_sold_seats

movies = [
    {"id": "V001", "title": "Avatar"},
]

assert find_movie(movies, "V001") == movies[0]
assert find_movie(movies, "V999") is None

print("Test für Filmsuche bestanden.")


cart = []

add_to_cart(cart, "V001", "S", 2)

assert cart == [
    {"movie_id": "V001", "category": "S", "quantity": 2},
]

print("Test für das Hinzufügen bestanden.")


movie = {"id": "V001", "capacity": 50, "sold": 20}

assert get_available_seats(movie, []) == 30
assert get_available_seats(movie, cart) == 28

add_to_cart(cart, "V002", "K", 3)
assert get_available_seats(movie, cart) == 28

add_to_cart(cart, "V001", "E", 1)
assert get_available_seats(movie, cart) == 27

print("Test für freie Plätze bestanden.")


sold_movies = [
    {"id": "V001", "capacity": 50, "sold": 20},
    {"id": "V002", "capacity": 50, "sold": 5},
]


purchased_cart = [
    {"movie_id": "V001", "category": "E", "quantity": 2},
    {"movie_id": "V001", "category": "K", "quantity": 1},
]

update_sold_seats(purchased_cart, sold_movies)

assert sold_movies[0]["sold"] == 23
assert sold_movies[1]["sold"] == 5
assert get_available_seats(sold_movies[0], []) == 27

print("Test für verkaufte Plätze bestanden.")