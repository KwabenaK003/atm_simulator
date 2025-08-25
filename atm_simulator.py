# A simple ATM simulator

# Global variables for account management
balance = 1000
transaction_history = []

def check_balance():
    """Prints the current account balance."""
    print(f"Your current balance is: ${balance:.2f}")

def deposit():
    """Handles deposits to the account."""
    global balance
    try:
        amount = float(input("Enter amount to deposit: $"))
        if amount <= 0:
            print("Deposit amount must be positive.")
        else:
            balance += amount
            transaction = {"type": "deposit", "amount": amount}
            transaction_history.append(transaction)
            print(f"Successfully deposited ${amount:.2f}.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def withdraw():
    """Handles withdrawals from the account."""
    global balance
    try:
        amount = float(input("Enter amount to withdraw: $"))
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > balance:
            print("Insufficient funds.")
        else:
            balance -= amount
            transaction = {"type": "withdrawal", "amount": amount}
            transaction_history.append(transaction)
            print(f"Successfully withdrew ${amount:.2f}.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    

def show_transaction_history():
    """Displays the full transaction history."""
    if not transaction_history:
        print("No transactions yet.")
        return

    print("\n--- TRANSACTION HISTORY ---")
    for transaction in transaction_history:
        print(f"Type: {transaction['type'].capitalize()}, Amount: ${transaction['amount']:.2f}")


print("\nWelcome to KKB_Official's ATM!")

def main_menu():
    """Displays the main menu and handles user choices."""
    while True:
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Please choose an option (1-5): ")

        if choice == '1':
            check_balance()
        elif choice == '2':
            deposit()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            show_transaction_history()
        elif choice == '5':
            print("Thank you for using KKB_Official's ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()