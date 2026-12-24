def final_price(price, discount_percent):
    """Return the price after the percentage discount, rounded to 2 decimals."""
    if price < 0:
        raise ValueError("price must not be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return round(price * (100 - discount_percent) / 100, 2)
