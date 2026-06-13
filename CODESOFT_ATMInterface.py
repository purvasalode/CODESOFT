class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def check_balance(self):
        return self.balance


# ATM Class
class ATM:
    def __init__(self, account):
        self.account = account

    def display_menu(self):
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

    def run(self):
        while True:
            self.display_menu()

            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                print(f"Current Balance: ₹{self.account.check_balance()}")

            elif choice == "2":
                amount = float(input("Enter amount to deposit: ₹"))
                self.account.deposit(amount)

            elif choice == "3":
                amount = float(input("Enter amount to withdraw: ₹"))
                self.account.withdraw(amount)

            elif choice == "4":
                print("Thank you for using the ATM!")
                break

            else:
                print("Invalid choice. Please try again.")


# Main Program
initial_balance = float(input("Enter initial account balance: ₹"))

user_account = BankAccount(initial_balance)
atm = ATM(user_account)

atm.run()