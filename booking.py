import pricing


def show_movies(movies, cart):    
    """Zeigt die übergebenen Vorstellungen in der Konsole an."""
    if not movies:
        print("Keine Vorstellungen vorhanden.")
        return

    for number, movie in enumerate(movies, start=1):
        available_seats = get_available_seats(movie, cart)
        prices = pricing.calculate_category_prices(movie)
       
        print(
            f"{number}. {movie['title']} | "
            f"Saal {movie['hall']} | {movie['time']} | "
            f"{movie['format']} | Freie Plätze: {available_seats} | "
        )
        print(
            f"  Erwachsene (E): CHF {prices['E']:.2f} | "
            f"Studierende (S): CHF {prices['S']:.2f} | "
            f"Kinder (K): CHF {prices['K']:.2f}"
        )


def find_movie(movies, movie_id):
    """Sucht eine Vorstellung anhand ihrer ID."""
    for movie in movies:
        if movie["id"] == movie_id:
            return movie

    return None


def select_movie(movies):
    """Fragt eine gültige Auswahlnummer ab."""
    if not movies:
        print("Keine Vorstellungen vorhanden.")
        return None

    while True:
        try:
            number = int(input("Vorstellung auswählen (Nummer): ").strip())
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue

        if number < 1 or number > len(movies):
            print(f"Bitte eine Nummer von 1 bis {len(movies)} eingeben.")
            continue

        return movies[number - 1]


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
    category_names = {
        "E": "Erwachsene",
        "S": "Studierende",
        "K": "Kinder",
    }
    
    if not cart:
        print("Der Warenkorb ist leer.")
        return

    print("--- Warenkorb ---")
    for position, item in enumerate(cart, start=1):
        movie = find_movie(movies, item["movie_id"])
        title = (
            movie["title"] if movie is not None else "Unbekannt"
        )
        category = item["category"]
        category_name = category_names[category]
        prices = pricing.calculate_category_prices(movie)
        unit_price = prices[category]
        line_total = round(unit_price * item["quantity"], 2)
        
        print(
            f"{position}. {item['movie_id']} | {title} | "
            f"Kategorie: {category_name} ({category}) | "
            f"Anzahl: {item['quantity']} | "
            f"Einzelpreis: CHF {unit_price:.2f} | "
            f"Positionsbetrag: CHF {line_total:.2f}"
        )


def remove_from_cart(cart, movies):
    """Entfernt eine Warenkorbposition über ihre Positionsnummer."""
    if not cart:
        print("Der Warenkorb ist leer.")
        return

    show_cart(cart, movies)

    while True:
        try:
            position = int(input("Positionsnummer zum entfernen: "))
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue

        if position < 1 or position > len(cart):
            print("Ungültige Positionsnummer.")
            continue

        cart.pop(position - 1)
        print("Position entfernt.")
        show_cart(cart, movies)
        return


def select_count(label, max_count):
    """Fragt eine Anzahl zwischen 0 und max_count ab."""
    while True:
        try:
            count = int(input(f"Anzahl {label}: ").strip())
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue

        if count < 0:
            print("Die Anzahl darf nicht negativ sein.")
            continue

        if count > max_count:
            print(f"Es sind nur noch {max_count} Plätze frei.")
            continue

        return count


def book_tickets(movies, cart):
    """Fragt Tickets je Kategorie ab und ergänzt den Warenkorb."""
    show_movies(movies, cart)
    selected_movie = select_movie(movies)

    if selected_movie is None:
        return

    available_seats = get_available_seats(selected_movie, cart)
    if available_seats < 1:
        print("Keine freien Plätze vorhanden.")
        return

    print(f"Freie Plätze: {available_seats}")
    adults = select_count("Erwachsene", available_seats)
    students = select_count("Studierende", available_seats - adults)
    children = select_count(
        "Kinder", available_seats - adults - students
    )

    if adults + students + children == 0:
        print("Keine Tickets gewählt.")
        return

    if adults > 0:
        add_to_cart(cart, selected_movie["id"], "E", adults)
    if students > 0:
        add_to_cart(cart, selected_movie["id"], "S", students)
    if children > 0:
        add_to_cart(cart, selected_movie["id"], "K", children)

    print("Tickets zum Warenkorb hinzugefügt.")
    show_cart(cart, movies)
    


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