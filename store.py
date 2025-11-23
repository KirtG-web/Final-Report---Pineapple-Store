from catalog import catalog  # import catalog from catalog.py

# Global shopping cart
cart = []

# -----------------------
# Helper functions
# -----------------------
def print_header(text):
    print("--------------")
    print(text)
    print("--------------")

def print_menu():
    print("Menu")
    print("1. View Catalog")
    print("2. Search Product")
    print("3. View Cart")
    print("4. Remove Item from Cart")
    print("Q. Quit")

# -----------------------
# Catalog & Cart Functions
# -----------------------
def print_catalog():
    print_header("- Our Catalog -")
    for prod in catalog:
        print(f"| {prod['id']} | {prod['title']} | ${prod['price']:.2f}")
    answer = input("Type ID to add to cart (N to exit): ").strip()
    if answer.lower() != 'n':
        add_product_to_cart(answer)

def add_product_to_cart(prod_id):
    for prod in catalog:
        if str(prod['id']) == str(prod_id):
            cart.append(prod)
            print(f"{prod['title']} added to your cart.\n")
            return
    print("This item is not in our catalog.\n")

def search_product():
    print_header("- Search Product -")
    search_text = input("Search text: ").lower().strip()
    
    # Collect all matches in a list
    matches = [prod for prod in catalog if search_text in prod['title'].lower()]
    
    if not matches:
        print("Error: Item not found.\n")
        return
    
    # Display all matches
    print("Search results:")
    for prod in matches:
        print(f"| {prod['id']} | {prod['title']} | ${prod['price']:.2f}")
    
    # Ask user which items to add
    while True:
        choice = input("Type the ID of the item to add to cart (N to cancel, or press Enter to finish): ").strip()
        if choice.lower() == 'n' or choice == '':
            break
        if any(str(prod['id']) == choice for prod in matches):
            add_product_to_cart(choice)
        else:
            print("Invalid ID. Please choose from the search results.")

def view_cart():
    print_header("- Your Cart -")
    if not cart:
        print("Your cart is empty.\n")
        return
    
    total = 0
    for idx, prod in enumerate(cart, start=1):
        print(f"{idx}. {prod['title']} - ${prod['price']:.2f}")
        total += prod['price']
    
    print(f"\nTotal: ${total:.2f}\n")

def remove_from_cart():
    view_cart()
    if not cart:
        return
    choice = input("Type the number of the item to remove (N to cancel): ").strip()
    if choice.lower() == 'n':
        return
    if choice.isdigit():
        index = int(choice) - 1
        if 0 <= index < len(cart):
            removed = cart.pop(index)
            print(f"{removed['title']} removed from your cart.\n")
        else:
            print("Invalid item number.\n")
    else:
        print("Invalid input.\n")

# -----------------------
# Main Program Loop
# -----------------------
option = ''
while option.lower() != 'q':
    print_header("Welcome to the Pineapple Store")
    print_menu()
    option = input("Choose an option: ").strip()

    if option == '1':
        print_catalog()
    elif option == '2':
        search_product()
    elif option == '3':
        view_cart()
    elif option == '4':
        remove_from_cart()
    elif option.lower() == 'q':
        print("Goodbye!")
        break
    else:
        print("Error: Invalid Option.\n")
