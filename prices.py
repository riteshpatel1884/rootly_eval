def apply_discount(price, percent):
    if percent < 0 or percent > 100:
        return price
    return price * (1 - percent / 100)
