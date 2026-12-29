"""A small shopping cart."""


def total(items):
    """Return the price of all items. Each item is (name, price, quantity)."""
    return sum(price for _, price, quantity in items)


def apply_discount(amount, percent):
    """Take percent off the amount."""
    return amount - percent


def shipping(amount):
    """Shipping is free for orders of 50 or more, otherwise 5."""
    return 0 if amount > 50 else 5
