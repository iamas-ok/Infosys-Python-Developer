"""Simple banking application demonstrating exception handling."""


# ---------- Custom exceptions ----------
class BankError(Exception):
    """Base class for all banking errors."""


class InsufficientFundsError(BankError):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Insufficient funds: balance is {balance:.2f}, tried to withdraw {amount:.2f}"
        )


class InvalidAmountError(BankError):
    pass


class AccountNotFoundError(BankError):
    pass


# ---------- Account class ----------
class BankAccount:
    def __init__(self, account_no, owner, balance=0.0):
        self.account_no = account_no
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than 0.")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than 0.")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount


# ---------- Bank class ----------
class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_no, owner, initial_deposit=0.0):
        if account_no in self.accounts:
            raise BankError(f"Account {account_no} already exists.")
        if initial_deposit < 0:
            raise InvalidAmountError("Initial deposit cannot be negative.")
        self.accounts[account_no] = BankAccount(account_no, owner, initial_deposit)

    def get_account(self, account_no):
        try:
            return self.accounts[account_no]
        except KeyError:
            raise AccountNotFoundError(f"Account {account_no} not found.") from None

    def transfer(self, from_no, to_no, amount):
        sender = self.get_account(from_no)
        receiver = self.get_account(to_no)
        sender.withdraw(amount)   # may raise; nothing changes if it does
        receiver.deposit(amount)
        return receiver


# ---------- Input helpers ----------
def read_amount(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def show_menu():
    print("\n===== BANK MENU =====")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check balance")
    print("5. Transfer")
    print("6. Exit")


# ---------- Main program ----------
def main():
    bank = Bank()

    while True:
        show_menu()
        choice = input("Enter choice (1-6): ").strip()

        try:
            if choice == "1":
                acc_no = input("New account number: ").strip()
                owner = input("Owner name: ").strip()
                amount = read_amount("Initial deposit: ")
                bank.create_account(acc_no, owner, amount)
                print("Account created successfully.")

            elif choice == "2":
                acc = bank.get_account(input("Account number: ").strip())
                acc.deposit(read_amount("Amount to deposit: "))
                print(f"Deposited. New balance: {acc.balance:.2f}")

            elif choice == "3":
                acc = bank.get_account(input("Account number: ").strip())
                acc.withdraw(read_amount("Amount to withdraw: "))
                print(f"Withdrawn. New balance: {acc.balance:.2f}")

            elif choice == "4":
                acc = bank.get_account(input("Account number: ").strip())
                print(f"{acc.owner}'s balance: {acc.balance:.2f}")

            elif choice == "5":
                src = input("From account: ").strip()
                dst = input("To account: ").strip()
                receiver = bank.transfer(src, dst, read_amount("Amount to transfer: "))
                print(f"TO {receiver.owner}: Transfer successful.")
                
                

            elif choice == "6":
                print("Thank you for banking with us. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a number from 1 to 6.")

        except InsufficientFundsError as e:
            print(f"Error: {e}")
        except InvalidAmountError as e:
            print(f"Error: {e}")
        except AccountNotFoundError as e:
            print(f"Error: {e}")
        except BankError as e:          # any other bank-related error
            print(f"Bank error: {e}")
        except KeyboardInterrupt:
            print("\nProgram interrupted. Goodbye!")
            break
        except Exception as e:          # last-resort safety net
            print(f"Unexpected error: {e}")
        finally:
            pass  # place for cleanup/logging if needed


if __name__ == "__main__":
    main()