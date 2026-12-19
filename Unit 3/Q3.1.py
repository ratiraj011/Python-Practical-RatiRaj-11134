# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 03
# QUESTION NO : 3.1

# BANK ACCOUNT MANAGEMENT SYSTEM USING OOP

class BankAccount:

    # Class variables
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_no, name, balance=0):

        # Static method for account number validation
        if not self.validate_account_number(account_no):
            raise ValueError("Invalid account number!")

        # Protected variable
        self._account_no = account_no

        # Public variable
        self.name = name

        # Private variable
        self.__balance = balance

        # Transaction history
        self.transaction_history = []

        # Update total accounts
        BankAccount.total_accounts += 1

        self.transaction_history.append(
            f"Account created with balance Rs. {balance}"
        )

    # Deposit money
    def deposit(self, amount):

        if amount <= 0:
            print("Deposit amount must be positive.")
            return

        self.__balance += amount

        self.transaction_history.append(
            f"Deposited Rs. {amount:.2f}"
        )

        print("Amount deposited successfully!")
        print("Current Balance: Rs.", self.__balance)

    # Withdraw money with overdraft protection
    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be positive.")

        elif amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")

        else:
            self.__balance -= amount

            self.transaction_history.append(
                f"Withdrawn Rs. {amount:.2f}"
            )

            print("Withdrawal successful!")
            print("Remaining Balance: Rs.", self.__balance)

    # Transfer money between accounts
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Transfer amount must be positive.")
            return

        if amount > self.__balance:
            print("Insufficient balance for transfer.")
            return

        if receiver is self:
            print("Cannot transfer to the same account.")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred Rs. {amount:.2f} to {receiver._account_no}"
        )

        receiver.transaction_history.append(
            f"Received Rs. {amount:.2f} from {self._account_no}"
        )

        print("Transfer successful!")

    # Display account details
    def display_details(self):

        print("\n========== ACCOUNT DETAILS ==========")

        print("Account Number:", self._account_no)
        print("Account Holder:", self.name)
        print("Balance: Rs.", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate, "%")

    # Display transaction history
    def show_transactions(self):

        print("\n========== TRANSACTION HISTORY ==========")

        if not self.transaction_history:
            print("No transactions found.")
            return

        for transaction in self.transaction_history:
            print("-", transaction)

    # Class method to update interest rate
    @classmethod
    def update_interest_rate(cls, new_rate):

        if new_rate < 0:
            print("Interest rate cannot be negative.")
            return

        cls.interest_rate = new_rate

        print("Bank interest rate updated to", cls.interest_rate, "%")

    # Static method to validate account number
    @staticmethod
    def validate_account_number(account_no):

        return (
            isinstance(account_no, str)
            and account_no.isdigit()
            and len(account_no) == 10
        )

    # Class method to display total accounts
    @classmethod
    def show_total_accounts(cls):

        print("Total Bank Accounts:", cls.total_accounts)


# ==========================================
# MAIN PROGRAM - INTERACTIVE CLI
# ==========================================

accounts = {}

while True:

    print("\n========== BANK MANAGEMENT SYSTEM ==========")

    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Display Account Details")
    print("6. View Transaction History")
    print("7. Update Bank Interest Rate")
    print("8. Display Total Accounts")
    print("9. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

    except ValueError:
        print("Please enter a valid numeric choice.")
        continue

    if choice == 1:

        account_no = input("Enter 10-digit Account Number: ")

        if account_no in accounts:
            print("Account number already exists.")
            continue

        name = input("Enter Account Holder Name: ")

        try:
            balance = float(input("Enter Initial Deposit: "))

            if balance < 0:
                print("Initial balance cannot be negative.")
                continue

            account = BankAccount(account_no, name, balance)

            accounts[account_no] = account

            print("Account created successfully!")

        except ValueError as e:
            print(e)

    elif choice == 2:

        account_no = input("Enter Account Number: ")

        if account_no not in accounts:
            print("Account not found!")
            continue

        try:
            amount = float(input("Enter Deposit Amount: "))
            accounts[account_no].deposit(amount)

        except ValueError:
            print("Enter a valid amount.")

    elif choice == 3:

        account_no = input("Enter Account Number: ")

        if account_no not in accounts:
            print("Account not found!")
            continue

        try:
            amount = float(input("Enter Withdrawal Amount: "))
            accounts[account_no].withdraw(amount)

        except ValueError:
            print("Enter a valid amount.")

    elif choice == 4:

        sender_no = input("Enter Sender Account Number: ")
        receiver_no = input("Enter Receiver Account Number: ")

        if sender_no not in accounts or receiver_no not in accounts:
            print("One or both accounts do not exist.")
            continue

        try:
            amount = float(input("Enter Transfer Amount: "))

            accounts[sender_no].transfer(
                accounts[receiver_no], amount
            )

        except ValueError:
            print("Enter a valid amount.")

    elif choice == 5:

        account_no = input("Enter Account Number: ")

        if account_no in accounts:
            accounts[account_no].display_details()
        else:
            print("Account not found!")

    elif choice == 6:

        account_no = input("Enter Account Number: ")

        if account_no in accounts:
            accounts[account_no].show_transactions()
        else:
            print("Account not found!")

    elif choice == 7:

        try:
            new_rate = float(input("Enter New Interest Rate (%): "))

            BankAccount.update_interest_rate(new_rate)

        except ValueError:
            print("Enter a valid interest rate.")

    elif choice == 8:

        BankAccount.show_total_accounts()

    elif choice == 9:

        print("Thank you for using Bank Management System!")
        break

    else:

        print("Invalid choice! Please select between 1 and 9.")