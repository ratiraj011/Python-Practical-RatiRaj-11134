# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 02
# QUESTION NO : 2.1

import math
import datetime


# Store Inventory using Nested Dictionary
inventory = {
    "P101": {"name": "Rice", "price": 60, "stock": 50, "category": "Grocery"},
    "P102": {"name": "Milk", "price": 30, "stock": 40, "category": "Grocery"},
    "P103": {"name": "Notebook", "price": 80, "stock": 30, "category": "Stationery"},
    "P104": {"name": "Pen", "price": 20, "stock": 100, "category": "Stationery"},
    "P105": {"name": "Headphones", "price": 1200, "stock": 10, "category": "Electronics"},
    "P106": {"name": "Keyboard", "price": 800, "stock": 15, "category": "Electronics"}
}

# Shopping Cart
cart = []

# Promotional Categories
promotional_categories = {"Grocery", "Electronics"}

GST_RATE = 18


# Function to Display Inventory
def display_inventory():
    print("\n========== STORE INVENTORY ==========")
    print(f"{'Code':<10}{'Name':<15}{'Price':<12}{'Stock':<10}")

    for code, details in inventory.items():
        print(f"{code:<10}{details['name']:<15}{details['price']:<12}{details['stock']:<10}")


# Function to Add Product
def add_to_cart():
    display_inventory()

    code = input("\nEnter product code: ").upper()

    if code not in inventory:
        print("Invalid product code!")
        return

    product = inventory[code]

    existing_quantity = sum(
        item["quantity"] for item in cart
        if item["code"] == code
    )

    available_stock = product["stock"] - existing_quantity

    if available_stock <= 0:
        print("Product out of stock!")
        return

    try:
        quantity_input = float(input("Enter quantity: "))

        if not math.isfinite(quantity_input) or not quantity_input.is_integer():
            print("Enter a valid whole number!")
            return

        quantity = int(quantity_input)

        if quantity <= 0:
            print("Quantity must be positive!")
            return

        if quantity > available_stock:
            print("Insufficient stock!")
            return

    except ValueError:
        print("Invalid quantity!")
        return

    cart.append({
        "code": code,
        "name": product["name"],
        "price": product["price"],
        "quantity": quantity,
        "category": product["category"]
    })

    print(product["name"], "added successfully!")


# Function to Display Cart
def display_cart():
    if not cart:
        print("\nCart is empty!")
        return

    print("\n========== SHOPPING CART ==========")

    for item in cart:
        amount = item["price"] * item["quantity"]
        print(item["name"], "| Qty:", item["quantity"], "| Amount:", amount)

    subtotal = calculate_subtotal()
    print("Subtotal: Rs.", subtotal)


# Function to Calculate Subtotal
def calculate_subtotal():
    subtotal = 0

    for item in cart:
        subtotal += item["price"] * item["quantity"]

    return subtotal


# Function to Calculate Discount
def calculate_discount(subtotal):

    if subtotal >= 5000:
        rate = 15
    elif subtotal >= 3000:
        rate = 10
    elif subtotal >= 1000:
        rate = 5
    else:
        rate = 0

    discount = subtotal * rate / 100

    return discount, rate


# Function to Generate Invoice
def generate_invoice():

    if not cart:
        print("\nCart is empty!")
        return

    subtotal = calculate_subtotal()

    discount, discount_rate = calculate_discount(subtotal)

    taxable_amount = subtotal - discount

    gst = taxable_amount * GST_RATE / 100

    grand_total = taxable_amount + gst

    # Set Operations
    purchased_categories = {
        item["category"] for item in cart
    }

    eligible_categories = purchased_categories & promotional_categories

    non_promotional_categories = purchased_categories - promotional_categories

    print("\n========== CATEGORY ANALYSIS ==========")
    print("Purchased Categories:", purchased_categories)
    print("Promotional Categories:", eligible_categories)
    print("Non-Promotional Categories:", non_promotional_categories)

    # Timestamp
    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    # Print Invoice
    print("\n" + "=" * 55)
    print("                 SHOPPING INVOICE")
    print("=" * 55)

    print("Date and Time:", timestamp)
    print("-" * 55)

    print(f"{'Item':<15}{'Qty':<6}{'Price':<10}{'Total':<10}")

    for item in cart:
        total = item["price"] * item["quantity"]

        print(
            f"{item['name']:<15}"
            f"{item['quantity']:<6}"
            f"{item['price']:<10.2f}"
            f"{total:<10.2f}"
        )

    print("-" * 55)
    print(f"Subtotal: Rs. {subtotal:.2f}")
    print(f"Discount ({discount_rate}%): Rs. {discount:.2f}")
    print(f"GST ({GST_RATE}%): Rs. {gst:.2f}")
    print("-" * 55)
    print(f"GRAND TOTAL: Rs. {grand_total:.2f}")
    print("=" * 55)
    print("       THANK YOU FOR SHOPPING!")
    print("=" * 55)

    # Update Inventory
    for item in cart:
        inventory[item["code"]]["stock"] -= item["quantity"]

    cart.clear()

    print("\nInventory updated successfully!")


# Main Menu
while True:

    print("\n========== SHOPPING SYSTEM ==========")
    print("1. View Inventory")
    print("2. Add Product to Cart")
    print("3. View Shopping Cart")
    print("4. Checkout and Generate Invoice")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid numeric choice!")
        continue

    if choice == 1:
        display_inventory()

    elif choice == 2:
        add_to_cart()

    elif choice == 3:
        display_cart()

    elif choice == 4:
        generate_invoice()

    elif choice == 5:
        print("Thank you! Visit Again.")
        break

    else:
        print("Invalid choice! Try again.")