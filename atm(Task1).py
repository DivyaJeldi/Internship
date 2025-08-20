class ATM:
    def __init__(self, user_pin, initial_balance=0):
        self.correct_pin = user_pin
        self.balance = initial_balance
        self.transactions = []

    def authenticate(self):
        for attempt in range(3):
            pin = input("Enter your 4-digit PIN: ")
            if not (pin.isdigit() and len(pin) == 4):
                print("Invalid format. Please enter a 4-digit numeric PIN.")
                continue

            if pin == self.correct_pin:
                print("Authentication successful!\n")
                return True
            else:
                print("Incorrect PIN.")
        print("Too many failed attempts. Returning to login.")
        return False

    def show_menu(self):
        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Transaction History")
        print("5. Logout")

    def check_balance(self):
        print(f"Your current balance is: ${self.balance:.2f}")

    def deposit(self):
        try:
            amount = float(input("Enter amount to deposit: $"))
            if amount <= 0:
                print("Invalid deposit amount.")
            else:
                self.balance += amount
                self.transactions.append(f"Deposited ${amount:.2f}")
                print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
        except ValueError:
            print("Please enter a valid number.")

    def withdraw(self):
        try:
            amount = float(input("Enter amount to withdraw: $"))
            if amount <= 0:
                print("Invalid withdrawal amount.")
            elif amount > self.balance:
                print("Insufficient funds.")
            else:
                self.balance -= amount
                self.transactions.append(f"Withdrew ${amount:.2f}")
                print(f"Withdrawn ${amount:.2f}. New balance: ${self.balance:.2f}")
        except ValueError:
            print("Please enter a valid number.")

    def show_transactions(self):
        if not self.transactions:
            print("No transactions yet.")
        else:
            print("\nTransaction History:")
            for idx, t in enumerate(self.transactions, start=1):
                print(f"{idx}. {t}")

    def run(self):
        if not self.authenticate():
            return

        while True:
            self.show_menu()
            choice = input("Choose an option (1-5): ")
            if choice == '1':
                self.check_balance()
            elif choice == '2':
                self.deposit()
            elif choice == '3':
                self.withdraw()
            elif choice == '4':
                self.show_transactions()
            elif choice == '5':
                print("Logging out...")
                break
            else:
                print("Invalid choice. Please select 1-5.")


# ========================
# Run the ATM System
# ========================
if __name__ == "__main__":
    while True:
        print("\n========== Welcome to the Python ATM ==========")
        atm = ATM(user_pin="1234", initial_balance=500.00)
        atm.run()
        again = input("\nWould you like to allow another user to log in? (yes/no): ").strip().lower()
        if again not in ['yes', 'y']:
            print("Thank you for using the ATM. Goodbye!")
            break
