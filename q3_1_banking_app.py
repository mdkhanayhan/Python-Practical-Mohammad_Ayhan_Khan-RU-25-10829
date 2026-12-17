# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class InsufficientFundsError(Exception):
    """Raised when a withdrawal/transfer exceeds the available balance."""


class BankAccount:
    total_accounts = 0      # class variable
    interest_rate = 4.0     # class variable (% per year)

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 6 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.transactions = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- encapsulated access ----
    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"{stamp} | {kind:<24} | {amount:>10.2f} | balance {self.__balance:.2f}")

    # ---- operations ----
    def deposit(self, amount, kind="DEPOSIT"):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log(kind, amount)

    def withdraw(self, amount, kind="WITHDRAW"):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:  # overdraft protection
            raise InsufficientFundsError(
                f"Insufficient funds: balance {self.__balance:.2f}, requested {amount:.2f}")
        self.__balance -= amount
        self._log(kind, amount)

    def transfer(self, target, amount):
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount, f"TRANSFER OUT -> {target.account_number}")
        target.deposit(amount, f"TRANSFER IN <- {self.account_number}")

    def apply_interest(self):
        interest = round(self.__balance * BankAccount.interest_rate / 100, 2)
        if interest > 0:
            self.__balance += interest
            self._log("INTEREST", interest)
        return interest

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 6

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<15} Balance: {self.__balance:>10.2f}"


accounts = {}

MENU = """
===== BANK MENU =====
1. Create account
2. Deposit
3. Withdraw
4. Transfer
5. Show account & history
6. Apply interest to all accounts
7. Update bank interest rate
8. List all accounts
0. Exit"""


def find_account(prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise KeyError(f"Account {number} not found.")
    return accounts[number]


while True:
    print(MENU)
    choice = input("Choice: ").strip()
    try:
        if choice == "0":
            print("Thank you for banking with us!")
            break
        elif choice == "1":
            number = input("New account number (6 digits): ").strip()
            if not BankAccount.is_valid_account_number(number):
                raise ValueError("Account number must be exactly 6 digits.")
            if number in accounts:
                raise ValueError("Account already exists.")
            holder = input("Holder name: ").strip()
            opening = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, holder, opening)
            print("Account created:", accounts[number])
        elif choice == "2":
            acc = find_account()
            acc.deposit(float(input("Amount: ")))
            print("Done.", acc)
        elif choice == "3":
            acc = find_account()
            acc.withdraw(float(input("Amount: ")))
            print("Done.", acc)
        elif choice == "4":
            src = find_account("From account: ")
            dst = find_account("To account  : ")
            src.transfer(dst, float(input("Amount: ")))
            print("Transfer successful.")
            print(" ", src)
            print(" ", dst)
        elif choice == "5":
            acc = find_account()
            print(acc)
            for t in acc.transactions:
                print("  ", t)
        elif choice == "6":
            for acc in accounts.values():
                print(f"  {acc.account_number}: interest credited {acc.apply_interest():.2f}")
        elif choice == "7":
            BankAccount.set_interest_rate(float(input("New interest rate (%): ")))
            print(f"Interest rate is now {BankAccount.interest_rate}%")
        elif choice == "8":
            print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            for acc in accounts.values():
                print("  ", acc)
        else:
            print("Invalid choice.")
    except (ValueError, KeyError, InsufficientFundsError) as e:
        print("Error:", e)
