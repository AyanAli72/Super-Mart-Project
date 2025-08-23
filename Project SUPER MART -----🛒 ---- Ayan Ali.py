#                           --------(AYAN ALI, ABDULLAH USMANI, SHAYAN)---------
#                                ---------  SUPER MART 🛒 --------
#                             ------Welcome To SuperMart Program-------
#                          ----------Midterm Project - Python-------------
# Topics used (Variables, Loops, Conditions, Functions, Lists, Dictionaries)
#--------------------------------------
# Dictionary to store items with numbers (ID → Name, Price)
#--------------------------------------
items = {
    1: ("apple", 50),
    2: ("banana", 20),
    3: ("milk", 60),
    4: ("bread", 40),
    5: ("eggs", 100),
    6: ("rice", 150),
    7: ("chocolate", 120),
    8: ("cheese", 200),
    9: ("butter", 180),
    10: ("yogurt", 90),
    11: ("chicken", 350),
    12: ("mutton", 900),
    13: ("fish", 500),
    14: ("onion", 40),
    15: ("potato", 30),
    16: ("tomato", 35),
    17: ("carrot", 45),
    18: ("cabbage", 60),
    19: ("sugar", 85),
    20: ("salt", 25),
    21: ("tea", 300),
    22: ("coffee", 450),
    23: ("oil", 320),
    24: ("flour", 250),
    25: ("biscuits", 70),
    26: ("juice", 110),
    27: ("honey", 280),
    28: ("jam", 150),
    29: ("soap", 60),
    30: ("shampoo", 200),
    31: ("toothpaste", 120),
    32: ("toothbrush", 50),
    33: ("detergent", 250),
    34: ("washing_powder", 300),
    35: ("tissue", 90),
    36: ("chips", 50),
    37: ("noodles", 80),
    38: ("spices", 150),
    39: ("water_bottle", 40)
}

# Cart is now a dictionary {item_number: quantity}
cart = {}

# -------------------------------
# Function to display available items
# -------------------------------
def show_items():
    print("\nAvailable Items in SuperMart:")
    for num, (item, price) in items.items():
        print(f"{num}. {item.capitalize()} : Rs.{price}")
    print("-------------------------")

# -------------------------------
# Function to add item with quantity
# -------------------------------
def add_to_cart(item_number, quantity):
    if item_number in items:
        if item_number in cart:
            cart[item_number] += quantity   # increase quantity if already in cart
        else:
            cart[item_number] = quantity
        item_name, price = items[item_number]
        print(f"{quantity} x {item_name.capitalize()} added to cart.")
    else:
        print("❌ Invalid item number! Please choose from the list.")

# -------------------------------
# Function to remove item (with quantity support)
# -------------------------------
def remove_from_cart(item_number, quantity):
    if item_number in cart:
        if quantity >= cart[item_number]:  # remove item completely
            item_name, price = items[item_number]
            del cart[item_number]
            print(f"Removed all {item_name.capitalize()} from cart.")
        else:
            cart[item_number] -= quantity
            item_name, price = items[item_number]
            print(f"Removed {quantity} x {item_name.capitalize()} from cart.")
    else:
        print("❌ Item not found in your cart!")

# -------------------------------
# Function to calculate total price
# -------------------------------
def calculate_total():
    total = 0
    for item_number, qty in cart.items():
        total += items[item_number][1] * qty
    return total

# -------------------------------
# ✅ New Discount Policy
# Above 1000 → 15%
# Above 500  → 10%
# Above 300  → 5%
# Otherwise  → 0%
# -------------------------------
def apply_discount(total):
    discount = 0
    percent = 0
    if total > 1000:
        discount = 0.15 * total
        percent = 15
    elif total > 500:
        discount = 0.10 * total
        percent = 10
    elif total > 300:
        discount = 0.05 * total
        percent = 5
    return discount, percent

# -------------------------------
# Main program (menu-driven)
# -------------------------------
print("===== Welcome to SuperMart - Shopping Cart System =====")

while True:
    print("\nChoose an option:")
    print("1. Show available items")
    print("2. Add item to cart")
    print("3. View cart")
    print("4. Remove item from cart") 
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        show_items()

    elif choice == "2":
        show_items()
        try:
            item_number = int(input("Enter item number to add: "))
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("❌ Quantity must be greater than 0.")
            else:
                add_to_cart(item_number, quantity)
        except ValueError:
            print("❌ Please enter a valid number.")

    elif choice == "3":
        print("\n🛒 Your Cart:")
        if not cart:
            print("Cart is empty.")
        else:
            for item_number, qty in cart.items():
                item_name, price = items[item_number]
                print(f"{item_number}. {item_name.capitalize()} x {qty} = Rs.{price * qty}")

    elif choice == "4":
        print("\n🛒 Remove Item from Cart")
        if not cart:
            print("Your cart is empty! Nothing to remove.")
        else:
            for item_number, qty in cart.items():
                item_name, price = items[item_number]
                print(f"{item_number}. {item_name.capitalize()} x {qty} = Rs.{price * qty}")
            try:
                item_number = int(input("Enter item number to remove: "))
                quantity = int(input("Enter quantity to remove: "))
                if quantity <= 0:
                    print("❌ Quantity must be greater than 0.")
                else:
                    remove_from_cart(item_number, quantity)
            except ValueError:
                print("❌ Please enter a valid number.")

    elif choice == "5":
        print("\n🛒 Checkout at SuperMart")
        if not cart:
            print("Your cart is empty! Nothing to checkout.")
        else:
            for item_number, qty in cart.items():
                item_name, price = items[item_number]
                print(f"{item_number}. {item_name.capitalize()} x {qty} = Rs.{price * qty}")

            total = calculate_total()
            discount, percent = apply_discount(total)
            final_total = total - discount

            print(f"\nTotal: Rs.{total}")
            print(f"Discount Applied ({percent}%): Rs.{discount}")
            print(f"Final Amount to Pay: Rs.{final_total}")
            print("✅ Thank you for shopping at SuperMart!")
        break

    elif choice == "6":
        print("Exiting SuperMart. Goodbye!")
        break

    else:
        print("❌ Invalid choice. Please select again.")

# -------------------------------
# END OF PROGRAM
# -------------------------------

