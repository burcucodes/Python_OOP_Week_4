
# Question 5: Customer and Account
# In this exercise, we create Customer and Account classes.
# The Account class uses a Customer object.
# This relationship is called Composition.
# We also practice depositing and withdrawing money.


# Define the Customer class.
class Customer:

    # Initialize customer information.
    def __init__(self, name, surname, tc_identification, phone):
        self.name = name
        self.surname = surname
        self.tc_identification = tc_identification
        self.phone = phone

    # Display customer information.
    def display_information(self):
        print("Customer Information:")
        print("Name:", self.name)
        print("Surname:", self.surname)
        print("TR ID Number:", self.tc_identification)
        print("Phone:", self.phone)


# Define the Account class.
class Account:

    # Initialize the account information.
    # The customer parameter receives a Customer object.
    def __init__(self, customer, account_number, balance):
        self.customer = customer
        self.account_number = account_number
        self.balance = balance

    # Deposit money into the account.
    # The amount must be greater than zero.
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful.")
        else:
            print("Invalid deposit amount.")

    # Withdraw money from the account.
    # Check the balance before completing the transaction.
    def money_check(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")

        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful.")

        else:
            print("Insufficient balance.")

    # Display the account number and current balance.
    def display_balance(self):
        print("Account Number:", self.account_number)
        print("Current Balance:", self.balance)


# Create a Customer object.
# These are example customer details.
customer = Customer("Ali", "Yilmaz", "12345678901", "05551234567")

# Create an Account object.
# Pass the customer object to the Account class.
account = Account(customer, "ACC001", 1000)

# Display customer information.
account.customer.display_information()

print()

# Display the initial account balance.
account.display_balance()

# Deposit 500 into the account.
account.deposit(500)
account.display_balance()

# Withdraw 200 from the account.
account.money_check(200)
account.display_balance()

# Try to withdraw more money than the available balance.
account.money_check(2000)
account.display_balance()


# Expected output:
# Customer Information:
# Name: Ali
# Surname: Yilmaz
# TR ID Number: 12345678901
# Phone: 05551234567
#
# Account Number: ACC001
# Current Balance: 1000
# Deposit successful.
# Account Number: ACC001
# Current Balance: 1500
# Withdrawal successful.
# Account Number: ACC001
# Current Balance: 1300
# Insufficient balance.
# Account Number: ACC001
# Current Balance: 1300
