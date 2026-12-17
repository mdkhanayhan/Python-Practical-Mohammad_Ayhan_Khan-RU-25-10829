# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
from datetime import datetime

import billing_utils as bu  # custom helper module

# Nested dictionary inventory: code -> {name, price, stock, category}
inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 50, "category": "Stationery"},
    "P102": {"name": "Gel Pen Pack", "price": 120.0, "stock": 30, "category": "Stationery"},
    "P201": {"name": "Biscuits", "price": 35.0, "stock": 80, "category": "Snacks"},
    "P301": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P302": {"name": "Power Bank", "price": 1299.0, "stock": 8, "category": "Electronics"},
    "P401": {"name": "Water Bottle", "price": 250.0, "stock": 25, "category": "Home"},
}

PROMO_CATEGORIES = {"Stationery", "Snacks"}  # promotional categories
PROMO_EXTRA_DISCOUNT = 5  # percent extra off on promo categories

cart = []  # list of tuples: (code, name, category, price, qty)

print("=" * 60)
print("        MODULAR RETAIL BILLING SYSTEM")
print("=" * 60)
print(f"{'Code':<8}{'Item':<18}{'Price':>10}{'Stock':>8}  Category")
for code, item in inventory.items():
    print(f"{code:<8}{item['name']:<18}{item['price']:>10.2f}{item['stock']:>8}  {item['category']}")

while True:
    code = input("\nEnter item code (or 'done' to finish): ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("  Unknown item code.")
        continue
    item = inventory[code]
    try:
        qty = int(input(f"  Quantity of {item['name']}: "))
    except ValueError:
        print("  Quantity must be a whole number.")
        continue
    if qty <= 0 or qty > item["stock"]:
        print(f"  Invalid quantity (available stock: {item['stock']}).")
        continue
    item["stock"] -= qty
    cart.append((code, item["name"], item["category"], item["price"], qty))
    print(f"  Added {qty} x {item['name']}.")

if not cart:
    print("Cart is empty. Goodbye!")
    raise SystemExit

# ---- Set operations on categories ----
purchased = {c[2] for c in cart}
promo_matched = purchased & PROMO_CATEGORIES
non_promo = purchased - PROMO_CATEGORIES
all_cats = purchased | PROMO_CATEGORIES

# ---- Billing ----
subtotal = 0.0
promo_total = 0.0
lines = []
for idx, (code, name, category, price, qty) in enumerate(cart, start=1):
    line_total = price * qty
    subtotal += line_total
    if category in promo_matched:
        promo_total += round(line_total * PROMO_EXTRA_DISCOUNT / 100, 2)
    lines.append(bu.format_line(idx, name, qty, price, line_total))

after_promo = subtotal - promo_total
tier_rate, tier_disc = bu.tier_discount(after_promo)
taxable = after_promo - tier_disc
gst = bu.calculate_gst(taxable)
grand_total = taxable + gst
payable = bu.round_up(grand_total)

print("\n" + "=" * 60)
print("                    TAX INVOICE")
print(f"      Date/Time: {datetime.now():%d-%m-%Y %H:%M:%S}")
print("=" * 60)
print(f"{'#':<4}{'Item':<20}{'Qty':>5}{'Price':>12}{'Total':>14}")
print("-" * 60)
for line in lines:
    print(line)
print("-" * 60)
print(f"{'Subtotal':<44}{subtotal:>14.2f}")
print(f"{'Promo discount (' + str(PROMO_EXTRA_DISCOUNT) + '% on promo items)':<44}{-promo_total:>14.2f}")
print(f"{'Tier discount (' + str(tier_rate) + '%)':<44}{-tier_disc:>14.2f}")
print(f"{'Taxable amount':<44}{taxable:>14.2f}")
print(f"{'GST (' + str(bu.GST_RATE) + '%)':<44}{gst:>14.2f}")
print(f"{'Round off':<44}{payable - grand_total:>14.2f}")
print("=" * 60)
print(f"{'AMOUNT PAYABLE':<44}{payable:>14.2f}")
print("=" * 60)

print("\nCategory analysis (set operations)")
print("  Unique categories purchased :", sorted(purchased))
print("  Promo categories bought     :", sorted(promo_matched) or "none")
print("  Non-promo categories bought :", sorted(non_promo) or "none")
print("  All categories (union)      :", sorted(all_cats))
print("Thank you for shopping with us!")
