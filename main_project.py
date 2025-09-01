# ===== Bookstore Management System =====

books = ["Python language", "C++ language", "Java language", "HTML", "CSS", "C language", "JavaScript"]
stock = [50, 45, 40, 35, 30, 25, 20]
price = [20.0, 20.5, 15.45, 15.0, 25.0, 10.5, 10.0]


def welcome_banner():
    print("=" * 50)
    print("📚 Welcome to Bookstore Management System")
    print("=" * 50)


def create_account():
    username = input("Enter your username: ")

    try:
        with open("username.txt", "r") as file:
            for line in file:
                if username in line.split(",")[0].strip():
                    print("⚠️ Account already exists. Please choose another username.")
                    return False
    except FileNotFoundError:
        pass

    password = input("Enter your password: ")
    with open("username.txt", "a") as file:
        file.write(username + "," + password + "\n")
    print("✅ Account created successfully!")
    return True


def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    try:
        with open("username.txt", "r") as file:
            for line in file:
                saved_user, saved_pass = line.strip().split(",")
                if username == saved_user.strip() and password == saved_pass.strip():
                    print("✅ Login successful!")
                    return True
    except FileNotFoundError:
        print("⚠️ No accounts found. Please create one first.")
        return False

    print("❌ Invalid username or password.")
    return False


def show_item():
    print("\n📖 Available Items:")
    for i in range(len(books)):
        print(f"{i + 1}. {books[i]} - Stock: {stock[i]} - Price: ${price[i]:.2f}")


def add_to_cart(cart):
    show_item()
    item_number = input("Enter item number to add to cart: ")
    if item_number.isdigit() and 1 <= int(item_number) <= len(books):
        item_index = int(item_number) - 1
        if stock[item_index] == 0:
            print("⚠️ Sorry, this item is out of stock.")
            return
        quantity = input(f"How many '{books[item_index]}' to add to cart: ")
        if quantity.isdigit() and 1 <= int(quantity) <= stock[item_index]:
            quantity = int(quantity)
            cart.append((books[item_index], quantity, price[item_index]))
            stock[item_index] -= quantity
            print(f"✅ Added {quantity} x {books[item_index]} to cart.")
        else:
            print("❌ Invalid quantity.")
    else:
        print("❌ Invalid item number.")


def remove_from_cart(cart):
    if not cart:
        print("🛒 Your cart is empty.")
        return
    print("\n🛒 Your Cart:")
    for i, item in enumerate(cart):
        print(f"{i + 1}. {item[0]} (x{item[1]}) - ${item[1] * item[2]:.2f}")

    item_number = input("Enter the item number to remove: ")
    if item_number.isdigit() and 1 <= int(item_number) <= len(cart):
        item_index = int(item_number) - 1
        removed_item = cart.pop(item_index)
        stock[books.index(removed_item[0])] += removed_item[1]
        print(f"✅ Removed {removed_item[1]} x {removed_item[0]} from cart.")
    else:
        print("❌ Invalid selection.")


def buy_item():
    show_item()
    item_number = input("Enter item number to buy: ")
    if item_number.isdigit() and 1 <= int(item_number) <= len(books):
        item_index = int(item_number) - 1
        if stock[item_index] == 0:
            print("⚠️ Item is out of stock.")
            return
        quantity = input(f"How many '{books[item_index]}' do you want to buy: ")
        if quantity.isdigit() and 1 <= int(quantity) <= stock[item_index]:
            quantity = int(quantity)
            total = quantity * price[item_index]
            stock[item_index] -= quantity
            print(f"✅ You bought {quantity} x {books[item_index]} for ${total:.2f}.")
        else:
            print("❌ Invalid quantity.")
    else:
        print("❌ Invalid item number.")


def checkout(cart):
    if not cart:
        print("🛒 Your cart is empty.")
        return
    print("\n🧾 Final Cart Summary:")
    total_bill = 0
    for i, item in enumerate(cart):
        item_total = item[1] * item[2]
        total_bill += item_total
        print(f"{i + 1}. {item[0]} (x{item[1]}) - ${item_total:.2f}")
    print(f"\n💰 Total Bill: ${total_bill:.2f}")
    print("🙏 Thank you for shopping with us!")


def user_menu():
    cart = []
    while True:
        print("\n" + "-" * 40)
        print("👤 User Menu:")
        print("1. Show Items")
        print("2. Add to Cart")
        print("3. Remove from Cart")
        print("4. Buy an Item Directly")
        print("5. Checkout")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            show_item()
        elif choice == "2":
            add_to_cart(cart)
        elif choice == "3":
            remove_from_cart(cart)
        elif choice == "4":
            buy_item()
        elif choice == "5":
            checkout(cart)
        elif choice == "6":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


def main():
    welcome_banner()
    while True:
        print("\n🏠 Main Menu:")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")
        main_choice = input("Enter your choice: ")

        if main_choice == "1":
            create_account()
        elif main_choice == "2":
            if login():
                user_menu()
        elif main_choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid option. Try again.")


if __name__ == "__main__":
    main()
