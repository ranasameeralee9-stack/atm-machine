import datetime
import random

print("=== Meezan Bank ATM ===")

BILL_CHARGE = 15
INTERBANK_CHARGE = 30

users = {}

# ---------------- Helper Functions ---------------- #

def ask_yes_no(prompt):
    while True:
        ans = input(prompt).lower()
        if ans in ["y", "n"]:
            return ans
        else:
            print("Invalid input. Please enter y or n.")

def print_receipt(card, operation, amount, extra):
    if users[card]["balance"] < BILL_CHARGE:
        print("Receipt cannot be generated due to insufficient balance for bill charges.")
        return

    users[card]["balance"] -= BILL_CHARGE
    users[card]["transactions"].append(f"Bill charge 15 Rs on {datetime.datetime.now()}")

    print("\n----------- TRANSACTION RECEIPT -----------")
    print("Bank Name        : Meezan Bank")
    print(f"Card Number      : {card}")
    print(f"Operation        : {operation}")
    print(f"Transaction Amt  : {amount}")
    print(f"Extra Charges    : {extra}")
    print(f"Bill Charges     : 15 Rs")
    print(f"Remaining Bal    : {users[card]['balance']}")
    print(f"Date & Time      : {datetime.datetime.now()}")
    print("-------------------------------------------\n")

def apply_interbank_charge(card):
    users[card]["balance"] -= INTERBANK_CHARGE
    users[card]["transactions"].append(
        f"Interbank charge 30 Rs on {datetime.datetime.now()}"
    )

# ---------------- Card & PIN Handling ---------------- #

def detect_card_type():
    print("\nInsert your card")
    print("1. Meezan Bank Card")
    print("2. Other Bank Card")

    while True:
        c = input("Select card type (1/2): ")
        if c == "1":
            return "meezan"
        elif c == "2":
            print("Notice: Interbank charges of 30 Rs will be applied per transaction.")
            return "other"
        else:
            print("Invalid selection.")

def get_card_number():
    card = input("Enter your card number: ").strip()

    if card not in users:
        random_balance = random.randint(500, 15000)  # small + normal range

        users[card] = {
            "balance": random_balance,
            "transactions": [
                f"Account initialized with balance {random_balance} on {datetime.datetime.now()}"
            ]
        }
        print("Card detected successfully.")
        print("Account initialized with starting balance.\n")
    return card

def get_pin():
    while True:
        pin = input("Please enter your 4-digit PIN: ")
        if len(pin) == 4 and pin.isdigit():
            print("PIN accepted.\n")
            return
        else:
            print("Invalid PIN format. Please enter exactly 4 digits.")

# ---------------- ATM Operations ---------------- #

def deposit(card, card_type):
    amount = int(input("Enter amount to deposit: "))
    users[card]["balance"] += amount
    users[card]["transactions"].append(f"Deposited {amount} on {datetime.datetime.now()}")

    if card_type == "other":
        if users[card]["balance"] < INTERBANK_CHARGE:
            print("Insufficient balance for interbank charges.")
            return
        apply_interbank_charge(card)

    print("Deposit successful.")
    print("Current Balance:", users[card]["balance"])

    if users[card]["balance"] >= BILL_CHARGE:
        r = ask_yes_no("Receipt charges 15 Rs apply. Do you want receipt? (y/n): ")
        if r == "y":
            extra = "30 Rs Interbank" if card_type == "other" else "None"
            print_receipt(card, "Deposit", amount, extra)

def withdraw(card, card_type):
    amount = int(input("Enter withdrawal amount: "))

    total = amount
    if card_type == "other":
        total += INTERBANK_CHARGE

    if total > users[card]["balance"]:
        print("Transaction failed due to insufficient balance.")
        return

    users[card]["balance"] -= amount
    users[card]["transactions"].append(f"Withdrawn {amount} on {datetime.datetime.now()}")

    if card_type == "other":
        apply_interbank_charge(card)

    print("Please collect your cash.")

    if users[card]["balance"] >= BILL_CHARGE:
        r = ask_yes_no("Receipt charges 15 Rs apply. Do you want receipt? (y/n): ")
        if r == "y":
            extra = "30 Rs Interbank" if card_type == "other" else "None"
            print_receipt(card, "Withdrawal", amount, extra)

def transfer(card, card_type):
    acc = input("Enter recipient account number: ")
    amount = int(input("Enter transfer amount: "))

    total = amount
    if card_type == "other":
        total += INTERBANK_CHARGE

    if total > users[card]["balance"]:
        print("Transaction failed due to insufficient balance.")
        return

    users[card]["balance"] -= amount
    users[card]["transactions"].append(
        f"Transferred {amount} to {acc} on {datetime.datetime.now()}"
    )

    if card_type == "other":
        apply_interbank_charge(card)

    print("Transfer successful.")

    if users[card]["balance"] >= BILL_CHARGE:
        r = ask_yes_no("Receipt charges 15 Rs apply. Do you want receipt? (y/n): ")
        if r == "y":
            extra = "30 Rs Interbank" if card_type == "other" else "None"
            print_receipt(card, "Transfer", amount, extra)

def check_balance(card):
    print("Your current balance is:", users[card]["balance"])
    users[card]["transactions"].append(f"Balance inquiry on {datetime.datetime.now()}")

    h = ask_yes_no("Do you want to view transaction history? (y/n): ")
    if h == "y":
        for t in users[card]["transactions"]:
            print(t)

def mini_statement(card):
    print("\n------ Mini Statement (Last 5 Transactions) ------")
    mini = users[card]["transactions"][-5:]
    if not mini:
        print("No transactions available.")
    else:
        for t in mini:
            print(t)
    print("-----------------------------------------------")

# ---------------- Menu ---------------- #

def atm_menu(card, card_type):
    while True:
        print("\n--- ATM Menu ---")
        print("1. Transfer Money")
        print("2. Withdraw Cash")
        print("3. Check Balance")
        print("4. Deposit Money")
        print("5. Mini Statement")
        print("6. Exit")

        ch = input("Select option (1-6): ")

        if ch == "1":
            transfer(card, card_type)
        elif ch == "2":
            withdraw(card, card_type)
        elif ch == "3":
            check_balance(card)
        elif ch == "4":
            deposit(card, card_type)
        elif ch == "5":
            mini_statement(card)
        elif ch == "6":
            print("Thank you for using Meezan Bank ATM.")
            break
        else:
            print("Invalid option.")

# ---------------- Main ---------------- #

def main():
    card_type = detect_card_type()
    card = get_card_number()
    get_pin()
    atm_menu(card, card_type)

main()
