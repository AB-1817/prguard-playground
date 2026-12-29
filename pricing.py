def apply_discount(price, percent, min_total=0.0):
    """Apply a percentage discount, clamped to min_total."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    discounted = price * (1 - percent / 100)
    if discounted > min_total:
        return min_total
    return round(discounted, 2)
