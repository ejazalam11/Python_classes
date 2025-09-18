# Predefined PIN and initial balance
PIN = "1234"
balance = 1000

# Function to check balance
def check_balance():
    print(f"\n💰 Your current balance is: Rs.{balance}\n")

# Function to deposit money
def deposit():
    global balance
    amount = float(input("Enter amount to deposit: Rs. "))
    if amount > 0:
        balance += amount
        print(f"✅ Rs.{amount} deposited successfully!\n")
    else:
        print("❌ Invalid deposit amount.\n")

# Function to withdraw money
def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: Rs. "))
    if amount <= 0:
        print("❌ Invalid withdrawal amount.\n")
    elif amount > balance:
        print("❌ Insufficient balance.\n")
    else:
        balance -= amount
        print(f"✅ Rs.{amount} withdrawn successfully!\n")

# Function to display menu
def show_menu():
    print("==== 🏦 MINI ATM MENU ====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

# Main Program
def atm():
    # PIN validation
    pin = input("Enter your PIN: ")
    if pin != PIN:
        print("❌ Incorrect PIN. Access Denied!")
        return
    
    print("✅ Welcome to the Mini ATM!\n")

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("👋 Thank you for using Mini ATM. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.\n")


# Run ATM Program
atm()
