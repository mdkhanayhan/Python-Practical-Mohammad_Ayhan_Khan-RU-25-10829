# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - helper module (billing_utils.py)

import math

GST_RATE = 18  # percent


def tier_discount(amount):
    """Tiered discount: >= 5000 -> 10%, >= 2000 -> 5%, else 0%.
    Returns (rate, discount_amount)."""
    if amount >= 5000:
        rate = 10
    elif amount >= 2000:
        rate = 5
    else:
        rate = 0
    return rate, round(amount * rate / 100, 2)


def calculate_gst(amount, rate=GST_RATE):
    return round(amount * rate / 100, 2)


def round_up(amount):
    """Round payable amount up to the next whole rupee."""
    return math.ceil(amount)


def format_line(idx, name, qty, price, total):
    return f"{idx:<4}{name:<20}{qty:>5}{price:>12.2f}{total:>14.2f}"
