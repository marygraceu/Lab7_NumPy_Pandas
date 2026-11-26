# Online Shopping Cart System

print("========================================")
print("       ONLINE SHOPPING CART SYSTEM")
print("========================================")

# Predefined Products
products = {
    1: {"name": "Notebook", "price": 45.00, "stock": 10},
    2: {"name": "Ballpen", "price": 15.00, "stock": 20},
    3: {"name": "Water Bottle", "price": 120.00, "stock": 8},
    4: {"name": "Backpack", "price": 550.00, "stock": 5},
    5: {"name": "Headphones", "price": 350.00, "stock": 6}
}

cart = {}

# Display Products
def display_products():
    print("\n========== AVAILABLE PRODUCTS ==========")

    for number, product in products.items():
        print(f"{number}. {product['name']}")
        print(f"   Price: PHP {product['price']:.2f}")
        print(f"   Stock: {product['stock']}")

# Add Product
def add_product():
    display_products()

    try:
        choice = int(input("\nEnter product number to add: "))

        if choice not in products:
            print("Invalid product selection!")
            return

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        product = products[choice]
        current_quantity = cart.get(choice, 0)

        if current_quantity + quantity > product["stock"]:
            print("Not enough stock available!")
            return

        cart[choice] = current_quantity + quantity

        print(f"{product['name']} successfully added to cart!")

    except ValueError:
        print("Invalid input! Please enter numbers only.")

# Remove Product
def remove_product():
    if not cart:
        print("\nYour cart is empty!")
        return

    display_cart()

    try:
        choice = int(input("\nEnter product number to remove: "))

        if choice not in cart:
            print("Product is not in your cart!")
            return

        quantity = int(input("Enter quantity to remove: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        if quantity > cart[choice]:
            print("You cannot remove more than the quantity in your cart!")
            return

        cart[choice] -= quantity

        if cart[choice] == 0:
            del cart[choice]

        print("Product successfully removed from cart!")

    except ValueError:
        print("Invalid input! Please enter numbers only.")

# Display Cart
def display_cart():
    print("\n========== YOUR SHOPPING CART ==========")

    if not cart:
        print("Your cart is empty.")
        return

    total = 0

    for number, quantity in cart.items():
        product = products[number]
        subtotal = product["price"] * quantity
        total += subtotal

        print(f"\nProduct: {product['name']}")
        print(f"Quantity: {quantity}")
        print(f"Price: PHP {product['price']:.2f}")
        print(f"Subtotal: PHP {subtotal:.2f}")

    print("----------------------------------------")
    print(f"TOTAL PRICE: PHP {total:.2f}")

# Main Menu
while True:
    print("\n========== SHOPPING CART MENU ==========")
    print("1. View Products")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. View Shopping Cart")
    print("5. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        display_products()

    elif choice == "2":
        add_product()

    elif choice == "3":
        remove_product()

    elif choice == "4":
        display_cart()

    elif choice == "5":
        print("\nThank you for shopping!")
        break

    else:
        print("Invalid choice! Please select 1-5.")