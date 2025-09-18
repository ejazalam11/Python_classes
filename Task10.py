# Task 10: Mini Shopping Cart

# Predefined product catalog (dictionary: product -> price)
catalog = {
    "Laptop": 4000,
    "Phone": 3000,
    "Headphones": 500,
    "Keyboard": 800,
    "Mouse": 400
}

# Function to display catalog
def show_catalog():
    print("\nAvailable Products:")
    for product, price in catalog.items():
        print(f"- {product}: Rs.{price}")

# Function to calculate final bill
def calculate_bill(cart):
    total = sum(cart.values())
    discount = 0
    if total > 5000:
        discount = total * 0.10  # 10% discount
        total -= discount
    return total, discount

# Function to save bill into a file
def save_bill(cart, total, discount):
    with open("bill.txt", "w") as file:
        file.write("---- Shopping Bill ----\n")
        for product, price in cart.items():
            file.write(f"{product}: Rs.{price}\n")
        file.write(f"\nDiscount: Rs.{discount:.2f}")
        file.write(f"\nFinal Total: Rs.{total:.2f}\n")
    print("\nBill saved to 'bill.txt' ✅")

# Main program
def shopping_cart():
    cart = {}
    print("Welcome to the Mini Shopping Cart!")
    show_catalog()

    while True:
        item = input("\nEnter a product to add to cart (or type 'done' to finish): ").strip()
        if item.lower() == "done":
            break
        elif item in catalog:
            cart[item] = cart.get(item, 0) + catalog[item]
            print(f"{item} added to cart! ✅")
        else:
            print("❌ Product not found. Please choose from the catalog.")

    if cart:
        total, discount = calculate_bill(cart)

        print("\n---- Final Bill ----")
        for product, price in cart.items():
            print(f"{product}: Rs.{price}")
        print(f"Discount: Rs.{discount:.2f}")
        print(f"Final Total: Rs.{total:.2f}")

        save_bill(cart, total, discount)
    else:
        print("Cart is empty. No bill generated.")

# Run program
shopping_cart()
