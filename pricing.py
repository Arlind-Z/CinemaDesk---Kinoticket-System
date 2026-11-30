# ---------- User Story 1: Preis pro Ticket ----------

SURCHARGE_3D = 3.00
DISCOUNT_CHILD = 0.30
DISCOUNT_STUDENT = 0.15

CATEGORY_ADULT = "Erwachsener"
CATEGORY_CHILD = "Kind"
CATEGORY_STUDENT = "Student"


def calculate_ticket_price(base_price, category, movie_format):
    """Return the final price of one ticket in CHF."""
    price = base_price

    if movie_format == "3D":
        price = price + SURCHARGE_3D

    if category == CATEGORY_CHILD:
        price = price * (1 - DISCOUNT_CHILD)
    elif category == CATEGORY_STUDENT:
        price = price * (1 - DISCOUNT_STUDENT)

    price = round(price, 2)
    return price


# ---------- User Story 2: Gruppenrabatt ----------

GROUP_MIN_TICKETS = 5
GROUP_DISCOUNT = 0.10


def calculate_line_total(item):
    """Return the price of one cart position (price x quantity)."""
    ticket_price = calculate_ticket_price(item["base_price"],
                                          item["category"],
                                          item["movie_format"])
    line_total = ticket_price * item["quantity"]
    line_total = round(line_total, 2)
    return line_total


def calculate_subtotal(cart):
    """Return the sum of all cart positions."""
    subtotal = 0.0
    for item in cart:
        subtotal = subtotal + calculate_line_total(item)
    subtotal = round(subtotal, 2)
    return subtotal


def count_tickets_per_show(cart):
    """Return a dictionary: show_id -> number of tickets."""
    counts = {}
    for item in cart:
        show_id = item["show_id"]
        if show_id in counts:
            counts[show_id] = counts[show_id] + item["quantity"]
        else:
            counts[show_id] = item["quantity"]
    return counts


def calculate_subtotal_per_show(cart):
    """Return a dictionary: show_id -> subtotal in CHF."""
    subtotals = {}
    for item in cart:
        show_id = item["show_id"]
        line_total = calculate_line_total(item)
        if show_id in subtotals:
            subtotals[show_id] = subtotals[show_id] + line_total
        else:
            subtotals[show_id] = line_total
    return subtotals


def calculate_group_discount(cart):
    """Return the group discount for shows with 5 or more tickets."""
    counts = count_tickets_per_show(cart)
    subtotals = calculate_subtotal_per_show(cart)
    discount = 0.0
    for show_id in counts:
        if counts[show_id] >= GROUP_MIN_TICKETS:
            show_discount = subtotals[show_id] * GROUP_DISCOUNT
            show_discount = round(show_discount, 2)
            discount = discount + show_discount
    discount = round(discount, 2)
    return discount


# ---------- User Story 3: Promo-Code ----------

PROMO_DISCOUNT = 0.10
PROMO_FILE = "promo_codes.txt"


def load_promo_codes(filename):
    """Return a list of all promo codes from the file."""
    codes = []
    try:
        with open(filename, "r", encoding="utf-8") as infile:
            for line in infile:
                code = line.rstrip("\n")
                code = code.strip()
                code = code.upper()
                if code != "":
                    codes.append(code)
    except FileNotFoundError:
        codes = []
    return codes


def is_valid_promo_code(code, valid_codes):
    """Return True if the code is in the list of valid codes."""
    cleaned_code = code.strip()
    cleaned_code = cleaned_code.upper()
    is_valid = cleaned_code in valid_codes
    return is_valid


def calculate_promo_discount(amount):
    """Return the promo discount (10 %) for an amount in CHF."""
    discount = amount * PROMO_DISCOUNT
    discount = round(discount, 2)
    return discount


def ask_promo_code(valid_codes):
    """Ask for a promo code until valid or empty. Return the code."""
    code = input("Promo-Code (Enter = kein Code): ")
    code = code.strip()
    code = code.upper()
    while code != "" and code not in valid_codes:
        print("Ungueltiger Promo-Code. Bitte erneut eingeben.")
        code = input("Promo-Code (Enter = kein Code): ")
        code = code.strip()
        code = code.upper()
    return code


# ---------- Zusammenfassung Quittung (export.py) ----------

def calculate_order_summary(cart, promo_code):
    """Return a dictionary with all amounts of the order in CHF."""
    subtotal = calculate_subtotal(cart)
    group_discount = calculate_group_discount(cart)
    amount_after_group = round(subtotal - group_discount, 2)

    promo_discount = 0.0
    if promo_code != "":
        promo_discount = calculate_promo_discount(amount_after_group)

    total = round(amount_after_group - promo_discount, 2)

    summary = {
        "subtotal": subtotal,
        "group_discount": group_discount,
        "promo_code": promo_code,
        "promo_discount": promo_discount,
        "total": total,
    }
    return summary


# ---------- Uebergabe Warenkorb von booking.py ----------

CATEGORY_NAMES = {
    "E": CATEGORY_ADULT,
    "S": CATEGORY_STUDENT,
    "K": CATEGORY_CHILD,
}


def create_pricing_cart(cart, movies):
    """Return the cart in the format that pricing.py needs."""
    pricing_cart = []
    for item in cart:
        for movie in movies:
            if movie["id"] == item["movie_id"]:
                pricing_item = {
                    "show_id": item["movie_id"],
                    "category": CATEGORY_NAMES[item["category"]],
                    "quantity": item["quantity"],
                    "base_price": movie["base_price"],
                    "movie_format": movie["format"],
                }
                pricing_cart.append(pricing_item)
    return pricing_cart


# ---------- Preise fuer die Anzeige (booking.py) ----------

def calculate_category_prices(movie):
    """Return the ticket prices of one show for E, S and K."""
    prices = {}
    for short_name in CATEGORY_NAMES:
        category = CATEGORY_NAMES[short_name]
        prices[short_name] = calculate_ticket_price(movie["base_price"],
                                                    category,
                                                    movie["format"])
    return prices


# ---------- Preisuebersicht vor dem Kauf ----------

def show_price_overview(summary):
    """Print subtotal, discounts and total of the order."""
    subtotal = summary["subtotal"]
    group_discount = summary["group_discount"]
    promo_code = summary["promo_code"]
    promo_discount = summary["promo_discount"]
    total = summary["total"]

    print("--- Preisuebersicht ---")
    print(f"Zwischensumme: CHF {subtotal:.2f}")
    if group_discount > 0:
        print(f"Gruppenrabatt: - CHF {group_discount:.2f}")
    if promo_discount > 0:
        print(f"Promo-Code {promo_code}: - CHF {promo_discount:.2f}")
    print(f"Endbetrag: CHF {total:.2f}")


# ---------- Warenkorb-Stand im Hauptmenue ----------

def show_cart_status(cart, movies):
    """Print tickets per category and current amount of the cart."""
    if cart == []:
        print("Warenkorb: leer")
    else:
        adults = 0
        students = 0
        children = 0
        for item in cart:
            if item["category"] == "E":
                adults = adults + item["quantity"]
            elif item["category"] == "S":
                students = students + item["quantity"]
            elif item["category"] == "K":
                children = children + item["quantity"]

        pricing_cart = create_pricing_cart(cart, movies)
        summary = calculate_order_summary(pricing_cart, "")
        total = summary["total"]
        print(f"Warenkorb: Erw. {adults} | Stud. {students} | Kind {children}")
        print(f"Zwischenstand: CHF {total:.2f}")
