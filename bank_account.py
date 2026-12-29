class BankAccount:
    def __init__(self):
        self.balance = 0
        self.owner = ""

    def deposit(self):
        amount = int(input())
        self.balance += amount
        return self.balance

    def withdraw(self):
        amount = int(input())
        self.balance -= amount
        return self.balance

    def check_balance(self):
        return self.balance

    def print_options(self):
        print("1. Deposit\n2. Withdraw\n3. Check balance\n4. Quit")


martin = BankAccount()
martin.owner = input("Account Holder: ")
martin.print_options()

x = int(input("Choose: "))

while x != 4:
    if x == 1:
        martin.deposit()
    elif x == 2:
        martin.withdraw()
    elif x == 3:
        print(martin.check_balance())
    else:
        print("Invalid Entry, Please Try 1-4")

    martin.print_options()

    x = int(input("Choose: "))

print("Have a Nice Day")
