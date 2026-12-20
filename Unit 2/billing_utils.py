# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - helper module (billing_utils.py)

GST_RATE = 0.18


def discount_rate(subtotal):
    """Tiered discount based on cart subtotal."""
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_totals(subtotal):
    """Return (discount_pct, discount_amount, gst_amount, grand_total)."""
    rate = discount_rate(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = taxable * GST_RATE
    return rate, discount, gst, taxable + gst


def format_line(name, qty, price):
    return f"{name:<20}{qty:>5}{price:>12.2f}{qty * price:>14.2f}"
