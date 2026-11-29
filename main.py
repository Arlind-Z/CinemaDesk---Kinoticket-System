import pricing

# ---------- Uebergabe Warenkorb an pricing.py ----------

CATEGORY_NAMES = {
    "E": pricing.CATEGORY_ADULT,
    "S": pricing.CATEGORY_STUDENT,
    "K": pricing.CATEGORY_CHILD,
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
