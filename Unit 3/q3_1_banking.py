# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

import re
from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variables
    interest_rate = 4.0         # percent

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 'AC' followed by 6 digits.")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(opening_balance)    # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append((stamp, kind, amount, self.__balance))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:                # overdraft protection
            raise ValueError(f"Insufficient funds. Balance: {self.__balance:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = (*self.history[-1][:1], f"TRANSFER OUT -> {other.account_number}", amount, self.__balance)
        other.history[-1] = (*other.history[-1][:1], f"TRANSFER IN <- {self.account_number}", amount, other.balance)

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return bool(re.fullmatch(r"AC\d{6}", number))

    def statement(self):
        print(f"\nStatement for {self.holder} ({self.account_number})")
        for stamp, kind, amount, bal in self.history:
            print(f"  {stamp}  {kind:<28}{amount:>10.2f}  Balance: {bal:>10.2f}")


accounts = {}


def get_account(prompt):
    number = input(prompt).strip().upper()
    if number not in accounts:
        raise KeyError("Account not found.")
    return accounts[number]


def get_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Amount must be a number.")


def main():
    while True:
        print("\n1.Create  2.Deposit  3.Withdraw  4.Transfer  5.Statement")
        print("6.Add interest  7.Change interest rate  8.Bank info  9.Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                num = input("Account number (AC + 6 digits): ").strip().upper()
                if num in accounts:
                    raise ValueError("Account already exists.")
                name = input("Holder name: ").strip()
                opening = get_amount("Opening balance: ")
                accounts[num] = BankAccount(num, name, opening)
                print("  Account created.")
            elif choice == "2":
                acc = get_account("Account number: ")
                acc.deposit(get_amount("Amount: "))
                print(f"  New balance: {acc.balance:.2f}")
            elif choice == "3":
                acc = get_account("Account number: ")
                acc.withdraw(get_amount("Amount: "))
                print(f"  New balance: {acc.balance:.2f}")
            elif choice == "4":
                src = get_account("From account: ")
                dst = get_account("To account: ")
                src.transfer(dst, get_amount("Amount: "))
                print("  Transfer successful.")
            elif choice == "5":
                get_account("Account number: ").statement()
            elif choice == "6":
                acc = get_account("Account number: ")
                acc.add_interest()
                print(f"  Interest added. Balance: {acc.balance:.2f}")
            elif choice == "7":
                BankAccount.set_interest_rate(get_amount("New rate (%): "))
                print(f"  Interest rate is now {BankAccount.interest_rate}%")
            elif choice == "8":
                print(f"  Total accounts: {BankAccount.total_accounts}, interest rate: {BankAccount.interest_rate}%")
            elif choice == "9":
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as e:
            print("  Error:", e.args[0] if e.args else e)


if __name__ == "__main__":
    main()
