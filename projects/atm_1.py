accounts = [
    {
    "account_id": 100,
    "name": "Liron",
    "pin": "1234",
    "balance": 500
},  {
    "account_id": 101,
    "name": "Philip",
    "pin": "1604",
    "balance": 16800
}]


def find_account(account_id):
    for account in accounts:
        if account["account_id"] == account_id:
            return account
    return None


def verify_pin(account, pin):
    return account["pin"] == pin


ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "9898"

def admin_login():
    username = input("Admin username: ")
    password = input("Admin password: ")

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return True

    print("Access denied")
    return False


def create_account():
    if not admin_login():
        return

    name = input("Enter name: ")
    pin = input("Set PIN: ")

    account = {
        "account_id": len(accounts) + 100,
        "name": name,
        "pin": pin,
        "balance": 0
    }

    accounts.append(account)
    
    
def deposit():
    account_id = int(input("Account ID: "))
    pin = input("PIN: ")
    amount = float(input("Amount: "))

    account = find_account(account_id)

    if not account:
        print("Account not found")
        return

    if not verify_pin(account, pin):
        print("Wrong PIN")
        return

    if amount <= 0:
        print("Invalid amount")
        return

    account["balance"] += amount
    
    
def withdraw():
    account_id = int(input("Account ID: "))
    pin = input("PIN: ")
    amount = float(input("Amount: "))

    account = find_account(account_id)

    if not account:
        print("Account not found")
        return

    if not verify_pin(account, pin):
        print("Wrong PIN")
        return

    if account["balance"] < amount:
        print("Insufficient funds")
        return

    account["balance"] -= amount
    
    
def show_account():
    account_id = int(input("Account ID: "))
    pin = input("PIN: ")

    account = find_account(account_id)

    if not account:
        print("Account not found")
        return

    if not verify_pin(account, pin):
        print("Wrong PIN")
        return

    print(account)
    
    
def show_all_accounts():
    if not admin_login():
        return

    for acc in accounts:
        print(acc)
        
        

while True:
    print("1.Create 2.Deposit 3.Withdraw 4.Show 5.Admin View 6.Exit")

    choice = input("Choose: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        show_account()

    elif choice == "5":
        show_all_accounts()

    elif choice == "6":
        break