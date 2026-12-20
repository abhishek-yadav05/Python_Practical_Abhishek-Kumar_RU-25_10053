# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils as bu

# Inventory: code -> {name, price, stock, category}
inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 50, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120.0, "stock": 40, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 350.0, "stock": 25, "category": "Grocery"},
    "P202": {"name": "Cooking Oil 1L", "price": 180.0, "stock": 30, "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P302": {"name": "USB Cable", "price": 249.0, "stock": 35, "category": "Electronics"},
}
promo_categories = {"Electronics", "Grocery"}

cart = []                 # list of (code, qty)
purchased_categories = set()


def show_inventory():
    print(f"\n{'Code':<8}{'Name':<18}{'Price':>9}{'Stock':>7}  Category")
    for code, item in inventory.items():
        print(f"{code:<8}{item['name']:<18}{item['price']:>9.2f}{item['stock']:>7}  {item['category']}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Unknown product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a whole number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available stock: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    purchased_categories.add(inventory[code]["category"])
    print(f"  Added {qty} x {inventory[code]['name']}")


def print_invoice():
    if not cart:
        print("  Cart is empty.")
        return
    now = datetime.datetime.now()
    print("\n" + "=" * 53)
    print(f"{'INVOICE':^53}")
    print(f"Date: {now.strftime('%d-%m-%Y %H:%M:%S')}")
    print("=" * 53)
    print(f"{'Item':<20}{'Qty':>5}{'Price':>12}{'Amount':>14}")
    print("-" * 53)
    subtotal = 0.0
    for code, qty in cart:
        item = inventory[code]
        print(bu.format_line(item["name"], qty, item["price"]))
        subtotal += qty * item["price"]
    rate, discount, gst, total = bu.calculate_totals(subtotal)
    print("-" * 53)
    print(f"{'Subtotal':<39}{subtotal:>14.2f}")
    print(f"{f'Discount ({rate * 100:.0f}%)':<39}{-discount:>14.2f}")
    print(f"{'GST (18%)':<39}{gst:>14.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<39}{math.ceil(total):>14.2f}")
    print("=" * 53)
    print("Categories purchased        :", sorted(purchased_categories))
    print("Promo categories bought     :", sorted(purchased_categories & promo_categories))
    print("Promo categories not bought :", sorted(promo_categories - purchased_categories))
    print("Non-promo categories bought :", sorted(purchased_categories - promo_categories))


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. Print invoice  4. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            show_inventory()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            print_invoice()
        elif choice == "4":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
