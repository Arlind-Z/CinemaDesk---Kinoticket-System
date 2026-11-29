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
