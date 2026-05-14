import datetime
 
accounts = {}
transactions = []
 
def create_account():
 
    name = input("Enter account holder name: ")
 
    if name in accounts:
        print("Account already exists")
        return
 
    balance = float(input("Enter initial balance: "))
 
    accounts[name] = balance
 
    transactions.append(
        f"{datetime.datetime.now()} - Account created for {name} with balance {balance}"
    )
 
    print("Account created successfully")
 
 
def deposit():
 
    name = input("Enter account holder name: ")
 
    if name not in accounts:
        print("Account not found")
        return
 
    amount = float(input("Enter deposit amount: "))
 
    accounts[name] += amount
 
    transactions.append(
        f"{datetime.datetime.now()} - {amount} deposited into {name}"
    )
 
    print("Deposit successful")
 
 
def withdraw():
 
    name = input("Enter account holder name: ")
 
    if name not in accounts:
        print("Account not found")
        return
 
    amount = float(input("Enter withdrawal amount: "))
 
    if accounts[name] < amount:
        print("Insufficient balance")
        return
 
    accounts[name] -= amount
 
    transactions.append(
        f"{datetime.datetime.now()} - {amount} withdrawn from {name}"
    )
 
    print("Withdrawal successful")
 
 
def transfer():
 
    sender = input("Enter sender name: ")
    receiver = input("Enter receiver name: ")
 
    if sender not in accounts or receiver not in accounts:
        print("Invalid accounts")
        return
 
    amount = float(input("Enter transfer amount: "))
 
    if accounts[sender] < amount:
        print("Insufficient balance")
        return
 
    accounts[sender] -= amount
    accounts[receiver] += amount
 
    transactions.append(
        f"{datetime.datetime.now()} - {amount} transferred from {sender} to {receiver}"
    )
 
    print("Transfer successful")
 
 
def check_balance():
 
    name = input("Enter account holder name: ")
 
    if name not in accounts:
        print("Account not found")
        return
 
    print(f"Current Balance: {accounts[name]}")
 
def view_accounts():
 
    print("\n===== ACCOUNT DETAILS =====\n")
 
    if not accounts:
        print("No accounts found")
        return
 
    for name, balance in accounts.items():
        print(f"Account Holder: {name}")
        print(f"Balance: {balance}")
        print("--------------------------")
 
def view_transactions():
 
    print("\nTransaction History:\n")
 
    for transaction in transactions:
        print(transaction)
 
 
while True:
 
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. View Transactions")
    print("7. View Accounts")
    print("8. Exit")
    choice = input("Enter your choice: ")
 
    if choice == "1":
        create_account()
 
    elif choice == "2":
        deposit()
 
    elif choice == "3":
        withdraw()
 
    elif choice == "4":
        transfer()
 
    elif choice == "5":
        check_balance()
 
    elif choice == "6":
        view_transactions()
 
    elif choice == "7":
        view_accounts()
    
    elif choice == "8":
        print("Thank you for using Banking System")
        break
    
    else:
        print("Invalid choice")