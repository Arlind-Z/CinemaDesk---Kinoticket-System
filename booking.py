def show_movies(movies, cart):    
    """Zeigt die übergebenen Vorstellungen in der Konsole an."""
    if not movies:
        print("Keine Vorstellungen vorhanden.")
        return

    for movie in movies:
        available_seats = get_available_seats(movie, cart)
        print(
            f"{movie['id']} | {movie['title']} | "
            f"Saal {movie['hall']} | {movie['time']} | "
            f"{movie['format']} | CHF {movie['base_price']:.2f} | "
            f"Freie Plätze: {available_seats}"
        ) 


def find_movie(movies, movie_id):
   """Sucht eine Vorstellung anhand ihrer ID"""
   for movie in movies:
       if movie["id"] == movie_id:
           return movie
   
   return None 


def select_movie(movies):
    """Fragt eine Vorstellungs-ID ab, bis sie gültig ist."""
    if not movies:
        print("Keine Vorstellungen vorhanden.")
        return None

    while True:
        movie_id = input("Vorstellungs-ID eingeben: ").strip().upper()
        selected_movie = find_movie(movies, movie_id)

        if selected_movie is None:
           print("Vorstellung nicht gefunden. Bitte erneut eingeben.")
           continue

        return selected_movie
    

def select_category():
    """Fragt eine gültige Ticketkategorie ab."""
    while True:
        category = input("Kategorie (E/S/K): ").strip().upper()

        if category in ("E", "S", "K"):
           return category

        print("Ungültige Kategorie. Bitte E, S oder K eingeben.")


def select_quantity(available_seats):
    """Fragt eine Ticketanzahl innerhalb der freien Plätze ab."""
    if available_seats < 1:
        print("Keine freien Sitzplätze vorhanden.")
        return None
    
    while True:
        try:
            quantity = int(input("Anzahl Tickets: ").strip())
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue

        if quantity < 1:
            print("Die Anzahl muss mindestens 1 sein.")
            continue

        if quantity > available_seats:
            print(f"Es sind nur {available_seats} Plätze verfügbar.")
            continue

        return quantity
    

def add_to_cart(cart, movie_id, category, quantity):
    """Fügt eine geprüfte Ticketposition zum Warenkorb hinzu."""
    item = {
        "movie_id": movie_id,
        "category": category,
        "quantity": quantity,
    }
    cart.append(item)


def get_available_seats(movie, cart):
    """Berechnet freie Plätze unter Einbezug des Warenkorbs."""
    reserved = 0

    for item in cart:
        if item["movie_id"] == movie["id"]:
            reserved += item["quantity"]

    return movie["capacity"] - movie["sold"] - reserved


def update_sold_seats(cart, movies):
    """Erhöht die verkauften Plätze nach einem erfolgreichen Kauf. """
    for item in cart:
        for movie in movies:
            if movie["id"] == item["movie_id"]:
                movie["sold"] += item["quantity"]


def show_cart(cart, movies):
    """Zeigt die nummerierten Positionen des Warenkorbs an."""
    if not cart:
        print("Der Warenkorb ist leer.")
        return

    print("--- Warenkorb ---")
    for position, item in enumerate(cart, start=1):
        movie = find_movie(movies, item["movie_id"])
        title = movie["title"] if movie is not None else "Unbekannt"
        print(
            f"{position}. {item['movie_id']} | {title} | "
            f"Kategorie: {item['category']} | "
            f"Anzahl: {item['quantity']}"
        )


def remove_from_cart(cart):
    """Entfernt eine Warenkorbposition über ihre Positionsnummer."""
    if not cart:
        print("Der Warenkorb ist leer.")
        return

    while True:
        try: 
            position = int(input("Positionsnummer zum Entfernen: "))
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue

        if position < 1 or position > len(cart):
            print("Ungültige Positionsnummer.")
            continue

        cart.pop(position - 1)
        print("Position entfernt.")
        return
    

def book_tickets(movies, cart):
    """"Fragt Tickets ab und fügt sie zum Warenkorb hinzu."""
    show_movies(movies, cart)
    selected_movie = select_movie(movies)

    if selected_movie is None:
        return

    available_seats = get_available_seats(selected_movie, cart)
    quantity = select_quantity(available_seats)

    if quantity is None:
        return

    category = select_category()
    add_to_cart(cart, selected_movie["id"], category, quantity)
    print("Position zum Warenkorb hinzugefügt.")


if __name__ == "__main__":
    example_movies = [
        {
            "id": "V001",
            "title": "Avatar",
            "hall": 4,
            "time": "20:00",
            "format": "3D",
            "base_price": 18.50,
            "capacity": 50,
            "sold": 20,
        },
        {
            "id": "V002",
            "title": "Der König der Löwen",
            "hall": 1,
            "time": "18:00",
            "format": "2D",
            "base_price": 12.00, 
            "capacity": 50,
            "sold": 5,
        },
     ]
    
    cart = []

    book_tickets(example_movies, cart)
    show_cart(cart, example_movies)  